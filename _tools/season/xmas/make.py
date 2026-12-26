import random, base64, asyncio
from playwright.async_api import async_playwright
cat=base64.b64encode(open('/home/claude/xmas/cat_xmas.png','rb').read()).decode()
CAT=f"data:image/png;base64,{cat}"
F="'Noto Sans CJK JP','Noto Sans CJK TC',sans-serif"
SERIF="'Noto Serif CJK JP','Noto Serif CJK TC',serif"

def snow(n,seed,col='#fff',maxs=7,op=(0.5,1)):
    r=random.Random(seed); out=[]
    for _ in range(n):
        x=r.uniform(0,1500); y=r.uniform(0,500); s=r.uniform(2,maxs); o=r.uniform(*op)
        out.append(f'<i style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;border-radius:50%;background:{col};opacity:{o:.2f}"></i>')
    return ''.join(out)

def flakes(n,seed,col='#fff'):
    r=random.Random(seed); out=[]
    for _ in range(n):
        x=r.uniform(0,1460); y=r.uniform(0,460); s=r.uniform(16,34); o=r.uniform(.35,.8)
        out.append(f'<b style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;font-size:{s:.0f}px;color:{col};opacity:{o:.2f};font-weight:400">❄</b>')
    return ''.join(out)

base=f"""<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1500px;height:500px;overflow:hidden;font-family:{F}}}
.c{{position:relative;width:1500px;height:500px;overflow:hidden}}</style>"""

A=f"""{base}<div class="c" style="background:radial-gradient(ellipse at 70% 20%,#2c3e8c 0%,#141c4a 55%,#0a0f2e 100%)">
{snow(170,1)}{flakes(14,2,'#cfe3ff')}
<div style="position:absolute;right:150px;top:40px;width:90px;height:90px;border-radius:50%;background:#fff6d5;box-shadow:0 0 50px 18px rgba(255,240,190,.45)"></div>
<div style="position:absolute;left:0;right:0;bottom:-150px;height:200px;background:#eef4ff;border-radius:50% 50% 0 0/100% 100% 0 0"></div>
<div style="position:absolute;left:-200px;bottom:-170px;width:900px;height:220px;background:#dfe9fb;border-radius:50%"></div>
<div style="position:absolute;left:880px;top:95px;width:330px;height:330px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0%,rgba(255,255,255,.85) 58%,rgba(255,255,255,0) 72%)"></div>
<img src="{CAT}" style="position:absolute;left:905px;top:100px;width:290px">
<div style="position:absolute;left:290px;top:95px;width:640px;color:#fff;text-align:center">
<div style="font-family:{SERIF};font-size:62px;white-space:nowrap;font-style:italic;letter-spacing:.04em;color:#ffe08a;text-shadow:0 2px 14px rgba(255,210,120,.5)">Merry Christmas</div>
<div style="font-size:27px;font-weight:700;margin-top:18px;line-height:1.6">迷子の子が、おうちで<br>クリスマスを迎えられますように</div>
<div style="font-size:19px;margin-top:16px;opacity:.9;letter-spacing:.1em">🐾 全国迷子情報リンク集</div></div></div>"""

def garland(seed):
    r=random.Random(seed); cols=['#c62828','#2e7d32','#f9a825','#c62828','#1565c0','#2e7d32']; out=[]
    for i in range(24):
        x=i*65+8; y=18+14*((i%2))
        out.append(f'<div style="position:absolute;left:{x}px;top:{y-6}px;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-top:58px solid {cols[i%len(cols)]};filter:drop-shadow(0 2px 2px rgba(0,0,0,.15))"></div>')
    return '<div style="position:absolute;left:0;top:6px;width:1500px;height:4px;border-top:3px solid #8d6e63;border-radius:50%"></div>'+''.join(out)

def orn(x,y,c,s=46,l=60):
    return f'<div style="position:absolute;left:{x+s/2-1}px;top:0;width:2px;height:{y}px;background:#b8a27a"></div><div style="position:absolute;left:{x+s/2-7}px;top:{y-6}px;width:14px;height:10px;background:#d4af37;border-radius:3px"></div><div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff8 0 10%,{c} 35%,{c})"></div>'

def gift(x,c,rib,w=90,h=80):
    return f'<div style="position:absolute;left:{x}px;bottom:30px;width:{w}px;height:{h}px;background:{c};border-radius:6px;box-shadow:0 4px 8px rgba(0,0,0,.15)"><div style="position:absolute;left:{w/2-7}px;top:0;width:14px;height:100%;background:{rib}"></div><div style="position:absolute;left:0;top:{h*0.38}px;width:100%;height:13px;background:{rib}"></div></div>'

