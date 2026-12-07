"""Exact finite C4 census. No third party packages; characteristic zero."""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
P=tuple(sorted([tuple(2*int(k==i) for k in range(4)) for i in range(4)]+[tuple(int(k==i)+s*int(k==j) for k in range(4)) for i,j in combinations(range(4),2) for s in (-1,1)]))
R=P+tuple(tuple(-v for v in r) for r in P); index={r:i for i,r in enumerate(R)}; ALL=(1<<16)-1
add=lambda a,b:tuple(x+y for x,y in zip(a,b))
triples=[(1<<i,1<<j,1<<index[add(a,b)]) for i,a in enumerate(P) for j,b in enumerate(P[:i]) if add(a,b) in index]
closed={s for s in range(1<<16) if all(not(s&a and s&b) or s&c for a,b,c in triples)}
W=[]
for perm in permutations(range(4)):
 for signs in product((-1,1),repeat=4):
  W.append(tuple(index[tuple(signs[k]*r[perm[k]] for k in range(4))] for r in R))
def image(s,w):
 ans=0
 while s:
  b=s&-s;s-=b;ans|=1<<w[b.bit_length()-1]
 return ans
chambers={image(ALL,w) for w in W};two_flags={ALL&x for x in chambers}
assert len(W)==len(chambers)==384
sumroot={(i,j):index[a] for i in range(32) for j in range(i) if (a:=add(R[i],R[j])) in index}
def subsystem(s):
 t=s|(s<<16)
 while True:
  t0=t
  inds=[i for i in range(32) if t>>i&1]
  for i,j in combinations(inds,2):
   k=sumroot.get((max(i,j),min(i,j)))
   if k is not None:t|=1<<k
  if t==t0:return t
ranks={}
def rank(s):
 if s in ranks:return ranks[s]
 rows=[[Fraction(x) for x in P[i]] for i in range(16) if s>>i&1];ans=0
 for c in range(4):
  k=next((k for k in range(ans,len(rows)) if rows[k][c]),None)
  if k is None:continue
  rows[ans],rows[k]=rows[k],rows[ans];p=rows[ans][c];rows[ans]=[x/p for x in rows[ans]]
  for j in range(ans+1,len(rows)):
   p=rows[j][c];rows[j]=[a-p*b for a,b in zip(rows[j],rows[ans])]
  ans+=1
 ranks[s]=ans;return ans
simple=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,0,2)]
radicals=[]
for levi in range(15):
 support=sum(1<<index[r] for i,r in enumerate(simple) if levi>>i&1)
 radicals.append(ALL&~subsystem(support))
unseen=set(closed);counts=Counter();totals=Counter();residual=[];records=[]
while unseen:
 s=min(unseen);orb={image(s,w) for w in W};positive=orb&closed;unseen-=positive
 sub=subsystem(s);comp=min((ALL^a).bit_count()-rank(ALL^a) for a in positive)
 if sub!=(1<<32)-1:method='proper_subsystem'
 elif comp<=1:method='complexity_le_one'
 elif positive&two_flags:method='two_chambers'
 else:method='residual'
 rec={'mask':s,'size':s.bit_count(),'orbit_positive':len(positive),'minimal_complexity':comp,'method':method,'roots':[P[i] for i in range(16) if s>>i&1]}
 if method=='residual':
  induced=next(((a,rad) for a in positive for rad in radicals if a&rad==rad),None)
  rec['parabolic_induction']=induced
  residual.append(rec)
 counts[method]+=1;totals[method]+=len(positive);records.append(rec)
report={'positive_roots':P,'closed_sets':len(closed),'weyl_order':len(W),'orbit_count':len(records),'classes_by_first_criterion':dict(counts),'sets_by_first_criterion':dict(totals),'residual_size_distribution':dict(Counter(x['size'] for x in residual)),'parabolically_induced_residual_classes':sum(x['parabolic_induction'] is not None for x in residual),'residual':residual,'all_classes':records}
out=Path(__file__).with_name('census.json');out.write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k not in ('residual','all_classes','positive_roots')},indent=2),flush=True)
# Audit every proper subsystem: its irreducible components have rank at most 3.
proper_component_types=Counter()
for rec in records:
 t=subsystem(rec['mask'])
 if t==(1<<32)-1:continue
 rem={i for i in range(16) if t>>i&1}
 parts=[]
 while rem:
  component={next(iter(rem))}
  while True:
   old=len(component)
   component|={j for j in rem if any(sum(a*b for a,b in zip(P[i],P[j])) for i in component)}
   if len(component)==old:break
  rem-=component
  cmask=sum(1<<i for i in component)
  r=rank(cmask)
  assert r<=3, (rec['mask'],r,len(component))
  parts.append((r,len(component)))
 proper_component_types[str(sorted(parts))]+=1
print('proper component audit',dict(proper_component_types),flush=True)
report['proper_component_types']=dict(proper_component_types)
report['final_residual']=[r for r in residual if r['parabolic_induction'] is None]
out.write_text(json.dumps(report,indent=2))
print('FINAL RESIDUAL',len(report['final_residual']),flush=True)

assert len(closed)==5318
assert len(records)==402
assert counts==dict(proper_subsystem=104, complexity_le_one=61, two_chambers=127, residual=110)
assert sum(x['parabolic_induction'] is not None for x in residual)==7
assert len(report['final_residual'])==103
