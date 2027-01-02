import re,html,sys,os
os.chdir('/home/claude/maigo-pet')
ORIG=open('/home/claude/bousai/guard-bousai.orig.html').read()
P=[("hokkaido","北海道","hk","北海道"),("aomori","青森県","th","東北"),("akita","秋田県","th","東北"),("iwate","岩手県","th","東北"),("yamagata","山形県","th","東北"),("miyagi","宮城県","th","東北"),("fukushima","福島県","th","東北"),
("gunma","群馬県","kt","関東"),("tochigi","栃木県","kt","関東"),("ibaraki","茨城県","kt","関東"),("saitama","埼玉県","kt","関東"),("tokyo","東京都","kt","関東"),("chiba","千葉県","kt","関東"),("kanagawa","神奈川県","kt","関東"),
("niigata","新潟県","cb","中部"),("toyama","富山県","cb","中部"),("ishikawa","石川県","cb","中部"),("fukui","福井県","cb","中部"),("nagano","長野県","cb","中部"),("yamanashi","山梨県","cb","中部"),("gifu","岐阜県","cb","中部"),("aichi","愛知県","cb","中部"),("shizuoka","静岡県","cb","中部"),
("hyogo","兵庫県","kk","近畿"),("kyoto","京都府","kk","近畿"),("shiga","滋賀県","kk","近畿"),("osaka","大阪府","kk","近畿"),("nara","奈良県","kk","近畿"),("mie","三重県","kk","近畿"),("wakayama","和歌山県","kk","近畿"),
("shimane","島根県","cg","中国"),("tottori","鳥取県","cg","中国"),("hiroshima","広島県","cg","中国"),("okayama","岡山県","cg","中国"),("yamaguchi","山口県","cg","中国"),
("ehime","愛媛県","sk","四国"),("kagawa","香川県","sk","四国"),("kochi","高知県","sk","四国"),("tokushima","徳島県","sk","四国"),
("fukuoka","福岡県","ky","九州"),("oita","大分県","ky","九州"),("saga","佐賀県","ky","九州"),("nagasaki","長崎県","ky","九州"),("kumamoto","熊本県","ky","九州"),("miyazaki","宮崎県","ky","九州"),("kagoshima","鹿児島県","ky","九州"),("okinawa","沖縄県","ok","沖縄")]
COL={"hk":"#7ec8e3","th":"#88cc88","kt":"#a8bfe8","cb":"#f5d78e","kk":"#f5a8c8","cg":"#c8a8e8","sk":"#f5c87a","ky":"#f59898","ok":"#7adcd0"}
short=lambda n: n if n=="北海道" else n[:-1]
VET={}
for l in open('/home/claude/bousai/vets.tsv').read().splitlines():
    p,n,u=l.split('\t'); VET.setdefault(p,[]).append((n,u))
TSV={r.split('\t')[0]:r.split('\t') for r in open('/home/claude/bousai/prefs.tsv').read().splitlines()}
# blocks from original
def items(title):
    b=re.search(r'<summary>'+re.escape(title)+(r'.*?</section>' if title.startswith('📘') else r'.*?</details>'),ORIG,re.S).group(0)
    return re.findall(r'<li>.*?</li>',b,re.S)
acc=items('📷 防災を発信しているアカウント'); act=items('🩺 獣医師会の災害時の活動'); gd=items('📘 国と都道府県の防災ガイド')
env=gd[0]; prefitems=gd[1:]
ASSIGN={'沖縄県':'沖縄VMAT','石川県':'能登半島','千葉県':'東葛','埼玉県':'越谷','神奈川県':('横浜市獣医師会','川崎市獣医師会'),'兵庫県':'神戸市獣医師会','熊本県':('熊本県獣医師会（インスタ）','熊本市獣医師会'),'福岡県':'福岡県獣医師会「','東京都':'東京都獣医師会「','大阪府':'大阪VMAT'}
def related(pn):
    k=ASSIGN.get(pn); 
    if not k: return []
    ks=k if isinstance(k,tuple) else (k,)
    return [i for i in acc+act if any(x in i for x in ks)]
def prefitem(pn):
    for i in prefitems:
        m=re.match(r'<li><b>(.*?)</b>',i)
        if m.group(1).startswith(pn) or m.group(1).startswith(pn[:-1]+'県') or (pn=='東京都' and m.group(1).startswith('東京都')) or (pn=='北海道' and m.group(1).startswith('北海道')) or m.group(1).startswith(pn[:2]): return i
    return None
def li(t,d,u):
    dd=f'<br>{d}' if d else ''
    return f'<li><b>{t}</b>{dd}<br><a class="lk" href="{html.escape(u,quote=True)}" target="_blank" rel="noopener">見る</a></li>'
