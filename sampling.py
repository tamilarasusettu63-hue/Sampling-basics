import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
D=''
r=np.random.default_rng(21); N=1000; n=100
year=r.choice([1,2,3,4],N,p=[.3,.27,.23,.2])
lib=r.random(N)<.25
hours=np.round(np.clip(r.normal(2.5,.8,N)+lib*1.2,0,7),1)
score=np.clip(np.round(40+7*hours+2*year+r.normal(0,8,N)),0,100).astype(int)
S={}
S['Simple random']=r.choice(N,n,replace=False)
S['Systematic (every 10th)']=np.arange(int(r.integers(10)),N,10)
q=np.floor(np.bincount(year)[1:]*n/N).astype(int)
for i in np.argsort(-(np.bincount(year)[1:]*n/N-q))[:n-q.sum()]: q[i]+=1
S['Stratified (by year)']=np.concatenate([r.choice(np.where(year==y)[0],q[y-1],replace=False) for y in range(1,5)])
S['Biased (library only)']=r.choice(np.where(lib)[0],n,replace=False)
wb=Workbook(); w=wb.active; w.title='Summary'; d=wb.create_sheet('Population')
cols='FGHI'
d.append(['Student ID','Year','Library regular','Study hours','Score']+list(S))
for i in range(N):
    d.append([f'S{i+1:04}',int(year[i]),'Yes' if lib[i] else 'No',float(hours[i]),int(score[i])]+[int(i in set(v.tolist())) for v in S.values()])
d.freeze_panes='B2'; d.auto_filter.ref='A1:I1001'
for c,x in zip('ABCDEFGHI',[12,8,16,13,8,16,24,22,23]): d.column_dimensions[c].width=x
w.append(['Group','Size','Mean score','Median score','Std deviation','Gap from population mean'])
w.append(['Population','=COUNT(Population!E2:E1001)','=AVERAGE(Population!E2:E1001)','=MEDIAN(Population!E2:E1001)','=STDEVP(Population!E2:E1001)',0])
from openpyxl.worksheet.formula import ArrayFormula
for k,(name,c) in enumerate(zip(S,cols),3):
    cond=f'IF(Population!{c}2:{c}1001=1,Population!E2:E1001)'
    w.append([name,f'=SUM(Population!{c}2:{c}1001)',f'=AVERAGEIF(Population!{c}2:{c}1001,1,Population!E2:E1001)'])
    w[f'D{k}']=ArrayFormula(f'D{k}',f'=MEDIAN({cond})'); w[f'E{k}']=ArrayFormula(f'E{k}',f'=STDEV({cond})'); w[f'F{k}']=f'=C{k}-$C$2'
t=wb.create_sheet('Variable types')
for x in [['Column','Type'],['Student ID','Categorical, nominal'],['Year','Categorical, ordinal'],['Library regular','Categorical, nominal'],['Study hours','Numerical, continuous'],['Score','Numerical (recorded as whole numbers, so discrete here)']]: t.append(x)
t.column_dimensions['A'].width=18; t.column_dimensions['B'].width=55
for c,x in zip('ABCDEF',[26,8,13,14,14,26]): w.column_dimensions[c].width=x
w['A8']='Made-up practice data. 1 in a sample column on the Population sheet means the student was picked.'
for ws in wb:
    for row in ws.iter_rows():
        for c in row: c.font=Font(name='Arial'); 
    for c in ws[1]: c.font=Font(name='Arial',bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
for row in w['C2:F6']:
    for c in row: c.number_format='0.00'
wb.save(D+'sampling.xlsx')
pop=score.mean(); names=list(S); means=[score[v].mean() for v in S.values()]
rep=np.array([score[r.choice(N,n,replace=False)].mean() for _ in range(1000)])
print('pop',pop,np.median(score),score.std(),dict(zip(names,means)),'repeat',rep.min(),rep.max(),np.percentile(rep,[2.5,97.5]),'lib share',lib.mean(),q)
fig=plt.figure(figsize=(10.8,13.5),dpi=100,facecolor='#0F2A43')
def t_(y,s,sz,c='white',w='normal'): fig.text(.08,y,s,fontsize=sz,color=c,fontweight=w)
t_(.93,'LESSON 21  •  SAMPLING BASICS',18,'#7FD1AE','bold'); t_(.875,'Who you ask matters',38,w='bold')
t_(.84,'100 sampled from 1,000 students (made-up data)',18,'#B8C7D6')
ax=fig.add_axes([.34,.27,.58,.52],facecolor='#0F2A43')
lab=['Population','Simple random','Systematic','Stratified','Biased\n(library only)']; val=[pop]+means
ax.barh(lab,val,color=['#B8C7D6','#4A90C8','#4A90C8','#4A90C8','#FF9E8A']); ax.invert_yaxis(); ax.set_xlim(0,85)
for i,v in enumerate(val): ax.text(v+1,i,f'{v:.1f}',va='center',color='white',fontsize=17)
ax.set_xticks([]); ax.tick_params(colors='white',labelsize=17,length=0)
for s in ax.spines.values(): s.set_visible(False)
t_(.21,'Mean score by sampling method',22,w='bold')
t_(.13,'A bigger gap from the population mean means\nthat sample would mislead you more.',19,'#DCE6F0')
fig.savefig(D+'linkedin_post.png',facecolor=fig.get_facecolor())
