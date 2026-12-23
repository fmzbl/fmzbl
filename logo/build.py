"""Construct the studio mark on a 52-unit grid with a 9-unit spiral pitch."""
from math import sin,cos,pi
from pathlib import Path
import subprocess
base=Path(__file__).resolve().parent
def point(t):
 r=4.25+9*t/(2*pi)
 return (26+r*cos(t),26+r*sin(t))
def slope(t):
 r=4.25+9*t/(2*pi)
 return (9/(2*pi)*cos(t)-r*sin(t),9/(2*pi)*sin(t)+r*cos(t))
def pair(pos):return ' '.join(f'{x:.5f}'.rstrip('0').rstrip('.') for x in pos)
def turn(a,b):
 n=round((b-a)*8/pi);h=(b-a)/n
 out='M'+pair(point(a))
 for i in range(n):
  t=a+i*h;u=t+h
  ctrl=lambda j,k:pair([p+k*h*d/3 for p,d in zip(point(j),slope(j))])
  out+=' C'+ctrl(t,1)+' '+ctrl(u,-1)+' '+pair(point(u))
 return out
curve=' '.join(turn(i*pi,(i+1)*pi) for i in [0,2])+ ' '+turn(4*pi,4.5*pi)
def mark(coral='#ef7c7c',white='#f8f9f8',ink='#212225'):
 return f'''<path fill="{white}" d="M0 26a26 26 0 0 0 52 0Z"/>
<path fill="none" stroke="{ink}" stroke-width="1.5" stroke-linecap="round" d="{curve}"/>
<path fill="{coral}" d="M0 26a26 26 0 0 1 52 0Z"/>
<circle fill="{ink}" cx="26" cy="13" r="13"/>'''
def save(name,body,w=52,h=52,px=1024,pdf=False):
 path=base/(name+'.svg')
 path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="FMZBL STUDIO">\n{body}\n</svg>\n')
 for ext in (['png','pdf'] if pdf else ['png']):
  subprocess.run(['inkscape',str(path),'--export-width='+str(px),'--export-text-to-path','--export-filename='+str(path.with_suffix('.'+ext))],check=True)
for name in ('mark','mark-invert','favicon'):save(name,mark(),px=128 if name=='favicon' else 1024,pdf=name=='mark')
save('mark-on-coral',mark('#f8f9f8'))
save('mark-invert-badge','<circle cx="27" cy="27" r="27"/><g transform="translate(1 1)">'+mark()+'</g>',54,54)
for name,color in [('ink','#212225'),('white','#f8f9f8')]:
 save('mark-'+name,f'<path fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round" d="{curve}"/><path fill="none" stroke="{color}" stroke-width="1.5" d="M.75 26a25.25 25.25 0 0 1 50.5 0Z"/><circle cx="26" cy="13" r="13" fill="{color}"/>')
for name,vertical,inverse in [('fmzbl-inline',0,0),('fmzbl-inverse',0,1),('fmzbl-stacked',1,0),('lockup',1,0)]:
 text='<text font-family="Liberation Sans,Arial,sans-serif" font-weight="700" letter-spacing="-1.7" font-size="27" fill="'+('#f8f9f8' if inverse else '#101111')+'" x="61" y="24">FMZBL<tspan x="61" y="46">STUDIO</tspan></text>'
 if not vertical:text=text.split(' x="61"')[0]+' x="61" y="35">FMZBL STUDIO</text>'
 save(name,mark()+text,164 if vertical else 251,52,2048,True)
