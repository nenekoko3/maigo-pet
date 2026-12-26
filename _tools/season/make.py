import random, base64, asyncio, math
from playwright.async_api import async_playwright
def b64(f): return "data:image/png;base64,"+base64.b64encode(open(f,'rb').read()).decode()
CN=b64('cat_nenmatsu.png'); CS=b64('cat_shogatsu.png')
F="'Noto Sans CJK JP',sans-serif"; SERIF="'Noto Serif CJK JP',serif"
SIZES={'b':(1500,500),'p':(1200,675)}
# layout: text box & cat placement
L={'b':dict(tx=300,ty=None,tw=660,cx=990,cy=95,cw=290,fs=1.0),
   'p':dict(tx=50,ty=None,tw=700,cx=770,cy=190,cw=360,fs=1.12)}

def dots(W,H,n,seed,col='#fff',maxs=4,op=(.4,1)):
    r=random.Random(seed); return ''.join(f'<i style="position:absolute;left:{r.uniform(0,W):.0f}px;top:{r.uniform(0,H):.0f}px;width:{(s:=r.uniform(1.5,maxs)):.1f}px;height:{s:.1f}px;border-radius:50%;background:{col};opacity:{r.uniform(*op):.2f}"></i>' for _ in range(n))

def paw(x,y,s,col,rot=0,op=1):
    return f'''<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);opacity:{op}" viewBox="0 0 100 100"><g fill="{col}">
<ellipse cx="50" cy="66" rx="24" ry="20"/><ellipse cx="22" cy="40" rx="10" ry="13"/><ellipse cx="40" cy="22" rx="10" ry="13"/><ellipse cx="60" cy="22" rx="10" ry="13"/><ellipse cx="78" cy="40" rx="10" ry="13"/></g></svg>'''

def ume(x,y,s,petal,center='#f9d36b',op=1,rot=0):
    ps=''.join(f'<circle cx="{50+28*math.cos(math.radians(a-90+rot)):.1f}" cy="{50+28*math.sin(math.radians(a-90+rot)):.1f}" r="22" fill="{petal}"/>' for a in range(0,360,72))
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{op}" viewBox="0 0 100 100">{ps}<circle cx="50" cy="50" r="11" fill="{center}"/></svg>'

def kadomatsu(x,y,s):
    return f'''<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s*1.5}px" viewBox="0 0 100 150">
<g fill="#2e7d32"><path d="M8 70 Q20 40 32 66 Q40 38 50 64 Q60 36 68 66 Q80 40 92 70 Z"/></g>
<g fill="#7cb342" stroke="#558b2f" stroke-width="1.5">
<path d="M30 30 L44 18 L44 120 L30 120Z"/><path d="M44 8 L58 -4 L58 120 L44 120Z"/><path d="M58 24 L72 12 L72 120 L58 120Z"/></g>
<g fill="#f1f8e9"><ellipse cx="37" cy="27" rx="6" ry="3"/><ellipse cx="51" cy="5" rx="6" ry="3"/><ellipse cx="65" cy="21" rx="6" ry="3"/></g>
<path d="M18 100 L82 100 L78 148 L22 148 Z" fill="#c8a96a" stroke="#8d6e3f" stroke-width="2"/>
<g stroke="#8d6e3f" stroke-width="2"><line x1="20" y1="115" x2="80" y2="115"/><line x1="21" y1="130" x2="79" y2="130"/></g>
<rect x="16" y="104" width="68" height="7" fill="#c62828"/>
<circle cx="80" cy="96" r="7" fill="#e53935"/><circle cx="20" cy="96" r="6" fill="#e53935"/></svg>'''

def cat(fmt,src,halo,rot=0,dx=0,dy=0):
    l=L[fmt]; x=l['cx']+dx; y=l['cy']+dy; w=l['cw']; hs=w*1.14
    h=f'<div style="position:absolute;left:{x-(hs-w)/2}px;top:{y-(hs-w)/2+5}px;width:{hs}px;height:{hs}px;border-radius:50%;background:radial-gradient(circle,{halo} 0%,{halo} 56%,rgba(255,255,255,0) 71%)"></div>' if halo else ''
    return h+f'<img src="{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);transform-origin:50% 90%">'

