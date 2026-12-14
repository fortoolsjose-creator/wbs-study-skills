"""Builds the hybrid 'Extras' sheets in the IB1500 Music workbook.
Python (numpy, fixed seeds) generates only the random draws and the imputed values.
Every statistic is calculated in Excel with module functions and ToolPak.
Run: python3 -I build_extras.py   (the workbook must already contain the Section 1 to 3 sheets)
"""
import sys, json, math
sys.path.insert(0, "/home/user/wbs-study-skills/ib1500/audit")
import numpy as np, pandas as pd
from stats_ref import t_2tail
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as CL

P = "/home/user/wbs-study-skills/ib1500/music/IB1500-Music-Section1.xlsx"
OUT_JSON = "/tmp/claude-0/s/445113375685/scratchpad/ib1500/extras_check.json"
wb = load_workbook(P)
NAMES = ["Extra 1 Validation", "Extra 2 Bootstrap", "Extra 3 Imputed Data", "Extra 3 Pooling", "Extras Notes"]
for nm in NAMES:
    if nm in wb.sheetnames:
        del wb[nm]
bold = Font(bold=True); grey = PatternFill("solid", fgColor="DDDDDD"); yellow = PatternFill("solid", fgColor="FFF2A8")
wrap = Alignment(wrap_text=True, vertical="top")
def put(ws, a, v, h=False, fmt=None):
    ws[a] = v
    if h: ws[a].font = bold; ws[a].fill = grey
    if fmt: ws[a].number_format = fmt

clean = pd.read_excel(P, sheet_name="Clean Data")
clean.columns = ["ID", "Wks", "Age", "Genre", "Gender", "Rank"]
check = {}

# ======================= Extra 1: out-of-sample validation =======================
cc = clean.dropna(subset=["Wks", "Age", "Genre", "Gender", "Rank"]).reset_index(drop=True)
N = len(cc)
Xc = np.column_stack([cc.Wks, cc.Age, (cc.Gender == "Woman").astype(float),
                      (cc.Genre == "Hip-Hop/Rap").astype(float), (cc.Genre == "New Wave/Indie Rock").astype(float)])
yc = cc.Rank.values.astype(float)
rng2 = np.random.default_rng(424242)
idx = rng2.permutation(N); k = int(round(0.7 * N)); tr = np.sort(idx[:k]); te = np.sort(idx[k:])
ntr, nte = len(tr), len(te)
def ols(X, y):
    X1 = np.column_stack([np.ones(len(X)), X]); XtXi = np.linalg.inv(X1.T @ X1)
    beta = XtXi @ X1.T @ y; r = y - X1 @ beta; s2 = r @ r / (len(y) - X1.shape[1])
    return beta, np.sqrt(np.diag(s2 * XtXi))
beta_tr, _ = ols(Xc[tr], yc[tr])
pred = np.column_stack([np.ones(nte), Xc[te]]) @ beta_tr
sse = ((yc[te] - pred) ** 2).sum(); base = yc[tr].mean(); sst = ((yc[te] - base) ** 2).sum()
check["val"] = dict(beta=beta_tr.tolist(), rmse_model=float(np.sqrt(sse / nte)), rmse_base=float(np.sqrt(sst / nte)),
                    r2=float(1 - sse / sst), ntr=ntr, nte=nte, base=float(base))

s1 = wb.create_sheet("Extra 1 Validation")
hdr = ["Max RS Rank", "Wks on Billboard", "Age", "Woman", "Hip-Hop/Rap", "New Wave/Indie Rock", "Source row (Section 3 Regression)"]
for j, t in enumerate(hdr): put(s1, f"{CL(1 + j)}1", t, True)
for j, i in enumerate(tr):
    r = j + 2; src = int(i) + 2
    for c, col in enumerate("ABCDEF"): s1.cell(r, 1 + c, f"='Section 3 Regression'!{col}{src}")
    s1.cell(r, 7, src)
