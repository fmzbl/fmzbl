"""Render editable studio masters into platform exports. Requires Inkscape."""
from pathlib import Path
from html import escape
from concurrent.futures import ThreadPoolExecutor
import subprocess, csv, re
base=Path(__file__).resolve().parent
ink,coral,paper='#101111','#ef7c7c','#f8f9f8'
def art(name,x,y,w,tint=False):
 s=(base.parent/'logo'/(name+'.svg')).read_text()
 size=int(re.search(r'viewBox="0 0 (\d+)',s)[1])
 if tint:s=s.replace(ink,paper)
 return f'<g transform="translate({x} {y}) scale({w/size})">'+s.split('>',1)[1].split('</svg>')[0]+'</g>'
def label(x,y,size,txt,color=ink,bold=False,align='start'):
 return f'<text x="{x}" y="{y}" font-family="Liberation Sans,Arial,sans-serif" font-weight="{700 if bold else 400}" text-anchor="{align}" font-size="{size}" letter-spacing="{-size*(.065 if bold else .024)}" fill="{color}">{escape(txt)}</text>'
def form(name,x,y,w,theme='paper'):
 # All applications use the same master curves and intersections as the site.
 raw=(base.parent/'web/geometry'/(name+'.svg')).read_text()
 view=int(re.search(r'viewBox="0 0 (\d+)',raw)[1])
 paths=raw.split('>',1)[1].split('</svg>')[0]
 paths=paths.replace('overlap','cut'+name+str(int(x))+'x'+str(int(y)))
 if theme=='dark' and name!='source':
  paths=paths.replace('#212225','TEMP').replace('#f8f9f8','#212225').replace('TEMP','#f8f9f8')
 if theme=='coral' and name!='services':
  paths=paths.replace('#ef7c7c','TEMP').replace('#f8f9f8','#ef7c7c').replace('TEMP','#f8f9f8')
 return f'<g transform="translate({x} {y}) scale({w/view})">{paths}</g>'
def design(w,h,kind):
 graphite='#212225'
 bg=paper;fg=ink;u=min(w,h)
 if kind in ('avatar','app'):
  size=u*(.78 if kind=='avatar' else .84)
  a=art('mark',(w-size)/2,(h-size)/2,size)
 elif kind in ('pattern','light'):
  dark=kind=='pattern'
  if dark:bg=graphite
  theme='dark' if dark else 'paper'
  a=form('east',w-h*.74,-h*.23,h*.96,theme)+form('studio',w*.26,-.14*h,h*2.1,theme)+form('mosaic',w*.63,h*.42,h,theme)
 elif kind in ('cover','banner','og','signature','youtube'):
  dark=kind in ('youtube','cover')
  if dark:bg=graphite;fg=paper
  theme='dark' if dark else 'paper'
  size=min(h*.52,w*.18)
  if kind=='youtube':size=w*.107
  x=(w-2.96*size)/2;y=(h-size)/2
  a=art('mark',x,y,size)+label(x+size*1.17,y+size*.47,size*.48,'FMZBL',fg,True)+label(x+size*1.17,y+size*.87,size*.48,'STUDIO',fg,True)
  sw=min(w*.18,h*.61)
  if kind!='signature':a+=form('west',0,h*.87-sw*1.4,sw,theme)+form('east',w-sw,h*.055,sw,theme)
 else:
  title,desc={'fresco':('Fresco','Program a team of AI agents.'),'mosaic':('Mosaic','Write AI workflows as programs.'),'studio':('FMZBL STUDIO','Software and AI.'),'services':('Services','AI for the systems that run your business.')}[kind]
  theme='paper'
  if kind=='fresco':bg=graphite;fg=paper;theme='dark'
  if kind=='services':bg=coral;theme='coral'
  tall=h/w>1.47;wide=w/h>1.18
  left=w*.076;top=h*(.17 if tall else .097);bottom=h*(.78 if tall else .90)
  logo={'fresco':'fresco','mosaic':'mosaic','services':'mark-on-coral','studio':'mark'}[kind]
  sz=.084*u
  a=art(logo,left,top-sz*.55,sz,kind=='fresco')
  a+=label(left+sz*1.25,top+.002*u,.032*u,'FMZBL STUDIO' if kind!='studio' else 'Montevideo, Uruguay',fg,True)
  if wide:
   n=h*.75
   a+=form(kind,w*.78-n*.5,h*.5-n*(.324 if kind=='studio' else .45),n,theme) if kind!='services' else form(kind,w-.94*n,h-n*110/187,n,theme)
   a+=label(left,h*.56,u*(.095 if kind=='studio' else .127),title,fg,True)+label(left,h*.65,.041*u,desc,fg)
   a+=label(left,bottom,.032*u,'fmzbl.com',fg)
  else:
   n=w*(.70 if kind in ('studio','services') else .56)
   if kind=='services':
    a+=form('west',0,h*.30,w*.23,theme)+form('services',w-.88*n,h*.57-n*110/187,n,theme)
   elif kind=='studio':
    a+=form('studio',w-n*.95,h*.43-n*.30,n,theme)
   else:a+=form(kind,w-.94*n,h*.44-.45*n,n,theme)
   a+=label(left,bottom-.084*u,u*(.094 if kind=='studio' else .139),title,fg,True)+label(left,bottom,.043*u,desc,fg)
 return f'<rect width="{w}" height="{h}" fill="{bg}"/>'+a
