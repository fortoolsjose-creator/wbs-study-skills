"""Beyond-module checks (student permission given): bootstrap and multiple imputation.
Run: python3 -I extras.py <path to recalculated IB1500-Music-Section1.xlsx> <dir containing stats_ref.py>
Seed fixed. numpy and pandas only."""
import sys, numpy as np, pandas as pd
xl, ref = sys.argv[1], sys.argv[2]
sys.path.insert(0, ref)
from stats_ref import t_2tail
rng = np.random.default_rng(20261214)
d = pd.read_excel(xl, sheet_name="Clean Data")
d.columns = ["ID","Wks","Age","Genre","Gender","Rank"]

# ---------- 1. Bootstrap: Hip-Hop/Rap vs New Wave/Indie Rock on Wks ----------
a = d.loc[d.Genre=="Hip-Hop/Rap","Wks"].dropna().values
b = d.loc[d.Genre=="New Wave/Indie Rock","Wks"].dropna().values
def welch(a,b):
    va,vb=a.var(ddof=1)/len(a),b.var(ddof=1)/len(b)
    t=(a.mean()-b.mean())/np.sqrt(va+vb)
    df=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))
    return t,df
t,df=welch(a,b)
print(f"n HipHop={len(a)} mean={a.mean():.2f}  n NewWave={len(b)} mean={b.mean():.2f}")
print(f"Welch t={t:.4f} df={df:.2f} p={t_2tail(abs(t),df):.4f}  diff={a.mean()-b.mean():.2f}")
B=10000
diffs=np.empty(B)
for i in range(B):
    diffs[i]=rng.choice(a,len(a)).mean()-rng.choice(b,len(b)).mean()
lo,hi=np.percentile(diffs,[2.5,97.5])
print(f"Bootstrap 95% CI of the difference: [{lo:.2f}, {hi:.2f}]")
# permutation test
allv=np.concatenate([a,b]); obs=a.mean()-b.mean(); cnt=0
for i in range(B):
    p=rng.permutation(allv); cnt+= abs(p[:len(a)].mean()-p[len(a):].mean())>=abs(obs)
print(f"Permutation p-value ({B} shuffles): {(cnt+1)/(B+1):.4f}")
w=d.Wks.dropna().values
bm=np.array([rng.choice(w,len(w)).mean() for _ in range(B)])
print(f"Wks mean={w.mean():.2f}, n={len(w)}, bootstrap 95% CI [{np.percentile(bm,2.5):.2f}, {np.percentile(bm,97.5):.2f}]")
se=w.std(ddof=1)/np.sqrt(len(w)); 
from stats_ref import t_crit
tc=t_crit(len(w)-1); print(f"t-based CI [{w.mean()-tc*se:.2f}, {w.mean()+tc*se:.2f}]")

# ---------- 2. Multiple imputation (chained equations) ----------
d = d.dropna(subset=["Rank"]).reset_index(drop=True)   # outcome missing: row dropped (7 rows)
GEN=["Soul/Blues/Jazz","Country/Rock n' Roll","Hip-Hop/Rap","New Wave/Indie Rock","Other"]
SEX=["Man","Woman","Mixed"]
n=len(d)
def ols_fit(X,y):
    X1=np.column_stack([np.ones(len(X)),X]); beta=np.linalg.lstsq(X1,y,rcond=None)[0]; return beta
def ols_full(X,y):
    X1=np.column_stack([np.ones(len(X)),X]); XtXi=np.linalg.inv(X1.T@X1)
    beta=XtXi@X1.T@y; r=y-X1@beta; s2=r@r/(len(y)-X1.shape[1]); return beta,s2*XtXi,r
def mlogit(X,y,k,iters=300,lr=0.5,l2=1e-3):
    mu,sd=X.mean(0),X.std(0)+1e-9; Z=np.column_stack([np.ones(len(X)),(X-mu)/sd]); Y=np.eye(k)[y]; W=np.zeros((Z.shape[1],k))
    for _ in range(iters):
        S=Z@W; S-=S.max(1,keepdims=True); P=np.exp(S); P/=P.sum(1,keepdims=True)
        W-=lr*(Z.T@(P-Y)/len(Z)+l2*W)
    return W,mu,sd
def mprob(W,mu,sd,X):
    Z=np.column_stack([np.ones(len(X)),(X-mu)/sd]); S=Z@W; S-=S.max(1,keepdims=True); P=np.exp(S); return P/P.sum(1,keepdims=True)
gcode=d.Genre.map({g:i for i,g in enumerate(GEN)}).values.astype(float)
scode=d.Gender.map({g:i for i,g in enumerate(SEX)}).values.astype(float)
wks=d.Wks.values.astype(float); age=d.Age.values.astype(float); rank=d.Rank.values.astype(float)
mw,ma,mg,ms=np.isnan(wks),np.isnan(age),np.isnan(gcode),np.isnan(scode)
print(f"\nMI data: n={n}; missing Wks {mw.sum()}, Age {ma.sum()}, Genre {mg.sum()}, Gender {ms.sum()}")
def design(w,a,g,s,omit):
    cols=[rank]
    if omit!="w": cols.append(w)
    if omit!="a": cols.append(a)
    if omit!="g": cols+= [ (g==k).astype(float) for k in range(1,5)]
    if omit!="s": cols+= [ (s==k).astype(float) for k in range(1,3)]
    return np.column_stack(cols)