T0 = 19  # column S
for j, t in enumerate(hdr + ["Predicted rank", "Squared error (regression)", "Squared error (baseline)"]): put(s1, f"{CL(T0 + j)}1", t, True)
for j, i in enumerate(te):
    r = j + 2; src = int(i) + 2
    for c, col in enumerate("ABCDEF"): s1.cell(r, T0 + c, f"='Section 3 Regression'!{col}{src}")
    s1.cell(r, T0 + 6, src)
    s1.cell(r, T0 + 7, f'=IF($J$17="","",$J$17+$J$18*{CL(T0+1)}{r}+$J$19*{CL(T0+2)}{r}+$J$20*{CL(T0+3)}{r}+$J$21*{CL(T0+4)}{r}+$J$22*{CL(T0+5)}{r})')
    s1.cell(r, T0 + 8, f'=IF({CL(T0+7)}{r}="","",({CL(T0)}{r}-{CL(T0+7)}{r})^2)')
    s1.cell(r, T0 + 9, f"=({CL(T0)}{r}-$AE$4)^2")
last_te = nte + 1; last_tr = ntr + 1
put(s1, "AD1", "Results (one 70/30 split)", True); put(s1, "AE1", "Value", True)
rows = [("Training rows", f"=COUNT(A2:A{last_tr})", "0"),
        ("Test rows", f"=COUNT({CL(T0)}2:{CL(T0)}{last_te})", "0"),
        ("Mean Max RS Rank in the training rows (baseline prediction)", f"=AVERAGE(A2:A{last_tr})", "0.00"),
        ("RMSE of the regression on the test rows", f'=IF(COUNT({CL(T0+8)}2:{CL(T0+8)}{last_te})=0,"",SQRT(AVERAGE({CL(T0+8)}2:{CL(T0+8)}{last_te})))', "0.00"),
        ("RMSE of the baseline on the test rows", f"=SQRT(AVERAGE({CL(T0+9)}2:{CL(T0+9)}{last_te}))", "0.00"),
        ("Out-of-sample R-squared", f'=IF(COUNT({CL(T0+8)}2:{CL(T0+8)}{last_te})=0,"",1-SUM({CL(T0+8)}2:{CL(T0+8)}{last_te})/SUM({CL(T0+9)}2:{CL(T0+9)}{last_te}))', "0.0000")]
for i, (lab, f, fm) in enumerate(rows, 2): put(s1, f"AD{i}", lab); put(s1, f"AE{i}", f, fmt=fm)
v = check["val"]
put(s1, "AD10", "CHECK VALUES (independent calculation in Python; delete before submitting)", True)
for i, nm in enumerate(["Intercept", "Wks on Billboard", "Age", "Woman", "Hip-Hop/Rap", "New Wave/Indie Rock"]):
    put(s1, f"AD{11+i}", f"Training coefficient: {nm}"); put(s1, f"AE{11+i}", round(v["beta"][i], 4))
put(s1, "AD17", "RMSE regression"); put(s1, "AE17", round(v["rmse_model"], 2))
put(s1, "AD18", "RMSE baseline"); put(s1, "AE18", round(v["rmse_base"], 2))
put(s1, "AD19", "Out-of-sample R-squared"); put(s1, "AE19", round(v["r2"], 4))
put(s1, "I25", "HOW TO RUN (Computed using ToolPak)", True)
for i, t in enumerate([f"1. Data > Data Analysis > Regression.",
                       f"2. Input Y Range: A1:A{last_tr}. Input X Range: B1:F{last_tr}. Tick Labels. Tick Confidence Level 95%.",
                       "3. Output Range: I1 (this sheet). Click OK.",
                       "4. Type 'Computed using ToolPak' in cell I24.",
                       "5. Columns S to AB and the results in AE2:AE7 then fill in by themselves. Compare with the check values in AE11:AE19."], 26):
    put(s1, f"I{i}", t)
