# LLM計算機クライアント

> [!NOTE]
> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> LangChain4j 1.24.1 と Spring Boot 4.1.2 を使用します。クライアントでは明示的に
> `2026-07-28`を選択するため、レガシーなハンドシェイクに暗黙的にフォールバックすることはありません。
> Spring AI 2.1.0 の `MODERN` トランスポートを使用して、第1章のサーバーを起動します。

LangChain4j を使って MCP に接続する方法を示す Java アプリケーションです。 (モデルコンテキストプロトコル) MiniMax OpenAI互換 API を介して計算機サービスに接続します。
LLM は大規模言語モデルです。ツール定義は、モデルが利用できる
操作と、それらが受け取る引数を指定します。

## 学習内容

モデルを計算機サーバーに接続し、その応答を確認します。

## 前提条件

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (または、付属の Maven ラッパーを使用)
- MiniMax API キー
- 次の [計算機サーバー](../../../01-first-server/solution/java/README.md)
  が稼働していること `http://127.0.0.1:8080/mcp`

コマンドはこのディレクトリから実行してください。プロバイダーへのリクエストには料金が発生する場合があります。
サンプルのプロンプトとツール定義は MiniMax に送信されます。変更する場合は
機密情報を含まない例を使用してください。

モデルが提案するツール呼び出しごとに、表示された名前と引数を確認してください。
承認するには `y` と入力してください。それ以外の回答、または対話型コンソールを使わずに実行した場合は、呼び出しが拒否されます。承認しても、ツールの安全性が保証されるわけではありません。
コンソールで実行すると、呼び出しは拒否されます。承認しても、ツールの安全性が保証されるわけではありません。

## API キーを取得する

このアプリケーションは MiniMax OpenAI互換 API を使用します。キーとエンドポイントを取得するには、次の手順に従ってください。

### 1. エンドポイントを選択する
1. グローバルエンドポイントには `https://api.minimax.io/v1` を使用します
2. 中国エンドポイントには `https://api.minimaxi.com/v1` を使用します

### 2. API キーを作成する
1. MiniMax アカウントから MiniMax API キーを作成します
2. キーは安全な場所に保管してください

### 3. 環境変数を設定する

#### Windows の場合 (コマンドプロンプト):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windows の場合 (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS の場合/Linux の場合：
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## セットアップとインストール

1. **プロジェクトディレクトリをクローンするか、そこに移動します**

2. <strong>依存関係をインストールする</strong>:
   ```cmd
   mvnw clean install
   ```
   macOS の場合/Linux の場合：
   ```bash
   ./mvnw clean install
   ```
   または、Maven をグローバルにインストール済みの場合：
   ```cmd
   mvn clean install
   ```

3. <strong>環境変数を設定する</strong> (上記の「API キーの取得」セクションを参照してください)

4. **MCP 計算機サービスを起動する**:
   クライアントを起動する前に、リンク先の計算機サーバーを起動してください。その Streamable HTTP
   エンドポイントは `http://127.0.0.1:8080/mcp`.

## アプリケーションを実行する

Windows の場合：

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS の場合/Linux の場合：

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## アプリケーションの動作

このアプリケーションでは、計算機サービスとの主なやり取りを3つ実演します。

1. <strong>加算</strong>: 24.5 と 17.3 の合計を計算します
2. <strong>平方根</strong>: 144 の平方根を計算します
3. <strong>ヘルプ</strong>: 利用可能な計算機関数を表示します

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
   - MCP 計算機サービスがポート 8080 で実行されていることを確認してください
   - 別のサービスがポート 8080 を使用していないか確認してください

3. **"認証に失敗した"**
   - API キーが有効であることを確認してください
   - が `OPENAI_BASE_URL` 使用するつもりのエンドポイントと一致していることを確認してください

4. **Maven のビルドエラー**
   - Java 25 LTS を使用していることを確認してください： `java -version`
   - ビルドをクリーンしてみてください： `mvnw clean`

### デバッグ

デバッグログを有効にするには、実行時に次の JVM 引数を追加してください。
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

ログにはリクエストデータが含まれる場合があります。機密情報を含まない例を使い、共有する前に内容を確認してください。
共有する前に内容を確認してください。

## 設定

このアプリケーションは次のように設定されています。

- デフォルトで `MiniMax-M3.1-Flash` を使用します。 `MINIMAX_MODEL_ID=MiniMax-M3` を設定すると
  現在の別のモデルを使用します
- 明示的に設定されたレガシーまたはカスタムの `MINIMAX_MODEL_ID` 値を保持します。
  利用可能かどうかはエンドポイントによって異なります
- 接続先は `OPENAI_BASE_URL` が設定されていればそれを使用し、そうでなければ `https://api.minimaxi.com/v1` の場合は `MINIMAX_REGION=cn_zh`、それ以外の場合は `https://api.minimax.io/v1` をデフォルトで使用します
- MCP サービスへの接続先は `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- リクエストのタイムアウトには60秒を使用します

## 依存関係

このプロジェクトで使用している主な依存関係：
- **LangChain4j**: AI 統合とツール管理のため
- **LangChain4j MCP**: モデルコンテキストプロトコルをサポートするため
- **LangChain4j OpenAI official**: MiniMax OpenAI互換 API と統合するため
- **Spring Boot**: アプリケーションフレームワークと依存性注入のため

## クラウド認証情報なしでテストする

を実行すると `mvn clean verify` ローカルのモックに対するモデルリクエストテストに加え、
本番クライアントファクトリーを実行する、現行プロトコルの MCP フィクスチャテストも実行されます。
MiniMax または Azure へのリクエストは行われません。実際のモデル呼び出しには独自の
認証情報が必要であり、オフラインテストでは動作が保証されません。

## ライセンス

詳細については、リポジトリの [ライセンス](../../../../../../LICENSE) を参照してください。

## 理解度チェック

オフラインテストでプロバイダーの認証情報が機能することを確認できますか？いいえ。実際の呼び出しには
独自の認証情報と、利用可能なデプロイメントが必要です。

## まとめ

このクライアントは、モデルを MCP サーバーが公開する計算機ツールに接続します。

## 次のステップ

次は [VS Code でサーバーを使用する方法に進みます。](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->