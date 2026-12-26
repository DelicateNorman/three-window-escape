"""Rational lower bounds with one free phase."""
from verify import residues, F, integral, need


def profile(s,w):
    return sum(p*integral([F(0),F(j,s)],[F(0),w],True) for j,p in enumerate(residues(s)))


if __name__=="__main__":
    for s in (1,2,3):
        low=min(profile(s,F(i,500)) for i in range(500 if s==1 else 0,1001))
        need(low>F(27,100)+F(3,1000))
        print("axis grid",s,"lower millionths",int(10**6*low))
