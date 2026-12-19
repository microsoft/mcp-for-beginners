# MCP用語集

用語の意味がわからない場合はこの用語集を参照し、その後
[学習ガイド](../study_guide.md) または [概要](./README.md).
定義はMCPについて説明するものであり、特定のホストアプリケーションのインターフェースを説明するものではありません。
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
[ディスカバリー](#discovery), [ケイパビリティ](#capability),
[リクエストメタデータ](#request-metadata), [結果タイプ](#result-type),
[ステートレス](#stateless), [エリシテーション](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [拡張機能](#extension),
[タスク](#task), [認証](#authentication),
[認可](#authorization), [OAuth](#oauth), [トークン](#access-token),
[スコープ](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[プロンプトインジェクション](#prompt-injection), [ツールアノテーション](#tool-annotation),
[ページネーション](#pagination), [RAG](#retrieval-augmented-generation-rag),
[埋め込み表現](#embedding), [ルート](#roots), [サンプリング](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCPブリッジ](#mcp-bridge)

## Model Context Protocol (MCP)

アプリケーションとサーバー間でコンテキストを交換し、機能を呼び出すためのオープンなプロトコルです。
アプリケーションとサーバー。MCPが標準化するのはクライアントと/サーバーの境界であり、
モデルを呼び出すために使用するAPIではありません。まずは [概要](./README.md).

## ホスト

ユーザーインターフェース、モデルへのアクセス、権限、
MCPクライアントを調整するアプリケーションです。たとえば、エディターがホストになることがあります。ホストは、
モデルが提案したツール呼び出しを送信するかどうかを決定します。モデル自体はMCPクライアントではありません。

## クライアント

ホストが作成し、1つのMCPサーバーと通信するプロトコルコンポーネントです。
ホストは複数のクライアントを管理できます。各クライアントはそれぞれ異なるサーバーに関連付けられます。
違いについては、 [基本概念](../01-CoreConcepts/README.md).

## サーバー

ツール、
リソース、プロンプトなどのMCP機能を公開するローカルプロセスまたはリモートサービスです。電卓サーバーは、LLMを `add` 実行せずに
ツールを提供できます。 [最初のサーバー](../03-GettingStarted/01-first-server/README.md).

## 大規模言語モデル (LLM)

言語を処理して生成するモデルです。アプリケーションはLLMに
ツールの説明を与え、呼び出しを提案するよう求めることができます。それでも、実行するかどうかや、どの結果をモデルと共有するかは、アプリケーションが制御します。
実行と、モデルと共有する結果は、アプリケーションが引き続き制御します。

## エージェント

目標に向けた行動の選択をモデルが支援する、アプリケーションのワークフローです。
エージェントはMCPツールを使う場合がありますが、MCPはその計画サイクルを定義せず、
エージェントに自動的に行動する権限を与えることもありません。

## ツール

構造化された引数を指定してクライアントが呼び出せる、名前付きの操作です。たとえば、
`add(a, b)` またはドキュメント検索などがあります。ツールは副作用を伴うことがあります。入力スキーマは
有効な引数を記述しますが、それらを実行する権限を与えるものではありません。

## リソース

ドキュメントやデータベーススキーマなど、URIを通じてサーバーが公開するデータです。
リソーステンプレートは、パラメーターを含む一連のURIを記述します。
リソースURIを知っていても、その内容へのアクセス権が与えられるわけではありません。

## プロンプト

一般的なAIの利用では、モデルに与える入力や指示を指します。 **MCPプロンプト**
は、クライアントが取得できる、サーバー提供の再利用可能なメッセージテンプレートです。
必要に応じて引数を指定できます。プロンプトを取得しても、それだけでモデルが呼び出されることはありません。
比較： [ツール、リソース、プロンプト](../04-PracticalImplementation/README.md).

## コンテキスト

モデルやアプリケーションがタスクを実行するのを助けるために提供される情報です。たとえば、
ドキュメントの抜粋やツールの結果があります。コンテキストが自動的に信頼できるとは限らず、
権限を上書きすることもありません。詳しくは、
[明示的なコンテキスト](../05-AdvancedTopics/mcp-root-contexts/README.md).

## トランスポート

プロトコルメッセージを運ぶ仕組みです。MCPではstdioとStreamable
HTTPのバインディングが定義されています。どちらも同じ中核的なメッセージの意味を運びます。公式の
[トランスポートの概要](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準入力と標準出力を使用して、
クライアントが起動したサブプロセスとメッセージをやり取りします。診断ログは標準エラー出力に送信し、 (`stderr`),
プロトコルの標準出力には送信しないでください (`stdout`)。
[stdioのレッスン](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCPの標準HTTPトランスポートです。各メッセージはMCPの
エンドポイントへのHTTP POSTで送信されます。応答はJSONの場合も、リクエスト単位のSSEストリームの場合もあります。MCPプロトコルのセッションは
必要ありません。
[HTTPストリーミング](../03-GettingStarted/06-http-streaming/README.md).

## サーバー送信イベント (SSE)

サーバーからイベントをストリーミングするためのHTTP応答形式です。Streamable HTTPでは
SSEのフレーミングを使用できますが、これは非推奨となったHTTP+SSEトランスポートとは異なります。
SSE応答があっても、モデルが生成テキストをストリーミングしているとは限りません。

## JSON-RPC

リクエスト、応答、エラー、通知のための構造化メッセージ形式です。
MCPはJSON-RPC 2.0を使用します。リクエストには応答との対応付けに使うIDがあり、
通知は応答を要求しません。

## スキーマ

データ構造を機械可読な形式で記述したものです。ツール入力スキーマでは
JSON Schemaを使って、必須プロパティや数値型などの引数を記述します。
検証で確認するのは形式であり、操作が認可されているかどうかではありません。

## ソフトウェア開発キット (SDK)

あるプログラミング言語でクライアントやサーバーを実装するためのライブラリと支援ツールです。
SDKパッケージのバージョンとMCP仕様の改訂版は
別々の識別子です。サンプルの依存関係と、サポートされる
プロトコル改訂版は、それぞれ個別に確認してください。 [はじめに](../03-GettingStarted/README.md).

## ディスカバリー

サーバーが公開するバージョンや機能を見つけることです。
`server/discover`。ディスカバリーは認証ではなく、サポートが公開されているからといって
ツールを呼び出す権限があるわけではありません。詳しくは、
[サーバーディスカバリー](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## ケイパビリティ

クライアントまたはサーバーがある機能をサポートするという宣言です。クライアントは
各リクエストにケイパビリティを含め、サーバーはディスカバリーを通じて公開します。
オプション機能を使用するには、両側で該当するサポートが必要です。
公式の [アーキテクチャ](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## リクエストメタデータ

リクエストに含まれるプロトコル情報で、 `_meta` バージョンや
クライアントのケイパビリティなどが含まれます。Streamable HTTPでは、一部のフィールドがヘッダーにも反映されます。
メタデータは、呼び出し元の身元を証明するものではありません。

## 結果タイプ

成功したプロトコル結果の種類を示す `resultType` フィールドです。
たとえば、 `complete` または `input_required`などです。JSON-RPCエラーは別個のエラー
応答であり、成功した結果ではありません。詳しくは、
[プロトコル機能のレッスン](../05-AdvancedTopics/mcp-protocol-features/README.md).

## ステートレス

以前の初期化ハンドシェイクやプロトコルセッションに依存せず、各プロトコルリクエストが自己完結しています。
アプリケーションが、認可されたハンドルなどを使って状態を明示的に管理することはできます。
ステートレスだからといって、すべての操作が繰り返し実行できる、または安全に再試行できる
という意味ではありません。

## エリシテーション

応答の一部として、サーバーが追加のユーザー入力を要求する方法です。
ホストがリクエストを提示し、承認された入力を収集します。現在の
プロトコルでは、これはMRTRパターンを使い、サーバーからの予期しないコールバックは使いません。

## 複数回のラウンドトリップを伴うリクエスト (MRTR)

サーバーが `input_required`を返し、クライアントが
要求された入力を取得した後、入力応答と不透明なリクエスト状態を指定して操作を再試行するパターンです。
新しいリクエストも引き続き認可が必要です。
公式の [MRTRの定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 拡張機能

明示的なケイパビリティのサポートを必要とする、オプトイン方式のMCP追加機能です。
拡張機能は、すべてのホストやサーバーで自動的に利用できるわけではありません。
TasksやMCP Appsなどが例です。詳しくは、
[仕様の概要](https://modelcontextprotocol.io/specification/2026-07-28).

## タスク

オプションのTasks拡張機能で、長時間実行される操作を表すものです。
クライアントはハンドルを使って進捗を確認し、結果を取得できます。
これは通常のツール呼び出しやカリキュラムの演習とは異なります。
拡張機能を使う前に、 [基本概念](../01-CoreConcepts/README.md) を読んでください。

## 認証

リクエストを行っているのが誰または何であるかを確認することです。たとえば、認証情報を
検証することで、呼び出し元の身元を確認できます。これは、その身元にどの
操作が許可されるかを決めることとは異なります。

## 認可

認証済みの呼び出し元がアクセスまたは実行できる内容を決定することです。
接続時だけでなく、操作や要求されたリソースごとに適用してください。
まずは [MCPのセキュリティ](../02-Security/README.md).

## OAuth

アクセストークンを使ってアクセスを委任するためのフレームワークです。MCPのHTTP
認可フローでは、MCPサーバーは保護されたリソースサーバーであり、MCP
クライアントは認可サーバーからトークンを取得します。OAuthだけではユーザーの
サインインプロトコルにはなりません。OpenID ConnectがIDレイヤーを追加します。
詳しくは、 [MCPの認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [OAuthの演習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## アクセストークン

保護されたサービスに提示する認証情報です。サーバーは、発行者、
想定される対象、期限、有効な権限など、トークンを検証する必要があります。
トークンをログに記録したり、あるサービス向けのトークンを別のサービスに
便宜上転送したりしないでください。

## スコープ

認可フローで要求または付与される、名前付きの権限です。
スコープはアクセスを制限しますが、個々のデータや操作に対する確認の
代わりにはなりません。必要な権限だけを要求してください。

## コード交換のための証明鍵 (PKCE)

認可コードの交換を、クライアントが生成したコード検証子と呼ばれる秘密情報に結び付ける、
OAuthの保護機能です。認可リクエストでは派生したチャレンジを送信し、
トークンリクエストでは検証子を知っていることを証明します。
MCPの認可ではS256チャレンジ方式を使用します。

## JSON Web Token (JWT)

多くの場合アクセストークンに使われる、クレームを表す形式です。署名付きJWTも、
デコードできるというだけで信頼できるわけではありません。受け入れる前に、署名、発行者、
対象、有効期限、適用される権限を検証してください。
詳しくは、 [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md).

## クライアントIDメタデータドキュメント (CIMD)

クライアントIDとしてHTTPS URLを使い、そのURLから取得するOAuthクライアントメタデータドキュメントです。
認可サーバーはドキュメントと登録済みのリダイレクト先を
検証します。このドキュメントはクライアントについて説明するものであり、データへのアクセス権を与えるものではありません。
詳しくは、 [MCPの認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動的クライアント登録 (DCR)

クライアントをプログラムで登録するためのOAuthの仕組みです。DCRは
MCP 2026-07-28で非推奨になりました。新しい連携では、適切に
クライアントIDメタデータドキュメントまたは事前登録を使用してください。
[比較用サンプル](../02-Security/samples/cimd-dcr-auth/README.md)
には、学習用として従来の方式が残されていますが、新しい作業の既定方式ではありません。

## プロンプトインジェクション

モデルやアプリケーションを本来の指示からそらそうとする、信頼できないコンテンツです。
取得したページやツールの結果に、そのようなコンテンツが含まれることがあります。
外部のテキストはデータとして扱い、権限はモデルの外部で適用してください。
詳しくは、 [セキュリティ制御](../02-Security/mcp-security-controls.md).

## ツールアノテーション

ツールに関するメタデータのヒントです。たとえば、 `readOnlyHint`, `destructiveHint`または
`idempotentHint`です。ヒントはクライアントが呼び出しを説明または処理する際に役立ちますが、
セキュリティを強制するものでも、ツールが安全であることを証明するものでもありません。

## ページネーション

カーソルを使って次のページを取得できるように、リストの一部を上限付きで返すことです。
応答サイズを制限し、クライアントが残りを必要に応じて取得できるようにします。
試す [ページネーション](../04-PracticalImplementation/pagination/README.md).

## 検索拡張生成 (RAG)

関連情報を取得し、回答を生成する前に
モデルに提供するアプリケーションパターンです。MCPは検索ツールやデータを公開できますが、
RAGパイプラインの品質を定義したり保証したりするものではありません。
こちらをお試しください： [データベースとRAGのラボ](../11-MCPServerHandsOnLabs/README.md).

## 埋め込み表現

類似性検索などの操作に使用される、コンテンツの数値表現です。
類似していることは、結果の正しさやアクセス許可の証明にはなりません。
試す [セマンティック検索](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

関連するファイルシステムの場所を記述するための、非推奨のMCP機能です。
Rootsは情報提供を目的とするもので、アクセス制御の境界ではありません。新規開発では、
承認済みのパスをツール引数、リソースURI、またはサーバー構成で渡し、
アクセスは個別に制御してください。

## Sampling

サーバーがクライアントにモデル生成を要求できる、非推奨のMCP機能です。
通常のモデル生成が非推奨になったという意味ではありません。
新しいサーバー側の統合では、明示的に認可されたモデルプロバイダーの
APIを使用してください。詳しくは [プロバイダーへの直接生成リクエスト](../05-AdvancedTopics/mcp-sampling/README.md).
公式の [非推奨機能レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
では、非推奨の機能と削除済みの機能が区別されています。

## Foundry Toolkit

Visual Studio Code 向け Microsoft Foundry Toolkit：エディターでエージェント、
モデル、MCPサーバーを構築・テストするための拡張機能です。これは
開発ツールであり、MCPエンドポイントではありません。ただし、ひな形コードを生成して
以下の [Foundry Toolbox](#foundry-toolbox)を作成できます。これは非 [MCP bridge](#mcp-bridge).
こちらをお試しください： [Foundry Toolkitのレッスン](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
または [Learnの概要](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundryプロジェクト内のマネージドMCPエンドポイントです。エージェントに、
MCPサーバー、OpenAPI、A2A、ウェブ検索などの多くのツールを利用するための単一の
エンドポイントを提供し、Azureの (有料リソースが必要です)。ツールに `require_approval=always`
が設定されていても、 `tools/call`をブロックするわけではありません。エージェントのコードでは、まずユーザーに確認する必要があります。
MCP 2026-07-28との互換性はテストされていません
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較： [Foundry Toolkit](#foundry-toolkit) と [MCP bridge](#mcp-bridge)、または
こちらをお読みください： [Toolboxの概要](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

このコースでは、FoundryエージェントにMCPサーバーのツールを関数ツールとして提供するホストコードを指します。
ホストは許可リストを確認し、各呼び出しについてユーザーの承認を求め、
MCPクライアントを使って実行し、結果を返します。これはコース内の
パターンであり、Microsoft製品ではありません。また、次のものとは異なります。
[Foundry Toolbox](#foundry-toolbox) および [Foundry Toolkit](#foundry-toolkit).
こちらをご覧ください： [レッスン5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
および [Foundryの関数呼び出し](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 学習を続ける

こちらに戻る： [5段階の学習パス](../study_guide.md#five-stage-learning-path)
または [コアコンセプト](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->