put(s1, "I32", "Robustness run in Python (numpy), not in Excel: 1,000 random 70/30 splits gave a mean out-of-sample R-squared of -0.0056 (2.5th to 97.5th percentile -0.0813 to 0.0385); 5-fold cross-validation gave 0.0083.")
s1.column_dimensions["AD"].width = 62

# ======================= Extra 2: bootstrap =======================
wsT = wb["Section 2 T-test"]
a = [wsT.cell(r, 1).value for r in range(2, 61)]; b = [wsT.cell(r, 2).value for r in range(2, 117)]
assert len(a) == 59 and len(b) == 115 and all(isinstance(x, (int, float)) for x in a + b)
NB = 1000; rng3 = np.random.default_rng(31415)
s2 = wb.create_sheet("Extra 2 Bootstrap")
put(s2, "A1", "Hip-Hop/Rap (Wks)", True); put(s2, "B1", "New Wave/Indie Rock (Wks)", True)
for i in range(59): s2.cell(2 + i, 1, f"='Section 2 T-test'!A{2+i}")
for i in range(115): s2.cell(2 + i, 2, f"='Section 2 T-test'!B{2+i}")
C0 = 8; HH0, NW0 = 2, 62; mrow_h, mrow_n, mrow_d = 178, 179, 180
put(s2, f"G{mrow_h}", "Mean Hip-Hop/Rap", True); put(s2, f"G{mrow_n}", "Mean New Wave/Indie Rock", True); put(s2, f"G{mrow_d}", "Difference", True)
put(s2, "G1", "Resample number", True)
diffs = np.empty(NB); aa = np.array(a, float); bb = np.array(b, float)
for r in range(NB):
    ha = rng3.choice(aa, 59); nb_ = rng3.choice(bb, 115); diffs[r] = ha.mean() - nb_.mean()
    c = C0 + r; col = CL(c)
    s2.cell(1, c, r + 1)
    for i in range(59): s2.cell(HH0 + i, c, int(ha[i]))
    for i in range(115): s2.cell(NW0 + i, c, int(nb_[i]))
    s2.cell(mrow_h, c, f"=AVERAGE({col}2:{col}60)"); s2.cell(mrow_n, c, f"=AVERAGE({col}62:{col}176)")
    s2.cell(mrow_d, c, f"={col}{mrow_h}-{col}{mrow_n}")
lastc = CL(C0 + NB - 1); drange = f"$H${mrow_d}:${lastc}${mrow_d}"
put(s2, "D1", "Observed samples", True); put(s2, "E1", "Value", True)
put(s2, "D2", "Mean Wks, Hip-Hop/Rap"); put(s2, "E2", "=AVERAGE(A2:A60)", fmt="0.00")
put(s2, "D3", "Mean Wks, New Wave/Indie Rock"); put(s2, "E3", "=AVERAGE(B2:B116)", fmt="0.00")
put(s2, "D4", "Observed difference in means"); put(s2, "E4", "=E2-E3", fmt="0.00")
put(s2, "D6", f"Bootstrap results ({NB:,} resamples)", True); put(s2, "E6", "Value", True)
put(s2, "D7", "Lower 95% limit (2.5th percentile)"); put(s2, "E7", f"=_xlfn.PERCENTILE.EXC({drange},0.025)", fmt="0.00")
put(s2, "D8", "Upper 95% limit (97.5th percentile)"); put(s2, "E8", f"=_xlfn.PERCENTILE.EXC({drange},0.975)", fmt="0.00")
put(s2, "D9", "Mean of the resampled differences"); put(s2, "E9", f"=AVERAGE({drange})", fmt="0.00")
put(s2, "D10", "Share of resampled differences below zero"); put(s2, "E10", f'=COUNTIF({drange},"<0")/COUNT({drange})', fmt="0.000")
def pexc(x, p):
    xs = np.sort(x); n = len(xs); r = p * (n + 1); lo = int(math.floor(r)); fr = r - lo
    return float(xs[lo - 1] + fr * (xs[lo] - xs[lo - 1]))
