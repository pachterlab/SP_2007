"""Compute SABmark scores from group counts, independently of Excel."""
import csv,gzip,collections,statistics
from pathlib import Path
if not __debug__:
    raise SystemExit('Run without -O to enable assertions.')
R=Path(__file__).resolve().parent
D=R.parent/'data'
methods=dict(zip('Align-m CLUSTALW DIALIGN-T MUSCLE ProbCons T-Coffee AMAPsn AMAP AMAPsp'.split(),
                 'align_m clustalw dialign-t muscle probcons t_coffee amap_maxstep_noreorder_c2_0 amap_tgf_0.5 amap_tgf_4'.split()))
groups=collections.defaultdict(dict)
with gzip.open(D/'groups.csv.gz','rt') as f:
    for subset,group,method,*values in list(csv.reader(f))[1:]:
        g=groups[method,subset]
        assert group not in g
        g[group]=tuple(map(float,values))
        a,b,c,d,n,_=g[group]
        assert 0<=c<=min(a,b) and 0<=d<=n-2*max(a,b)
def scores(row):
    a,b,c,d,n,_=row
    # The workbook stores 1 for a fraction with an empty denominator.
    return (c/b if b else 1),(c/a if a else 1),(2*c+d)/n
def avg(rows):
    return [statistics.mean(col) for col in zip(*(scores(x) for x in rows))]
def pooled(rows):
    return scores(tuple(map(sum,zip(*rows))))
out=[]
stats=collections.Counter()
with open(D/'journal.csv') as f:
    reader=csv.reader(f)
    names=next(reader)[2:]
    for table,program,*numbers in reader:
        suffix='' if table=='1' else '_fp'
        a,b=[groups[methods[program],s+suffix] for s in ('twi','sup')]
        assert len(a)==209 and len(b)==425
        for s,g in [('twi',a),('sup',b)]:
            ref=groups['probcons',s+suffix]
            assert g.keys()==ref.keys()
            assert all(g[k][1]==ref[k][1] and g[k][4]==ref[k][4] for k in g)
        x=list(a.values());y=list(b.values())
        values=[v*100 for v in avg(x)+avg(y)+avg(x+y)+list(pooled(x+y))]
        values.append(statistics.mean(z[-1] for z in x+y))
        for label,v,z in zip(names,values,numbers):
            ok=abs(v-float(z))<.05000001
            stats[program,label=='seconds',ok]+=1
            out.append([table,program,label,z,round(v,6),int(ok)])
        for j in range(3):
            assert abs((209*float(numbers[j])+425*float(numbers[j+3]))/634-float(numbers[j+6]))<=.1000001
with open(R/'comparison.csv','w') as f:
    w=csv.writer(f)
    w.writerow('table method measure journal workbook matches_to_one_decimal'.split())
    w.writerows(out)
assert len(out)==234
for p in methods:
    print(p,'scores',stats[p,False,True],'/ 24, times',stats[p,True,True],'/ 2')
for s in [False,True]:
    print('seconds' if s else 'scores',sum(stats[p,s,True] for p in methods))
leaders=[]
for t in ('1','2'):
    for k in ('pooled_fd','pooled_fm','pooled_ama'):
        rows=[v for v in out if v[0]==t and v[2]==k]
        journal = max(rows,key=lambda a:float(a[3]))[1]
        workbook = max(rows,key=lambda a:a[4])[1]
        leaders.append((journal,workbook))
        print(t,k,'journal leader',journal,'workbook leader',workbook)
# Equation (1). Work per unordered sequence pair. A common scale factor
# from counting both orders cannot affect which candidate maximizes a score.
from fractions import Fraction as Q
A={(1,1),(2,2)}
B={(1,2)}
posterior=[(A,Q(2,5)),(B,Q(3,5))]
def means(pred):
    return (sum(w*len(pred&x) for x,w in posterior),
            sum(w*len(pred&x)/len(x) for x,w in posterior))
assert means(A)==(Q(4,5),Q(2,5)) and means(B)==(Q(3,5),Q(3,5))
print('Equation (1) at zero vs expected developer score',means(A),means(B))
# Arithmetic support for the pooled-specificity comparison.
vals={(t,m,k):float(v) for t,m,k,v,*_ in out}
assert vals['1','AMAPsn','pooled_fm']==39.1 < vals['1','Align-m','pooled_fm']==45.4
assert sum(r[-1] for r in out if r[1].startswith('AMAP'))==78
assert sum(r[-1] for r in out if r[2]!='seconds')==184

assert sum(r[-1] for r in out if r[2]=='seconds')==10
assert {r[1] for r in out if r[2]!='seconds' and not r[-1]}=={'T-Coffee','ProbCons'}
assert leaders==[('AMAPsn','AMAPsn'), ('AMAPsp','AMAPsp'), ('AMAP','AMAP'),
                 ('AMAPsn','T-Coffee'), ('AMAPsp','AMAPsp'), ('AMAPsp','AMAPsp')]
