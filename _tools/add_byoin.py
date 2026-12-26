import re, sys, json
# usage: python3 add_byoin.py entries.json in.html out.html
E = json.load(open(sys.argv[1]))
s = open(sys.argv[2]).read()

def chip(on, cls, label, href=None):
    if on and href:
        return f'<a class="cp on {cls}" href="{href}" target="_blank" rel="noopener">{label}</a>'
    if on:
        return f'<span class="cp on {cls}">{label}</span>'
    return f'<span class="cp off">{label}</span>'

def item(e):
    c = e.get('chips', 'g')
    cps = ''.join([
        chip('p' in c, 'p', '🖼️ ポスター掲示'),
        chip('x' in c, 'x', '𝕏 迷子ポスト', e.get('sns')),
        chip('h' in c, 'h', '🏠 HPで迷子のお知らせ'),
        chip('i' in c, 'i', '📖 迷子・保護の案内'),
        chip('g' in c, 'g', '🏡 保護・譲渡活動'),
    ])
    hp = e.get('hp')
    lb1 = f'<a class="lb hp" href="{hp}" target="_blank" rel="noopener">🏠 公式</a>' if hp else '<span class="lb off">🏠 公式</span>'
    if e.get('ig'):
        lb2 = f'<a class="lb xx" href="{e["ig"]}" target="_blank" rel="noopener">📷 インスタ</a>'
    elif e.get('x'):
        lb2 = f'<a class="lb xx" href="{e["x"]}" target="_blank" rel="noopener">𝕏 X</a>'
    else:
        lb2 = '<span class="lb off">𝕏 X</span>'
    warn = ''
    if hp and hp.startswith('http://'):
        warn = '<span class="warn-n" style="display:block;color:#c92a2a;font-size:.78rem;font-weight:700;margin-top:.2rem">⚠️ 公式サイトは、開くと警告が出ます（古いhttpのしくみのためです）</span>'
    return (f'<div class="bd-item"><b>{e["city"]} {e["name"]}</b><div class="cps">{cps}</div>'
            f'<div class="lbs">{lb1}{lb2}</div>{warn}<details class="more"><summary>くわしく見る</summary>'
            f'<p>{e["text"]}</p><div class="chk">2026/12確認</div></details>\n</div>')

for e in E:
    key = f'<summary>{e["pref"]}<span class="cnt">'
    a = s.find(key)
    assert a >= 0, e['pref']
    nxt = s.find('<details class="pref"><summary>', a + 10)
    soon = s.find('<p class="soon-line">', a)
    end = min(x for x in (nxt, soon) if x > 0)
    close = s.rfind('</details>', a, end)
    s = s[:close] + item(e) + s[close:]

# recount
def recount(s):
    starts = [m.start() for m in re.finditer(r'<details class="pref"><summary>([^<]+)<span class="cnt">\d+件', s)]
    total = 0; prefs = 0
    out = s
    for m in reversed(list(re.finditer(r'(<details class="pref"><summary>[^<]+<span class="cnt">)(\d+)(件)', s))):
        a = m.end()
        nxt = s.find('<details class="pref"><summary>', a)
        soon = s.find('<p class="soon-line">', a)
        end = min(x for x in (nxt, soon) if x > 0)
        n = s.count('<div class="bd-item">', a, end)
        total += n; prefs += 1
        out = out[:m.start(2)] + str(n) + out[m.end(2):]
    out = re.sub(r'\d+都道府県・\d+件', f'{prefs}都道府県・{total}件', out, count=1)
    return out, prefs, total

s, p, t = recount(s)
open(sys.argv[3], 'w').write(s)
print(p, t)
