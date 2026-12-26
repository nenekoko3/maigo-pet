import re,json
site=open('/home/claude/maigo-pet/spread-byoin.html').read()
L=[]
for m in re.finditer(r'<details class="pref"><summary>([^<]+)<span',site):
  st=m.start();d=0
  for mm in re.finditer(r'<details\b|</details>',site[st:]):
    d+=1 if mm.group(0)!='</details>' else -1
    if d==0: e=st+mm.start();break
  for n in re.findall(r'<div class="bd-item"><b>([^<]*)</b>',site[st:e]): L.append([m.group(1),n])
p='/home/claude/byoinchk/index.html';s=open(p).read()
line='const SITE='+json.dumps(L,ensure_ascii=False)+';'
if 'const SITE=' in s: s=re.sub(r'const SITE=\[.*?\];',lambda _:line,s,count=1)
else: s=s.replace('const MISS=',line+'\nconst MISS=',1)
open(p,'w').write(s);print(len(L))
