# JavaScriptおよびTypeScriptのプロトコルチェック

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 学習内容

この任意の中級者向けリファレンスは、
[テストとデバッグ](../../08-testing/README.md).
セットアップ時間を除き、このレッスンの所要時間45～90分に含まれます。
サンプルテストを実行し、サーバーが正しく応答するか確認します
実際のMCPクライアントに対して。

## 前提条件

次を完了してください： [TypeScriptで最初のサーバーを作成する](../../01-first-server/solution/typescript/README.md).
ツール、リソース、プロンプトについて復習するには、次を参照してください：
[コアコンセプト](../../../01-CoreConcepts/README.md).
Node.js 26.14.0 LTSとnpmを使用します。以下のコマンドはBashを使います (Windows上の
Git Bash) をリポジトリのルートから実行します。 [モジュール02](../../../02-Security/README.md)
認証サンプルを扱う前に確認してください。テストに実際の認証情報は必要ありません。

## チェックの仕組み

各サンプルには独自の依存関係があります。共通ランナーはSDK 2.4.0を
別途インストールするのではなく、first-serverサンプルからインポートします。Node
アダプターは2.1.2です。MCP Apps拡張機能を使うサンプルでは2.0.4に固定されています。

## ステップ1：インストールしてビルドする

ビルドする前に、各ロックファイルに記載された正確なパッケージをインストールしてください。親の
[MCP Apps](../../15-mcp-apps/README.md) ランチャーもビルドする `my-app` ため、両方とも
先にパッケージをインストールする必要があります。このブロックをBashで実行してください：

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

## ステップ2：個々のサンプルをテストする

リポジトリのルートから各サンプル独自のテストを実行します：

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

## ステップ3：サーバーをまとめてテストする

リポジトリのルートから、共通プロトコルスイートを1回実行します：

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Nodeの最終テストサマリーで失敗がゼロであることを確認してください。ランナーが
SDKパッケージの不足、または `build/index.js`があると報告した場合は、エラーでどのサンプルが示されているか確認してください。
ステップ1の両方のループを完了してから、ステップ3を再実行してください。

ランナーは標準入出力を使用する9台のサーバーを起動します (stdio),
3つのHTTPターゲット、およびMCP Apps用のテストホストです。そのクライアントは
`2026-07-28` 古いバージョンにフォールバックせず、そのリビジョンを使用します。クライアントは機能を検出し、
ツールを一覧表示して呼び出し、利用可能な場合はリソース、テンプレート、プロンプトを読み取ります。
ほかのチェックではメッセージを直接検査します。たとえば、
サポートされていないバージョンには `-32022` 応答し、存在しないリソースには `-32602`.

同じスイートで、実際のスタンドアロンの
`02-client/client_example_typescript.ts`もトランスパイルして実行し、ビルド済みの基本
クライアントも実行します。

HTTPチェックでは、ルーティングヘッダー、ローカルのHostとOriginのチェック、
認証エラー、および次のトークンチェックを確認します：
[シンプルな認証](../../11-simple-auth/README.md):
スコープ、ユーザー、発行者、対象者、有効期限。また、
プロトコルセッションヘッダーがないことを確認し、スタンドアロンの
GETストリームが存在しないことも検証します。
JWT演習では、接続状態ではなく、明示的に指定されたファイル名を使用します。
スタンドアロンのJWTラボは、トークン署名の演習であり、MCPサーバーではありません。

モデルクライアントのテストでは、実際のMCPサーバーを動かしながら、プロバイダーをシミュレートします。
クラウド認証情報、デプロイ、課金対象のサービスは必要ありません。
ブラウザーでのレンダリング、実際のプロバイダー呼び出し、外部エディターとの連携、および
コンテナ／/クラウドへのデプロイには、別途検証が必要です。

## Inspector

Inspector 2.18.0を使用してください。 `--protocol-era modern`レジストリがこのバージョンについて404を返す
場合は、
[公式リリース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
を古いパッケージで代用せずにビルドしてください。SDKのテストはInspectorの実行ではありません。

Inspectorは表示する出力を簡略化します。共通テストでは、
元のプロトコルメッセージ内のフィールドも確認します。

## 理解度を確認する

モデルクライアントのテストに合格すれば、実際のプロバイダーが設定済みだということですか？
いいえ。モデルの応答はシミュレーションです。クライアントは実際のローカルMCP
サーバーを呼び出します。

## まとめと次のステップ

焦点を絞ったテストでは個々のサンプルを確認します。共通スイートでは、
クライアントとサーバーがやり取りするメッセージを確認します。次に戻って
[テストとデバッグ](../../08-testing/README.md) 自分のテストを計画しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->