# --- common chunks
head_end=ORIG.index('<main>')
HEAD=ORIG[:head_end]; TAIL=ORIG[ORIG.index('</main>'):]
BACK=re.search(r'<div class="back-board">.*?</div></div>',ORIG,re.S).group(0)
mapcss=open('/home/claude/bousai/mapcss.css').read()
def scope(css):
    out=[]
    for r in re.findall(r'(@media[^{]*\{(?:[^{}]*\{[^{}]*\})*\s*\}|[^{}@]+\{[^{}]*\})',css):
        r=r.strip()
        if r.startswith('/*'): r=re.sub(r'/\*.*?\*/','',r).strip()
        if r.startswith('@media'):
            inner=re.search(r'\{(.*)\}',r,re.S).group(1)
            out.append(r.split('{')[0]+'{'+scope(inner)+'}')
        else:
            sel,body=r.split('{',1)
            if re.search(r'map-hero|map-message|pl-nav|pl-grid|pl-btn\b',sel): continue
            sel=','.join('.bmap '+s.strip() for s in sel.split(','))
            out.append(sel+'{'+body)
    return '\n'.join(out)
MAPCSS='<style>.bmap{--font:inherit;--hk:#7ec8e3;--th:#88cc88;--kt:#a8bfe8;--cb:#f5d78e;--kk:#f5a8c8;--cg:#c8a8e8;--sk:#f5c87a;--ky:#f59898;--ok:#7adcd0;--radius:12px;--cs:50px}\n'+scope(mapcss)+'\n.bmap .pref-list{display:block}.bmap h2{-webkit-text-stroke:0}</style>'
def mapblock():
    rows=[];regs={}
    order=["北海道","東北","関東","中部","近畿","中国","四国","九州","沖縄"]
    for s,n,c,r in P: regs.setdefault(r,[]).append((s,n,c))
    for r in order:
        btns=''.join(f'<a href="bousai-{s}.html" style="background:{COL[c]}">{short(n)}</a>' for s,n,c in regs[r])
        rows.append(f'<div class="pl-row"><div class="pl-reg">{r}</div><div class="pl-btns">{btns}</div></div>')
    cells=''.join(f'<a class="b {c} f-{s}{" sm" if s=="kanagawa" else " xs" if s in ("wakayama","kagoshima") else ""}" href="bousai-{s}.html">{short(n)}</a>' for s,n,c,r in P)
    leg=''.join(f'<div class="leg"><div class="leg-dot" style="background:{COL[c]}"></div>{r}</div>' for r,c in [("北海道","hk"),("東北","th"),("関東","kt"),("中部","cb"),("近畿","kk"),("中国","cg"),("四国","sk"),("九州","ky"),("沖縄","ok")])
    return (MAPCSS+'<div class="bmap"><div class="pref-list"><h2>🗾 都道府県から選ぶ</h2>'+''.join(rows)+'</div>'
      '<p class="map-hint">👈 左にスライドすると、西日本も見られます</p><div class="map-wrap"><div class="jmap">'+cells+'</div><div class="legend">'+leg+'</div></div></div>'
      "<script>(function(){var w=document.querySelector('.bmap .map-wrap');if(w&&w.scrollWidth>w.clientWidth){w.scrollLeft=w.scrollWidth}})();</script>")
PREFCSS=re.search(r'<style>\.pref\{.*?</style>',ORIG,re.S).group(0)
BOARDCSS="""<style>.bboard{margin:.9rem -.5rem!important;border:0!important;background:transparent!important;box-shadow:none!important}
.bboard>summary{display:flex;align-items:center;gap:.8rem;background:linear-gradient(135deg,var(--b1),var(--b2));color:#fff;border-radius:16px;padding:1.2rem 3.8rem 1.2rem 1rem;min-height:6.6rem;box-shadow:0 4px 12px rgba(0,0,0,.18)}
.bboard>summary .ab-cat{width:64px;height:64px;border-radius:50%;background:#fff;flex-shrink:0;object-fit:cover;border:3px solid #fff}
.bboard>summary .ab-t{display:flex;flex-direction:column;gap:.2rem;min-width:0}
.bboard>summary .ab-m{font-size:1.15rem;line-height:1.4}
.bboard>summary .cnt{margin:0!important;width:fit-content;background:#fff!important;color:var(--b1)!important}
.bboard>summary .ab-s{font-size:.84rem;font-weight:500;opacity:.92;line-height:1.5}
.bboard>summary::after{background:#ffd54f!important;color:#5b4300!important;width:2.4rem!important;height:2.4rem!important;font-size:1.35rem!important;font-weight:800}
.bboard[open]>summary{border-radius:16px 16px 0 0}
.bboard>.allin{background:#fff;border-radius:0 0 16px 16px;padding:.7rem .7rem .4rem;box-shadow:0 4px 12px rgba(0,0,0,.08)}
.bboard .plain-list{list-style:none;margin:0;padding:0}
.bboard .plain-list>li{background:#fafbff;border:1.5px solid #e3e6f0;border-left:6px solid var(--b1);border-radius:12px;padding:.75rem .85rem;margin:0 0 .6rem;line-height:1.65}
.bboard .plain-list>li>b{display:block;font-size:1rem;color:var(--b1);margin-bottom:.15rem}
.bboard .nomsg{margin:.2rem .2rem .6rem;font-size:.9rem}</style>"""
THEMES={'ken':('#7456d1','#a78cf0'),'city':('#2b9460','#5cc48c'),'vet':('#1a7ea6','#45b3c2'),'acc':('#d23f7a','#f28bb1'),'act':('#1a7ea6','#45b3c2'),'env':('#3f8a43','#72bd74')}
def fold(title,lis,open_=False,extra='',theme='vet',sub=''):
    b1,b2=THEMES[theme]
    cnt=f'<span class="cnt">{len(lis)}件</span>' if lis else ''
    subh=f'<span class="ab-s">{sub}</span>' if sub else ''
    o=' open' if open_ else ''
    ex=extra.replace('<p style="margin:.3rem 0 .5rem;font-size:.9rem">','<p class="nomsg">')
    ul=('<ul class="plain-list">\n'+'\n'.join(lis)+'\n</ul>') if lis else ''
    return (f'<details class="pref bboard" style="--b1:{b1};--b2:{b2}"{o}><summary><img class="ab-cat" src="cat_icon.jpg" alt="ねねここ">'
      f'<span class="ab-t"><span class="ab-m">{title}</span>{cnt}{subh}</span></summary><div class="allin">{ex}{ul}</div></details>')