def text(fmt,top,inner,col):
    l=L[fmt]
    if fmt=='b':
        return f'<div style="position:absolute;left:{l["tx"]}px;top:{top}px;width:{l["tw"]}px;text-align:center;color:{col}">{inner}</div>'
    z=1.3
    return f'<div style="position:absolute;left:{l["tx"]}px;top:0;width:{l["tw"]}px;height:675px;display:flex;align-items:center;justify-content:center"><div style="zoom:{z};white-space:nowrap;text-align:center;color:{col};margin-top:-20px">{inner}</div></div>'

def site(col): return f'<div style="font-size:19px;margin-top:16px;letter-spacing:.1em;color:{col}">🐾 ねねここ</div>'

def page(W,H,bg,body):
    return f'''<meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;font-family:{F};font-size:16px}}</style>
<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{bg}">{body}</div>'''

# ---------- 年末 ----------
def N1(fmt):
    W,H=SIZES[fmt]
    body=dots(W,H,160,1,'#fff',3.5)+dots(W,H,25,2,'#ffe9a8',5,(.6,1))
    body+=f'<div style="position:absolute;right:{120 if fmt=="b" else 90}px;top:38px;width:80px;height:80px;border-radius:50%;box-shadow:-18px 10px 0 0 #fff3c4;transform:rotate(-20deg)"></div>'
    body+=f'<div style="position:absolute;left:-10%;right:-10%;bottom:-{H*0.3}px;height:{H*0.42}px;background:#1d2a5c;border-radius:50%"></div>'
    body+=cat(fmt,CN,'rgba(255,248,225,.95)',rot=7)
    body+=text(fmt,78,f'''<div style="font-family:{SERIF};font-size:58px;font-style:italic;color:#ffd77a;letter-spacing:.04em;text-shadow:0 2px 14px rgba(255,210,120,.45)">Thank you 2026</div>
<div style="font-size:28px;font-weight:700;margin-top:16px;line-height:1.6">今年も拡散のご協力、<br>本当にありがとうございました</div>
<div style="font-size:21px;margin-top:12px;color:#ffe9b0">来年もどうぞよろしくお願いいたします</div>{site('#cdd6f5')}''','#fff')
    return page(W,H,'radial-gradient(ellipse at 75% 15%,#2b3f8f 0%,#16205a 55%,#0b1238 100%)',body)

def N2(fmt):
    W,H=SIZES[fmt]; r=random.Random(3); body=''
    for _ in range(28 if fmt=='b' else 30):
        body+=paw(r.uniform(-20,W-40),r.uniform(-20,H-40),r.uniform(40,80),r.choice(['#e8c9a0','#f0b8b0','#d9c3a5']),r.uniform(-40,40),r.uniform(.35,.6))
    l=L[fmt]
    hx=l['cx']+l['cw']-(20 if fmt=='b' else 90); hy=l['cy']+(250 if fmt=='b' else 300)
    body+=cat(fmt,CN,'rgba(255,255,255,.9)',rot=9)
    body+=f'<div style="position:absolute;left:{hx}px;top:{hy-150}px;width:104px;height:104px;border:5px solid #c62828;border-radius:50%;color:#c62828;font-family:{SERIF};font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center;transform:rotate(-12deg);opacity:.85;line-height:1.05;text-align:center">感謝</div>'
    body+=text(fmt,88,f'''<div style="font-size:24px;letter-spacing:.35em;color:#c62828;font-weight:700">— 2026年 ありがとう —</div>
<div style="font-family:{SERIF};font-size:34px;font-weight:700;margin-top:16px;line-height:1.55;color:#5d4037">みなさまのリポストが、<br>迷子の子をおうちへ導いてくれました</div>
<div style="font-size:21px;margin-top:12px;color:#8d6e63">来年もどうぞよろしくお願いいたします</div>{site('#a1887f')}''','#5d4037')
    return page(W,H,'linear-gradient(#fffaf0,#fbefd9)',body)

