# 災害の備えトップ(guard-bousai.html)の県ボタン・地図に、市町村の数で色と🐾件数を付ける。何度実行してもよい。
import re,os,glob,html
os.chdir(os.path.join(os.path.dirname(__file__),'..','..'))
rows=[l.split('\t') for l in open('_tools/bousai/hinan.tsv',encoding='utf-8').read().splitlines() if l.strip()]
def cities(slug):
    s=open(f'bousai-{slug}.html',encoding='utf-8').read()
    pref=re.search(r'<title>災害への備え (\S+)｜',s).group(1)
    names=set()
    m=re.search(r'🗺️ 市町村の避難所のページ.*?</details>',s,re.S)
    if m: names|=set(re.findall(r'<li><b>([^<「]+)',m.group(0)))
    for r in rows:
        if r[0]==pref and r[1]=='city':
            t=re.split(r'[「（]',r[3])[0]
            names.add(re.sub(r'(市|区|町|村).*$',r'\1',t))
    return len({n.strip() for n in names})
def lv(n): return 0 if n==0 else 1 if n<=2 else 2 if n<=5 else 3 if n<=10 else 4
f='guard-bousai.html'; s=open(f,encoding='utf-8').read()
counts={}
for p in glob.glob('bousai-*.html'):
    slug=p[7:-5]; counts[slug]=cities(slug)
def fix(m):
    a=m.group(0); slug=m.group(2)
    a=re.sub(r' data-lv="\d"','',a); a=re.sub(r'<span class="pw">[^<]*</span>','',a)
    n=counts.get(slug,0)
    if n:
        a=a.replace(' href=',f' data-lv="{lv(n)}" href=',1)
        a=a.replace('</a>',f'<span class="pw">{n}</span></a>')
    return a
s=re.sub(r'<a ([^>]*?)href="bousai-([a-z]+)\.html"[^>]*>.*?</a>',fix,s)
css='<style id="mapcolor">.bmap a[data-lv]{color:#fff!important;text-shadow:none}.bmap a[data-lv="1"]{background:#85b7eb!important;color:#042c53!important}.bmap a[data-lv="2"]{background:#5a9be0!important}.bmap a[data-lv="3"]{background:#2f78c9!important}.bmap a[data-lv="4"]{background:#185fa5!important}.bmap .pw{display:inline-block;margin-left:.2em;font-size:.72em;font-weight:700;background:rgba(255,255,255,.9);color:#185fa5;border-radius:999px;padding:0 .35em;line-height:1.4;vertical-align:.1em}.bmap .jmap .pw{display:block;margin:.1em auto 0;width:max-content}.bmap .lvleg{display:flex;flex-wrap:wrap;align-items:center;gap:.35rem;font-size:.78rem;color:#555;margin:.4rem 0 .2rem}.bmap .lvleg i{display:inline-block;width:1.2rem;height:.7rem;border-radius:3px}</style>'
s=re.sub(r'<style id="mapcolor">.*?</style>','',s,flags=re.S)
s=s.replace('<div class="bmap">',css+'<div class="bmap">',1)
leg='<div class="lvleg" id="lvleg">市町村の避難所のページが載った県（数字は市町村の数）：少ない<i style="background:#85b7eb"></i><i style="background:#5a9be0"></i><i style="background:#2f78c9"></i><i style="background:#185fa5"></i>多い</div>'
s=re.sub(r'<div class="lvleg" id="lvleg">.*?</div>','',s,flags=re.S)
s=s.replace('<h2>🗾 都道府県から選ぶ</h2>','<h2>🗾 都道府県から選ぶ</h2>'+leg,1)
open(f,'w',encoding='utf-8').write(s)
print({k:v for k,v in sorted(counts.items()) if v})