# --- top page
top=(HEAD+'<main>\n'+PREFCSS+BOARDCSS+'\n<section class="sec" id="bousai"><h2>🌀 災害への備え</h2><div class="sb"><p style="margin:.2rem 0">地震や台風などの災害のときは、迷子がぐっと増えます。ペットとの防災について発信している自治体や獣医師会の情報をまとめました。お住まいの都道府県を選ぶと、県や市町村のペット防災ページ、獣医師会のページをご覧いただけます。</p>\n'
  +mapblock()+'\n<h3 style="margin:1.4rem 0 .2rem;font-size:1rem">🌏 全国の情報</h3>\n'
  +fold('📷 防災を発信しているアカウント',acc,theme='acc',sub='ペットの防災を発信している獣医師会のインスタです')+'\n'+fold('🩺 獣医師会の災害時の活動',act,theme='act',sub='災害のときの動物救護（VMAT など）の取り組みです')+'\n'+fold('📘 国の防災ガイド',[env],theme='env',sub='環境省の、飼い主さん向けのガイドラインです')+'\n</div></section>\n'+BACK+'\n'+TAIL)
open('guard-bousai.html','w').write(top)
# --- pref pages
for s,n,c,r in P:
    pi=prefitem(n) if n!='島根県' else next(i for i in prefitems if '島根' in i)
    if pi is None:
        t=TSV.get(n)
        pi=li(t[2],t[3] if len(t)>3 else '',t[1]) if t and t[1]!='NONE' and n!='岡山県' else None
    kenl=[pi] if pi else []
    kenmsg='' if kenl else '<p style="margin:.3rem 0 .5rem;font-size:.9rem">県のペット防災のページは、見つけしだい追加します。</p>'
    vets=[li(vn+'（ホームページ）','',vu) for vn,vu in VET.get(n,[])]+related(n)
    city='<p style="margin:.3rem 0 .5rem;font-size:.9rem">市町村の取り組みは、見つけしだい追加します。</p>'
    body=(f'<section class="sec" id="bousai"><h2>🌀 災害への備え｜{n}</h2><div class="sb"><p style="margin:.2rem 0">{n}のペットの防災について、県や市町村、獣医師会のページをまとめました。</p>\n'
      +fold(f'🏛️ {"都" if n=="東京都" else "道" if n=="北海道" else "府" if n in("京都府","大阪府") else "県"}のペット防災ページ',kenl,False,kenmsg,'ken',f'{n}のペットとの防災のページです')+'\n'
      +fold('🏘️ 市町村の取り組み',[],False,city,'city','市町村ならではの取り組みです')+'\n'
      +fold('🩺 獣医師会',vets,False,'','vet','獣医師会のホームページや、災害時の活動です')+'\n'
      +'<p style="margin:1.2rem 0 .2rem;text-align:center"><a class="lk" href="guard-bousai.html">🗾 ほかの都道府県を選ぶ</a></p>\n</div></section>\n')
    h=HEAD.replace('<title>災害への備え｜','<title>災害への備え '+n+'｜')
    open(f'bousai-{s}.html','w').write(h+'<main>\n'+PREFCSS+BOARDCSS+'\n'+body+BACK+'\n'+TAIL)
print('ok')
