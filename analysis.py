import csv, random, sqlite3, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
STAGES=['visit','product','cart','checkout','purchase']
def generate():
 r=random.Random(42); rows=[]
 for i in range(2400):
  device=r.choice(['Mobile','Desktop']); channel=r.choice(['Organic','Paid','Email']); probs=[.78,.55,.65,.48 if device=='Mobile' else .79]; flags=[1]
  for p in probs: flags.append(int(flags[-1] and r.random()<p))
  rows.append([i+1,device,channel,*flags])
 with (ROOT/'sessions.csv').open('w',newline='') as f:
  w=csv.writer(f); w.writerow(['session_id','device','channel',*STAGES]);w.writerows(rows)
 return rows
def analyze(rows):
 return [sum(x[3+i] for x in rows) for i in range(5)]
if __name__=='__main__':
 rows=generate(); totals=analyze(rows); print(totals)
 for d in ['Mobile','Desktop']: print(d,analyze([x for x in rows if x[1]==d]))
 db=sqlite3.connect(':memory:');db.executescript((ROOT/'schema.sql').read_text());db.executemany('INSERT INTO sessions VALUES (?,?,?,?,?,?,?,?)',rows)
 assert list(db.execute('SELECT '+','.join('SUM('+s+')' for s in STAGES)+' FROM sessions').fetchone())==totals
 assert all(all(a>=b for a,b in zip(x[3:],x[4:])) for x in rows)
 (ROOT/'data.js').write_text('const sessions = '+json.dumps(rows)+';')
 print('SQL reconciliation and stage order tests passed')
