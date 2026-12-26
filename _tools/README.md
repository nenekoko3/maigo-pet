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
