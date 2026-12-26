src=open('make.py').read().replace('asyncio.run(main())','')
exec(src)
_text=text
C={}
def text(fmt,top,inner,col):
    c=C
    msg=f'''<div style="font-size:24px;letter-spacing:.35em;color:{c['a']};font-weight:700">— 2026年 ありがとう —</div>
<div style="font-family:{SERIF};font-size:{34 if fmt=='b' else 29}px;font-weight:700;margin-top:16px;line-height:1.55;color:{c['m']}">みなさまのリポストが、<br>迷子の子をおうちへ導いてくれました</div>
<div style="font-size:21px;margin-top:12px;color:{c['s']}">来年もどうぞよろしくお願いいたします</div>{site(c['n'])}'''
    return _text(fmt,top if fmt=='p' else 98,msg,c['m'])
def kansha(fmt,col='#c62828',bg='none'):
    l=L[fmt]; hx=l['cx']+l['cw']-(20 if fmt=='b' else 90); hy=l['cy']+(250 if fmt=='b' else 300)
    return f'<div style="position:absolute;left:{hx}px;top:{hy-150}px;width:104px;height:104px;border:5px solid {col};background:{bg};border-radius:50%;color:{col};font-family:{SERIF};font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center;transform:rotate(-12deg);opacity:.9">感謝</div>'

def Yuki(fmt):
    W,H=SIZES[fmt]; body=dots(W,H,120,51,'#fff',6,(.6,1))+flakes(10,52,'#b9d4ee') if False else dots(W,H,120,51,'#ffffff',6,(.6,1))
    body+=f'<div style="position:absolute;left:-10%;right:-10%;bottom:-{H*0.25}px;height:{H*0.45}px;background:#fff;border-radius:50%"></div>'
    pts=[(0.03,0.86),(0.09,0.92),(0.15,0.85),(0.21,0.91),(0.27,0.84),(0.33,0.9),(0.39,0.83),(0.45,0.89)]
    body+=''.join(paw(W*x,H*y,40,'#8fa9c9',90,.6) for x,y in pts)
    body+=cat(fmt,CN,'rgba(255,255,255,.95)',rot=7)+kansha(fmt,'#c62828','rgba(255,255,255,.7)')
    body+=text(fmt,88,'','')
    return page(W,H,'linear-gradient(#cfe3f5,#eaf3fb 70%)',body)

def Enji(fmt):
    W,H=SIZES[fmt]; r=random.Random(61)
    body=''.join(f'<div style="position:absolute;left:{r.uniform(0,W):.0f}px;top:{r.uniform(0,H):.0f}px;width:{(s:=r.uniform(3,7)):.0f}px;height:{s:.0f}px;background:#e9c46a;opacity:{r.uniform(.3,.8):.2f};transform:rotate(45deg)"></div>' for _ in range(60))
    # 水引 lines
    body+=f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px" viewBox="0 0 {W} {H}" fill="none" stroke-width="4"><path d="M0 {H-60} C{W*0.3} {H-110} {W*0.6} {H-10} {W} {H-70}" stroke="#e9c46a"/><path d="M0 {H-48} C{W*0.3} {H-98} {W*0.6} {H+2} {W} {H-58}" stroke="#fff" opacity=".8"/><path d="M0 {H-36} C{W*0.3} {H-86} {W*0.6} {H+14} {W} {H-46}" stroke="#e9c46a"/></svg>'
    body+=cat(fmt,CN,'rgba(255,245,225,.95)',rot=7)+kansha(fmt,'#e9c46a','rgba(120,20,30,.6)')
    body+=text(fmt,88,'','')
    return page(W,H,'linear-gradient(135deg,#6d0f1c,#8e1b2a 55%,#a3283a)',body)

SC=[('orei_1_nikukyu',N2,dict(a='#c62828',m='#5d4037',s='#8d6e63',n='#a1887f')),
    ('orei_2_yozora',N1,dict(a='#ffd77a',m='#ffffff',s='#ffe9b0',n='#cdd6f5')),
    ('orei_3_yuugure',N3,dict(a='#fff3d6',m='#ffffff',s='#ffe3c2',n='#ffe3d0')),
    ('orei_4_yuki',Yuki,dict(a='#c62828',m='#2b3f6b',s='#4d6694',n='#6f84ad')),
    ('orei_5_enji',Enji,dict(a='#e9c46a',m='#ffffff',s='#f6e3b4',n='#f0cfa0'))]
async def main6():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for fmt in 'bp':
            W,H=SIZES[fmt]; pg=await b.new_page(viewport={'width':W,'height':H})
            for nm,fn,c in SC:
                C.clear(); C.update(c)
                await pg.set_content(fn(fmt)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'out6/{nm}_{"banner" if fmt=="b" else "post"}.png')
        await b.close()
asyncio.run(main6())
