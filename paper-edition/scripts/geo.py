from data import *
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import polygonize
import networkx as nx,math,json
def xy(p):return ((p[0]-7.592)*6.38e3+7,(50.3656-p[1])*10000+15)
P={i:xy(p) for i,p in N.items()}
def shape(i):return [P[j] for j in W[str(i)]]
def rel(i):
 a=[LineString(shape(m.get('ref'))) for m in db['relation',str(i)].findall('member') if m.get('role')=='outer']
 return max(polygonize(a),key=lambda p:p.area)
names=['Willi-Hörter-Platz','Jesuitenplatz','Am Plan','Münzplatz','Liebfrauenkirche','Josef-Görres-Platz','Zentralplatz']
pins=[(7.59836,50.36011),(7.598306,50.360611),(7.59506,50.36041),(7.594316,50.361473),(7.59537,50.36111),(7.60123,50.35988),(7.59651,50.35879)]
areas=[Polygon(shape(i)) for i in [1248028850,1311199556,1311784429]]+[rel(4151936),Polygon(shape(169014352)),Polygon(shape(1497156561)),rel(3831438)]
frame=box(0,12,154,100)
water=[rel(i).intersection(frame) for i in [2301859,11801435]]
# OSM Rhine gangways and matching pontoons, in pier order 1–5.
rhine_ids = {'108310606','157949488','108310607','108310602','108310604',
             '1196111514','1196111513','1196111512','1196111516','1196111511'}
G=nx.Graph();build=[];roads=[];green=[];piers=[];poi=[]
for (k,i),e in db.items():
 t=tags(e)
 if not t or k=='relation':continue
 a=shape(i) if k=='way' else [P[i]]
 p=LineString(a).centroid if len(a)>1 else Point(a[0])
 if not frame.buffer(10).contains(p) and (len(a)<2 or not frame.intersects(LineString(a))):continue
 if t.get('man_made')=='pier' and p.x>82 and i not in rhine_ids:continue
 h=t.get('highway')
 if len(a)>3 and a[0]==a[-1]:
  if 'building' in t and t.get('location')!='underground':build.append(Polygon(a).buffer(0))
  if t.get('leisure')=='park' or t.get('landuse')=='grass':green.append(a)
 if t.get('man_made')=='pier':piers.append((i,a,t.get('ref','')))
 if h and k=='way' and t.get('area')!='yes' and t.get('tunnel')!='yes':
  roads.append((a,h,t.get('name','')))
  if h in 'pedestrian footway steps living_street residential path'.split() and all(t.get(x,'yes') not in ['no','private','customers','permit'] for x in ['access','foot']) and 'indoor' not in t:
   for u,v in zip(W[i],W[i][1:]):
    if all(tags(db['node',j]).get('barrier') in [None,'bollard','kerb'] for j in (u,v)):
     G.add_edge(u,v,weight=math.dist(P[u],P[v]),name=t.get('name',''))
 if t.get('access') not in ['private','customers','no'] and (t.get('amenity') in ['toilets','pharmacy'] or t.get('information')=='office'):
  poi.append((p.x,p.y,t.get('information','') or t.get('amenity')))
main=max(nx.connected_components(G),key=len)
stops=[P['30442968'],Polygon(shape(45954637)).centroid.coords[0],P['9415296051'],xy(pins[1])]
route=[]
for s in stops:
 u=min(main,key=lambda j:math.dist(P[j],s))
 if route:route+=nx.shortest_path(G,route[-1],u,weight='weight')[1:]
 else:route=[u]
line=LineString([P[j] for j in route])
features=[]
def feature(kind,coords,**props):
 features.append(dict(type='Feature',geometry=dict(type=kind,coordinates=coords),properties=props))
feature('LineString',[N[j] for j in route],status='provisional',metres=round(line.length*11.13))
def ll(x,y):return [round((x-7)/6380+7.592,7),round(50.3656-(y-15)/10000,7)]
for j,(n,p,g) in enumerate(zip(names,pins,areas)):
 feature('Point',p,name=n,number=j+1,source='turrettales.de',osm=['w1248028850','w1311199556','w1311784429','r4151936','w169014352','w1497156561','r3831438'][j],osm_center=ll(g.centroid.x,g.centroid.y),distance_to_polygon_m=round(g.distance(Point(xy(p)))*11.13,1))
for i,a,r in piers:
 if r or i.startswith('689169') or i=='1197071656':
  feature('LineString',[N[j] for j in W[i]],osm=i,ref=r,status='verify use and numbering')
with open('source/geojson/port.json') as f: berths=json.load(f)
for berth in berths:feature('Point',[berth['lon'],berth['lat']],name=berth['title'],address=berth['address'],source='https://koblenz.leanetec.com/api/calendar/ongetpublicberthrows')
old_town_wc = {
 '4127673502': ('Passage from Am Plan to Liebfrauenkirche',25.3,65.3),
 '10130680665': ('Görresplatz underground car park',68.6,74.3),
}
for node,(location,_,_) in old_town_wc.items():
 assert tags(db['node',node]).get('amenity')=='toilets'
 feature('Point',N[node],osm='n'+node,amenity='toilets',location=location)
with open('source/geojson/review.geojson','w') as f:json.dump(dict(type='FeatureCollection',features=features),f,ensure_ascii=False,indent=2)
