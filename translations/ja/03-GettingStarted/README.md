# はじめに

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![初めてのMCPサーバーを構築する](../../../translated_images/ja/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(上の画像をクリックすると、このレッスンの動画を視聴できます)_

## 学習の進め方

まず [コアコンセプト](../01-CoreConcepts/README.md)を完了してから、次の
レッスンを順番に進めてください。 <strong>サーバー</strong> はツールやデータを公開し、 <strong>クライアント</strong> はそれに接続します。大規模言語モデル
（ (LLM) ）は、最初の2つのレッスンでは必須ではありません。
stdioは標準入出力を意味します。ホストがローカルサーバープロセスと
メッセージをやり取りするために使用するストリームです。

1. [初めてのサーバーを構築する](01-first-server/README.md).
2. [クライアントを作成する](02-client/README.md).
3. [クライアントにLLMを追加する](03-llm-client/README.md).
4. [Visual Studio Codeでサーバーを使用する](04-vscode/README.md).
5. [ローカルstdioトランスポートを使用する](05-stdio-server/README.md).
6. [Streamable HTTPを使用する](06-http-streaming/README.md).
7. [サーバーを検査してデバッグする](13-mcp-inspector/README.md).

次に、 [MCPのセキュリティ](../02-Security/README.md)を学び、その後
[シンプルな認証](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)、そして
[Microsoft Entraのセキュリティ](../05-AdvancedTopics/mcp-security-entra/README.md).
に戻って [テスト](08-testing/README.md) と
[デプロイ](09-deployment/README.md)を行い、その後
[実践的な実装](../04-PracticalImplementation/README.md).

### 任意の学習パス

以下を試してみましょう： [Microsoft Foundry Toolkit](07-aitk/README.md) または
[その他のMCPホスト](12-mcp-hosts/README.md) ローカルサーバーを実行できるようになってから利用してください。
コアの学習を終えたら、次の内容を試してください： [高度なサーバーの使用方法](10-advanced/README.md),
[ステートレスなリクエストと明示的なハンドル](17-stateless-core/README.md),
[複数回のやり取りを伴うユーザー入力](18-multi-round-trip/README.md) (以下を含みます：
URLモード：認証情報を公開せずに、ブラウザーで質問する),
[サブスクリプションと変更イベント](19-subscriptions/README.md),
[11月版のピアを移行し、どのプロトコルが実行されたかを確認する](20-migrate-legacy-peer/README.md)または
[MCP Apps](15-mcp-apps/README.md)。これらは初心者向けの学習パスを超える内容です。

単独のSamplingデモは削除されました。次を参照してください：
[レッスン3.14の移動先](14-sampling/README.md)：3.18でユーザーに質問するか、
5.6でモデルを直接呼び出してください。

**任意 — クラウドが必要:** [Foundry Toolboxとは？](16-foundry-toolbox/README.md)
Microsoft Foundry toolbox内のツールを一覧表示します。Azureの (有料リソース)
が必要で、無料の初心者向け学習コースの対象外です。

Model Context Protocol (（MCP）) は、アプリケーションがLLMにコンテキストを提供する方法を標準化するオープンプロトコルです。MCPはAIアプリケーション向けのUSB-Cポートのようなものです。AIモデルをさまざまなデータソースやツールに接続する標準的な方法を提供します。

## 学習目標

このレッスンを終えると、次のことができるようになります：

- CでのMCP開発環境のセットアップ#、Java、Python、TypeScript、JavaScript
- カスタム機能を備えた基本的なMCPサーバーの構築とデプロイ (リソース、プロンプト、ツール)
- MCPサーバーに接続するホストアプリケーションの作成
- MCP実装のテストとデバッグ
- よくあるセットアップ上の問題とその解決策の理解
- MCP実装と一般的なLLMサービスとの接続

## MCP環境のセットアップ

MCPの利用を始める前に、開発環境を準備し、基本的なワークフローを理解することが重要です。このセクションでは、MCPをスムーズに始められるよう、初期セットアップの手順を説明します。

### 前提条件

MCP開発を始める前に、次のものを用意してください：

- <strong>開発環境</strong>: 選択した言語に対応するもの (C#、Java、Python、TypeScript、またはJavaScript)
- **IDE/／エディター**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm、または最新のコードエディター
- <strong>パッケージマネージャー</strong>: NuGet、Maven/Gradle、pip、またはnpm/yarn
- **APIキー**: 外部AIサービスを呼び出す例でのみ必要です。最初の
  ローカルサーバーとクライアントには不要です。キーをソース管理に含めないでください。


### 公式SDK

今後の章では、Python、TypeScript、
Java、.NETで構築されたソリューションを紹介します。以下が公式SDKです。

MCPのSDKサポート `2026-07-28` は言語ごとに独立して順次提供されています。
サンプルを実行する前に、パッケージのバージョンとSDKのリリースノートを確認し、
サポートされているプロトコルのリビジョンを確認してください。次を参照してください：
[公式SDK一覧](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoftとの協力のもとで保守されています
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AIとの協力のもとで保守されています
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 公式のTypeScript実装
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 公式のPython実装 (`MCPServer`、これは `FastMCP` SDK 2.xより前には)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 公式のKotlin実装
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AIとの協力のもとで保守されています
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 公式のRust実装
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - 公式のGo実装

## 理解度を確認する

1. MCPクライアントとMCPサーバーの違いは何ですか？
2. ローカルサーバーをサブプロセスとして起動するトランスポートはどれですか？
3. サーバーを他のユーザーに公開する前に、何を学ぶべきですか？

MCPクライアントはサーバーに接続し、サーバーはツールなどの機能を公開します。
stdioトランスポートはローカルのサブプロセスを使用します。サーバーを
他のユーザーが利用できるようにする前に、セキュリティの段階を学んでください。

## 重要なポイント

- 言語固有のSDKを使えば、MCP開発環境のセットアップは簡単です
- MCPサーバーの構築では、明確なスキーマを持つツールを作成して登録します
- MCPクライアントはサーバーやモデルに接続し、拡張された機能を活用します
- 信頼性の高いMCP実装には、テストとデバッグが不可欠です
- デプロイ方法には、ローカル開発からクラウドベースのソリューションまであります

## 実践

このセクションの各章で取り組む演習を補完するサンプルを用意しています。また、各章にはそれぞれ独自の演習と課題もあります

- [Java Calculator](./samples/java/calculator/README.md)
- [.NET Calculator](./samples/csharp/README.md)
- [JavaScript Calculator](./samples/javascript/README.md)
- [TypeScript Calculator](./samples/typescript/README.md)
- [Python Calculator](./samples/python/README.md)

## 追加リソース

- [AzureでModel Context Protocolを使ってエージェントを構築する](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 次のステップ

最初のレッスンから始めましょう： [初めてのMCPサーバーを作成する](01-first-server/README.md)

Inspectorの後は、次の学習パスにある
[セキュリティとテストの段階に進み、](#your-learning-path) その後、Module 4に進んでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->