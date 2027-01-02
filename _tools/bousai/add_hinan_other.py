#!/usr/bin/env python3
"""県ページの「🗺️ 市町村の避難所のページ」ボードに市町村の行を足す（なければ🏫ボードのすぐ下に作る）。
使い方: python3 _tools/bousai/add_hinan_other.py 県名 ローマ字 市名 避難所URL 同行避難URL メモ
  URLがないときは "-" 。hinan_other.tsv にも記録する。同じ市がもうあれば何もしない。
"""
import re, sys, os
pref, key, city, u1, u2, memo = sys.argv[1:7]
u1 = "" if u1 == "-" else u1
u2 = "" if u2 == "-" else u2
root = os.path.join(os.path.dirname(__file__), "..", "..")
path = os.path.join(root, f"bousai-{key}.html")
tsv = os.path.join(os.path.dirname(__file__), "hinan_other.tsv")
h = open(path, encoding="utf-8").read()
MARK = '<span class="ab-m">🗺️ 市町村の避難所のページ</span>'
if MARK not in h:
    i = h.index('<span class="ab-m">🏫 ペットと避難できる避難所</span>')
    j = h.index('</details>', i) + len('</details>')
    board = ('<details class="pref bboard" style="--b1:#3f6fd1;--b2:#7fa3ee"><summary><img class="ab-cat" src="cat_icon.jpg" alt="ねねここ">'
             '<span class="ab-t">' + MARK + '<span class="cnt">0件</span><span class="ab-s">お住まいの市町村の避難所と、ペットとの同行避難の案内です</span></span>'
             '</summary><div class="allin"><ul class="plain-list">\n</ul></div></details>')
    h = h[:j] + board + h[j:]
s = h.index(MARK)
e = h.index('</details>', s)
seg = h[s:e]
if f'<li><b>{city}</b>' in seg:
    print("already", city); sys.exit(0)
btn = []
if u1: btn.append(f'<a class="lk" href="{u1}" target="_blank" rel="noopener">🏫 避難所</a>')
if u2: btn.append(f'<a class="lk" href="{u2}" target="_blank" rel="noopener">🐾 ペットの同行避難</a>')
li = f'<li><b>{city}</b><br>{" ".join(btn)}</li>\n'
seg = seg.replace('</ul>', li + '</ul>', 1)
n = seg.count('<li>')
seg = re.sub(r'<span class="cnt">\d+件</span>', f'<span class="cnt">{n}件</span>', seg, count=1)
h = h[:s] + seg + h[e:]
open(path, "w", encoding="utf-8").write(h)
new = not os.path.exists(tsv)
with open(tsv, "a", encoding="utf-8") as f:
    if new: f.write("県名\t市名\t避難所URL\t同行避難URL\tメモ\n")
    f.write(f"{pref}\t{city}\t{u1}\t{u2}\t{memo}\n")
print("ok", pref, city, n)
