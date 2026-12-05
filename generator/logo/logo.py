# Hand-redrawn Matt's Mobile Mechanics mark: crossed combination wrenches (orange over white), wordmark set as paths.
import math, cairosvg
from shapely.geometry import Point, box, Polygon
from shapely.affinity import rotate, translate, scale
from shapely.ops import unary_union
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OR='#F94F19'; INK='#101318'; WH='#F7F5F1'; ST='#C9CDD3'
def wrench(L=420, w=46):
    # along x axis centered at 0; jaw at +x, ring at -x
    shaft=box(-L/2+40,-w/2,L/2-40,w/2)
    ring=Point(-L/2+40,0).buffer(62,64)
    hole=Point(-L/2+40,0).buffer(30,64)
    head=Point(L/2-36,0).buffer(70,64)
    jaw=Polygon([(L/2-40,-26),(L/2+60,-48),(L/2+60,48),(L/2-40,26)])
    jaw_round=Point(L/2-40,0).buffer(26,48)
    g=unary_union([shaft,ring,head]).difference(unary_union([hole,jaw,jaw_round]))
    slot=box(-L/2+120,-7,L/2-130,7).buffer(7,32)  # the inset slot like their mark
    return g, slot
def path(g):
    out=[]
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys:
        for ring in [p.exterior,*p.interiors]:
            c=list(ring.coords)
            out.append('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in c)+'Z')
    return ' '.join(out)
wb,sb=wrench(); wf,sf=wrench()
back=translate(rotate(wb,-135,origin=(0,0)),256,256)
backslot=translate(rotate(sb,-135,origin=(0,0)),256,256)
front=translate(rotate(wf,-45,origin=(0,0)),256,256)
frontslot=translate(rotate(sf,-45,origin=(0,0)),256,256)
gap=front.buffer(10,32)
back_cut=back.difference(gap)
def emblem(bc=WH, fc=OR, slot_back=INK, slot_front=WH, gapfill=None):
    s=f'<path fill="{bc}" fill-rule="evenodd" d="{path(back_cut)}"/>'
    s+=f'<path fill="{fc}" fill-rule="evenodd" d="{path(front)}"/>'
    s+=f'<path fill="{slot_front}" d="{path(frontslot)}"/>'
    return s
# fonts
def inst(fp,loc):
    f=TTFont(fp); return instantiateVariableFont(f,loc)
BR='/usr/share/fonts/truetype/sand-box/google/Bricolage Grotesque/BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf'
F1=inst(BR,{'wght':800,'wdth':75,'opsz':48})
F2=inst('/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf',{'wght':700})
def text_path(font,txt,size,x,y,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; k=size/upm
    hm=font['hmtx']; d=[]; cx=x
    for ch in txt:
        gn=cmap.get(ord(ch)); 
        if gn is None: continue
        pen=SVGPathPen(gs); tp=TransformPen(pen,(k,0,0,-k,cx,y)); gs[gn].draw(tp); d.append(pen.getCommands())
        cx+=hm[gn][0]*k+track
    return ' '.join(d), cx-x-track
def tw(font,txt,size,track=0): return text_path(font,txt,size,0,0,track)[1]
def lockup_h(dark=True):
    tc=WH if dark else INK; sub=OR
    t1,w1=text_path(F1,"MATT\u2019S",150,560,250)
    t2,w2=text_path(F2,"MOBILE MECHANICS",44,566,330,track=6)
    W=int(max(560+w1,566+w2)+30)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 512" width="{W}" height="512"><g transform="translate(20,0)">{emblem(bc=WH if dark else "#9AA1AB")}</g>'
    s+=f'<path fill="{tc}" d="{t1}"/><path fill="{sub}" d="{t2}"/></svg>'
    return s
def stacked(dark=True):
    tc=WH if dark else INK
    w1=tw(F1,"MATT\u2019S",130); w2=tw(F2,"MOBILE MECHANICS",38,track=5)
    W=max(w1,w2,512)+40
    t1,_=text_path(F1,"MATT\u2019S",130,(W-w1)/2,600)
    t2,_=text_path(F2,"MOBILE MECHANICS",38,(W-w2)/2,665,track=5)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 700" width="{W:.0f}" height="700"><g transform="translate({(W-512)/2:.0f},-10)">{emblem(bc=WH if dark else "#9AA1AB")}</g><path fill="{tc}" d="{t1}"/><path fill="{OR}" d="{t2}"/></svg>'
    return s
def emb(bc=WH,fc=OR,bg=None,pad=0):
    r=f'<rect width="512" height="512" rx="112" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{r}<g transform="translate(256,256) scale({1-pad}) translate(-256,-256)">{emblem(bc=bc,fc=fc,slot_front=bg or WH)}</g></svg>'
files={
 'logo-h-dark.svg':lockup_h(True),'logo-h-light.svg':lockup_h(False),
 'logo-stacked-dark.svg':stacked(True),'logo-stacked-light.svg':stacked(False),
 'emblem.svg':emb(),'emblem-light.svg':emb(bc='#9AA1AB'),
 'emblem-1c-orange.svg':emb(bc=OR,fc=OR),'emblem-1c-white.svg':emb(bc=WH,fc=WH),
 'icon-tile.svg':emb(bg=INK,pad=.18),
}
for k,v in files.items(): open(k,'w').write(v)
fav=emb(bg=INK,pad=.1)
open('favicon.svg','w').write(fav)
for s in [16,32,180,192,512]:
    cairosvg.svg2png(bytestring=fav.encode(),write_to=f'favicon-{s}.png',output_width=s,output_height=s)
from PIL import Image
Image.open('favicon-512.png').save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
for k in files: cairosvg.svg2png(url=k,write_to=k.replace('.svg','.png'),output_width=1200 if 'logo' in k else 512)
print('ok')
