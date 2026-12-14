import sys; sys.path.insert(0,"/tmp/claude-0/s/445113375685/scratchpad/ib1500")
import openpyxl, pandas as pd, numpy as np, math, re, glob, collections
from stats_ref import t_2tail, chi2_sf, t_crit, f_sf
RAW="/root/.claude/uploads/20a18cc8-2783-5b85-9c17-1a77275e4b73/82720512-Music-Dataset_2.xlsx"
MY="/home/user/wbs-study-skills/ib1500/music/IB1500-Music-Section1.xlsx"
LO="/tmp/claude-0/s/445113375685/scratchpad/ib1500/lo/IB1500-Music-Section1.xlsx"
wv=openpyxl.load_workbook(LO,data_only=True); wf=openpyxl.load_workbook(MY)
res=[]
def chk(name,got,exp,tol=1e-6):
    ok=(got==exp) if not isinstance(exp,(int,float)) or isinstance(exp,bool) else (got is not None and abs(float(got)-float(exp))<=tol*max(1,abs(float(exp))))
    res.append((ok,name,got,exp))
# ---------- independent cleaning from the raw upload
raw=pd.read_excel(RAW,sheet_name="Data")
V=["Wks on Billboard","Age","Album Genre","Artist Gender","Max RS Rank"]
dd=raw.drop_duplicates(); n_exact=len(raw)-len(dd)
dd=dd.assign(nn=dd.notna().sum(axis=1)).sort_values(["ID","nn"],ascending=[True,False]).drop_duplicates("ID").drop(columns="nn").sort_index()
dd["Album Genre"]=dd["Album Genre"].replace({"Soul/Blues/Jaz":"Soul/Blues/Jazz"}); dd["Artist Gender"]=dd["Artist Gender"].replace({"Mxed":"Mixed"})
dd.loc[dd["Max RS Rank"]<1,"Max RS Rank"]=np.nan
cl=dd[["ID"]+V].reset_index(drop=True)
mine=pd.read_excel(MY,sheet_name="Clean Data")
chk("Clean Data row count",len(mine),len(cl)); 
same=mine.equals(cl) or (mine.fillna(-999).astype(str).values==cl.fillna(-999).astype(str).values).all()
chk("Clean Data identical to independent cleaning (all cells)",bool(same),True)
chk("duplicate IDs in Clean Data",int(mine.ID.duplicated().sum()),0)
chk("no 'Jaz'/'Mxed' left",int(mine["Album Genre"].eq("Soul/Blues/Jaz").sum()+mine["Artist Gender"].eq("Mxed").sum()),0)
chk("no Max RS Rank below 1",int((mine["Max RS Rank"]<1).sum()),0)
# ---------- Section 1 cleaning sheet
s=wv["Section 1 Data Cleaning"]
chk("S1 before",s["A2"].value,len(raw)); chk("S1 after",s["B2"].value,len(cl)); chk("S1 % loss",s["C2"].value,(len(raw)-len(cl))/len(raw))
chk("S1 duplicate IDs count",s["D14"].value,int(raw.ID.duplicated().sum()))
rawcols={"Wks on Billboard":15,"Age":16,"Album Genre":17,"Artist Gender":18,"Max RS Rank":19}
for k,v in enumerate(["ID"]+V,14):
    nm=s.cell(k,1).value; colname="ID" if nm=="ID" else nm
    chk(f"S1 raw blanks {nm}",s.cell(k,2).value,int(raw[colname].isna().sum()))
    chk(f"S1 clean blanks {nm}",s.cell(k,6).value,int(cl[colname].isna().sum()))
chk("S1 'Jaz' count",s["D17"].value,int((raw["Album Genre"]=="Soul/Blues/Jaz").sum())); chk("S1 'Mxed' count",s["D18"].value,int((raw["Artist Gender"]=="Mxed").sum()))
chk("S1 rank<1 count",s["D19"].value,int((raw["Max RS Rank"]<1).sum()))
def pexc(x,p):
    x=np.sort(np.asarray(x.dropna(),float)); n=len(x); pos=p*(n+1)
    if pos<1: return x[0]
    if pos>=n: return x[-1]
    lo=int(math.floor(pos)); return x[lo-1]+(pos-lo)*(x[lo]-x[lo-1])
