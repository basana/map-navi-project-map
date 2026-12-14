"""Verify the approved version B files and package only the press PDF and job notes."""
from pathlib import Path
import fitz, hashlib, json, re, subprocess, tempfile, zipfile
import zxingcpp
from PIL import Image
root=Path('version-B')
out=Path('release')
name='Koblenz-2026-A6-B-CMYK'
pdf=root/'print/pair-A6-CMYK.pdf'
report=json.loads((root/'print/preflight.json').read_text())
for file,data in report.items():
    assert hashlib.sha256((root/file).read_bytes()).hexdigest()==data['sha256']
    assert min(data['image_dpi'])>=300
doc=fitz.open(pdf)
assert len(doc)==2 and not doc.needs_pass
intent=doc.xref_get_key(doc.pdf_catalog(),'OutputIntents')[1]
assert 'FOGRA39' in intent
profile=int(re.search(r'/DestOutputProfile (\d+)',intent)[1])
assert doc.xref_stream(profile)[16:20]==b'CMYK'
mm=72/25.4
for page,side in zip(doc,['front','back']):
    assert page.rotation==0 and not page.get_fonts() and not page.get_links()
    assert not list(page.annots())
    for box,expected in [(page.mediabox,[0,0,154,111]),(page.bleedbox,[0,0,154,111]),(page.trimbox,[3,3,151,108])]:
        assert max(abs(p/mm-q) for p,q in zip(box,expected))<.01
    with fitz.open(root/f'print/{side}-A6-CMYK.pdf') as single:
        assert single[0].get_pixmap(dpi=300).samples==page.get_pixmap(dpi=300).samples
    assert all(im['cs-name']=='DeviceCMYK' for im in page.get_image_info())
with tempfile.TemporaryDirectory() as td:
    for dpi in [150,300,600]:
        subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-dPDFSTOPONERROR','-dUseTrimBox','-sDEVICE=png16m',f'-r{dpi}',f'-sOutputFile={td}/page%d.png',str(pdf)],check=True)
        for i,url in enumerate(['https://turrettales.de/','https://turrettales.de/postcards/'],1):
            with Image.open(f'{td}/page{i}.png') as im:
                assert {c.text for c in zxingcpp.read_barcodes(im)}=={url}
                print(dpi,i,url)
target=out/(name+'.pdf')
target.write_bytes(pdf.read_bytes())
bundle=out/(name+'.zip')
with zipfile.ZipFile(bundle,'w',zipfile.ZIP_DEFLATED) as z:
    for f in (target,out/'Druckhinweise.txt'):z.write(f,f.name)
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None and z.read(target.name)==pdf.read_bytes()
(out/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n' for f in (target,bundle)))
