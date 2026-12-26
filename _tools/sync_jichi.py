import re,json,glob,os,html
os.chdir('/home/claude/maigo-pet')
L=[]
for f in sorted(glob.glob('*.html')):
  if re.search(r'_x|found|guard|spread|index|search|stations|news',f): continue
  s=open(f).read()
  m=re.search(r'<title>([^<]*?)(の|｜| )',s); 
  t=re.search(r'<h1[^>]*>([^<]*)',s)
  pref=re.search(r'(北海道|東京都|京都府|大阪府|.{2,3}県)',(t.group(1) if t else '')+(m.group(1) if m else ''))
  if not pref: continue
  pref=pref.group(1)
  for a in re.finditer(r'<a class="lbtn[^"]*" href="([^"]+)"[^>]*>([^<]*)</a>',s):
    h,tx=a.group(1),html.unescape(a.group(2))
    if 'x.com/search' in h: continue
    if re.search(r'x\.com|twitter\.com|instagram',h) or '🏘️' in tx:
      L.append([pref,tx,h])
u=[];seen=set()
for x in L:
  k=tuple(x)
  if k not in seen: seen.add(k);u.append(x)
print(len(u),u[:3])
json.dump(u,open('/home/claude/tools/jichi.json','w'),ensure_ascii=False)
