from pathlib import Path
from html import escape
import csv
b=Path(__file__).resolve().parent
assets=[]
for f,w,h,kind in list(csv.reader((b/'digital/sizes.csv').open()))[1:]:
 assets.append((f.removeprefix('exports/').removesuffix('.png'), 'digital/'+f, 'digital/'+f.replace('exports/','source/').replace('.png','.svg'),f'{w} × {h}'))
for f in sorted((b/'print/preview').glob('*.png')):
 assets.append(('print/'+f.stem,str(f.relative_to(b)),'print/source/'+f.stem+'.svg','<a href="print/pdf/'+f.stem+'.pdf">Print PDF</a>'))
for f in sorted((b/'logo').glob('*.png')):
 assets.append(('logo/'+f.stem,str(f.relative_to(b)),'logo/'+f.stem+'.svg','Master'))
for n in ['fresco','mosaic']:
 assets.append(('logo/'+n,'logo/'+n+'.svg','logo/'+n+'.svg','Product'))
for f in sorted((b/'web/geometry').glob('*.svg')):
 path=str(f.relative_to(b))
 assets.append(('geometry/'+f.stem,path,path,'Composition'))
assets.sort(key=lambda a: (['geometry','campaign','print','logo','compositions','web','social','app'].index(a[0].split('/')[0]),a[0]))
rows=''
for name,pic,edit,dim in assets:
 assert (b/pic).exists() and (b/edit).exists(),name
 rows+=f'<figure><a href="{pic}"><img loading="lazy" alt="{name}" src="{pic}"></a><figcaption>{name.replace("/"," / ")}<br>{dim} · <a href="{edit}">SVG</a> · <a href="{pic}" download>Download</a></figcaption></figure>\n'
(b/'catalog.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Studio files</title>
<style>body{margin:0 5%;font:16px Arial;background:#f8f9f8;color:#101111}header{position:sticky;top:0;background:#f8f9f8;padding:18px 0;display:flex;align-items:center;gap:18px;flex-wrap:wrap;border-bottom:1px solid}input,select{font:inherit;padding:10px;border:1px solid #bbb;max-width:100%}a{color:inherit;text-underline-offset:4px}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:30px 18px;padding:22px 0}figure{margin:0}img{width:100%;height:200px;object-fit:contain;background:#eee}img[src*="source.svg"],img[src*="inverse.png"],img[src*="mark-white"]{background:#212225}img[src*="services.svg"]{background:#ef7c7c}figcaption{line-height:1.7;font-size:14px}a:hover{color:#a73333}</style>
<header><a href="specimen.html"><b>FMZBL STUDIO</b></a> <span>Identity 04</span><select aria-label="Type"><option value="">All files</option>'''+''.join(f'<option>{k}</option>' for k in ['social','campaign','web','app','geometry','print','logo','compositions'])+'''</select><input type="search" placeholder="Platform, design or size" aria-label="Find design"><output></output></header><main>'''+rows+'''</main><script>
const input=document.querySelector('input'),type=document.querySelector('select');
function update(){
let count=0;
for(const fig of document.querySelectorAll('figure')){
const name=fig.textContent.toLowerCase();
fig.hidden=!name.startsWith(type.value)||!input.value.toLowerCase().trim().split(/\\s+/).every(q=>name.includes(q));
if(!fig.hidden)count++;
}
document.querySelector('output').value=count+' designs'
}
document.oninput=update;update()
</script></html>''')
print('catalog',len(assets))
