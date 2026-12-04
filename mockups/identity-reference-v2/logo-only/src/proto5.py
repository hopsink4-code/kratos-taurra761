from proto import P, Point, box, unary_union, Polygon
def arch(cx,r,top,bottom): return unary_union([Point(cx,top+r).buffer(r,256).intersection(box(cx-r,top,cx+r,top+r)), box(cx-r,top+r,cx+r,bottom)])
def bowl(cx,R,y): return Point(cx,y).buffer(R,256).intersection(box(cx-R,y,cx+R,y+R))
S={}
# A8a: tile, arch window above, solid bowl (same radius) below, separated by hairline
W,H,r,g=240,320,64,7
win=arch(0,r,34,170)
tile=box(-W/2,0,W/2,H)
b=bowl(0,r,170)
S['A8a tile+bowl']=tile.difference(win).difference(b.buffer(g)).union(b)
# A8b: bowl wider than doorway (basin radius R=1.5r), hairline separates
R=96; b=bowl(0,R,178)
S['A8b wide basin']=tile.difference(win.union(box(-r,170,r,178))).difference(b.buffer(g)).union(b) if False else box(-W/2,0,W/2,H).difference(arch(0,r,34,178)).difference(b.buffer(g)).union(b)
# A8c: arch band (no tile) standing in a basin: the doorway is set INTO the basin
R2=100; ro,ri=80,50
band=Point(0,80).buffer(ro,256).difference(Point(0,80).buffer(ri,256)).intersection(box(-ro,0,ro,80)).union(box(-ro,80,-ri,190)).union(box(ri,80,ro,190))
bs=bowl(0,R2,190)
S['A8c door on basin']=unary_union([band,bs.difference(box(-ri,190,ri,197))])
# A8d: the basin carries the doorway: bowl with arch void cut from its rim
S['A8d arch in basin']=bowl(0,120,0).difference(arch(0,44,-1,0)) if False else Point(0,0).buffer(120,256).intersection(box(-120,-20,120,120)).difference(arch(0,46,-20+18,62))
cells=''
for k,gm in S.items():
    x0,y0,x1,y1=gm.bounds; m=30; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
    sv=lambda h,f='#4E5A4B':f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="{f}" fill-rule="evenodd"/></svg>'
    cells+=f'<div>{sv(280)}{sv(48)}{sv(32)}{sv(16)}<p>{k}</p></div>'
open('/tmp/lo/proto5.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
