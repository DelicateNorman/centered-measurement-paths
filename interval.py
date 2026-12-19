"""Rigorous parameter cover for the centered-products criterion."""
from functools import lru_cache
from flint import arb, ctx
from math import isqrt

if not __debug__:
    raise RuntimeError("assertions must be enabled")
ctx.prec=144
U=2**26

@lru_cache(None)
def top(r,v):
    # x=v/U. Exact positive-definiteness test on the leading minors of
    # U times (theta I - J), theta=w/U. Off-diagonal squares are integral.
    assert 0<=v and (r-1)*v**2<U**2
    def above(w):
        a,b=1,w
        if b<=0:return False
        for j in range(1,r+1):
            a,b=b,(w+2*j*v)*b-(r-j+1)*(U**2-(j-1)*v**2)*a
            if b<=0:return False
        return True
    left,right=0,(2*r+2)*U
    assert not above(left) and above(right)
    while right-left>1:
        c=(left+right)//2
        if above(c):right=c
        else:left=c
    return left,right

def interval(l,h):
    assert l<=h
    return arb(l).union(arb(h))/U

def criterion(r,fixed_k,v,w):
    x=interval(v,w)
    t=interval(top(r,w)[0],top(r,v)[1])
    y=x*x
    # fixed_k: m=r, n=M+1. Otherwise n=r+1, m=M.
    if fixed_k:
        u=y/(1+y)
        nL=1+y
    else:
        u=arb(1)/(r+1)
        nL=(r+1)*x
    h={}
    b={}
    d={}
    chi={}
    c=arb(0)
    worst=-999.
    for l in range(r,1,-1):
        q=t+2*l*x
        if l<r:
            q-=(r-l)*(1-l*y)/last
        if not q>0:return None
        z=x*q+1-(l-1)*y if fixed_k else q+(r+1-l)*x
        if l<r:
            fac=(r-l)*(1-(l-1)*y) if fixed_k else (1-l*y)*(r+1-l)
            z+=fac*h[l+1]/(last*last)
        if not z>0:return None
        h[l]=z
        chi[l]=1+(q*q/(r-l+1) if fixed_k else x*q*q/(1-(l-1)*y))/z
        if not chi[l]>0:return None
        if l<r:
            rat=h[l+1]/(last*last*z)
            d[l]=rat*((1+y) if fixed_k else (r+1)*y)
            b[l]=rat*((r-l)*(1+y) if fixed_k else (r+1)*(1-l*y))
        else:
            b[l]=d[l]=arb(0)
        last=q
    for l in range(r,1,-1):
        beta=d[l]+c-nL/h[l]
        if not beta<chi[l]*arb(97)/100:return None
        worst=max(worst,float((beta/chi[l]).upper()))
        if l>2:
            loss=max(arb(0), (beta/(1-beta/chi[l])).upper(), (b[l]+c-nL/h[l]).upper())
            s=l-1
            bottom=1+(r-1)*y+x*t
            if fixed_k:
                cap=(1+(s-1)*y+x*t)*(1+s*y+x*t)/((1+y)*bottom)
            else:
                cap=(t+(r+s-1)*x)*(t+(r+s)*x)/((r+1)*bottom)
            factor=min((s*(1-u)).upper(),cap.upper())
            c=(factor*b[l-1]*loss).upper()
    return worst

def cover(r,side,start=0,end=None,report=False):
    if end is None:end=isqrt(U**2//r)+1
    todo=[(start,end)]
    out=[]
    while todo:
        v,w=todo.pop()
        val=criterion(r,side,v,w)
        if val is not None:
            out.append((v,w,val))
        else:
            if w-v<=1:
                if report:print("unresolved",r,side,v,w)
                return None
            a=(v+w)//2
            todo.extend([(a,w),(v,a)])
    assert out[0][0]==start and out[-1][1]==end and all(j[1]==k[0] for j,k in zip(out,out[1:]))
    return out

if __name__=="__main__":
    from pathlib import Path
    import json
    result=[]
    for side,R in [(True,40),(False,4)]:
        for r in range(2,R+1):
            val=cover(r,side,report=True)
            assert val is not None
            print("fixed",("k" if side else "n"),r+1,len(val),round(max(z[2] for z in val),6))
            result.append([int(side),r,[[l,h,top(r,h)[0],top(r,l)[1]] for l,h,_ in val]])
    tri=[]
    for k in range(7,42):
        for n in range(6,k):
            l=isqrt(U**2//(k-1))
            h=l+1
            v=criterion(n-1,False,l,h)
            assert v is not None
            tri.append([k,n,l,h,top(n-1,h)[0],top(n-1,l)[1]])
    print("rays",len(result),"cells",sum(len(x[2]) for x in result),"triangle",len(tri))
    Path("cover.json").write_text(json.dumps(dict(unit=U,rays=result,triangle=tri),separators=(",",":"))+"\n")
