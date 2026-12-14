"""Swedish figure with one point for each measured response."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check import np,json,load,root,cv
r=load(96)
old=json.loads((root.parent/'energy_center/ring96.json').read_text())['full']
d=np.array(r['measured'][0])
rows=[('Tidigare fält · korrigerat',np.array(old['response'][0])/old['gradient'],'#677889'),
      ('Likformigt · samma 7',d[:7],'#00776b'),('Likformigt · 23 nya',d[7:],'#b64f1d')]
fig,ax=plt.subplots(figsize=(10.5,4.7))
fig.subplots_adjust(left=.275,right=.86,top=.72,bottom=.22)
fg='#162f40'
fig.text(.04,.87,'Hur lika svarar vågpaketen?',weight='bold',fontsize=20,color=fg)
fig.text(.04,.787,'Varje punkt visar ett paket. Procenttalen anger spridningen relativt gruppens medelvärde.',fontsize=11,color=fg)
for i,(label,v,c) in enumerate(rows):
    levels=[]
    for x in sorted(v):
        for h in [0,1,-1,2,-2,3,-3,4,-4]:
            if all(abs(x-a)>.0058 or h!=b for a,b in levels):
                levels.append((x,h))
                break
    assert len(levels)==len(v)
    X,Y=np.array(levels).T
    ax.hlines(2-i,1.74,2,color='#dfe6e9')
    ax.scatter(X,2-i+Y*.165,s=54,color=c,edgecolor='white',linewidth=.75,zorder=3)
    ax.text(1.735,2-i,label,va='center',ha='right',color=fg,fontsize=11)
    ax.text(2.005,2-i,('%.2f %%'%cv(v)).replace('.',','),va='center',weight='bold',color=c,fontsize=13)
ax.spines[:].set_visible(False)
ax.set(xlim=(1.74,2),ylim=(-.68,2.4),yticks=[],xticks=np.arange(1.75,2.01,.05))
ax.set_xticklabels(['%.2f'%x for x in np.arange(1.75,2.01,.05)])
ax.set_xticklabels([x.get_text().replace('.',',') for x in ax.get_xticklabels()])
ax.tick_params(length=0,pad=7,colors=fg,labelsize=11)
ax.set_xlabel('Startacceleration delad med fältstyrkan',color=fg,fontsize=12,labelpad=9)
fig.savefig(root.parents[1]/'docs/likformigt-falt.png',dpi=145)
