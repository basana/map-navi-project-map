import gzip,glob,xml.etree.ElementTree as ET,re
db={}
for f in sorted(glob.glob('source/osm/*')):
 if f.endswith(('.xml','.osm','.gz')):
  for e in ET.parse(gzip.open(f) if f.endswith('.gz') else f).getroot():
   if 'id' in e.attrib:
    k=e.tag,e.get('id')
    if k not in db or int(db[k].get('version',0))<int(e.get('version',0)):db[k]=e
N={i:(float(e.get('lon')),float(e.get('lat'))) for (k,i),e in db.items() if k=='node'}
def tags(e):return {t.get('k'):t.get('v') for t in e.findall('tag')}
W={i:[n.get('ref') for n in e.findall('nd')] for (k,i),e in db.items() if k=='way'}
