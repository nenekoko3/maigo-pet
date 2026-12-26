import base64, asyncio, math
from playwright.async_api import async_playwright
def b64(f): return "data:image/png;base64,"+base64.b64encode(open(f,'rb').read()).decode()
def umeS(x,y,r,c):
    return ''.join(f'<circle cx="{x+r*0.55*math.cos(math.radians(a-90)):.1f}" cy="{y+r*0.55*math.sin(math.radians(a-90)):.1f}" r="{r*0.45:.1f}" fill="{c}"/>' for a in range(0,360,72))+f'<circle cx="{x}" cy="{y}" r="{r*0.22:.1f}" fill="#f6c945"/>'
def kimono_svg(base,dark,pat,obi,obi2,collar='#fff',cushion='#c62828'):
    pats=''.join(umeS(x,y,9,pat) for x,y in [(185,370),(282,372),(160,470),(300,472),(232,480),(196,455),(268,452),(140,495),(312,495)])
    return f'''<svg viewBox="0 0 512 560" width="512" height="560" style="position:absolute;left:0;top:0">
<defs><clipPath id="k"><path d="M172 336 Q140 410 126 504 Q230 514 324 504 Q314 410 252 336 Z"/></clipPath></defs>
<!-- cushion behind -->
<g id="cush"><path d="M118 500 Q120 478 150 476 L352 476 Q382 478 384 500 Z" fill="{dark}" opacity=".0"/><rect x="112" y="478" width="278" height="40" rx="20" fill="{cushion}" style="filter:brightness(.8)"/><rect x="106" y="482" width="290" height="20" rx="10" fill="rgba(255,255,255,.18)"/><circle cx="251" cy="512" r="5" fill="#f6c945"/>
<g fill="#f6c945"><circle cx="108" cy="486" r="8"/><circle cx="394" cy="486" r="8"/><circle cx="108" cy="540" r="8"/><circle cx="394" cy="540" r="8"/></g></g>
</svg>
<img src="CAT" style="position:absolute;left:0;top:0;width:512px">
<svg viewBox="0 0 512 560" width="512" height="560" style="position:absolute;left:0;top:0">
<!-- sleeves -->
<path d="M172 346 Q132 376 124 440 Q122 486 150 496 L172 496 Z" fill="{base}" stroke="{dark}" stroke-width="3"/>
<path d="M252 346 Q304 376 312 440 Q314 486 290 496 L270 496 Z" fill="{base}" stroke="{dark}" stroke-width="3"/>
<path d="M172 336 Q140 410 126 504 Q230 514 324 504 Q314 410 252 336 Z" fill="{base}" stroke="{dark}" stroke-width="3"/>
<g clip-path="url(#k)">{pats}
<!-- overlapping front panel line -->
<path d="M246 336 L196 412 L182 512" fill="none" stroke="{dark}" stroke-width="3"/>
</g>
<!-- collar (半衿 + 衿) -->
<path d="M178 334 L214 392 L250 334" fill="none" stroke="{dark}" stroke-width="15" stroke-linejoin="round"/>
<path d="M180 332 L214 386 L248 332" fill="none" stroke="{collar}" stroke-width="9" stroke-linejoin="round"/>
<!-- obi --><path d="M160 394 Q232 404 304 394" fill="none" stroke="{pat}" stroke-width="5"/>
<path d="M156 398 Q232 410 308 398 L311 432 Q232 444 152 432 Z" fill="{obi}" stroke="{dark}" stroke-width="2.5"/>
<path d="M155 414 Q232 426 309 414" fill="none" stroke="{obi2}" stroke-width="4"/>
<circle cx="232" cy="420" r="6" fill="{obi2}"/>
<g><rect x="100" y="494" width="302" height="54" rx="26" fill="{cushion}"/><rect x="100" y="494" width="302" height="16" rx="8" fill="rgba(255,255,255,.2)"/>
<circle cx="251" cy="520" r="5" fill="#f6c945"/>
<g fill="#f6c945"><circle cx="102" cy="498" r="8"/><circle cx="400" cy="498" r="8"/><circle cx="102" cy="544" r="8"/><circle cx="400" cy="544" r="8"/></g></g>
</svg>'''
V={
 'aka':  dict(base='#d32f2f',dark='#7f1414',pat='#ffd6de',obi='#f6c945',obi2='#c62828',cushion='#7b1fa2'),
 'kon':  dict(base='#283c78',dark='#121d42',pat='#ffffff',obi='#e57373',obi2='#f6c945',cushion='#c62828'),
 'pink': dict(base='#f48fb1',dark='#a8456b',pat='#ffffff',obi='#7e57c2',obi2='#f6c945',cushion='#2e7d32'),
 'midori':dict(base='#3f8f5a',dark='#1e4d2e',pat='#fff3c4',obi='#f6c945',obi2='#c62828',cushion='#8d2f2f'),
}
CATS={'aka':'cat_shogatsu.png','kon':'cat_shogatsu.png','pink':'cat_shogatsu.png','midori':'cat_nenmatsu.png'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':512,'height':560})
        for k,v in V.items():
            html='<style>*{margin:0}body{background:transparent;width:512px;height:560px;position:relative}</style>'+kimono_svg(**v).replace('CAT',b64(CATS[k]))
            await pg.set_content(html); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'kcat_{k}.png',omit_background=True)
        await b.close()
asyncio.run(main())
