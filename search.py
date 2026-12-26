import numpy as np
from math import gcd
from scipy.optimize import minimize,differential_evolution

def masses(s):
  p=[i for i in range(2,s+1) if s%i==0 and all(i%j for j in range(2,i))]
  w=np.array([np.prod([1.-1/t for t in p if j%t==0]) for j in range(s)])
  return w/w.sum()

def fun(s,i,j,N=256):
  t=np.arange(.5,N)/N
  w=masses(s)
  c=np.arange(s)[:,None]/s
  u=(c*i)%1
  v=(c*j)%1
  def f(x):
    a=x[0]
    b=x[1]
    if (i==0 and abs(a)<1) or (j==0 and abs(b)<1) or (i==j and abs(a-b)<1):return 1
    l,h=(u+t*a)%1,(v+t*b)%1
    d=np.maximum(np.minimum(l,h)-t,0)**2+np.maximum(abs(l-h)-t,0)**2+np.maximum(1-np.maximum(l,h)-t,0)**2
    return 3*w@d.mean(axis=1)
  return f
if __name__=='__main__':
  for s in range(1,19):
    best=(1,None)
    seen=set()
    for i in range(s):
      for j in range(i,s):
        if gcd(i,gcd(j,s))!=1 or (i,j) in seen:continue
        for u in [0,i,j]:
          for h in range(s):
            if gcd(h,s)==1:
              a=sorted([((v-u)*h)%s for v in [0,i,j]])
              seen.add(tuple(a[1:]))
        f=fun(s,i,j,100)
        ans=differential_evolution(f,[(-2.8,2.8)]*2,popsize=8,seed=123,maxiter=24,tol=.0001)
        v=fun(s,i,j,2048)(ans.x)
        if v<best[0]:best=(v,(i,j,ans.x))
    print(s,best,flush=True)
