"""Check master geometry, digital exports, office images and web package."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from PIL import Image
import csv
import re
base=Path(__file__).resolve().parent
def verify_svg(path):
 root=ET.parse(path).getroot()
 for circle in root.iter('{http://www.w3.org/2000/svg}circle'):
  if tuple(circle.get(k) for k in ('cx','cy','r'))==('26','13','13'):
   color='#f8f9f8' if path.stem=='mark-white' else '#212225'
   assert circle.get('fill')==color,path
   assert any(p.get('stroke')==color and p.get('stroke-width')=='1.5' for p in root.iter('{http://www.w3.org/2000/svg}path')),path
for folder in ('logo','print/source','digital/source'):
 for p in (base/folder).rglob('*.svg'):verify_svg(p)
images={(base/'logo'/name).read_bytes() for name in ('mark.png','mark-on-coral.png')}
for f in (base/'office').glob('*.*x'):
 if f.suffix in ['.docx','.pptx']:
  with ZipFile(f) as z:assert images.intersection(z.read(n) for n in z.namelist() if '/media/' in n),f
for name,w,h,kind in list(csv.reader((base/'digital/sizes.csv').open()))[1:]:
 with Image.open(base/'digital'/name) as im:
  assert im.size==(int(w),int(h))
  if kind in ('avatar','app') and int(w)>24:
   assert im.convert('RGB').getpixel((im.width//2,im.height//3))==(33,34,37),name
def svg_geometry(data):
 text=data.decode()
 text=re.sub(r'#[0-9a-fA-F]{6}','#COLOR',text)
 text=re.sub(r'aria-label="[^"]*"','aria-label="MARK"',text)
 return text
with ZipFile(base/'web/website.zip') as z:
 for asset,master in [('fresco.svg','logo/fresco.svg'),('mosaic.svg','logo/mosaic.svg'),('mark.svg','logo/mark.svg'),('mark-on-coral.svg','logo/mark-on-coral.svg'),('studio.png','digital/exports/web/og-default.png'),('touch.png','digital/exports/app/icon-180.png')]:
  if asset.endswith('.svg'):
   assert svg_geometry(z.read('assets/'+asset))==svg_geometry((base/master).read_bytes()),asset
  else:
   assert z.read('assets/'+asset)==(base/master).read_bytes(),asset
print('SVGs, avatars, office marks and web exports verified')
