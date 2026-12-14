import poster,sys
selected='--poster' in sys.argv
import art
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
 content=escape(str(s)).replace('Schängelbar','<tspan font-weight="700">Schängelbar</tspan>')
 add(f'<text transform="translate({x} {y}) rotate({rot})" font-family="{f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{700 if b else 400}" {h}>{content}</text>')
def path(a,c='none',s='none',w=0,d=''):
 coords=' '.join(f'{x:.3f},{y:.3f}' for x,y in a)
 add(f'<path d="M{coords}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {d}/>')
def badge(x,y,n,c=red,r=2.45):
 add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{paper}" stroke-width=".35"/>')
 txt(x,y+.9,n,2.65,'white','middle',1)
def anchor(x,y):
 add(f'<g transform="translate({x} {y})" stroke="{blue}" stroke-width=".43" fill="none"><circle cy="-1.42" r=".49"/><path d="M0 -1V1.6M-1 -0.5H1M-1.6 0Q0 3 1.6 0"/></g>')
def qr(x,y,name='guide',size=24,url='https://turrettales.de/'):
 q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=4)
 q.add_data(url);m=q.get_matrix();n=len(m)
 d=''.join(f'M{i} {j}h1v1h-1z' for j,row in enumerate(m) for i,v in enumerate(row) if v)
 body=f'<rect width="{n}" height="{n}" fill="white"/><path fill="black" d="{d}"/>'
 Path(f'assets/qr/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}mm" height="{size}mm" viewBox="0 0 {n} {n}">{body}</svg>')
 add(f'<g id="{name}-qr" transform="translate({x} {y}) scale({size/n})">{body}</g>')
def save(side):
 f='layouts/'+side
 Path(f+'.svg').write_text('\n'.join(out)+'</svg>')
 subprocess.run(['inkscape',f+'.svg','--export-text-to-path','-o','print/'+side+'-A6.pdf'],check=True)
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
 if i in rhine_ids and r in {'1','2','3','4','5'}:
  if r=='2':y+=1.35
  anchor(x+3,y);txt(x+5.1,y+.8,r,2.45,blue,b=1)
 if i=='689169202':anchor(x,y-2.2)
for b in berths:
 x,y=xy((b['lon'],b['lat']))
 anchor(x,y-4)
 txt(x+2.3,y-3.25,b['title'].split()[-1],2.45,blue,b=1)
 path([(x,y-2.3),(x,y)],s=blue,w=.28)
end()
group('Walk-provisional')
assert not any(line.intersection(b).length>.001 for b in build)
path(line.coords,s=paper,w=1.05)
path(line.coords,s=red,w=.52,d='stroke-dasharray="1.25 1"')
end()
group('Labels')
for x,y,s,r in [(36,31,'M O S E L L E',-6),(108,60,'R H I N E',0)]:
 txt(x,y,s,3.3,blue,'middle',1,True,False,r)
for x,y,s,r in [(42,47,'Peter-Altmeier-Ufer',-6),(84,81,'Konrad-Adenauer-Ufer',-78),(57,62.5,'Firmungstraße',15),(70,53,'Kastorhof',-5)]:
 txt(x,y,s,2.27,ink,'middle',0,False,True,r)
txt(106.5,20.8,'Deutsches Eck',2.85,ink,'middle',1,False,True)
txt(79,44,'Basilica of St. Castor',2.6,ink,'end',1,True,True)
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
positions=[(40,70,8.5),(49,51,8.5),(19.8,77.4,10.6),(15,59,8.3),(38.7,60.9,9.2),(72,68,8.5),(27.9,81.45,7.4),(53.6,71.5,9.4),(98.4,28.5,13.3),(88,44,10.5)]
if selected:
 add(poster.sheet())
 positions[:8]=[(39.6,70,8.5),(49,51,9.3),(19.2,77.4,8.8),(15,59,9.9),(38.7,61,9),(72,67.1,8.9),(27.9,81.4,7.7),(53.6,71.5,9.5)]
for i,(x,y,w) in enumerate(positions,1):
 add(f'<g id="mini-{i}">'+(poster.icon(i,x,y,w) if selected and i<=8 else art.miniature(i,x,y,w))+'</g>')
end()
group('Markets')
for j,g in enumerate(areas):
 x,y=g.centroid.coords[0]
 if j==6:y-=2.7
 if j==5:y-=1.1
 badge(x,y,j+1)
