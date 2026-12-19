"""Independent certificate verifier: Python integer minors, rational monotone bounds.
No call to the cover generator or to any numerical library."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json, sys

U=2**26
P=10**24

def need(x,reason):
    if not x:raise ValueError(reason)

def up(x):
    return F(-((-x*P)//1),P)

def down(x):
    return F((x*P)//1,P)

def trailing(r,x,t):
    # U*(t/U I - J(x/U)); rows indexed by j=0,...,r
    v=[0]*(r+2)
    v[r+1]=1
    for j in range(r,-1,-1):
        v[j]=(t+2*j*x)*v[j+1]
        if j<r:
            v[j]-=(r-j)*(U*U-j*x*x)*v[j+2]
    return v

def test(side,r,row):
    need(len(row)==4 and all(type(a)==int for a in row),"bad cell")
    i,j,g,h=row
    need(0<=i<j and (r-1)*j*j<U**2 and 0<g<h,"domain")
    need(trailing(r,j,g)[0]<=0 and min(trailing(r,i,h))>0,"eigenvalue")
    # Mixed corners enclose all pivots since both independent variables increase them.
    lo=trailing(r,i,g)
    hi=trailing(r,j,h)
    need(min(lo[2:])>0 and min(hi[2:])>0,"nonpositive lower minor")
    a,b=F(i,U),F(j,U)
    t,T=F(g,U),F(h,U)
    w,W=a*a,b*b
    A,B={},{}
    price,weight,gain,base={},{},{},{}
    for l in range(r,1,-1):
        q0=down(F(lo[l],U*lo[l+1]))
        q1=up(F(hi[l],U*hi[l+1]))
        need(0<q0<=q1,"pivots")
        if side:
            amin=1+a*q0-(l-1)*W
            amax=1+b*q1-(l-1)*w
            low=(r-l)*(1-(l-1)*W)
            high=(r-l)*(1-(l-1)*w)
        else:
            amin=q0+(r+1-l)*a
            amax=q1+(r+1-l)*b
            low=(r+1-l)*(1-l*W)
            high=(r+1-l)*(1-l*w)
        if l<r:
            amin+=low*A[l+1]/(Q1*Q1)
            amax+=high*B[l+1]/(Q0*Q0)
        A[l],B[l]=down(amin),up(amax)
        need(0<A[l]<=B[l],"weight")
        above=B[l+1]/(Q0**2*A[l]) if l<r else F(0)
        if side:
            base[l]=down((1+w)/B[l])
            gain[l]=down(1+q0*q0/((r-l+1)*B[l]))
            price[l]=up(above*(1+W))
            weight[l]=up(above*(1+W)*(r-l))
        else:
            base[l]=down((r+1)*a/B[l])
            gain[l]=down(1+a*q0*q0/((1-(l-1)*w)*B[l]))
            price[l]=up(above*(r+1)*W)
            weight[l]=up(above*(r+1)*(1-l*w))
        Q0,Q1=q0,q1
    carry=F(0)
    result=F(0)
    for l in range(r,1,-1):
        e=price[l]+carry-base[l]
        need(100*e<97*gain[l],"strict pivot")
        result=max(result,e/gain[l])
        if l==2:break
        j=l-1
        pay=up(max(F(0),weight[l]+carry-base[l],e*gain[l]/(gain[l]-e)))
        den=1+(r-1)*w+a*t
        if side:
            cap=(1+(j-1)*W+b*T)*(1+j*W+b*T)/((1+w)*den)
            elementary=F(j)/(1+w)
        else:
            cap=(T+(r+j-1)*b)*(T+(r+j)*b)/((r+1)*den)
            elementary=F(j*r,r+1)
        carry=up(pay*weight[l-1]*min(cap,elementary))
    return result

def verify(data):
    need(data["unit"]==U,"units")
    rays=data["rays"]
    need([(v[0],v[1]) for v in rays]==[(s,r) for s,R in [(1,40),(0,4)] for r in range(2,R+1)],"ray list")
    count=0
    worst=F(0)
    for side,r,rows in rays:
        need(type(r)==type(side)==int,"parameters")
        start=0
        for row in rows:
            need(row[0]==start,"gap")
            worst=max(worst,test(side,r,row))
            start=row[1]
            count+=1
        need(start**2*r>=U**2,"uncovered endpoint")
    tri=data["triangle"]
    need([(v[0],v[1]) for v in tri]==[(k,n) for k in range(7,42) for n in range(6,k)],"triangle")
    for k,n,*row in tri:
        need(type(k)==type(n)==int and row[0]**2*(k-1)<=U**2<=row[1]**2*(k-1),"missing pair")
        worst=max(worst,test(0,n-1,row))
    print("rays",len(rays),"cells",count,"finite pairs",len(tri))
    print("all pivots verified; maximum upper ratio, rounded up to ppm:",-((-worst*10**6)//1))

if __name__=="__main__":
    verify(json.loads(Path(sys.argv[1]).read_text()))
