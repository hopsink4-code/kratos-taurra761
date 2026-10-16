import json,sys,os
INK="#1F1410";SAND="#F5E6D8";SURF="#FBF1E5";TAUPE="#9E7B6E";CLAY="#D97B5A";TILE="#EAD9C4"
def ic(body): return f'<svg viewBox="0 0 48 48" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
A=f'stroke="{CLAY}"'
ICONS={
"shield":ic(f'<path d="M24 5L40 11V24C40 33 33 40 24 43C15 40 8 33 8 24V11Z" fill="{TILE}"/><path d="M16 24L22 30L33 18" {A} stroke-width="3.4"/>'),
"infinity":ic(f'<path d="M24 24C20 17 15 14 11 14C6 14 4 19 4 24C4 29 6 34 11 34C15 34 20 31 24 24C28 17 33 14 37 14C42 14 44 19 44 24C44 29 42 34 37 34C33 34 28 31 24 24Z" fill="{TILE}"/>'),
"smooth":ic(f'<circle cx="24" cy="24" r="18" fill="{TILE}"/><path d="M11 26Q17.5 19 24 26T37 26" {A} stroke-width="3.4"/>'),
"sparkle":ic(f'<path d="M24 5L28 20L43 24L28 28L24 43L20 28L5 24L20 20Z" fill="{TILE}"/><circle cx="37" cy="10" r="2.6" fill="{CLAY}" stroke="none"/>'),
"heart":ic(f'<path d="M24 40C8 29 6 18 12 13C17 9 22 12 24 16C26 12 31 9 36 13C42 18 40 29 24 40Z" fill="{TILE}"/><path d="M13 24H19L22 18L26 30L29 24H35" {A} stroke-width="2.8"/>'),
"droplet":ic(f'<path d="M24 5C24 5 11 21 11 30A13 13 0 0 0 37 30C37 21 24 5 24 5Z" fill="{TILE}"/><path d="M18 31A6.5 6.5 0 0 0 24 37" {A} stroke-width="3.2"/>'),
"hook":ic(f'<circle cx="24" cy="9" r="4" fill="{CLAY}"/><path d="M24 13V28A8 8 0 1 1 16 36" stroke-width="4"/>'),
"dish":ic(f'<rect x="6" y="7" width="36" height="34" rx="6" fill="{TILE}"/><circle cx="24" cy="26" r="9"/><circle cx="14" cy="14" r="2" fill="{CLAY}" stroke="none"/><circle cx="21" cy="13" r="1.6" fill="{CLAY}" stroke="none"/>'),
"piece":ic(f'<rect x="7" y="9" width="34" height="30" rx="13" fill="{TILE}"/><path d="M16 24H32" {A} stroke-width="3.4"/>'),
"bottle":ic(f'<rect x="14" y="19" width="20" height="23" rx="4" fill="{TILE}"/><path d="M24 19V9H31" /><rect x="20" y="13" width="8" height="6" rx="1.5" fill="{CLAY}"/>'),
"soap":ic(f'<rect x="7" y="17" width="34" height="20" rx="6" fill="{TILE}"/><circle cx="19" cy="12" r="3" fill="{CLAY}" stroke="none"/><circle cx="28" cy="9" r="2" fill="{CLAY}" stroke="none"/>'),
"jar":ic(f'<rect x="10" y="17" width="28" height="24" rx="5" fill="{TILE}"/><rect x="12" y="8" width="24" height="9" rx="3" fill="{CLAY}"/>'),
}
# desktop chips: (num, icon, text, label x,y,w, anchor ax,ay, attach side 'l'|'r'|'t'|'b')
S=[
dict(n=1,kick="THE POLISH · BODY SCRUBBER",head=["GENTLE ON SKIN.","TOUGH ON GRIME."],
 fs=64,panel=(1140,80,700,0),head_pos=(0,0,0),
 stat=(1220,370,("1 piece","All-silicone body")),
 chips=[(1,"sparkle","Deep clean, no scratch",1140,610,700,(880,290),'l'),(2,"piece","Stays put, soapy hands",1140,760,700,(745,520),'l')],
 mob=dict(ox=0,stat=(40,820))),
dict(n=2,kick="THE POLISH · BODY SCRUBBER",head=["ONE SCRUBBER.","NONE OF THE USUAL","PROBLEMS."],
 panel=(880,80,940,0),head_pos=(0,0,0),
 stat=None,
 chips=[(1,"shield","No mold hideouts — one-piece silicone",900,600,920,(655,540),'l'),(2,"infinity","No replace-every-month cycle",900,730,920,(745,700),'l'),(3,"smooth","No rough scratchy texture",900,860,920,(700,830),'l')],
 mob=dict(ox=0,stat=None)),
dict(n=3,kick="THE POLISH · BODY SCRUBBER",head=["TURN YOUR SHOWER","INTO A RESET"],
 fs=64,panel=(60,70,760,0),head_pos=(0,0,0),
 stat=(100,300,("Seconds","To rinse clean")),
 chips=[(1,"sparkle","Exfoliate",60,500,520,(1050,640),'r'),(2,"heart","Stimulate circulation",60,650,520,(940,700),'r'),(3,"droplet","Rinse in seconds",60,800,520,(1000,830),'r')],
 mob=dict(ox=110,stat=None,tags=[(-60,-45),(-75,0),(-75,45)])),
dict(n=4,kick="THE POLISH · BODY SCRUBBER",head=["BUILT TO LAST.","NOT TO BE REPLACED."],
 fs=58,panel=(1120,80,720,0),head_pos=(0,0,0),
 stat=(1160,300,("Built-in hook","Hangs on any peg")),
 chips=[(1,"hook","Hangs to dry",1120,540,720,(690,262),'l'),(2,"infinity","One scrubber, years of use",1120,670,720,(890,430),'l'),(3,"dish","Dishwasher-safe deep clean",1120,800,720,(850,840),'l')],
 mob=dict(ox=60,stat=None)),
dict(n=5,kick="THE POLISH · BODY SCRUBBER",head=["MADE OF ONE THING.","DONE WITH COMPROMISE."],
 fs=56,panel=(50,60,780,780),head_pos=(0,0,0),
 stat=(90,810,("1 material","Silicone, end to end")),
 chips=[(1,"piece","One-piece silicone",90,470,700,(1100,235),'r'),(2,"shield","Nothing gets in, nothing grows",90,590,700,(940,575),'r'),(3,"droplet","Rinse it, hang it, done",90,710,700,(850,900),'r')],
 mob=dict(ox=60,stat=None)),
dict(n=6,kick="THE POLISH · BODY SCRUBBER",head=["WORKS WITH ANY WASH"],
 fs=84,panel=(60,60,1040,0),head_pos=(0,0,0),
 stat=(1560,90,("3 ways","To wash")),
 chips=[(1,"bottle","Body wash",560,900,350,(1205,790),'t'),(2,"soap","Bar soap",940,900,350,(1410,835),'t'),(3,"jar","Exfoliating scrubs",1320,900,460,(1625,830),'t')],
 mob=dict(ox=110,stat=None,tags=[(0,85),(0,85),(0,85)])),
]
CSS=f"""
*{{box-sizing:border-box;margin:0}}
body{{background:{SAND};font-family:'Inter',system-ui,sans-serif;color:{INK};}}
.c{{position:relative;overflow:hidden}}
.abs{{position:absolute}}
.panel{{position:absolute;background:{SURF};border-radius:28px;border:1.5px solid rgba(31,20,16,.12)}}
.kick{{font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:{TAUPE}}}
.head{{font-family:'Libre Caslon Display','Libre Caslon Text','Big Caslon',serif;line-height:1.04;letter-spacing:-.005em}}
.chip{{position:absolute;background:{SURF};border-radius:999px;border:1.5px solid rgba(31,20,16,.14);display:flex;align-items:center;}}
.num{{flex:none;border-radius:50%;background:{CLAY};color:{SURF};font-weight:700;display:flex;align-items:center;justify-content:center}}
.ico{{flex:none;border-radius:50%;background:{SAND};display:flex;align-items:center;justify-content:center}}
.ico svg{{width:62%;height:62%}}
.txt{{font-weight:600;line-height:1.15}}
.stat{{position:absolute;border-radius:20px;background:{SAND};border:1.5px solid rgba(31,20,16,.12);padding:16px 24px}}
.stat b{{display:block;font-family:'Libre Caslon Display','Libre Caslon Text',serif;font-weight:400;color:{INK}}}
.stat span{{display:block;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:{TAUPE}}}
"""
FONT='<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700&family=Libre+Caslon+Display&display=swap" rel="stylesheet">'
def desktop(s):
    W,H=1920,1080;o=[]
    px,py,pw,ph=s['panel']
    fs=s.get('fs',72)
    stat=''
    if s['stat'] and s['n']!=6:
        a,b=s['stat'][2];stat=f'<div class="stat" style="position:relative;display:inline-block;margin-top:30px"><b style="font-size:44px">{a}</b><span style="font-size:15px;margin-top:6px">{b}</span></div>'
    o.append(f'<div class="panel" style="left:{px}px;top:{py}px;width:{pw}px;min-height:{ph if s["n"]==5 else 0}px;padding:44px 40px 40px"><div class="kick" style="font-size:19px;margin-bottom:22px">{s["kick"]}</div><div class="head" style="font-size:{fs}px;white-space:nowrap">{"<br>".join(s["head"])}</div>{stat}</div>')
    svg=[]
    for num,icon,text,x,y,w,(ax,ay),side in s['chips']:
        h=96
        o.append(f'<div class="chip" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:0 22px 0 14px;gap:18px"><div class="num" style="width:44px;height:44px;font-size:21px">{num}</div><div class="ico" style="width:68px;height:68px">{ICONS[icon]}</div><div class="txt" style="font-size:30px;white-space:nowrap">{text}</div></div>')
        cx,cy={'l':(x,y+h/2),'r':(x+w,y+h/2),'t':(x+w/2,y),'b':(x+w/2,y+h)}[side]
        svg.append(f'<line x1="{ax}" y1="{ay}" x2="{cx}" y2="{cy}" stroke="{INK}" stroke-width="2.5"/><circle cx="{ax}" cy="{ay}" r="9" fill="{SURF}"/><circle cx="{ax}" cy="{ay}" r="5" fill="{INK}"/>')
    if s['stat'] and s['n']==6:
        x,y,(a,b)=s['stat'];o.append(f'<div class="stat" style="left:{x}px;top:{y}px"><b style="font-size:46px">{a}</b><span style="font-size:15px;margin-top:6px">{b}</span></div>')
    return W,H,f'<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">{"".join(svg)}</svg>'+"".join(o)
