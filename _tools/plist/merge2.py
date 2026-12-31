import glob,re,unicodedata,json,sys
KW=re.compile(r'動物|どうぶつ|獣医|犬|猫|ペット|アニマル|ANIMAL|Animal|animal|PET|Pet|pet|ベタリナリー|ねこ|いぬ|小鳥|鳥|Vet|VET|CLINIC|CAMP|キャット|アビアン|わんこ|にゃん|ホスピタル')
BAD=re.compile(r'獣医師会|大動物|産業動物|繁殖|ファームリサーチ|管理棟|エクワイン|蹄')
def nz(x):return re.sub(r'[\s　・]','',unicodedata.normalize('NFKC',x)).replace('ケ','ヶ').replace('ガ','が').replace('ウッデイ','ウッディ')
def run(d,pref,out,order,excl=set()):
    rows=[];byname={}
    def add(c,n):
        n=re.sub(r'\s+',' ',unicodedata.normalize('NFKC',n).strip())
        if not KW.search(n) or BAD.search(n):return
        k=nz(n)
        if c==pref:
            if k in byname or k in excl:return
        else:
            for r in byname.get(k,[]):
                if r[0]==c:return
                if r[0]==pref: r[0]=c;return
        r=[c,n];byname.setdefault(k,[]).append(r);rows.append(r)
    for kind,f in order:
        if kind=='pipe':
            for l in open(f):
                if '|' in l:c,n=l.strip().split('|')[:2];add(c,n)
        elif kind=='dir':
            for g in sorted(glob.glob(d+'/*.txt')):
                c=g.split('/')[-1][:-4]
                if c in('kvma','main','other'):continue
                for n in open(g):
                    if n.strip():add(c,n)
        elif kind=='other':
            for n in open(f):
                if n.strip():add(pref,n)
    open(out,'w').write(''.join(f'{c}|{n}|\n' for c,n in rows));print(out,len(rows),sum(1 for r in rows if r[0]==pref))
