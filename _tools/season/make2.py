src=open('make.py').read().replace('asyncio.run(main())','')
exec(src)
K={k:b64(f'kcat_{k}.png') for k in ['aka','kon','pink','midori']}
L2={'b':dict(cx=985,cy=55,cw=300),'p':dict(cx=760,cy=120,cw=370)}
def kcat(fmt,k,halo=None,dx=0,dy=0):
    l=L2[fmt]; x=l['cx']+dx; y=l['cy']+dy; w=l['cw']; h=w*560/512
    hb=f'<div style="position:absolute;left:{x-w*0.1}px;top:{y+h*0.05}px;width:{w*1.2}px;height:{w*1.2}px;border-radius:50%;background:radial-gradient(circle,{halo} 0%,{halo} 52%,rgba(255,255,255,0) 70%)"></div>' if halo else ''
    return hb+f'<img src="{K[k]}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px">'
def stamp(x,y,s,col='#d32f2f',rot=-12,op=.85):
    return f'''<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);opacity:{op}" viewBox="0 0 100 100">
<circle cx="50" cy="50" r="45" fill="none" stroke="{col}" stroke-width="6"/><g fill="{col}">
<ellipse cx="50" cy="62" rx="17" ry="14"/><ellipse cx="29" cy="44" rx="7" ry="9"/><ellipse cx="42" cy="31" rx="7" ry="9"/><ellipse cx="58" cy="31" rx="7" ry="9"/><ellipse cx="71" cy="44" rx="7" ry="9"/></g></svg>'''
def stamp_at(fmt,bx,by,pxp,pyp,s=96,**kw):
    return stamp(bx if fmt=='b' else pxp, by if fmt=='b' else pyp, s if fmt=='b' else s*1.15,**kw)

def K1(fmt):
    W,H=SIZES[fmt]
    body=''.join(f'<div style="position:absolute;left:{i*W/6}px;top:0;width:2px;height:{H}px;background:rgba(150,110,30,.25)"></div>' for i in range(1,6))
    body+=dots(W,H,90,21,'#fff8d0',4,(.4,.9))
    for (x,y,w) in [(40,60,280),(W-330,H-120,300),(200,H-70,240)]:
        body+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:30px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55) 25%,rgba(255,255,255,.55) 75%,rgba(255,255,255,0));border-radius:16px"></div>'
    body+=kcat(fmt,'aka','rgba(255,255,255,.65)')
    body+=stamp_at(fmt,1270,330,1080,470)
    body+=text(fmt,68,f'''<div style="font-family:{SERIF};font-size:74px;font-weight:700;color:#b71c1c;letter-spacing:.25em">謹賀新年</div>
<div style="font-size:27px;font-weight:700;margin-top:8px;line-height:1.6;color:#5d3a12">迷子の子が、一日も早く<br>おうちに帰れますように</div>
<div style="font-size:21px;margin-top:10px;color:#7a5418">本年もどうぞよろしくお願いいたします</div>{site('#8a6420')}''','#5d3a12')
    return page(W,H,'linear-gradient(135deg,#f3d98a,#e8c260 40%,#f7e3a3 60%,#dcb24f)',body)

def K2(fmt):
    W,H=SIZES[fmt]; r=random.Random(31); body=''
    body+=f'<div style="position:absolute;left:{L2[fmt]["cx"]-30}px;top:{L2[fmt]["cy"]+20}px;width:{L2[fmt]["cw"]*1.2}px;height:{L2[fmt]["cw"]*1.2}px;border-radius:50%;background:#e53935;opacity:.9"></div>'
    # ume branch
    body+=f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px" viewBox="0 0 {W} {H}"><path d="M-10 40 Q120 70 200 30 M90 55 Q140 110 120 160" stroke="#5d4037" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M{W+10} {H-40} Q{W-150} {H-90} {W-260} {H-40} M{W-120} {H-70} Q{W-170} {H-140} {W-150} {H-190}" stroke="#5d4037" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
    for (x,y,s,c) in [(170,8,50,'#f06292'),(60,30,40,'#fff'),(100,120,46,'#f06292'),(130,62,30,'#f8bbd0'),(W-280,H-75,50,'#f06292'),(W-180,H-215,44,'#f06292'),(W-130,H-110,36,'#f8bbd0')]:
        body+=ume(x,y,s,c,op=1,rot=r.uniform(0,72))
    body+=kcat(fmt,'kon','rgba(255,255,255,.9)')
    body+=stamp_at(fmt,315,345,40,520,90)
    body+=text(fmt,85,f'''<div style="font-size:22px;letter-spacing:.5em;color:#c62828;font-weight:700">2027</div>
<div style="font-family:{SERIF};font-size:48px;font-weight:700;margin-top:6px;line-height:1.4;color:#1a2a5e">あけましておめでとう<br>ございます</div>
<div style="font-size:22px;margin-top:12px;color:#455a8a">本年もどうぞよろしくお願いいたします</div>{site('#7986a8')}''','#1a2a5e')
    return page(W,H,'linear-gradient(#fffdf8,#f6efe2)',body)

