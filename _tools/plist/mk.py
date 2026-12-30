import re,sys,unicodedata
def city(c):
    c=unicodedata.normalize('NFKC',c).replace('栃木県','')
    m=re.match(r'^(.*?郡)?(.+?[市町村])',c)
    if c in('その他の地域','獣医師会'):return None
    return m.group(2) if m else c
def build(main,subs,pref,out,skip=()):
    rows=[];seen=set()
    def add(c,n):
        n=unicodedata.normalize('NFKC',n).strip()
        if n in skip:return
        k=n.replace(' ','').replace('&','＆')
        if k in seen:return
        seen.add(k);rows.append((c or pref,n))
    for l in main.strip().splitlines():
        if '|' not in l:continue
        c,n=l.split('|',1);c2=city(c.strip())
        if c.strip() in subs:continue
        add(c2,n)
    for c,names in subs.items():
        for n in names.strip().splitlines():
            if n.strip():add(c,n)
    open(out,'w').write(''.join(f'{c}|{n}|\n' for c,n in rows));print(out,len(rows))
