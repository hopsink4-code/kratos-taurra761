# Square 1:1 recomposition of the six gallery infographics (1080 + 960 variants)
import sys,os,math,re
from PIL import Image,ImageFilter,ImageDraw
sys.argv=[sys.argv[0],'/tmp/gi_sq/_unused']
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'compose.py')).read()
ns={}
exec(src.split("CSS=f")[0],ns)   # reuse palette, ICONS
INK,SAND,SURF,TAUPE,CLAY,ICONS=[ns[k] for k in("INK","SAND","SURF","TAUPE","CLAY","ICONS")]
O='/tmp/gi_sq';os.makedirs(O,exist_ok=True)
N=1080
# per slide: base product centre (bx,by) in 1920x1080 base, scale s, final centre (540,cy)
# chips: (num,icon,text,anchor)
S=[
dict(n=1,head=["GENTLE ON SKIN.","TOUGH ON GRIME."],fs=54,c=(730,490),s=0.62,cy=530,stat=("1 piece","All-silicone body"),sp=(40,262),
 chips=[(1,"sparkle","Deep clean, no scratch",(905,450)),(2,"piece","Stays put, soapy hands",(745,520))]),
dict(n=2,head=["ONE SCRUBBER.","NONE OF THE USUAL PROBLEMS."],fs=46,c=(465,545),s=0.6,cy=530,stat=None,sp=None,
 chips=[(1,"shield","No mold hideouts — one-piece silicone",(655,540)),(2,"infinity","No replace-every-month cycle",(745,700)),(3,"smooth","No rough scratchy texture",(700,830))]),
dict(n=3,head=["TURN YOUR SHOWER","INTO A RESET"],fs=54,c=(1150,520),s=0.75,cy=530,stat=("Seconds","To rinse clean"),sp=(40,262),
 chips=[(1,"sparkle","Exfoliate",(1050,640)),(2,"heart","Stimulate circulation",(940,700)),(3,"droplet","Rinse in seconds",(1000,830))]),
dict(n=4,head=["BUILT TO LAST.","NOT TO BE REPLACED."],fs=52,c=(615,540),s=0.6,cy=530,stat=("Built-in hook","Hangs on any peg"),sp=(40,262),
 chips=[(1,"hook","Hangs to dry",(690,262)),(2,"infinity","One scrubber, years of use",(890,430)),(3,"dish","Dishwasher-safe deep clean",(850,840))]),
dict(n=5,head=["MADE OF ONE THING.","DONE WITH COMPROMISE."],fs=50,c=(960,540),s=1.0,cy=540,stat=("1 material","Silicone, end to end"),sp=(40,262),
 chips=[(1,"piece","One-piece silicone",(1100,235)),(2,"shield","Nothing gets in, nothing grows",(940,575)),(3,"droplet","Rinse it, hang it, done",(850,900))]),
dict(n=6,head=["WORKS WITH ANY WASH"],fs=60,c=(1035,520),s=0.68,cy=520,stat=("3 ways","To wash"),sp=(40,262),
 chips=[(1,"bottle","Body wash",(1205,790)),(2,"soap","Bar soap",(1410,835)),(3,"jar","Exfoliating scrubs",(1625,830))]),
]
def bg(s):
    b=Image.open(f'/tmp/gi_base/b{s["n"]}.jpg').convert('RGB')
    k=max(N/b.width,N/b.height)
    back=b.resize((round(b.width*k),round(b.height*k)),Image.LANCZOS)
    L=(back.width-N)//2;back=back.crop((L,0,L+N,N)).filter(ImageFilter.GaussianBlur(40))
    sc=s['s'];fg=b.resize((round(b.width*sc),round(b.height*sc)),Image.LANCZOS)
    ox=round(540-s['c'][0]*sc);oy=round(s['cy']-s['c'][1]*sc)
    m=Image.new('L',fg.size,255);d=ImageDraw.Draw(m);F=60
    # feather only edges that are inside the canvas
    for side,inside in (('l',ox>0),('r',ox+fg.width<N),('t',oy>0),('b',oy+fg.height<N)):
        if not inside: continue
        for i in range(F):
            v=int(255*i/F)
            if side=='l': d.line([(i,0),(i,fg.height)],fill=v)
            if side=='r': d.line([(fg.width-1-i,0),(fg.width-1-i,fg.height)],fill=v)
            if side=='t': d.line([(0,i),(fg.width,i)],fill=v)
            if side=='b': d.line([(0,fg.height-1-i),(fg.width,fg.height-1-i)],fill=v)
    back.paste(fg,(ox,oy),m);back.save(f'{O}/bg{s["n"]}.jpg',quality=95)
    return ox,oy,sc
