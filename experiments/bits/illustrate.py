"""One measured space-time diagram and a standalone interactive version."""
from pathlib import Path
from traps import step

DOCS=Path(__file__).resolve().parents[2]/'docs'
teal,ink,amber,pale='#00776f','#132f40','#b7500b','#e2e9e9'


def make_svg():
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="664" viewBox="0 0 1040 664" role="img">',
       '<title>Tre pulser på en kedja. Två kollisioner skapar spår som fångar den tredje rörelsen.</title>',
       '<rect width="1040" height="664" fill="#f7f9f6"/>',
       '<g font-family="Segoe UI, Arial, sans-serif" fill="#132f40">']
    def label(x,y,txt,size=16,color=ink,bold=400,align='start'):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{color}" font-weight="{bold}">{txt}</text>')
    def line(x,y,x1,y1,color,width=1):
        s.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{color}" stroke-width="{width}" fill="none" stroke-linecap="round"/>')
    label(42,36,'25A    /    INFORMATION OCH MINNE',15,teal,700)
    label(42,81,'Tre pulser skapar en egen klocka',36,ink,700)
    label(42,115,'Läs nedåt i tiden. Varje diagonal visar en puls som går ett steg per tick.',19)
    for offset,col,name in [(44,teal,'Rörelse'),(215,amber,'Sparat spår')]:
        line(offset,148,offset+30,148,col,4)
        label(offset+41,154,name,17)
    for x0,mode,title,subtitle in [(86,'live','Med minne','Två spår håller kvar en puls.'),
                                   (578,'no_read','Utan avläsning','Spåren finns kvar. Alla pulser lämnar området.')]:
        label(x0,201,title,22,ink,700)
        label(x0,227,subtitle,16)
        def x(i): return x0+20*i
        def y(t): return 273+12*t
        for i in range(0,21,2):
            line(x(i),y(0),x(i),y(28),pale)
            label(x(i),258,str(i),14,ink,400,'middle')
        for t in range(0,29,4):
            line(x(0),y(t),x(20),y(t),pale)
            label(x0-17,y(t)+5,str(t),15,ink,400,'end')
        state=(1<<18,(1<<2)|(1<<10),0)
        changes=[]
        for t in range(28):
            l,r,m=state
            for i in range(21):
                if (m>>i)&1: line(x(i),y(t),x(i),y(t+1),amber,3)
                for bits,v in [(l,-1),(r,1)]:
                    if (bits>>i)&1 and 0<=i+v<=20:
                        line(x(i),y(t),x(i+v),y(t+1),teal,4)
            state=step(state,(1<<21)-1,mode)
            changes.extend((i,t+1) for i in range(21) if ((m^state[2])>>i)&1)
        for i,t in changes:
            s.append(f'<circle cx="{x(i)}" cy="{y(t)}" r="6" fill="{amber}" stroke="white" stroke-width="2"/>')
        assert changes==[(14,4),(10,8)]
        label(x0,643,'Period 8 steg mellan plats 10 och 14' if mode=='live' else 'Ingen periodisk rörelse',17,teal,600)
    return ''.join(s+['</g></svg>'])


if __name__=='__main__':
    (DOCS/'tre-pulser.svg').write_text(make_svg(), encoding='utf-8')
