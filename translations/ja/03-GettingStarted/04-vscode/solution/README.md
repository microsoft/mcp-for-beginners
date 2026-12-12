# VS Code の構成例

このレッスンでは、 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code で Copilot 用のローカルサーバーを構成し、従来の
エディター管理の構成形式と比較します。

## 学べること

stdio サーバーを追加し、ツール呼び出しの結果を確認します。

## 前提条件

Copilot を備えた VS Code と、 [TypeScript ファーストサーバー](../../01-first-server/solution/typescript/README.md)
をリポジトリ全体のクローン内でビルドしておきます。

## 現在の Copilot のセットアップ

次をビルドします。 [TypeScript ファーストサーバー](../../01-first-server/solution/typescript/README.md).
Copilot セッションで、次を実行します **MCP: Add Server**, を選択し、 **Command (stdio)**,
を選択して、次を入力します `node` 続けて、ビルド済みのものへの絶対パスを入力します `build/index.js`.
名前を付けて `hello-mcp` 次を選択します **Global** > **Copilot Global**. Copilot に依頼して
その `add` ツールを使用し、ツールの結果を確認します。詳しい手順については、 [レッスン](../README.md)
をご覧ください。

## 従来の構成例

以下は、非推奨となった
Local harness 用の古いエディター管理の例です。対象となるエントリは Copilot に転送できますが、
.NET の例にある Local 固有の入力プロンプトは転送できません。再利用する前に、
[構成リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
をご覧ください。

### 従来のエディター管理の mcp.json

参考用のファイルを次に示します。 [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。これを、 `.vscode` VS Code で開くワークスペース内のフォルダーにコピーします。

サーバーエントリを必要に応じて変更し、実行するコマンド全体を指定します。絶対パスを使用するか、 `${workspaceFolder}`：次のような相対パスは `build/index.js` 開いたワークスペースがサーバー自身のフォルダーである場合にのみ機能します。

前述の例のファイルでは、サーバーエントリは次のようになっています。リポジトリをワークスペースとして開いたことを前提に、TypeScript サーバーを次の場所から起動します [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)。そのため、まずこのサーバーをビルドします。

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

GitHub リポジトリのルートを入力する必要がある場合があります。これは次のコマンドで取得できます。 `git rev-parse --show-toplevel`.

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

node.js のエントリは、次を実行することに相当します `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`。.NET のエントリでは、代わりに `${workspaceFolder}` を使用することもできます `${input:repository-root}` リポジトリをワークスペースとして開いている場合。

- サーバーファイルの場所や、選択したランタイムとサーバーの場所に応じた起動方法に合わせて、このサーバーエントリを変更します。

## 従来のサーバーの機能を利用する

- 次の `play` アイコンをクリックします。追加した *mcp.json* を *.vscode* フォルダーに追加すると、

    利用可能なツール数が増えるようにツールアイコンが変化することを確認します。ツールアイコンは GitHub Copilot のチャット入力欄のすぐ上にあります。

## 従来のインターフェースでツールを実行する

- チャットウィンドウに、ツールの説明に合ったプロンプトを入力します。たとえば、ツールを起動するには `add` 「add 3 to 20」のように入力します。

    次の例のように、ツールを実行するために選択するよう促す表示が、チャット入力欄の上に表示されます。

    ![add ツールの実行許可を求める以前のチャットインターフェース。](../../../../../translated_images/ja/vscode-agent.d5a0e0b897331060.webp)

    ツールを選択すると、前述のようなプロンプトの場合、「23」という数値結果が表示されます。

## トラブルシューティング

Copilot がサーバーを起動できない場合は、サーバーがビルド済みであること、および
設定した絶対パスが `build/index.js`.

## 理解度チェック

は何を `${workspaceFolder}` エディター管理の例で指していますか？これは、VS Code で開いた
フォルダーを指すため、サーバーのパスはその
フォルダーからの相対パスである必要があります。ネイティブの Copilot 構成では異なる形式を使用します。

## まとめ

現在の Copilot のセットアップと従来のエディター管理構成では、サーバーの登録に異なる
形式を使用します。

## 次のステップ

次は、 [stdio トランスポート](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->