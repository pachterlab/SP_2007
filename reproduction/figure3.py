"""Recompute pooled scores and locate the T-Coffee marker in the submitted Fig. 3."""
from pathlib import Path
import csv, gzip, os
from collections import defaultdict
from hashlib import sha256
from math import hypot
import numpy as np
from PIL import Image
from scipy.ndimage import label, find_objects
here = Path(__file__).resolve().parent
os.chdir(here)
os.environ.setdefault('MPLCONFIGDIR',str(here.parent/'build'/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})


def pooled():
    rows = defaultdict(dict)
    with gzip.open('../data/figure3-counts.csv.gz', 'rt') as f:
        for subset, group, program, a, b, c in list(csv.reader(f))[1:]:
            k = (subset, group)
            assert k not in rows[program]
            a,b,c = map(int, (a,b,c))
            assert 0 <= c <= min(a,b)
            rows[program][k] = a,b,c
    reference = rows['align_m']
    assert len(reference) == 634 and len(rows) == 58
    # The nine Table 1 configurations must use exactly the same source records.
    with gzip.open('../data/groups.csv.gz','rt') as f:
        for subset, group, program, a, b, c, *_ in list(csv.reader(f))[1:]:
            if subset in ('twi','sup'):
                assert rows[program][subset,group] == tuple(map(int,(a,b,c)))
    scores = {}
    for program, counts in rows.items():
        assert counts.keys() == reference.keys()
        assert all(counts[k][1] == reference[k][1] for k in counts)
        a,b,c = map(sum, zip(*counts.values()))
        scores[program] = 100*c/b, 100*c/a if a else 100
    return scores


d = pooled()
with open('pooled.csv','w') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['configuration','sensitivity_pct','specificity_pct'])
    for p in sorted(d):
        w.writerow([p,*d[p]])
ss,sp = d['align_m']
amap = {p for p in d if p.startswith('amap')}
dominates = [p for p in amap if d[p][0]>ss and d[p][1]>sp]
print(len(amap),'AMAP configurations, number better than Align-m on both metrics',len(dominates))
assert len(amap) == 52 and not dominates
assert max(d[p][1] for p in amap if d[p][0]>ss) == d['amap_0.25'][1]
with open('../data/journal.csv') as f:
    tbl = next(r for r in csv.DictReader(f) if r['program']=='T-Coffee' and r['table']=='1')
table = float(tbl['pooled_fd']), float(tbl['pooled_fm'])
assert table == (39.4,31.5)
# Compare the decoded grayscale pixels with the bitmap extracted by pdfimages
# from p. 5 of the 2006 author PDF (see provenance/sources.csv).
img = np.array(Image.open('submitted-figure3.png').convert('L'))
assert img.shape == (630,907)
assert sha256(img.tobytes()).hexdigest() == '9873d6a5eb34da8254295ca5586355bd7cc084e8c883ecc44a024cca1ae6e920'
ink=img<128
xticks=np.where(ink[480:485].all(axis=0))[0]
xticks=xticks[xticks>=116]
yticks=np.where(ink[:480,110:115].all(axis=1))[0]
assert xticks.tolist()==[116,268,420,571,723,875]
assert yticks.tolist()==[33,78,122,167,211,256,301,345,390,434,479]
x0,x1=xticks[[0,-1]];top,bot=yticks[[0,-1]]
def pixel(sens,spec):return x0+(x1-x0)*(1-spec/100),bot-(bot-top)*sens/50
boxes=[]
for y,x in find_objects(label(ink,np.ones((3,3)))[0]):
    if x.start>x0 and x.stop<x1 and y.start>top and y.stop<bot and y.stop-y.start==8 and x.stop-x.start==8 and ink[y,x].all():
        boxes.append(((x.start+x.stop-1)/2,(y.start+y.stop-1)/2))
assert boxes==[(629.5,94.5)]
x,y=boxes[0]
art=50*(bot-y)/(bot-top),100*(x1-x)/(x1-x0)
obs=d['t_coffee']
for name,v in [('Figure',art),('Workbook',obs),('Table',table)]:
    xx,yy=pixel(*v);err=hypot(xx-x,yy-y)
    print(f'{name}: sensitivity {v[0]:.5f}%, specificity {v[1]:.5f}%, pixel ({xx:.3f}, {yy:.3f}), distance {err:.3f}')
assert hypot(*(np.array(pixel(*obs))-boxes[0]))<1
assert hypot(*(np.array(pixel(*table))-boxes[0]))>33
navy='#142a41';muted='#42556a';teal='#007a70';rust='#b34e20';grey='#d3dde4'
fig=plt.figure(figsize=(8.5,11));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,612),ylim=(792,0));ax.axis('off')
def T(x,y,s,z=10,c=navy,b=False,a='left',url=None):
    ax.text(x,y,s,fontsize=z,ha=a,va='center',color=c,weight='bold' if b else 'normal',url=url)
