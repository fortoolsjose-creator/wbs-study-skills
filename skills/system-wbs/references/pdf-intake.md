# PDF intake: many files, low cost, no loss

Use this when the student supplies more than two PDFs (lecture decks, readings, briefs, rubrics, past feedback) or one very long PDF. The goal is to read every page that matters, once, and to keep every number and quote traceable to its page.

## Why local extraction first

A model that receives a PDF directly reads the text and also an image of every page. A run over 100 PDFs repeats that cost on every question. Extracting the text layer on the student's machine costs no model tokens, takes seconds for hundreds of files, and the result is cached on disk. Models then read only the pages they need. Nothing is summarised away: the full text of every page stays on disk, and each claim points to a page.

## The tool

`scripts/pdf_ingest.py` (standard library plus poppler: `pdftotext`, `pdfinfo`, `pdfimages`, `pdftoppm`). Run it from the student's working folder. The cache folder defaults to `pdf-cache/`.

| Command | What it does |
|---|---|
| `ingest <folder or files>` | Extracts all PDFs in parallel, skips files already done (matched by content hash), writes `pdf-cache/INDEX.md` |
| `index` | Prints the index again |
| `find <regex> [--slug S] [--context N]` | Searches all extracted text and returns `slug p.N: line` |
| `get <slug> <pages>` | Prints chosen pages, for example `3-7,12` |
| `render <slug> <pages> [--dpi N]` | Makes PNG files of chosen pages, to read figures, charts and scans visually |
| `check <slug> <page> "<quote>"` | Confirms a quote exists on that page. Exit code 1 means it does not |

Measured on 120 PDFs of 40 pages each: about 6 seconds for the first run, 0.14 seconds when everything is cached.

Per file, the index records the kind (`slides`, `paper`, `document`, `scanned`), page count, estimated tokens (with and without the reference list), section headings with page numbers, a DOI found on the first pages, and the pages flagged for visual checking (`low-text`, `image`, `table`).

Files in `pdf-cache/<slug>/`: `full.md` (cleaned text with `<!-- page N -->` markers), `raw.txt` (untouched extraction), `meta.json`, and `png/` (rendered pages). Cleaning removes bare page numbers and running headers or footers on dense pages. Tables are kept in layout mode so columns stay aligned.

## Workflow

1. **Ingest everything in one command.** `python3 scripts/pdf_ingest.py ingest <folder>`. Read `INDEX.md` only. It is small, and it shows the whole collection at a glance.
2. **Triage from the index.** Sort the files into three groups, using the brief and the plan from step 1 of the pipeline:
   - Must read (named in the brief, on the reading list, or carrying key numbers).
   - Search only (background decks and long readings). Use `find` with the plan's key terms, then `get` the hit pages with one page of context on each side.
   - Skip (duplicates, admin slides, appendices). Record why in one line.
3. **Read by kind.**
   - Slides: `get` the whole deck. Decks are short in text, so this is cheap. Read flagged pages visually.
   - Papers: `get` the abstract page, the introduction's last page, the method page, the results page and the discussion and conclusion pages (the index lists section pages). Stop before `refs_from`. Use `find` for anything specific, such as sample size or a figure.
   - Long readings and books: `find` first, then `get` only the matching chapters or sections.
   - Scanned files: `render` the pages and read them as images. When `tesseract` is installed, run OCR on the rendered pages first and read images only for the pages that still look wrong.
4. **Look at flagged pages before quoting from them.** A table, chart or figure is read visually (`render`, then view the PNG). Text extraction can reorder numbers in tables and loses charts. Numbers from a flagged page come from the image.
5. **Write evidence cards as you read.** One card per source, in the step 3 format: finding, page, four-word quote, design, sample, measure, limit. A source with no page number on a claim has no card.
6. **Verify quotes with `check`.** Run `check` on every quote and every number that will reach the draft. A failed check means the page number or the wording is wrong, so reread the page before using it.
7. **Keep the cache.** The next question about the same PDFs costs seconds, because `find` and `get` read from disk. The same folder serves the whole module.

## Parallel reading with cheaper models

For more than about eight files, hand the reading to subagents, one per two or three files. Use a mid-tier model for papers and a small model for slides. The main model keeps the plan, the synthesis and the final checks.

Each subagent receives:
- the research question and the paragraph claims it serves;
- the slugs and the command line for `get`, `find` and `check`;
- the evidence card format;
- the rule that every finding carries a page, every quote passes `check`, and a claim the pages do not support is reported as "not found in these pages".

The main model then:
- reads the cards and leaves the full PDFs alone;
- opens the source pages for the two or three claims that carry the argument (this is the V3 spot-check) and reruns `check` on their quotes;
- sends back any card whose claim is wider than its design, sample or measure.

## What this keeps intact

- Every page stays on disk in full. The index and the cards point back to pages. Nothing replaces the source.
- Page numbers in `full.md` are PDF page positions. A printed page number inside the document can differ. Cite the printed number the reader will see, and confirm it on the rendered page when the two differ.
- Verification levels: pages read through `get` or `render` count as V3 for those pages. A source whose other pages stayed unread has V3 for the pages read and the claim stays inside them. Passages the student confirms are V4.
- A PDF the student supplied exists, so it passes the existence check. Its metadata still needs a V1 check on the publisher or DOI page before it goes in the reference list.

## Extraction problems and fixes

| Symptom | Fix |
|---|---|
| Index shows `scanned` or many `low-text` pages | Render and read as images, or OCR when available. With the student's permission to upload, `pdf-converter` (MinerU) can OCR chosen pages |
| Two-column paper with mixed lines | `render` one page and compare. Read the figures from the image |
| Odd characters, ligatures (fi, fl) or missing symbols | Search with a shorter fragment. `check` ignores hyphen line breaks and curly quotes |
| Password-protected file | Ask the student for an unlocked copy |
| `pdftotext` is missing | Install poppler (`apt install poppler-utils` or `brew install poppler`) |
| claude.ai without a code sandbox | Ask the student to upload the PDFs in priority order (must read first), and apply the same triage by hand: read the abstract, headings and conclusion pages, then the pages the plan needs |

## Cost rules of thumb

- Extraction: free of model tokens.
- Index of 100 files: about 3,000 to 6,000 tokens.
- A paper read by sections: roughly a third of its full text, with the reference list left out.
- A deck read in full: usually 200 to 400 tokens a slide.
- Images: only for flagged pages, at 110 dpi.
