from geo import *
from pathlib import Path
import qrcode,subprocess,fitz,zxingcpp
from PIL import Image
from html import escape
red='#8b2934';ink='#183e37';gold='#b58639';paper='#f7efdf';blue='#28566a'
def start():
 global out
 out=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="154mm" height="111mm" viewBox="0 0 154 111" font-family="Liberation Sans" fill="'+ink+'"><defs><clipPath id="crop"><rect y="12" width="154" height="88"/></clipPath></defs>']
 rect(0,0,154,111,paper)
def add(s):out.append(s)
def group(n):add(f'<g id="{n}" inkscape:groupmode="layer" inkscape:label="{n}">')
def end():add('</g>')
def rect(x,y,w,h,c):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def txt(x,y,s,z=2.5,c=ink,a='start',b=0,ser=False,halo=False,rot=0):
 f='Georgia, Noto Serif' if ser else 'Liberation Sans'
 h='stroke="#f7efdf" stroke-width=".85" paint-order="stroke" stroke-linejoin="round"' if halo else ''
 add(f'<text transform="translate({x} {y}) rotate({rot})" font-family="{f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{700 if b else 400}" {h}>{escape(str(s))}</text>')
def path(a,c='none',s='none',w=0,d=''):
 coords=' '.join(f'{x:.3f},{y:.3f}' for x,y in a)
 add(f'<path d="M{coords}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {d}/>')
def badge(x,y,n,c=red,r=2.45):
 add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{paper}" stroke-width=".35"/>')
 txt(x,y+.9,n,2.65,'white','middle',1)
def anchor(x,y):
 add(f'<g transform="translate({x} {y})" stroke="{blue}" stroke-width=".43" fill="none"><circle cy="-1.42" r=".49"/><path d="M0 -1V1.6M-1 -0.5H1M-1.6 0Q0 3 1.6 0"/></g>')
def qr(x,y):
 q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=4)
 q.add_data('https://turrettales.de/');m=q.get_matrix();n=len(m)
 d=''.join(f'M{i} {j}h1v1h-1z' for j,row in enumerate(m) for i,v in enumerate(row) if v)
 body=f'<rect width="{n}" height="{n}" fill="white"/><path fill="black" d="{d}"/>'
 Path('assets/qr/guide.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="24mm" height="24mm" viewBox="0 0 {n} {n}">{body}</svg>')
 add(f'<g id="guide-qr" transform="translate({x} {y}) scale({24/n})">{body}</g>')
def save(side):
 f='layouts/'+side
 Path(f+'.svg').write_text('\n'.join(out)+'</svg>')
 subprocess.run(['inkscape',f+'.svg','--export-text-to-path','-o','print/'+side+'-DRAFT.pdf'],check=True)
start()
add('<g clip-path="url(#crop)">')
group('Rivers')
for w in water:
 for g in getattr(w,'geoms',[w]):
  if g.geom_type=='Polygon':
   path(g.exterior.coords,'#a9cbd0')
   for ring in g.interiors:path(ring.coords,paper)
end()
group('Parks')
for a in green:path(a,'#dbe1bf')
end()
group('Streets')
for a,h,n in roads:
 if h not in ['construction','proposed']:path(a,s='#fffefa',w=1.3 if h in ['primary','secondary','tertiary','residential'] else .53)
end()
group('Buildings')
for b in build:
 for g in getattr(b,'geoms',[b]):
  if g.geom_type=='Polygon' and g.area>.05:
   path(g.exterior.coords,'#dfd0b9')
   for r in g.interiors:path(r.coords,paper)
end()
group('Squares')
for j,g in enumerate(areas):
 if j!=4:path(g.exterior.coords,'#efce88')
end()
group('Piers')
for i,a,r in piers:
 path(a,s='#6e8885',w=.36)
 x,y=LineString(a).centroid.coords[0]
 if r and int(r)<=9 and r!='7':
  anchor(x+3,y);txt(x+5.1,y+.8,r,2.45,blue,b=1)
 if i.startswith('689169'):anchor(x,y-2.2)
end()
group('Walk-provisional')
assert not any(line.intersection(b).length>.001 for b in build)
path(line.coords,s=paper,w=1.05)
path(line.coords,s=red,w=.52,d='stroke-dasharray="1.25 1"')
end()
group('Labels')
for x,y,s,r in [(40,34,'M O S E L L E',-6),(108,60,'R H I N E',0)]:
 txt(x,y,s,3.3,blue,'middle',1,True,False,r)
for x,y,s,r in [(42,47,'Peter-Altmeier-Ufer',-6),(84,81,'Konrad-Adenauer-Ufer',-78),(57,62.5,'Firmungstraße',15),(70,53,'Kastorhof',-5)]:
 txt(x,y,s,2.15,ink,'middle',0,False,True,r)
txt(89,20,'Deutsches Eck',2.8,ink,'end',1,True,True)
txt(81,44,'Basilika St. Kastor',2.6,ink,'end',1,True,True)
txt(10,21,'N',2.6,ink,'middle',1,False,True)
path([(10,22),(8,29),(10,27),(12,29),(10,22)],ink)
end()
group('Services')
for x,y,k in poi:
 if x<7 or x>99 or y>96:continue
 if k=='pharmacy':badge(x,y,'+',ink,1.95)
 elif k=='office':badge(x+5,y,'i',blue,1.95)
 elif (87.8<x<89 or 83<x<85 or 36<x<37):
  if x<40:
   path([(x,y),(x+2,y+3)],s=blue,w=.24);x+=2;y+=4
  rect(x-2.35,y-1.55,4.7,3.1,blue);txt(x,y+.72,'WC',2.05,'white','middle',1)
