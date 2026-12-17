"""Space-time plot of B2 from exact channel updates, including the blank control."""
from pathlib import Path
from scan import advance, rule

DOCS=Path(__file__).resolve().parents[2]/'docs'
ink,teal,amber,grey='#132f40','#00796d','#b34d14','#486374'
data=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="744" viewBox="0 0 1120 744" role="img">',
      '<title>Två rörliga bitar per plats. Fri passage, återgång eller radering beroende på det lokala mönstret och sondens ankomsttid.</title>',
      '<rect width="1120" height="744" fill="#f7faf8"/><g font-family="Segoe UI, Arial, sans-serif">']


def text(x,y,s,size=16,c=ink,w=400,anchor='start'):
    data.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{c}" font-weight="{w}">{s}</text>')


def line(x,y,x1,y1,c,width=1):
    data.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{c}" stroke-width="{width}" fill="none" stroke-linecap="round"/>')


def panel(x0,j,title,sub,caption,extra):
    text(x0,206,title,21,ink,700)
    text(x0,233,sub,16,grey)
    X=lambda p:x0+16*(p+9)
    Y=lambda k:282+17*(k-16)
    for p in range(-9,10):
        line(X(p),Y(16),X(p),Y(34),'#c4d2d7' if not p else '#8ca4a7',1 if p%3==0 else .5)
        if p%3==0:
            text(X(p),268,str(p),14,grey,400,'middle')
    for k in range(16,35,3):
        line(X(-9),Y(k),X(9),Y(k),'#d7e3e3')
        text(X(-9)-10,Y(k)+5,str(k),14,grey,400,'end')
    state=((-3,1),(0,1),(4,1 if not j else -1))
    g=rule('B',2)
    for _ in range(65 if j==2 else 64):
        state=advance(state,g,'B')
    state=((-24,1),)+state
    for k in range(34):
        if k>=16:
            for p,d in state:
                if max(abs(p),abs(p+d))<=9:
                    line(X(p),Y(k),X(p+d),Y(k+1),teal if d==1 else amber,4)
        state=advance(state,g,'B')
    text(x0,630,caption,20,teal if j<2 else amber,700)
    text(x0,657,extra,16)
    text(x0,689,'',14)


if __name__=='__main__':
    text(44,40,'25B   /   TVÅ BITAR PER PLATS   /   REGEL B2',16,teal,700)
    text(44,87,'Ett steg avgör om minnet finns kvar',38,ink,700)
    text(44,121,'Läs nedåt i tiden. Samma sond kommer från vänster. Siffrorna upptill visar position, de till vänster visar tid efter sändning.',17)
    for x,c,s in [(45,teal,'Åt höger'),(204,amber,'Åt vänster')]:
        line(x,152,x+28,152,c,4)
        text(x+38,158,s,16,c,700)
    panel(60,0,'Tomt område','Sond vid steg 64','Fri passage','En puls fortsätter åt höger.')
    panel(421,1,'Lagrad rörelse','Sond vid steg 64','Minnet återställs av regeln','En puls går tillbaka åt vänster.')
    panel(782,2,'Samma rörelse, annan fas','Sond vid steg 65','Minnet raderas','Tre pulser lämnar området.')
    line(44,685,1076,685,'#ccdada')
    text(44,716,'Färgen visar riktning. En utgående puls kan inte identifieras som den ursprungliga sonden.',16,grey)
    (DOCS/'rorligt-minne.svg').write_text(''.join(data+['</g></svg>']),encoding='utf-8')