B=f"""{base}<div class="c" style="background:linear-gradient(#fffaf0,#fdf1dc)">
{snow(80,3,'#e8c9a0',6,(.3,.6))}
{garland(4)}
{orn(150,150,'#c62828')}{orn(260,110,'#2e7d32',40)}{orn(1290,140,'#1565c0',42)}{orn(1390,105,'#c62828',38)}
<div style="position:absolute;left:0;right:0;bottom:0;height:34px;background:#e9d7b8"></div>
{gift(1000,'#2e7d32','#f9a825')}{gift(1250,'#c62828','#fff',80,95)}{gift(1335,'#1565c0','#f9a825',70,60)}
<img src="{CAT}" style="position:absolute;left:1060px;top:145px;width:250px">
<div style="position:absolute;left:330px;top:120px;width:640px;text-align:center">
<div style="font-family:{SERIF};font-size:64px;font-style:italic;color:#c62828">Merry Christmas</div>
<div style="font-size:27px;font-weight:700;color:#2e5e2f;margin-top:16px;line-height:1.6">迷子の子が、おうちで<br>クリスマスを迎えられますように</div>
<div style="font-size:19px;margin-top:14px;color:#6d4c41;letter-spacing:.1em">🐾 全国迷子情報リンク集</div></div></div>"""

def tree(x,base_y,h,col='#e8f5e9',op=.95):
    w=h*0.62; out=''
    for k,(fw,fy) in enumerate([(1,0),(0.8,-h*0.28),(0.58,-h*0.52)]):
        tw=w*fw; th=h*0.45
        out+=f'<div style="position:absolute;left:{x-tw/2}px;top:{base_y+fy-th}px;width:0;height:0;border-left:{tw/2}px solid transparent;border-right:{tw/2}px solid transparent;border-bottom:{th}px solid {col};opacity:{op}"></div>'
    return out

def lights(seed,n=60):
    r=random.Random(seed); cols=['#ffd54f','#ff8a80','#80d8ff','#b9f6ca','#fff']; out=[]
    for _ in range(n):
        x=r.uniform(0,1500); y=r.uniform(0,500); c=r.choice(cols); s=r.uniform(3,6)
        out.append(f'<i style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;border-radius:50%;background:{c};box-shadow:0 0 8px 3px {c}88"></i>')
    return ''.join(out)

C=f"""{base}<div class="c" style="background:linear-gradient(160deg,#0f4d2e,#0a3320)">
{lights(5,55)}
{tree(120,470,330,'#1b6b42',1)}{tree(255,480,250,'#1f7a4b',1)}{tree(1390,470,320,'#1b6b42',1)}{tree(1270,485,230,'#1f7a4b',1)}
{snow(90,6,'#fff',5,(.4,.9))}
<div style="position:absolute;left:0;right:0;bottom:-40px;height:90px;background:#f1f8f4;border-radius:50% 50% 0 0/100% 100% 0 0"></div>
<div style="position:absolute;left:870px;top:70px;width:370px;height:370px;border-radius:50%;background:radial-gradient(circle,#fffbe8 0%,#fff4c8 55%,rgba(255,244,200,0) 72%)"></div>
<img src="{CAT}" style="position:absolute;left:910px;top:90px;width:290px">
<div style="position:absolute;left:330px;top:115px;width:560px;text-align:center;color:#fff">
<div style="font-size:30px;color:#ffd54f;letter-spacing:.3em">★ ★ ★</div>
<div style="font-family:{SERIF};font-size:64px;font-style:italic;color:#ffd54f">Merry Christmas</div>
<div style="font-size:26px;font-weight:700;margin-top:14px;line-height:1.6">迷子の子が、おうちで<br>クリスマスを迎えられますように</div>
<div style="font-size:19px;margin-top:12px;opacity:.9;letter-spacing:.1em">🐾 全国迷子情報リンク集</div></div></div>"""

def paws(seed):
    out=[]; pts=[(60,420,-20),(150,380,-10),(250,400,-15),(340,355,0),(430,385,-5),(520,345,5),(610,370,0),(700,330,10),(790,355,5)]
    for (x,y,rot) in pts:
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot+70}deg);font-size:34px;opacity:.55;color:#fff">🐾</div>')
    return ''.join(out)

D=f"""{base}<div class="c" style="background:linear-gradient(135deg,#b71c1c,#d32f2f 60%,#e53935)">
{flakes(22,7)}{snow(120,8)}
<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(#ffffff,#eef3f8);border-radius:60% 40% 0 0/60% 60% 0 0"></div>
<div style="position:absolute;left:340px;top:375px;font-size:30px;letter-spacing:46px;filter:grayscale(1) brightness(.85);opacity:.6">🐾🐾🐾🐾🐾🐾</div>
<div style="position:absolute;left:960px;top:85px;width:330px;height:330px;border-radius:50%;background:radial-gradient(circle,#fff 0%,#fff 56%,rgba(255,255,255,0) 71%)"></div>
<img src="{CAT}" style="position:absolute;left:985px;top:95px;width:285px">
<div style="position:absolute;left:330px;top:70px;width:620px;text-align:center;color:#fff">
<div style="font-family:{SERIF};font-size:64px;font-style:italic;color:#fff">Merry Christmas</div>
<div style="font-size:30px;font-weight:700;margin-top:14px;line-height:1.55">みんながあったかいおうちで<br>過ごせますように</div>
<div style="font-size:19px;margin-top:14px;letter-spacing:.1em;color:#ffe0e0">🐾 全国迷子情報リンク集</div></div></div>"""

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1500,'height':500})
        for nm,h in [('xmas_1_yozora',A),('xmas_2_garland',B),('xmas_3_tree',C),('xmas_4_ashiato',D)]:
            await pg.set_content('<meta charset="utf-8">'+h); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/home/claude/xmas/{nm}.png')
        await b.close()
asyncio.run(main())
