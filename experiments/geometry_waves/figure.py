"""Plot measured response and fitted range law from the saved runs."""
from channel import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(n):return json.loads((root/(n+'.json')).read_text())
if Path('C:/Windows/Fonts/segoeui.ttf').exists():plt.rcParams['font.family']='Segoe UI'
navy='#102e41'
green='#007367'
orange='#b24a1f'
bg='#f6f7f4'
plt.rcParams.update({'text.color':navy,'xtick.color':'#3e5a67','ytick.color':'#3e5a67','font.size':12,'axes.labelcolor':navy})
fig=plt.figure(figsize=(12,5.6),facecolor=bg)
fig.text(.065,.883,'Två mätningar av geometrins påverkan',fontsize=22,weight='bold')
for i,title in enumerate(['Signal genom en stängd vågväg','Startacceleration i tre dimensioner']):
    left=.075+.486*i
    fig.text(left-.017,.756,title,fontsize=15,weight='bold')
    ax=fig.add_axes([left,.235,.374,.45],facecolor=bg)
    for s in ax.spines.values():s.set_visible(False)
    ax.grid(axis='y',color='#d4dfdc')
    ax.tick_params(length=0,pad=6)
    if i==0:
        data=read('channel-24-192-1-0')['cases']
        for k,c in [(4,green),(6,orange)]:
            v=data[k]
            ax.plot(np.arange(193)/8,100*np.array(v['tv']),color=c,lw=2.4)
        ax.set_ylim(0,15);ax.set_xlim(0,24)
        ax.set_yticks([0,5,10,15],['0','5 %','10 %','15 %'])
        ax.set_xticks(np.arange(0,25,4))
        ax.set_xlabel('Tid efter start')
        fig.text(left,.071,'Andel av B som omfördelats vid avstånd',fontsize=11.4)
        fig.text(left+.304,.071,'31',color=green,weight='bold')
        fig.text(left+.33,.071,'och',fontsize=11.4)
        fig.text(left+.363,.071,'47',color=orange,weight='bold')
    else:
        vals=read('twins')[-2]
        x=np.array(vals['d']);y=1000*np.array(vals['delta'])
        ax.loglog(x,y,'o',color=green,ms=5)
        ax.plot(x,y[4]*(16/x)**2,'--',color=navy,lw=1.5)
        ax.set_xlim(7,70);ax.set_ylim(.055,8)
        ax.minorticks_off()
        ax.set_xticks([8,16,32,64],[8,16,32,64])
        ax.set_yticks([.08,.32,1.28,5.12],['0,08','0,32','1,28','5,12'])
        ax.set_xlabel('Startavstånd')
        fig.text(left-.01,.071,'Acceleration × 1 000 utan lokal fjäder. Streckat visar 1/r².',fontsize=11.4)
fig.savefig(root.parents[1]/'docs/geometrivagor.png',dpi=145)
