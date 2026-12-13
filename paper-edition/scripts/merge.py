"""Combine two project extracts, then add missing coverage from the API."""
import gzip, hashlib, sys
import xml.etree.ElementTree as ET
from collections import Counter

objects = {}
for path in sys.argv[1:]:
    with open(path,'rb') as f:
        data = f.read()
    if data.startswith(b'\x1f\x8b'):
        data = gzip.decompress(data)
    root = ET.fromstring(data)
    print(path.split('/')[-1],hashlib.sha256(data).hexdigest())
    counts = Counter()
    for obj in root:
        if obj.tag not in ('node','way','relation'):
            continue
        key = obj.tag,obj.attrib['id']
        old = objects.get(key)
        if old is not None:
            diff = int(obj.attrib['version']) - int(old.attrib['version'])
            if diff == 0:
                if old.attrib != obj.attrib or [(c.tag,c.attrib) for c in old] != [(c.tag,c.attrib) for c in obj]:
                    raise ValueError(f'Conflicting data for {key}')
                counts['duplicate'] += 1
                continue
            if diff < 0:
                counts['older'] += 1
                continue
            counts['updated'] += 1
        else:
            counts['added'] += 1
        objects[key] = obj
    print(dict(counts),len(objects))
for (kind,ident),obj in objects.items():
    if kind=='way':
        for nd in obj.findall('nd'):
            if ('node',nd.attrib['ref']) not in objects:
                raise ValueError(f'Incomplete way {ident}')
print(Counter(k for k,i in objects))
result=ET.Element('osm',version='0.6',generator='Map Navi',copyright='OpenStreetMap and contributors',license='https://opendatacommons.org/licenses/odbl/1-0/')
result.extend(objects[k] for k in sorted(objects,key=lambda k: (('node','way','relation').index(k[0]),int(k[1]))))
with gzip.GzipFile('source/osm/koblenz.osm.gz','wb',mtime=0) as f:
    ET.ElementTree(result).write(f,encoding='utf-8',xml_declaration=True)
