#!/usr/bin/env python3
"""FM tool for stations.html (source of truth = stations.html itself).
  python3 _tools/fmtool.py opts            -> writes _tools/radio_opts.json (form choices)
  python3 _tools/fmtool.py set PREF NAME [--contact URL] [--x HANDLE_OR_URL] [--xnone]
Run from the repo root."""
import re,sys,json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=os.path.join(ROOT,'stations.html');XN=os.path.join(ROOT,'_tools','xnone.json')
def load(): return open(P,encoding='utf-8').read()
KT=os.path.join(ROOT,'_tools','kuro_tried.json')
def kuro(): return set(tuple(x) for x in json.load(open(KT))) if os.path.exists(KT) else set()
NE=os.path.join(ROOT,'_tools','noemail.json')
def noemail(): return set(tuple(x) for x in json.load(open(NE))) if os.path.exists(NE) else set()
SK=os.path.join(ROOT,'_tools','skip.json')
def skip(): return set(tuple(x) for x in json.load(open(SK))) if os.path.exists(SK) else set()
def xnone(): return set(tuple(x) for x in json.load(open(XN))) if os.path.exists(XN) else set()
def stations(s):
    for m in re.finditer(r'<details class="pref"><summary>(.*?)<span',s):
        pref=m.group(1); end=s.find('</details>',m.end()); body=s[m.end():end]
        k=body.find('<p class="sub">📻');
        if k<0: continue
        k2=body.find('<p class="sub">',k+5); sec=body[k:k2 if k2>0 else len(body)]
        for st in re.split(r'<div class="st[ "]',sec)[1:]:
            nm=re.search(r'<div class="nm">(?:<span class="fq">[^<]*</span>)?([^<]*)',st).group(1).strip()
            co=re.search(r'<span class="co">([^<]*)',st); ar=re.search(r'<span class="ar">📍 ([^<]*)',st)
            yield pref,nm,(co.group(1) if co else ''),(ar.group(1) if ar else ''),st
def opts():
    s=load();X=xnone();K=kuro();S=skip();NEm=noemail();out=[]
    for pref,nm,co,ar,st in stations(s):
        if not ar: continue
        f=[]
        if '🏠 公式' not in st and '⚠️ 公式' not in st: f.append('🏠まだ')
        if '<span>✉️ ー</span>' in st and (pref,nm) not in NEm: f.append('✉️まだ')
        if '<span>𝕏 ー</span>' in st and (pref,nm) not in X: f.append('𝕏まだ')
        if not f or (pref,nm) in S: continue
        if (pref,nm) in K and '✉️まだ' in f: f.append('🔍クロ調査済')
        fq=re.search(r'<span class="fq">([\d.]+)MHz</span>',st)
        out.append(['%s｜%s%s（%s） %s'%(pref,(fq.group(1)+' ') if fq else '',nm,ar,' '.join(f)),co or nm])
    json.dump(out,open(os.path.join(ROOT,'_tools','radio_opts.json'),'w',encoding='utf-8'),ensure_ascii=False)
    return out
def setst(pref,name,contact=None,x=None,xn=False):
    s=load()
    for p,nm,co,ar,st in stations(s):
        if p==pref and nm==name:
            new=st
            if contact:
                if contact.startswith('http://'):
                    new=new.replace('<span>✉️ ー</span>','<a class="warn" href="%s" target="_blank" rel="noopener">⚠️ 問合せ</a>'%contact,1)
                    if '<div class="wn">' not in new:
                        b=new.find('<div class="btns">');e=new.find('</div>',b)+6
                        new=new[:e]+'<div class="wn">※公式サイトは古い仕組みのページなので、開くときにブラウザの注意の画面が出ることがあります。「サイトへ移動」を押せば見られます</div>'+new[e:]
                else:
                    new=new.replace('<span>✉️ ー</span>','<a href="%s" target="_blank" rel="noopener">✉️ 問合せ</a>'%contact,1)
            if x:
                u=x if x.startswith('http') else 'https://x.com/'+x.lstrip('@')
                new=new.replace('<span>𝕏 ー</span>','<a href="%s" target="_blank" rel="noopener">𝕏 X</a>'%u,1)
            assert new!=st or xn,'nothing changed (already set?)'
            s=s.replace(st,new,1); open(P,'w',encoding='utf-8').write(s)
            if xn:
                X=xnone();X.add((pref,name));json.dump(sorted(X),open(XN,'w'),ensure_ascii=False,indent=0)
            print('ok',pref,name);return
    sys.exit('not found: %s %s'%(pref,name))
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='opts': print(len(opts()))
    elif a[0]=='set':
        kw={};i=3
        while i<len(a):
            if a[i]=='--contact': kw['contact']=a[i+1];i+=2
            elif a[i]=='--x': kw['x']=a[i+1];i+=2
            elif a[i]=='--xnone': kw['xn']=True;i+=1
        setst(a[1],a[2],**kw)
