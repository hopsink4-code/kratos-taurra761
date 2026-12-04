from proto import P, Point, box, unary_union
from proto7 import win
def bifora(r=60,p=20,j=22,t=0,leg=84,sill=30,g=9,f=32,proj=0,frame='offset'):
    c=r+p/2; top=j; bottom=top+r+leg
    L,R=win(-c,r,top,bottom,0,f),win(c,r,top,bottom,0,f)
    plain=unary_union([win(-c,r,top,bottom,0,0),win(c,r,top,bottom,0,0)])
    W=2*(c+r+j)
    if frame=='offset': outer=plain.buffer(j,256).intersection(box(-W,0,W,bottom))
    else: outer=box(-W/2,0,W/2,bottom)
    ledge=box(-W/2-proj,bottom,W/2+proj,bottom+sill)
    return unary_union([outer,ledge]).difference(unary_union([L,R,box(-c,top,c,top+g)]))
S={'I1 offset frame':bifora(),'I2 offset + ledge':bifora(proj=18),'I3 rect + ledge':bifora(frame='rect',proj=18),
   'I4 small-size cut':bifora(p=34,g=16,f=30,j=28,sill=36,proj=18)}
if __name__=='__main__':
    cells=''
    for k,gm in S.items():
        x0,y0,x1,y1=gm.bounds; m=24; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
        sv=lambda h,fl='#4E5A4B':f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="{fl}" fill-rule="evenodd"/></svg>'
        cells+=f'<div>{sv(240)}{sv(64)}{sv(32)}{sv(16)}{sv(12)}<span style="background:#4E5A4B;display:inline-block;padding:4px">{sv(32,"#F9F7F2")}</span><p>{k} valid={gm.is_valid}</p></div>'
    open('/tmp/lo/proto8.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
