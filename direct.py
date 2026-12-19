"""Small dense tests of the identities, independent of the interval cover."""
from itertools import combinations,permutations,product
from math import factorial
import numpy as np

def dag(M):
    return np.swapaxes(M.conj(),-1,-2)
def norm(A):
    return float((abs(A)**2).sum()/A.shape[-1])
def check(x,y):
    assert np.allclose(x,y,rtol=2.e-9,atol=4.e-10),(x,y)

def run(k,n,q,rng):
    m=k-1
    r=min(k,n)-1
    d=n*q
    u=1/n
    E=np.eye(d,dtype=complex)
    # Generate independent PVMs, not necessarily unbiased.
    V=[]
    for _ in range(k):
        U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        V.append(np.array(np.hsplit(U,n)))
    V=np.array(V)[np.arange(k)[None,:],np.array(list(product(range(n),repeat=k)))].swapaxes(0,1)
    P=V@dag(V)
    X=P-u*E
    T=np.concatenate(list(V),axis=-1)
    gram=dag(T)@T
    # Solve the rectangular eigenvalue recurrence directly in unscaled coordinates.
    J=np.diag([1+(m-2*l)*u for l in range(r+1)])
    for l in range(r):
        J[l+1,l]=1
        J[l,l+1]=(m-l)*u*(1-(l+1)*u)
    eig,vec=np.linalg.eig(J)
    i=np.argmax(eig.real)
    lam=eig[i].real
    b=list((vec[:,i]/vec[0,i]).real)
    a=[b[0]/lam]+[(b[j]+(1-(j+1)*u)*(b[j+1] if j<r else 0))/lam for j in range(r+1)]
    if r<m:b.append(a[-1])
    # Symmetrized products by direct permutations.
    B={0:E}
    for l in range(1,min(m,r+1)+1):
        for D in combinations(range(k),l):
            terms=[]
            for perm in permutations(D):
                M=X[perm[0]]
                for i in perm[1:]:
                    M=M@X[i]
                terms.append(M)
            B[sum(1<<i for i in D)]=sum(terms)
    N=len(gram)
    def inner(A,B):
        return float(np.vdot(A,B).real/(N*d))
    labels=range(k)
    # Each setting's projectors at all outcomes extracted without averages.
    orig=[]
    for i in labels:
        orig.append(P[i,np.arange(n)*n**(k-i-1)])
    H={}
    R={}
    for D in B:
        if not D or D.bit_count()>r:continue
        for i in labels:
            if (D>>i)&1:continue
            def pinch(A):
                return sum(Q@A@Q for Q in orig[i])
            H[i,D]=pinch(B[D])
            R[i,D]=sum(pinch(B[A])@B[D-A] for A in B if A and (D&A)==A)
    # For non-extremal examples use their actual maximum in the propagation test.
    cap=float(np.max(np.linalg.eigvalsh(gram)))
    anchor_gain=0
    total=0
    terminal=0
    size_errors=[]
    for anchor in labels:
        blocks=[0]*k
        blocks[anchor]=a[0]*np.eye(q)
        sets=[A for A in B if not A&(1<<anchor)]
        rem=[i for i in labels if i!=anchor]
        for j in rem:
            U=sum(a[A.bit_count()+1]*B[A] for A in sets if A.bit_count()<=r and not A&(1<<j))
            blocks[j]=dag(V[j])@U@V[anchor]
        trial=np.concatenate([np.broadcast_to(M,(N,q,q)) for M in blocks],axis=1)
        res=lam*trial-gram@trial
        excess=(norm(T@trial)-lam*norm(trial))/N
        W=np.zeros(m+1)
        W[0]=1
        L=np.zeros(m+1)
        G=np.zeros(m+1)
        C=np.zeros(m+1)
        Df=np.zeros(m+1)
        for A in sets:
            if not A:continue
            l=A.bit_count()
            W[l]+=inner(B[A],B[A])
            if l>r:continue
            for i in rem:
                if A&(1<<i):continue
                L[l]+=inner(H[i,A],H[i,A])
                G[l]+=inner(R[i,A],R[i,A])
                Df[l+1]+=inner(B[A],R[i,A])
                for j in rem:
                    if j!=i and not A&(1<<j):C[l]+=inner(dag(R[i,A]),R[j,A])
        for s in range(2,r):
            delta=sum(inner(R[i,A]-H[i,A],R[i,A]-H[i,A])
                       for A in sets if A.bit_count()==s for i in rem if not A&(1<<i))
            assert delta<=(m-s)*u*min(s*(1-u),(cap-(k-s+1)*u)*(cap-(k-s)*u)/(cap-2*u))*G[s-1]+1e-9
        for l in range(1,min(m,r+1)+1):
            check(W[l],(m-l+1)*u*(1-l*u)*W[l-1]+u*Df[l])
            if l>=2:
                check(Df[l],L[l-1]+(m-l+1)*u*(1-(l-1)*u)*Df[l-1]+u*C[l-2])
        val=u*sum(a[l]*b[l]*Df[l] for l in range(2,r+1))
        if r<m:val+=W[r+1]*b[r+1]**2
        check(excess,val)
        residual=norm(res)/N
        ar=norm(res[:,anchor*q:(anchor+1)*q])/N
        anchor_gain+=ar
        total+=sum(b[l]**2*L[l]/(m-l) for l in range(1,r) if m>l)
        expected=ar+u*sum(b[l]**2*G[l-1] for l in range(2,r+1))
        if r<m:expected+=u*b[r+1]**2*(G[r]+(m-r-1)*W[r+1])
        check(residual,expected)
        terminal+=sum(b[l]**2*inner(H[anchor,A],H[anchor,A]) for A in sets
                      if (l:=A.bit_count())==r)
        if r<m:
            terminal+=sum(b[r+1]**2*inner(sum(Q@B[A]@Q for Q in orig[anchor]),
                                      sum(Q@B[A]@Q for Q in orig[anchor]))
                          for A in sets if A.bit_count()==r+1)
        size_errors.append(abs(excess-val))
    # Dropping supports of size >=r is allowed.
    check(anchor_gain,total+terminal)
    assert anchor_gain+1e-10>=total>=0
    if r==1:assert total==0
    else:assert total>0
    print(k,n,q,"strings",N,"max discrepancy %.3g"%max(size_errors),"anchor",round(anchor_gain,5),round(total,5))

if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    rng=np.random.default_rng(1037)
    for k,n,q in [(4,3,2),(5,4,1),(5,3,2),(4,5,1),(5,2,2),(6,3,1)]:
        run(k,n,q,rng)
