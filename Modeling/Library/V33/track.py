import csv,sys
from pathlib import Path
R=Path('Reviews/2026-12-28/Library-V33')
rows=list(csv.DictReader(Path('../Nanhu-V32-Audit/checklist.csv').open(encoding='utf-8-sig')))
assert len(set(r['编号'] for r in rows))==len(rows)==80
changes={}
for phase in 'ABCD':
 if phase>sys.argv[1]:break
 for ln in (R/phase/'actions.txt').read_text(encoding='utf8').splitlines():
  if not ln.strip():continue
  ids,status,obj,action,why=ln.split('|')
  for id in ids.split():changes['P'+id]=[phase,status,obj,action,why]
assert set(changes)<=set(r['编号'] for r in rows)
with (R/'checklist.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('编号,原判断,部位,原结论,阶段,状态,对象,动作,遗留原因或边界,核查依据,本轮证据'.split(','))
 for r in rows:
  id=r['编号'];a=changes.get(id,['','待执行','','',''])
  w.writerow([id,r['判断'],r['部位'],r['核查结论或建议'],*a,r['图示依据'],a[0]+'/README.md' if a[0] else ''])
print('tracked',len(changes))
