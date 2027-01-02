# 道具（公開されません：_ で始まるフォルダは GitHub Pages に出ません）

## FM（stations.html）
- 元データは stations.html そのもの。
- 連絡先・X を足す:  `python3 _tools/fmtool.py set 北海道 エフエムわっぴー --contact mailto:fm@wappy761.jp`
  - X: `--x アカウント名`（@なし可）／番組だけのX＝局のXなし: `--xnone`（_tools/xnone.json に入る）
- フォームの選択肢を作る: `python3 _tools/fmtool.py opts` → _tools/radio_opts.json
  → フォームの artifact（c195e8cb-f52a-4949-bca9-54f12c28a090）に radio_opts.json として publish
- 2026/12/8 に作り直し。旧ラジオ一覧の選択肢（283件）と完全一致を確認済み。

## ほかのページへボード
- `python3 _tools/snavsync.py`：found-step1.html のボードを全ページにコピーし「いまここ」を付け直す

## 新聞（news.html）
- news_opts.json は手で直す（今は情報誌5件）。フォームに同じ名前で publish。

## 動物病院（spread-byoin.html）※2026/12/26 に追加
- くわしい載せ方は引き継ぎ書（12月26日版）の9章。わからないときはYumeちゃんに聞く。
- 病院を足す: `python3 _tools/add_byoin.py 追加.json spread-byoin.html 出力.html`
  - 追加.json は [{"pref","city","name","hp","ig","x","chips","text"}]。chips は p/x/h/i/g（なしなら g）。
  - 件数の数え直し・http の注意書きは自動。外すときは項目を消してから `[]` で実行すると数え直す。
- 確認リスト（動物病院チェック artifact 13e5b588-cbce-48d3-a884-8c23f00588b8）にサイトの一覧を反映:
  `python3 _tools/sync_site.py`（/home/claude/byoinchk/index.html を書きかえる。中身がなければ
  read_artifact で取り出して置いてから実行）→ publish_files で index.html を出し直す。
- 自治体のX・インスタ一覧: `python3 _tools/sync_jichi.py`（/home/claude/tools/jichi.json に出す）。
- 見本は artifact d67890b6-6dd3-41ad-9082-082dab128f1d（新しい病院は黄色＋🆕、直した病院は青＋✏️）。

## 季節のXバナー・アイコン（_tools/season）※2026/12/26 に追加
- 元のニャン: サイトの cat_icon.jpg（スクリプトは /home/claude/maigo-pet/cat_icon.jpg を読む）。
- 使い方: 作業フォルダ（例 /home/claude/newyear）に _tools/season/*.py をコピーし、その中で実行。
  1. `python3 cats.py` → cat_nenmatsu.png（帽子 紺×白）・cat_shogatsu.png（帽子 赤×金）
  2. `python3 kimono.py` → kcat_aka/kon/pink/midori.png（いつもの向きのニャンに着物＋座布団。足は着物で隠して座る）
  3. `mkdir -p out out2 out5 out6 out7` してから
     - `make.py` 年末・正月の基本6種（out/）　- `make2.py` 着物ニャンの場面4種（out2/）
     - `make5.py` 新年あいさつ（Yumeちゃんの文）（out5/）　- `make6.py` 年末あいさつ5種（out6/）
     - `icons.py` おそろいアイコン 800×800（out7/）
- バナー 1500×500、ポスト用 1200×675、アイコン 800×800。HTML を Playwright で撮る。フォントはローカル Noto CJK。
- 最後の行は「🐾 ねねここ」（make.py の site()）。
- クリスマス版（12/12）の道具は _tools/season/xmas/。
- 決まりごと・Yumeちゃんの好みは引き継ぎ書の7章・8章。

## ねねここ通信のネタ帳 ※2026/12/31 に追加
- サイトに自治体ならではのコメント（ニャンの一言 `.tnote` の文・「※」の注意書き）を入れて公開したら、同じ文をネタ帳にも足す（Yumeちゃんの希望：ネタの貯えがないと心配）。
- ネタ帳：ポスト帳 artifact 89d5f562-1800-4d1b-8f25-ad03acd6849f の db `data/users/<id>/tsushin_neta`（`{items:[{t,p,u,c}]}`）。`<id>` は db_whoami で取る。
- 足すときは `{t:文, p:"クロちゃんコメント・〇〇県", u:false, c:"area"}` を items の最後に。ダブりは足さない。読んでから ifVersion 付きで set。
- カテゴリー c：season（季節・天気）/ area（地域の案内）/ tips（探し方のコツ）/ prev（迷子対策）/ site（サイトの紹介）/ other（その他）。

## 県の病院リスト（_tools/plist）※2026/12/31 に追加
- build.py：`python3 build.py 県名:key:ファイル.txt`（1行 `市|病院名|HP`）。作業フォルダに _index.doc.json と /home/claude/byoinchk/index.html が要る。
- mk.py：「うちの子のかかりつけ」のページから作る `build(main, subs, pref, out, skip)`。
- vetlinks.txt：47都道府県の獣医師会の動物病院一覧URL。
- くわしくは引き継ぎ書（12/31合体版）の追補12・13章。

## 🗺️ 市町村の避難所のページ（bousai-<県>.html）
`python3 _tools/bousai/add_hinan_other.py 県名 ローマ字 市名 避難所URL 同行避難URL メモ`
（URLがなければ `-`）。ボードがなければ🏫ボードのすぐ下に作り、行を足して件数バッジを直し、_tools/bousai/hinan_other.tsv にも記録する。同じ市がもうあれば何もしない。
