src=open('make.py').read().replace('asyncio.run(main())','')
exec(src)
S=800
CK={k:b64(f'kcat_{k}.png') for k in ['aka','kon','pink']}
CNc=b64('cat_nenmatsu.png')
def icat(src,ratio,halo=None,scale=.86,dy=30):
    h=S*scale; w=h*ratio; x=(S-w)/2; y=S-h+dy
    hb=f'<div style="position:absolute;left:{S/2-300}px;top:{S/2-260}px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,{halo} 0%,{halo} 45%,rgba(255,255,255,0) 70%)"></div>' if halo else ''
    return hb+f'<img src="{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px">'
def pg_(bg,body): return page(S,S,bg,body)
def nen(c): return icat(CNc,1.0,c,scale=.86,dy=40)
def kim(k,c): return icat(CK[k],512/560,c,scale=.80,dy=-12)
r=random.Random(7)
I={}
# 年末
b=''.join(paw(r.uniform(0,S-60),r.uniform(0,S-60),r.uniform(50,90),r.choice(['#e8c9a0','#f0b8b0','#d9c3a5']),r.uniform(-40,40),r.uniform(.4,.65)) for _ in range(16))
I['orei_1_nikukyu']=pg_('linear-gradient(#fffaf0,#fbefd9)',b+nen('rgba(255,255,255,.9)'))
I['orei_2_yozora']=pg_('radial-gradient(ellipse at 70% 15%,#2b3f8f,#16205a 60%,#0b1238)',dots(S,S,110,1,'#fff',4)+'<div style="position:absolute;left:600px;top:70px;width:90px;height:90px;border-radius:50%;box-shadow:-20px 12px 0 0 #fff3c4;transform:rotate(-20deg)"></div>'+nen('rgba(255,248,225,.9)'))
hs=''
x=-20; rr=random.Random(5)
while x<S:
    w=rr.randint(80,140); h=rr.randint(70,130)
    hs+=f'<div style="position:absolute;left:{x}px;top:{S-h}px;width:{w}px;height:{h}px;background:#3a2346"></div><div style="position:absolute;left:{x-8}px;top:{S-h-w*0.38}px;border-left:{w/2+8}px solid transparent;border-right:{w/2+8}px solid transparent;border-bottom:{w*0.4}px solid #3a2346"></div><div style="position:absolute;left:{x+14}px;top:{S-h+20}px;width:18px;height:20px;background:#ffd36e;box-shadow:0 0 12px 3px rgba(255,200,90,.6)"></div>'
    x+=w+rr.randint(6,30)
I['orei_3_yuugure']=pg_('linear-gradient(#5b3a8a,#b5577a 45%,#f08a5d 78%,#f7b267)',dots(S,S*0.4,30,6)+hs+nen('rgba(255,240,215,.9)'))
I['orei_4_yuki']=pg_('linear-gradient(#cfe3f5,#eaf3fb 70%)',dots(S,S,90,51,'#fff',7,(.6,1))+f'<div style="position:absolute;left:-100px;right:-100px;bottom:-200px;height:330px;background:#fff;border-radius:50%"></div>'+nen('rgba(255,255,255,.95)'))
gold=''.join(f'<div style="position:absolute;left:{rr.uniform(0,S):.0f}px;top:{rr.uniform(0,S):.0f}px;width:{(s:=rr.uniform(4,9)):.0f}px;height:{s:.0f}px;background:#e9c46a;opacity:{rr.uniform(.3,.8):.2f};transform:rotate(45deg)"></div>' for _ in range(50))
I['orei_5_enji']=pg_('linear-gradient(135deg,#6d0f1c,#8e1b2a 55%,#a3283a)',gold+nen('rgba(255,245,225,.92)'))
# 新年
I['nenga_1_kinbyoubu']=pg_('linear-gradient(135deg,#f3d98a,#e8c260 40%,#f7e3a3 60%,#dcb24f)',''.join(f'<div style="position:absolute;left:{i*S/4}px;top:0;width:2px;height:{S}px;background:rgba(150,110,30,.25)"></div>' for i in range(1,4))+dots(S,S,60,21,'#fff8d0',5,(.4,.9))+kim('aka','rgba(255,255,255,.6)'))
ub=ume(40,40,90,'#f06292')+ume(660,60,70,'#f06292')+ume(90,520,60,'#f8bbd0')+ume(680,520,64,'#f06292')
I['nenga_2_ume']=pg_('linear-gradient(#fffdf8,#f6efe2)',ub+f'<div style="position:absolute;left:{S/2-280}px;top:{S/2-250}px;width:560px;height:560px;border-radius:50%;background:#e53935;opacity:.9"></div>'+kim('kon',None))
cl=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:30px;background:#fff;opacity:.8;border-radius:16px"></div>' for x,y,w in [(30,110,240),(540,80,230),(560,600,200),(20,620,200)])
I['nenga_3_hinode']=pg_('linear-gradient(#bfe3f5,#e9dcf3 55%,#ffd9e2)',cl+kim('pink','rgba(255,255,255,.85)'))
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':S,'height':S})
        for k,h in I.items():
            await pg.set_content(h); await pg.wait_for_timeout(200); await pg.screenshot(path=f'out7/icon_{k}.png')
        await b.close()
asyncio.run(m())
