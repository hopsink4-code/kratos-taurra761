from proto import P, Point, box, unary_union, Polygon
from proto6 import arch
def win(cx,r,top,bottom,inner,f):
    w=arch(cx,r,top,bottom)
    if f:  # carve a concave fillet off the inner-bottom corner -> pier gains a flared foot
        sx=1 if inner>cx else -1; x=cx+sx*r
        corner=box(min(x,x-sx*f),bottom-f,max(x,x-sx*f),bottom).difference(Point(x-sx*f,bottom-f).buffer(f,128))
        w=w.difference(corner)
    return w
def font(r=60,p=24,j=24,t=26,leg=64,sill=40,g=9,f=0,ro=0):
    c=r+p/2; W=2*(c+r+j); top=t; bottom=t+r+leg; H=bottom+sill
    tile=box(-W/2,0,W/2,H)
    if ro: tile=tile.buffer(-ro).buffer(ro,64)
    v=[win(-c,r,top,bottom,0,f),win(c,r,top,bottom,0,f),box(-c,top,c,top+g)]
    return tile.difference(unary_union(v))
S={'H1 foot 20':font(f=20),'H2 foot 32':font(f=32),'H3 foot 32 tall':font(f=32,leg=84,p=20),'H4 foot 26 r14':font(f=26,ro=14,leg=72)}
if __name__=='__main__':
    cells=''
    for k,gm in S.items():
        x0,y0,x1,y1=gm.bounds; m=24; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
        sv=lambda h,fl='#4E5A4B':f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="{fl}" fill-rule="evenodd"/></svg>'
        cells+=f'<div>{sv(250)}{sv(64)}{sv(32)}{sv(16)}{sv(12)}<span style="background:#4E5A4B;display:inline-block;padding:4px">{sv(32,"#F9F7F2")}</span><p>{k}</p></div>'
    open('/tmp/lo/proto7.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
