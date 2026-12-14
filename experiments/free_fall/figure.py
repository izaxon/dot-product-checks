"""Show the paired phase patterns and measured initial acceleration."""
from orientation import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
if Path('C:/Windows/Fonts/segoeui.ttf').exists():plt.rcParams['font.family']='Segoe UI'
navy='#102e41'
green='#007367'
orange='#b24a1f'
bg='#f6f7f4'
plt.rcParams.update({'text.color':navy,'xtick.color':'#3e5a67','ytick.color':'#3e5a67','font.size':12,'axes.labelcolor':navy})
fig=plt.figure(figsize=(11,4.7),facecolor=bg)
fig.text(.055,.864,'Samma intensitet, olika acceleration',fontsize=23,weight='bold')
fig.text(.055,.763,'Fältet pekar åt höger. Plus och minus visar vågens fas före släppet.',fontsize=14)
p=patterns()
d=json.loads((root/'orientation20.json').read_text())
for i,c in enumerate((orange,green)):
    left=.055+i*.227
    ax=fig.add_axes([left,.144,.188,.469],facecolor=bg)
    ax.set_aspect('equal')
    ax.set_xlim(-.58,4.58)
    ax.set_ylim(-.58,4.58)
    ax.axis('off')
    for j in range(5):
        for k in range(5):
            v=p[i+1,j,k]
            ax.add_patch(plt.Circle((k,4-j),.45,color=green if v>0 else orange))
            ax.text(k,4-j,'+' if v>0 else '−',ha='center',va='center',fontsize=15,color='white',weight='bold')
    fig.text(left+.094,.644,'Paket '+'AB'[i],ha='center',fontsize=14,weight='bold')
ax=fig.add_axes([.564,.15,.37,.45],facecolor=bg)
fig.text(.535,.644,'Startacceleration',fontsize=14,weight='bold')
for i,c in enumerate((orange,green)):
    v=F*d['live']['measured'][1+i]
    ax.barh([1-i],[v],height=.45,color=c)
    ax.text(v+.001,1-i,('%.3f'%v).replace('.',','),va='center',fontsize=14,weight='bold')
ax.set_yticks([1,0],['A','B'],weight='bold',fontsize=14)
ax.set_xlim(0,.032)
ax.set_ylim(-.6,1.6)
ax.set_xticks([])
ax.tick_params(length=0,pad=10)
for s in ax.spines.values():s.set_visible(False)
fig.text(.055,.054,'Rutorna visar tecknet på amplituden. Beloppet på varje plats är detsamma i båda paketen.',fontsize=12)
fig.savefig(root.parents[1]/'docs/fritt-fall.png',dpi=145)
