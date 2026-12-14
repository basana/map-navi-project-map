"""Convert the sRGB photos and vector palette of this edition and validate the print files."""
import os, re, json, hashlib, subprocess
from pathlib import Path
from functools import lru_cache
import fitz, zxingcpp
from PIL import Image, ImageCms

icc=Path(os.environ.get('FOGRA39','/usr/share/texlive/texmf-dist/tex/generic/colorprofiles/FOGRA39L_coated.icc'))
profile=ImageCms.getOpenProfile(str(icc))
xform=ImageCms.buildTransform(ImageCms.createProfile('sRGB'),profile,'RGB','CMYK',renderingIntent=1)
rgb=re.compile(rb'(?<![.\d])([01](?:\.\d+)?)\s+([01](?:\.\d+)?)\s+([01](?:\.\d+)?)\s+(rg|RG)\b')
@lru_cache(None)
def convert(values):
    color=tuple(round(float(c)*255) for c in values)
    if color==(0,0,0):return b'0 0 0 1'
    if color==(255,255,255):return b'0 0 0 0'
    pix=ImageCms.applyTransform(Image.new('RGB',(1,1),color),xform).getpixel((0,0))
    return ' '.join(f'{v/255:.5f}' for v in pix).encode()
def replace(m):
    return convert(m.groups()[:3])+(b' k' if m[4]==b'rg' else b' K')
def cmyk(src,dst):
    doc=fitz.open('print/pair-A6.pdf')
    if src.name.startswith('front'):doc.select([0])
    if src.name.startswith('back'):doc.select([1])
    # Keep alpha masks as DeviceGray. Convert colour pixels, never PDF image bytes as operators.
    for i in range(1,doc.xref_length()):
        if not doc.xref_is_stream(i):continue
        if doc.xref_get_key(i,'Subtype')[1]=='/Image':
            space=doc.xref_get_key(i,'ColorSpace')[1]
            if space=='/DeviceGray':continue
            assert space=='/DeviceRGB'
            pix=fitz.Pixmap(doc,i)
            assert pix.n==3 and not pix.alpha
            im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
            data=ImageCms.applyTransform(im,xform).tobytes()
            doc.xref_set_key(i,'ColorSpace','/DeviceCMYK')
            doc.update_stream(i,data,compress=True)
            continue
        raw=doc.xref_stream(i)
        result=rgb.sub(replace,raw)
        assert not re.search(rb'\b(?:rg|RG|scn|SCN|cs|CS|sh)\b',result)
        doc.update_stream(i,result)
    ref=doc.get_new_xref()
    doc.update_object(ref,'<< /N 4 /Alternate /DeviceCMYK >>')
    doc.update_stream(ref,icc.read_bytes())
    doc.xref_set_key(doc.pdf_catalog(),'OutputIntents',f'[<< /Type /OutputIntent /S /GTS_PDFX /OutputConditionIdentifier (FOGRA39) /Info (FOGRA39L coated) /RegistryName (http://www.color.org) /DestOutputProfile {ref} 0 R >>]')
    doc.save(dst,garbage=4,deflate=True)
def check(path,n,front,proof=False):
    doc=fitz.open(path)
    densities=[]
    assert len(doc)==n
    for page in doc:
        for rect,wh in [(page.trimbox,(148,105)),(page.bleedbox,(154,111)),(page.rect,(148,105) if proof else (154,111))]:
            assert all(abs(v*25.4/72-mm)<.01 for v,mm in zip((rect.width,rect.height),wh))
        assert not page.get_fonts()
        info=page.get_image_info()
        assert len(info) in ((7,10) if front and page.number==0 else (9,))
        for im in info:
            assert im['cs-name']==('DeviceCMYK' if 'CMYK' in str(path) else 'DeviceRGB')
            a,b,c,d,_,_=im['transform']
            dpi=min(72*im['width']/(a*a+b*b)**.5,72*im['height']/(c*c+d*d)**.5)
            assert dpi>=300,(path,dpi)
            densities.append(round(dpi,2))
    if 'CMYK' in str(path):
        assert 'FOGRA39' in doc.xref_get_key(doc.pdf_catalog(),'OutputIntents')[1]
        for page in doc:assert b'0 0 0 1 k' in page.read_contents()
    checked=[]
    for page in doc:
        guide=front and page.number==0
        target='https://turrettales.de/' if guide else 'https://turrettales.de/postcards/'
        clip=fitz.Rect(119,62,147,90) if guide else fitz.Rect(71,82,94,105)
        if proof:clip=clip+(-3,-3,-3,-3)
        for dpi in [150,300,600]:
            pix=page.get_pixmap(dpi=dpi,clip=clip*(72/25.4))
            code=zxingcpp.read_barcode(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
            assert code and code.text==target, (path,dpi,target)
        checked.append(target)
    subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-dPDFSTOPONERROR','-sDEVICE=nullpage',str(path)],check=True)
    return dict(pages=n,image_dpi=densities,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),QR_dpi=[150,300,600],QR_targets=checked)
report={}
for side in ('front','back','pair'):
    src=Path('print',side+'-A6.pdf')
    dst=Path('print',side+'-A6-CMYK.pdf')
    cmyk(src,dst)
    for f in (src,dst):
        report[str(f)]=check(f,2 if side=='pair' else 1,side!='back')
report['preview/proof.pdf']=check(Path('preview/proof.pdf'),2,True,True)
Path('print/preflight.json').write_text(json.dumps(report,indent=2)+'\n')
print('OK',len(report),'PDFs')

# One-sided office proof with two trim-size panels, no print bleed.
mm=72/25.4
sheet=fitz.open()
page=sheet.new_page(width=210*mm,height=297*mm)
proof=fitz.open('preview/proof.pdf')
page.insert_text((31*mm,14*mm),'KOBLENZ   /   A6 PROOF     •     Print at 100% (Actual Size). Disable Fit to page.'.replace('•','-'),fontsize=10)
for j,y in enumerate([24,146]):
    box=fitz.Rect(31,y,179,y+105)*mm
    page.show_pdf_page(box,proof,j)
    for x,dx in [(31,-1),(179,1)]:
        for v,dy in [(y,-1),(y+105,1)]:
            for a,b in [(dx,0),(0,dy)]:
                page.draw_line(((x+a)*mm,(v+b)*mm),((x+4*a)*mm,(v+4*b)*mm),width=.4)
page.insert_text((31*mm,267*mm),'Check the bar below measures 100 mm. Scan the printed QR code.',fontsize=10)
page.draw_line((31*mm,275*mm),(131*mm,275*mm),width=.6)
for i in range(11):
    x=(31+i*10)*mm
    page.draw_line((x,273*mm),(x,277*mm),width=.6)
sheet.save('preview/check-A4.pdf',garbage=4,deflate=True)
with fitz.open('preview/check-A4.pdf') as test:
    pix=test[0].get_pixmap(dpi=200)
    codes=zxingcpp.read_barcodes(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
    assert {c.text for c in codes}=={'https://turrettales.de/','https://turrettales.de/postcards/'}
