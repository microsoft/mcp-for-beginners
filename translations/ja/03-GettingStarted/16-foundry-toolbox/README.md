# Foundry Toolboxとは？

**任意 – クラウドが必要.** このレッスンは無料の初心者向けトラックには含まれません。

**レベル:** 中級；任意。 **所要時間の目安:** 所要時間は15分です。
すでにツールボックスがある場合の実践手順は、
読了まで含めると30～45分です。 **前提条件:** [クライアントを作成する](../02-client/README.md),
[サーバーを調査してデバッグする](../13-mcp-inspector/README.md)、および
[Toolkit、Toolbox、bridgeの違い](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**任意の学習パス:** 「 [サーバーを調査してデバッグする](../13-mcp-inspector/README.md);
」の後に [学習パスに戻ってください](../README.md#your-learning-path).

> [!WARNING]
> **Azureの有料リソースが必要 (有料リソース).** Azureサブスクリプション、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> のツールボックスを含むプロジェクト、およびデプロイ済みのモデルが必要です。これらのリソースは存在している間、料金が発生する場合があります。無料の初心者向けトラックを進めている場合は、このレッスンをスキップしてください。
> コースの後半でこれらが必要になることはありません。
> この先のコースには依存しません。

<!-- Separate callouts. -->

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホスト型エンドポイントに関する注意:** この対象が適用されるのは、このコースのローカルコードと
ツールのみであり、Microsoftのホスト型サービスには適用されません。このレッスンでは、ホスト型 Foundry Toolbox エンドポイントがどの MCP リビジョンを使用しているかを確認しておらず、コースでもそのエンドポイントを
に対してテストしていません。何らかの動作を前提にする前に、
ドキュメントを確認し、クライアントが実際にネゴシエートするプロトコルバージョンも確認してください。 `2026-07-28`に依存する前に、 `2026-07-28`
動作を
[Foundry Toolbox のドキュメント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
およびクライアントが実際にネゴシエートするプロトコルバージョンを確認してください。
[ステップ3のスクリプト](#step-3-list-tools-with-python) に表示されます。進捗状況は
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完了したらクリーンアップする

このレッスンではツールボックスから読み取るだけなので、リソースは作成されません。このレッスンのためだけにツールボックスまたはプロジェクトを作成した場合は、
後で削除して、料金が発生しないようにしてください。
手順は次のとおりです。

1. シェルからアクセストークンを消去する (参照： [ステップ1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` （PowerShellの場合）、または `unset TOKEN` （bashの場合）。
2. 次のコマンドでツールボックスを削除します。
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25以降と `microsoft.foundry` 拡張機能を使用するか、)または削除します
   Foundry Toolkit の Toolboxes タブから削除します。

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ツールボックスを削除すると、そのエンドポイントは動作しなくなります。
3. このレッスンのためだけにリソースグループを作成した場合は、Azureポータルでリソースグループを削除するか、
   削除してください。 `azd down` を作成したプロジェクトフォルダーから実行すると、
   そのリソースグループが作成されます。 `azd down` これを実行すると、そのリソースグループ内のすべてが完全に削除されます。
   そのため、共有プロジェクトや既存のプロジェクトに対して実行しないでください。詳細は
   [リソースのクリーンアップ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 学習内容

このレッスンを終えると、次のことができるようになります。

- Foundry toolboxとは何か、どの種類のツールをまとめられるかを説明する。
- エージェントがツールボックスに接続する方法を説明する。
- Microsoft Entra IDでサインインし、MCP InspectorとPython MCPクライアントを使ってツールボックスのツールを一覧表示する。
  Python MCPクライアントでも一覧表示する。
- なぜ `require_approval=always` だけではツール呼び出しを停止できないのかを説明する。

## Toolkit、Toolbox、bridgeはそれぞれ別のもの

**Foundry Toolkit** はVS Code拡張機能です。 **Foundry Toolbox** は、管理された
Foundryプロジェクト内のMCPエンドポイントで、このレッスンで扱うものです。
**MCP bridge** は [レッスン5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
で扱う、独自のコードがMCPツールをエージェントに渡すコース内のパターンです。詳細は
比較表 [を](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) および
用語集 [を参照してください。](../../00-Introduction/glossary.md#foundry-toolbox).

## ツールボックスとは？

「 [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
」は、Foundryが **1つのMCP互換
エンドポイント**. を通じて公開する、厳選されたツールのセットです。Foundryプロジェクトで一度作成すれば、アクセス権を持つエージェントやMCPクライアントは、
そのツールを検出して使用できます。各ツールの資格情報は、エージェントのコードではなく、プロジェクトの接続に保存されます。
各ツールの資格情報はプロジェクトの接続に保存され、エージェントのコードには保存されません。

ツールボックスを変更するたびに、変更不可の <strong>バージョン</strong>. が作成されます。最初のバージョンが
となり、 `default_version`後続のバージョンは、エージェントに表示される前に昇格させる必要があります。
それらが表示されます。

### ツールボックスにまとめられるツールの種類

「 [サポートされているツールの一覧](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
によると、1つのツールボックスには次のものを組み合わせられます。

- [MCPサーバー](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  以下を含む： [コネクタの名前空間を基盤とするマネージドMCPサーバー](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>プレビュー</strong>)
- [OpenAPIツール](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [エージェント間通信 (A2A) ツール](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web検索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、コードインタープリター、ファイル検索、ブラウザー
  自動化、Fabric IQ、Work IQ、リマインダーツール
- [ツール検索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  これは `tool_search` や `call_tool` 大規模なツールボックス向けのヘルパーを追加します
- [スキル](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>プレビュー</strong>)

一部のエージェントツールはツールボックスに含められません。たとえば
[関数呼び出し](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
すべてのツールの種類が、すべてのリージョンやモデルで利用できるわけではありません。

## ツールボックスとエージェントの接続方法

ツールボックスは、Streamable HTTP経由でアクセスするMCPサーバーです。呼び出し元は
スコープに対するMicrosoft Entraベアラートークンを `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*テキストによる説明:* エージェントまたはMCPクライアントは、Entraトークンを使って1つのツールボックスエンドポイントにMCPリクエストを送信します。
ツールボックスは各呼び出しを、対応するMCPサーバー、OpenAPIツール、A2Aエージェント、または組み込みツールに転送します。
その際、プロジェクトの接続に保存された資格情報が使用されます。
プロジェクトの接続に保存された資格情報を使用します。

一般的な接続方法：

- <strong>ホスト型エージェント</strong> Microsoftが管理する
  [Pythonおよび.NETの統合](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (を参照 [ホスト型エージェント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** は [Foundry ToolboxをLangChainで使用する](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任意のMCPクライアント**, たとえば、この
  レッスンのMCP InspectorやPythonクライアントを使って、ツールボックスが公開するツールを確認できます。

ツールボックスには2つの [エンドポイントパターン](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 役割 | エンドポイント | 用途 |
| --- | --- | --- |
| 利用者 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | エージェントを接続します。常に `default_version` |
| 開発者 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 昇格前に特定のバージョンをテストします |

`{project_endpoint}` のようになります
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 承認はエージェントの役割

ツールボックスでは、ツールに `require_approval=always`を設定できます。エンドポイントは **そのツールの呼び出しを
ブロックしません** `tools/call` 。誰にも確認を求めずに、エージェントがツールを呼び出すことは可能です。
エージェント独自のコードで、ツール名と引数をユーザーに表示し、
承認を待ってから呼び出す必要があります。システムプロンプトだけでは、
これを強制できません。詳細は
[ツール承認の強制](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
、「 [クライアントにLLMを追加する](../03-llm-client/README.md),
」の承認ガイダンス、および`yes` 型付き承認（
[レッスン5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

）を参照してください。ツールの一覧表示は実行ではありません。このレッスンの例では、ツールの一覧表示のみを行います。

## 開始する前に

必要なもの：

- ツールボックスをすでに含む既存のFoundryプロジェクト。作成する場合は、次の手順に従ってください。
  [ツールボックスの作成と管理](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  または [ツールボックスのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- プロジェクトに対する **Foundry User** ロール
  ([前提条件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 「 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  をインストールし、 `az login` プロジェクトを所有するテナントにサインインしていること。
- MCP Inspector用のNode.js 26.14.0 LTS、およびPythonクライアント用のPython 3.13。

### ツールボックスのエンドポイントを取得する

「 <strong>利用者</strong> エンドポイント」を使用します。次のいずれかの方法で取得できます。

- VS Codeで、 **Foundry Toolkit** をアクティビティバーから選択します。「
  **My Resources**, でプロジェクトを展開し、 **Tools**. を選択します。「 **Toolboxes**
  」タブで、 **Endpoint URL** 列の値をコピーします。
- または、 `azd ai toolbox show <toolbox-name>` を実行し、上記の
  利用者向けパターン

からURLを組み立てます。

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bashの場合：

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ステップ1：サインインしてトークンを取得する

Inspectorにはベアラートークンが必要です。Foundry用の有効期間が短いEntraトークンを取得し、
環境変数に保存します。URLにトークンを含めないでください。

PowerShell：

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash：

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> トークンはパスワードと同様に扱ってください。表示、共有、コミットはしないでください。
> コマンドラインで入力したトークンは、シェル履歴やプロセス一覧に残る可能性があります。
> そのため、作業が終わったら変数を消去してください。 (参照：
> [クリーンアップ](#clean-up-when-you-finish)).

## ステップ2：MCP Inspectorでツールを一覧表示する

固定バージョンのInspector CLIをツールボックスに対して実行します。Inspectorは `tools/list` を送信し、
結果を表示します。

PowerShell：

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash：

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

結果の各ツールには、 `name`、 `description`、 `inputSchema`、さらに
ツールボックスのツールの場合は、 `_meta.tool_configuration.require_approval` 値が含まれます。
Inspectorは、表示時に機密ヘッダーをマスクします。Inspectorのその他のオプションについては、
を参照してください。 [サーバーを調査してデバッグする](../13-mcp-inspector/README.md).

## ステップ3：Pythonでツールを一覧表示する

この [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) スクリプトは
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
を使ってサインインします。これは既存の `az login` セッションを再利用します。ツールボックスに接続し、すべてのツールを一覧表示して、各ツールの名前、承認設定、説明を表示します。
ツールを呼び出すことはなく、
トークンを表示することもありません。

次の `16-foundry-toolbox/python` フォルダーから：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

スクリプトは環境変数から `TOOLBOX_ENDPOINT` を読み取ります。代わりに
`.env.example` を `.env` にコピーして、そこにエンドポイントを貼り付けることもできます。 `.env` は
Gitによって無視されます。変数が設定されていない場合、スクリプトはサインインする前に停止します。

スクリプトの主要部分では、トークンをヘッダーとして送信し、ツールを要求します。

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` により、サーバーが必要とする場合は、クライアントが古い接続ハンドシェイクにフォールバックできます。
スクリプトは、クライアントが実際にネゴシエートしたプロトコルバージョンを表示するため、
ツールボックスで使用されたバージョンを確認できます。

出力例 (あくまで例です。ツール名、バージョン、説明は
異なります。):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

もし `send_email` がエージェントによって使われる場合、エージェントのコードでは、
呼び出す前にユーザーに確認する必要があります。

## その他の言語

Microsoftが提供するツールボックスの統合は、 **Pythonと.NET** のみです。そのため、この
レッスンにはTypeScript、Java、Rustのサンプルは含まれていません。別の言語からツールボックスを呼び出すには、
通常のMCP Streamable HTTPクライアントを使用し、独自のEntraトークンを取得して、
用のトークンを取得し、 `https://ai.azure.com/.default`ホスト型エージェントの
ランタイムコントラクトを自分で実装します。
([ホスト型エージェントでツールボックスを使用する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
カスタムのサインインコードなしで示せるようになった段階で、他の言語のサンプルも追加する予定です。
カスタムのサインインコードが不要になったら追加する予定です。

## トラブルシューティング

| 症状 | 確認する内容 |
| --- | --- |
| HTTP 401 | トークンの有効期限が切れているか、誤ったスコープが使われています。 `https://ai.azure.com/.default`. |
| Foundry用の新しいトークンを取得してください。 | アクセスチェックは2つあります。ツールボックスを呼び出すユーザーのアクセスと、ツールボックスから各下流ツールへのアクセスです。まず、プロジェクト、バージョン、ロールを確認してください。詳細は [ツールボックスの認証](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ツールがない、または想定より少ない | ツールボックス名と、既定のバージョンにツールがあることを確認してください。MCP、A2A、OpenAPIツールの場合は、接続とアクセス許可を確認してください。組み込みツールはまだプロビジョニング中の場合があります。数秒待ってから再試行してください。 |
| 新しいバージョンのツールが表示されない | コンシューマーエンドポイントが提供するのはデフォルトバージョンのみです。 [バージョンを昇格する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)。または、開発者エンドポイントでテストしてください。 |
| その他 | 次の項目を確認 [トラブルシューティング](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) と [検出エラーの診断](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。サポートへの問い合わせにトークンを含めないでください。 |

## 理解度を確認する

1. 管理対象の MCP エンドポイントは Foundry Toolkit と Foundry Toolbox のどちらですか？
   *Foundry Toolbox です。Foundry Toolkit は VS Code 拡張機能です.*
2. ツールには `require_approval=always`と表示されています。ツールボックスは、誰も承認していない
   `tools/call` を拒否しますか？ *いいえ。エージェントのコードでは、ユーザーに確認する必要があります
   まず.*
3. エージェントでコンシューマーエンドポイントを使うのはなぜですか？ *常にデフォルト
   バージョンを提供するため、新しいバージョンを昇格してもエージェントのコードを変更する必要がありません.*

## まとめと次のステップ

Foundry Toolbox を使うと、さまざまな種類のツールを1つの MCP エンドポイントの背後にまとめ、サインインした状態で
Microsoft Entra ID を使います。Inspector と Python でツールの一覧を取得しましたが、
どれも実行していません。忘れずに [クリーンアップして](#clean-up-when-you-finish),
その後、 [学習パスに戻ってください。](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->