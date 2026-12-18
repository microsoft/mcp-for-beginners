# VS Code の設定例

このレッスンでは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code で Copilot 用のローカルサーバーを構成し、従来の
エディター管理の設定形式と比較します。

## 学習内容

stdio サーバーを追加し、ツール呼び出しの結果を確認します。

## 前提条件

Copilot と [TypeScript first server](../../01-first-server/solution/typescript/README.md)
を完全なリポジトリのクローン内で作成したものを使用します。

## 現在の Copilot の設定

「 [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Copilot のセッションで、次を実行します: **MCP: Add Server**, 「 **Command (stdio)**,
を選択し、次を入力します: `node` その後に、ビルド済みの `build/index.js`.
名前を `hello-mcp` にして **Global** > **Copilot Global**. Copilot に依頼して
その `add` ツールを使わせ、ツールの結果を確認します。詳しい手順は [レッスン](../README.md)
を参照してください。

## 従来の設定例

以下の設定は、非推奨の
Local harness に対する古いエディター管理の例です。対象となるエントリは Copilot に転送できますが、
.NET の例にある Local 固有の入力プロンプトは転送できません。
[設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再利用する前に確認してください。

### 従来のエディター管理方式の mcp.json

参考として使うファイルは次のとおりです: [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。これを `.vscode` VS Code で開くワークスペース内のフォルダーにコピーします。

サーバーエントリを必要に応じて変更し、実行する完全なコマンドを指定します。絶対パスを使用するか、 `${workspaceFolder}`: 相対パス（例: `build/index.js` は、開いたワークスペースがサーバー自身のフォルダーの場合にのみ機能します。

上記の例のファイルでは、サーバーエントリは次のようになっています。このリポジトリをワークスペースとして開き、TypeScript サーバーを [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)から起動する想定なので、先にそのサーバーをビルドしてください:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

GitHub リポジトリのルートを入力する必要がある場合があります。これは次のコマンドから取得できます: `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js のエントリは、次を実行することに相当します: `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET のエントリは、 `${workspaceFolder}` の代わりに `${input:repository-root}` を使用する場合も、リポジトリをワークスペースとして開いていれば動作します。

- サーバーファイルの場所や、選択したランタイムとサーバーの場所に応じて起動に必要な内容に合わせて、このサーバーエントリを変更してください。

## 従来のサーバーの機能を使う

- 追加したら `play` アイコンをクリックします。 *mcp.json* を *.vscode* フォルダーに追加すると、

    利用可能なツール数が増え、ツールアイコンが変わるのを確認できます。ツールアイコンは GitHub Copilot のチャット入力欄のすぐ上にあります。

## 従来のインターフェースでツールを実行する

- チャットウィンドウに、ツールの説明に合うプロンプトを入力します。たとえば、ツール `add` を呼び出すには、「add 3 to 20」のように入力します。

    次の図のように、ツールを実行するため選択するよう促す表示が、チャットテキストボックスの上に表示されるはずです:

    ![ツール add の実行許可を求める以前のチャットインターフェース。](../../../../../translated_images/ja/vscode-agent.d5a0e0b897331060.webp)

    ツールを選択すると、先ほどの例のようなプロンプトであれば「23」という数値結果が表示されます。

## トラブルシューティング

Copilot がサーバーを起動できない場合は、サーバーがビルド済みであること、および
設定された絶対パスが指す先が `build/index.js`.

## 理解度を確認する

「 `${workspaceFolder}` 」はエディター管理の例で何を指していますか？これは
VS Code で開いたフォルダーを指すため、サーバーのパスはその
フォルダーからの相対パスである必要があります。ネイティブの Copilot 設定では別の形式を使います。

## まとめ

現在の Copilot の設定と従来のエディター管理設定では、サーバー登録に異なる
形式を使用します。

## 次のステップ

次に進み、 [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->