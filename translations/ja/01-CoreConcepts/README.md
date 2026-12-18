# MCPの基本概念：ホスト、クライアント、サーバー

**前へ:** [MCP入門](../00-Introduction/README.md) ·
**次へ:** [2026-07-28版](./mcp-2026-07-28.md)

このレッスンの対象仕様は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCPの基本概念](../../../translated_images/ja/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

上の画像を選択すると、任意のレッスン動画を視聴できます。動画では
以前のプロトコル改訂版が紹介される場合があります。現在のリクエストモデルについては、このレッスンを参照してください。

この [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
は、アプリケーションが外部ツールやデータに接続するための標準的な方法を提供します。
大規模言語モデル (LLM) はツールの使用を提案できますが、
リクエストを送信するかどうか、また何を共有するかはアプリケーションが決定します。

**前提知識:** まず [入門](../00-Introduction/README.md)をお読みください。プログラミング環境やアカウント、
MCPの事前知識は、概念を学ぶための演習に必要ありません。
。

**所要時間:** セットアップとダウンロードを除き、20～40分です。
アーキテクチャ、サーバープリミティブ、情報の流れ、重要なポイントを読み、
演習を完了してください。プロトコルの詳細や言語固有のコードは
任意の参考資料です。最初のサーバーレッスンの後に戻って確認してください。

## 知っておきたい用語

- **プロトコル:** メッセージを交換するために合意されたルール。
- **ホスト:** 使用するアプリケーション。その <strong>クライアント</strong> がMCPメッセージを
  <strong>サーバー</strong>, （機能を提供するプログラム）に送信します。
- **トランスポート:** メッセージの伝送方法。標準入力/出力 (stdio) は
  ローカルプロセスを接続します。Streamable HTTPはHTTP経由でメッセージを送信します。
- **JSON-RPC:** JSONで記述されたリクエストとレスポンスの形式。
  <strong>スキーマ</strong> は、ツール入力などのデータの構造と制約を記述します。
- **ケイパビリティ:** サポートされている機能。 <strong>ディスカバリー</strong> により、クライアントは
  サーバーがサポートする機能を把握できます。 **URI** はリソースを識別するためのものです。
- **複数ラウンドトリップのリクエスト (MRTR):** とは、サーバーが
  入力が必要な結果を返し、クライアントが要求された入力を添えて再試行できるリクエストです。

## 主な学習目標

このレッスンを終えると、次のことができるようになります。

- MCPのクライアント・サーバーアーキテクチャを理解する。
- ホスト、クライアント、サーバーの役割と責任を特定する。
- MCPを柔軟な統合レイヤーにする主要な機能を分析する。
- MCPエコシステム内で情報がどのように流れるかを学ぶ。
- 安全なツールリクエストについて説明し、例を使って理解度を確認する。

## MCPアーキテクチャ：詳しく見る

MCPエコシステムはクライアント・サーバーモデルを基盤としています。このモジュール構造により、AIアプリケーションはツール、データベース、API、コンテキストリソースを効率的に利用できます。このアーキテクチャを主要な構成要素に分けて見ていきましょう。

MCPの中核は、ホストアプリケーションが複数のサーバーに接続できるクライアント・サーバーアーキテクチャです。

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
  サーバーとの間で維持します。MCPの `2026-07-28` リクエストは、単一の永続的な
  接続やセッションに依存しません
- **MCPサーバー**: 標準化されたModel Context Protocolを通じて、それぞれ特定の機能を公開する軽量プログラム
- <strong>ローカルデータソース</strong>: MCPサーバーが安全にアクセスできる、コンピューター上のファイル、データベース、サービス
- <strong>リモートサービス</strong>: インターネット経由で利用可能な外部システム。MCPサーバーはAPIを通じて接続できます。

MCP仕様は、日付ベースのバージョン管理を採用した進化中の標準です。
(YYYY-MM-DD形式)。現在の安定版プロトコルのバージョンは **2026-07-28**
(2026年12月3日時点で確認)。詳細は
[2026-07-28プロトコル仕様](https://modelcontextprotocol.io/specification/2026-07-28/).

> **現行リリース:** MCP `2026-07-28` では、
> ハンドシェイクとプロトコルレベルの `initialize` セッションIDを削除し、トランスポート層をステートレスにしています。また、Extensionsフレームワークを正式化し、
> Roots、Sampling、Loggingを非推奨として、より新しいパターンに置き換えています。
> 詳細は、
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md)
> をご覧ください。解説と移行ガイダンスを掲載しています。以下の任意のコード例は
> を対象としており `2026-07-28`、リリースレッスンでは過去版との比較であることを明記しています。

### 1. ホスト

Model Context Protocol（ (MCP), **）におけるホスト** は、ユーザーがプロトコルを操作するための主要なインターフェースとなるAIアプリケーションです。ホストは、サーバーごとに1つの論理的なクライアント関係を持つ専用クライアントを通じて、複数のMCPサーバーを調整します。ホストの例：

- **AIアプリケーション**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開発環境</strong>: MCP統合機能を備えたIDEやコードエディター  
- <strong>カスタムアプリケーション</strong>: 目的に応じて構築されたAIエージェントやツール

<strong>ホスト</strong> は、AIモデルとのやり取りを調整するアプリケーションです。ホストは次のことを行います。

- **AIモデルのオーケストレーション**: LLMを実行または利用して応答を生成し、AIワークフローを調整する
- <strong>クライアント関係の管理</strong>: ホストが使用するMCPサーバーごとに、MCPクライアントを1つ作成して管理する
  サーバーを管理する
- <strong>ユーザーインターフェースの制御</strong>: 会話の流れ、ユーザーとのやり取り、応答の表示を処理する  
- <strong>セキュリティの適用</strong>: 権限、セキュリティ制約、認証を制御する
- <strong>ユーザーの同意の管理</strong>: データ共有とツール実行に対するユーザーの承認を管理する

### 2. クライアント

<strong>クライアント</strong> は、特定のMCPサーバー向けにホストが作成するプロトコルコンポーネントです。
これは論理上の1対1の関係であり、
永続的なネットワーク接続を必須とするものではありません。MCPでは `2026-07-28`、各リクエストは
自己完結しており、任意のサーバーインスタンスで処理できます。

<strong>クライアント</strong> は、ホストアプリケーション内の接続コンポーネントです。クライアントは次のことを行います。

- <strong>プロトコル通信</strong>: 次のようなJSON-RPC 2.0リクエストを送信する `tools/call`, `resources/read`および `prompts/get`。ユーザーのチャットメッセージ自体はMCPリクエストではありません
- <strong>ケイパビリティの検出</strong>: を使って `server/discover` サーバーがサポートする
  プロトコルバージョン、ケイパビリティ、拡張機能を把握する
- <strong>ツールの実行</strong>: ホストによって許可されたツール呼び出しを送信し、その結果をホストに返す
- <strong>リアルタイム更新</strong>: サポートされている変更通知を、 `subscriptions/listen`
- <strong>レスポンスの処理</strong>: プロトコルの結果をデコードする。モデルやユーザーインターフェースに何を渡すかはホストが決定する

### 3. サーバー

<strong>サーバー</strong> は、MCPクライアントにコンテキスト、ツール、機能を提供するプログラムです。ローカルで実行することも (ホストと同じコンピューター上で) リモートで実行することもできます (外部プラットフォーム上で)。サーバーはクライアントのリクエストを処理し、構造化された応答を提供します。標準化されたModel Context Protocolを通じて、特定の機能を公開します。

<strong>サーバー</strong> は、コンテキストや機能を提供するサービスです。サーバーは次のことを行います。

- <strong>機能の登録</strong>: 利用可能なプリミティブを登録して公開する (（リソース、プロンプト、ツール）) クライアントに対して
- <strong>リクエストの処理</strong>: クライアントからのツール呼び出し、リソースリクエスト、プロンプトリクエストを受け取り、実行する
- <strong>コンテキストの提供</strong>: モデルの応答を充実させるため、コンテキスト情報やデータを提供する
- <strong>状態の管理</strong>: 必要に応じてリクエスト内で渡される明示的なハンドルを使い、アプリケーションの状態を維持する
  。MCPには `2026-07-28` プロトコルレベルのセッションはありません
- <strong>リアルタイム通知</strong>: を通じてオプトインしたクライアントにのみ変更通知を送信する `subscriptions/listen`。リクエスト関連の進捗は、元のリクエストのレスポンスストリーム内にとどまります

誰でもサーバーを開発して、専門的な機能によってモデルの能力を拡張できます。また、ローカルとリモートの両方の配置形態をサポートします。

### 4. サーバープリミティブ

Model Context Protocol（ (MCP) ）のサーバーは、豊かな相互作用の基礎となる3つの中核的な <strong>プリミティブ</strong> を提供します。これらのプリミティブは、クライアント、ホスト、言語モデル間のやり取りを構成する基本要素です。プロトコルを通じて利用できるコンテキスト情報やアクションの種類を定義します。

MCPサーバーは、次の3つの中核プリミティブを任意に組み合わせて公開できます。

#### リソース

<strong>リソース</strong> は、AIアプリケーションにコンテキスト情報を提供するデータソースです。モデルの理解や意思決定を支援する静的または動的なコンテンツを表します。

- <strong>コンテキストデータ</strong>: AIモデルが利用するための構造化情報とコンテキスト
- <strong>ナレッジベース</strong>: ドキュメントリポジトリ、記事、マニュアル、研究論文
- <strong>ローカルデータソース</strong>: ファイル、データベース、ローカルシステム情報  
- <strong>外部データ</strong>: APIレスポンス、ウェブサービス、リモートシステムのデータ
- <strong>動的コンテンツ</strong>: 外部の状況に応じて更新されるリアルタイムデータ

リソースはURIで識別され、次の方法で検出でき、 `resources/list` 次の方法で取得できます。 `resources/read` メソッド：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

これらのURIは説明用の識別子であり、該当システムへのアクセスリクエストではありません。
パラメーター付きリソースは、次の方法で通知されます。 `resources/templates/list`.
モデルのコンテキストに含めるリソースの内容は、ホストが選択します。

#### プロンプト

<strong>プロンプト</strong> は、言語モデルとのやり取りを構成する再利用可能なテンプレートです。標準化された対話パターンとテンプレート化されたワークフローを提供します。

- <strong>テンプレートベースの対話</strong>: 事前に構成されたメッセージや会話のきっかけ
- <strong>ワークフローテンプレート</strong>: 一般的なタスクや対話の標準化された手順
- <strong>少数ショットの例</strong>: モデルへの指示に使う例ベースのテンプレート
- <strong>ホストが選択する指示</strong>: ホストがモデルのコンテキストに含められるテンプレート。サーバーがホストのシステム指示を上書きする手段ではありません
- <strong>動的テンプレート</strong>: 特定のコンテキストに応じて調整されるパラメーター付きプロンプト

プロンプトは変数置換に対応し、次の方法で検出できます。 `prompts/list` 次の方法で取得できます。 `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

これは説明用のテンプレートテキストであり、MCPのワイヤーメッセージでも必須の
補間構文でもありません。サーバーが引数の置換を実装し、ユーザーは
通常、ホストを通じてプロンプトを選択します。

#### ツール

<strong>ツール</strong> は、モデルが使用を提案できる実行可能な関数です。ホストがポリシーと同意を確認した後、MCPクライアントが呼び出しをサーバーに送信します。ツールはMCPエコシステムの「動詞」にあたります。

- <strong>実行可能な関数</strong>: モデルが特定のパラメーターを指定して呼び出せる個別の操作
- <strong>外部システムとの統合</strong>: API呼び出し、データベースクエリ、ファイル操作、計算
- <strong>一意の識別情報</strong>: 各ツールには固有の名前、説明、パラメータースキーマがある
- **構造化I/O**: ツールは検証済みパラメーターを受け取り、構造化された型付きの応答を返す
- <strong>アクション機能</strong>: モデルが現実世界のアクションを実行し、ライブデータを取得できるようにする

ツールのパラメーター検証にはJSON Schemaを使います。ツールは次の方法で検出され、 `tools/list` 次の方法で実行されます。 `tools/call`また、ツールには <strong>アイコン</strong> を追加のメタデータとして含め、UIでの表示を改善できます。

<strong>ツールの注釈</strong>: ツールは動作に関する注釈に対応しています (例： `readOnlyHint`, `destructiveHint`) これらは意図された動作を説明するものです。信頼できないヒントであり、権限付与や安全性の証明ではありません。

この概念上のツール定義はプロトコルデータであり、SDKの登録呼び出しではありません。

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
実装内で適用します。JSON Schemaの `default` 注釈によって値が補完されるわけではありません。
MCPツールをモデルプロバイダー向けに変換する場合は、
`inputSchema`を含む完全なスキーマを保持してください。 `$defs`、参照、合成キーワードも含めます。
単に `properties` と `required`から再構築してはいけません。プロバイダーが
スキーマ機能に対応していない場合は、その制限を報告し、黙って制約を削除しないでください。ホスト側でも検証する場合を含め、サーバー側の検証を維持してください。
。
最後の [ツールスキーマのルール](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## クライアントプリミティブ

Model Context Protocol（ (MCP), **）では、クライアント** がプリミティブを公開し、サーバーがホストアプリケーションに追加機能を要求できるようにします。これらのクライアント側プリミティブを使うと、AIモデルの機能やユーザーとのやり取りにアクセスできる、より豊かで対話的なサーバーを実装できます。

### Sampling

> **MCPでは非推奨 `2026-07-28`:** Samplingは互換性のために引き続き利用できますが、
> 新しい実装ではLLMプロバイダーAPIと直接統合してください。
> 2027年7月28日以降に公開される最初の仕様改訂で削除される可能性があります。
> 詳細は
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md).

**Sampling** を使うと、サーバーはクライアントのAIアプリケーションに言語モデルの補完を要求できます。このプリミティブにより、サーバーは独自のモデル依存関係を組み込まずにLLM機能を利用できます。

- <strong>モデルに依存しないアクセス</strong>: サーバーはLLM SDKを含めたりモデルアクセスを管理したりせずに、補完を要求できる
- **リクエスト単位のAI**: ホストのポリシーに従い、サーバーはサポート対象のクライアントリクエストを処理している間に補完を要求できる
- **再帰的なLLM対話**: サーバーが処理のためにAIの支援を必要とする複雑なシナリオに対応する
- <strong>動的コンテンツ生成</strong>: ホストのモデルを使って、サーバーがコンテキストに応じた応答を作成できる
- <strong>ツール呼び出しのサポート</strong>: サーバーは次のものを含めることができます。 `tools` および `toolChoice` パラメーター。Sampling中にクライアントのモデルがツールを呼び出せるようにします

この改訂版では、互換性のためのSamplingは `sampling/createMessage` を
内に埋め込みます `InputRequiredResult`。サーバーからクライアントへの独立したRPCではありません。

### Roots

> **MCPでは非推奨 `2026-07-28`:** Rootsは互換性のために引き続き利用できますが、新しい実装では、ディレクトリやファイルを次の方法で渡してください。
> 。
> ツールのパラメーター、リソースURI、またはサーバー構成です。ルートは、
> 2027年7月28日以降に公開される最初の仕様改訂で削除対象になります。
> 次を参照してください：
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md).

<strong>ルート</strong> は、クライアントがサーバーに関連するファイルシステム上の場所を識別するための、標準化された方法を提供します。
：

- <strong>ファイルシステムのヒント</strong>: リクエストに関連するディレクトリとファイルを識別します
- <strong>認可とは別個</strong>: アクセス権を付与したり、セキュリティ境界を強制したりするものではありません
- <strong>リクエストごとの機能</strong>: クライアントはリクエストメタデータでRootsのサポートを通知します
- **URIによる識別**: ルートは `file://` URIを使って、アクセス可能なディレクトリとファイルを識別します

MCP `2026-07-28`では、サーバーは `roots/list` を介してリクエストします
`InputRequiredResult` サポート対象のクライアントリクエストの処理中に。クライアントは
元のリクエストを再試行する際にルートを返します。

### エリシテーション

<strong>エリシテーション</strong> を使うと、サーバーはクライアントのインターフェースを通じてユーザーに追加情報や確認を求められます。

- <strong>ユーザー入力のリクエスト</strong>: ツールの実行に必要な場合、サーバーは追加情報を求められます
- <strong>確認ダイアログ</strong>: 機密性の高い操作や影響の大きい操作について、ユーザーの承認を求めます
- <strong>対話型ワークフロー</strong>: サーバーが段階的なユーザーとの対話を作成できるようにします
- <strong>動的なパラメーター収集</strong>: ツールの実行中に不足しているパラメーターや任意のパラメーターを収集します

エリシテーションでは `elicitation/create` メソッドを使用して、
`InputRequiredResult` クライアントのインターフェース経由でユーザー入力を収集します。
ホストは該当するエリシテーション機能を通知する必要があります。ユーザーは拒否
またはキャンセルできます。サーバーは再試行が行われると想定してはなりません。フォームによるエリシテーション
では、パスワード、トークン、その他の機密性の高い認証情報を収集してはなりません。

**URLモードのエリシテーション**: サーバーは、帯域外のウェブ操作を要求できます。
ホストはユーザーが確認できるように遷移先を提示します。その操作を完了しても、
無関係なツール操作を実行するための認可にはなりません。この
改訂では、クライアントは元のリクエストを再試行して結果を取得します。
を介して取得するのではありません。 `notifications/elicitation/complete`.

### ロギング

> **MCPでは非推奨 `2026-07-28`:** ロギングは
> 互換性のために引き続き利用できますが、新しい実装では `stderr` stdioでは
> 構造化オブザーバビリティのためにOpenTelemetryを使用してください。ロギングは削除対象です。
> 2027年7月28日以降に公開される最初の仕様改訂で削除対象になります。次を参照してください：
> [MCPの変更点：2026-07-28仕様](./mcp-2026-07-28.md).

<strong>ロギング</strong> を使用すると、サーバーはデバッグ、監視、運用状況の把握のために、構造化ログメッセージをクライアントに送信できます。

- <strong>デバッグのサポート</strong>: トラブルシューティングのため、サーバーが詳細な実行ログを提供できるようにします
- <strong>運用監視</strong>: ステータス更新とパフォーマンス指標をクライアントに送信します
- <strong>エラー報告</strong>: 詳細なエラーのコンテキストと診断情報を提供します
- <strong>監査証跡</strong>: サーバーの操作と判断に関する包括的なログを作成します

互換性ロギングでは、 `io.modelcontextprotocol/logLevel` を
元のリクエストの `_meta`に含める必要があります。これがない場合、サーバーは
`notifications/message`. `logging/setLevel` を出力してはなりません。診断
ログをstdioサーバーのstdoutに書き込まないでください。stdoutはプロトコルメッセージ用に予約されています。

## MCPにおける情報の流れ

Model Context Protocol（ (MCP) ）は、ホスト、クライアント、サーバー、モデル間の構造化された情報の流れを定義します。この流れを理解すると、ユーザーのリクエストがどのように処理され、外部ツールやデータがモデルの応答にどのように統合されるかが明確になります。

- <strong>ホストがクライアントを作成</strong>
  ホストは、標準トランスポートであるstdioまたはStreamable HTTPを使って、サーバー用のプロトコルクライアントを作成します。カスタムトランスポートには明示的な合意が必要です。WebSocketは標準のMCPトランスポートではありません。

- <strong>バージョンと機能の検出</strong>
  クライアントは `server/discover` を呼び出して、サーバーがサポートするバージョンと機能を確認できます。すべてのリクエストには、バージョンとクライアント機能が `_meta`に含まれます。セッションを確立する初期化ハンドシェイクはありません。

- <strong>ユーザーのリクエスト</strong>  
  ユーザーはホストと対話します (（例：プロンプトやコマンドを入力します）)。ホストがモデルとの会話を調整します。MCPクライアントがホストに取って代わったり、ホストに代わってモデルを呼び出したりすることはありません。

- <strong>リソースまたはツールの使用</strong>  
  - クライアントは、サーバーに追加のコンテキストやリソースを要求することがあります (（ファイル、データベースの項目、ナレッジベースの記事など）) 。これにより、モデルの理解を深めます。
  - モデルがツールの使用を提案した場合 (（データの取得や計算の実行など）)ホストは、クライアントが名前と引数をサーバーに送信する前に、権限と必要な承認を確認します。

- <strong>サーバーの実行</strong>  
  サーバーはリソースまたはツールのリクエストを受信し、必要な処理を実行します (（関数の実行、データベースへのクエリ、ファイルの取得など）)。そして、結果を構造化形式でクライアントに返します。

- <strong>応答の生成</strong>  
  クライアントはプロトコルの結果をホストに返します。ホストはサーバーのコンテンツを信頼できないデータとして扱い、モデルとのやり取りに含める内容を判断します。

- <strong>結果の提示</strong>  
  ホストは、モデルの応答と関連するツールまたはリソースの結果をユーザーに提示します。MCPは、モデルプロバイダーのAPIやホストのユーザーインターフェースを標準化しません。

この流れにより、MCPはモデルを外部ツールやデータソースにシームレスに接続し、高度で対話的かつコンテキストを認識するAIアプリケーションをサポートできます。

## プロトコルのアーキテクチャとレイヤー

MCPは、完全な通信フレームワークを提供するために連携する、2つの異なるアーキテクチャレイヤーで構成されます。

### データレイヤー

は、 <strong>データレイヤー</strong> で中核となるMCPプロトコルを実装し、基盤として **JSON-RPC 2.0** を使用します。このレイヤーは、メッセージ構造、意味、やり取りのパターンを定義します。

#### 中核コンポーネント

- **JSON-RPC 2.0プロトコル**: すべての通信で、メソッド呼び出し、応答、通知に標準化されたJSON-RPC 2.0メッセージ形式を使用します
- <strong>バージョン管理と検出</strong>: リクエストごとにプロトコルバージョンとクライアント機能を宣言します。 `server/discover` サーバーのサポート状況を公開します
- <strong>サーバープリミティブ</strong>: サーバーがツール、リソース、プロンプトを通じて中核機能を提供できるようにします
- <strong>クライアント入力</strong>: ユーザーのエリシテーションにはMRTRを使用します (追加の入力を求めます)。SamplingとRootsは、互換性のための機能として引き続き非推奨です
- <strong>通知</strong>: オプトインの変更サブスクリプションと、リクエスト関連の進捗を分離します

#### 主な機能

- <strong>プロトコルバージョンのネゴシエーション</strong>: 日付ベースのバージョン管理（ (YYYY-MM-DD) ）を使用して互換性を確保します
- <strong>機能の検出</strong>: クライアントは各リクエストでサーバーの機能を検出し、自身の機能を宣言できます
- <strong>明示的なアプリケーション状態</strong>: 状態は、隠れたプロトコルセッションではなく、サーバーが発行したバスケットハンドルなどの通常の引数で指定します。ハンドルが認可に取って代わることはありません

### トランスポートレイヤー

は、 <strong>トランスポートレイヤー</strong> で、MCP参加者間の通信チャネル、メッセージのフレーミング、認証を管理します。

#### サポートされるトランスポート機構

1. **STDIOトランスポート**:
   - 標準入力と/標準出力を使い、改行区切りのJSON-RPCでプロセス間通信を行います
   - HTTPリスナーを使わず、同じマシン上のローカルプロセス間での使用に適しています
   - ローカルMCPサーバーの実装でよく使われます

2. **Streamable HTTPトランスポート**:
   - クライアントからサーバーへのメッセージにはHTTP POSTを使用します  
   - JSONまたはリクエスト単位のServer-Sent Events（ (SSE) ）応答を返します。これはHTTP上のイベントストリームであり、HTTPクライアントはどちらの形式にも対応する必要があります
   - ネットワークを介したリモートサーバー通信を可能にします
   - 保護されたリモートサーバーには、MCPのOAuth認可仕様を使用します
   - 単独のGETイベントストリームはありません。オプトインされた変更にはPOSTの `subscriptions/listen` 応答ストリームを使用します

#### トランスポートの抽象化

トランスポートレイヤーは通信の詳細をデータレイヤーから抽象化するため、すべてのトランスポート機構で同じJSON-RPC 2.0メッセージ形式を使用できます。この抽象化により、アプリケーションはローカルサーバーとリモートサーバーをシームレスに切り替えられます。

### セキュリティ上の考慮事項

MCPの実装は、すべてのプロトコル操作を通じて安全で信頼できるやり取りを実現するため、いくつかの重要なセキュリティ原則に従う必要があります。

- <strong>ユーザーの同意と制御</strong>: データへのアクセスや操作の実行に先立ち、ユーザーから明示的な同意を得る必要があります。共有するデータや許可する操作をユーザーが明確に制御できるようにし、活動を確認して承認するための直感的なユーザーインターフェースを用意してください。

- <strong>データのプライバシー</strong>: ユーザーデータは明示的な同意を得た場合にのみ公開し、適切なアクセス制御で保護する必要があります。MCPの実装では、不正なデータ送信を防ぎ、すべてのやり取りを通じてプライバシーが保たれるようにしてください。

- <strong>ツールの安全性</strong>: 利用可能なツールとその呼び出しを見えるようにし、ユーザーが拒否できるようにするとともに、機密性の高い操作や重大な結果をもたらす操作では確認を求めてください。MCPは、すべての呼び出しに個別の確認ダイアログを義務付けているわけではありません。ホストが呼び出しを承認した場合でも、サーバー側の認可は必要です。

これらは実装上の責任であり、単に
MCPを使うだけで保証されるものではありません。HTTPでは、 `Origin`を検証し、ローカル開発用のリスナーを
ループバックにバインドして、保護されたリクエストを認証してください。
[トランスポートのセキュリティ要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## コード例：主要コンポーネント

これらの完全なstdioサーバーは、 `add` ツールを公開します。算術処理によって、例は
決定論的です。天気API、認証情報、モデルプロバイダーのアカウントは必要ありません。
各SDKは、フレーミング、検出、リクエストごとのメタデータ、結果のエンベロープを処理します。
MCP用に構成されたクライアントを使用してください `2026-07-28`。 `initialize`専用クライアントではなく。
これらは参照実装であり、概念的な
演習の前提条件ではありません。手順に沿ってセットアップするには、
[最初のサーバーのレッスン](../03-GettingStarted/01-first-server/README.md) を実行してください。
環境とテストのワークフローが用意されています。

### .NET：属性と依存性注入

.NET SDK 10を使い、コンソールプロジェクトを作成して、バージョンを固定したパッケージを追加します。

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

を次の内容に置き換えます `Program.cs` ：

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

を使ってビルドします `dotnet build`。MCPクライアントが `dotnet` を
コンパイル済みの `ConceptsServer.dll` パスを引数として起動するように構成してください。コンパイル済みDLLを使い、
ではなく `dotnet run` 使用して、ビルド出力でstdoutが汚染されないようにします。
属性がツールを記述し、.NETの汎用ホストが登録を行い、
サーバープロセスの終了を管理します。この.NETホスティング抽象化は、
レッスンの前半で説明したAIホストではありません。
プロトコルバージョンを明示することで、従来の初期化を拒否します。

出典： [C# SDK v2.4.0クイックスタート](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
および [プロトコルバージョンのオプション](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：最新のサーバー機能

Java SDKでは、最新のプロトコルを
`io.modelcontextprotocol.modern`に分割しています。ツール機能は、一覧取得操作
と名前検索の両方を提供します。トランスポートは初期化
ハンドシェイクなしでプロトコルを提供します。

JDK 25とMavenを使い、空のプロジェクトディレクトリを作成して、これを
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

を作成します `src/main/java` プロジェクト内にディレクトリを作成し、これを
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

として保存します。クラスをビルドし、実行時依存関係をコピーします。

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

クライアントが `java` を引数付きで起動するように構成し、 `-cp`,
`target/classes;target/dependency/*`および `AddServer`を指定して、プロジェクトの
ディレクトリを作業ディレクトリとして使用します。LinuxとmacOSでは、クラスパス区切り文字として `:` ではなく
`;` を使います。この機能はハンドラーの実行前に引数を検証します。
を使って、 `start().block()` が閉じるまでプロセスを実行状態に保ちます。

フレームワークを使ったJavaプロジェクトとビルド手順については、
[最初のサーバーを作るJavaソリューション](../03-GettingStarted/01-first-server/solution/java/README.md).
出典： [最新のstdioサーバーのフィクスチャ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
および [検証済みのツール機能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型ヒントとデコレーター

Python 3.13.17と公式の `mcp` パッケージを使用してください。別の
サードパーティ製の `fastmcp` パッケージではありません。

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

をサポートする新しいpipでインストールコマンドを実行するか、 `--python`または
を有効にして `.venv` を実行します `python -m pip install "mcp==2.3.0"`.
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

として保存します。クライアントが仮想環境のPythonインタープリターを起動するように構成してください
絶対パスを指定します。 `server.py` 型ヒントから引数スキーマが生成され、
デコレーターで関数が登録されます。このサーバーは最新のリクエストをサポートします。
SDKは従来のクライアントもサポートしているため、このレッスンで確認する際は
`2026-07-28` を明示的に指定してください。

出典： [Python SDK v2.3.0の最小サーバー](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
および [サーバー実装](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：スキーマとサーバーファクトリー

Node.js 26.14.0を使用します。空のディレクトリで、モジュラーサーバー
パッケージとZodをインストールします。

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

これを `server.mjs` (として保存します。 `.mjs` 拡張子を使うとESモジュールが有効になります):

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

クライアントが `node` 絶対パスを指定して `server.mjs` を起動するように構成してください。
`registerTool` で、検証済みのスキーマとその実装を関連付けます。
`serveStdio` は最新のサーバー動作を選択します。サーバーを直接
`StdioServerTransport` に接続する方法は、このSDKでは従来の方式です。バージョンが
構成されている場合も同様です。 `legacy: "reject"` によって意図しないフォールバックを防ぎます。

出典： [TypeScript SDK v2.4.0の登録例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
および [最新のstdioエントリーポイント](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 各言語で同じ操作を試す

最新のクライアントをすでに設定している場合は、 `server/discover`を送信し、次に `tools/list`を送信して、 `add`
を使って `{"a": 2, "b": 3}`。結果は `5`を表しているはずです。SDKによっては
プリミティブな結果のラップ方法が異なるため、 `content` また、存在する場合は
`structuredContent` を確認し、すべてのSDKが同一のテキストを返すと思い込まないでください。
数値以外の引数も送信し、成功した合計値が返されるのではなく、失敗することを確認してください。ディスカバリーでサポートされるバージョンと、実際のリクエスト
メタデータも確認してください。プロセスが実行中であるだけでは、どのプロトコルを提供しているかは証明できません。
メタデータ：実行中のプロセスだけでは、どのプロトコルを提供しているかは証明できません。

4つのインラインサーバーはいずれもstdioを使用し、クライアントからの入力を待ちます。これらを
通常のターミナルで実行しても、チャットの応答は表示されません。標準出力はMCPメッセージ専用にし、
診断情報には標準エラー出力を使用してください。クライアントがサーバーを起動できない場合は、実行ファイルとスクリプトまたはDLLの絶対パス、作業
ディレクトリ、インストールされているSDKのバージョンを確認してください。ディスカバリーに失敗する場合は、
クライアントが
を使用していることを確認してください。これは古い初期化ハンドシェイクではありません。 `2026-07-28` 古い初期化ハンドシェイクではなく
サーバーが実行中だからといって応答していると思い込まず、サーバーの標準エラー出力を確認してください。ガイド付きクライアントについては、
をご覧ください。
[クライアントのレッスン](../03-GettingStarted/02-client/README.md).

## セキュリティと認可

MCPには、プロトコル全体でセキュリティと認可を管理するための、組み込みの概念とメカニズムがいくつかあります。

1. <strong>ツールの権限制御</strong>:  
  クライアントは、各リクエストまたはワークフローでモデルが使用できるツールを指定できます。
  これによりモデルに対する意図しない公開を減らせますが、サーバー側のアクセス
  制御にはなりません。サーバーはリクエストごとに呼び出し元を独自に認可する必要があります。

2. <strong>認証</strong>:  
  保護されたリモートサーバーは、MCP OAuth認可仕様に準拠します。
  対象リソースに対するベアラートークンを検証し、
  認証 (誰が呼び出しているか) と認可 (何を実行できるか).

3. **を区別してください。**:  
  各ツールは想定される型と制約を定義し、サーバーは実行前に
  引数を検証する必要があります。スキーマ検証だけではインジェクションを防げません。実装では、
  パラメーター化されたデータベースクエリ、安全なサブプロセスAPI、明示的なパス
  境界を使用してください。

4. <strong>レート制限</strong>:  
  不正利用を防ぎ、サーバーリソースを公平に使用できるようにするため、MCPサーバーは
  ツール呼び出しやリソースアクセスにレート制限を
  実装できます。レート制限は、ユーザー、認証情報、操作ごと、または全体に適用できます。

これらのメカニズムを組み合わせることで、MCPは言語モデルを外部のツールやデータソースと連携させるための安全な基盤を提供し、アクセスと利用をユーザーや開発者がきめ細かく制御できるようにします。

## プロトコルメッセージと通信フロー

MCPの通信では、構造化された **JSON-RPC 2.0** メッセージを使用して、ホスト、クライアント、サーバー間の明確で信頼性の高いやり取りを実現します。このプロトコルでは、さまざまな種類の操作に対する特定のメッセージパターンが定義されています。

### コアメッセージの種類

#### リクエストのメタデータとディスカバリー

- <strong>リクエストごとのメタデータ</strong>: すべての `2026-07-28` リクエストは自己完結しています。
  プロトコルバージョンとクライアントの機能を `_meta` に含めることは必須です。クライアントの
  識別情報 (`clientInfo`) はSHOULD（推奨）です。このコースのサンプルでは慣例として送信し、
  含まれないリクエストも受け付けます。これら3つはいずれもクライアントが自己申告する情報であり、
  認証ではありません。これらに基づいてリクエストを認可してはいけません。
  「 `identity-is-optional` 」のステップでは、
  [3.17のワイヤートランスクリプト](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  でこれを検証します。
- **`server/discover` リクエスト**: サポートされるプロトコルバージョン、サーバーの
  識別情報、機能、拡張機能を取得します。
- **Streamable HTTPヘッダー**: HTTPリクエストには `MCP-Protocol-Version` と
  `Mcp-Method`; `tools/call`, `resources/read`が含まれ、さらに `prompts/get` も含まれます。これらは本文の
  `Mcp-Name`またはリソース `name` と一致します。プロトコルヘッダーは `uri`本文のバージョンメタデータと一致している必要があります。
  本文のバージョンメタデータと一致している必要があります。

「 `initialize`/`notifications/initialized` 」ハンドシェイクとプロトコルレベルのセッションIDは、
以前のプロトコル改訂に属するもので、MCPの一部ではありません `2026-07-28`.

#### ディスカバリーメッセージ

- **`tools/list` リクエスト**: サーバーで利用可能なツールを検出します
- **`resources/list` リクエスト**: 利用可能なリソースを一覧表示します (データソース)
- **`prompts/list` リクエスト**: 利用可能なプロンプトテンプレートを取得します

#### 実行メッセージ

- **`tools/call` リクエスト**: 指定されたパラメーターで特定のツールを実行します
- **`resources/read` リクエスト**: 特定のリソースからコンテンツを取得します
- **`prompts/get` リクエスト**: 任意のパラメーターを指定してプロンプトテンプレートを取得します

#### クライアント側の入力リクエスト

- **`elicitation/create`**: サーバーはクライアントを通じてユーザー入力を要求します
  クライアントリクエストの処理中に、クライアントのインターフェースを使用します。
- **`sampling/createMessage`**: LLM補完を要求する、非推奨のサーバーリクエストです。
- **`roots/list`**: クライアントのファイルシステムルートを要求する、非推奨のサーバーリクエストです。

「 `2026-07-28`」では、サーバーからクライアントへの入力リクエストに、永続セッションに依存するのではなく、複数回の往復を伴う
`InputRequiredResult` パターンが使用されます。

#### 通知メッセージ

変更通知には、サポートされている `subscriptions/listen` リクエストと
対応するオプトインフィルター、および確認応答が必要です。接続中のすべてのクライアントに
ブロードキャストされるわけではありません。

- **`notifications/tools/list_changed`**: サーバーがクライアントにツールの変更を通知します
- **`notifications/resources/list_changed`**: サーバーがクライアントにリソースの変更を通知します  
- **`notifications/prompts/list_changed`**: サーバーがクライアントにプロンプトの変更を通知します

リクエストスコープの `notifications/progress` には、
クライアントからの進捗トークンが必要です。また、変更サブスクリプションのストリームではなく、元のリクエストに関連付けられたままになります。完了済みでキャッシュ可能なディスカバリー、一覧表示、
リソース読み取りの結果には
と `ttlMs` が必要です。キャッシュの有効期間を示す `cacheScope`情報を使用し、単にユーザーごとに分けるのではなく、認可コンテキストごとにプライベートキャッシュを分離してください。
ユーザーごとに分けるだけでは不十分です。MRTRの中間結果や、
または
`inputResponses` を伴う再試行の結果はキャッシュしないでください。詳しくは `requestState`をご覧ください。
[サブスクリプション](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
と [キャッシュ](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### メッセージの構造

すべてのMCPメッセージは、次の要素を含むJSON-RPC 2.0形式に従います。

- <strong>リクエストメッセージ</strong>: 次を含みます： `id` および `method`。最新のMCPリクエストでは `params._meta`も必須ですが、基本のJSON-RPCでは `params` 任意です
- <strong>レスポンスメッセージ</strong>: 次を含みます： `id` および `result` または `error`  
- <strong>通知メッセージ</strong>: 次を含みます： `method` および任意の `params` (なし `id` レスポンスは期待されません)

成功した結果オブジェクトには、最終結果を示す `resultType`: `"complete"` 、またはMRTRの中間結果を示す
も必要です。 `"input_required"` が欠落している場合は、
`resultType` より前のプロトコル改訂を使用するサーバーに限って `"complete"` として扱ってください。2026-07-28版のサーバーは、これを送信しなければなりません。クライアントは
認識できない値を無効と見なさなければなりません。プロトコルエラーでは
`resultType` が使用されます
が、ツールの実行失敗は、代わりに完了済みの `error`ツール結果として、
を伴って返される場合があります。どちらも成功した出力として扱わないでください。 `isError: true`を伴います。どちらも成功した出力として扱わないでください。

この構造化された通信により、信頼性と追跡可能性、拡張性を備えたやり取りが実現し、リアルタイム更新、ツールの連鎖、堅牢なエラー処理などの高度なシナリオをサポートします。

### Tasks拡張機能

MCPでは `2026-07-28`、Tasksは実験的な
コア機能ではなく、公式の拡張機能です。再設計された `tasks/get`, `tasks/update`と
`tasks/cancel` ライフサイクルを使用し、 `tasks/list` は削除されました。実験的な
`2025-11-25` Tasks APIには、この拡張機能との後方互換性がありません。詳しくは
[をご覧ください。](./mcp-2026-07-28.md).

**Tasks** は、結果の遅延取得と
状態追跡のための永続的な実行ラッパーを提供します。

- <strong>長時間実行される操作</strong>: 負荷の高い計算、ワークフローの自動化、バッチ処理を追跡します
- <strong>遅延結果</strong>: タスクの状態をポーリングし、操作の完了後に結果を取得します
- <strong>状態追跡</strong>: 定義されたライフサイクル状態を通じてタスクの進行状況を監視します
- <strong>複数ステップの操作</strong>: 複数のやり取りにまたがる複雑なワークフローをサポートします

Tasksは標準的なMCPリクエストをラップし、すぐには完了できない操作の非同期実行パターンを可能にします。

## 要点

- <strong>アーキテクチャ</strong>: MCPはクライアント／サーバーアーキテクチャを採用し、ホストがサーバーへの複数のクライアント接続を管理します
- <strong>参加者</strong>: エコシステムには、ホスト（ (AIアプリケーション)）、クライアント（ (プロトコルコネクター)）、サーバー（ (機能プロバイダー)
- **）が含まれます**: 通信はstdio（ (ローカル) ）とStreamable
  HTTP（ (リモート); `2026-07-28` ）に対応しており、単独のGETイベントストリームは廃止されています
- <strong>コアプリミティブ</strong>: サーバーはツール（ (実行可能な関数)）、リソース（ (データソース)）、プロンプト（ (テンプレート)
- **）を公開します**: クライアントのプリミティブ
  Elicitationはユーザー入力をサポートします。一方、SamplingとRootsは後方互換性のための非推奨機能としてのみ残されています
- <strong>拡張機能</strong>: 公式のTasks拡張機能は、永続的な実行の
  ラッパーを提供し、長時間実行される操作を可能にします
- <strong>プロトコルの基盤</strong>: JSON-RPC 2.0を基盤とし、日付ベースのバージョン管理を採用しています
  (現行バージョン： `2026-07-28`)
- <strong>リアルタイム機能</strong>: オプトイン方式の変更サブスクリプションと、リクエストスコープの進捗通知をサポートします
- <strong>セキュリティ優先</strong>: 明示的なユーザー同意、データプライバシーの保護、安全なトランスポートが中核要件です

## 演習

何もインストールせずに練習しましょう。

1. ユーザーがアシスタントに2と3を足すよう頼みます。このシナリオにおけるホスト、クライアント、サーバー、
   ツール、入力、結果を特定してください。
2. 重大な影響を伴うツール呼び出しの前に、ホストが行うべき操作を1つ挙げてください。
3. 自分の分野で役立つツールを設計してください。その名前、入力パラメーター、
   期待される出力、そしてモデルがそのツールを提案する状況を書いてください。

**回答を確認する:** アシスタントアプリケーションがホストで、そのMCPコンポーネントが
クライアント、電卓プログラムがサーバーです。その `add` ツールは
を受け取り、 `2` と `3` を返します。ホストは操作内容を表示し、 `5`機密性が高い場合や重大な影響を伴う場合は確認を求める必要があります。また、サーバーも
引き続きリクエストを認可する必要があります。独自のツールに対する回答は、人によって異なります。
独自のツールに対する回答は、人によって異なります。

---

## 次のステップ

続けて [2026-07-28改訂版](./mcp-2026-07-28.md) を読み、
現在のリクエストモデルを理解して古い例を見分けましょう。その後、
[最初のサーバー](../03-GettingStarted/01-first-server/README.md)を作成します。
[セキュリティのレッスン](../02-Security/README.md) は、入門向けの実践的な
学習順序に続きます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->