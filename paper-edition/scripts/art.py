"""Original spot illustrations. Each drawing uses a transparent 100 × 100 viewBox."""
from pathlib import Path
from math import sin,cos,pi
from base64 import b64encode
from PIL import Image

pine='#154d45'; slate='#263f48'; wine='#932c38'; brick='#b44934'; butter='#ffda78'; gold='#d89435'; stone='#e9bb80'; snow='#fff6dd'; wood='#874727'; sea='#60918c'
titles=['Schängelbar','Rathaus','Christmas pyramid','Mühlenschänke','Liebfrauenkirche','Historiensäule','Zentralplatz','Nativity','Kaiser Wilhelm','St. Kastor']
def path(d,f,s='none',w=2):
 return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def rect(x,y,w,h,c):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def dot(x,y,r,c):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def place(x,y,k,d,angle=0):
 return f'<g transform="translate({x} {y}) rotate({angle}) scale({k})">{d}</g>'
def star(x,y,k):
 return place(x,y,k,path('M0 -10L2 -2 8 0 2 2 0 10 -2 2 -8 0 -2 -2Z',butter))
def windows(x,y,n,step=12):
 return ''.join(rect(x+i*step,y,6,9,slate)+rect(x+1+i*step,y+1,4,5,butter) for i in range(n))
def tower(x,roundtop):
 cap='M-11 38C-20 20 0 24 0 3C0 24 20 20 11 38Z' if roundtop else 'M-12 38L0 6 12 38Z'
 return place(x,0,1,rect(-10,36,20,58,stone)+rect(4,36,6,58,wood)+path(cap,slate)+path('M-8 39Q-12 30 0 18L0 39Z',sea)+rect(-12,39,24,4,snow)+windows(-7,48,2,8)+rect(-11,62,22,4,snow)+rect(-5,72,6,14,wood)+dot(0,5,3,gold))
def drawing(n):
 if n==1:
  angel=path('M-6 2Q-22 -13 -14 5L-6 10L-12 19H12L5 9Q22 6 15 -7L6 2Z',gold)+dot(0,-4,6,butter)+path('M0 1L4 14H-6Z',butter)
  return rect(12,51,76,43,wood)+rect(19,54,62,23,slate)+rect(25,55,50,21,butter)+rect(40,54,20,24,wine)+path('M2 54L50 22L98 54Z',pine)+path('M2 52L50 21L98 52', 'none',snow,5)+place(50,15,1,angel)+rect(8,76,84,6,gold)+''.join(dot(i,55,3,butter) for i in range(10,95,10))+star(50,41,.85)
 if n==2:
  return path('M4 42L18 17H82L96 42Z',slate)+rect(6,42,88,53,stone)+windows(11,49,7)+windows(11,71,7)+rect(6,63,88,4,snow)+path('M32 95V39H27V31Q43 30 50 6Q57 30 73 31V39H68V95Z',snow)+dot(50,35,10,wine)+path('M50 29V35L55 37','none',butter,3)+windows(40,50,2,14)+path('M40 95V79A10 10 0 0 1 60 79V95Z',wood)
 if n==3:
  d=path('M13 95L46 23H54L87 95Z',wine)+rect(46,8,8,85,gold)
  for y,w in [(84,40),(64,30),(44,20)]:
   d+=rect(50-w,y,2*w,7,wood)+rect(50-w,y-4,2*w,5,butter)
   for x in range(50-w+8,50+w,14):d+=rect(x-3,y-12,6,8,pine)+dot(x,y-14,3,snow)
  return d+''.join(place(50,20,1,path('M0 0L34 -4V3L9 5Z',slate),i) for i in range(0,360,60))+dot(50,20,6,gold)
 if n==4:
  wheel=dot(0,0,26,wood)+dot(0,0,21,stone)+''.join(place(0,0,1,rect(-2,-22,4,44,wood),i) for i in range(0,180,30))+dot(0,0,6,wine)
  return rect(8,43,83,50,wood)+rect(14,48,72,23,butter)+path('M1 47L24 18H76L99 47Z',wine)+path('M2 46L24 18H76L98 46','none',snow,6)+rect(4,68,90,6,gold)+place(65,69,1,wheel)+star(32,34,.9)
 if n in [5,10]:
  return rect(24,62,52,32,stone)+path('M20 64L50 33L80 64Z',brick)+path('M40 94V80Q50 60 60 80V94Z',slate)+dot(50,59,6,snow)+tower(18,n==5)+tower(82,n==5)
 if n==6:
  d=path('M9 96L20 82H80L91 96Z',slate)+rect(35,25,30,61,pine)
  for y in [30,48,66]:
   d+=path(f'M29 {y}l42 8v9l-42 -8Z',sea)+dot(40,y,5,stone)+dot(55,y+4,5,gold)
  return d+path('M27 27V11H36V18H45V4H55V18H65V11H74V27Z',slate)
 if n==7:
  d=dot(62,37,32,slate)+dot(62,37,28,snow)
  for i in range(0,360,30):d+=place(62,37,1,rect(-1.5,-30,3,30,sea)+dot(0,-31,5,wine),i)
  return d+path('M44 94L62 37L82 94','none',slate,6)+dot(62,37,6,gold)+path('M1 85V50L40 42V85Z',stone)+windows(5,54,3,10)+rect(9,65,41,28,gold)+path('M2 69L30 44L57 69Z',wine)+rect(4,89,51,6,wine)+windows(14,73,3)
 if n==8:
  return path('M9 94V44L50 20L91 44V94Z',wood)+path('M3 47L50 18L97 47','none',gold,7)+star(50,13,1.3)+path('M13 88L28 50L43 88Z',sea)+dot(28,48,8,stone)+path('M58 88L72 44L87 88Z',pine)+dot(72,43,8,stone)+dot(50,66,8,butter)+path('M30 74H70L60 90H40Z',snow)
 if n==9:
  return path('M5 95L16 82H84L95 95ZM23 80V57H77V80Z',slate)+rect(17,54,66,6,stone)+rect(33,63,34,11,gold)+path('M10 44Q11 19 39 29L59 30L72 11L87 14L94 28L80 24L72 41L82 54H74L63 43H36L28 54H20L26 36Z',pine)+path('M26 29L47 10L56 12L62 35Z',slate)+dot(51,8,6,slate)
 raise ValueError(n)