def release_design(w,h,which):
 u=min(w,h)
 bg=paper; fg=ink
 left=w*.06; top=h*.105
 a='<rect width="%d" height="%d" fill="%s"/>'%(w,h,bg)
 # top row: studio mark + name, release eyebrow
 sz=u*.078
 a+=art('mark',left,top-sz*.42,sz,False)
 a+=label(left+sz*1.3,top+.006*u,.03*u,'FMZBL STUDIO',fg,True)
 a+=label(w-left,top+.004*u,.025*u,'OPEN SOURCE RELEASE','#ef7c7c',True,'end')
 if which=='fresco-mosaic':
  title='Fresco + Mosaic'; desc='Agent orchestration and a workflow language.'
 else:
  title='Fresco' if which=='fresco' else 'Mosaic'
  desc='Program a team of AI agents.' if which=='fresco' else 'Write AI workflows as programs.'
 title_size=u*(.125 if which=='fresco-mosaic' else .16)
 desc_size=u*.047
 base_y=h*.60 if which=='fresco-mosaic' else h*.62
 a+=label(left,base_y,title_size,title,fg,True)
 a+=label(left,base_y+desc_size*1.55,desc_size,desc,fg)
 if which=='fresco-mosaic':
  n=u*.42
  a+=art('fresco',w*.51,base_y-n*.91,n,False)
  a+=art('mosaic',w*.755,base_y-n*.91,n,False)
 elif which=='fresco':
  n=u*.50
  a+=art('fresco',w*.73-n*.5,h*.44-n*.45,n,False)
 else:
  n=u*.50
  a+=art('mosaic',w*.73-n*.5,h*.44-n*.45,n,False)
 a+=label(left,h*.905,.026*u,'fmzbl.com/'+('fresco.html' if which=='fresco' else 'mosaic.html' if which=='mosaic' else ''),fg,True)
 a+=label(w-left,h*.905,.023*u,'AGPL-3.0-or-later',fg,False,'end')
 return a
jobs=[]
def add(path,w,h,kind):
 src=base/'source'/(path+'.svg');out=base/'exports'/(path+'.png')
 for f in (src,out):f.parent.mkdir(exist_ok=True,parents=True)
 src.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>FMZBL STUDIO · {kind}</title>'+design(w,h,kind)+'</svg>')
 jobs.append((src,out,w,h,kind))
def render(job):
 src,out,*_=job
 subprocess.run(['inkscape',str(src),'--export-area-page','--export-filename='+str(out)],check=True,stderr=subprocess.DEVNULL)
if __name__=='__main__':
 for n in (16,32,48,64,128,180,192,256,512,1024):add('app/icon-'+str(n),n,n,'app')
 for name,w,h,k in [('og-default',1200,630,'og'),('email-signature',880,240,'signature'),('wallpaper',3840,2160,'cover'),('github-preview',1280,640,'og'),('meeting-background',1920,1080,'youtube')]:
  add('web/'+name,w,h,k)
 for plat in 'instagram facebook threads linkedin x bluesky mastodon tiktok youtube pinterest snapchat reddit discord twitch github behance dribbble whatsapp telegram signal substack medium vimeo patreon slack wechat line tumblr'.split():
  dim={'linkedin':400,'x':400,'github':500,'youtube':800}.get(plat,1080)
  add('social/'+plat+'/avatar',dim,dim,'avatar')
 headers={'x':(1500,500),'bluesky':(3000,1000),'linkedin':(1512,256),'facebook':(1640,720),'youtube':(2560,1440),'twitch':(1200,480),'mastodon':(1500,500),'reddit':(1920,384),'behance':(3200,410),'discord':(960,540),'patreon':(1600,400),'tumblr':(3000,1055),'vimeo':(1920,1080)}
 for plat,(w,h) in headers.items():
  k='youtube' if plat=='youtube' else 'pattern' if plat in ('reddit','behance','linkedin') else 'cover'
  add('social/'+plat+'/header',w,h,k)
 for path,w,h in [('linkedin/personal-cover',1584,396),('linkedin/company-share',1200,627),('github/repository',1280,640),('substack/newsletter',1200,600),('instagram/grid',1080,1440),('pinterest/pin',1000,1500),('facebook/post',1200,630),('dribbble/shot',1600,1200),('behance/project',1616,1264),('youtube/thumbnail',1280,720),('twitch/offline',1920,1080),('threads/feed',1080,1350),('bluesky/share',1200,675),('x/post',1600,900),('mastodon/share',1200,630)]:
  add('social/'+path,w,h,'studio' if 'personal' not in path else 'cover')
 for plat in ('instagram','snapchat','tiktok','youtube','facebook','whatsapp','telegram'):
  add('social/'+plat+'/vertical',1080,1920,'studio')
 for which in ('fresco','mosaic','fresco-mosaic'):
  for plat,w,h in [('linkedin',1200,627),('x',1600,900)]:
   src=base/'source'/f'social/{plat}/{which}-release.svg'; out=base/'exports'/f'social/{plat}/{which}-release.png'
   for f in (src,out):f.parent.mkdir(exist_ok=True,parents=True)
   src.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>FMZBL STUDIO · {which} release</title>'+release_design(w,h,which)+'</svg>')
   jobs.append((src,out,w,h,'release'))
 for item in ('studio','fresco','mosaic','services'):
  for fmt,w,h in [('square',1080,1080),('portrait',1080,1350),('vertical',1080,1920),('landscape',1600,900)]:
   add(f'campaign/{item}/{fmt}',w,h,item)
 for name,rev in [('light',False),('dark',True)]:
  add('compositions/'+name,1664,208,'pattern' if rev else 'light')
 with (base/'sizes.csv').open('w') as f:
  csv.writer(f).writerows([['File','Width','Height','Design']]+[[str(out.relative_to(base)),w,h,k] for src,out,w,h,k in jobs])
 with ThreadPoolExecutor(4) as pool:list(pool.map(render,jobs))
 print(len(jobs),'exports')
