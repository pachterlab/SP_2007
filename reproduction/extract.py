"""Extract the reference comparisons from the two cached pivot tables. Requires xlrd 2.x and the historical workbook."""
from xlrd.compdoc import CompDoc
import struct, sys, csv, gzip
b=CompDoc(open(sys.argv[1],'rb').read())
def fields(stream):
 x=b.get_named_stream('_SX_DB_CUR/'+stream)
 f=[];d={};i=0;row=None
 while i<len(x)-4:
  t,n=struct.unpack_from('<HH',x,i);i+=4;v=x[i:i+n];i+=n
  if t==199:
   k=v[17:].decode('latin1'); f.append(k)
   if v[0]&1:d[k]=[]
  elif t==200:
   if row is not None:yield row
   row={k:d[k][j] for k,j in zip(d,struct.unpack('<BBHBB',v))}; pos=iter([k for k in f if k not in d])
  elif t in (201,205,206,202,203,204,207):
   a=struct.unpack('<d',v)[0] if t==201 else v[3:].decode('latin1') if t==205 else None
   if row is None:d[k].append(a)
   else:row[next(pos)]=a
  elif t==10:break
 if row is not None:yield row

from pathlib import Path
out=Path(__file__).resolve().parents[1]/'data'/'groups.csv.gz'
selected='align_m clustalw dialign-t muscle probcons t_coffee amap_maxstep_noreorder_c2_0 amap_tgf_0.5 amap_tgf_4'.split()
cols='set group program1 hH1 hH2 hH12 hID12 n+m'.split()
def records(code):
 for row in fields(code):
  if row['program2']=='reference' and row['program1'] in selected:
   yield [int(row[k]) if isinstance(row[k],float) else row[k] for k in cols]+[row.get('run_time')]
rows=list(records('0004'))
assert len(rows)==9*1268
assert {tuple(a[:-1]) for a in rows}=={tuple(a[:-1]) for a in records('0003')}
import io
s=io.StringIO()
writer=csv.writer(s)
writer.writerow(cols+['seconds'])
writer.writerows(rows)
out.write_bytes(gzip.compress(s.getvalue().encode(),mtime=0))