w=raw["Wks on Billboard"]; a=raw["Age"]
chk("S1 Wks Q1",s["B31"].value,pexc(w,.25)); chk("S1 Wks Q3",s["B32"].value,pexc(w,.75)); chk("S1 Wks IQR",s["B33"].value,pexc(w,.75)-pexc(w,.25))
chk("S1 Wks upper IQR",s["B34"].value,pexc(w,.75)+1.5*(pexc(w,.75)-pexc(w,.25)))
chk("S1 Wks p99",s["B35"].value,pexc(w,.99)); chk("S1 Age p99",s["B36"].value,pexc(a,.99))
chk("S1 Wks above p99",s["D15"].value,int((w>pexc(w,.99)).sum())); chk("S1 Age above p99",s["D16"].value,int((a>pexc(a,.99)).sum()))
chk("S1 Wks above IQR limit",s["B37"].value,int((w>pexc(w,.75)+1.5*(pexc(w,.75)-pexc(w,.25))).sum()))
# ---------- Descriptive
s=wv["Section 1 Descriptive Statistic"]
for r,col in zip((3,4,5),["Wks on Billboard","Age","Max RS Rank"]):
    x=cl[col].dropna()
    exp=[x.mean(),x.median(),None,x.std(ddof=1),pexc(x,.25),pexc(x,.75),x.min(),x.max(),len(x)]
    for c,e in zip("BCDEFGHIJ",exp):
        if e is None:
            m=x.value_counts(); top=m[m==m.max()].index; first=[v for v in x if v in set(top)][0]; chk(f"Desc {col} mode (first of ties)",s[f"{c}{r}"].value,first)
        else: chk(f"Desc {col} {s[f'{c}2'].value}",s[f"{c}{r}"].value,e)
gen=["Soul/Blues/Jazz","New Wave/Indie Rock","Country/Rock n' Roll","Hip-Hop/Rap","Other"]
for i,gn in enumerate(gen,11):
    cnt=int((cl["Album Genre"]==gn).sum()); chk(f"Desc genre count {gn}",s[f"B{i}"].value,cnt); chk(f"Desc genre % {gn}",s[f"C{i}"].value,cnt/cl["Album Genre"].notna().sum())
chk("Desc genre blank",s["B17"].value,int(cl["Album Genre"].isna().sum()))
for i,gn in enumerate(["Man","Woman","Mixed"],20):
    cnt=int((cl["Artist Gender"]==gn).sum()); chk(f"Desc gender count {gn}",s[f"B{i}"].value,cnt); chk(f"Desc gender % {gn}",s[f"C{i}"].value,cnt/cl["Artist Gender"].notna().sum())
nm=["Wks on Billboard","Age","Max RS Rank"]
cm=cl[nm].corr()
for i,a_ in enumerate(nm,28):
    for j,b_ in enumerate(nm,2): chk(f"Corr {a_} vs {b_}",s.cell(i,j).value,cm.loc[a_,b_])
for k,gn in enumerate(gen,35):
    x=cl.loc[cl["Album Genre"]==gn,"Max RS Rank"].dropna(); chk(f"Avg rank {gn}",s[f"B{k}"].value,x.mean()); chk(f"n rank {gn}",s[f"C{k}"].value,len(x))
for k,gn in enumerate(["Man","Woman","Mixed"],42):
    x=cl.loc[cl["Artist Gender"]==gn,"Max RS Rank"].dropna(); chk(f"Avg rank {gn}",s[f"B{k}"].value,x.mean()); chk(f"n rank {gn}",s[f"C{k}"].value,len(x))
# histogram sums
def histcheck(title,col,lo,hi,w_):
    for r in range(40,120):
        if s.cell(r,1).value==title: start=r+1;break
    tot=0; edges=list(range(lo,hi,w_)); 
    x=cl[col].dropna()
    for k,l in enumerate(edges):
        u=l+w_; last=(u>=hi)
        exp=int(((x>=l)&((x<=u) if last else (x<u))).sum()); got=s.cell(start+k,4).value; tot+=got or 0
        if got!=exp: res.append((False,f"Hist {col} bin {l}-{u}",got,exp))
    chk(f"Hist {col} sum equals n",tot,len(x))
