"""One analytic prediction with independently integrated points."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check import np,read,root
data=read('twins20')
a=np.array(data['4']['wave'][:2])
c=-data['1']['net'][0]
fig,ax=plt.subplots(figsize=(10.2,5.6))
fig.subplots_adjust(left=.11,right=.965,top=.78,bottom=.22)
fg='#122f40'
fig.text(.04,.91,'När går energin åt motsatta håll?',weight='bold',fontsize=20,color=fg)
fig.text(.04,.842,'Startacceleration delad med fältstyrkan  ·  energi utöver det tomma nätet',fontsize=12,color=fg)
ax.axvspan(*(a/c),color='#fcebc9')
ax.axhline(0,color=fg,lw=1)
ax.grid(axis='y',color=fg,alpha=.12)
ax.set_axisbelow(True)
x=np.linspace(0,4)
for j,(color,label) in enumerate(zip(['#00786e','#b34523'],['A','B'])):
    ax.plot(x,(a[j]-c*x)*.3,color=color,lw=2.6)
    ax.scatter([0,1,4],[v['response'][1][j] for v in data.values()],color=color,edgecolor='white',s=82,zorder=3)
    ax.text(4.09,data['4']['response'][1][j]-.12,label,color=color,weight='bold',fontsize=13)
    ax.text(a[j]/c,1.98,format(a[j]/c,'.3f').replace('.',','),ha='center',color=color,weight='bold')
ax.text(.96,-3.22,'Olika håll',ha='center',color='#754215',weight='bold')
ax.spines[:].set_visible(False)
ax.set(xlim=(-.06,4.27),ylim=(-4.45,2.4),xticks=[0,1,2,3,4],yticks=range(-4,3))
ax.tick_params(length=0,pad=7,colors=fg,labelsize=11)
ax.set_xlabel('Nätets styvhet K',color=fg,fontsize=12,labelpad=9)
fig.text(.04,.032,'Linjerna följer av energiflödet vid start. Punkterna kommer från simuleringarna. F = 0,015.',color=fg,fontsize=11)
fig.savefig(root.parents[1]/'docs/energicentrum.png',dpi=150)
