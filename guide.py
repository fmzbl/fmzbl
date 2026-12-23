from pathlib import Path
import shutil
b=Path.home()/'fmzbl'
def img(file):return f'<img src="{file}" alt="{Path(file).stem}">'
def digital(path):return img('digital/exports/'+path+'.png')
def row(*pics):return '<div class="row">'+''.join(f'<div>{pic}</div>' for pic in pics)+'</div>'
def a(path,label):return f'<a href="{path}">{label} ↗</a>'
pages=[]
def page(title,body,visual,theme=''):
 n=len(pages)+1
 pages.append(f'<section class="{theme}"><header>FMZBL STUDIO <span>Identity 04　 /　 {n:02}</span></header><article>{visual}</article><div><h2>{title}</h2><p>{body}</p></div></section>')
page('Software and AI','Montevideo, Uruguay.　'+a('catalog.html','Browse all assets')+'　'+a('motion/index.html','Motion study'),digital('web/og-default'))
page('The human hand','AI should expand what people can do while leaving them in charge. Give people the evidence, the means to question a recommendation and the authority to change the outcome.',img('web/geometry/studio.svg'))
page('One studio','We created Fresco and Mosaic. We use them to build agent teams, products and infrastructure with clients. '+a('voice/README.md','Voice'),row(img('logo/fresco.svg'),img('logo/mosaic.svg')),'coral')
page('The geometry','Diameter 52. The graphite disc has radius 13. The horizontal axis bisects the mark. A 1.5-unit stroke traces the lower turns of a spiral with a 9-unit pitch. Leave a quarter diameter clear. '+a('logo/README.md','Construction'),'<div class="grid">'+img('logo/mark.svg')+'</div>')
page('Signatures','Use the borderless mark by default. On coral, choose the white crown. Use the ink drawing when one ink is available. Keep signatures upright and proportional.',row(img('logo/mark.svg'),img('logo/mark-on-coral.svg'),img('logo/mark-ink.svg')))
page('Color','Ink #101111 for text, graphite #212225 for the disc, spiral and open source, paper #F8F9F8 for reading and coral #EF7C7C for services. Use #A73333 for action text on paper. '+a('tokens.json','Tokens'),'<div class="colors">'+''.join('<div style="background:'+c+'"></div>' for c in ['#101111','#212225','#ef7c7c','#f8f9f8'])+'</div>')
page('Type','Use a tight bold Arial signature, Inter Tight Medium for interface text and IBM Plex Mono for code. For office templates, use Arial. Standard text starts at 16 px on screen.','<div class="type"><b>FMZBL STUDIO</b><br>From Montevideo, Uruguay<br><code>fresco catalog plan ./team.mosaic</code></div>','coral')
page('Separate forms','Use up to three shapes per group. On the website, keep them in the outer margins, clear of text, cards and controls. Simplify to single forms on narrow screens.',digital('compositions/dark'),'dark')
page('The geometry library','Start from these editable SVGs in web/geometry. Reserve these studies for full-bleed compositions. Website margins use circles, arcs and quarters drawn in CSS.',row(*[img('web/geometry/'+i+'.svg') for i in ['fresco','fresco-start','mosaic','mosaic-start','handbook']]))
page('At the edges','The Services crop meets the lower right edge. The graphite page balances an inverted overlap against its heading. Preserve the space between artwork and navigation.',row(img('web/firm.png'),img('web/open-source.png')))
page('Product motion' ,'The studio mark and wordmark never move. Hover lets the Fresco palette dabs settle and slides the two Mosaic rings into an infinity symbol without changing their shape. Selection completes the transition in about 340 ms. Reduced motion keeps links immediate. '+a('motion/index.html','Try motion'),row(img('logo/mark.svg'),img('logo/fresco.svg'),img('logo/mosaic.svg')))
page('Two entrances','Services takes the studio coral. Open source takes graphite. The homepage alone uses both panels. Use product symbols as direct paths to the manuals.',row(img('web/home.png'),img('web/mobile.png')))
page('Technical reading','Present the work first. Follow with examples, the commands to run them and the result to check. Search stays close to the table of contents.',row(img('web/fresco.png'),img('web/mosaic.png')))
page('Social applications','Keep profile crops simple. Pair a small avatar with a quieter wide header. Leave space for interface overlays. '+a('digital/sizes.csv','Size list')+'　'+a('research.md','Research'),row(digital('social/youtube/header'),digital('social/x/header')))
page('Campaigns','Each family has square, portrait, vertical and landscape versions. Keep one statement and a short supporting line. '+a('catalog.html','Choose a format'),row(*[digital('campaign/'+i+'/portrait') for i in ['studio','services','fresco','mosaic']]))
page('Business cards','The standard studio card is 85 × 55 mm. Put the mark on one side and contact details on the other. A founder back and two other trim sizes are available. '+a('print/pdf/business-card-duplex.pdf','Duplex PDF'),row(img('print/preview/business-card-front.png'),img('print/preview/founder-back.png')))
page('Stationery','Start with the editable SVG for changes. Supply the outlined PDF to the printer. Confirm profile, bleed, alignment, stock and proof before the run. '+a('print/README.md','Print handoff'),row(*[img('print/preview/'+i+'.png') for i in ['letterhead-a4','postcard','poster-a3','lanyard-badge']]))
page('Posters','Use the product marks for attribution, the larger intersections for recognition. The three A3 masters include 3 mm bleed.',row(*[img('print/preview/poster-'+i+'.png') for i in ['a3','fresco','mosaic']]))
page('Presentations','Use coral for the opening, paper for the working slides and graphite for the close. Keep copy editable. '+a('office/Studio.pptx','Studio deck'),row(img('office/slides/00.png'),img('office/slides/01.png'),img('office/slides/07.png')))
page('Distribution'  ,'Use the press kit for external introductions. Keep editable office documents and the full studio archive internal. '+a('press/FMZBL-studio-press.zip','Press kit')+'　'+a('office/previews/Studio.pdf','Studio PDF')+'　'+a('web/website.zip','Website'),img('logo/fmzbl-inverse.svg'),'dark')
(b/'specimen.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FMZBL STUDIO · Identity 04</title><style>
@font-face{font-family:Studio;src:url(web/fonts/inter-tight-medium.woff2)}@font-face{font-family:Mono;src:url(web/fonts/plex-mono-regular.woff2)}
@page{size:320mm 200mm;margin:0}*{box-sizing:border-box}body{margin:0;background:#dedede;font:500 1.65vw/1.45 Studio,Arial;color:#101111}
section{background:#f8f9f8;height:62.5vw;padding:4vw 6vw;margin:0 auto 1px;display:flex;flex-direction:column;justify-content:space-between;break-after:page}
header{display:flex;justify-content:space-between;align-items:center;font:bold 1.7vw Arial;letter-spacing:-.065em}span,code{font:1.2vw Mono;letter-spacing:0}article{display:flex;align-items:center;justify-content:center;height:32vw}
img{display:block;max-height:31vw;max-width:100%;margin:auto}article>img{max-width:76%}.row{display:flex;width:100%;gap:3vw;align-items:center}.row>div{min-width:0;flex:1}a{color:inherit;text-underline-offset:.2em}h2,p{margin:0}h2{font:500 3.5vw/1.16 Studio;letter-spacing:-.05em;margin-bottom:.8vw}
.dark{background:#212225;color:#f8f9f8}.coral{background:#ef7c7c}.grid{background:linear-gradient(#aaa4 1px, transparent 1px),linear-gradient(90deg,#aaa4 1px,transparent 1px);background-size:2vw 2vw;padding:2vw}.grid img{height:26vw;width:26vw}.colors{display:flex;height:23vw;width:100%;outline:1px solid #ccc}.colors div{flex:1}.type{font-size:4vw;letter-spacing:-.04em}.type b{font:700 8vw Arial;letter-spacing:-.075em}.type code{font-size:2vw}
@media print{section{margin:0;height:199.8mm}section:last-child{break-after:auto}}
@media screen and (max-width:650px){section{height:auto;min-height:80vw;gap:24px;padding:6vw}header{font-size:15px}span{font-size:11px}body{font-size:16px}h2{font-size:28px}}
</style>'''+''.join(pages)+'</html>')