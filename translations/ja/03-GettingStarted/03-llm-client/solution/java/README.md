# Calculator LLMクライアント

> [!NOTE]
> このレッスンでは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> LangChain4j 1.24.1とSpring Boot 4.1.2を使用します。クライアントでは
> `2026-07-28`を明示的に選択するため、レガシーハンドシェイクに暗黙的にフォールバックすることはありません。
> 第1章のサーバーは、Spring AI 2.1.0の `MODERN` トランスポートを使用して起動してください。

LangChain4jを使ってMCPに接続する方法を示すJavaアプリケーションです。 (Model Context Protocol) MiniMax OpenAI互換API経由で、電卓サービスに接続します。
LLMは大規模言語モデルです。ツール定義は、利用可能な操作と
受け付ける引数をモデルに伝えます。

## 学習内容

モデルを電卓サーバーに接続し、その応答を確認します。

## 前提条件

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (または、同梱のMavenラッパーを使用)
- MiniMax APIキー
- 次の [電卓サーバー](../../../01-first-server/solution/java/README.md)
  を起動しておく `http://127.0.0.1:8080/mcp`

このディレクトリからコマンドを実行してください。プロバイダーへのリクエストには料金が発生する場合があります。
サンプルのプロンプトとツール定義はMiniMaxに送信されます。変更する場合は
機密情報を含まない例を使用してください。

モデルが提案するツール呼び出しごとに、表示された名前と引数を確認してください。
承認するには `y` と入力してください。それ以外の回答、または対話型コンソールなしで実行した場合は、呼び出しが拒否されます。承認してもツールの安全性が保証されるわけではありません。
します。承認してもツールの安全性が保証されるわけではありません。

## APIキーを取得する

このアプリケーションはMiniMax OpenAI互換APIを使用します。以下の手順に従って、キーとエンドポイントを取得してください。

### 1. エンドポイントを選ぶ
1. 次を使用します： `https://api.minimax.io/v1` グローバルエンドポイントの場合
2. 次を使用します： `https://api.minimaxi.com/v1` 中国エンドポイントの場合

### 2. APIキーを作成する
1. MiniMaxアカウントからMiniMax APIキーを作成します
2. キーは安全な場所に保管してください

### 3. 環境変数を設定する

#### Windowsの場合 (コマンドプロンプト):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windowsの場合 (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS/Linuxの場合：
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## セットアップとインストール

1. **プロジェクトディレクトリをクローンするか、そこへ移動する**

2. <strong>依存関係をインストールする</strong>:
   ```cmd
   mvnw clean install
   ```
   macOSの場合/Linuxの場合：
   ```bash
   ./mvnw clean install
   ```
   または、Mavenをグローバルにインストール済みの場合：
   ```cmd
   mvn clean install
   ```

3. <strong>環境変数を設定する</strong> (上記の「APIキーを取得する」セクションを参照)

4. **MCP電卓サービスを起動する**:
   クライアントを起動する前に、リンク先の電卓サーバーを起動してください。Streamable HTTP
   エンドポイントは次のとおりです： `http://127.0.0.1:8080/mcp`.

## アプリケーションを実行する

Windowsの場合：

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS/Linuxの場合：

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## アプリケーションの動作

このアプリケーションでは、電卓サービスとの主なやり取りを3つ紹介します。

1. <strong>加算</strong>: 24.5と17.3の合計を計算します
2. <strong>平方根</strong>: 144の平方根を計算します
3. <strong>ヘルプ</strong>: 利用可能な電卓機能を表示します

## 出力例

正常に実行されると、次のような出力が表示されます。
モデルの表現やツールの選択は異なる場合があります。

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## トラブルシューティング

### よくある問題

1. **"OPENAI_API_KEY 環境変数が設定されていない"**
   - アプリケーションを実行するのと同じターミナルで `OPENAI_API_KEY` を設定してください。
   - 新しいターミナルを開いた場合は、アプリケーションを実行する前に再度設定してください。

2. **への接続が拒否された `127.0.0.1:8080`**
   - MCP電卓サービスがポート8080で実行されていることを確認してください
   - 別のサービスがポート8080を使用していないか確認してください

3. **"認証に失敗した"**
   - APIキーが有効であることを確認してください
   - が、使用する予定のエンドポイントと `OPENAI_BASE_URL` 一致していることを確認してください

4. **Mavenのビルドエラー**
   - Java 25 LTSを使用していることを確認してください： `java -version`
   - ビルドをクリーンしてみてください： `mvnw clean`

### デバッグ

デバッグログを有効にするには、実行時に次のJVM引数を追加してください。
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

ログにはリクエストデータが含まれる場合があります。機密情報を含まない例を使用し、
共有する前に内容を確認してください。

## 設定

このアプリケーションは次のように設定されています：

- デフォルトで `MiniMax-M3.1-Flash` を使用します。 `MINIMAX_MODEL_ID=MiniMax-M3` を設定すると、
  その他の現行モデルを使用します
- 明示的に設定されたレガシーまたはカスタムの `MINIMAX_MODEL_ID` 値を保持します。
  利用可能かどうかはエンドポイントによって異なります
- 設定されている場合は `OPENAI_BASE_URL` に接続し、それ以外の場合は `https://api.minimaxi.com/v1` が設定されていれば `MINIMAX_REGION=cn_zh`、そうでなければ `https://api.minimax.io/v1` をデフォルトで使用します
- 次のMCPサービスに接続します： `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- リクエストのタイムアウトは60秒です

## 依存関係

このプロジェクトで使用する主な依存関係：
- **LangChain4j**: AI統合とツール管理に使用
- **LangChain4j MCP**: Model Context Protocolのサポートに使用
- **LangChain4j OpenAI official**: MiniMax OpenAI互換APIとの統合に使用
- **Spring Boot**: アプリケーションフレームワークと依存性注入に使用

## クラウド認証情報なしでテストする

を実行して `mvn clean verify` ローカルのモックを使用したモデルリクエストのテストと、
本番用クライアントファクトリーを検証する現行プロトコルのMCPフィクスチャテストを実行します。
MiniMaxやAzureへのリクエストは行われません。実際のモデル呼び出しには、
独自の認証情報が必要です。オフラインテストだけでは、実際の呼び出しは検証されません。

## ライセンス

詳細はリポジトリの [ライセンス](../../../../../../LICENSE) をご覧ください。

## 理解度チェック

オフラインテストでプロバイダーの認証情報が機能することを確認できますか？いいえ。実際の呼び出しには、
独自の認証情報と利用可能なデプロイが必要です。

## まとめ

クライアントは、MCPサーバーが公開する電卓ツールにモデルを接続します。

## 次のステップ

次は、 [VS Codeでサーバーを使用する方法に進みます。](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->