def line(y):ax.plot([36,576],[y,y],c=grey,lw=.8)
T(36,31,'SCHWARTZ & PACHTER    /    AMAP    /    FIGURE 3',9,teal,True)
T(575,31,'Archival check',9,muted,False,'right')
line(44)
T(35,70,'Which T-Coffee result appears in the figure?',18,navy,True)
T(36,101,'In the authors’ 2006 submission, Figure 3 places T-Coffee at about 43.1% sensitivity. This agrees')
T(36,116,'with the archived workbook. Table 1 of the same submission and the journal both give 39.4%.')
T(36,147,'A   Figure 3 in the submission',10,navy,True)
T(341,147,'B   T-Coffee coordinates',10,navy,True)
left=fig.add_axes([32/612,403/792,285/612,220/792])
left.imshow(img,cmap='gray',interpolation='none');left.axis('off')
left.annotate("T-Coffee",xy=(x+9,y-6),xytext=(781,42),color=teal,fontsize=8.2,ha="center",weight="bold",
              arrowprops=dict(arrowstyle="->",color=teal,lw=.8,shrinkA=1,shrinkB=0))
right=fig.add_axes([356/612,438/792,207/612,169/792])
right.set_xlim(65.5,71);right.set_ylim(38,44.2)
right.set_xticks([66,67,68,69,70,71])
right.tick_params(labelsize=8,colors=muted)
right.set_axisbelow(True);right.grid(color=grey,lw=.5)
for edge in right.spines.values():edge.set_color(grey)
right.set_xlabel('1 − specificity (%)',size=9);right.set_ylabel('Sensitivity (%)',size=9)
right.scatter(100-art[1],art[0],marker='s',s=60,c=navy,zorder=4)
right.scatter(100-obs[1],obs[0],marker='o',s=195,facecolors='none',edgecolors=teal,linewidth=1.7,zorder=5)
right.scatter(100-table[1],table[0],marker='X',s=74,c=rust)
right.text(68.15,43.08,'Figure',color=navy,fontsize=8.4,weight='bold')
right.text(68.15,42.55,'Workbook',color=teal,fontsize=8.4,weight='bold')
right.text(68.85,39.28,'Table 1',color=rust,fontsize=8.4,weight='bold')
T(36,404,'Source',9,muted,True)
for xh,lab in [(336,'Sensitivity'),(454,'Specificity'),(576,'Pixel distance')]:T(xh,404,lab,9,muted,True,'right')
line(415)
for k,(name,v,color) in enumerate([('Submitted figure, estimated',art,navy),('Archived workbook',obs,teal),('Table 1, both versions',table,rust)]):
    yy=431+21*k
    T(36,yy,name,10,color,True)
    for xx,n in zip([336,454],v):T(xx,yy,f'{n:.1f}%',10,color,False,'right')
    a,b=pixel(*v)
    T(576,yy,'—' if k==0 else f'{hypot(a-x,b-y):.1f}',10,color,False,'right')
line(488)
T(36,510,'How the point was checked',11,navy,True)
for i,l in enumerate([
'The black square is the T-Coffee symbol in the legend. Its center in the 907 × 630 image is at',
'(629.5, 94.5) pixels. The axes span x = 116–875 and y = 479–33. One pixel represents about',
'0.11 percentage points of sensitivity. Both workbook caches yield the same ratios of sums over',
'634 groups without false positives. The workbook point falls within one pixel of the square.']):
    T(36,531+14*i,l,9.7)
T(36,609,'What changes',11,navy,True)
for i,l in enumerate([
'In this comparison AMAPsn has 43.3% sensitivity. It exceeds either T-Coffee value, although its',
'lead narrows from 3.9 to about 0.2 percentage points using the workbook. In the separate test',
'with false positives, Table 2 puts T-Coffee below AMAPsn (26.7% vs. 35.7%). The workbook',
'puts T-Coffee above it (41.1% vs. 35.7%). Figure 3 only covers the first comparison.']):
    T(36,630+14*i,l,9.7)
T(36,706,'The archived figure and its embedded PDF bitmap agree pixel for pixel. The final journal figure',9.4,muted)
T(36,720,'was unavailable for this check. The surviving records do not identify the intended T-Coffee run.',9.4,muted)
line(743)
T(36,762,'Published paper  ·  doi.org/10.1093/bioinformatics/btl311',8.6,teal,True,url='https://doi.org/10.1093/bioinformatics/btl311')
T(576,762,'Source artwork  ·  Figure2.eps',8.4,muted,False,'right')
fig.savefig('AMAP-Figure-3.pdf',metadata={'CreationDate':None,'ModDate':None})
