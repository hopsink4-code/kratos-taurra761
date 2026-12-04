from proto import P, arch, Point, box, unary_union, Polygon
from shapely import affinity
S={}
def towel(rr=34,gap=6,t=30,L1=110,L2=190):
    ri=rr+gap; ro=ri+t
    crown=Point(0,0).buffer(ro,256).difference(Point(0,0).buffer(ri,256)).intersection(box(-ro,-ro,ro,0))
    return unary_union([crown, box(-ro,0,-ri,L1), box(ri,0,ro,L2), Point(0,0).buffer(rr,256)])
S['A6 towel']=towel()
S['A6 towel wide']=towel(rr=52,gap=7,t=34,L1=100,L2=170)
S['A6 towel even']=towel(rr=46,gap=7,t=34,L1=150,L2=150)
# A7 drop with doorway
d=unary_union([Point(0,200).buffer(90,256), Polygon([(0,0),(-77.9,155),(77.9,155)])]).convex_hull
S['A7 drop door']=d.difference(arch(0,34,150,330))
# B7 hang: dome edge with real trapezoid hang-hole
dome=Point(0,600).buffer(560,512).intersection(box(-170,40,170,230))
trap=Polygon([(-62,95),(62,95),(30,150),(-30,150)]).buffer(9,64).buffer(-0.01)
S['B7 hang']=dome.difference(trap)
S['B7b hang hole only']=Polygon([(-80,0),(80,0),(40,70),(-40,70)]).buffer(14,64)
# B8 hook holding: wall plate + hook arc, mount point
s=30
plate=box(0,0,s,200); hook=Point(s+45,200).buffer(45+s,256).difference(Point(s+45,200).buffer(45,256)).intersection(box(0,200,999,999))
lip=box(s+90,150,s+90+s,200)
S['B8 hook']=unary_union([plate,hook,lip]).difference(Point(s/2,40).buffer(7,64))
cells=''
for k,gm in S.items():
    x0,y0,x1,y1=gm.bounds; m=30; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
    sv=lambda h:f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="#4E5A4B" fill-rule="evenodd"/></svg>'
    cells+=f'<div>{sv(300)}{sv(32)}{sv(16)}<p>{k}</p></div>'
open('/tmp/lo/proto3.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
