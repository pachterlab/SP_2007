"""Render the comparison after running reproduction/check.py. Requires matplotlib."""
from pathlib import Path
import csv
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
R=Path(__file__).resolve().parent
D=R.parent/'data'
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
ink='#182f44'; teal='#00827e'; amber='#cd5627'; pale='#b8cad8'; blue='#3d74ae'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':ink,
  'axes.labelcolor':ink,'axes.edgecolor':pale,'axes.spines.top':False,'axes.spines.right':False,
  'axes.spines.left':False,'xtick.color':ink,'ytick.color':ink,'axes.titleweight':'bold',
  'axes.titlecolor':ink,'axes.titlesize':12,'pdf.fonttype':42})
def canvas(title,n=2):
    f,ax=plt.subplots(1,n,figsize=(10,3.95))
    f.subplots_adjust(left=.107,right=.969,top=.747,bottom=.2,wspace=.41)
    f.text(.04,.91,title,fontsize=16,weight='bold')
    for a in f.axes:
        a.tick_params(length=0,pad=6)
        a.set_axisbelow(True)
        a.grid(axis='y',lw=.55,color='#d9e0e4')
    return f,ax
def save(f,caption):
    f.text(.04,.033,caption,fontsize=9,color=ink)
    f.savefig(R/'comparison.png',dpi=205,facecolor='white')
    f.savefig(R/'comparison.pdf',metadata={'CreationDate':None,'ModDate':None})
f,ax=canvas('SABmark scores pooled over positions')
rows=read(R/'comparison.csv')
for a,t,title in zip(ax,['1','2'],['Without false positives','With false positives']):
    z={(r['method'],r['measure']):r for r in rows if r['table']==t}
    def v(m,k,f):return float(z[m,'pooled_'+k][f])
    for m in dict.fromkeys(r['method'] for r in rows):
        col=teal if m.startswith('AMAP') else amber if m=='T-Coffee' else blue
        x,y=[v(m,k,'journal') for k in ('fd','fm')]
        u,w=[v(m,k,'workbook') for k in ('fd','fm')]
        a.plot([u,x],[w,y],lw=1.5,color=col)
        a.scatter(u,w,s=74,facecolor='white',edgecolor=col,lw=1.3,zorder=3)
        a.scatter(x,y,s=20,c=col,zorder=4)
        if m.startswith('AMAP') or m=='T-Coffee':
            a.annotate(m,(x,y),xytext=(-3,7 if m!='T-Coffee' else -13),textcoords='offset points',ha='right' if m=='AMAPsn' else 'center',fontsize=9,color=col)
    a.set_ylim((-1,91) if t=='1' else (-6,64));a.set_xlim(15,47)
    a.set_xlabel('Sensitivity (%)');a.set_title(title,pad=12)
ax[0].set_ylabel('Specificity (%)')
save(f,'Filled dots show published values. Outlines show the March 2006 cache. All 72 accuracy measures for the three AMAP modes agree.')