CSS=f"""*{{box-sizing:border-box;margin:0}}body{{background:{SAND};font-family:'Inter',system-ui,sans-serif;color:{INK}}}
.c{{position:relative;overflow:hidden;width:1080px;height:1080px}}.abs{{position:absolute}}
.panel{{position:absolute;background:{SURF};border-radius:26px;border:1.5px solid rgba(31,20,16,.12)}}
.kick{{font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:{TAUPE}}}
.head{{font-family:'Libre Caslon Display','Libre Caslon Text','Big Caslon',serif;line-height:1.05;white-space:nowrap}}
.chip{{position:absolute;background:{SURF};border-radius:999px;border:1.5px solid rgba(31,20,16,.14);display:flex;align-items:center;left:40px;width:1000px;height:76px;padding:0 22px 0 12px;gap:16px}}
.num{{flex:none;width:40px;height:40px;font-size:19px;border-radius:50%;background:{CLAY};color:{SURF};font-weight:700;display:flex;align-items:center;justify-content:center}}
.ico{{flex:none;width:56px;height:56px;border-radius:50%;background:{SAND};display:flex;align-items:center;justify-content:center}}.ico svg{{width:62%;height:62%}}
.txt{{font-weight:600;line-height:1.15;font-size:27px;white-space:nowrap}}
.stat{{position:absolute;border-radius:18px;background:{SAND};border:1.5px solid rgba(31,20,16,.12);padding:12px 20px}}
.stat b{{display:block;font-family:'Libre Caslon Display','Libre Caslon Text',serif;font-weight:400;font-size:36px}}
.stat span{{display:block;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:{TAUPE};font-size:13px;margin-top:4px}}
"""
FONT='<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700&family=Libre+Caslon+Display&display=swap" rel="stylesheet">'
for s in S:
    ox,oy,sc=bg(s);n=len(s['chips']);ch=76;gap=10
    top=1080-40-(n*ch+(n-1)*gap)
    o=[f'<img class="abs" src="bg{s["n"]}.jpg" style="left:0;top:0;width:1080px;height:1080px">']
    o.append(f'<div class="panel" style="left:40px;top:40px;width:1000px;padding:30px 36px 30px"><div class="kick" style="font-size:16px;margin-bottom:14px">THE POLISH · BODY SCRUBBER</div><div class="head" style="font-size:{s["fs"]}px">{"<br>".join(s["head"])}</div></div>')
    svg=[]
    for i,(num,icon,text,(ax,ay)) in enumerate(s['chips']):
        y=top+i*(ch+gap)
        o.append(f'<div class="chip" style="top:{y}px"><div class="num">{num}</div><div class="ico">{ICONS[icon]}</div><div class="txt">{text}</div></div>')
        X=ax*sc+ox;Y=ay*sc+oy
        vx,vy=X-540,Y-s['cy'];L=math.hypot(vx,vy) or 1
        tx=X+vx/L*62;ty=Y+vy/L*62
        svg.append(f'<line x1="{X}" y1="{Y}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="2.5"/><circle cx="{X}" cy="{Y}" r="9" fill="{SURF}"/><circle cx="{X}" cy="{Y}" r="5" fill="{INK}"/><circle cx="{tx}" cy="{ty}" r="22" fill="{CLAY}"/><text x="{tx}" y="{ty+7}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="21" fill="{SURF}">{i+1}</text>')
        print(s['n'],i+1,round(X),round(Y),round(tx),round(ty))
    if s['stat']:
        a,b=s['stat'];x,y=s['sp'];o.append(f'<div class="stat" style="left:{x}px;top:{y}px"><b>{a}</b><span>{b}</span></div>')
    html=f'<!doctype html><meta charset=utf-8>{FONT}<style>{CSS}</style><div class="c">{"".join(o[:1])}<svg class="abs" style="left:0;top:0" width="1080" height="1080">{"".join(svg)}</svg>{"".join(o[1:])}</div>'
    open(f'{O}/s{s["n"]}.html','w').write(html)
