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
