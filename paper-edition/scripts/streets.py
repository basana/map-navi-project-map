from geo import *
from pathlib import Path
import qrcode,subprocess,fitz,zxingcpp
from PIL import Image
from html import escape
red='#8b2934';ink='#183e37';gold='#b58639';paper='#ffffff';blue='#28566a'
def start():
 global out
 out=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="154mm" height="111mm" viewBox="0 0 154 111" font-family="Liberation Sans" fill="'+ink+'"><defs><clipPath id="crop"><rect x="3" y="11" width="111" height="89"/></clipPath></defs>']
 rect(0,0,154,111,paper)
def add(s):out.append(s)
def group(n):add(f'<g id="{n}" inkscape:groupmode="layer" inkscape:label="{n}">')
def end():add('</g>')
def rect(x,y,w,h,c):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def txt(x,y,s,z=2.5,c=ink,a='start',b=0,ser=False,halo=False,rot=0):
 f='Georgia, Noto Serif' if ser else 'Liberation Sans'
 h='stroke="#ffffff" stroke-width=".85" paint-order="stroke" stroke-linejoin="round"' if halo else ''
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
start()
add('<g clip-path="url(#crop)"><g transform="translate(-13 -13) scale(1.20)">')
rect(0,0,154,111,'#d7cdbb')
group('Rivers')
for w in water:
 for g in getattr(w,'geoms',[w]):
  if g.geom_type=='Polygon':
   path(g.exterior.coords,'#95cbdc')
   for ring in g.interiors:path(ring.coords,paper)
end()
group('Parks')
for a in green:path(a,'#dbe1bf')
end()
group('Blocks')
for b in build:
 for g in getattr(b,'geoms',[b]):
  if g.geom_type=='Polygon' and g.area>.05:path(g.exterior.coords,'#beb6a6')
end()
group('Street network')
public=[]
for (kind,i),e in db.items():
 if kind!='way':continue
 t=tags(e);h=t.get('highway')
 if h not in 'primary secondary tertiary residential unclassified pedestrian living_street footway path steps'.split():continue
 if t.get('tunnel')=='yes' or 'indoor' in t or any(t.get(k) in ['private','no','customers','permit'] for k in ('access','foot')):continue
 a=shape(i)
 if not frame.intersects(LineString(a)):continue
 if t.get('area')=='yes':
  if h=='pedestrian':path(a,'#fffdf4')
  continue
 w=1.75 if t.get('name') else .68
 public.append((a,w))
for a,w in public:path(a,s='#918a7f',w=w+.22)
for a,w in public:path(a,s='white',w=w)
end()
group('Market squares')
for j,g in enumerate(areas):
 if j!=4:path(g.exterior.coords,'#ffda8b')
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
for x,y,s,r in [(54.4,65.3,'Firmungstraße',15),(80.1,72.9,'Rheinstraße',14),(53.5,55,'Eltzerhofstraße',-82),(76,59.9,'Kastorpfaffenstraße',-81),(44.5,54.5,'Kornpfortstraße',-76),(27.35,53.3,'Münzstraße',-74),(18.4,73.6,'Löhrstraße',-66),(34.6,55.8,'Mehlgasse',-66),(36,45,'Peter-Altmeier-Ufer',-4),(88,81,'Konrad-Adenauer-Ufer',-77),(83.5,54.4,'Kastorhof',12),(38.4,68.0,'Entenpfuhl',-21),(53.5,80.7,'Schanzenpforte',17)]:
 txt(x,y,s,2.03 if s in ['Kastorpfaffenstraße','Rheinstraße','Konrad-Adenauer-Ufer'] else 2.1,'#172a30','middle',1,False,True,r)
txt(34.6,79.8,'Clemensstr.',1.94,'#172a30','middle',1,False,True,17)
txt(42,36,'M O S E L L E',3,blue,'middle',1,True,False,-5)
txt(97.5,84,'R H I N E',3,blue,'middle',1,True,False,-77)
txt(84,27,'Deutsches Eck',2.7,ink,'middle',1,True,True)
txt(82,48,'St. Castor',2.5,ink,'middle',1,True,True)
txt(17,35,'N',2.5,ink,'middle',1)
path([(17,36),(15,42),(17,40),(19,42),(17,36)],ink)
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
group('Markets')
for j,g in enumerate(areas):
 x,y=g.centroid.coords[0]
 if j==6:y-=1.5
 if j==1:y+=.6
 if j==2:x-=.7
 if j==5:y-=1.1
 badge(x,y,j+1,r=2.15)
