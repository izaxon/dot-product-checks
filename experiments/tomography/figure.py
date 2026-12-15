"""One measured example plus all 96 reconstruction errors."""
from check import np,root,read
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
r=read('offset20-2301')
q=np.array(r['true']);p=np.array(r['estimate'])
rmse=np.sqrt(np.mean((q-p)**2,axis=1))
green='#007468';gold='#bd4c1b';ink='#152f42'
fig,(a,b)=plt.subplots(2,1,figsize=(11,6.1),gridspec_kw={'height_ratios':[2.3,1]})
fig.subplots_adjust(left=.097,right=.96,top=.76,bottom=.115,hspace=.6)
fig.text(.045,.908,'Så nära kom vi den dolda geometrin',weight='bold',fontsize=20,color=ink)
fig.text(.045,.837,'Första kartan av 96   /   32 okända deformationer   /   64 separata starter med två avläsningar var',fontsize=11.5,color=ink)
x=np.arange(32)
a.plot(x,q[0],'-o',lw=2,color=green,label='Verkligt värde',ms=6)
a.plot(x,p[0],'--o',lw=1.6,color=gold,label='Beräknat värde',ms=4.5,mfc='white')
a.set(xlim=(-.5,31.5),ylim=(-.45,.46),xticks=[0,4,8,12,16,20,24,28,31],yticks=[-.4,-.2,0,.2,.4],yticklabels=['−0,4','−0,2','0','0,2','0,4'])
a.legend(ncol=2,frameon=False,bbox_to_anchor=(1,1.22),loc='upper right')
a.set_ylabel('Deformation q',color=ink)
a.set_xlabel('Plats på ringen',color=ink)
b.bar(np.arange(1,97),rmse,color=green,width=.78)
b.axhline(r['errors'][-1],ls='--',color=gold,lw=1.8)
b.set(xlim=(0,97),ylim=(0,.028),xticks=[1,16,32,48,64,80,96],yticks=[0,.01,.02],yticklabels=['0','0,01','0,02'])
b.set_xlabel('Karta',color=ink);b.set_ylabel('Fel (RMSE)',color=ink)
b.text(0,1.09,'Streckad linje visar det samlade felet 0,0126',transform=b.transAxes,fontsize=11,color=gold)
for ax in [a,b]:
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color=ink,alpha=.13)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6,colors=ink,labelsize=10)
fig.savefig(root.parents[1]/'docs/dold-geometri.png',dpi=134)
