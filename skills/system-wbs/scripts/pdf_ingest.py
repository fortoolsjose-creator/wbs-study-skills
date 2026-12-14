#!/usr/bin/env python3
"""Local PDF intake for WBS coursework. Standard library plus poppler (pdftotext, pdfinfo, pdfimages, pdftoppm).

Commands
  ingest <pdf|dir>... [--out DIR] [--jobs N] [--force]   extract text once, build index
  index  [--out DIR]                                     print INDEX.md
  get    <slug> <pages> [--out DIR]                      print pages, e.g. 3-7,12
  find   <regex> [--slug S] [--out DIR] [--context N]    search all extracted text, with page numbers
  render <slug> <pages> [--out DIR] [--dpi N]            PNG of chosen pages for visual reading
  check  <slug> <page> "<quote>" [--out DIR]             confirm a quote exists on that page

Extraction costs no model tokens. Text goes to <out>/<slug>/full.md with <!-- page N --> markers.
Raw text stays untouched in raw.txt, so nothing is lost by the cleaning step.
"""
import argparse, concurrent.futures as cf, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

DEFAULT_OUT = "pdf-cache"
SECTION_WORDS = ("abstract|introduction|background|literature review|theoretical framework|theory|hypotheses|"
                 "hypothesis development|methods?|methodology|data|data and methods|research design|results|findings|"
                 "analysis|discussion|general discussion|implications|limitations|conclusions?|references|bibliography|"
                 "appendix|learning outcomes|agenda|summary|key takeaways|reading list")
HEAD_RE = re.compile(r"^\s*(?:\d{1,2}(?:\.\d{1,2})*\.?\s+)?(" + SECTION_WORDS + r")\s*:?\s*$", re.I)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s\"<>]+", re.I)


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace", **kw)


def need(tool):
    if not shutil.which(tool):
        sys.exit(f"{tool} not found. Install poppler-utils (apt install poppler-utils, brew install poppler).")


def slugify(path: Path, digest: str):
    base = re.sub(r"[^a-z0-9]+", "-", path.stem.lower()).strip("-")[:48] or "doc"
    return f"{base}-{digest[:6]}"


