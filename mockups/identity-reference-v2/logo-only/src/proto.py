# quick contact sheet of candidate geometry, to look at before building pages
import math
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union
from shapely import affinity

def P(g):
    out=''
    for poly in getattr(g,'geoms',[g]):
        for ring in [poly.exterior,*poly.interiors]:
            c=list(ring.coords); out+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in c)+'Z'
    return out
def arch(cx, r, top, bottom):  # opening: semicircle top centred at (cx, top+r), legs down to bottom
    return unary_union([Point(cx, top+r).buffer(r, 256), box(cx-r, top+r, cx+r, bottom)])

def arcade(W=300,H=330,r=64,p=28,t=30,g=7,slit=True):
    c=r+p/2; tile=box(-W/2,0,W/2,H)
    voids=[arch(-c,r,t,H+1),arch(c,r,t,H+1)]
    if slit: voids.append(box(-c,t,c,t+g))
    return tile.difference(unary_union(voids))
shapes={
 'A1 arcade':arcade(),
 'A1 no slit':arcade(slit=False),
 'A1 wide':arcade(W=320,H=300,r=72,p=24,t=28),
}
# A2 drop/flame
d=unary_union([Point(0,200).buffer(80,256), Polygon([(0,20),(-69.3,160),(69.3,160)])])
shapes['A2 drop']=d.convex_hull
# A3 moonset niche
tile=box(-120,0,120,300); op=arch(0,80,40,260)
shapes['A3 niche']=unary_union([tile.difference(op), Point(0,260).buffer(46,256).intersection(box(-60,0,60,260)), box(-120,260,120,300)])
# B1 bracket: square minus quarter disc, mount hole
sq=box(0,0,240,240); shapes['B1 bracket']=sq.difference(unary_union([Point(240,240).buffer(186,256), Point(36,36).buffer(12,128)]))
# B2 cradle/sconce
plate=box(0,0,40,260); arm=Point(150,170).buffer(110,256).difference(Point(150,170).buffer(80,256)).intersection(box(40,170,260,400))
ball=Point(150,170).buffer(62,256)
shapes['B2 cradle']=unary_union([plate,arm,ball]).difference(Point(20,40).buffer(9,128))
# B3 hold monoline
s=26; wall=box(0,0,s,280); ledge=box(0,0,240,s); brace=Point(0,s).buffer(214,256).difference(Point(0,s).buffer(214-s,256)).intersection(box(s,s,400,400))
shapes['B3 hold']=unary_union([wall,ledge,brace]).difference(Point(s/2,140).buffer(7,64))
cells=''
for i,(k,g) in enumerate(shapes.items()):
    x0,y0,x1,y1=g.bounds; m=30
    vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
    cells+=f'<div><svg viewBox="{vb}" style="height:300px"><path d="{P(g)}" fill="#4E5A4B" fill-rule="evenodd"/></svg><svg viewBox="{vb}" style="height:32px"><path d="{P(g)}" fill="#4E5A4B" fill-rule="evenodd"/></svg><svg viewBox="{vb}" style="height:16px"><path d="{P(g)}" fill="#4E5A4B" fill-rule="evenodd"/></svg><p>{k}</p></div>'
open('/tmp/lo/proto.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
