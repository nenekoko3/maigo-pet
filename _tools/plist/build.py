import json,re,sys
s=open('/home/claude/byoinchk/index.html').read()
i=s.index('const SITE=');j=s.index(';',i);SITE=json.loads(s[i+11:j])
nz=lambda x:re.sub(r'[\s　・]','',x)
idx=json.load(open('_index.doc.json'))
for arg in sys.argv[1:]:
    pref,k,f=arg.split(':')
    sp=[n for p,n in SITE if p==pref]
    items=[];seen=set()
    for l in open(f).read().strip().split('\n'):
        c,n,u=(l.split('|')+['',''])[:3]
        if (c,n) in seen: continue
        seen.add((c,n))
        st='site' if any(nz(x).endswith(nz(n)) and c in x for x in sp) else ''
        items.append({"c":c,"n":n,"s":st,"u":u})
    print(pref,len(items),[x['n'] for x in items if x['s']],'| SITE',sp)
    json.dump({"items":items},open(k+'.doc.json','w'),ensure_ascii=False)
    if not any(o['k']==k for o in idx['prefs']): idx['prefs'].append({"p":pref,"k":k})
json.dump(idx,open('_index.doc.json','w'),ensure_ascii=False)