def K3(fmt):
    W,H=SIZES[fmt]; body=''
    body+=f'<div style="position:absolute;left:{W*0.5-200}px;top:{H-190}px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,#fff7d1 0%,#ffd98a 45%,rgba(255,200,120,0) 70%)"></div>'
    for (x,y,w) in [(30,70,260),(W-320,90,280),(W*0.4,H-62,300)]:
        body+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:26px;background:#fff;opacity:.75;border-radius:14px"></div><div style="position:absolute;left:{x+40}px;top:{y-16}px;width:{w*0.5}px;height:26px;background:#fff;opacity:.75;border-radius:14px"></div>'
    # paw trail toward cat
    pts=[(0.05,0.85),(0.12,0.78),(0.19,0.86),(0.26,0.79)] if fmt=='b' else [(0.03,0.9),(0.1,0.84),(0.17,0.91),(0.24,0.85)]
    body+=''.join(paw(W*x,H*y,38,'#e98aa8',70,.55) for x,y in pts)
    body+=kcat(fmt,'pink','rgba(255,255,255,.85)')
    body+=stamp_at(fmt,1275,40,1090,90,86,col='#c2185b')
    body+=text(fmt,72,f'''<div style="font-family:{SERIF};font-size:52px;font-style:italic;color:#d81b60;letter-spacing:.04em">Happy New Year</div>
<div style="font-size:30px;font-weight:700;margin-top:10px;color:#6a3a6e;letter-spacing:.15em">2027</div>
<div style="font-size:24px;font-weight:700;margin-top:8px;line-height:1.6;color:#6a3a6e">本年もどうぞよろしくお願いいたします</div>{site('#9a6a9e')}''','#6a3a6e')
    return page(W,H,'linear-gradient(#bfe3f5 0%,#e9dcf3 55%,#ffd9e2 100%)',body)

def K4(fmt):
    W,H=SIZES[fmt]; r=random.Random(41); body=''
    # 障子 grid
    body+=f'<div style="position:absolute;inset:0;background-image:linear-gradient(90deg,rgba(150,110,70,.18) 3px,transparent 3px),linear-gradient(rgba(150,110,70,.18) 3px,transparent 3px);background-size:125px 125px"></div>'
    for _ in range(14):
        body+=paw(r.uniform(0,W-50),r.uniform(0,H-50),r.uniform(34,56),'#c62828',r.uniform(-40,40),r.uniform(.12,.22))
    body+=kcat(fmt,'midori','rgba(255,255,255,.9)')
    body+=stamp_at(fmt,1265,320,1070,470,100)
    body+=text(fmt,78,f'''<div style="font-family:{SERIF};font-size:30px;color:#c62828;letter-spacing:.5em;font-weight:700">感謝</div>
<div style="font-family:{SERIF};font-size:36px;font-weight:700;margin-top:10px;line-height:1.55;color:#3e2723">今年も拡散のご協力、<br>本当にありがとうございました</div>
<div style="font-size:22px;margin-top:12px;color:#6d4c41">来年もどうぞよろしくお願いいたします</div>{site('#8d6e63')}''','#3e2723')
    return page(W,H,'linear-gradient(#fbf6ea,#f1e6cf)',body)

D2=[('kimono_1_kinbyoubu',K1),('kimono_2_ume',K2),('kimono_3_hinode',K3),('kimono_4_orei',K4)]
async def main2():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for fmt in 'bp':
            W,H=SIZES[fmt]; pg=await b.new_page(viewport={'width':W,'height':H})
            for nm,fn in D2:
                await pg.set_content(fn(fmt)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'out2/{nm}_{"banner" if fmt=="b" else "post"}.png')
        await b.close()
asyncio.run(main2())
