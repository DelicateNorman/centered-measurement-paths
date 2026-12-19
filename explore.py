"""Exploratory real arithmetic for the weighted centered-word bound."""
import numpy as np

def get(k,n):
    m=k-1
    t=1/n
    N=min(k,n)
    j=np.arange(N)
    d=1+(m-2*j)*t
    off=np.sqrt((m-j[:-1])*t*(1-(1+j[:-1])*t))
    lam,bvec=np.linalg.eigh(np.diag(d)+np.diag(off,1)+np.diag(off,-1))
    L=lam[-1]
    lmax=min(m,n)
    a=np.zeros(lmax+1)
    b=np.zeros(lmax+1)
    a[-1]=1.
    b[-1]=1.
    for l in range(lmax,0,-1):
        b[l-1]=L*a[l]-(1-l*t)*b[l]
        a[l-1]=b[l-1]-(m-l+1)*t*a[l]
    assert abs(L*a[0]/b[0]-1)<1e-5
    w=a*b
    r=w.copy()
    for l in range(lmax-1,1,-1):
        r[l]+=(m-l)*t*(1-l*t)*r[l+1]
    return L,a,b,w,r

def check(k,n,detail=False):
    m=k-1
    t=1/n
    L,a,b,w,r=get(k,n)
    # Weighted sum of R_l; vector rows for sqrt(L_s), scaled by sqrt(r_(s+1)).
    lim=len(r)-2
    cost=np.zeros((lim,lim))
    g=np.zeros(lim)
    for s in range(1,lim):
        g*=np.sqrt(s*(m-s)*t*(1-t))
        g[s-1]+=1/np.sqrt(r[s+1])
        cost+=t*(m-s-1)*r[s+2]*np.outer(g,g)
    h=np.linalg.eigvalsh(cost)[-1] if cost.size else 0
    if detail: print(k,n,'max',h,'w',np.round(w[2:],4),'r',np.round(r[2:],4),cost)
    return h
if __name__=='__main__':
    for k in range(4,14):
        print(k,' '.join('%5.2f'%check(k,n) for n in (4,5,6,7,8,10,15,25,60,1000,1e6)))
    for k,n in [(5,22),(6,5),(7,4),(8,1000)]:
        check(k,n,True)
