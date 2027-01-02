# 使い方: python3 _tools/bousai/addrow.py <県slug> <市町村名> <避難所URL or -> <同行避難URL or ->
import re,sys,os
os.chdir(os.path.join(os.path.dirname(__file__),'..','..'))
slug,name,a,b=sys.argv[1:5]
f=f'bousai-{slug}.html';s=open(f,encoding='utf-8').read()
bt=[]
if a!='-': bt.append(f'<a class="lk" href="{a}" target="_blank" rel="noopener">🏫 避難所</a>')
if b!='-': bt.append(f'<a class="lk" href="{b}" target="_blank" rel="noopener">🐾 ペットの同行避難</a>')
li=f'<li><b>{name}</b><br>{" ".join(bt)}</li>'
if '🗺️ 市町村の避難所のページ' not in s:
    board=('<details class="pref bboard" style="--b1:#3f6fd1;--b2:#7fa3ee"><summary><img class="ab-cat" src="cat_icon.jpg" alt="ねねここ"><span class="ab-t"><span class="ab-m">🗺️ 市町村の避難所のページ</span><span class="cnt">0件</span><span class="ab-s">お住まいの市町村の避難所と、ペットとの同行避難の案内です</span></span></summary><div class="allin"><ul class="plain-list">\n</ul></div></details>\n')
    m=re.search(r'<details class="pref bboard" style="--b1:#d9771a.*?</details>\n?',s,re.S)
    s=s[:m.end()]+('' if s[m.end()-1]=='\n' else '\n')+board+s[m.end():]
i=s.find('🗺️ 市町村の避難所のページ'); j=s.find('</ul>',i)
if f'<li><b>{name}</b>' in s[i:j]: print('skip',name); sys.exit()
s=s[:j]+li+'\n'+s[j:]
n=s[i:s.find('</details>',i)].count('<li>')
s=re.sub(r'(🗺️ 市町村の避難所のページ</span><span class="cnt">)\d+件',rf'\g<1>{n}件',s,count=1)
open(f,'w',encoding='utf-8').write(s); print(slug,name,n)
with open('_tools/bousai/hinan_other.tsv','a',encoding='utf-8') as t: t.write(f'{slug}\t{name}\t{"" if a=="-" else a}\t{"" if b=="-" else b}\t\n')
