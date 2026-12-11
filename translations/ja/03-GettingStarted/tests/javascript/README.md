# JavaScriptとTypeScriptのプロトコルチェック

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 学習内容

この任意の中級者向けリファレンスは、
[テストとデバッグ](../../08-testing/README.md).
これはこのレッスンの45～90分という所要時間の見積もりに含まれており、セットアップ時間は含みません。
サンプルテストを実行し、サーバーが正しく応答するかを確認します
実際のMCPクライアントを使って確認します。

## 前提条件

次のレッスンを完了してください: [TypeScriptで最初のサーバーを作成する](../../01-first-server/solution/typescript/README.md).
ツール、リソース、プロンプトについて復習するには、
[基本概念](../../../01-CoreConcepts/README.md).
Node.js 26.14.0 LTSとnpmを使用します。以下のコマンドではBashを使用します (Windowsでは
Git Bash) リポジトリのルートから実行してください。作業を始める前に [モジュール02](../../../02-Security/README.md)
を読んでください。テストに実際の認証情報は必要ありません。

## チェックの仕組み

各サンプルには独自の依存関係があります。共通ランナーはSDK 2.4.0を
別途インストールするのではなく、first-serverサンプルからインポートします。Node
アダプターは2.1.2です。MCP Apps拡張機能を使用するサンプルでは2.0.4に固定されています。

## ステップ1: インストールとビルド

ビルドする前に、各ロックファイルに記載された正確なパッケージをインストールします。親の
[MCP Apps](../../15-mcp-apps/README.md) ランチャーもビルドする `my-app` ため、両方の
パッケージを先にインストールする必要があります。Bashで次のブロックを実行してください:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## ステップ2: 各サンプルを個別にテストする

リポジトリのルートから、各サンプル独自のテストを実行します:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## ステップ3: サーバーをまとめてテストする

リポジトリのルートから、共通のプロトコルテストスイートを一度実行します:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Nodeの最終テスト結果で失敗がゼロであることを確認してください。ランナーが
SDKパッケージが見つからないと報告した場合や `build/index.js`、エラーに記載されているサンプルを確認してください。ステップ1の両方のループを最後まで実行してから、ステップ3を再実行します。
ステップ3を再実行します。

ランナーは、標準入力と標準出力を使用する9つのサーバーを起動します (stdio),
3つのHTTPターゲットと、MCP Apps用のテストホストです。そのクライアントは
`2026-07-28` 古いバージョンにフォールバックせず、そのリビジョンを使用します。クライアントは機能を検出し、
ツールを一覧表示して呼び出し、利用可能な場合はリソース、テンプレート、プロンプトを読み取ります。
その他のチェックではメッセージを直接調べます。たとえば、
サポートされていないバージョンには `-32022` 、存在しないリソースには `-32602`.

同じスイートでは、実際のスタンドアロン
`02-client/client_example_typescript.ts`もトランスパイルして実行し、ビルド済みの基本
クライアントも実行します。

HTTPチェックでは、ルーティングヘッダー、ローカルのHostとOriginのチェック、
認証エラー、そして
[シンプル認証](../../11-simple-auth/README.md):
でのスコープ、ユーザー、発行者、対象者、有効期限に関するトークンチェックを対象とします。また、
プロトコルセッションヘッダーが存在しないことを確認し、スタンドアロンの
GETストリームがないことを検証します。
JWT演習では接続状態ではなく、明示的に指定したファイル名を使用します。
スタンドアロンのJWT演習はトークン署名の演習であり、MCPサーバーではありません。

モデルクライアントのテストでは、実際のMCPサーバーを動かしながらプロバイダーをシミュレートします。
クラウド認証情報、デプロイ、課金対象のサービスは必要ありません。
ブラウザーでのレンダリング、プロバイダーへのライブ呼び出し、外部エディターとの連携、および
コンテナ/クラウドへのデプロイには、別途検証が必要です。

## Inspector

Inspector 2.18.0を使用してください。 `--protocol-era modern`レジストリがこのバージョンに対して404を返す
場合は、
[公式リリース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
をビルドしてください。古いパッケージで代用しないでください。SDKのテストはInspectorの実行ではありません。

Inspectorは表示する出力を簡略化します。共通テストでは、
元のプロトコルメッセージ内のフィールドも確認します。

## 理解度を確認する

モデルクライアントのテストに合格すれば、実際のプロバイダーが設定済みということですか？
いいえ。モデルの応答はシミュレートされています。クライアントは実際のローカル
MCPサーバーを呼び出します。

## まとめと次のステップ

対象を絞ったテストでは各サンプルを個別に確認します。共通スイートでは、クライアントとサーバーがやり取りする
メッセージを確認します。
[テストとデバッグ](../../08-testing/README.md) に戻り、自分のテストを計画しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->