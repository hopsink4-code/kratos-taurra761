from proto import P, Point, box, unary_union, Polygon
def arch(cx,r,top,bottom):  # clipped: no overshoot below springline
    return unary_union([Point(cx,top+r).buffer(r,256).intersection(box(cx-r,top,cx+r,top+r)), box(cx-r,top+r,cx+r,bottom)])
def font(outer='rect',r=60,p=26,j=24,t=26,leg=64,sill=40,g=9,rc=0):
    c=r+p/2; W=2*(c+r+j); top=t; bottom=t+r+leg; H=bottom+sill
    if outer=='rect': tile=box(-W/2,0,W/2,H)
    elif outer=='round': tile=box(-W/2,0,W/2,H).buffer(-rc).buffer(rc,64)
    elif outer=='arch':  # outer silhouette = big round arch, concentric-ish with the pair
        R=W/2; tile=unary_union([Point(0,R).buffer(R,256).intersection(box(-R,0,R,R)),box(-R,R,R,H+ (R-t-r) )]); top=R-(c+r)+t*0; 
    v=[arch(-c,r,top,top+r+leg),arch(c,r,top,top+r+leg),box(-c,top,c,top+g)]
    return tile.difference(unary_union(v))
if __name__=="__main__": pass
S={
 'G1 rect':font(),
 'G2 round corners':font('round',rc=22),
 'G3 slit 12':font(g=12,p=30),
 'G4 arched outer':font('arch'),
}
cells=''
for k,gm in S.items():
    x0,y0,x1,y1=gm.bounds; m=24; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
    sv=lambda h,f='#4E5A4B':f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="{f}" fill-rule="evenodd"/></svg>'
    cells+=f'<div>{sv(260)}{sv(64)}{sv(32)}{sv(16)}{sv(12)}<span style="background:#4E5A4B;display:inline-block;padding:4px">{sv(32,"#F9F7F2")}</span><p>{k} {gm.is_valid} parts={len(getattr(gm,"geoms",[gm]))}</p></div>'
open('/tmp/lo/proto6.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