def N3(fmt):
    W,H=SIZES[fmt]; r=random.Random(5); body=dots(W,H*0.4,40,6,'#fff',3,(.3,.8))
    # houses silhouette with lit windows
    x=-20; base=H
    while x<W:
        w=r.randint(70,130); h=r.randint(60,120)
        body+=f'<div style="position:absolute;left:{x}px;top:{base-h}px;width:{w}px;height:{h}px;background:#3a2346"></div>'
        body+=f'<div style="position:absolute;left:{x-8}px;top:{base-h-w*0.38}px;width:0;height:0;border-left:{w/2+8}px solid transparent;border-right:{w/2+8}px solid transparent;border-bottom:{w*0.4}px solid #3a2346"></div>'
        for k in range(r.randint(1,3)):
            body+=f'<div style="position:absolute;left:{x+12+k*28}px;top:{base-h+18}px;width:16px;height:18px;background:#ffd36e;box-shadow:0 0 12px 3px rgba(255,200,90,.6);border-radius:2px"></div>'
        x+=w+r.randint(4,30)
    body+=cat(fmt,CN,'rgba(255,240,215,.92)',rot=7,dy=-20)
    body+=text(fmt,62,f'''<div style="font-family:{SERIF};font-size:54px;color:#fff3d6;letter-spacing:.12em;text-shadow:0 2px 12px rgba(120,40,60,.5)">ありがとう</div>
<div style="font-size:27px;font-weight:700;margin-top:12px;line-height:1.6;text-shadow:0 1px 8px rgba(80,20,60,.5)">たくさんの温かいご協力に、<br>心より感謝申し上げます</div>
<div style="font-size:21px;margin-top:10px;color:#ffe3c2">来年もどうぞよろしくお願いいたします</div>{site('#ffe3d0')}''','#fff')
    return page(W,H,'linear-gradient(#5b3a8a 0%,#b5577a 45%,#f08a5d 78%,#f7b267 100%)',body)

# ---------- 正月 ----------
def S1(fmt):
    W,H=SIZES[fmt]; l=L[fmt]
    sx=l['cx']+l['cw']/2; body=''
    body+=f'<div style="position:absolute;left:{sx-210}px;top:{H-290}px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,#fff5c8 0%,#ffd77a 40%,#ffb347 62%,rgba(255,179,71,0) 72%)"></div>'
    # mountains
    body+=f'<svg style="position:absolute;left:0;bottom:0;width:{W}px;height:{H*0.45}px" viewBox="0 0 1000 200" preserveAspectRatio="none"><path d="M0 200 L0 150 Q150 90 300 140 Q450 70 600 130 Q760 80 1000 140 L1000 200Z" fill="#7a4a6e" opacity=".55"/><path d="M0 200 L0 175 Q200 130 420 170 Q650 120 1000 168 L1000 200Z" fill="#4e2f55"/></svg>'
    # gold clouds
    for (cx,cy,cw) in [(40,90,260),(W-300,60,240),(160,H-170,220)]:
        body+=f'<div style="position:absolute;left:{cx}px;top:{cy}px;width:{cw}px;height:34px;background:linear-gradient(90deg,rgba(255,215,120,0),rgba(255,215,120,.75) 25%,rgba(255,215,120,.75) 75%,rgba(255,215,120,0));border-radius:20px"></div>'
    body+=cat(fmt,CS,'rgba(255,250,230,.9)',dy=-25)
    body+=text(fmt,70,f'''<div style="font-family:{SERIF};font-size:72px;font-weight:700;color:#fff;letter-spacing:.25em;text-shadow:0 3px 16px rgba(150,40,40,.45)">謹賀新年</div>
<div style="font-size:27px;font-weight:700;margin-top:10px;line-height:1.6;text-shadow:0 1px 8px rgba(120,30,40,.45)">迷子の子が、一日も早く<br>おうちに帰れますように</div>
<div style="font-size:21px;margin-top:10px;color:#fff3d0">本年もどうぞよろしくお願いいたします</div>{site('#fff0dc')}''','#fff')
    return page(W,H,'linear-gradient(#3d5a99 0%,#9a6aa8 38%,#f08c7a 70%,#ffc57a 100%)',body)

