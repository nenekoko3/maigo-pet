# copy the snav block from found-step1.html to every page, re-marking the current page
import re,glob,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src=open('found-step1.html').read()
blk=re.search(r'<!--snav-->.*?<!--/snav-->',src,re.S).group(0)
blk=blk.replace(' here-c','').replace(' class="here"','')
idx=open('index.html').read()
PREF=set(re.findall(r'([a-z]+):"',re.search(r'const names=\{(.*?)\};',idx,re.S).group(1)))
def cur(f):
    b=f[:-5]
    if b.startswith('search-') or b in('taikendan','yaken','pro'): return 'search.html'
    for k in('spread','guard','tips','found'):
        if b.startswith(k+'-'): return k+'.html'
    if b.endswith('_x'): return 'index_x.html'
    if b in PREF or b.startswith('template_pref'): return 'index.html'
    return f
n=0
for f in sorted(glob.glob('*.html')):
    s=open(f).read()
    if '<!--snav-->' not in s: continue
    c=cur(f);h=blk
    h=h.replace('<a style="--c:','<a STY="--c:')  # small buttons
    h=re.sub(r'<a STY="(--c:[^"]+)" href="%s">'%re.escape(c),r'<a class="here" style="\1" href="%s">'%c,h)
    h=h.replace('<a STY="','<a style="')
    h=re.sub(r'<div class="snav-c" (style="--c:[^"]+")><a href="%s">'%re.escape(c),r'<div class="snav-c here-c" \1><a href="%s">'%c,h)
    h=h.replace('<a href="%s">'%f,'<a class="here" href="%s">'%f) if f!=c else h
    s=re.sub(r'<!--snav-->.*?<!--/snav-->',lambda m:h,s,flags=re.S)
    open(f,'w').write(s);n+=1
print(n)
