from explore import get
import numpy as np

def val(k,n,Herm=True,gain=True,simple=True,details=False):
    u=1/n
    m=k-1
    la,a,b,w,r=get(k,n)
    end=int(min(k,n))-2
    carry=0.
    worst=0.
    for s in range(end,0,-1):
        h=r[s+1]+(b[s]**2/(la*u*(m-s)) if gain else 0.)
        H=0 if s==end else u*r[s+2]
        B=b[s+1]**2/(la if simple else min(la,k*(la-1)))-carry
        j=m-s-1
        beta=(H-B)/h
        worst=max(worst,beta)
        if details: print(s, round(beta,5),round((j*H-B)/h,5), 'raw', round(B/h,3),round(r[s+1]/h,3))
        if beta>=1:return beta
        carry=max(0.,j*H-B,h*beta/(1-beta))*s*(m-s)*u*(1-u)
    return worst
if __name__=='__main__':
    for k in range(22,34):
        print(k,' '.join('%5.2f'%min(9.99,val(k,n)) for n in [k,k*2,100,300,500,1000,5000,10000,1000000]))
    for n in [5,6,7,8]:
        print(n,' '.join('%5.2f'%min(9.99,val(k,n))for k in [n,30,60,120,250,500,1000,10000,1000000]))
    val(30,10000,details=True)