def impute_once():
    w,a,g,s=wks.copy(),age.copy(),gcode.copy(),scode.copy()
    # start: random draws from observed
    for arr,m in ((w,mw),(a,ma),(g,mg),(s,ms)):
        arr[m]=rng.choice(arr[~m],m.sum())
    for cycle in range(10):
        for name,arr,m,cat in (("w",w,mw,False),("a",a,ma,False),("g",g,mg,True),("s",s,ms,True)):
            X=design(w,a,g,s,name); obs=np.where(~m)[0]; mis=np.where(m)[0]
            bs=rng.choice(obs,len(obs))
            if not cat:
                beta=ols_fit(X[bs],arr[bs]); pred=np.column_stack([np.ones(n),X])@beta
                for i in mis:   # predictive mean matching, 5 donors
                    dn=obs[np.argsort(np.abs(pred[obs]-pred[i]))[:5]]; arr[i]=arr[rng.choice(dn)]
            else:
                k=5 if name=="g" else 3
                W,mu,sd=mlogit(X[bs],arr[bs].astype(int),k); P=mprob(W,mu,sd,X[mis])
                arr[mis]=[rng.choice(k,p=p) for p in P]
    return w,a,g,s
M=30; Q=[];U=[]
for _ in range(M):
    w,a,g,s=impute_once()
    X=np.column_stack([w,a,(s==1).astype(float),(g==2).astype(float),(g==3).astype(float)])
    beta,cov,_=ols_full(X,rank); Q.append(beta); U.append(np.diag(cov))
Q=np.array(Q);U=np.array(U); qb=Q.mean(0); ub=U.mean(0); bv=Q.var(0,ddof=1); T=ub+(1+1/M)*bv
lam=(1+1/M)*bv/T; dfo=(n-6+1)/(n-6+3)*(n-6)*(1-lam); dfm=(M-1)/lam**2
dfa=1/(1/dfm+1/dfo)
names=["Intercept","Wks","Age","Woman","Hip-Hop/Rap","New Wave/Indie Rock"]
print(f"Pooled over M={M} imputations (Rubin's rules), n={n}")
print(f"{'':22s}{'coef':>9s}{'SE':>8s}{'p':>8s}{'FMI':>7s}")
for i,nm in enumerate(names):
    print(f"{nm:22s}{qb[i]:9.3f}{np.sqrt(T[i]):8.3f}{t_2tail(abs(qb[i]/np.sqrt(T[i])),dfa[i]):8.4f}{lam[i]:7.2f}")

# ---------- 3. Out-of-sample validation (complete cases, same model as the ToolPak regression) ----------
rng2 = np.random.default_rng(424242)
c = pd.read_excel(xl, sheet_name="Clean Data"); c.columns = ["ID","Wks","Age","Genre","Gender","Rank"]
c = c.dropna().reset_index(drop=True)
Xc = np.column_stack([c.Wks, c.Age, (c.Gender=="Woman").astype(float),
                      (c.Genre=="Hip-Hop/Rap").astype(float), (c.Genre=="New Wave/Indie Rock").astype(float)])
yc = c.Rank.values.astype(float); N = len(c)
def split_eval(tr, te):
    beta = ols_fit(Xc[tr], yc[tr]); pred = np.column_stack([np.ones(len(te)), Xc[te]]) @ beta
    sse = ((yc[te]-pred)**2).sum(); sst = ((yc[te]-yc[tr].mean())**2).sum()
    return np.sqrt(sse/len(te)), np.sqrt(sst/len(te)), 1-sse/sst
print(f"\nOut-of-sample validation: {N} complete cases")
idx = rng2.permutation(N); k = int(round(0.7*N)); tr, te = idx[:k], idx[k:]
rm, rb, r2 = split_eval(tr, te)
print(f"Single 70/30 split (train {len(tr)}, test {len(te)}): model RMSE {rm:.2f}, baseline (train mean) RMSE {rb:.2f}, out-of-sample R2 {r2:.4f}")
R = []
for _ in range(1000):
    i = rng2.permutation(N); R.append(split_eval(i[:k], i[k:]))
R = np.array(R)
print(f"1000 random 70/30 splits: model RMSE mean {R[:,0].mean():.2f}, baseline RMSE mean {R[:,1].mean():.2f}, "
      f"out-of-sample R2 mean {R[:,2].mean():.4f} (2.5th-97.5th pct {np.percentile(R[:,2],2.5):.4f} to {np.percentile(R[:,2],97.5):.4f}); "
      f"share of splits where model beats baseline: {(R[:,2]>0).mean():.3f}")
# 5-fold cross-validation
f = rng2.permutation(N) % 5; se = 0.0; sb = 0.0
for j in range(5):
    tr_, te_ = np.where(f!=j)[0], np.where(f==j)[0]
    beta = ols_fit(Xc[tr_], yc[tr_]); pred = np.column_stack([np.ones(len(te_)), Xc[te_]]) @ beta
    se += ((yc[te_]-pred)**2).sum(); sb += ((yc[te_]-yc[tr_].mean())**2).sum()
print(f"5-fold CV: model RMSE {np.sqrt(se/N):.2f}, baseline RMSE {np.sqrt(sb/N):.2f}, out-of-sample R2 {1-se/sb:.4f}")
