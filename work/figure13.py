import numpy as np, json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,PowerNorm
from matplotlib import font_manager
if Path('C:/Windows/Fonts/segoeui.ttf').exists():
    plt.rcParams['font.family']='Segoe UI'
plt.rcParams['text.color']='#123245'
plt.rcParams['axes.labelcolor']='#123245'
plt.rcParams['xtick.color']=plt.rcParams['ytick.color']='#345168'
base=Path('experiments/particles')
b=json.loads((base/'flight.json').read_text('utf8'))['branch']
cmap=LinearSegmentedColormap.from_list('water',['#09182e','#137486','#53e3c2','#ffdc75','#ffffe7'])
fig=plt.figure(figsize=(12,5.25),facecolor='#f6f7f4')
fig.text(.053,.885,'Samma våg, tre olika förlopp',fontsize=23,weight='bold')
fig.text(.053,.808,'Vid t = 300 kopieras vågen. Bara förbindelsernas fortsatta utveckling skiljer försöken åt.',fontsize=13.2)
for i,(k,title,cap) in enumerate([('live','Nätet svarar på vågen','Rör sig 16,7 platser'),('frozen','Nätet fryses','Rör sig 0,6 platser'),('flat','Nätet återställs och låses','Vågen sprids ut')]):
    x=.060+.311*i
    ax=fig.add_axes([x,.271,.289,.402])
    p=np.asarray(b[k]['P'])
    im=ax.imshow(np.roll(p,23,axis=1).T,cmap=cmap,norm=PowerNorm(.5,vmin=0,vmax=.30),aspect='auto',extent=[299.75,400.25,31.5,-.5],interpolation='nearest')
    ax.set_xticks([300,350,400])
    ax.set_yticks([])
    ax.tick_params(length=0,pad=4,labelsize=11)
    for s in ax.spines.values():s.set_visible(False)
    fig.text(x,.703,title,fontsize=14,weight='bold')
    fig.text(x,.174,cap,fontsize=13.8,color='#066863',weight='bold')
fig.text(.036,.47,'32 platser',rotation=90,ha='center',va='center',fontsize=12)
fig.text(.060,.061,'Tid från vänster till höger  ·  Varje rad är en plats på ringen',fontsize=11.6)
fig.text(.62,.061,'Intensitet',fontsize=11.6)
fig.colorbar(im,cax=fig.add_axes([.708,.067,.228,.022]),orientation='horizontal',ticks=[0,.075,.3])
fig.axes[-1].set_xticklabels(['0 %','7,5 %','≥ 30 %'])
fig.axes[-1].tick_params(length=0,labelsize=10)
for s in fig.axes[-1].spines.values():s.set_visible(False)
fig.savefig('outputs/vagpaket.png',dpi=150)
fig.savefig('preview13.png',dpi=82)