def mobile(s):
    W,H=1080,1350;o=[];sc=670/1080;ox=s['mob']['ox'];top=330
    def m(x,y): return (x*sc*1.0-ox*sc*0+0,y*sc+top)
    # image placed with width 1920*sc, offset -ox*sc... ox given in output px
    svg=[]
    o.append(f'<div class="abs" style="left:0;top:0;width:{W}px;height:{top}px;background:{SURF}"></div>')
    o.append(f'<div class="abs" style="left:0;top:1000px;width:{W}px;height:350px;background:{SURF}"></div>')
    o.append(f'<div class="abs" style="left:48px;top:44px;width:984px"><div class="kick" style="font-size:17px;margin-bottom:16px">{s["kick"]}</div><div class="head" style="font-size:{62 if s["n"]!=6 else 66}px">{"<br>".join(s["head"])}</div></div>')
    n=len(s['chips']);ch=84 if n==3 else 96;gap=14;y0=1000+ (350-(n*ch+(n-1)*gap))/2
    for i,(num,icon,text,x,y,w,(ax,ay),side) in enumerate(s['chips']):
        yy=y0+i*(ch+gap)
        o.append(f'<div class="chip" style="left:40px;top:{yy}px;width:1000px;height:{ch}px;padding:0 20px 0 12px;gap:16px;background:{SAND}"><div class="num" style="width:40px;height:40px;font-size:19px">{num}</div><div class="ico" style="width:60px;height:60px;background:{SURF}">{ICONS[icon]}</div><div class="txt" style="font-size:{28 if len(text)<30 else 25}px">{text}</div></div>')
        X=ax*sc-ox;Y=ay*sc+top
        # leader: short line toward nearest free side, number tag
        dx=-1 if X>540 else 1
        tx=X+dx*70;ty=Y-60 if Y>top+120 else Y+60
        tg=s['mob'].get('tags')
        if tg: tx,ty=X+tg[i][0],Y+tg[i][1]
        svg.append(f'<line x1="{X}" y1="{Y}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="2.5"/><circle cx="{X}" cy="{Y}" r="9" fill="{SURF}"/><circle cx="{X}" cy="{Y}" r="5" fill="{INK}"/><circle cx="{tx}" cy="{ty}" r="22" fill="{CLAY}"/><text x="{tx}" y="{ty+7}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="21" fill="{SURF}">{num}</text>')
    if s['stat']:
        a,b=s['stat'][2]
        sx,sy=(s['mob']['stat'] or (40,880))
        o.append(f'<div class="stat" style="left:{sx}px;top:{sy}px;padding:12px 20px"><b style="font-size:36px">{a}</b><span style="font-size:13px;margin-top:4px">{b}</span></div>')
    return W,H,f'<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">{"".join(svg)}</svg>'+"".join(o)
def page(s,kind,base):
    if kind=='d':
        W,H,body=desktop(s);bg=f'<img class="abs" src="{base}" style="left:0;top:0;width:{W}px;height:{H}px">'
    else:
        W,H,body=mobile(s);sc=670/1080;bg=f'<img class="abs" src="{base}" style="left:{-s["mob"]["ox"]}px;top:330px;width:{1920*sc}px;height:670px">'
    return f'<!doctype html><meta charset=utf-8>{FONT}<style>{CSS}</style><div class="c" style="width:{W}px;height:{H}px">{bg}{body}</div>'
out=sys.argv[1]
os.makedirs(out,exist_ok=True)
for s in S:
    for k in 'dm'[:0]+'dm':
        open(f'{out}/s{s["n"]}_{"desktop" if k=="d" else "mobile"}.html','w').write(page(s,'d' if k=='d' else 'm',f'file:///tmp/gi_base/b{s["n"]}.jpg'))
