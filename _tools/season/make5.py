src=open('make2.py').read().replace('asyncio.run(main2())','')
exec(src)
_text=text
COL={}
def text(fmt,top,inner,col):
    c=COL
    msg=f'''<div style="font-family:{SERIF};font-size:{38 if fmt=='b' else 34}px;font-weight:700;color:{c['t']};letter-spacing:.02em;white-space:nowrap">明けましておめでとうございます</div>
<div style="font-size:{23 if fmt=='b' else 21}px;font-weight:700;margin-top:14px;line-height:1.75;color:{c['b']}">いつも拡散のご協力をありがとうございます<br>皆さまの温かいお気持ちが届いて、<br>迷子ちゃん達が早くおうちに帰れますように<br>今年もどうぞよろしくお願い致します</div>{site(c['s'])}'''
    return _text(fmt,108,msg,c['b'])
SC=[('nenga_1_kinbyoubu',K1,dict(t='#b71c1c',b='#5d3a12',s='#8a6420')),
    ('nenga_2_ume',K2,dict(t='#1a2a5e',b='#2d3d70',s='#7986a8')),
    ('nenga_3_hinode',K3,dict(t='#d81b60',b='#5e3462',s='#9a6a9e'))]
async def main5():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for fmt in 'bp':
            W,H=SIZES[fmt]; pg=await b.new_page(viewport={'width':W,'height':H})
            for nm,fn,c in SC:
                COL.clear(); COL.update(c)
                await pg.set_content(fn(fmt)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'out5/{nm}_{"banner" if fmt=="b" else "post"}.png')
        await b.close()
asyncio.run(main5())
