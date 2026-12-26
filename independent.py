from fractions import Fraction as F
from itertools import permutations
import random
import sympy as S
from verify import score,verify

def weight(s,r):
    return sum(F(int(S.mobius(d)),d) for d in S.divisors(s) if r%d==0)

def direct(test):
    s,i,j,d,r,u=test
    v=[F(0),F(r,d),F(u,d)]
    answer=den=0
    for l in range(s):
        a=[F(0),F(l*i,s),F(l*j,s)]
        cuts={F(0),F(1)}
        for p,q in permutations(range(3),2):
            A=a[p]-a[q]
            for h in (0,1):
                B=v[p]-v[q]-h
                if B:
                    for m in range(int(min(A,A+B))-2,int(max(A,A+B))+3):
                        t=(m-A)/B
                        if 0<t<1:cuts.add(t)
        def profile(t):
            x=sorted(set((y+t*z)%1 for y,z in zip(a,v)))
            x.append(x[0]+1)
            return sum(max(0,q-p-t)**2 for p,q in zip(x,x[1:]))
        cuts=sorted(cuts)
        cost=sum((y-x)*(profile(x)+4*profile((x+y)/2)+profile(y))/2 for x,y in zip(cuts,cuts[1:]))
        w=weight(s,l)
        answer+=w*cost
        den+=w
    return answer/den
random.seed(912)
num=0
for s in range(1,14):
    for j in range(10):
        test=[s,random.randrange(s),random.randrange(s),random.randint(1,7),random.randint(-11,11),random.randint(-11,11)]
        try:expected=score(test)
        except ValueError:continue
        value=direct(test)
        assert value==expected
        num+=1
print("exact independent cost agreement",num)
for q in ([2,0,1,10000,14178,11036],[2,1,0,10000,11036,14178],[6,3,0,10000,11036,14178],[1,0,0,1,0,0],[2,True,0,1,0,1]):
    try:verify(q)
    except ValueError:continue
    raise ValueError("unexpected improvement")
print("rejected malformed record, inadmissible record and three near misses")
