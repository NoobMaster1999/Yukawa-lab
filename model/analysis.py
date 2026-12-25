"""Reproduce the tables using Python 3.10+ and the standard library.
Masses are in MeV, atomic energies are in eV. No random sampling.
Sources and scope are described in README.md.
"""
from math import log, exp, expm1, log1p, sqrt, fsum, isclose
from pathlib import Path
import csv

P, N, D, M = 938.27208943, 939.56542194, 1875.61294500, 0.51099895069
ALPHA = 7.2973525643e-3
V = 246000.0  # convention, rounded, in MeV
A, C = 2*P-D, N-P
def yuk(m):
    return sqrt(2)*m/V
def H(m,r=1):
    return 5e5*(ALPHA*r)**2*P*m/(P+m)
def floor(E,r):
    k = E/(5e5*(ALPHA*r)**2)
    return k/(1-k/P) if k<P else float('inf')
def span(l,u,p):
    if l>=u: return 0.
    if p==0: return log(u/l)
    return (u/M)**p*(-expm1(p*log(l/u)))/p
def weight(E,u,p=0,n=1024,lo=.2,hi=2.):
    """Composite Simpson on the non-empty part of the log-alpha interval."""
    assert E>0 and 0<lo<hi and n>0 and n%2==0 and u>0
    a=max(log(lo),.5*log(E/H(u)))
    b=log(hi)
    if a>=b: return 0.
    h=(b-a)/n
    return h/3*fsum((1 if j in (0,n) else 4 if j%2 else 2)
                     *span(floor(E,exp(a+j*h)),u,p) for j in range(n+1))
def rank(E,u,p=0,**opts):
    den=weight(E,u,p,**opts)
    if not den: raise ValueError('empty selection')
    return weight(E,min(M,u),p,**opts)/den
def linear(E,u,lo=.2,hi=2.):
    """Exact integral in dm dln r, including clipped intervals."""
    B=E/(5e5*ALPHA**2)
    a=max(lo,sqrt(E/H(u)))
    if a>=hi: return 0.
    return u*log(hi/a)-P/2*(log1p(-B/(P*hi**2))-log1p(-B/(P*a**2)))
def root(f,a,b):
    assert f(a)>0>f(b)
    for _ in range(60):
        mid=(a+b)/2
        if f(mid)>0: a=mid
        else: b=mid
    return (a+b)/2
def critical(lo=.2,hi=2.):
    t=2*log(hi/lo)*(2*M-A)/P
    e=5e5*ALPHA**2*P*expm1(t)/(exp(t)/lo**2-1/hi**2)
    assert floor(e,lo)<M
    return e
def table(name,keys,rows):
    with Path(__file__).with_name(name).open('w',newline='',encoding='utf-8') as file:
        out=csv.writer(file)
        out.writerow(keys.split())
        out.writerows(rows)
def verify():
    assert __debug__, 'Run without -O'
    assert M<A<C and A-1.1<0<A+1.1 and 1.1-C<0
    assert abs(A-M-.420)<.001 and abs(A+M-1.442)<.001
    assert abs(H(M)-13.598433)<.001
    assert abs(P/M-1836.152673426)<.00001
    assert abs(1/ALPHA-137.035999177)<1e-6
    assert weight(200,C)==0 and span(1,1,0)==0
    err=diff=0
    for E in [.00023,.01,.1,critical(),1,3,10]:
        for r in [.2,.5,1,2]:
            assert isclose(H(floor(E,r),r),E,rel_tol=1e-12)
        for u in [A,C]:
            for p in [0,1]:
                f=rank(E,u,p)
                diff=max(diff,abs(f-rank(E,u,p,n=2048)))
                if p==1: err=max(err,abs(f-linear(E,M)/linear(E,u)))
                assert 0<f<1
    assert err<1e-9 and diff<1e-9
    assert abs(rank(critical(),A,1)-.5)<1e-10
    assert floor(.1,.2)<M*M/C and M/C<.5
    assert rank(.1,A,1)>.5>rank(.1,C,1)
    print('All checks passed. Max CDF error vs exact linear integral',err,
          'max CDF change on doubling panels',diff)
def main():
    verify()
    print('A,C,pp,pep,EC',A,C,A-M,A+M,M-C)
    print('Yukawas',list(map(yuk,[M,A,C])),'ratios',A/M,C/A,'H',H(M))
    print('box',log(10)*log(5.35e-6/2e-8)*log(3.8e6/137),log(2e-8/2.9e-6),log(5.35e-6/2.9e-6),2.9e-6*exp(-5.67))
    print('lower limits',floor(.1,.2),floor(.1,2),yuk(floor(.1,1)),yuk(floor(.00023,1)))
    print('universal cutoffs log,linear',H(M*M/C,.2),H(2*M-A,.2),'max linear',M/C)
    print('log min',span(floor(.1,.2),M,0)/span(floor(.1,.2),C,0))
    rows=[]
    for lo,hi in [(.2,2),(.5,1.5),(.9,1.1)]:
        print('alpha',lo,hi,'critical eV',critical(lo,hi))
        for E in [.00023,.01,.1,critical(lo,hi),1,3,10]:
            for name,u in [('pp',A),('no_free_capture',C)]:
                vals=[weight(E,u,lo=lo,hi=hi)]+[rank(E,u,p,lo=lo,hi=hi) for p in (0,1)]
                rows.append([lo,hi,E,name,*vals])
                if lo==.2 or E==.1: print(rows[-1])
    table('ranks.csv','r_min r_max cutoff_eV screen log_area rank_log rank_linear',rows)
    table('thresholds.csv','m_MeV y_e mp_over_m H_eV_at_r1 Qpp_MeV Qpep_MeV Qec_MeV',
          ([m,yuk(m),P/m,H(m),A-m,A+m,m-C] for m in [M,A,1.1,C]))
    table('curves.csv','p pp_cdf capture_cdf',
          ([j/100,rank(.1,A,j/100),rank(.1,C,j/100)] for j in range(151)))
    for u in [A,C]:
        print('critical p',root(lambda p:rank(.1,u,p)-.5,0,2))
if __name__=='__main__': main()
