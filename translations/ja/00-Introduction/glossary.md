# MCP用語集

用語の意味がわからない場合はこの用語集を参照し、その後
[学習ガイド](../study_guide.md) または [概要](./README.md).
定義は、特定のホストアプリケーションのインターフェイスではなく、MCPについて説明しています。
最後の3項目は、Microsoft Foundryの製品とコースのパターンを示しています。

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
以下のプロトコルに関する参照情報は、2026年12月3日に確認しました。

## 用語を探す

[MCP](#model-context-protocol-mcp), [ホスト](#host), [クライアント](#client),
[サーバー](#server), [LLM](#large-language-model-llm), [エージェント](#agent),
[ツール](#tool), [リソース](#resource), [プロンプト](#prompt),
[コンテキスト](#context), [トランスポート](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [スキーマ](#schema), [SDK](#software-development-kit-sdk),
[ディスカバリー](#discovery), [機能](#capability),
[リクエストメタデータ](#request-metadata), [結果の型](#result-type),
[ステートレス](#stateless), [入力要求](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [拡張機能](#extension),
[タスク](#task), [認証](#authentication),
[認可](#authorization), [OAuth](#oauth), [トークン](#access-token),
[スコープ](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[プロンプトインジェクション](#prompt-injection), [ツールの注釈](#tool-annotation),
[ページネーション](#pagination), [RAG](#retrieval-augmented-generation-rag),
[埋め込み](#embedding), [ルート](#roots), [サンプリング](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCPブリッジ](#mcp-bridge)

## Model Context Protocol (MCP)

アプリケーションとサーバーの間でコンテキストを交換し、機能を呼び出すためのオープンプロトコルです。MCPが標準化するのはクライアントと
サーバーの境界であり、モデルを呼び出すために使用する/APIではありません。まずは
モデルを呼び出すために使用するAPIではありません。まずは [概要](./README.md).

## ホスト

ユーザーインターフェイス、モデルへのアクセス、アクセス許可、
MCPクライアントを調整するアプリケーションです。たとえば、エディターはホストになれます。ホストは、
モデルが提案したツール呼び出しを送信するかどうかを決定します。モデル自体はMCPクライアントではありません。

## クライアント

ホストが作成し、1つのMCPサーバーと通信するプロトコルコンポーネントです。
ホストは複数のクライアントを管理でき、それぞれが別のサーバーに関連付けられます。
違いについては、 [主要な概念](../01-CoreConcepts/README.md).

## サーバー

ツール、
リソース、プロンプトなどのMCP機能を公開する、ローカルプロセスまたはリモートサービスです。電卓サーバーは `add` ツールを提供できますが、
LLMを実行する必要はありません。 [最初のサーバー](../03-GettingStarted/01-first-server/README.md).

## 大規模言語モデル (LLM)

言語を処理して生成するモデルです。アプリケーションはLLMに
ツールの説明を渡し、呼び出しを提案するよう求めることができます。それでも、実行するかどうかや、結果のどれをモデルと共有するかは、アプリケーションが制御します。
実行と、結果のどれをモデルと共有するかは、アプリケーションが制御します。

## エージェント

目標に向けて行動を選ぶ際に、モデルを活用するアプリケーションのワークフローです。
エージェントはMCPツールを使用することがありますが、MCPはその計画ループを定義せず、
行動する権限を自動的に与えることもありません。

## ツール

クライアントが構造化された引数を指定して呼び出せる、名前付きの操作です。たとえば、
`add(a, b)` 文書検索などがあります。ツールには副作用が伴う場合があります。入力スキーマは
有効な引数を記述しますが、それらを実行する許可を与えるものではありません。

## リソース

ドキュメントやデータベーススキーマなど、URIを通じてサーバーが公開するデータです。
リソーステンプレートは、パラメーターを含むURIの集合を記述します。
リソースURIを知っていても、その内容へのアクセスが許可されるわけではありません。

## プロンプト

一般的なAIの利用では、モデルに与える入力や指示です。 **MCPのプロンプト**
は、サーバーが提供する再利用可能なメッセージテンプレートで、クライアントが取得できます。
必要に応じて引数を指定します。プロンプトを取得しても、それ自体がモデルを呼び出すことはありません。
比較： [ツール、リソース、プロンプト](../04-PracticalImplementation/README.md).

## コンテキスト

モデルやアプリケーションがタスクを実行するのを助けるために提供される情報です。たとえば、
文書の抜粋やツールの結果などです。コンテキストが自動的に信頼できるとは限らず、
アクセス許可に優先することもありません。
[明示的なコンテキスト](../05-AdvancedTopics/mcp-root-contexts/README.md).

## トランスポート

プロトコルメッセージを運ぶ仕組みです。MCPではstdioとStreamable
HTTPのバインディングが定義されており、どちらも同じコアメッセージの意味を伝えます。公式の
[トランスポートの概要](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準入力と標準出力を使って、
クライアントが起動したサブプロセスとメッセージをやり取りします。診断ログは標準エラー出力に送り、 (`stderr`),
プロトコルの標準出力には送らないでください (`stdout`)。
[stdioのレッスン](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCPの標準HTTPトランスポートです。各メッセージはMCP
エンドポイントへのHTTP POSTであり、応答はJSONまたはリクエスト単位のSSEストリームになります。MCPプロトコルセッションは
必要ありません。
[HTTPストリーミング](../03-GettingStarted/06-http-streaming/README.md).

## サーバー送信イベント (SSE)

サーバーからイベントをストリーミングするためのHTTP応答形式です。Streamable HTTPでは
SSEフレーミングを使用できますが、これは非推奨となったHTTP+SSEトランスポートとは異なります。
SSE応答があっても、モデルが生成テキストをストリーミングしているとは限りません。

## JSON-RPC

リクエスト、応答、エラー、通知のための構造化メッセージ形式です。
MCPではJSON-RPC 2.0を使用します。リクエストには応答と照合するためのIDがあり、
通知は応答を求めません。

## スキーマ

データ構造を機械可読な形式で記述したものです。ツールの入力スキーマでは、
JSON Schemaを使って、必須プロパティや数値型などの引数を記述します。
検証で確認するのは形式であり、操作が認可されているかどうかではありません。

## ソフトウェア開発キット (SDK)

特定のプログラミング言語でクライアントまたはサーバーを実装するための、
ライブラリと関連ツールです。SDKパッケージのバージョンとMCP仕様のリビジョンは
別の識別子です。サンプルの依存関係とサポート対象の
プロトコルリビジョンは、それぞれ [はじめに](../03-GettingStarted/README.md).

## ディスカバリー

サーバーが公開するバージョンと機能を見つけることです。
`server/discover`。ディスカバリーは認証ではなく、サポートが公開されていても
ツールを呼び出す許可があるとは限りません。詳しくは、
[サーバーディスカバリー](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 機能

クライアントまたはサーバーがある機能をサポートするという宣言です。クライアントは各リクエストで
機能を指定し、サーバーはディスカバリーを通じて機能を公開します。
オプション機能を使用するには、双方が該当機能をサポートしている必要があります。
公式の [アーキテクチャ](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## リクエストメタデータ

リクエストに含まれるプロトコル情報の `_meta` フィールドで、
バージョンとクライアント機能が含まれます。Streamable HTTPでは、選択したフィールドが
ヘッダーにも反映されます。メタデータは呼び出し元の身元を証明するものではありません。

## 結果の型

成功したプロトコル結果の種類を示す `resultType` フィールドです。
たとえば `complete` や `input_required`。JSON-RPCエラーは別個のエラー
応答であり、成功結果ではありません。詳しくは、
[プロトコル機能のレッスン](../05-AdvancedTopics/mcp-protocol-features/README.md).

## ステートレス

以前の初期化ハンドシェイクやプロトコルセッションに依存せず、各プロトコルリクエストが自己完結しています。
それでもアプリケーションは、たとえば認可されたハンドルを通じて、明示的に状態を管理できます。
ステートレスであっても、すべての操作が繰り返し可能、または安全に再試行できる
という意味ではありません。

## 入力要求

応答の一部として、サーバーが追加のユーザー入力を要求する仕組みです。
ホストが要求を提示し、承認された入力を収集します。現行の
プロトコルでは、これはMRTRパターンを使い、サーバーからの予期しないコールバックは使いません。

## 複数ラウンドトリップリクエスト (MRTR)

サーバーが `input_required`を返し、クライアントが
要求された入力を取得して、入力応答と不透明なリクエスト状態を付けて操作を再試行するパターンです。
新しいリクエストも、引き続き認可されている必要があります。
公式の [MRTRの定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 拡張機能

明示的な機能サポートを必要とする、MCPへのオプトイン方式の追加機能です。
拡張機能は、すべてのホストやサーバーで自動的に利用できるわけではありません。
例としてTasksやMCP Appsがあります。
[仕様の概要](https://modelcontextprotocol.io/specification/2026-07-28).

## タスク

オプションのTasks拡張機能では、長時間実行される操作を
ハンドルで表します。クライアントはこのハンドルを使って進捗を確認し、結果を取得できます。
これは通常のツール呼び出しや、カリキュラムの演習とは異なります。
拡張機能を使用する前に、 [主要な概念](../01-CoreConcepts/README.md) を読んでください。

## 認証

リクエストを行っているのが誰または何なのかを確認することです。たとえば、認証情報を検証すると、
呼び出し元の身元を確認できます。これは、その身元で
どの操作を実行できるかを判断することとは異なります。

## 認可

認証された呼び出し元が何にアクセスでき、何を実行できるかを決定することです。各
操作と要求されたリソースに対して適用し、接続時だけに限定しないでください。
まずは [MCPのセキュリティ](../02-Security/README.md).

## OAuth

アクセストークンを使ってアクセスを委任するためのフレームワークです。MCPのHTTP
認可フローでは、MCPサーバーは保護対象のリソースサーバーであり、MCP
クライアントは認可サーバーからトークンを取得します。OAuthだけではユーザーの
サインインプロトコルにはなりません。OpenID ConnectがIDレイヤーを追加します。
参照： [MCPの認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [OAuthの演習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## アクセストークン

保護されたサービスに提示する認証情報です。サーバーはトークンを検証する必要があります。
発行者、対象オーディエンス、有効期限、該当する
アクセス許可も検証します。トークンをログに記録したり、あるサービス向けのトークンを別の
サービスに転送して近道として使ったりしないでください。

## スコープ

認可フローを通じて要求または付与される、名前付きのアクセス許可です。
スコープはアクセスを制限するものですが、特定のデータや操作に対する
チェックに取って代わるものではありません。必要なアクセス許可だけを要求してください。

## コード交換のための証明鍵 (PKCE)

認可コードの交換を、クライアントが生成したコード検証子と呼ばれる秘密情報に
結び付けるOAuthの保護機能です。認可リクエストでは導出したチャレンジを送り、
トークンリクエストでは検証子を知っていることを証明します。
MCPの認可ではS256チャレンジ方式を使用します。

## JSON Web Token (JWT)

多くの場合アクセストークンに使用される、クレームを表す形式です。署名付きJWTも、
デコードできるだけで信頼できるわけではありません。受け入れる前に署名、発行者、
オーディエンス、有効期限、該当するアクセス許可を検証してください。
参照： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md).

## クライアントIDメタデータドキュメント (CIMD)

クライアントIDとしてHTTPS URLを使用して取得する、OAuthクライアントのメタデータドキュメントです。
認可サーバーはこのドキュメントと、登録済みのリダイレクト
URIを検証します。このドキュメントはクライアントを記述するものであり、データへのアクセスを許可するものではありません。
参照： [MCPの認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動的クライアント登録 (DCR)

クライアントをプログラムから登録するOAuthの仕組みです。DCRはMCP 2026-07-28で非推奨となりました。
新しい統合では、適切にクライアントIDメタデータドキュメントを使用するか、
事前登録してください。
[比較サンプル](../02-Security/samples/cimd-dcr-auth/README.md)
には学習用に従来の方式が残されていますが、新しい作業の標準方式ではありません。

## プロンプトインジェクション

モデルやアプリケーションを本来の指示から逸脱させようとする、信頼できないコンテンツです。
取得したページやツールの結果に、そのような
コンテンツが含まれる場合があります。外部のテキストはデータとして扱い、モデルの外側でアクセス許可を適用してください。
詳しくは [セキュリティ制御](../02-Security/mcp-security-controls.md).

## ツールの注釈

ツールに関するメタデータ上のヒントです。たとえば、 `readOnlyHint`, `destructiveHint`や
`idempotentHint`などです。ヒントはクライアントが呼び出しを説明したり処理したりするのに役立ちますが、
セキュリティを強制するものでも、ツールが安全である証明でもありません。

## ページネーション

カーソルを使って次のページを取得できるようにし、リストの一部を上限付きで返すことです。
応答サイズを制限でき、クライアントは残りを必要に応じて取得できます。
試す [ページネーション](../04-PracticalImplementation/pagination/README.md).

## 検索拡張生成 (RAG)

関連情報を取得し、それを
回答を生成する前にモデルに提供するアプリケーションパターンです。MCPは検索ツールやデータを公開できますが、
RAGパイプラインの品質を定義したり保証したりするものではありません。
次の内容を試す： [データベースとRAGのラボ](../11-MCPServerHandsOnLabs/README.md).

## 埋め込み

類似性検索などの操作に使われる、コンテンツの数値表現です。
類似性は、結果が正しいことやアクセス権限があることの証明にはなりません。
試す [セマンティック検索](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

関連するファイルシステムの場所を記述するための、非推奨となったMCP機能です。
Rootsは情報を提供するものであり、アクセス制御の境界ではありません。新たに実装する場合は、
承認済みのパスをツール引数、リソースURI、またはサーバー構成で渡し、
アクセス制御は別途適用してください。

## サンプリング

サーバーがクライアントにモデル生成を要求できる、非推奨となったMCP機能です。
通常のモデル生成が非推奨になったという意味ではありません。
新たにサーバー側で統合する場合は、明示的に認可されたモデルプロバイダー
APIを使用してください。 [プロバイダーでの直接生成](../05-AdvancedTopics/mcp-sampling/README.md).
公式の [非推奨機能レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
では、非推奨の機能と削除済みの機能が区別されています。

## Foundry Toolkit

Visual Studio Code向けMicrosoft Foundry Toolkitは、エディター内でエージェント、
モデル、MCPサーバーを構築・テストするための拡張機能です。これは
開発ツールであり、MCPエンドポイントではありませんが、ひな形コードを生成できます。
そのための [Foundry Toolbox](#foundry-toolbox)向けのコードを生成できます。これは [MCPブリッジ](#mcp-bridge).
をお試しください： [Foundry Toolkitのレッスン](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
または [Learnの概要](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundryプロジェクト内のマネージドMCPエンドポイントです。エージェントに、
MCPサーバー、OpenAPI、A2A、ウェブ検索など、多様なツールを利用するための単一のエンドポイントを提供します。
また、Azureの (有料リソース)が必要です。ツールに `require_approval=always`
が指定されていてもブロックされるわけではなく、 `tools/call`エージェントのコードで、まずユーザーに確認する必要があります。
MCP 2026-07-28との互換性はテストされていません
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較する： [Foundry Toolkit](#foundry-toolkit) と [MCPブリッジ](#mcp-bridge)、または
こちらを読む： [Toolboxの概要](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCPブリッジ

このコースでは、MCPサーバーのツールを関数ツールとしてFoundryエージェントに提供するホストコードを指します。
ホストは許可リストを確認し、各呼び出しの承認を求め、MCPクライアントで実行して、結果を返します。
これはコース内で扱うパターンであり、Microsoft製品ではありません。また、
次のものとは異なります：
[Foundry Toolbox](#foundry-toolbox) および [Foundry Toolkit](#foundry-toolkit).
こちらを参照してください： [レッスン5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
および [Foundryの関数呼び出し](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 学習を続ける

次に戻る： [5段階の学習パス](../study_guide.md#five-stage-learning-path)
または [基本概念](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->