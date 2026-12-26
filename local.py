"""Certify the stationary point of the displayed rational objective."""
from flint import arb as R, ctx
import sympy as S
from verify import need, F, score

ctx.prec=200
A,B=S.symbols("A B")
p=1+A-B
q=1-A+B
even=1/(1+A)+(B-1)**2/(A**2*p)
odd=(1/p+1/(1+B)+(A-1)**2/(B**2*q))/8-(3*A-2*B-2)**3/(8*A**2*q*(1+B))
objective=(even+2*odd)/3


def ball(v):
    return R(int(v.p))/int(v.q)


def evaluate(poly,x,y):
    # Evaluate the separate integer terms without conversion to machine floats.
    if poly.is_Number:
        return ball(poly)
    if poly == A:
        return x
    if poly == B:
        return y
    if poly.is_Add:
        return sum(evaluate(t,x,y) for t in poly.args)
    if poly.is_Mul:
        v=R(1)
        for t in poly.args:
            v*=evaluate(t,x,y)
        return v
    if poly.is_Pow and poly.exp.is_Integer:
        return evaluate(poly.base,x,y)**int(poly.exp)
    raise ValueError("unknown expression")


def run():
    for i in range(3):
        for j in range(3):
            a,b=14177+i,11035+j
            rational=objective.subs({A:S.Rational(a,10000),B:S.Rational(b,10000)})
            need(F(int(rational.p),int(rational.q))==score([2,0,1,10000,a,b]))
    d1=objective.diff(A)
    d2=objective.diff(B)
    def hess(x,y):
        l,m,n=[evaluate(e,x,y) for e in (d1.diff(A),d1.diff(B),d2.diff(B))]
        return l,m,n
    a=R("1.41776957129432055250978711052581117026523")
    b=R("1.10355810897216778571879821047313916763061")
    lo,off,hi=hess(R("1.4178","0.0001"),R("1.1036","0.0001"))
    det=lo*hi-off**2
    need(lo>0 and det>0 and det/(lo+hi)>R("0.04"))
    da,db=[evaluate(v,a,b) for v in (d1,d2)]
    need(abs(da)+abs(db)<R("1e-38"))
    # Strong convexity puts the minimizer inside the tiny ball around (a,b).
    x=a+R(0,"1e-34")
    y=b+R(0,"1e-34")
    result=evaluate(objective,x,y)
    need(R("0.25965783481047799776")<result<R("0.25965783481047799777"))
    print("positive curvature and nine exact checks passed")
    print("trial minimum",result.str(26))


if __name__=="__main__":
    run()
