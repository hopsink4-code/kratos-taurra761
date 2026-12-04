from proto import P, arch, Point, box, unary_union, Polygon
import math
def band_arch(cx, R, r, top, bottom):  # thick ∩ : outer radius R, inner r, legs to bottom
    return unary_union([Point(cx,top+R).buffer(R,256), box(cx-R,top+R,cx+R,bottom)]).difference(arch(cx,r,top+(R-r),bottom+1))
S={}
# A4a still: tile, arch above waterline, basin (reflection) below
W,H,r,wl,g=240,300,60,196,8
up=box(-W/2,0,W/2,wl).difference(arch(0,r,40,wl+1))
lo=box(-W/2,wl+g,W/2,H).difference(Point(0,wl+g).buffer(r,256))
S['A4a still tile']=unary_union([up,lo])
# A4b: thick bands, doorway over bowl
R,r,wl,g=100,58,200,10
up=band_arch(0,R,r,0,wl)
lo=Point(0,wl+g).buffer(R,256).difference(Point(0,wl+g).buffer(r,256)).intersection(box(-R,wl+g,R,999))
S['A4b band']=unary_union([up,lo])
# A4c: band doorway, solid bowl
lo2=Point(0,wl+g).buffer(R,256).intersection(box(-R,wl+g,R,999)).difference(Point(0,wl+g).buffer(r,256))
S['A4c reflection short']=unary_union([band_arch(0,R,r,40,wl), Point(0,wl+g).buffer(R,256).intersection(box(-R,wl+g,R,wl+g+R*0.62)).difference(Point(0,wl+g).buffer(r,256))])
# A4d solid door shape over solid bowl (positive): doorway as solid, basin as solid
S['A4d solid pair']=unary_union([arch(0,R,0,wl), Point(0,wl+g).buffer(R,256).intersection(box(-R,wl+g,R,999)).difference(box(-R+28,wl+g,R-28,wl+g+14))])
# B4 pair: two brackets meeting make an arch
s=150; b=box(0,0,s,s).difference(Point(s,s).buffer(s-30,256))
from shapely import affinity
S['B4 pair']=unary_union([b, affinity.scale(b,-1,1,origin=(s+4,0))])
# B5 single bracket with mount + ledge lip
b5=box(0,0,200,30).union(box(0,0,30,200)).union(box(0,0,200,200).difference(Point(200,200).buffer(150,256)))
S['B5 corbel']=b5.difference(Point(15,100).buffer(7,64))
# B6 cove ledge: quarter disc support under ledge, mount disc
S['B6 quadrant']=unary_union([box(0,0,230,28), Point(0,0).buffer(170,256).intersection(box(0,0,999,999))]).difference(Point(40,60).buffer(12,64))
cells=''
for k,gm in S.items():
    x0,y0,x1,y1=gm.bounds; m=30; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
    sv=lambda h:f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="#4E5A4B" fill-rule="evenodd"/></svg>'
    cells+=f'<div>{sv(300)}{sv(32)}{sv(16)}<p>{k}</p></div>'
open('/tmp/lo/proto2.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