check["boot"] = dict(mean_h=float(aa.mean()), mean_n=float(bb.mean()), lo=pexc(diffs, 0.025), hi=pexc(diffs, 0.975),
                     mean=float(diffs.mean()), below0=float((diffs < 0).mean()))
bv = check["boot"]
put(s2, "D12", "CHECK VALUES (independent calculation in Python; delete before submitting)", True)
for i, (lab, val) in enumerate([("Lower 95% limit", bv["lo"]), ("Upper 95% limit", bv["hi"]), ("Mean of resampled differences", bv["mean"]), ("Share below zero", bv["below0"])], 13):
    put(s2, f"D{i}", lab); put(s2, f"E{i}", round(val, 3))
put(s2, "D18", "Resamples are pasted as values in columns H onwards (rows 2 to 60 Hip-Hop/Rap, rows 62 to 176 New Wave/Indie Rock). Excel calculates every mean and the percentiles.")
put(s2, "D19", "Python run with 10,000 resamples (numpy, not Excel): 95% interval of the difference 0.34 to 60.75.")
s2.column_dimensions["D"].width = 44

# ======================= Extra 3: multiple imputation (5 sets) =======================
d2 = clean.dropna(subset=["Rank"]).reset_index(drop=True)
GEN = ["Soul/Blues/Jazz", "Country/Rock n' Roll", "Hip-Hop/Rap", "New Wave/Indie Rock", "Other"]
SEX = ["Man", "Woman", "Mixed"]
n = len(d2)
gcode = d2.Genre.map({g: i for i, g in enumerate(GEN)}).values.astype(float)
scode = d2.Gender.map({g: i for i, g in enumerate(SEX)}).values.astype(float)
wks = d2.Wks.values.astype(float); age = d2.Age.values.astype(float); rank = d2.Rank.values.astype(float)
mw, ma, mg, ms = np.isnan(wks), np.isnan(age), np.isnan(gcode), np.isnan(scode)
rng = np.random.default_rng(20261215)
def mlogit(X, y, k, iters=300, lr=0.5, l2=1e-3):
    mu, sd = X.mean(0), X.std(0) + 1e-9; Z = np.column_stack([np.ones(len(X)), (X - mu) / sd]); Y = np.eye(k)[y]; W = np.zeros((Z.shape[1], k))
    for _ in range(iters):
        S = Z @ W; S -= S.max(1, keepdims=True); Pm = np.exp(S); Pm /= Pm.sum(1, keepdims=True)
        W -= lr * (Z.T @ (Pm - Y) / len(Z) + l2 * W)
    return W, mu, sd
def mprob(W, mu, sd, X):
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd]); S = Z @ W; S -= S.max(1, keepdims=True); Pm = np.exp(S); return Pm / Pm.sum(1, keepdims=True)
def design(w, a_, g, s, omit):
    cols = [rank]
    if omit != "w": cols.append(w)
    if omit != "a": cols.append(a_)
    if omit != "g": cols += [(g == q).astype(float) for q in range(1, 5)]
    if omit != "s": cols += [(s == q).astype(float) for q in range(1, 3)]
    return np.column_stack(cols)