def S2(fmt):
    W,H=SIZES[fmt]; r=random.Random(9)
    sei="radial-gradient(circle at 50% 100%, transparent 0 10px, rgba(255,215,120,.22) 10px 13px, transparent 13px 20px, rgba(255,215,120,.22) 20px 23px, transparent 23px 30px, rgba(255,215,120,.22) 30px 33px, transparent 33px)"
    body=f'<div style="position:absolute;inset:0;background:{sei};background-size:66px 33px;opacity:.9"></div>'
    for (x,y,s) in [(30,30,70),(110,380 if fmt=='b' else 540,60),(W-120,30,74),(W-60,H-110,56),(220,40,44),(W-240,H-80,46)]:
        body+=ume(x,y,s,r.choice(['#fff','#ffd6de']),op=.95,rot=r.uniform(0,72))
    body+=cat(fmt,CS,'rgba(255,255,255,.95)')
    body+=text(fmt,72,f'''<div style="font-size:22px;letter-spacing:.5em;color:#ffd77a;font-weight:700">2027</div>
<div style="font-family:{SERIF};font-size:50px;font-weight:700;margin-top:6px;letter-spacing:.06em">あけましておめでとう<br>ございます</div>
<div style="font-size:23px;margin-top:14px;color:#ffe9b0">本年もどうぞよろしくお願いいたします</div>{site('#ffdada')}''','#fff')
    return page(W,H,'linear-gradient(135deg,#a8141f,#c62828 55%,#d84a3a)',body)

def S3(fmt):
    W,H=SIZES[fmt]; body=dots(W,H,70,11,'#d4a64a',3,(.3,.6))
    ks=150 if fmt=='b' else 170
    body+=kadomatsu(40 if fmt=='b' else W-ks-430, H-ks*1.5+4, ks) if False else ''
    body+=kadomatsu(W-ks-20,H-ks*1.5+2,ks)
    body+=kadomatsu(20 if fmt=='b' else 15,H-ks*1.5+2,ks*(0.8 if fmt=='b' else 0.75))
    body+=f'<div style="position:absolute;left:0;right:0;bottom:0;height:18px;background:#c9a24a"></div>'
    body+=ume(L[fmt]['tx']+30,40,44,'#f4a7b9',op=.9)+ume(L[fmt]['tx']+L[fmt]['tw']-80,50,36,'#e57373',op=.9)
    body+=cat(fmt,CS,'rgba(255,255,255,.95)',dx=-60 if fmt=='b' else -60)
    body+=text(fmt,85,f'''<div style="font-family:{SERIF};font-size:30px;color:#b71c1c;letter-spacing:.6em;font-weight:700">賀正</div>
<div style="font-family:{SERIF};font-size:36px;font-weight:700;margin-top:12px;line-height:1.55;color:#3e2723">今年も、迷子の子と<br>ご家族をつなぐお手伝いを</div>
<div style="font-size:22px;margin-top:12px;color:#6d4c41">本年もどうぞよろしくお願いいたします</div>{site('#8d6e63')}''','#3e2723')
    return page(W,H,'linear-gradient(#fffdf6,#fbf1dc)',body)

D=[('nenmatsu_1_yozora',N1),('nenmatsu_2_nikukyu',N2),('nenmatsu_3_yuugure',N3),
   ('shogatsu_1_hinode',S1),('shogatsu_2_koumei',S2),('shogatsu_3_kadomatsu',S3)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for fmt in 'bp':
            W,H=SIZES[fmt]; pg=await b.new_page(viewport={'width':W,'height':H})
            for nm,fn in D:
                await pg.set_content(fn(fmt)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'out/{nm}_{"banner" if fmt=="b" else "post"}.png')
        await b.close()
asyncio.run(main())
