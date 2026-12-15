"""Paired transport in three geometries."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check import np,root,read,percent
r=read(40)
fig,ax=plt.subplots(figsize=(10.5,5.25))
fig.subplots_adjust(left=.095,right=.75,top=.75,bottom=.18)
fg='#152e40'
fig.text(.045,.895,'Samma startvärden, olika förflyttning',color=fg,fontsize=20,weight='bold')
fig.text(.045,.814,'Skillnaden mellan utåtgående och inåtgående våg i procent av deras medelförflyttning',color=fg,fontsize=11.5)
for key,color,label in [('bent','#b54b1a','Fördeformerat'),('flat','#00736a','Rörligt från vila'),('fixed','#657788','Låst och jämnt')]:
    x=r[key]
    y=np.r_[0,percent(x)[:,0]]
    ax.plot(x['times'],y,lw=2.7,color=color)
    ax.scatter(3,y[-1],s=45,color=color,clip_on=False)
    ax.text(3.08,y[-1],label+'   '+('%.1f'%abs(y[-1])).replace('.',',')+' %',va='center',color=color,fontsize=11,weight='bold')
k=r['flat']['crossing']
ax.scatter(k,1,color='#00736a',zorder=4)
ax.annotate('1 % vid t ≈ 0,209',xy=(k,1),xytext=(.56,3),color=fg,arrowprops=dict(arrowstyle='->',color=fg))
ax.spines[:].set_visible(False)
ax.grid(axis='y',color=fg,alpha=.12)
ax.set(xlim=(0,3),ylim=(-.6,23),yticks=[0,5,10,15,20],xticks=np.arange(0,3.01,.5))
ax.set_xticklabels(['0','0,5','1','1,5','2','2,5','3'])
ax.tick_params(length=0,pad=7,colors=fg,labelsize=11)
ax.set_xlabel('Tid i modellen',fontsize=12,color=fg,labelpad=9)
fig.savefig(root.parents[1]/'docs/tva-tal.png',dpi=145)
