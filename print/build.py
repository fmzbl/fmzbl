#!/usr/bin/env python3
"""Build FMZBL STUDIO print stationery masters and press PDFs from editable SVGs."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source"
PDF = ROOT / "pdf"
BADGE = ROOT.parent / "logo/mark.svg"
symbol = BADGE.read_text().split('>',1)[1].rsplit('</svg>',1)[0]
BLACK, CORAL, GREY = "#000000", "#EF7C7C", "#666666"
FONT = "Helvetica, Arial, sans-serif"

def svg(name, w, h, body, view=None):
    view = view or f"0 0 {w} {h}"
    xml = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}mm" height="{h}mm" viewBox="{view}">
<title>{name}</title><desc>Editable FMZBL STUDIO print master. Colors: black, paper, logo coral. Type: Helvetica-like sans.</desc>
<defs><symbol id="badge" viewBox="0 0 52 52">{symbol}</symbol></defs>
{body}</svg>'''
    marks = f'M0 3H2 M3 0V2 M{w-3} 0V2 M{w-2} 3H{w} M0 {h-3}H2 M3 {h-2}V{h} M{w-3} {h-2}V{h} M{w-2} {h-3}H{w}'
    import re
    xml = re.sub(r'<g stroke="#000" stroke-width=".22">.*?</g>', f'<g stroke="#000" stroke-width=".12"><path d="{marks}"/></g>', xml)
    (SRC / f"{name}.svg").write_text(xml)

def render(name):
    source = SRC / f"{name}.svg"
    subprocess.run(["inkscape", str(source), "--export-area-page","--export-text-to-path", "--export-filename", str(PDF / f"{name}.pdf")], check=True, stdout=subprocess.DEVNULL)

# A4 letterhead with 3 mm bleed; calm header and utility footer.
body = '''<rect width="216" height="303" fill="#f8f9f8"/><rect x="3" y="3" width="210" height="297" fill="#f8f9f8"/>
<use xlink:href="#badge" x="20" y="19" width="12" height="12"/>
<text x="37" y="24" font-family="Helvetica, Arial, sans-serif" font-size="3.6" font-weight="700">FMZBL STUDIO</text>
<text x="37" y="29" font-family="Helvetica, Arial, sans-serif" font-size="2.5" fill="#666666">Software and AI</text>
<rect x="20" y="37" width="176" height=".35" fill="#000000"/><rect x="20" y="37" width="12" height=".8" fill="#EF7C7C"/>
<rect x="20" y="280" width="176" height=".35" fill="#000000"/>
<text x="20" y="287" font-family="Helvetica, Arial, sans-serif" font-size="2.5">hello@fmzbl.com</text>
<text x="196" y="287" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="2.5">fmzbl.com  ·  Based in Montevideo, Uruguay</text>
<g stroke="#000" stroke-width=".22"><path d="M0 3h2m1-3v2M213 0v2m0 1h3M0 300h2m1 1v2m210-3h3m-3 1v2"/></g>'''
svg("letterhead-a4",216,303,body)

# DL envelope, 220 x 110 mm trim, 3 mm bleed. Return mark at upper left, no fictitious address.
body = '''<rect width="226" height="116" fill="#f8f9f8"/><rect x="3" y="3" width="220" height="110" fill="#f8f9f8"/>
<use xlink:href="#badge" x="14" y="15" width="10" height="10"/>
<text x="28" y="19" font-family="Helvetica, Arial, sans-serif" font-size="3.2" font-weight="700">FMZBL STUDIO</text>
<text x="28" y="24" font-family="Helvetica, Arial, sans-serif" font-size="2.3" fill="#666666">hello@fmzbl.com  ·  fmzbl.com</text>
<rect x="14" y="31" width="9" height=".7" fill="#EF7C7C"/>
<g stroke="#000" stroke-width=".22"><path d="M0 3h2m1-3v2M223 0v2m0 1h3M0 113h2m1 1v2m220-3h3m-3 1v2"/></g>'''
svg("envelope-dl",226,116,body)

# Correspondence note, A6 portrait, two-sided masters with 3 mm bleed.
body = '''<rect width="111" height="154" fill="#f8f9f8"/><rect x="3" y="3" width="105" height="148" fill="#f8f9f8"/>
<use xlink:href="#badge" x="14" y="15" width="13" height="13"/>
<text x="32" y="21" font-family="Helvetica, Arial, sans-serif" font-size="3.7" font-weight="700">FMZBL STUDIO</text>
<text x="32" y="27" font-family="Helvetica, Arial, sans-serif" font-size="2.5" fill="#666666">Software and AI</text>
<rect x="14" y="35" width="83" height=".3" fill="#000000"/><rect x="14" y="35" width="10" height=".7" fill="#EF7C7C"/>
<text x="14" y="142" font-family="Helvetica, Arial, sans-serif" font-size="2.5">hello@fmzbl.com</text>
<text x="97" y="142" text-anchor="end" font-family="Helvetica, Arial, sans-serif" font-size="2.5">fmzbl.com</text>
<g stroke="#000" stroke-width=".22"><path d="M0 3h2m1-3v2M108 0v2m0 1h3M0 151h2m1 1v2m105-3h3m-3 1v2"/></g>'''
svg("correspondence-card-a6",111,154,body)


import sys,fitz
sys.path.insert(0,str(ROOT.parent/'digital'))
from build import art,label,form,ink,paper,coral
sizes={}
def sheet(name,w,h,bg,body):
 W=w+6;H=h+6
 sizes[name]=(W,H)
 svg(name,W,H,f'<rect width="{W}" height="{H}" fill="{bg}"/>'+body)
def wrap(x,y,inner):
 return f'<g transform="translate({x} {y})">{inner}</g>'
for name,w,h in [('business-card',85,55),('card-90',90,50),('card-us',88.9,50.8)]:
 W=w+6;H=h+6
 front=art('mark-on-coral',10,10,13)+label(10,H-10,4.5,'FMZBL STUDIO',ink,True)+form('services',W-48,H-56*110/187,56)
 sheet(name+'-front',w,h,coral,front)
 back=label(9,14,4.7,'FMZBL STUDIO',ink,True)+label(9,19,2.8,'Software and AI')+label(9,H-15,3.4,'hello@fmzbl.com')+label(9,H-10,3.4,'fmzbl.com')+form('east',W-21,11,21)
 sheet(name+'-back',w,h,paper,back)
sheet('founder-back',85,55,ink,label(9,15,4.7,'Facundo Mendizábal',paper,True)+label(9,21,3,'Founder',paper)+label(9,46,3.1,'hello@fmzbl.com',paper)+label(9,51,3.1,'Montevideo, Uruguay',paper)+form('mosaic',62,28,30,'dark'))
sheet('postcard',148,105,paper,form('west',0,27,36)+form('studio',65,25,83)+label(10,16,5,'FMZBL STUDIO',ink,True)+label(10,100,4,'Software and AI     /     Montevideo, Uruguay'))
sheet('poster-a3',297,420,ink,label(19,38,12,'FMZBL STUDIO',paper,True)+label(19,91,24,'Software',paper,True)+label(19,114,24,'and AI.',paper,True)+form('source',57,147,274)+form('west',0,213,90,'dark')+label(19,392,9,'Montevideo, Uruguay',paper)+label(284,392,9,'fmzbl.com',paper,False,'end'))
sheet('sticker-square',60,60,paper,art('mark',8,8,50))
sheet('lanyard-badge',90,120,paper,form('east',76,5,20)+art('mark',34,17,28)+label(48,58,6,'FMZBL STUDIO',ink,True,'middle')+label(48,87,7,'Facundo',ink,True,'middle')+label(48,97,4,'Founder',ink,False,'middle'))
for name,x,y,w,variant in [('letterhead-a4',188,3,28,'east'),('envelope-dl',200,70,26,'east'),('correspondence-card-a6',72,8,38,'studio')]:
 source=SRC/(name+'.svg')
 source.write_text(source.read_text().replace('</svg>',form(variant,x,y,w)+'</svg>'))
sheet('poster-fresco',297,420,'#212225',art('fresco',19,21,30,True)+label(57,40,10,'FMZBL STUDIO',paper,True)+form('fresco',83,63,230,'dark')+label(19,329,47,'Fresco',paper,True)+label(19,350,11,'Program a team of AI agents.',paper)+label(19,397,8,'fmzbl.com/fresco.html',paper))
sheet('poster-mosaic',297,420,paper,art('mosaic',19,21,30)+label(57,40,10,'FMZBL STUDIO',ink,True)+form('mosaic',83,63,230)+label(19,329,47,'Mosaic',ink,True)+label(19,350,11,'Write AI workflows as programs.')+label(19,397,8,'fmzbl.com/mosaic.html'))
for src in sorted(SRC.glob('*.svg')):
 name=src.stem
 render(name)
 path=PDF/(name+'.pdf')
 with fitz.open(path) as doc:
  page=doc[0];box=page.rect;d=3*72/25.4
  page.set_trimbox(fitz.Rect(d,d,box.width-d,box.height-d))
  page.set_bleedbox(box)
  doc.saveIncr()
  page.get_pixmap(matrix=fitz.Matrix(680/box.width,680/box.width)).save(ROOT/'preview'/(name+'.png'))
for prefix in ['business-card','card-90','card-us']:
 with fitz.open() as doc:
  for side in ('front','back'):
   with fitz.open(PDF/(prefix+'-'+side+'.pdf')) as src:doc.insert_pdf(src)
  doc.save(PDF/(prefix+'-duplex.pdf'))