end()
group('Miniatures')
for i,(x,y,n) in enumerate([(41,73,'Schängelbar'),(48,53,'Rathaus'),(27,76,'Pyramid'),(21,48,'Mühlenschänke'),(35,50,'Liebfrauenkirche'),(65,81,'Historiensäule'),(31,83,'Forum Confluentes, carousel, wheel'),(51,71,'Nativity – position pending'),(94,30,'Kaiser-Wilhelm-Denkmal'),(86,48,'St. Kastor')]):
 add(f'<g id="mini-{i+1}" transform="translate({x} {y}) scale(1)"><title>{n}</title><path d="M0 -1.9L1.7 0 0 1.9 -1.7 0Z" fill="{gold}" stroke="{paper}" stroke-width=".35"/></g>')
end()
group('Markets')
for j,g in enumerate(areas):
 x,y=g.centroid.coords[0]
 if j==6:y-=2.7
 badge(x,y,j+1)
for n,(x,y) in zip(names,[(44,77),(51,58.5),(21.5,70),(15,52.5),(35,55.3),(68,78),(31,93)]):
 txt(x,y,n,2.38,'#443a32','middle',1,False,True)
txt(49,80,'Nativity · Rathaus',2.15,ink,'middle',1,False,True)
end();end()
group('Key')
rect(118,57,30,40,paper)
rect(118,57,30,.4,gold)
txt(133,62,'DIGITAL GUIDE',2.8,red,'middle',1,True)
qr(121,64)
txt(133,92,'Scan to explore',2.55,ink,'middle',1)
txt(133,95.3,'turrettales.de',2.3,ink,'middle')
end()
group('Header')
txt(7,9.7,'KOBLENZ  ·  CHRISTMAS MARKETS 2026',4.05,'#782b35',b=1,ser=True)
txt(147,9.6,'Pocket Map & Digital Guide',2.9,ink,'end',1)
end()
group('Legend')
path([(7,102.8),(13,102.8)],s=red,w=.5,d='stroke-dasharray="1 1"')
txt(14,103.6,'Walk');anchor(25,102.7);txt(28,103.6,'Pier')
txt(35,103.6,'WC Public toilets · + Pharmacy · i Tourist Information',2.28)
txt(147,103.6,'© OpenStreetMap contributors · ODbL · osm.org/copyright',1.97,ink,'end')
end();save('front')
start()
group('Headline')
txt(7,12,'NEVER GET LOST IN KOBLENZ',4.8,red,b=1,ser=True)
txt(7,17,'Find the Christmas markets. Find your way back to your ship.',2.85,b=1)
rect(7,20,140,.25,gold)
end()
copy=[('Look for golden angels','above the wine pavilion.'),('Find the Advent calendar','on the town hall façade.'),('Look up at the tall','Christmas pyramid.'),('Browse the food stalls','by the Mühlenschänke.'),('Explore the small market','beside the twin towers.'),('Follow the city’s history','up the carved column.'),('Spot the carousel and','the Ferris wheel.')]
for j,n in enumerate(names):
 x=7+(j%4)*35.5;y=23+(j//4)*29
 group(f'photo-{j+1}')
 rect(x,y,33.5,13,'#e8dcc3')
 txt(x+16.75,y+7.4,f'PHOTO  0{j+1}',2.2,'#83693d','middle',1)
 badge(x+3,y+3,j+1)
 end();group(f'copy-{j+1}')
 txt(x,y+17,n,2.85,red,b=1,ser=True)
 for k,s in enumerate(copy[j]):txt(x,y+21+k*3.1,s,2.47)
 end()
group('Guide-tip')
rect(113.5,52,33.5,25,ink)
txt(116,57,'A LOCAL TIP',2.8,'#f5d490',b=1,ser=True)
for k,s in enumerate(['Try the Glühwein at','Schängelbar. Local','winegrowers make it','with their own wine.']):txt(116,62+k*3.6,s,2.6,'white')
end()
group('Postcards')
rect(0,81,154,30,'#eddfc2')
txt(7,89,'TAKE A PIECE OF KOBLENZ HOME',3.65,red,b=1,ser=True)
txt(7,94,'Original postcards from Koblenz',2.8)
txt(7,103,'Anatoly Basin — Certified Tour Guide · BVGD',2.8,b=1)
rect(96,84,29,19,paper);txt(110.5,94,'POSTCARD',2.25,gold,'middle',1)
end();group('Seal-placeholder')
add(f'<circle cx="137" cy="93.5" r="9" stroke="{red}" stroke-dasharray=".6 .6" fill="none"/>')
for k,s in enumerate(['ALL YEAR','ROUND']):txt(137,93+k*3,s,2.3,red,'middle',1,True)
end();save('back')
pdf=fitz.open()
for side in ['front','back']:
 f='print/'+side+'-DRAFT.pdf'
 d=fitz.open(f);p=d[0];r=p.rect;b=3*72/25.4
 p.set_bleedbox(r);p.set_trimbox(r+(b,b,-b,-b))
 d.saveIncr();pdf.insert_pdf(d)
 p.set_cropbox(p.trimbox)
 pix=p.get_pixmap(dpi=300);pix.save('preview/'+side+'.png')
 im=Image.open('preview/'+side+'.png')
 if side=='front':assert zxingcpp.read_barcode(im).text=='https://turrettales.de/'
 im.thumbnail((840,620));im.save('/tmp/'+side+'.png')
pdf.save('print/pair-DRAFT.pdf')
for p in pdf:p.set_cropbox(p.trimbox)
pdf.save('preview/proof.pdf')
