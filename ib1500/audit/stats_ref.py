import math
def _betacf(a,b,x):
    MAXIT=500; EPS=3e-16; FPMIN=1e-300
    qab=a+b; qap=a+1; qam=a-1; c=1.0; d=1-qab*x/qap
    if abs(d)<FPMIN: d=FPMIN
    d=1/d; h=d
    for m in range(1,MAXIT+1):
        m2=2*m; aa=m*(b-m)*x/((qam+m2)*(a+m2)); d=1+aa*d
        if abs(d)<FPMIN: d=FPMIN
        c=1+aa/c
        if abs(c)<FPMIN: c=FPMIN
        d=1/d; h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2)); d=1+aa*d
        if abs(d)<FPMIN: d=FPMIN
        c=1+aa/c
        if abs(c)<FPMIN: c=FPMIN
        d=1/d; de=d*c; h*=de
        if abs(de-1)<EPS: break
    return h
def betai(a,b,x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))
    if x<(a+1)/(a+b+2): return bt*_betacf(a,b,x)/a
    return 1-bt*_betacf(b,a,1-x)/b
def t_2tail(t,df): return betai(df/2,0.5,df/(df+t*t))
def f_sf(f,d1,d2): return betai(d2/2,d1/2,d2/(d2+d1*f))
def chi2_sf(x,k):
    a=k/2; x=x/2
    if x<a+1:
        ap=a; s=1/a; d=s
        for _ in range(2000):
            ap+=1; d*=x/ap; s+=d
            if abs(d)<abs(s)*1e-16: break
        return 1-s*math.exp(-x+a*math.log(x)-math.lgamma(a))
    b=x+1-a; c=1e300; d=1/b; h=d
    for i in range(1,2000):
        an=-i*(i-a); b+=2; d=an*d+b; d=1e-300 if abs(d)<1e-300 else d
        c=b+an/c; c=1e-300 if abs(c)<1e-300 else c
        d=1/d; de=d*c; h*=de
        if abs(de-1)<1e-16: break
    return math.exp(-x+a*math.log(x)-math.lgamma(a))*h
def t_crit(df,p=0.975):
    lo,hi=0,50
    for _ in range(200):
        mid=(lo+hi)/2
        if 1-t_2tail(mid,df)/2<p: lo=mid
        else: hi=mid
    return (lo+hi)/2
if __name__=="__main__":
    print(round(t_2tail(-2.0527789,276),5), "expect 0.04104")
    print(round(chi2_sf(31.2499,12),5),"expect 0.00180")
    print(round(chi2_sf(4.563989,3),5),"expect 0.20665")
    print(round(t_2tail(19.2589,498.39),3)," ~0")
    print(round(t_crit(100,0.975),3),"expect 1.984")
