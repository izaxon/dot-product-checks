"""Information and subsequent displacement versus rotation angle."""
from check import np,read,root,accuracy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
r=read('sweep80')['32echo']
a=read('thresholds')['32echo']
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.5,5.25))
fig.subplots_adjust(left=.085,right=.958,top=.72,bottom=.22,wspace=.31)
ink='#142f42';teal='#00766a';rust='#b7471a'
fig.text(.04,.89,'Hur svag kan testpulsen vara?',weight='bold',fontsize=20,color=ink)
fig.text(.04,.81,'32 platser   /   Tre pulser   /   En enda avläsning av flödet J',color=ink,fontsize=12)
x=np.array(r['theta'][1:18])*1e6
delta=np.ptp(r['J'][1:18],axis=1)
d=np.linspace(0,4,500)
for c,sig,label in [(teal,1e-6,'Brus 0,000001'),(rust,1e-5,'Brus 0,00001')]:
    v=np.interp(d,np.log10(x),np.log10(delta))
    ax.plot(10**d,[100*accuracy(10**s,sig) for s in v],lw=2.5,color=c,label=label)
ax.set(ylim=(48,103),yticks=[50,60,70,80,90,100])
ax.legend(loc='lower right',frameon=False,fontsize=10)
ax.set_ylabel('Sannolikhet för rätt svar (%)',color=ink)
X=np.array(r['X'])
dist=100*np.max(abs(X[1:18]-X[0]),axis=1)/np.ptp(X[0])
bx.set_yscale('log')
bx.plot(x,dist,color=teal,lw=2.5)
bx.set_yticks([.01,.1,1,10,100],['0,01','0,1','1','10','100'])
bx.set_ylabel('Störning (% av utfallens avstånd)',color=ink)
for z in [ax,bx]:
    z.set_xscale('log')
    z.set_xticks([1,10,100,1000],['1','10','100','1 000'])
    z.set_xlim(.95,1050)
    z.set_xlabel('Pulsens vinkel (mikroradianer)',labelpad=8,color=ink)
    z.minorticks_off()
    z.grid(axis='y',color=ink,alpha=.12)
    z.tick_params(length=0,pad=6,colors=ink,labelsize=10)
    z.spines[:].set_visible(False)
    z.axvline(a['angle']*1e6,color='#627888',ls=':',lw=1.6)
ax.scatter(a['angle']*1e6,99,s=48,color=teal,zorder=3)
bx.scatter(a['angle']*1e6,100*a['fraction'],s=48,color=teal,zorder=3)
ax.text(28,92,'99 %',color=teal,weight='bold')
bx.text(29,.23,'0,61 %',color=teal,weight='bold')
fig.text(.04,.034,'Punktlinjen markerar 22,4 mikroradianer, gränsen för 99 procent vid den lägre brusnivån.',color=ink,fontsize=11)
fig.savefig(root.parents[1]/'docs/svag-puls.png',dpi=138)
