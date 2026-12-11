# スタンドアロン MCP クライアントの例

このレッスンでは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これらのスタンドアロンの例は、 [クライアントチュートリアル](./README.md).
言語を1つ選ぶと、クライアントがサーバーを検出してツールを呼び出す方法を確認できます。
すべての例で同じ操作ができるわけではありません。

## 学習内容

トランスポートを確認し、クライアントを起動して、ツールの結果を調べます。

## 前提条件

次のレッスンを完了してください: [最初のサーバー](../01-first-server/README.md) および
[最初のクライアント](./README.md) の各レッスン。言語ランタイムと、
選択した例に記載されている依存関係をインストールしてください。Java は、すでに起動している
サーバーに接続します。他の例では、標準入力と標準出力を介してサーバーを起動します
。 (stdio).

## 利用可能なクライアント

### 1. Java クライアント (`client_example_java.java`)

- <strong>トランスポート</strong>: Streamable HTTP
- <strong>接続先サーバー</strong>: `http://127.0.0.1:8080/mcp`
- <strong>機能</strong>:
  - 最新のサーバー検出とサーバー機能
  - ツール一覧の取得
  - 計算機の操作 (加算、減算、乗算、除算、ヘルプ)
  - ツールの結果を出力

**実行方法::**

このファイルでは `SDKClient` を宣言し、公式の最新 Java SDK 2.2.0 を使用しています。
Java の最初のサーバーを起動し、このディレクトリから Java 25
と Maven 3.9.16 を使って、このスタンドアロンのコピーをコンパイルします。この PowerShell の例では、一時的な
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
出力には、利用可能なツールと、計算機の操作およびヘルプツールの
結果が含まれます。

### 2. C# クライアント (`client_example_csharp.cs`)

- <strong>トランスポート</strong>: stdio (標準入力/出力)
- <strong>接続先サーバー</strong>: コンパイル済みの .NET 最初のサーバー。次のコマンドで起動します: `dotnet`
- <strong>機能</strong>:
  - stdio トランスポートによるサーバーの自動起動
  - ツール一覧の取得
  - C `add` ツール (C# SDK はメソッドを `Add` として公開します: `add`)
  - からテキスト結果を抽出 `CallToolResult`

**実行方法::** .NET SDK 10.0.404 を使用します。このディレクトリからサーバーをビルドし、
次に、例と同じ場所にコンソールプロジェクトを作成します。

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

ツール一覧と `Add 5 + 3 = Sum 8` が出力に表示されます。
新しい `csharp-example` ディレクトリを選択し、既存のファイルを上書きしないようにしてください。

### 3. TypeScript クライアント (`client_example_typescript.ts`)

- <strong>トランスポート</strong>: stdio (標準入力/出力)
- <strong>接続先サーバー</strong>: 次の場所にある TypeScript サーバー: `01-first-server/solution/typescript`
- <strong>機能</strong>:
  - ツール一覧の取得と `add` ツール
  - リソーステンプレートの一覧取得と読み取り `greeting://World`
  - プロンプト一覧の取得と `review-code` プロンプト
  - プロセスを終了できるよう接続を閉じる

**実行方法::** Node.js 26.14.0 を使用します。クライアントは次のコマンドでサーバーを起動するため:
`node build/index.js`、最初のサーバーの TypeScript プロジェクトから実行してください。
コピーする前に、 `src/client_example_typescript.ts` が存在しないことを確認してください:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

出力には `Add 5 + 3 = 8`、あいさつリソース、レビュー用プロンプトが含まれます。
コピーは最初のサーバープロジェクトの `src` ディレクトリに置かれます。

### 4. Python クライアント (`client_example_python.py`)

- <strong>トランスポート</strong>: stdio (標準入力/出力)  
- <strong>接続先サーバー</strong>: 次の場所にある Python サーバー: `01-first-server/solution/python`
- <strong>機能</strong>:
  - 非同期の/操作で使用する await パターン
  - ツールの検出と `add` および `subtract` ツール
  - リソーステンプレートの一覧取得と読み取り `greeting://World`

**実行方法::** このディレクトリから、CPython 3.13.17 と仮想環境を使用します
MCP Python SDK をインストールしてください。詳細は
[Python の最初のサーバーのガイド](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

出力には、ツール一覧、加算と減算の結果、あいさつが表示されます。
構造化された結果の正確な表現は SDK によって異なります。

## 実装間の主な違い

| 言語 | トランスポート | サーバーの起動 | 実行方式 | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | 外部 | 同期 | Java MCP SDK |
| C# | stdio | 自動 | 非同期/await | .NET MCP SDK |
| TypeScript | stdio | 自動 | 非同期/await | Node MCP SDK |
| Python | stdio | 自動 | AsyncIO | Python MCP SDK |

## 理解度チェック

どの例では、サーバーを別途起動する必要がありますか？Java クライアントです。stdio クライアントは
サーバーを起動します。

## まとめ

これらのクライアントでは、HTTP または stdio を使用した検出とツール呼び出しを紹介します。

## 次のステップ

続けて [LLM クライアントのレッスン](../03-llm-client/README.md).

## トラブルシューティング

### よくある問題

1. <strong>接続が拒否される</strong>: Java の場合は、サーバーとエンドポイントを確認してください。
2. <strong>モジュールが見つからない</strong>: 使用する言語に必要な MCP SDK をインストールしてください
3. <strong>アクセスが拒否される</strong>: stdio トランスポートのファイル権限を確認してください
4. <strong>ツールが見つからない</strong>: サーバーが想定されるツールを実装しているか確認してください

### デバッグのヒント

1. <strong>詳細ログを有効にする</strong> MCP SDK で
2. <strong>サーバーログを確認する</strong> エラーメッセージを探す
3. <strong>ツール名とシグネチャが</strong> クライアントとサーバー間で一致しているか確認する
4. **MCP Inspector でテストする** まずサーバーの機能を検証する

## 関連ドキュメント

- [クライアントチュートリアルのメインページ](./README.md)
- [MCP サーバーの例](../01-first-server/README.md)
- [LLM との MCP 統合](../03-llm-client/README.md)
- [MCP 公式ドキュメント](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->