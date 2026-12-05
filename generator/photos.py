# crops/exports real photos -> src/img/*.webp (+ -800 variant)
from PIL import Image, ImageOps, ImageFilter
import os
R='/workspace/matts-work/research/photos/'
O='/workspace/matts-work/gen/src/img/'
W=lambda n: R+'wix/'+[f for f in os.listdir(R+'wix') if f.startswith(n+'_')][0]
J=[ # name, src, crop box (full px) or None, rotate
 ('porsche', R+'g/g00.jpg', None, 0),
 ('f250', R+'g/g01.jpg', None, 0),
 ('jaguar', R+'g/g05.jpg', (18,15,465,415), 0),
 ('audi', R+'g/g05.jpg', (497,15,702,218), 0),
 ('bmw', R+'g/g05.jpg', (497,332,702,538), 0),
 ('corvette', R+'g/g07.jpg', (10,475,1002,1325), 0),
 ('oilfilter', R+'g/g08.jpg', None, 0),
 ('escalade', R+'g/g09.jpg', (28,520,632,1344), 0),
 ('caliper', R+'g/g09.jpg', (672,472,1298,1328), 0),
 ('rotor', R+'g/g09.jpg', (672,28,968,428), 0),
 ('struts', R+'g/g09.jpg', (1008,28,1298,428), 0),
 ('equinox', R+'g/g09.jpg', (672,1382,968,1770), 0),
 ('blackhood', R+'g/g09.jpg', (300,28,632,478), 0),
 ('gmc', R+'g/g10.jpg', None, 0),
 ('multimeter', R+'g/g11.jpg', (532,308,976,874), 0),
 ('tech-wheel', W('w03'), None, 0),
 ('enginepull', W('w04'), None, 0),
 ('blazer', W('w08'), None, 0),
 ('silvercar', W('w18'), None, 0),
 ('vette-emblem', W('w22'), None, 0),
 ('oldchevy', W('w11'), None, 0),
]
for n,src,box,rot in J:
    im=Image.open(src); im=ImageOps.exif_transpose(im).convert('RGB')
    if rot: im=im.rotate(rot,expand=True)
    if box: im=im.crop(box)
    im.save(O+n+'.webp','WEBP',quality=82,method=6)
    s=im.copy(); s.thumbnail((800,800)); s.save(O+n+'-800.webp','WEBP',quality=80,method=6)
    s=im.copy(); s.thumbnail((360,360)); s.save('/tmp/mm_'+n+'.jpg',quality=80)
    print(n,im.size)
# logo raw
Image.open(W('w01')).save(O+'../logo-src.png')