for n,(x,y) in zip(names,[(44,77),(51,58.5),(21.5,70),(14.5,51.7),(34,53.8),(68,78.4),(31,93)]):
 txt(x,y,n,2.38,'#443a32','middle',1,False,True)
end()
group('Nativity-star')
for cx,cy in [(53.6,67.65),(44.6,80.3)]:
 points=[]
 for j in range(16):
  angle=j*math.pi/8
  radius=.59 if j%2 else (1.68 if j%4==0 else 1.24)
  points.append((cx+radius*math.sin(angle),cy-radius*math.cos(angle)))
 points.append(points[0])
 path(points,paper,paper,.74)
 path(points,'#ffcb42','#86501d',.23)
txt(47.1,81.1,'Nativity · Town Hall courtyard',2.29,ink,'start',1,False,True)
end()
group('Old-town-WC')
for node,(location,x,y) in old_town_wc.items():
 u,v=P[node]
 add(f'<g id="wc-{node}"><title>{location}</title>')
 for color,width in [(paper,.78),(blue,.35)]:
  path([(x,y),(u,v)],s=color,w=width)
 add(f'<circle cx="{u}" cy="{v}" r=".53" fill="{blue}" stroke="{paper}" stroke-width=".15"/>')
 rect(x-2.95,y-2,5.9,4,paper)
 rect(x-2.7,y-1.75,5.4,3.5,blue)
 txt(x,y+.8,'WC',2.24,'white','middle',1)
 end()