def sha(path: Path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def page_sizes(pdf):
    out = sh(["pdfinfo", "-f", "1", "-l", "1", str(pdf)]).stdout
    info = {}
    for line in out.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    m = re.search(r"([\d.]+)\s*x\s*([\d.]+)", info.get("Page size", "") + " " + info.get("Page    1 size", ""))
    w, h = (float(m.group(1)), float(m.group(2))) if m else (595.0, 842.0)
    return info, w, h


def images_by_page(pdf):
    res = {}
    out = sh(["pdfimages", "-list", str(pdf)]).stdout.splitlines()[2:]
    for line in out:
        p = line.split()
        if len(p) > 4 and p[0].isdigit():
            try:
                big = int(p[3]) >= 200 and int(p[4]) >= 200
            except ValueError:
                big = False
            res[int(p[0])] = res.get(int(p[0]), 0) + (1 if big else 0)
    return res


def tableish(text):
    rows = 0
    for ln in text.splitlines():
        if len(re.findall(r"(?:^|\s{2,})[\(\-−$£€]?\d[\d,.%\)]*(?=\s{2,}|$)", ln)) >= 3:
            rows += 1
    return rows >= 3


PAGENUM_RE = re.compile(r"^\W*(?:page\s*)?\d{1,4}(?:\s*(?:/|of)\s*\d{1,4})?\W*$", re.I)


def strip_repeats(pages):
    """Remove bare page numbers, plus running headers and footers (the first or last two lines of a dense page
    that repeat on most pages). Short pages such as slides keep every line except bare page numbers."""
    n = len(pages)
    norm = lambda s: re.sub(r"\d+", "#", s.strip().lower())

    def edges(t):
        idx = [i for i, l in enumerate(t.splitlines()) if l.strip()]
        return set(idx[:2] + idx[-2:]) if len(idx) > 8 else set()

    drop = set()
    if n >= 4:
        count = {}
        for t in pages:
            ls = t.splitlines()
            for k in {norm(ls[i]) for i in edges(t)}:
                count[k] = count.get(k, 0) + 1
        drop = {k for k, c in count.items() if c >= max(3, int(0.6 * n)) and len(k) < 120}
    out = []
    for t in pages:
        ls, e = t.splitlines(), edges(t)
        out.append("\n".join(l for i, l in enumerate(ls) if not PAGENUM_RE.match(l) and not (i in e and norm(l) in drop)))
    return out


def process(pdf, out_root, force):
    pdf = Path(pdf)
    digest = sha(pdf)
    slug = slugify(pdf, digest)
    d = Path(out_root) / slug
    meta_f = d / "meta.json"
    if meta_f.exists() and not force:
        m = json.loads(meta_f.read_text())
        m["cached"] = True
        return m
    d.mkdir(parents=True, exist_ok=True)
    info, w, h = page_sizes(pdf)
    raw = sh(["pdftotext", "-enc", "UTF-8", str(pdf), "-"]).stdout
    lay = sh(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"]).stdout
    rp, lp = raw.split("\f"), lay.split("\f")
    if rp and not rp[-1].strip():
        rp = rp[:-1]
    if lp and not lp[-1].strip():
        lp = lp[:-1]
    n = max(len(rp), len(lp), int(info.get("Pages", 0) or 0))
    rp += [""] * (n - len(rp))
    lp += [""] * (n - len(lp))
    imgs = images_by_page(pdf)
    (d / "raw.txt").write_text("\f".join(rp))
    tab = [tableish(lp[i]) for i in range(n)]
    body = [lp[i] if tab[i] else rp[i] for i in range(n)]  # layout mode keeps table columns aligned
    body = strip_repeats(body)
    chars = [len(re.sub(r"\s+", "", t)) for t in rp]
    words = [len(t.split()) for t in rp]
    flags = {}
    for i in range(n):
        why = []
        if chars[i] < 60:
            why.append("low-text")
        elif imgs.get(i + 1, 0) and chars[i] < 500:
            why.append("image")
        if tab[i]:
            why.append("table")
        if why:
            flags[i + 1] = why
    with open(d / "full.md", "w") as f:
        for i, t in enumerate(body):
            f.write(f"<!-- page {i+1} -->\n{re.sub(chr(10)*3+'+', chr(10)*2, t).strip()}\n\n")
    heads, ref_start = [], None
    for i, t in enumerate(rp):
        for ln in t.splitlines():
            m = HEAD_RE.match(ln)
            if m and len(ln) < 60:
                name = m.group(1).lower()
                heads.append([i + 1, name])
                if name in ("references", "bibliography") and i >= 0.4 * n and ref_start is None:
                    ref_start = i + 1
    text_all = "\n".join(rp[: min(n, 3)])
    doi = DOI_RE.search(text_all)
    avg_words = sum(words) / max(n, 1)
    scanned = n > 0 and sum(1 for c in chars if c < 60) / n > 0.5
    kind = "scanned" if scanned else ("slides" if (w > h and avg_words < 180) else ("paper" if ref_start or any(x[1] == "abstract" for x in heads) else "document"))
    first = next((l.strip() for l in rp[0].splitlines() if len(l.strip()) > 8), "") if rp else ""
    meta = dict(slug=slug, file=str(pdf), pages=n, words=sum(words), est_tokens=int(len(" ".join(body)) / 4),
                kind=kind, title=(info.get("Title") if info.get("Title", "").lower() not in ("", "untitled", "microsoft word") else "") or first[:100], doi=doi.group(0).rstrip(".,;)") if doi else "",
                refs_from=ref_start, flagged=flags, headings=heads[:60], sha1=digest, cached=False)
    if ref_start:
        meta["est_tokens_without_refs"] = int(len(" ".join(body[: ref_start - 1])) / 4)
    meta_f.write_text(json.dumps(meta, indent=1))
    return meta


def load_all(out_root):
    return [json.loads(p.read_text()) for p in sorted(Path(out_root).glob("*/meta.json"))]


def write_index(out_root):
    metas = load_all(out_root)
    L = ["# PDF index", "", "| slug | kind | pages | est. tokens | tokens w/o refs | refs from p. | flagged pages | title |", "|---|---|---|---|---|---|---|---|"]
    for m in metas:
        fl = ",".join(str(p) for p in m["flagged"]) or "-"
        if len(fl) > 40:
            fl = fl[:37] + "..."
        L.append(f"| {m['slug']} | {m['kind']} | {m['pages']} | {m['est_tokens']} | {m.get('est_tokens_without_refs','-')} | {m['refs_from'] or '-'} | {fl} | {m['title'][:70].replace('|','/')} |")
    L += ["", f"Total: {len(metas)} files, {sum(m['pages'] for m in metas)} pages, about {sum(m['est_tokens'] for m in metas)} tokens of text.", ""]
    for m in metas:
        L.append(f"## {m['slug']}  ({m['kind']}, {m['pages']} pages)")
        L.append(f"File: {m['file']}" + (f"  DOI on first pages: {m['doi']}" if m['doi'] else ""))
        if m["headings"]:
            L.append("Sections: " + "; ".join(f"{h[1]} p.{h[0]}" for h in m["headings"][:25]))
        if m["flagged"]:
            L.append("Check visually: " + "; ".join(f"p.{p} ({'+'.join(w)})" for p, w in list(m["flagged"].items())[:40]))
        if m["kind"] == "scanned":
            L.append("SCANNED: little or no text layer. Render pages and read them as images, or run OCR if available.")
        L.append("")
    (Path(out_root) / "INDEX.md").write_text("\n".join(L))
    return "\n".join(L)


def parse_pages(spec, n):
    res = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            res += range(int(a), int(b) + 1)
        elif part:
            res.append(int(part))
    return [p for p in res if 1 <= p <= n]


def page_map(out_root, slug):
    d = Path(out_root) / slug
    if not Path(out_root).exists():
        sys.exit(f"No cache folder '{out_root}'. Run ingest first, or pass --out with the folder you used.")
    if not d.exists():
        c = [p.name for p in Path(out_root).iterdir() if p.name.startswith(slug)]
        if len(c) != 1:
            sys.exit(f"slug '{slug}' not found or ambiguous: {c}")
        d = Path(out_root) / c[0]
    txt = (d / "full.md").read_text()
    parts = re.split(r"<!-- page (\d+) -->\n", txt)
    return d, {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}


def norm(s):
    s = s.replace("­", "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("ingest"); a.add_argument("paths", nargs="+"); a.add_argument("--jobs", type=int, default=os.cpu_count() or 2); a.add_argument("--force", action="store_true")
    sub.add_parser("index")
    g = sub.add_parser("get"); g.add_argument("slug"); g.add_argument("pages")
    f = sub.add_parser("find"); f.add_argument("pattern"); f.add_argument("--slug"); f.add_argument("--context", type=int, default=0)
    r = sub.add_parser("render"); r.add_argument("slug"); r.add_argument("pages"); r.add_argument("--dpi", type=int, default=110)
    c = sub.add_parser("check"); c.add_argument("slug"); c.add_argument("page", type=int); c.add_argument("quote")
    for s in sub.choices.values():
        s.add_argument("--out", default=DEFAULT_OUT)
    A = ap.parse_args()

    if A.cmd == "ingest":
        for t in ("pdftotext", "pdfinfo", "pdfimages"):
            need(t)
        pdfs = []
        for p in A.paths:
            P = Path(p)
            pdfs += sorted(P.rglob("*.pdf")) + sorted(P.rglob("*.PDF")) if P.is_dir() else [P]
        Path(A.out).mkdir(parents=True, exist_ok=True)
        done = new = 0
        with cf.ThreadPoolExecutor(A.jobs) as ex:
            futs = {ex.submit(process, p, A.out, A.force): p for p in pdfs}
            for fu in cf.as_completed(futs):
                try:
                    m = fu.result()
                    done += 1
                    new += 0 if m.get("cached") else 1
                    print(f"{'cached' if m.get('cached') else 'new   '} {m['slug']} {m['kind']} {m['pages']}p", file=sys.stderr)
                except Exception as e:
                    print(f"FAILED {futs[fu]}: {e}", file=sys.stderr)
        print(write_index(A.out))
        print(f"\n{done} files processed, {new} new, {done-new} from cache.", file=sys.stderr)
    elif A.cmd == "index":
        print(write_index(A.out))
    elif A.cmd == "get":
        d, pm = page_map(A.out, A.slug)
        for p in parse_pages(A.pages, max(pm)):
            print(f"\n=== {d.name} p.{p} ===\n{pm[p]}")
    elif A.cmd == "find":
        rx = re.compile(A.pattern, re.I)
        slugs = [A.slug] if A.slug else [m["slug"] for m in load_all(A.out)]
        hits = 0
        for s in slugs:
            d, pm = page_map(A.out, s)
            for p, t in sorted(pm.items()):
                lines = t.splitlines()
                for i, ln in enumerate(lines):
                    if rx.search(ln):
                        lo, hi = max(0, i - A.context), min(len(lines), i + A.context + 1)
                        print(f"{d.name} p.{p}: " + " / ".join(x.strip() for x in lines[lo:hi]))
                        hits += 1
        print(f"-- {hits} matching lines", file=sys.stderr)
    elif A.cmd == "render":
        need("pdftoppm")
        d, pm = page_map(A.out, A.slug)
        meta = json.loads((d / "meta.json").read_text())
        (d / "png").mkdir(exist_ok=True)
        for p in parse_pages(A.pages, meta["pages"]):
            base = d / "png" / f"p{p:03d}"
            sh(["pdftoppm", "-png", "-r", str(A.dpi), "-f", str(p), "-l", str(p), "-singlefile", meta["file"], str(base)])
            print(f"{base}.png")
    elif A.cmd == "check":
        d, pm = page_map(A.out, A.slug)
        q = norm(A.quote)
        raw = (d / "raw.txt").read_text().split("\f")
        ok_clean = q in norm(pm.get(A.page, ""))
        ok_raw = A.page <= len(raw) and q in norm(raw[A.page - 1])
        near = [p for p, t in pm.items() if q in norm(t)]
        if ok_clean or ok_raw:
            print(f"OK: quote found on p.{A.page}")
        else:
            print(f"NOT FOUND on p.{A.page}. Found on pages: {near or 'none'}")
            sys.exit(1)


if __name__ == "__main__":
    main()
