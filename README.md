## package.json
**Node.jsプロジェクトの「設定ファイル」かつ「依存関係の管理ファイル」**
## 📘 package.json の項目ごとの意味・解説

```json
"name": "frontend"

プロジェクトの名前。npm に公開する際の識別子になる。ディレクトリ名と一致させることが多い。

"version": "1.0.0"

プロジェクトのバージョン。Semantic Versioning（意味的バージョニング）に従い、メジャー.マイナー.パッチ の形式。例：1.0.0 は初期安定版を意味する。

"description": ""

プロジェクトの説明。npm 上での検索性や理解を高めるために記述するのが望ましい。空欄でも動作に支障はないが、公開時には記述推奨。

"main": "index.js"

モジュールのエントリポイント。他のプロジェクトから require() や import されたときに読み込まれるファイル。ライブラリとして使う場合に重要。

"scripts": {
  "test": "echo \"Error: no test specified\" && exit 1"
}

npm コマンドとして実行できるスクリプト群。npm test 実行時にこのコマンドが走る。現状はテスト未定義のエラーを表示して終了するだけ。実際の開発では start, build, lint などを追加する。

"keywords": []

npm 検索用のキーワード配列。空配列だが、関連タグを入れることで検索性が向上する。例：["react", "frontend", "spa"]

"author": ""

作者名。空欄だが、通常は開発者やチーム名を記述する。例："author": "俊貴 <shunki@example.com>"


"license": "ISC"

ライセンスの種類。ISC は MIT ライセンスに似た非常に緩やかなオープンソースライセンス。商用利用や再配布が容易。