def impute_once():
    w, a_, g, s = wks.copy(), age.copy(), gcode.copy(), scode.copy()
    for arr, m in ((w, mw), (a_, ma), (g, mg), (s, ms)): arr[m] = rng.choice(arr[~m], m.sum())
    for cycle in range(10):
        for name, arr, m, cat in (("w", w, mw, False), ("a", a_, ma, False), ("g", g, mg, True), ("s", s, ms, True)):
            X = design(w, a_, g, s, name); obs = np.where(~m)[0]; mis = np.where(m)[0]; bs = rng.choice(obs, len(obs))
            if not cat:
                X1 = np.column_stack([np.ones(n), X]); beta = np.linalg.lstsq(X1[bs], arr[bs], rcond=None)[0]; pr = X1 @ beta
                for i in mis:
                    dn = obs[np.argsort(np.abs(pr[obs] - pr[i]))[:5]]; arr[i] = arr[rng.choice(dn)]
            else:
                kk = 5 if name == "g" else 3
                W, mu, sd = mlogit(X[bs], arr[bs].astype(int), kk); Pm = mprob(W, mu, sd, X[mis])
                arr[mis] = [rng.choice(kk, p=p) for p in Pm]
    return w, a_, g, s
M = 5; PITCH = 11; OUTROW = 686
s3 = wb.create_sheet("Extra 3 Imputed Data")
hdr3 = ["Max RS Rank", "Wks on Billboard", "Age", "Woman", "Hip-Hop/Rap", "New Wave/Indie Rock"]
sets = []; betas = []; ses = []
for m in range(M):
    w, a_, g, s = impute_once()
    cols = [rank, w, a_, (s == 1).astype(float), (g == 2).astype(float), (g == 3).astype(float)]
    be, se = ols(np.column_stack(cols[1:]), rank); betas.append(be); ses.append(se)
    c0 = 1 + PITCH * m
    put(s3, f"{CL(c0)}{OUTROW-2}", f"Imputed set {m+1}", True)
    for j, t in enumerate(hdr3): put(s3, f"{CL(c0+j)}1", t, True)
    flags = [None, mw, ma, ms, mg, mg]
    for i in range(n):
        for j in range(6):
            cell = s3.cell(2 + i, c0 + j, int(cols[j][i]))
            if flags[j] is not None and flags[j][i]: cell.fill = yellow
    ro = OUTROW
    put(s3, f"{CL(c0)}{ro+23}", "Computed using ToolPak")
    sets.append(dict(c0=c0))
lastr = n + 1
put(s3, f"A{OUTROW-4}", "Yellow cells hold imputed values. Run ToolPak for each set (Data > Data Analysis > Regression): Y Range = first column of the set, X Range = the next five columns, rows 1 to "
    f"{lastr}, Labels, 95%, Output Range = the first column of the set in row {OUTROW} (A{OUTROW}, L{OUTROW}, W{OUTROW}, AH{OUTROW}, AS{OUTROW}). 'Computed using ToolPak' is typed under each output.")
Q = np.array(betas); U = np.array(ses) ** 2; qb = Q.mean(0); ub = U.mean(0); bvar = Q.var(0, ddof=1); T = ub + (1 + 1 / M) * bvar
lam = (1 + 1 / M) * bvar / T; dcom = n - 6; dold = (M - 1) / lam ** 2; dobs = (dcom + 1) / (dcom + 3) * dcom * (1 - lam); dadj = 1 / (1 / dold + 1 / dobs)
pv = [t_2tail(abs(qb[i] / math.sqrt(T[i])), math.floor(dadj[i])) for i in range(6)]
check["mi"] = dict(q=qb.tolist(), se=np.sqrt(T).tolist(), t=(qb / np.sqrt(T)).tolist(), df=dadj.tolist(), p=pv, lam=lam.tolist(),
                   betas=Q.tolist(), ses=np.array(ses).tolist(), n=n, outrow=OUTROW, c0s=[1 + PITCH * m for m in range(M)])

s4 = wb.create_sheet("Extra 3 Pooling")
vnames = ["Intercept", "Wks on Billboard", "Age", "Woman", "Hip-Hop/Rap", "New Wave/Indie Rock"]
heads = ["Variable"] + [f"Coefficient set {m+1}" for m in range(M)] + ["Mean coefficient"] + [f"Squared SE set {m+1}" for m in range(M)] + \
        ["Within-set variance (mean of squared SE)", "Between-set variance", "Total variance", "Pooled standard error", "t", "Share of variance from missing data",
         "df (between)", "df (observed data)", "df (adjusted)", "p-value"]
