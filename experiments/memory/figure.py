"""One figure contrasting useful prediction and exact non-identifiability."""
from check import np,root,read,stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

r=read('replica96')
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.25),gridspec_kw={'width_ratios':[1.1,1]})
fig.subplots_adjust(left=.085,right=.97,top=.72,bottom=.22,wspace=.31)
ink='#142f42';teal='#00766a';rust='#b7471a'
fig.text(.035,.89,'Hur långt räcker två tal med minne?',weight='bold',fontsize=20,color=ink)
fig.text(.035,.813,'31 nya paket på en ring med 32 platser',fontsize=12,weight='bold',color=ink)
fig.text(.552,.813,'Två stående vågor på samma slags ring',fontsize=12,weight='bold',color=ink)
x=np.arange(5)
for ax in [a,b]:
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color=ink,alpha=.12)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6,colors=ink,labelsize=10)
for j,(c,title) in enumerate([(teal,'Fri rörelse'),(rust,'Fältets bidrag')]):
    y=stats(r)[j::2]
    a.bar(x+(j-.5)*.37,y,width=.34,color=c,label=title)
    for u,v in zip(x+(j-.5)*.37,y):
        a.text(u,v+2,('%.1f'%v).replace('.',','),ha='center',color=c,fontsize=8)
a.set(ylim=(0,110),yticks=[0,25,50,75,100],xticks=x,xticklabels=['0,25','0,5','1','2','3'])
a.set_ylabel('Minskning av prognosfelet (%)',color=ink)
a.set_xlabel('Tid framåt',color=ink)
a.legend(loc='lower left',bbox_to_anchor=(-.06,-.44),frameon=False,ncol=2)
trace=np.array(read('blind')['zero']['trace'])[:21]*1e4
t=np.arange(21)*.05
for j,(c,title) in enumerate([(teal,'+0,3'),(rust,'−0,3')]):
    b.plot(np.r_[-.4,0,t],np.r_[0,0,trace[:,j]],lw=2.7,color=c,label='q(0) = '+title)
    b.scatter(1,trace[-1,j],s=42,color=c)
b.axvline(0,color=ink,ls=':',alpha=.6)
b.text(.035,1.35,'Fältet slås på',fontsize=10,color=ink)
b.set(xticks=[-.4,0,.5,1.],xticklabels=['−0,4','0','0,5','1'],xlim=(-.43,1.05))
b.yaxis.set_major_formatter(lambda y,pos: ('%g'%y).replace('.',',').replace('-','−'))
b.set_ylabel('Förflyttning (10⁻⁴ nätsteg)',color=ink)
b.set_xlabel('Tid i modellen',color=ink)
b.legend(loc='lower left',bbox_to_anchor=(0,-.44),frameon=False,ncol=2)
fig.savefig(root.parents[1]/'docs/tva-tal-med-minne.png',dpi=138)
