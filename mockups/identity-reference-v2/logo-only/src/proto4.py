from proto import P, arch, Point, box, unary_union, Polygon
S={}
def font(W=300,r=62,p=26,t=30,leg=70,sill=34,g=7,slit=True,band=None):
    c=r+p/2; top=t; bottom=t+r+leg; H=bottom+sill
    tile=box(-W/2,0,W/2,H)
    v=[arch(-c,r,top,bottom),arch(c,r,top,bottom)]
    if slit: v.append(box(-c,top,c,top+g))
    return tile.difference(unary_union(v))
S['F1 window+sill']=font()
S['F2 short legs']=font(W=290,r=66,p=22,leg=34,t=28,sill=30)
S['F3 deep sill']=font(W=290,r=62,p=24,leg=54,t=26,sill=60)
S['F4 square']=font(W=300,r=64,p=28,leg=80,t=28,sill=52,g=8)
# F5: hugging frame (no extra jamb mass): W = 4r+p+2j with thin jambs
S['F5 thin jamb']=font(W=4*60+24+2*20,r=60,p=24,leg=60,t=20,sill=40)
# F6: vessel with rim lip extending past spandrel tips
def font_rim(W=300,r=62,p=26,t=30,leg=60,sill=40,g=7,lip=10):
    c=r+p/2; top=t; bottom=t+r+leg; H=bottom+sill
    tile=box(-W/2,0,W/2,H)
    v=unary_union([arch(-c,r,top,bottom),arch(c,r,top,bottom),box(-c-r*0.0,top,c,top+g)])
    return tile.difference(v)
S['F6 rim']=font_rim()
cells=''
for k,gm in S.items():
    x0,y0,x1,y1=gm.bounds; m=30; vb=f'{x0-m} {y0-m} {x1-x0+2*m} {y1-y0+2*m}'
    sv=lambda h,f='#4E5A4B':f'<svg viewBox="{vb}" style="height:{h}px"><path d="{P(gm)}" fill="{f}" fill-rule="evenodd"/></svg>'
    cells+=f'<div>{sv(260)}{sv(48)}{sv(32)}{sv(16)}<span style="background:#4E5A4B;display:inline-block;padding:4px">{sv(24,"#F9F7F2")}</span><p>{k}</p></div>'
open('/tmp/lo/proto4.html','w').write(f'<body style="margin:0;background:#E8E0D4;font:12px monospace;display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding:20px;width:1400px">{cells}</body>')