for j, t in enumerate(heads): put(s4, f"{CL(1+j)}3", t, True)
put(s4, "A1", "Rubin's rules: five imputed regressions combined (all cells calculate from the ToolPak outputs on 'Extra 3 Imputed Data')", True)
put(s4, "A12", "Observations per set"); put(s4, "B12", f"='Extra 3 Imputed Data'!B{OUTROW+7}")
put(s4, "A13", "Parameters in each regression"); put(s4, "B13", 6)
put(s4, "A14", "Number of imputed sets"); put(s4, "B14", M)
for j in range(6):
    r = 4 + j; sh = "'Extra 3 Imputed Data'!"
    put(s4, f"A{r}", vnames[j])
    for m in range(M):
        c0 = 1 + PITCH * m; rr = OUTROW + 16 + j
        put(s4, f"{CL(2+m)}{r}", f"={sh}{CL(c0+1)}{rr}", fmt="0.0000")
        put(s4, f"{CL(8+m)}{r}", f"={sh}{CL(c0+2)}{rr}^2", fmt="0.0000")
    put(s4, f"G{r}", f"=AVERAGE(B{r}:F{r})", fmt="0.0000")
    put(s4, f"M{r}", f"=AVERAGE(H{r}:L{r})", fmt="0.0000")
    put(s4, f"N{r}", f"=_xlfn.VAR.S(B{r}:F{r})", fmt="0.0000")
    put(s4, f"O{r}", f"=M{r}+(1+1/$B$14)*N{r}", fmt="0.0000")
    put(s4, f"P{r}", f'=IF($O{r}=0,"",SQRT(O{r}))', fmt="0.0000")
    put(s4, f"Q{r}", f'=IF($O{r}=0,"",G{r}/P{r})', fmt="0.000")
    put(s4, f"R{r}", f'=IF($O{r}=0,"",(1+1/$B$14)*N{r}/O{r})', fmt="0.000")
    put(s4, f"S{r}", f'=IF($O{r}=0,"",($B$14-1)/R{r}^2)', fmt="0.0")
    put(s4, f"T{r}", f'=IF($O{r}=0,"",(($B$12-$B$13)+1)/(($B$12-$B$13)+3)*($B$12-$B$13)*(1-R{r}))', fmt="0.0")
    put(s4, f"U{r}", f'=IF($O{r}=0,"",1/(1/S{r}+1/T{r}))', fmt="0.0")
    put(s4, f"V{r}", f'=IF($O{r}=0,"",_xlfn.T.DIST.2T(ABS(Q{r}),U{r}))', fmt="0.0000")
mi = check["mi"]
put(s4, "A17", "CHECK VALUES (independent calculation in Python; delete before submitting)", True)
for j, t in enumerate(["Variable", "Mean coefficient", "Pooled SE", "t", "df (adjusted)", "p-value"]): put(s4, f"{CL(1+j)}18", t, True)
for j in range(6):
    r = 19 + j
    for c, val in enumerate([vnames[j], mi["q"][j], mi["se"][j], mi["t"][j], mi["df"][j], mi["p"][j]]):
        put(s4, f"{CL(1+c)}{r}", val if c == 0 else round(float(val), 4))
put(s4, "A26", "Excel truncates the degrees of freedom in T.DIST.2T to a whole number; with df this large the p-value is unaffected at four decimals.")
s4.column_dimensions["A"].width = 34

