from explore import get
import numpy as np

def check(k,n,show=False):
    u=1/n
    m=k-1
    la,a,b,w,r=get(k,n)
    end=int(min(k,n))-2
    carry=0
    worst=0
    for s in range(end,0,-1):
        h=r[s+1]
        H=0 if s==end else u*r[s+2]
        B=b[s+1]**2/min(la,k*(la-1))-carry
        j=m-s-1
        beta=(H-B)/h
        worst=max(worst,beta)
        if show: print('s',s,'beta',beta,'skew',(j*H-B)/h,'cost',carry/h,'B',B/h,'H',H/h)
        if beta>=1:return beta
        carry=max(0.,j*H-B,h*beta/(1-beta))*s*(m-s)*u*(1-u)
    return worst

if __name__=='__main__':
    for k in [5,6,7,8,9,10,12,14,16,20,32,70,500,10000]:
        print(k,' '.join('%4.2f'%min(9.99,check(k,n)) if min(k,n)<=18 else ' *  ' for n in (4,5,6,7,8,10,15,25,100,400,1000,10000,100000)))
    for k,n in [(22,100),(30,5),(130,6),(5000,7)]:
        print(k,n)
        check(k,n,True)
