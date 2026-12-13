"""Plot measured intensity and position; optional matplotlib."""
from pathlib import Path
import numpy as np,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
c=json.loads((root/'pairs96-48.json').read_text())['flat']['cases'][2]
assert c['d']==10
if Path('C:/Windows/Fonts/segoeui.ttf').exists():plt.rcParams['font.family']='Segoe UI'
navy='#0c2d40'
plt.rcParams.update({'text.color':navy,'xtick.color':'#3e5a67','ytick.color':'#3e5a67','font.size':12,'axes.labelcolor':navy})
fig=plt.figure(figsize=(12,5.6),facecolor='#f6f7f4')
fig.text(.065,.879,'När vågorna delar nät närmar sig deras centrum',fontsize=22,weight='bold')
fig.text(.065,.80,'Två urskiljbara vågfält startar i vila med tio platser mellan sina centrum.',fontsize=14)
A,B='#007971','#b34a16'
for j,k in enumerate([0,80]):
    left=.066+j*.475
    ax=fig.add_axes([left,.215,.395,.427],facecolor='#f6f7f4')
    fig.text(left,.68,['Vid start','Efter 20 tidsenheter'][j],weight='bold',fontsize=15)
    x=np.arange(-10,21)
    for i,col in enumerate((A,B)):
        v=100*np.array(c['P'][k][i])
        ref=100*np.array(c['alone'][k])[::1-2*i]
        ax.fill_between(x,v,color=col,alpha=.16)
        ax.plot(x,v,color=col,lw=2.3)
        if k:ax.plot(x,ref,color='#48586b',linestyle=(0,(3,3)),lw=1.35)
        pos=c['x'][k] if not i else 10-c['x'][k]
        ax.plot([pos,pos],[0,30],color=col,lw=1,alpha=.7)
    a=c['x'][k]
    ax.annotate('',(a,31),(10-a,31),arrowprops=dict(arrowstyle='<->',color=navy,lw=1.4))
    ax.text(5,32.4,['10 platser','6,63 platser'][j],fontsize=12,weight='bold',ha='center')
    ax.set_xlim(-6,16)
    ax.set_ylim(0,37)
    ax.set_yticks([0,10,20,30],['0','10 %','20 %','30 %'])
    ax.set_xticks([-5,0,5,10,15])
    ax.tick_params(length=0,pad=6)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#d6dedd')
fig.text(.065,.058,'Våg A',color=A,weight='bold',fontsize=13)
fig.text(.14,.058,'Våg B',color=B,weight='bold',fontsize=13)
fig.text(.22,.058,'Streckat visar samma vågor på var sitt nät.   ·   Höjd anger intensitet per plats.',fontsize=12)
fig.savefig(root.parents[1]/'docs/vaxelverkan.png',dpi=150)
