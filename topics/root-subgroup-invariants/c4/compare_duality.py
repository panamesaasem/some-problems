"""Exact root-duality check; does not transfer geometric properties."""
import json
from pathlib import Path
from itertools import permutations,product,combinations
from collections import Counter
here=Path(__file__).parent
b=json.loads((here.parent/'b4/census.json').read_text())
c=json.loads((here/'census.json').read_text())
def compare(src,dst,double):
 P=[tuple(r) for r in dst['positive_roots']];idx={r:i for i,r in enumerate(P)}
 classes={r['mask']:r for r in dst['all_classes']}
 targetres={r['mask'] for r in dst['residual'] if r['parabolic_induction'] is None}
 records=[]
 for rec in src['residual']:
  if rec['parabolic_induction'] is not None:continue
  roots=[tuple((2*x if double else x//2) for x in r) if sum(x!=0 for x in r)==1 else tuple(r) for r in rec['roots']]
  missing=sorted({tuple(x+y for x,y in zip(a,d)) for a,d in combinations(roots,2)}&set(P)-set(roots))
  if missing:
   records.append({'source_mask':rec['mask'],'status':'not_closed','missing_sums':missing});continue
  positive=[]
  for perm in permutations(range(4)):
   for signs in product((-1,1),repeat=4):
    moved=[tuple(signs[k]*r[perm[k]] for k in range(4)) for r in roots]
    if all(r in idx for r in moved):positive.append(sum(1<<idx[r] for r in moved))
  canon=min(positive)
  assert canon in classes
  target=classes[canon]
  status='residual' if canon in targetres else target['method']
  if target.get('parabolic_induction') is not None:status='parabolic_induction'
  records.append({'source_mask':rec['mask'],'status':status,'target_mask':canon})
 return {'counts':dict(Counter(r['status'] for r in records)),'records':records}
report={'B4_to_C4':compare(b,c,True),'C4_to_B4':compare(c,b,False)}
(here/'duality-comparison.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v['counts'] for k,v in report.items()},indent=2))

forward={(r['source_mask'],r['target_mask']) for r in report['B4_to_C4']['records'] if r['status']=='residual'}
backward={(r['target_mask'],r['source_mask']) for r in report['C4_to_B4']['records'] if r['status']=='residual'}
assert forward==backward and len(forward)==35
assert len({b for a,b in forward})==35
assert report['B4_to_C4']['counts']=={'not_closed':68,'residual':35}
assert report['C4_to_B4']['counts']=={'proper_subsystem':5,'not_closed':63,'residual':35}
