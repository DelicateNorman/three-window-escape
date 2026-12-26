"""Fixed-width tail via summing periodic families, separate from the cell checks."""
import numpy as np


def weights(n):
    p=np.arange(n+1)
    m=np.ones(n+1,dtype=np.int64)
    for j in range(2,n+1):
        if p[j]!=j:
            continue
        p[j::j]-=p[j::j]//j
        m[j::j]*=-1
        m[j*j::j]=0
    return (p[1:]-m[1:])/np.arange(1,n+1)


def tail(n):
    q=np.arange(1,n+1)
    t=q/n
    h=weights(n)
    def cost(*points):
        y=np.sort(np.array(points)%1,axis=0)
        gaps=np.diff(np.vstack([np.zeros(n),y,np.ones(n)]),axis=0)
        return np.pi**2/(2*n)*np.dot(h,(np.maximum(gaps-t,0)**2).sum(axis=0))
    alt=q%2/2
    return np.array([cost(alt),cost(alt+(3-np.sqrt(5))/2*t),
                     cost(q%3/3,(2*q)%3/3),cost(1.41776957129432*t,alt+1.10355810897217*t)])


if __name__=="__main__":
    for n in (1000,10000,100000,1000000):
        x=tail(n)
        print("inverse width",n,*(f"{z:.9f}" for z in x))
    assert np.max(abs(x-[.5,.5*(1-(3-np.sqrt(5))/6),1/3,.259657834810478]))<1e-4