histcheck("Histogram bins: Wks on Billboard","Wks on Billboard",0,750,50); histcheck("Histogram bins: Age","Age",15,90,5); histcheck("Histogram bins: Max RS Rank","Max RS Rank",0,500,50)
# ---------- Week 5
s=wv["Week 5 Probability"]
chk("W5 Q1a",s["B7"].value,0.12); chk("W5 Q1b",s["B8"].value,0.78); chk("W5 Q1c",s["B9"].value,0.24); chk("W5 Q1d product",s["B10"].value,0.2)
chk("W5 Q2 P(B|A)",s["B19"].value,0.8); chk("W5 Q2 P(B|Ac)",s["B21"].value,100/750); chk("W5 Q2 joint sum",s["B27"].value,1)
chk("W5 Q3 P(B)",s["B35"].value,0.675); chk("W5 Q3 P(B|A)",s["B36"].value,600/825); chk("W5 Q3 P(Bc|Ac)",s["B37"].value,425/1175)
m=cl.dropna(subset=["Artist Gender","Max RS Rank"]); man=m[m["Artist Gender"]=="Man"]; oth=m[m["Artist Gender"]!="Man"]
chk("W5 Music Man top",s["B44"].value,int((man["Max RS Rank"]<=250).sum())); chk("W5 Music Man bottom",s["C44"].value,int((man["Max RS Rank"]>250).sum()))
chk("W5 Music other top",s["B45"].value,int((oth["Max RS Rank"]<=250).sum())); chk("W5 Music other bottom",s["C45"].value,int((oth["Max RS Rank"]>250).sum()))
chk("W5 Music total",s["D46"].value,len(m)); chk("W5 P(B|A)",s["B50"].value,(man["Max RS Rank"]<=250).mean()); chk("W5 P(B|Ac)",s["B51"].value,(oth["Max RS Rank"]<=250).mean())
# ---------- CI
s=wv["Section 2 CI"]
for r,gname in ((2,"Man"),(3,"Woman")):
    x=cl.loc[cl["Artist Gender"]==gname,"Max RS Rank"].dropna(); n=len(x); tc=t_crit(n-1); pm=tc*x.std(ddof=1)/math.sqrt(n)
    chk(f"CI {gname} mean",s[f"E{r}"].value,x.mean()); chk(f"CI {gname} SD",s[f"F{r}"].value,x.std(ddof=1)); chk(f"CI {gname} n",s[f"G{r}"].value,n)
    chk(f"CI {gname} t",s[f"H{r}"].value,tc,1e-5); chk(f"CI {gname} lower",s[f"J{r}"].value,x.mean()-pm,1e-5); chk(f"CI {gname} upper",s[f"K{r}"].value,x.mean()+pm,1e-5)
    p=(x<=250).mean(); z=1.96*math.sqrt(p*(1-p)/n); chk(f"CI prop {gname}",s[f"Q{r}"].value,p); chk(f"CI prop {gname} lower",s[f"T{r}"].value,p-z); chk(f"CI prop {gname} upper",s[f"U{r}"].value,p+z)
# ---------- t-test
s=wv["Section 2 T-test"]
A=cl.loc[cl["Album Genre"]=="Hip-Hop/Rap","Wks on Billboard"].dropna(); B=cl.loc[cl["Album Genre"]=="New Wave/Indie Rock","Wks on Billboard"].dropna()
def welch(a,b):
    v1,v2=a.var(ddof=1)/len(a),b.var(ddof=1)/len(b); t=abs(a.mean()-b.mean())/math.sqrt(v1+v2); df=(v1+v2)**2/(v1**2/(len(a)-1)+v2**2/(len(b)-1)); return t,df,t_2tail(t,df)
