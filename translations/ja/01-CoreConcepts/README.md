# MCPの基本概念：ホスト、クライアント、サーバー

**前へ:** [MCPの概要](../00-Introduction/README.md) ·
**次へ:** [2026-07-28改訂版](./mcp-2026-07-28.md)

このレッスンの対象 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCPの基本概念](../../../translated_images/ja/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

上の画像を選択すると、任意のレッスン動画を視聴できます。動画には
以前のプロトコル改訂版が含まれている場合があります。現在のリクエストモデルについては、このレッスンを参照してください。

この [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
は、アプリケーションが外部ツールや
データに接続するための標準的な方法を提供します。大規模言語モデル (LLM) はツールの使用を提案する場合がありますが、リクエストを送信するかどうか、何を共有するかは
アプリケーションが決定します。

**前提条件:** 「 [概要](../00-Introduction/README.md)」をお読みください。
プログラミング環境、アカウント、またはMCPの事前経験は、
この概念演習に必要ありません。

**所要時間:** セットアップとダウンロードを除き、20～40分です。
アーキテクチャ、サーバープリミティブ、情報フロー、重要なポイントを読み、
演習を完了してください。プロトコルの詳細と言語別コードは
参考資料として任意で参照できます。最初のサーバーレッスンの後に確認してください。

## 知っておきたい用語

- **プロトコル:** メッセージを交換するための合意されたルール。
- **ホスト:** 使用するアプリケーションです。その <strong>クライアント</strong> がMCPメッセージを
  <strong>サーバー</strong>, に送信します。サーバーは機能を提供するプログラムです。
- **トランスポート:** メッセージの伝送方法です。標準入力/出力 (stdio) は
  ローカルプロセスを接続し、Streamable HTTPはHTTP経由でメッセージを送信します。
- **JSON-RPC:** JSONで記述されたリクエストとレスポンスの形式です。
  <strong>スキーマ</strong> は、ツール入力などのデータの構造と制約を記述します。
- **機能:** サポートされている機能です。 <strong>ディスカバリー</strong> により、クライアントは
  サーバーがサポートする機能を把握できます。 **URI** はリソースの識別子です。
- **複数ラウンドトリップリクエスト (MRTR):** サーバーが
  入力が必要な結果を返し、クライアントが要求された入力を添えて再試行できるリクエストです。

## 主な学習目標

このレッスンを終えると、次のことができるようになります。

- MCPのクライアント・サーバーアーキテクチャを理解する。
- ホスト、クライアント、サーバーの役割と責任を特定する。
- 柔軟な統合レイヤーとしてMCPを成り立たせる主要な機能を分析する。
- MCPエコシステム内での情報の流れを学ぶ。
- 安全なツールリクエストについて説明し、例を使って理解度を確認する。

## MCPアーキテクチャを詳しく見る

MCPエコシステムはクライアント・サーバーモデルを基盤としています。このモジュール構造により、AIアプリケーションはツール、データベース、API、コンテキストリソースと効率的にやり取りできます。このアーキテクチャを主要な構成要素に分けて見ていきましょう。

MCPの中核となるのは、ホストアプリケーションが複数のサーバーに接続できるクライアント・サーバーアーキテクチャです。

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCPホスト**: VSCode、Claude Desktop、IDE、AIツールなど、MCP経由でデータにアクセスするプログラム
- **MCPクライアント**: 1つの論理的な関係を維持するプロトコルコンポーネント
  サーバーとの間で維持します。MCPの `2026-07-28` リクエストは単一の永続的な
  接続やセッションに依存しません
- **MCPサーバー**: 標準化されたModel Context Protocolを通じて、それぞれ特定の機能を公開する軽量なプログラム
- <strong>ローカルデータソース</strong>: MCPサーバーが安全にアクセスできる、コンピューター上のファイル、データベース、サービス
- <strong>リモートサービス</strong>: インターネット経由で利用でき、MCPサーバーがAPIを介して接続できる外部システム。

MCP仕様は、日付ベースのバージョン管理を採用した進化中の標準です
(YYYY-MM-DD形式)。現在の安定版プロトコルバージョンは **2026-07-28**
(2026年12月3日確認)です。
[2026-07-28プロトコル仕様](https://modelcontextprotocol.io/specification/2026-07-28/).

> **現行リリース:** MCP `2026-07-28` は
> ハンドシェイクとプロトコルレベルの `initialize` セッションIDを削除することで、トランスポート層をステートレスにします。また、Extensionsフレームワークを正式化し、Roots、Sampling、Loggingを非推奨として、より新しいパターンを推奨します。詳細は
> を参照してください。
> 「
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md)
> 」では、解説と移行の指針を示しています。以下の任意のコード例は
> を対象としており `2026-07-28`、リリースレッスンでは比較対象としてその過去のバージョンを示しています。

### 1. ホスト

Model Context Protocol (MCP), <strong>におけるホスト</strong> とは、ユーザーがプロトコルを通じてやり取りする際の主要なインターフェースとなるAIアプリケーションです。ホストは、サーバーごとに1つの論理的なクライアント関係を持つ専用クライアントを通じて、複数のMCPサーバーを調整します。ホストの例：

- **AIアプリケーション**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開発環境</strong>: MCP統合機能を備えたIDEやコードエディター  
- <strong>カスタムアプリケーション</strong>: 目的に合わせて構築されたAIエージェントやツール

<strong>ホスト</strong> は、AIモデルとのやり取りを調整するアプリケーションです。主な役割は次のとおりです。

- **AIモデルのオーケストレーション**: 応答を生成するためにLLMを実行または利用し、AIワークフローを調整する
- <strong>クライアント関係の管理</strong>: 使用するMCP
  サーバーごとに1つのMCPクライアントを作成・管理する
- <strong>ユーザーインターフェースの制御</strong>: 会話の流れ、ユーザーとのやり取り、応答の表示を処理する  
- <strong>セキュリティの適用</strong>: 権限、セキュリティ制約、認証を制御する
- <strong>ユーザーの同意の処理</strong>: データ共有やツール実行に対するユーザーの承認を管理する

### 2. クライアント

<strong>クライアント</strong> とは、特定のMCPサーバー向けにホストが作成するプロトコルコンポーネントです。
これは永続的なネットワーク接続を必須とするものではなく、論理的な1対1の関係です。MCP
では `2026-07-28`各リクエストは
自己完結しており、どのサーバーインスタンスでも処理できます。

<strong>クライアント</strong> は、ホストアプリケーション内の接続コンポーネントです。主な役割は次のとおりです。

- <strong>プロトコル通信</strong>: 次のようなJSON-RPC 2.0リクエストを送信する `tools/call`, `resources/read`、および `prompts/get`。ユーザーのチャットメッセージ自体はMCPリクエストではありません
- <strong>機能のディスカバリー</strong>: を使用して `server/discover` サーバーがサポートする
  プロトコルバージョン、機能、拡張機能を把握する
- <strong>ツールの実行</strong>: ホストによって承認されたツール呼び出しを送信し、その結果をホストに返す
- <strong>リアルタイム更新</strong>: サポートされている変更通知をオプトインする `subscriptions/listen`
- <strong>応答の処理</strong>: プロトコルの結果をデコードする。モデルやユーザーインターフェースに何を渡すかはホストが決定する

### 3. サーバー

<strong>サーバー</strong> とは、MCPクライアントにコンテキスト、ツール、機能を提供するプログラムです。ローカルで実行することも (ホストと同じマシン上) 、リモートで実行することもできます (外部プラットフォーム上)。サーバーはクライアントのリクエストを処理し、構造化された応答を提供します。標準化されたModel Context Protocolを通じて、特定の機能を公開します。

<strong>サーバー</strong> はコンテキストや機能を提供するサービスです。主な役割は次のとおりです。

- <strong>機能の登録</strong>: 利用可能なプリミティブを登録して公開する (リソース、プロンプト、ツール) をクライアントに提供する
- <strong>リクエストの処理</strong>: クライアントからのツール呼び出し、リソースリクエスト、プロンプトリクエストを受信して実行する
- <strong>コンテキストの提供</strong>: モデルの応答を充実させるため、コンテキスト情報やデータを提供する
- <strong>状態管理</strong>: 必要に応じて、リクエストで渡される明示的なハンドルを使ってアプリケーションの状態を維持する
  。MCPには `2026-07-28` プロトコルレベルのセッションはありません
- <strong>リアルタイム通知</strong>: を通じてオプトインしたクライアントにのみ変更通知を送信する `subscriptions/listen`。リクエストに関連する進行状況は、元のリクエストの応答ストリーム上にとどまる

サーバーは誰でも開発でき、専門的な機能でモデルの能力を拡張できます。また、ローカルとリモートの両方のデプロイに対応しています。

### 4. サーバープリミティブ

Model Context Protocol (MCP) におけるサーバーは、3つの主要な <strong>プリミティブ</strong> を提供します。これらは、クライアント、ホスト、言語モデル間の豊かなやり取りを実現する基本要素です。プリミティブは、プロトコルを通じて利用可能なコンテキスト情報やアクションの種類を定義します。

MCPサーバーは、次の3つの主要なプリミティブを任意に組み合わせて公開できます。

#### リソース

<strong>リソース</strong> とは、AIアプリケーションにコンテキスト情報を提供するデータソースです。モデルの理解や意思決定を強化する静的または動的なコンテンツを表します。

- <strong>コンテキストデータ</strong>: AIモデルが利用するための構造化された情報やコンテキスト
- <strong>ナレッジベース</strong>: ドキュメントリポジトリ、記事、マニュアル、研究論文
- <strong>ローカルデータソース</strong>: ファイル、データベース、ローカルシステム情報  
- <strong>外部データ</strong>: API応答、Webサービス、リモートシステムのデータ
- <strong>動的コンテンツ</strong>: 外部条件に応じて更新されるリアルタイムデータ

リソースはURIで識別され、ディスカバリーには `resources/list` 、取得には `resources/read` メソッドが使われます。

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

これらのURIは例示用の識別子であり、該当システムへのアクセスリクエストではありません。
パラメーター付きリソースは、次を通じて通知されます `resources/templates/list`.
モデルのコンテキストに含めるリソースコンテンツは、ホストが選択します。

#### プロンプト

<strong>プロンプト</strong> とは、言語モデルとのやり取りを構成する再利用可能なテンプレートです。標準化された対話パターンやテンプレート化されたワークフローを提供します。

- <strong>テンプレートベースのやり取り</strong>: 事前に構成されたメッセージや会話のきっかけ
- <strong>ワークフローテンプレート</strong>: 一般的なタスクややり取りのために標準化された手順
- <strong>少数ショット例</strong>: モデルへの指示に使う例ベースのテンプレート
- <strong>ホストが選択する指示</strong>: ホストがモデルのコンテキストに含めるテンプレートです。サーバーがホストのシステム指示を上書きする手段ではありません
- <strong>動的テンプレート</strong>: 特定のコンテキストに合わせて調整されるパラメーター付きプロンプト

プロンプトは変数置換に対応しており、次を通じてディスカバリーできます `prompts/list` また、次を使って取得できます `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

これは説明用のテンプレートテキストであり、MCPのワイヤーメッセージでも必須の
補間構文でもありません。引数の置換はサーバーが実装し、
通常、ユーザーはホストを通じてプロンプトを選択します。

#### ツール

<strong>ツール</strong> とは、モデルが使用を提案できる実行可能な関数です。ホストがポリシーと同意を確認した後、MCPクライアントが呼び出しをサーバーに送信します。ツールはMCPエコシステムにおける「動詞」を表します。

- <strong>実行可能な関数</strong>: モデルが特定のパラメーターを指定して呼び出せる個別の操作
- <strong>外部システムとの統合</strong>: API呼び出し、データベースクエリ、ファイル操作、計算
- <strong>一意の識別情報</strong>: 各ツールには固有の名前、説明、パラメータースキーマがあります
- **構造化/I/O**: ツールは検証済みのパラメーターを受け取り、型付きの構造化された応答を返します
- <strong>アクション機能</strong>: モデルが現実世界でアクションを実行し、最新データを取得できるようにします

ツールのパラメーター検証にはJSON Schemaを使用し、次を通じてディスカバリーします `tools/list` また、次を介して実行します `tools/call`。ツールには追加のメタデータとして <strong>アイコン</strong> を含め、UIでの表示を改善することもできます。

<strong>ツールのアノテーション</strong>: ツールは動作に関するアノテーションをサポートします (例： `readOnlyHint`, `destructiveHint`) 意図された動作を説明するものです。これは信頼できないヒントであり、権限の付与でも安全性の証明でもありません。

この概念的なツール定義はプロトコルデータであり、SDKの登録呼び出しではありません。

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

サーバーは引数を検証し、省略された引数のデフォルト値を
実装内で適用します。JSON Schemaの `default` アノテーションは値を補いません。
MCPツールをモデルプロバイダー向けに変換する際は、
`inputSchema`を含む完全な `$defs`参照や合成キーワードも保持してください。
と `properties` だけからスキーマを `required`再構築してはいけません。プロバイダーが
スキーマ機能をサポートしていない場合は、制約を黙って破棄せず、その制限を報告してください。ホストも検証する場合でも、サーバー側の検証を維持してください。
詳しくは
最後にある [ツールスキーマのルール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## クライアントプリミティブ

Model Context Protocol (MCP), **では、クライアント** が、ホストアプリケーションに追加機能を要求するためのプリミティブを公開できます。これらのクライアント側プリミティブにより、AIモデルの機能やユーザーとのやり取りにアクセスできる、より豊かで対話的なサーバーを実装できます。

### Sampling

> **MCPで非推奨 `2026-07-28`:** 互換性のためにSamplingは引き続き利用できますが、
> 新しい実装ではLLMプロバイダーAPIを直接統合してください。
> 2027年7月28日以降にリリースされる最初の仕様改訂で、削除対象となる可能性があります。詳しくは
> を参照してください。
> [「MCPの変更点：2026-07-28仕様」](./mcp-2026-07-28.md).

**Sampling** を使うと、サーバーはクライアントのAIアプリケーションに言語モデルの補完を要求できます。このプリミティブにより、サーバーは独自のモデル依存関係を組み込まずにLLM機能を利用できます。

- <strong>モデルに依存しないアクセス</strong>: サーバーはLLM SDKを組み込んだりモデルアクセスを管理したりせずに、補完を要求できます
- **リクエストスコープのAI**: ホストのポリシーに従い、サーバーはサポート対象のクライアントリクエストの処理中に補完を要求できます
- **再帰的なLLMのやり取り**: サーバーが処理のためにAIの支援を必要とする複雑なシナリオをサポートします
- <strong>動的コンテンツの生成</strong>: ホストのモデルを使ってサーバーがコンテキストに応じた応答を作成できます
- <strong>ツール呼び出しのサポート</strong>: サーバーは `tools` と `toolChoice` のパラメーターを含めることで、Sampling中にクライアントのモデルがツールを呼び出せるようにできます

この改訂版では、互換性のためのSamplingは `sampling/createMessage` を
内に埋め込みます `InputRequiredResult`。独立したサーバーからクライアントへのRPCではありません。

### Roots

> **MCPで非推奨 `2026-07-28`:** 互換性のためにRootsは引き続き利用できますが、
> 新しい実装ではディレクトリやファイルを次の方法で渡してください
> ツールパラメーター、リソースURI、またはサーバー構成。ルートは、
> 2027年7月28日以降に公開される最初の仕様改訂で削除対象となります。
> 詳細は
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md).

<strong>ルート</strong> は、クライアントがサーバーに関連するファイルシステム上の
場所を特定するための標準化された方法を提供します。

- <strong>ファイルシステムのヒント</strong>: リクエストに関連するディレクトリやファイルを特定する
- <strong>認可とは別</strong>: アクセス権を付与したり、セキュリティ境界を強制したりするものではありません
- <strong>リクエストごとの機能</strong>: クライアントはリクエストメタデータでRootsのサポートを通知します
- **URIによる識別**: ルートは `file://` URIを使ってアクセス可能なディレクトリやファイルを識別します

MCPでは `2026-07-28`サーバーが `roots/list` を通じて、
`InputRequiredResult` サポート対象のクライアントリクエストを処理している間にリクエストします。クライアントは
元のリクエストを再試行する際にルートを返します。

### 情報提供要求

<strong>情報提供要求</strong> を使うと、サーバーはクライアントのインターフェースを通じて、ユーザーに追加情報や確認を求めることができます。

- <strong>ユーザー入力の要求</strong>: ツール実行に必要な場合、サーバーは追加情報を求めることができます
- <strong>確認ダイアログ</strong>: 機密性の高い操作や影響の大きい操作について、ユーザーの承認を求める
- <strong>対話型ワークフロー</strong>: サーバーが段階的なユーザー操作を作成できるようにする
- <strong>パラメーターの動的収集</strong>: ツール実行中に不足しているパラメーターや任意のパラメーターを収集する

情報提供要求では `elicitation/create` メソッドを
`InputRequiredResult` 使い、クライアントのインターフェースを通じてユーザー入力を収集します。
ホストは関連する情報提供要求機能を通知する必要があります。要求を拒否
またはキャンセルすることもでき、サーバーは再試行されると想定してはなりません。フォームによる情報提供要求で
パスワード、トークン、その他の機密認証情報を収集してはなりません。

**URLモードの情報提供要求**: サーバーは、帯域外のウェブ操作を要求できます。
ホストはユーザーが確認できるように遷移先を提示します。その操作を完了しても、
無関係なツール操作を実行する権限が与えられたことにはなりません。この
改訂では、クライアントは元のリクエストを再試行することで結果を把握します。
経由ではありません `notifications/elicitation/complete`.

### ロギング

> **MCPで非推奨 `2026-07-28`:** ロギングは引き続き利用できますが、
> 互換性のために残されています。新規実装では、stdioと `stderr` での
> 構造化されたオブザーバビリティにはOpenTelemetryを使用してください。ロギングは、
> 2027年7月28日以降に公開される最初の仕様改訂で削除対象となります。詳細は
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md).

<strong>ロギング</strong> を使うと、サーバーはデバッグ、監視、運用状況の可視化のために、構造化されたログメッセージをクライアントに送信できます。

- <strong>デバッグのサポート</strong>: トラブルシューティング用に詳細な実行ログをサーバーから提供できるようにする
- <strong>運用監視</strong>: ステータスの更新やパフォーマンス指標をクライアントに送信する
- <strong>エラー報告</strong>: エラーの詳細なコンテキストと診断情報を提供する
- <strong>監査証跡</strong>: サーバーの操作や判断を包括的に記録する

互換性のためのロギングには、 `io.modelcontextprotocol/logLevel` 内の
発生元リクエストにおける `_meta`が必要です。これがない場合、サーバーは
`notifications/message`. `logging/setLevel` は削除されました。診断
ログをstdioサーバーのstdoutに書き込まないでください。stdoutはプロトコルメッセージ専用です。

## MCPにおける情報の流れ

Model Context Protocol（ (）) は、ホスト、クライアント、サーバー、モデル間の構造化された情報の流れを定義します。この流れを理解すると、ユーザーリクエストがどのように処理され、外部のツールやデータがモデルの応答にどのように組み込まれるのかが明確になります。

- <strong>ホストがクライアントを作成</strong>
  ホストは、標準トランスポートであるstdioまたはStreamable HTTPを使って、サーバー用のプロトコルクライアントを作成します。カスタムトランスポートには明示的な合意が必要です。WebSocketは標準のMCPトランスポートではありません。

- <strong>バージョンと機能の検出</strong>
  クライアントは `server/discover` を呼び出して、サーバーがサポートするバージョンと機能を確認できます。すべてのリクエストにはバージョンとクライアント機能が `_meta`に含まれます。初期化ハンドシェイクによってセッションが確立されることはありません。

- <strong>ユーザーリクエスト</strong>  
  ユーザーはホストを操作します (（たとえば、プロンプトやコマンドを入力します）)。ホストがモデルとの会話を調整します。MCPクライアントがホストに取って代わったり、ホストに代わってモデルを呼び出したりすることはありません。

- <strong>リソースまたはツールの使用</strong>  
  - クライアントは、サーバーに追加のコンテキストやリソースを要求できます (（ファイル、データベースのエントリ、ナレッジベースの記事など）) 。これにより、モデルの理解を深めます。
  - モデルがツールの使用を提案した場合 (（データの取得や計算の実行など）)、クライアントが名前と引数をサーバーに送信する前に、ホストが権限と必要な承認を確認します。

- <strong>サーバーでの実行</strong>  
  サーバーはリソースまたはツールのリクエストを受け取り、必要な処理を実行します (（関数の実行、データベースへのクエリ、ファイルの取得など）)。そして、結果を構造化された形式でクライアントに返します。

- <strong>応答の生成</strong>  
  クライアントはプロトコルの結果をホストに返します。ホストはサーバーのコンテンツを信頼できないデータとして扱い、モデルとのやり取りに何を含めるかを判断します。

- <strong>結果の提示</strong>  
  ホストはモデルの応答と関連するツールまたはリソースの結果をユーザーに提示します。MCPはモデルプロバイダーのAPIやホストのユーザーインターフェースを標準化しません。

この情報の流れにより、MCPはモデルを外部のツールやデータソースにシームレスに接続し、高度で対話的かつコンテキストを認識するAIアプリケーションを支援します。

## プロトコルのアーキテクチャとレイヤー

MCPは、連携して完全な通信フレームワークを提供する、2つの異なるアーキテクチャレイヤーで構成されています。

### データレイヤー

「 <strong>データレイヤー</strong> 」は、MCPのコアプロトコルを **JSON-RPC 2.0** を基盤として実装します。このレイヤーでは、メッセージ構造、意味、やり取りのパターンを定義します。

#### 主な構成要素

- **JSON-RPC 2.0プロトコル**: すべての通信で、メソッド呼び出し、応答、通知に標準化されたJSON-RPC 2.0メッセージ形式を使用します
- <strong>バージョン管理と検出</strong>: リクエストごとにプロトコルバージョンとクライアント機能を宣言し、 `server/discover` サーバーのサポート状況を公開します
- <strong>サーバープリミティブ</strong>: ツール、リソース、プロンプトを通じて、サーバーがコア機能を提供できるようにします
- <strong>クライアント入力</strong>: ユーザーへの情報提供要求にはMRTRを使用します (追加情報の要求)に使用します。SamplingとRootsは、互換性のための機能として引き続き非推奨です
- <strong>通知</strong>: オプトインの変更通知サブスクリプションと、リクエストに関連する進捗通知を分離します

#### 主な機能

- <strong>プロトコルバージョンのネゴシエーション</strong>: 日付ベースのバージョン管理を使用します (YYYY-MM-DD) ことで互換性を確保します
- <strong>機能の検出</strong>: クライアントはサーバーの機能を検出し、各リクエストで自身の機能を宣言できます
- <strong>明示的なアプリケーション状態</strong>: 状態は、隠れたプロトコルセッションではなく、サーバーが発行したバスケットハンドルなどの通常の引数で指定します。ハンドルが認可の代わりになることはありません

### トランスポートレイヤー

「 <strong>トランスポートレイヤー</strong> 」は、MCP参加者間の通信チャネル、メッセージのフレーミング、認証を管理します。

#### サポートされるトランスポート方式

1. **STDIOトランスポート**:
   - 標準入力と/標準出力を使い、改行区切りのJSON-RPCで直接プロセス間通信を行います
   - HTTPリスナーを使わず、同じマシン上のローカルプロセスでの利用に適しています
   - ローカルMCPサーバーの実装で一般的に使用されます

2. **Streamable HTTPトランスポート**:
   - クライアントからサーバーへのメッセージにHTTP POSTを使用します  
   - JSONまたはリクエスト単位のServer-Sent Events（ (SSE) ）応答のいずれかを返します。これはHTTP経由のイベントストリームであり、HTTPクライアントはどちらにも対応する必要があります
   - ネットワークを介したリモートサーバーとの通信を可能にします
   - 保護されたリモートサーバーには、MCPのOAuth認可仕様を使用します
   - 単独のGETイベントストリームはありません。オプトインされた変更通知にはPOSTの `subscriptions/listen` 応答ストリームを使用します

#### トランスポートの抽象化

トランスポートレイヤーは通信の詳細をデータレイヤーから抽象化するため、すべてのトランスポート方式で同じJSON-RPC 2.0メッセージ形式を使用できます。この抽象化により、アプリケーションはローカルサーバーとリモートサーバーをシームレスに切り替えられます。

### セキュリティに関する考慮事項

MCPの実装は、すべてのプロトコル操作にわたって安全で信頼できるやり取りを実現するため、いくつかの重要なセキュリティ原則を遵守する必要があります。

- <strong>ユーザーの同意と制御</strong>: データへのアクセスや操作の実行前に、ユーザーから明示的な同意を得る必要があります。直感的なユーザーインターフェースで活動内容を確認、承認できるようにし、共有するデータと許可する操作をユーザーが明確に制御できるようにしてください。

- <strong>データのプライバシー</strong>: ユーザーデータは明示的な同意がある場合にのみ公開し、適切なアクセス制御によって保護する必要があります。MCPの実装では、不正なデータ送信を防ぎ、すべてのやり取りを通じてプライバシーが保たれるようにしてください。

- <strong>ツールの安全性</strong>: 利用可能なツールとその呼び出しを見えるようにし、ユーザーが拒否できる状態を保ち、機密性の高い操作や重大な結果を伴う操作について確認してください。MCPはすべての呼び出しに個別の確認ダイアログを義務付けているわけではありません。ホストが呼び出しを承認した場合でも、サーバー側の認可は引き続き必要です。

これらは実装上の責任であり、単に
MCPを使用することで保証されるものではありません。HTTPでは、 `Origin`を検証し、ローカル開発用リスナーを
ループバックにバインドし、保護対象のリクエストを認証してください。詳しくは
[トランスポートのセキュリティ要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## コード例：主要な構成要素

以下の完全なstdioサーバーは、 `add` ツールを公開します。算術処理を使うことで、例を
決定論的にしています。天気API、認証情報、モデルプロバイダーのアカウントは不要です。
各SDKがフレーミング、検出、リクエストごとのメタデータ、結果のエンベロープを処理します。
MCP向けに構成されたクライアントを使用してください `2026-07-28`。 `initialize`専用クライアントではありません。
これらは参考実装であり、概念の
演習に必須ではありません。手順に沿ってセットアップするには、代わりに
[最初のサーバーのレッスン](../03-GettingStarted/01-first-server/README.md) を実行してください。
環境とテスト手順が用意されています。

### .NET：属性と依存性注入

.NET SDK 10を使い、コンソールプロジェクトを作成して、バージョンを固定したパッケージを追加します。

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

を `Program.cs` に置き換えます。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

を使ってビルドします。MCPクライアントが `dotnet build`を起動するように構成し、 `dotnet` と
コンパイル済みの `ConceptsServer.dll` を引数に指定します。コンパイル済みDLLを使用し、
ではなく `dotnet run` を使うことで、ビルド出力がstdoutを汚染しないようにします。
属性でツールを記述します。.NETの汎用ホストがツールを登録し、
サーバープロセスの終了処理を担います。.NETのこのホスティング抽象化は、レッスンの前半で説明したAIホストではありません。
このレッスンで前述したAIホストとは異なります。
明示的なプロトコルバージョンにより、レガシーな初期化は拒否されます。

出典： [C# SDK v2.4.0クイックスタート](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
および [プロトコルバージョンオプション](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：最新のサーバー機能

Java SDKでは、最新のプロトコルを
`io.modelcontextprotocol.modern`に分けています。ツール機能は、一覧取得操作
と名前による検索の両方を提供します。トランスポートは、初期化
ハンドシェイクなしでプロトコルを提供します。

JDK 25とMavenを使い、空のプロジェクトディレクトリを作成して、次のファイルを
`pom.xml` その中に配置します。

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

を作成し、 `src/main/java` プロジェクト内にディレクトリを作成して、これを
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

として保存します。

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

クラスをビルドし、実行時依存関係をコピーします。 `java` に `-cp`,
`target/classes;target/dependency/*`と `AddServer`を引数として指定するようにクライアントを構成し、プロジェクトの
ディレクトリを作業ディレクトリにします。LinuxとmacOSでは、クラスパスの区切り文字に `:` ではなく
`;` を使用します。この機能はハンドラーの実行前に引数を検証します。
を使って、 `start().block()` stdinが閉じるまでプロセスを実行し続けてください。

Javaプロジェクトをフレームワークベースで作成し、ビルド手順も確認するには、
[最初のサーバーのJavaソリューション](../03-GettingStarted/01-first-server/solution/java/README.md).
出典： [最新のstdioサーバーフィクスチャ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
および [検証済みのツール機能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型ヒントとデコレーター

Python 3.13.17と公式の `mcp` パッケージを使用してください。別の
サードパーティ製の `fastmcp` パッケージではありません。

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

をサポートする新しいpipを使ってインストールコマンドを実行するか、 `--python`または
を有効にして、 `.venv` を実行します。 `python -m pip install "mcp==2.3.0"`.
これを `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

として保存します。クライアントが仮想環境のPythonインタープリターを起動するように構成し、
絶対パスを指定してください。型ヒントによって引数スキーマが生成され、 `server.py` デコレーターによって関数が登録されます。このサーバーは最新のリクエストをサポートします。
SDKはレガシークライアントもサポートしているため、このレッスンで確認するときは、
を使用するようクライアントを明示的に構成してください。
`2026-07-28` を指定します。

出典： [Python SDK v2.3.0の最小サーバー](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
および [サーバー実装](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：スキーマとサーバーファクトリー

Node.js 26.14.0を使用します。空のディレクトリで、モジュール式サーバー
パッケージとZodをインストールします。

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

これを `server.mjs` (として保存します。 `.mjs` 拡張子を付けるとESモジュールが有効になります。):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

を起動するようにクライアントを構成し、 `node` 絶対 `server.mjs` パスを指定します。
`registerTool` 検証済みスキーマとその実装を関連付けます。
`serveStdio` 最新のサーバー動作を選択します。サーバーを直接
`StdioServerTransport` に接続するのは、このSDKではレガシーな方法です。バージョンを
に設定している場合でも同様です。 `legacy: "reject"` によって意図しないフォールバックを防ぎます。

出典： [TypeScript SDK v2.4.0 の登録例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
および [最新の stdio エントリーポイント](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 言語をまたいで同じ操作を試す

最新のクライアントをすでに設定している場合は、を送信し `server/discover`次に `tools/list`を呼び出します `add`
を指定して `{"a": 2, "b": 3}`。結果は次を表すはずです `5`。SDKによって
プリミティブな結果の扱いが異なる場合があるため、を確認し、存在する場合は `content` も
`structuredContent` 確認してください。すべてのSDKが同一のテキストを返すと仮定しないでください。
また、数値以外の引数も渡し、成功した合計を返すのではなく失敗することを確認してください。
ディスカバリーでサポートされているバージョンと実際のリクエストメタデータを調べてください。
プロセスが実行中というだけでは、どのプロトコルを提供しているかは分かりません。

4つのインラインサーバーはすべて stdio を使用し、クライアント入力を待ちます。通常のターミナルで実行しても、チャットの応答は表示されません。
標準出力はMCPメッセージ専用にし、診断情報には標準エラー出力を使用してください。
クライアントがサーバーを起動できない場合は、実行ファイルとスクリプトまたはDLLの絶対パス、作業ディレクトリ、インストールされているSDKのバージョンを確認してください。
ディスカバリーに失敗する場合は、
古い初期化ハンドシェイクではなく
を使用していることを確認してください。 `2026-07-28` サーバーが応答していると決めつけず、標準エラー出力を確認してください。ガイド付きのクライアントについては、
クライアントレッスン
を参照してください
[。](../03-GettingStarted/02-client/README.md).

## セキュリティと認可

MCPには、プロトコル全体でセキュリティと認可を管理するための、組み込みの概念や仕組みがいくつかあります。

1. <strong>ツールの権限制御</strong>:  
  クライアントは、リクエストやワークフローごとに、モデルが使用できるツールを指定できます。
  これによりモデルへの意図しない情報公開を減らせますが、サーバー側のアクセス制御にはなりません。
  サーバーは各リクエストで呼び出し元を個別に認可する必要があります。

2. <strong>認証</strong>:  
  保護されたリモートサーバーは、MCP OAuth認可仕様に従います。
  対象リソースに対するベアラートークンを検証し、
  認証 (誰が呼び出しているか) と認可 (何を実行できるか).

3. **を区別してください。**:  
  各ツールは想定される型と制約を定義し、サーバーは実行前に引数を検証する必要があります。
  スキーマ検証だけではインジェクションを防げません。
  実装では、パラメーター化されたデータベースクエリ、安全なサブプロセスAPI、明示的なパス境界を使用してください。
  」

4. <strong>レート制限</strong>:  
  不正利用を防ぎ、サーバーリソースを公平に利用できるようにするため、MCPサーバーはツール呼び出しやリソースアクセスにレート制限を実装できます。
  レート制限は、ユーザー、認証情報、操作ごと、または全体に適用できます。
  」

これらの仕組みを組み合わせることで、MCPは言語モデルを外部のツールやデータソースと統合するための安全な基盤を提供し、ユーザーと開発者にアクセスと利用のきめ細かな制御を可能にします。

## プロトコルメッセージと通信フロー

MCPの通信では、構造化された **JSON-RPC 2.0** メッセージを使用して、ホスト、クライアント、サーバー間の明確で信頼性の高いやり取りを実現します。プロトコルでは、操作の種類ごとに特定のメッセージパターンを定義しています。

### コアメッセージの種類

#### リクエストのメタデータとディスカバリー

- <strong>リクエストごとのメタデータ</strong>: すべての `2026-07-28` リクエストは自己完結しています。
  内のプロトコルバージョンとクライアント機能は `_meta` 必須です。クライアントの
  識別情報 (`clientInfo`) はSHOULDです。このコースのサンプルでは慣例として送信し、これがなくてもリクエストを受け入れます。これら3つはいずれも自己申告された
  クライアントの主張であり、認証ではありません。
  これらを根拠にリクエストを認可してはいけません。
  の `identity-is-optional` ステップでは
  [3.17のワイヤートランスクリプト](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  をテストします。
- **`server/discover` リクエスト**: クライアントが必要とする場合に、サポート対象のプロトコルバージョン、サーバーの
  識別情報、機能、拡張機能を取得します。
- **Streamable HTTPのヘッダー**: HTTPリクエストには `MCP-Protocol-Version` と
  `Mcp-Method`; `tools/call`, `resources/read`が含まれ、さらに `prompts/get` も含まれます。これは本文の
  `Mcp-Name`またはリソースの `name` と一致します。 `uri`プロトコルヘッダーは
  本文のバージョンメタデータと一致する必要があります。

」 `initialize`/`notifications/initialized` ハンドシェイクとプロトコルレベルのセッションIDは
以前のプロトコル改訂版に属し、MCPの一部ではありません `2026-07-28`.

#### ディスカバリーメッセージ

- **`tools/list` リクエスト**: サーバーで利用可能なツールを検出します
- **`resources/list` リクエスト**: 利用可能なリソースを一覧表示します (データソース)
- **`prompts/list` リクエスト**: 利用可能なプロンプトテンプレートを取得します

#### 実行メッセージ

- **`tools/call` リクエスト**: 指定されたパラメーターで特定のツールを実行します
- **`resources/read` リクエスト**: 特定のリソースからコンテンツを取得します
- **`prompts/get` リクエスト**: 任意のパラメーターを指定してプロンプトテンプレートを取得します

#### クライアント側の入力リクエスト

- **`elicitation/create`**: サーバーがクライアントを通じてユーザー入力を要求します
  クライアントリクエストの処理中に使用するインターフェースです。
- **`sampling/createMessage`**: LLM補完のための非推奨のサーバーリクエストです。
- **`roots/list`**: クライアントのファイルシステムルートを取得するための、非推奨のサーバーリクエストです。

」では `2026-07-28`、サーバーからクライアントへの入力リクエストには、
`InputRequiredResult` 永続的なセッションに依存しない

#### 通知メッセージ

変更通知には、サポート対象の `subscriptions/listen` リクエストと
対応するオプトインフィルター、および確認応答が必要です。すべての接続クライアントに
ブロードキャストされるわけではありません。

- **`notifications/tools/list_changed`**: サーバーがツールの変更をクライアントに通知します
- **`notifications/resources/list_changed`**: サーバーがリソースの変更をクライアントに通知します  
- **`notifications/prompts/list_changed`**: サーバーがプロンプトの変更をクライアントに通知します

リクエストスコープの `notifications/progress` には、クライアントからの進捗トークンが必要であり
、変更サブスクリプションのストリームではなく、元のリクエストに関連付けられたままです。
キャッシュ可能なディスカバリー、一覧表示、リソース読み取りの完了結果には
が必要です `ttlMs` および `cacheScope`。公開されている
鮮度を守り、単にユーザー単位ではなく認可コンテキストごとにプライベートキャッシュを分離してください。
MRTRの中間結果や、
`inputResponses` または `requestState`を含む再試行の結果はキャッシュしないでください。
[サブスクリプション](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
と [キャッシュ](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### メッセージ構造

すべてのMCPメッセージは、次の要素を含むJSON-RPC 2.0形式に従います。

- <strong>リクエストメッセージ</strong>: を含みます `id` および `method`最新のMCPリクエストでは、さらに `params._meta`も必須です。基本のJSON-RPCでは `params` 任意ですが、必須となります
- <strong>レスポンスメッセージ</strong>: を含みます `id` と、次のいずれかを含みます `result` または `error`  
- <strong>通知メッセージ</strong>: を含みます `method` および任意の `params` (なし `id` または応答が期待されます)

成功した結果オブジェクトにも `resultType`: `"complete"` 最終
結果の場合、または `"input_required"` MRTRの中間結果の場合が必要です。欠落した
`resultType` は、 `"complete"` 以前のプロトコル改訂版のサーバーからの場合に限り
として扱います。2026-07-28のサーバーは必ずこれを送信しなければなりません。クライアントは、認識できない
`resultType` 値を無効と判断しなければなりません。プロトコルエラーには
JSON-RPCの `error`が使用されます。一方、ツール実行の失敗は、完了した
ツール結果と `isError: true`で示される場合があります。どちらも成功した出力として扱わないでください。

この構造化された通信により、信頼性と追跡可能性、拡張性を備えたやり取りが実現し、リアルタイム更新、ツールの連鎖、堅牢なエラー処理などの高度なシナリオを支えます。

### Tasks拡張機能

MCP `2026-07-28`では、Tasksは実験的な
コア機能ではなく、公式の拡張機能です。再設計された `tasks/get`, `tasks/update`を使用し、
`tasks/cancel` ライフサイクルを備えています。 `tasks/list` は削除されました。実験的な
`2025-11-25` Tasks APIには、この拡張機能との後方互換性はありません。
[「MCPの変更点：2026-07-28仕様」](./mcp-2026-07-28.md).

**Tasksは** 結果の遅延取得と
状態追跡のための、永続的な実行ラッパーを提供します。

- <strong>長時間実行される操作</strong>: 負荷の高い計算、ワークフローの自動化、バッチ処理を追跡します
- <strong>遅延結果</strong>: タスクの状態をポーリングし、操作の完了後に結果を取得します
- <strong>状態追跡</strong>: 定義されたライフサイクル状態を通じてタスクの進捗を監視します
- <strong>複数ステップの操作</strong>: 複数のやり取りにまたがる複雑なワークフローをサポートします

Tasksは標準的なMCPリクエストをラップし、すぐには完了できない操作の非同期実行パターンを可能にします。

## 要点

- <strong>アーキテクチャ</strong>: MCPはクライアント・サーバーアーキテクチャを採用し、ホストがサーバーへの複数のクライアント接続を管理します
- <strong>参加者</strong>: エコシステムにはホスト (AIアプリケーション)、クライアント (プロトコルコネクター)、サーバー (機能プロバイダー)
- <strong>トランスポートの仕組み</strong>: 通信はstdio (ローカル) およびStreamable
  HTTP (リモート); `2026-07-28` をサポートし、単独のGETイベントストリームは廃止されています
- <strong>コアプリミティブ</strong>: サーバーはツール (実行可能な関数)、リソース (データソース)、プロンプト (テンプレート)
- <strong>を公開します</strong>: クライアントプリミティブ
  Elicitationはユーザー入力をサポートします。一方、SamplingとRootsは非推奨の互換機能としてのみ保持されています
- <strong>拡張機能</strong>: 公式のTasks拡張機能は、長時間実行される操作のための永続的な実行
  ラッパーを提供します
- <strong>プロトコルの基盤</strong>: 日付ベースのバージョニングを使用し、JSON-RPC 2.0上に構築されています
  (現在： `2026-07-28`)
- <strong>リアルタイム機能</strong>: オプトイン方式の変更サブスクリプションと、リクエストスコープの進捗通知をサポートします
- <strong>セキュリティ優先</strong>: 明示的なユーザー同意、データプライバシーの保護、安全なトランスポートが中核要件です

## 演習

何もインストールせずに練習しましょう。

1. ユーザーがアシスタントに2と3の加算を依頼しました。このシナリオにおけるホスト、クライアント、サーバー、
   ツール、入力、結果を特定してください。
2. 重要なツール呼び出しの前に、ホストが行うべきことを1つ挙げてください。
3. 自分の分野で役立つツールを設計してください。名前、入力パラメーター、
   期待される出力、モデルがそのツールを提案しそうな状況を書いてください。

**回答を確認する:** アシスタントアプリケーションがホストで、そのMCPコンポーネント
がクライアント、計算プログラムがサーバーです。その `add` ツールは
を受け取り、 `2` と `3` を返します `5`。ホストは、機微な操作や重大な操作の場合、その内容を表示して確認を求める必要があります。
サーバーもリクエストを認可しなければなりません。
独自のツールの回答はさまざまです。

---

## 次のステップ

続けて [2026-07-28改訂版](./mcp-2026-07-28.md) を読み、
現在のリクエストモデルを理解し、古い例を見分けましょう。その後、
[最初のサーバー](../03-GettingStarted/01-first-server/README.md)を作成します。
[セキュリティレッスン](../02-Security/README.md) は、導入のハンズオン
学習順序の次に続きます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->