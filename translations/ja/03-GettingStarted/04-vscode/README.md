# GitHub Copilot Agent モードでサーバーを利用する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップ時間を除き、45～90分。
**前提条件:** [クライアントを作成する](../02-client/README.md)、ローカルのMCP
サーバー、Visual Studio Code、GitHub Copilot拡張機能。
この演習ではNode.js 26.14.0 LTSと、リポジトリ全体のクローンを使用します。

**学習の流れ:** [前へ：LLMを使うクライアント](../03-llm-client/README.md) |
[次へ：stdioトランスポート](../05-stdio-server/README.md).

GitHub Copilotを備えたVisual Studio CodeはMCPホストです。ホストはサーバーごとに
MCPクライアントを作成し、そのサーバーのツールをエディターで利用できるようにします。
たとえば、GitHub MCPサーバーを使えば、ターミナルですべてのコマンドを入力する代わりに、
プロンプトを通じてGitHubを操作できます。

## 概要

このレッスンでは、Visual Studio CodeでMCPサーバーをCopilotセッションに
接続する方法を学びます。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- Visual Studio CodeからMCPサーバーを利用する。
- GitHub Copilotを使ってツールなどの機能を実行する。
- MCPサーバーを検出して管理するようVisual Studio Codeを設定する。

## 使い方

VS Codeのインターフェイスを使い、Copilotセッションにサーバーを追加します。起動前に、
サーバーのコマンドと権限を確認してください。

### 以前のインターフェイスの例

これらのスクリーンショットは以前のインターフェイスを示しています。Copilotセッションでは、
以下の現在の手順に従ってください。

![Agentが選択された以前のチャットモードメニュー。](../../../../translated_images/ja/chat-mode-agent.729a22473f822216.webp)
![fetchサーバーとmemoryサーバーのツールを一覧表示した以前のツール選択画面。](../../../../translated_images/ja/agent-mode-select-tools.522c7ba5df0848f8.webp)
![停止中のfetchサーバーとmemoryサーバーを表示した以前のサーバー一覧。](../../../../translated_images/ja/mcp-list-servers.fce89eefe3f30032.webp)

次のセクションでは、ビジュアルインターフェイスの使い方をさらに詳しく説明します。

## アプローチ

大まかな流れは次のとおりです。

- MCPサーバーを検出するためのファイルを設定する。
- サーバーを起動し、/そのサーバーに接続して、利用可能な機能を一覧表示する。
- GitHub Copilot Chatのインターフェイスから、その機能を使う。

流れを確認できたので、演習を通してVisual Studio CodeでMCPサーバーを使ってみましょう。

## 演習：サーバーを利用する

この演習では、GitHub Copilot Chatのインターフェイスから利用できるように、Visual Studio CodeでMCPサーバーを検出する設定を行います。

### -1- サーバーをビルドする

この例では、このリポジトリをVS Codeで開いていることを前提としています。まず
[TypeScriptの最初のサーバー](../01-first-server/solution/typescript/README.md).
をそれぞれのプロジェクトフォルダー内でビルドしてください。

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- サーバーをCopilotに追加する

1. VS Codeのチャットセッションで、 **Copilot** をセッションの対象として選択します。
1. コマンドパレットを開き、 **MCP: Add Server**, を実行して、 **Command
   (（stdio）)**.
1. を選択してから、 `node` ビルド済みのファイルへの絶対パスを入力します。
   `01-first-server/solution/typescript/build/index.js` チェックアウト内のファイルを指定してください。
   パスにスペースが含まれる場合は、引用符で囲んでください。
1. サーバーに名前を付け、 `hello-mcp`を選択します。 **Global** > **Copilot Global**.
   サーバーの信頼を確認するプロンプトを確認してから、承認してください。

このガイド付きセットアップでは、Copilotのネイティブ設定を使用します。以前の
`.vscode/mcp.json` `servers` 形式はエディターによって管理され、
非推奨のLocalハーネスに属します。条件を満たす既存の項目は転送できますが、
新しいCopilotのセットアップでデフォルトとして使用すべきではありません。
[設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
で、ワークスペースでの共有と互換性について確認してください。

### -3- ツールを実行する

1. Copilotに `hello-mcp` additionツールを使って22と1を足すよう依頼します。
1. プロンプトが表示されたら、ツール呼び出しを確認して承認します。ツール呼び出しの詳細を確認し、
   使用されたツールが `add` であり、23が返されたことを確かめてください。

サーバーが起動しない場合は、絶対パスを確認し、 `node` が
PATH上にあることを確認して、 **MCP: List Servers**. からサーバーの出力を調べてください。
詳しくは、 [MCPのトラブルシューティング](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## 課題

サーバーをCopilotに追加し、その `add` ツールを呼び出して結果を確認してください。
不要になったら、サーバーを無効にしてください。

## 解答

[解答](./solution/README.md)

## 重要なポイント

この章の重要なポイントは次のとおりです。

- GitHub Copilotを備えたVisual Studio Codeは、接続するMCPサーバーごとに
  クライアントを作成するホストです。
- サーバーとのやり取りには、GitHub Copilot Chatのインターフェイスを使います。
- Copilotのネイティブ設定は、以前のエディター管理形式とは異なります。
  共有設定ファイルにAPIキーを記載しないでください。

## 理解度を確認する

チャットの応答だけでなく、ツール呼び出しも確認するのはなぜでしょうか。ツール呼び出しの詳細には、
呼び出されたMCPツールと、その戻り値が表示されます。

## サンプル

- [Java電卓](../samples/java/calculator/README.md)
- [.NET電卓](../samples/csharp/README.md)
- [JavaScript電卓](../samples/javascript/README.md)
- [TypeScript電卓](../samples/typescript/README.md)
- [Python電卓](../samples/python/README.md)

## 追加リソース

- [Visual Studioのドキュメント](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## 次の内容

- 次へ： [stdioサーバーの作成](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->