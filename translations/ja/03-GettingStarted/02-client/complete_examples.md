# MCPクライアントの単独実行例

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これらの単独実行例は、 [クライアントチュートリアル](./README.md).
言語を1つ選び、クライアントがサーバーを検出してツールを呼び出す方法を確認しましょう。
各例で利用できる操作は同じではありません。

## 学習内容

トランスポートを特定し、クライアントを起動して、ツールの結果を確認します。

## 前提条件

次のレッスンを完了してください： [最初のサーバー](../01-first-server/README.md) および
[最初のクライアント](./README.md) のレッスン。言語ランタイムと
選択した例に記載されている依存関係をインストールしてください。Javaはすでに
起動しているサーバーに接続します。他の例では、標準入力と
出力を介してサーバーを起動します (stdio).

## 利用可能なクライアント

### 1. Javaクライアント (`client_example_java.java`)

- <strong>トランスポート</strong>: Streamable HTTP
- <strong>接続先サーバー</strong>: `http://127.0.0.1:8080/mcp`
- <strong>機能</strong>:
  - 最新の検出機能とサーバー機能
  - ツール一覧
  - 計算機の操作 (加算、減算、乗算、除算、ヘルプ)
  - ツールの結果を表示

**実行方法:**

このファイルでは `SDKClient` を宣言し、公式の最新Java SDK 2.2.0を使用します。
最初のJavaサーバーを起動し、このディレクトリでJava 25
とMaven 3.9.16を使って、この単独コピーをコンパイルします。このPowerShellの例では、一時的な
出力ディレクトリを使用し、ソリューションのソースを置き換えません。

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

終了したら、その一時ディレクトリだけを削除してください。
出力には、利用可能なツールと計算機の操作および
ヘルプツールの結果が含まれます。

### 2. C# クライアント (`client_example_csharp.cs`)

- <strong>トランスポート</strong>: stdio (標準入力/出力)
- <strong>接続先サーバー</strong>: コンパイル済みの.NET最初のサーバー。次のコマンドで起動します： `dotnet`
- <strong>機能</strong>:
  - stdioトランスポートによるサーバーの自動起動
  - ツール一覧
  - この `add` ツール (C# SDKはメソッドを公開します `Add` として `add`)
  - からのテキスト結果の抽出 `CallToolResult`

**実行方法:** .NET SDK 10.0.404を使用します。このディレクトリでサーバーをビルドし、
続いて、サンプルの隣にコンソールプロジェクトを作成します：

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

ツール一覧と `Add 5 + 3 = Sum 8` が出力に表示されます。
新しい `csharp-example` ディレクトリを選び、既存のファイルを上書きしないようにしてください。

### 3. TypeScriptクライアント (`client_example_typescript.ts`)

- <strong>トランスポート</strong>: stdio (標準入力/出力)
- <strong>接続先サーバー</strong>: 次の場所にあるTypeScriptサーバー： `01-first-server/solution/typescript`
- <strong>機能</strong>:
  - ツール一覧と `add` ツール
  - リソーステンプレートの一覧表示と読み取り `greeting://World`
  - プロンプト一覧と `review-code` プロンプト
  - プロセスが終了するように接続を閉じる

**実行方法:** Node.js 26.14.0を使用します。クライアントは次のコマンドでサーバーを起動する
`node build/index.js`ため、最初のサーバーのTypeScriptプロジェクトから実行してください。
コピーする前に、 `src/client_example_typescript.ts` が存在しないことを確認してください：

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

出力には `Add 5 + 3 = 8`、挨拶リソースとレビュー用プロンプトが含まれます。
コピー先は、最初のサーバープロジェクトの `src` ディレクトリです。

### 4. Pythonクライアント (`client_example_python.py`)

- <strong>トランスポート</strong>: stdio (標準入力/出力)  
- <strong>接続先サーバー</strong>: 次の場所にあるPythonサーバー： `01-first-server/solution/python`
- <strong>機能</strong>:
  - 非同期の/操作に対するawaitパターン
  - ツールの検出と `add` および `subtract` ツール
  - リソーステンプレートの一覧表示と読み取り `greeting://World`

**実行方法:** このディレクトリでCPython 3.13.17を使用し、仮想環境を
MCP Python SDKがインストールされた状態にしてください。詳しくは、
[Pythonの最初のサーバーのガイド](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

出力には、ツール、加算と減算の結果、および挨拶が一覧表示されます。
構造化された結果の正確な表現はSDKによって異なります。

## 実装間の主な違い

| 言語 | トランスポート | サーバーの起動 | 実行方式 | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | 外部 | 同期 | Java MCP SDK |
| C## | stdio | 自動 | 非同期/await | .NET MCP SDK |
| TypeScript | stdio | 自動 | 非同期/await | Node MCP SDK |
| Python | stdio | 自動 | AsyncIO | Python MCP SDK |

## 理解度を確認する

別途サーバーを起動する必要がある例はどれですか？Javaクライアントです。stdio
クライアントはサーバーを起動します。

## まとめ

これらのクライアントでは、HTTPまたはstdioを使った検出とツール呼び出しを紹介します。

## 次のステップ

次のレッスンに進みましょう： [LLMクライアントのレッスン](../03-llm-client/README.md).

## トラブルシューティング

### よくある問題

1. <strong>接続が拒否される</strong>: Javaの場合は、サーバーとエンドポイントを確認してください。
2. <strong>モジュールが見つからない</strong>: 使用する言語に必要なMCP SDKをインストールしてください
3. <strong>アクセスが拒否される</strong>: stdioトランスポートのファイル権限を確認してください
4. <strong>ツールが見つからない</strong>: サーバーが想定されるツールを実装していることを確認してください

### デバッグのヒント

1. <strong>詳細ログを有効にする</strong> MCP SDKで
2. <strong>サーバーログを確認する</strong> エラーメッセージを探します
3. <strong>ツール名とシグネチャが</strong> クライアントとサーバーの間で一致していることを確認する
4. **MCP Inspectorでテストする** まずサーバーの機能を検証します

## 関連ドキュメント

- [クライアントのメインチュートリアル](./README.md)
- [MCPサーバーの例](../01-first-server/README.md)
- [LLMとのMCP統合](../03-llm-client/README.md)
- [MCP公式ドキュメント](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->