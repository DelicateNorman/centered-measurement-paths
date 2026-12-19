"""Mutation controls for the rational verifier."""
import json
from copy import deepcopy
from pathlib import Path
from verify import test,verify,U

a=json.loads(Path("cover.json").read_text())
def reject(f,reason):
    try:f()
    except ValueError as e:
        if str(e)!=reason: raise
        print("rejected:",e)
        return
    raise AssertionError(reason)
b=deepcopy(a)
b["rays"].pop()
reject(lambda:verify(b),"ray list")
b=deepcopy(a)
b["rays"][0][2][1][0]+=1
reject(lambda:verify(b),"gap")
b=deepcopy(a)
b["rays"][0][2].pop()
reject(lambda:verify(b),"uncovered endpoint")
side,r,cells=a["rays"][38]
if (side,r)!=(1,40):raise AssertionError()
x,y,g,h=cells[0]
for t in [(x,y,g//2,g),(x,y,h,2*h)]:
    reject(lambda:test(side,r,t),"eigenvalue")
reject(lambda:test(side,r,(x,U,g,h)),"domain")
# This combines valid endpoint bounds on one large range,
# but drops subdivisions needed by the positive-pivot proof.
reject(lambda:test(side,r,(x,cells[-1][1],cells[-1][2],h)),"nonpositive lower minor")
# A cell at (42,350), outside the claimed range. Its root bounds
# pass the minors, but fail the sufficient scalar transfer criterion.
reject(lambda:test(1,41,(3592255,3592256,759644935,759644945)),"strict pivot")
print("7 mutations and 1 out-of-range control rejected")