add('<g id="wc-tip" transform="translate(62.25 98.7) scale(.8) translate(-62.25 -98.7)">')
rect(44,83.5,36.5,15.2,paper)
rect(44,83.5,36.5,.4,blue)
txt(45.3,87,'WC · Passage between 3 & 5',2.36,blue,b=1)
txt(45.3,90.2,'WC · Görresplatz car park',2.36,blue,b=1)
txt(45.3,94,'You can also ask to use the',2.49,ink)
txt(45.3,97.1,'toilet at a café or restaurant.',2.49,ink)
end()
end();end()
group('Ehrenbreitstein')
add('<g clip-path="url(#crop)">')
fort=json.loads(Path('source/geojson/fortress.geojson').read_text())
path([xy(p) for p in fort['geometry']['coordinates'][0]],'#e4d7b8','#cdb997',.24)
cable=shape(170857755)
path(cable,s=paper,w=.82)
path(cable,s=blue,w=.31)
x,y=P['633604642']
add(f'<circle cx="{x}" cy="{y}" r=".85" fill="{blue}"/>')
x,y=LineString(cable).interpolate(.32,normalized=True).coords[0]
add(f'<g transform="translate({x} {y})"><path d="M-1 .8L1 -.8M0 0V1.6" stroke="{blue}" stroke-width=".48"/><rect x="-2.6" y="1.5" width="5.2" height="3.9" rx="1" fill="{red}" stroke="{paper}" stroke-width=".25"/><path d="M-2 2.2h1.7v1.7H-2zM.3 2.2H2v1.7H.3z" fill="{paper}"/></g>')
txt(x+1.6,y-2.9,'Cable car',2.4,blue,'middle',1,False,True,-39)
end()
add('<g id="fortress-art" transform="translate(120 19.5) scale(.275)">'+Path('assets/miniatures/11.svg').read_text().split('>',1)[1].rsplit('</svg>',1)[0]+'</g>')
txt(134,37.3,'Ehrenbreitstein',3.08,ink,'middle',1,True,True)
txt(134,40.5,'F O R T R E S S',2.24,ink,'middle',1,False,True)
txt(134,45.8,'Christmas Garden',2.88,red,'middle',1,True,True)
txt(134,49.5,'Ticketed light trail',2.44,ink,'middle',0,False,True)
end()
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
txt(147,103.6,'© OpenStreetMap contributors · ODbL · osm.org/copyright',2.02,ink,'end')
end();save('front')
start()
group('Headline')
txt(7,11.3,'NEVER GET LOST IN KOBLENZ',4.42,red,b=1,ser=True)
txt(7,16.9,'Find the Christmas markets. Find your way back to your ship.',2.85,b=1)
rect(94,6,0.28,12,gold)
txt(97,9,'Markets 2 & 5 end on 22 Dec.',2.6,red,b=1)
txt(97,13,'All closed 24–26 Dec and 1 Jan.',2.6,ink)
txt(97,17,'Fewer stalls from 23 Dec.',2.6,ink)
rect(7,20,140,.25,gold)
end()
copy=[('Look for golden angels','above the Schängelbar.'),('Find the Advent calendar','on the town hall roof.'),('Look up at the tall','Christmas pyramid.'),('Stop for a snack at','the windmill stall.'),('Explore the small market','beside the twin towers.'),('Discover local history','on the History Column.'),('Find the market beside','Forum Confluentes.')]
for j,n in enumerate(names):
 x=7+(j%4)*35.5;y=23+(j//4)*29
 group(f'photo-{j+1}')
 add(art.scene(j+1,x,y))
 badge(x+3.4,y+3.4,j+1)
 end();group(f'copy-{j+1}')
 txt(x,y+17,n,2.8,red,b=1,ser=True)
 for k,s in enumerate(copy[j]):txt(x,y+21+k*3.1,s,2.57)
 end()
group('Guide-tip')
rect(113.5,52,33.5,25,ink)
txt(116,57,'A LOCAL TIP',2.8,'#f5d490',b=1,ser=True)
tip=['Try the mulled wine at','Schängelbar (No. 1),','made by local winegrowers','from their own wine.']
for k,s in enumerate(tip):
 txt(115.6,61.8+k*3.7,s,2.4,'white',b=(k==1))
end()
group('Postcards')
rect(0,81,154,30,'#eddfc2')
txt(7,87.6,'TAKE A PIECE OF KOBLENZ HOME',3.65,red,b=1,ser=True)
txt(7,92.1,'Ask your guide about original Koblenz postcards.',2.78)
txt(7,98.7,'Anatoly Basin — Certified Tour Guide · BVGD',2.85,b=1)
txt(7,103,'Photography & postcard designs © 2026 Anatoly Basin',2.33)
qr(72.5,83.5,'postcards',20,'https://turrettales.de/postcards/')
txt(69,95.45,'Explore our postcard collection.',2.65,red,'end',1)
add('<g transform="translate(128 92) scale(.74) translate(-128 -92)">')
# Show the artwork from both series without the web poster's captions and CTA.
add('<clipPath id="card-window"><rect x="82" y="84" width="46" height="15.8" rx=".7"/></clipPath><g clip-path="url(#card-window)">')
add(art.raster(Path('assets/postcards/collection-1.jpg'),82,76.98,46,46*2/3))
end()
end()
txt(111,103.3,'Rhine Castles  ·  Koblenz',2.33,ink,'middle',1)
end()
group('Seal')
add('<g transform="translate(129 84.4) scale(.079)"><clipPath id="wax-edge"><path d="M6 114 C7 93 23 85 29 60 Q35 29 63 25 L122 9 Q153 0 170 20 L208 51 Q222 63 220 90 L225 123 Q230 145 206 165 L164 209 Q139 234 109 211 L61 198 Q36 196 29 171 Q4 134 6 114Z"/></clipPath><g clip-path="url(#wax-edge)">')
add(art.raster(Path('assets/branding/seal.jpg'),0,0,232,225,unit=.079))
end();end()
end();save('back')
pdf=fitz.open()
for side in ['front','back']:
 f='print/'+side+'-A6.pdf'
 d=fitz.open(f);p=d[0];r=p.rect;b=3*72/25.4
 p.set_bleedbox(r);p.set_trimbox(r+(b,b,-b,-b))
 compact=d.tobytes(garbage=4,deflate=True)
 d.close()
 Path(f).write_bytes(compact)
 d=fitz.open(f);p=d[0]
 pdf.insert_pdf(d)
 p.set_cropbox(p.trimbox)
 pix=p.get_pixmap(dpi=300);pix.save('preview/'+side+'.png')
 im=Image.open('preview/'+side+'.png')
 if side=='front':assert zxingcpp.read_barcode(im).text=='https://turrettales.de/'
 im.thumbnail((840,620));im.save('/tmp/'+side+'.png')
pdf.save('print/pair-A6.pdf')
for p in pdf:p.set_cropbox(p.trimbox)
pdf.save('preview/proof.pdf')