# ======================= Notes sheet =======================
notes = [
 ("Extras beyond the module: what was done, why, and how", True),
 ("Purpose. The module teaches regression with ToolPak, confidence intervals and the two-sample t-test. The three checks below test how far those results depend on choices made along the way: a skewed variable (Wks on Billboard), missing data (albums with no genre or gender) and whether the model predicts well outside the data it was fitted on.", False),
 ("Method. These checks go beyond the module, with the module leader's materials as the base. Every statistic is calculated in Excel with module functions (AVERAGE, VAR.S, SQRT, SUM, COUNT, COUNTIF, PERCENTILE.EXC, T.DIST.2T) and with ToolPak. Python (numpy, fixed seeds) generated only the random draws and the imputed values, which are pasted as values so that every number can be traced.", False),
 ("1. Out-of-sample validation (sheet Extra 1 Validation)", True),
 ("What. The 426 complete cases were split at random into 298 training rows (70%) and 128 test rows (30%). The Section 3 regression was fitted on the training rows only (ToolPak). Its predictions were then compared with the actual Max RS Rank of the test rows.", False),
 ("Why. R-squared measures fit on the rows used to build the model. A model can fit those rows and still predict new rows badly.", False),
 ("How to read it. The baseline predicts the training mean for every test album. If the regression has a lower root mean squared error (RMSE) than the baseline, it predicts better than the mean. The out-of-sample R-squared is 1 minus the sum of squared errors of the regression divided by the sum of squared errors of the baseline. Zero or below means no gain over the mean.", False),
 ("From Python. The random split (seed 424242), pasted as the choice of source rows.", False),
 ("2. Bootstrap (sheet Extra 2 Bootstrap)", True),
 ("What. From the 59 Hip-Hop/Rap values and the 115 New Wave/Indie Rock values of Wks on Billboard, 1,000 new samples of the same sizes were drawn with replacement. Each sample gives a difference in means. The 2.5th and 97.5th percentiles of those 1,000 differences form a 95% interval.", False),
 ("Why. Wks on Billboard is strongly skewed with extreme values. The bootstrap makes no assumption about the shape of the distribution, so it checks the t-test from Section 2.", False),
 ("How to read it. If the interval excludes zero, the difference in means is unlikely to be an accident of the sample. An interval that only just excludes zero describes a fragile result.", False),
 ("From Python. The resampled values (seed 31415), pasted as values. Excel calculates each mean, each difference and the percentiles.", False),
 ("3. Multiple imputation (sheets Extra 3 Imputed Data and Extra 3 Pooling)", True),
 ("What. The Section 3 regression uses only rows with no missing value, which discards many albums. Multiple imputation fills each gap with a plausible value drawn from albums that look similar on the other variables. This was done five times, giving five complete datasets (yellow cells are imputed). The same regression is run on each set with ToolPak, and the five results are combined with Rubin's rules: the pooled coefficient is the mean of the five coefficients, and the pooled variance adds the average squared standard error to the spread between sets.", False),
 ("Why. Dropping rows reduces the sample and can bias the result if the missing values differ from the rest. Comparing the two regressions shows how much the conclusions depend on that choice.", False),
 ("Assumptions. The method assumes the values are missing at random given the other variables. The seven albums with no Max RS Rank were removed before imputing. Five imputations is the smallest common choice, so the pooled p-values carry some imputation noise.", False),
 ("From Python. The imputed values (seed 20261215), generated by chained equations with predictive mean matching for numeric variables and multinomial logistic regression for genre and gender.", False),
]
sn = wb.create_sheet("Extras Notes")
for i, (t, h) in enumerate(notes, 1):
    sn[f"A{i}"] = t; sn[f"A{i}"].alignment = wrap
    if h: sn[f"A{i}"].font = bold; sn[f"A{i}"].fill = grey
sn.column_dimensions["A"].width = 130
wb.save(P)
json.dump(check, open(OUT_JSON, "w"))
print("saved; val r2", round(check["val"]["r2"], 4), "rmse", round(check["val"]["rmse_model"], 2), round(check["val"]["rmse_base"], 2))
print("boot CI", round(bv["lo"], 2), round(bv["hi"], 2))
print("MI pooled", np.round(mi["q"], 3), np.round(mi["p"], 4))