def asset(n):
 file=Path(f'assets/miniatures/{n:02}.svg')
 if not file.exists():
  file.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><title>'+titles[n-1]+'</title>'+drawing(n)+'</svg>')
 return file.read_text().split('>',1)[1].rsplit('</svg>',1)[0]
def miniature(n,x,y,w):
 return place(x-w/2,y-w/2,w/100,asset(n))
def tree(x,y,k):
 return place(x,y,k,path('M0 -36L-9 -18H-6L-14 -7H-10L-17 0H17L10 -7H14L6 -18H9Z',pine)+path('M0 -36L-8 -20L0 -23L8 -20Z',snow)+dot(0,-12,1.7,butter))
def scene(n,x,y,w=33.5):
 for ext in ['jpg','png']:
  f=Path(f'assets/photos/{n:02}.{ext}')
  if f.exists():
   im=Image.open(f)
   assert min(im.width/w,im.height/(w*13/33.5))*25.4>=300
   data=b64encode(f.read_bytes()).decode()
   return f'<image xmlns:xlink="http://www.w3.org/1999/xlink" x="{x}" y="{y}" width="{w}" height="{w*13/33.5}" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/{im.format.lower()};base64,{data}"/>'
 sky=[slate,blue,pine,wine,blue,slate,pine,blue,'#ba6951',blue][n-1]
 d=rect(0,0,268,104,sky)+dot([208,77,215,189,205,78,207,80,219,207][n-1],24,13,butter)
 for i in range(25):d+=dot((i*71+n*9)%264+2,(i*i*7+n*3)%65+2,1.2,snow)
 d+=path('M0 78Q70 61 136 80T268 69V104H0Z',sea)
 for j in range(8):
  h=12+(j*13+n*7)%21
  d+=rect(j*33,87-h,29,h,wood)+path(f'M{j*33} {87-h}l14 -12 15 12Z',snow)+windows(j*33+4,90-h,2)
 d+=path('M0 87Q50 78 110 86T268 81V104H0Z',snow)
 d+=tree(23,97,1.3)+tree(54,91,1.9)+tree(235,94,1.85)+tree(254,99,.8)
 if n==3:d+=place(95,14,.88,asset(n))
 else:d+=place(90,3,.97,asset(n))
 if n in [1,3,4,7]:
  for side in [0,1]:
   for i in range(8):
    d+=dot(5+10*i+side*184,11+10*sin(i*.43),2.2,butter)
 if n in [2,5,6,10]:
  d+=star(186,19,.86)+star(96,26,.63)
 return place(x,y,w/268,d)
blue='#28566a'
