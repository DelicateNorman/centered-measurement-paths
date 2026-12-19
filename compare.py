"""Explore the improved Hermitian/skew loss, dropping the top square for k>n."""
from explore import get
import numpy as np

def improve(k,n,verbose=False):
    m=k-1
    u=1/n
    L,a,b,w,r=get(k,n)
    lim=int(min(k,n)-2)
    cost=np.zeros((lim,lim))
    g=np.zeros(lim)
    for s in range(1,lim):
        i=m-s-1
        g*=np.sqrt(s*(m-s)*u*(1-u))
        t=np.zeros(lim)
        t[s-1]=1/np.sqrt(r[s+1])
        if s==1:
            cost+=u*r[s+2]*np.outer(t,t)
        elif i>1:
            cost+=u*r[s+2]*(i/(i-1)*np.outer(t,t)+i*np.outer(g,g))
        else:
            cost+=u*r[s+2]*np.outer(g+t,g+t)
        g+=t
    if verbose:print(np.round(cost,3))
    return np.linalg.eigvalsh(cost)[-1] if cost.size else 0

if __name__=='__main__':
    for k in [5,6,7,8,9,10,12,16,20,32,70,500,10000]:
        print(k,' '.join('%5.2f'%improve(k,n) if min(k,n)<=18 else '  *  ' for n in (4,5,6,7,8,10,15,25,100,1000,1000000)))
    for k,n in [(8,10000),(500,6),(500,7)]:
        improve(k,n,True)
