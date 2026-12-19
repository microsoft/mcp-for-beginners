# GitHub Copilot Agent モードでサーバーを利用する

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き45～90分。
**前提条件:** [クライアントを作成する](../02-client/README.md)、ローカル MCP
サーバー、Visual Studio Code、GitHub Copilot 拡張機能。
この演習では Node.js 26.14.0 LTS とリポジトリ全体のクローンを使用します。

**学習の流れ:** [前へ：LLM を使うクライアント](../03-llm-client/README.md) |
[次へ：stdio トランスポート](../05-stdio-server/README.md).

GitHub Copilot を備えた Visual Studio Code は MCP ホストです。ホストは
サーバーごとに MCP クライアントを作成し、そのサーバーのツールを
エディターで利用できるようにします。たとえば、GitHub MCP サーバーを使えば、
ターミナルですべてのコマンドを入力する代わりに、プロンプトから GitHub を操作できます。

## 概要

このレッスンでは、Visual Studio Code の Copilot セッションに MCP サーバーを
接続する方法を説明します。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- Visual Studio Code 経由で MCP サーバーを利用する。
- GitHub Copilot 経由でツールなどの機能を実行する。
- MCP サーバーを検出して管理できるように Visual Studio Code を設定する。

## 使い方

VS Code のインターフェースを使って、サーバーを Copilot セッションに追加します。サーバーを起動する前に、
サーバーのコマンドと権限を確認してください。

### 以前のインターフェースの例

これらのスクリーンショットは以前のインターフェースを示しています。Copilot セッションでは、
以下の最新の手順に従ってください。

![Agent が選択された以前のチャットモードメニュー。](../../../../translated_images/ja/chat-mode-agent.729a22473f822216.webp)
![fetch および memory サーバーのツールが表示された以前のツール選択画面。](../../../../translated_images/ja/agent-mode-select-tools.522c7ba5df0848f8.webp)
![停止中の fetch および memory サーバーが表示された以前のサーバー一覧。](../../../../translated_images/ja/mcp-list-servers.fce89eefe3f30032.webp)

以降のセクションでは、ビジュアルインターフェースの使い方を詳しく説明します。

## アプローチ

大まかな手順は次のとおりです。

- MCP サーバーを検出できるようにファイルを設定する。
- 起動する/そのサーバーに接続して、利用可能な機能を一覧表示する。
- GitHub Copilot Chat インターフェースを通じて、それらの機能を使用する。

流れがわかったところで、演習を通じて Visual Studio Code から MCP サーバーを使ってみましょう。

## 演習：サーバーの利用

この演習では、GitHub Copilot Chat インターフェースから MCP サーバーを利用できるように、Visual Studio Code でサーバーを検出するための設定を行います。

### -1- サーバーをビルドする

この例では、このリポジトリを VS Code で開いていることを前提としています。また、
[最初の TypeScript サーバー](../01-first-server/solution/typescript/README.md).
を独自のプロジェクトフォルダーで先にビルドしてください。

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Copilot にサーバーを追加する

1. VS Code のチャットセッションで、 **Copilot** をセッションの対象として選択します。
1. コマンドパレットを開き、 **MCP: Add Server**, を実行して、 **Command
   (stdio)**.
1. を選択します。 `node` を入力し、その後にビルド済みファイルの
   `01-first-server/solution/typescript/build/index.js` チェックアウト内での絶対パスを入力します。
   パスにスペースが含まれる場合は、引用符で囲んでください。
1. サーバーに名前を付け `hello-mcp`、 **Global** > **Copilot Global**.
   を選択します。承認する前に、サーバーの信頼確認プロンプトを確認してください。

ガイド付きセットアップでは、Copilot のネイティブ設定を使用します。以前の
`.vscode/mcp.json` `servers` 形式はエディターが管理するもので、非推奨の
Local ハーネスに属します。条件を満たす既存の項目は転送できますが、
新しい Copilot セットアップの既定として使用すべきではありません。
[設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
で、ワークスペース共有と互換性について確認してください。

### -3- ツールを実行する

1. Copilot に `hello-mcp` 加算ツールを使って 22 と 1 を足すように依頼します。
1. プロンプトが表示されたら、ツール呼び出しを確認して承認します。ツール呼び出しの詳細を確認し、
   その呼び出しで `add` ツールが使用され、23 が返されたことを確認します。

サーバーが起動しない場合は、絶対パスを確認し、 `node` が
PATH 上にあることを確認して、 **MCP: List Servers**. からサーバーの出力を調べてください。
詳しい情報については、 [MCP のトラブルシューティング](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## 課題

サーバーを Copilot に追加し、その `add` ツールを呼び出して、結果を確認します。
その後、不要になったらサーバーを無効にしてください。

## 解答

[解答](./solution/README.md)

## 重要なポイント

この章の重要なポイントは次のとおりです。

- GitHub Copilot を備えた Visual Studio Code はホストであり、接続する MCP サーバー
  ごとにクライアントを作成します。
- サーバーとのやり取りには GitHub Copilot Chat インターフェースを使います。
- Copilot のネイティブ設定は、以前のエディター管理形式とは異なります。
  共有設定ファイルに API キーを記載しないでください。

## 理解度を確認する

チャットの応答だけでなく、ツール呼び出しも確認する必要があるのはなぜでしょうか。ツール呼び出しの詳細には、
どの MCP ツールが呼び出され、何が返されたかが表示されます。

## サンプル

- [Java 電卓](../samples/java/calculator/README.md)
- [.NET 電卓](../samples/csharp/README.md)
- [JavaScript 電卓](../samples/javascript/README.md)
- [TypeScript 電卓](../samples/typescript/README.md)
- [Python 電卓](../samples/python/README.md)

## 追加リソース

- [Visual Studio のドキュメント](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## 次の内容

- 次へ： [stdio サーバーの作成](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->