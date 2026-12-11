# はじめに

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![初めてのMCPサーバーを作成する](../../../translated_images/ja/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(上の画像をクリックして、このレッスンの動画をご覧ください)_

## 学習の進め方

まず [基本概念を](../01-CoreConcepts/README.md)。次に、以下の
レッスンを順番に進めてください。 <strong>サーバー</strong> はツールやデータを公開し、 <strong>クライアント</strong> はそれに
接続します。大規模言語モデル（ (LLM) ）は最初の2つのレッスンでは任意です。
stdioとは標準入力と標準出力のことです。ホストがローカルサーバープロセスと
メッセージをやり取りするために使用するストリームです。

1. [初めてのサーバーを作成する](01-first-server/README.md).
2. [クライアントを作成する](02-client/README.md).
3. [クライアントにLLMを追加する](03-llm-client/README.md).
4. [Visual Studio Codeでサーバーを使用する](04-vscode/README.md).
5. [ローカルのstdioトランスポートを使用する](05-stdio-server/README.md).
6. [Streamable HTTPを使用する](06-http-streaming/README.md).
7. [サーバーを調査してデバッグする](13-mcp-inspector/README.md).

次に、 [MCPのセキュリティ](../02-Security/README.md)を学び、その後
[簡易認証](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)、そして
[Microsoft Entraのセキュリティ](../05-AdvancedTopics/mcp-security-entra/README.md).
に戻って、 [テスト](08-testing/README.md) と
[デプロイ](09-deployment/README.md)を行い、その後
[実践的な実装](../04-PracticalImplementation/README.md).

### 任意の学習パス

を試すなら、 [Microsoft Foundry Toolkit](07-aitk/README.md) や
[その他のMCPホスト](12-mcp-hosts/README.md) も、ローカルサーバーを実行できるようになってから試してみましょう。
基本の学習を終えたら、 [サーバーの高度な使い方](10-advanced/README.md),
[ステートレスリクエストと明示的なハンドル](17-stateless-core/README.md),
[複数回のやり取りを伴うユーザー入力](18-multi-round-trip/README.md) (（
URLモード：認証情報を公開せずにブラウザーで質問する),
[サブスクリプションと変更イベント](19-subscriptions/README.md),
[November peerを移行し、実行されたプロトコルを確認する](20-migrate-legacy-peer/README.md)）、または
[MCP Apps](15-mcp-apps/README.md)を試してみましょう。これらは初心者向けの学習パスの範囲を超えています。

単独のSamplingデモは削除されました。
[レッスン3.14の移動先](14-sampling/README.md)をご覧ください。3.18ではユーザーに質問し、5.6では
モデルを直接呼び出します。

**任意 — クラウドが必要:** [Foundry Toolboxとは？](16-foundry-toolbox/README.md)
では、Microsoft Foundryのツールボックスに含まれるツールを一覧表示します。Azureの (有料リソース)
が必要なため、無料の初心者向け学習コースには含まれません。

Model Context Protocol（ (MCP) ）は、アプリケーションがLLMにコンテキストを提供する方法を標準化するオープンプロトコルです。MCPはAIアプリケーションのUSB-Cポートのようなものだと考えてください。AIモデルをさまざまなデータソースやツールに接続するための標準化された方法を提供します。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- C#、Java、Python、TypeScript、JavaScriptでMCPの開発環境を設定する
- カスタム機能を備えた基本的なMCPサーバーを構築してデプロイする (リソース、プロンプト、ツール)
- MCPサーバーに接続するホストアプリケーションを作成する
- MCPの実装をテストしてデバッグする
- よくあるセットアップ上の課題とその解決方法を理解する
- MCPの実装を一般的なLLMサービスに接続する

## MCP環境のセットアップ

MCPを使い始める前に、開発環境を準備し、基本的なワークフローを理解しておくことが重要です。このセクションでは、MCPをスムーズに始められるよう、初期セットアップの手順を説明します。

### 前提条件

MCPの開発を始める前に、次のものを用意してください。

- <strong>開発環境</strong>: 選択した言語に対応するもの (C#、Java、Python、TypeScript、またはJavaScript)
- **IDE/エディター**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm、または最新のコードエディター
- <strong>パッケージマネージャー</strong>: NuGet、Maven、/Gradle、pip、またはnpm/yarn
- **APIキー**: 外部AIサービスを呼び出す例でのみ必要です。最初の
  ローカルサーバーとクライアントには不要です。キーをソース管理に含めないでください。


### 公式SDK

以降の章では、Python、TypeScript、
Java、.NETを使った実装を紹介します。公式SDKは次のとおりです。

MCPのSDKサポート `2026-07-28` は言語ごとに順次提供されています。
例を実行する前に、パッケージのバージョンとSDKのリリースノートを確認し、
サポートされているプロトコルのリビジョンを確認してください。以下の
[公式SDK一覧](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoftとの協力のもとで保守されています
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AIとの協力のもとで保守されています
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 公式のTypeScript実装
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 公式のPython実装 (`MCPServer`（ `FastMCP` SDK 2.x以前の名称は)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 公式のKotlin実装
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AIとの協力のもとで保守されています
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 公式のRust実装
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - 公式のGo実装

## 理解度を確認する

1. MCPクライアントとMCPサーバーの違いは何ですか？
2. ローカルサーバーをサブプロセスとして起動するトランスポートはどれですか？
3. サーバーをほかのユーザーに公開する前に、何を学ぶべきですか？

MCPクライアントはサーバーに接続し、サーバーはツールなどの機能を公開します。
stdioトランスポートはローカルのサブプロセスを使用します。サーバーを公開する前に、
セキュリティの段階を学びましょう。

## 重要なポイント

- 言語別のSDKを使えば、MCP開発環境は簡単にセットアップできます
- MCPサーバーの構築では、明確なスキーマを持つツールを作成して登録します
- MCPクライアントはサーバーやモデルに接続し、拡張された機能を活用します
- 信頼性の高いMCP実装にはテストとデバッグが欠かせません
- デプロイ方法には、ローカル開発からクラウドベースのソリューションまであります

## 実践

このセクションのすべての章で扱う演習を補完するサンプル集を用意しています。また、各章にも独自の演習や課題があります。

- [Java計算機](./samples/java/calculator/README.md)
- [.NET計算機](./samples/csharp/README.md)
- [JavaScript計算機](./samples/javascript/README.md)
- [TypeScript計算機](./samples/typescript/README.md)
- [Python計算機](./samples/python/README.md)

## その他のリソース

- [AzureでModel Context Protocolを使ってエージェントを構築する](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 次のステップ

最初のレッスンから始めましょう。 [初めてのMCPサーバーを作成する](01-first-server/README.md)

Inspectorの後は、
[学習の進め方](#your-learning-path) に従ってセキュリティとテストの段階を進めてから、Module 4に進んでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->