end()
group('Nativity-star')
for cx,cy in [(53.6,67.65)]:
 points=[]
 for j in range(16):
  angle=j*math.pi/8
  radius=.59 if j%2 else (1.68 if j%4==0 else 1.24)
  points.append((cx+radius*math.sin(angle),cy-radius*math.cos(angle)))
 points.append(points[0])
 path(points,paper,paper,.74)
 path(points,'#ffcb42','#86501d',.23)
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
end()
end();end()
rect(114,11,40,89,'#faf4e5')
txt(6,8.8,'KOBLENZ',4.6,red,b=1,ser=True)
txt(36,8.6,'CHRISTMAS MARKETS   /   2026',3,ink,b=1)
txt(148,8.6,'OLD TOWN',3,ink,'end',1)
for j,n in enumerate(names):
 y=15.8+j*6.05
 badge(118,y,j+1,r=2.2);txt(121.5,y+.9,n,2.7,ink,b=1)
txt(118,59.3,'★',4,red,'middle',1)
txt(121.5,59,'Nativity · Town Hall',2.61,ink,b=1)
for j,t in enumerate(['WC   Between 3 & 5','WC   Car park at 6','Ask cafés for access.']):
 txt(116.5,65+j*3.6,t,2.48,blue,b=j<2)
txt(132,98,'Scan for GPS',2.65,ink,'middle',1)
def qr(x,y,name='guide',size=24,url='https://turrettales.de/'):
 q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=4)
 q.add_data(url);m=q.get_matrix();n=len(m)
 d=''.join(f'M{i} {j}h1v1h-1z' for j,row in enumerate(m) for i,v in enumerate(row) if v)
 body=f'<rect width="{n}" height="{n}" fill="white"/><path fill="black" d="{d}"/>'
 add(f'<g id="{name}-qr" transform="translate({x} {y}) scale({size/n})">{body}</g>')
qr(121.5,74,'gps',21)
path([(6,103.5),(13,103.5)],s=red,w=.55,d='stroke-dasharray="1.25 1"')
txt(14,104.4,'Walk',2.55);anchor(25,103.5);txt(28,104.4,'Pier    WC  Toilets    +  Pharmacy    i  Info',2.45)
txt(148,104.4,'© OpenStreetMap contributors · ODbL · osm.org/copyright',2.21,ink,'end')
Path('streets/front.svg').write_text('\n'.join(out)+'</svg>')
subprocess.run(['inkscape','streets/front.svg','--export-text-to-path','-o','streets/front.pdf'],check=True)
doc=fitz.open('streets/front.pdf')
p=doc[0];p.set_cropbox(fitz.Rect(3,3,151,108)*fitz.Matrix(72/25.4,72/25.4))
doc.save('streets/proof.pdf')
p.get_pixmap(dpi=160).save('streets/front.png')
# Keep the A6 trim visible at actual size on a household printer.
import xml.etree.ElementTree as ET
ET.parse('streets/front.svg')
mm=72/25.4
sheet=fitz.open()
page=sheet.new_page(width=210*mm,height=297*mm)
for i,(pdf,title) in enumerate([(fitz.open('preview/proof.pdf'),'01    ORIGINAL'),(doc,'02    STREET TEST')]):
 y=29+125*i
 target=fitz.Rect(31,y,179,y+105)*fitz.Matrix(mm,mm)
 page.insert_text((31*mm,(y-4)*mm),title+'    /    A6    148 x 105 mm',fontsize=10)
 box=pdf[0].rect
 page.show_pdf_page(target,pdf,0,clip=fitz.Rect(box.width/2-74*mm,box.height/2-52.5*mm,box.width/2+74*mm,box.height/2+52.5*mm))
 page.draw_rect(target,color=(.5,.5,.5),width=.35)
page.insert_text((31*mm,275*mm),'PRINT AT 100%   /   Measure this line: 50 mm',fontsize=10)
page.draw_line((31*mm,279*mm),(81*mm,279*mm),width=1)
sheet.save('streets/compare-A4.pdf',garbage=4,deflate=True)
pix=p.get_pixmap(dpi=300)
assert 'https://turrettales.de/' in [v.text for v in zxingcpp.read_barcodes(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))]