t_,df_,p_=welch(A,B); chk("T t",s["G9"].value,t_); chk("T df",s["G8"].value,df_); chk("T p",s["G10"].value,p_,1e-5)
cut=pexc(cl["Wks on Billboard"],.99); chk("T cut p99 (Clean Data)",s["I12"].value,cut)
t2,df2,p2=welch(A[A<=cut],B[B<=cut]); chk("T trimmed t",s["G20"].value,t2); chk("T trimmed df",s["G19"].value,df2); chk("T trimmed p",s["G21"].value,p2,1e-5)
chk("T n A",s["G5"].value,len(A)); chk("T n B",s["H5"].value,len(B))
# ---------- chi
s=wv["Section 2 Chi-Square"]
cm_=cl.dropna(subset=["Album Genre","Max RS Rank"]); obs=np.array([[int(((cm_["Album Genre"]==g)&(cm_["Max RS Rank"]<=250)).sum()),int(((cm_["Album Genre"]==g)&(cm_["Max RS Rank"]>250)).sum())] for g in gen],float)
for i in range(5):
    chk(f"Chi obs top {gen[i]}",s[f"B{5+i}"].value,obs[i,0]); chk(f"Chi obs bottom {gen[i]}",s[f"C{5+i}"].value,obs[i,1])
e=obs.sum(1,keepdims=True)*obs.sum(0,keepdims=True)/obs.sum(); st=((obs-e)**2/e).sum()
chk("Chi stat",s["B34"].value,st); chk("Chi df",s["B35"].value,4); chk("Chi p",s["B36"].value,chi2_sf(st,4),1e-5); chk("Chi min expected",s["B38"].value,e.min())
g1=np.array([int((cl["Album Genre"]==g).sum()) for g in gen],float); e1=g1.sum()/5; st1=((g1-e1)**2/e1).sum()
chk("Chi 1-sample stat",s["B48"].value,st1); chk("Chi 1-sample p",s["B50"].value,chi2_sf(st1,4),1e-5)
# ---------- regression (data + dummies + independent check values)
s=wv["Section 3 Regression"]
reg=cl.dropna(subset=V); chk("Reg n rows",sum(1 for r in range(2,1000) if s.cell(r,1).value is not None),len(reg))
ok=True
for i,r in enumerate(reg.itertuples(index=False),2):
    if (s.cell(i,4).value,s.cell(i,5).value,s.cell(i,6).value)!=(int(r[4]=="Woman"),int(r[3]=="Hip-Hop/Rap"),int(r[3]=="New Wave/Indie Rock")): ok=False
chk("Reg dummies correct on every row",ok,True)
Xr=np.column_stack([np.ones(len(reg)),reg["Wks on Billboard"],reg["Age"],(reg["Artist Gender"]=="Woman"),(reg["Album Genre"]=="Hip-Hop/Rap"),(reg["Album Genre"]=="New Wave/Indie Rock")]).astype(float); yr=reg["Max RS Rank"].values.astype(float)
bb=np.linalg.lstsq(Xr,yr,rcond=None)[0]
for i in range(6): chk(f"Reg check coef {s.cell(10+i,21).value}",s.cell(10+i,22).value,round(bb[i],4),1e-9)
# ---------- errors scan + function inventory
errs=[]
for ws in wv:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and re.match(r"^#(DIV/0!|N/A|VALUE!|REF!|NAME\?|NUM!|NULL!)",c.value): errs.append((ws.title,c.coordinate,c.value))
res.append((len(errs)==0,"No Excel error values in any sheet (excluding the regression chart helpers that wait for ToolPak)",errs[:6],[]))
cls=set("ABS AVERAGE CHISQ.DIST.RT CORREL COUNT COUNTBLANK COUNTIF IF IFS MAX MEDIAN MIN MODE.SNGL OR PERCENTILE.EXC QUARTILE.EXC SQRT STDEV.S SUM T.DIST.2T T.INV BINOM.DIST CHISQ.DIST MODE.MULT NORM.DIST NORM.INV POISSON.DIST T.DIST VAR.S".split())
bad=collections.Counter()
for ws in wf:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith("="):
                for f in re.findall(r"([A-Z][A-Z0-9\.]+)\(",c.value.replace("_xlfn.","")):
                    if f not in cls: bad[(ws.title,f)]+=1
res.append((len(bad)==0,"Only class/list functions used",dict(bad),{}))
fails=[r for r in res if not r[0]]
print(f"CHECKS: {len(res)}  PASS: {len(res)-len(fails)}  FAIL: {len(fails)}")
for ok,nm_,g,e_ in fails: print("FAIL",nm_,"| got",g,"| expected",e_)
