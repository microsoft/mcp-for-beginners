# Foundry Toolbox とは？

**任意 – クラウドが必要.** このレッスンは無料の初心者向けトラックには含まれていません。

**レベル:** 中級。任意です。 **所要時間の目安:** 所要時間は
ツールボックスをすでにお持ちの場合、実践手順は15分、
読了まで含めると30～45分です。 **前提条件:** [クライアントを作成する](../02-client/README.md),
[サーバーを調査してデバッグする](../13-mcp-inspector/README.md)、および
[Toolkit、Toolbox、bridge の違い](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**任意の進め方:** 後で [サーバーを調査してデバッグする](../13-mcp-inspector/README.md);
その後、 [学習パスに戻ってください](../README.md#your-learning-path).

> [!WARNING]
> **Azure が必要 (有料リソース).** Azure サブスクリプション、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> プロジェクトとツールボックス、デプロイ済みモデルが必要です。これらのリソースは、
> 存在している間は料金が発生する場合があります。無料の初心者向け
> トラックを進めている場合は、このレッスンをスキップしてください。コースの後半で必要になることはありません。

<!-- Separate callouts. -->

> このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホスト型エンドポイントに関する注意:** この対象バージョンは、このコースのローカルコードと
ツールに適用されるものであり、Microsoft のホスト型サービスには適用されません。このレッスンでは、ホスト型 Foundry Toolbox エンドポイントがどの MCP
リビジョンを使用しているかを保証しておらず、コースでもそのエンドポイントを
に対してテストしていません。何らかの `2026-07-28`動作を前提にする前に、 `2026-07-28`
を確認し、
[Foundry Toolbox のドキュメント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
クライアントが実際にネゴシエートするプロトコル バージョンを確認してください。
[ステップ 3 のスクリプト](#step-3-list-tools-with-python) それを出力します。進捗は
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完了したらクリーンアップする

このレッスンではツールボックスから読み取るだけなので、リソースは作成されません。このレッスンのためだけに
ツールボックスやプロジェクトを作成した場合は、料金の発生を止めるために、後で削除してください。
手順:

1. シェルからアクセス トークンを消去する (を参照 [ステップ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell の場合、または `unset TOKEN` bash の場合。
2. 以下を使用してツールボックスを削除します:
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` バージョン 1.25 以降と `microsoft.foundry` 拡張機能)、または
   Foundry Toolkit の Toolboxes タブから削除します:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ツールボックスを削除すると、そのエンドポイントは動作しなくなります。
3. このレッスンのためだけにリソース グループを作成した場合は、Azure portal でリソース
   グループを削除するか、プロジェクト フォルダーから `azd down` を実行してください。これは
   そのリソース グループを作成したコマンドです。 `azd down` これを実行すると、そのリソース グループ内のすべてが完全に削除されるため、
   共有プロジェクトや既存のプロジェクトに対して実行しないでください。詳しくは
   [リソースのクリーンアップ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 学習内容

このレッスンを終えると、次のことができるようになります。

- Foundry toolbox とは何か、どの種類のツールをまとめられるかを説明する。
- エージェントがツールボックスに接続する仕組みを説明する。
- Microsoft Entra ID でサインインし、MCP Inspector と Python MCP クライアントを使って、ツールボックスのツールを一覧表示する。
  さらに Python MCP クライアントでも一覧表示する。
- なぜ `require_approval=always` だけではツール呼び出しを止められないのかを説明する。

## Toolkit、Toolbox、bridge はそれぞれ別のもの

**Foundry Toolkit** は VS Code 拡張機能です。 **Foundry Toolbox** はマネージド
Foundry プロジェクト内の MCP エンドポイントで、このレッスンではこれを扱います。
**MCP bridge** は、 [レッスン 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
で扱う、独自のコードで MCP ツールをエージェントに渡すコース内のパターンです。詳しくは
を参照してください。 [比較表](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) と
用語集 [を参照してください。](../../00-Introduction/glossary.md#foundry-toolbox).

## ツールボックスとは？

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
は、Foundry が次の方法で公開する厳選されたツールのセットです。 **単一の MCP 互換
エンドポイント**. Foundry プロジェクトで一度作成すれば、アクセス権を持つエージェントや MCP クライアントは、
そのツールを検出して使用できます。各ツールの資格情報は、エージェントのコードではなく、
プロジェクトの接続に保存されます。

ツールボックスを変更するたびに、変更不可の <strong>バージョン</strong>. が作成されます。最初のバージョンが
になります `default_version`。後続のバージョンは、エージェントから
見えるようになる前に昇格させる必要があります。

### ツールボックスにまとめられるツールの種類

によると、 [サポートされているツールの一覧](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
1つのツールボックスに次のものを組み合わせられます。

- [MCP サーバー](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  以下を含む [コネクタ名前空間を利用するマネージド MCP サーバー](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>プレビュー</strong>)
- [OpenAPI ツール](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [エージェント間通信 (A2A) ツール](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web 検索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、コード インタープリター、ファイル検索、ブラウザー
  自動化、Fabric IQ、Work IQ、リマインダー ツール
- [ツール検索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  これは `tool_search` と `call_tool` 大規模なツールボックス向けのヘルパーを追加します
- [スキル](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>プレビュー</strong>)

一部のエージェント ツールはツールボックスに追加できません。たとえば、
[関数呼び出し](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
すべてのツールの種類が、すべてのリージョンやモデルで利用できるわけではありません。

## ツールボックスとエージェントの接続方法

ツールボックスは、Streamable HTTP 経由でアクセスする MCP サーバーです。呼び出し側は
Microsoft Entra のベアラー トークンをスコープに指定して送信します `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*テキストでの説明:* エージェントまたは MCP クライアントは、Entra
トークンを使って1つのツールボックス エンドポイントに MCP リクエストを送信します。ツールボックスは、
プロジェクトの接続に保存されている資格情報を使って、各呼び出しを対応する
MCP サーバー、OpenAPI ツール、A2A エージェント、または組み込みツールに転送します。

一般的な接続方法:

- <strong>ホスト型エージェント</strong> Microsoft がメンテナンスする
  [Python および .NET の統合](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (については、 [ホスト型エージェント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** については、 [Foundry Toolbox を LangChain で使用する](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任意の MCP クライアント**, MCP Inspector や、この
  レッスンで使う Python クライアントなど。ツールボックスが公開するツールの確認に使います。

ツールボックスには2種類の [エンドポイント パターン](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 役割 | エンドポイント | 用途 |
| --- | --- | --- |
| コンシューマー | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | エージェントを接続します。常に `default_version` |
| 開発者 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 昇格前に特定のバージョンをテストします |

`{project_endpoint}` のような形式です
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 承認はエージェントの役割

ツールボックスではツールに `require_approval=always`を指定できます。エンドポイントは **そのツールの
呼び出しを** `tools/call` ブロックしません。誰にも確認を求めずに、エージェントが呼び出すこともできます。
エージェント独自のコードで、ツール名と引数をユーザーに示し、
ユーザーの承認を待ってから呼び出す必要があります。システム プロンプトだけでは、
これを強制できません。詳しくは
[ツール承認の強制](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
に関するガイダンス、 [クライアントに LLM を追加する](../03-llm-client/README.md),
と、`yes` での型付き承認を参照してください。
[レッスン 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ツールの一覧表示は、ツールを実行しません。このレッスンの例では、ツールの一覧表示だけを行います。

## 開始する前に

必要なもの:

- ツールボックスがすでにある既存の Foundry プロジェクト。作成するには、
  [ツールボックスの作成と管理](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  または [ツールボックスのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- プロジェクトでの **Foundry User** ロール
  ([の前提条件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- サインイン済みの [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  で、 `az login` プロジェクトを所有するテナントにサインインしていること。
- MCP Inspector 用の Node.js 26.14.0 LTS と、Python クライアント用の Python 3.13。

### ツールボックスのエンドポイントを取得する

以下の <strong>コンシューマー</strong> エンドポイントを使用します。次のいずれかを行います。

- VS Code で、 **Foundry Toolkit** をアクティビティ バーから選択します。My Resources の下で、
  **プロジェクトを展開し、**, その後 **Tools**. Toolboxes **タブで、**
  Endpoint URL **列の値をコピーします。** または、
- を実行し、 `azd ai toolbox show <toolbox-name>` 上記のコンシューマー パターンから URL を組み立てます。
  環境変数に保存します。PowerShell の場合:

bash の場合:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

ステップ 1: サインインしてトークンを取得する

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector にはベアラー トークンが必要です。Foundry 用の有効期間が短い Entra トークンを取得し、

環境変数に保存します。URL にトークンを含めないでください。
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

トークンはパスワードと同様に扱ってください。表示、共有、コミットはしないでください。

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> コマンド ラインに入力したトークンは、シェルの履歴やプロセス
> 一覧に残ることがあります。そのため、作業が終わったら変数を消去してください。
> 方法は (を参照
> [クリーンアップ](#clean-up-when-you-finish)).

## ステップ 2: MCP Inspector でツールを一覧表示する

固定バージョンの Inspector CLI をツールボックスに対して実行します。これは `tools/list` を送信し、
結果を出力します。

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

結果に含まれる各ツールには、 `name`、 `description`、 `inputSchema`があり、
ツールボックスのツールの場合は `_meta.tool_configuration.require_approval` 値も含まれます。
Inspector は、出力時に機密ヘッダーをマスキングします。Inspector の
その他のオプションについては、 [サーバーを調査してデバッグする](../13-mcp-inspector/README.md).

## ステップ 3: Python でツールを一覧表示する

この [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) スクリプトは
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
を使ってサインインします。これは、既存の `az login` セッションを再利用します。ツールボックスに接続してすべてのツールを一覧表示し、
各ツールの名前、承認設定、説明を出力します。ツールを呼び出すことはなく、
トークンを出力することもありません。

フォルダーから `16-foundry-toolbox/python` を実行します。

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

スクリプトは環境から `TOOLBOX_ENDPOINT` を読み取ります。代わりに、
`.env.example` を `.env` にコピーして、そこにエンドポイントを貼り付けることもできます。 `.env` は
Git に無視されます。変数が設定されていない場合、スクリプトはサインイン前に停止します。

スクリプトの中核部分では、トークンをヘッダーとして送信し、ツールの一覧を要求します。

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

`mode="auto"` を使うと、サーバーが必要とする場合に、クライアントは旧式の接続ハンドシェイクにフォールバックできます。
スクリプトは、クライアントが実際にネゴシエートしたプロトコル バージョンを出力するため、
ツールボックスで使われたバージョンを確認できます。

出力例 (あくまで例です。実際のツール名、バージョン、説明は
異なります):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

が `send_email` エージェントによって使用される場合、エージェントのコードで、
呼び出す前にユーザーに確認する必要があります。

## その他の言語

Microsoft がメンテナンスしているツールボックス統合は、 **Python と .NET** のみです。そのため、この
レッスンには TypeScript、Java、Rust の例は含まれていません。別の言語からツールボックスを呼び出すには、
標準の MCP Streamable HTTP クライアントを使用し、独自の
Entra トークンを取得して、 `https://ai.azure.com/.default`ホスト型エージェントの
ランタイム コントラクトを自分で実装する必要があります
([ホスト型エージェントでツールボックスを使用する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
カスタムのサインイン コードなしで説明できるようになった時点で、
その他の言語のサンプルを追加する予定です。

## トラブルシューティング

| 症状 | 確認すること |
| --- | --- |
| HTTP 401 | トークンの有効期限が切れているか、誤ったスコープが使われています。 `https://ai.azure.com/.default`. |
| HTTP 403 | アクセス チェックは2つあります。ツールボックスを呼び出すユーザーの ID と、ツールボックスから各ダウンストリーム ツールへの呼び出しです。まずプロジェクト、バージョン、ロールを確認してください。詳しくは [ツールボックスの認証](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ツールが表示されない、または想定より少ない | ツールボックスの名前と、既定のバージョンにツールが含まれていることを確認してください。MCP、A2A、OpenAPI ツールの場合は、接続とアクセス許可を確認してください。組み込みツールはまだプロビジョニング中の可能性があります。数秒待ってから再試行してください。 |
| 新しいバージョンのツールが表示されない | コンシューマー エンドポイントは既定のバージョンのみを提供します。 [バージョンを昇格する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)か、開発者エンドポイントでテストしてください。 |
| その他 | 参照 [トラブルシューティング](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) と [検出失敗の診断](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。サポートへの問い合わせにトークンを含めないでください。 |

## 理解度を確認する

1. 管理対象の MCP エンドポイントは Foundry Toolkit と Foundry Toolbox のどちらですか？
   *Foundry Toolbox です。Foundry Toolkit は VS Code 拡張機能です.*
2. ツールは `require_approval=always`とマークされています。ツールボックスは
   `tools/call` を、誰も承認していない場合に拒否しますか？ *いいえ。エージェントのコードでは、ユーザーに確認を求めるのは
   先です.*
3. エージェントでコンシューマー エンドポイントを使う理由は何ですか？ *常に既定の
   バージョンのみを提供するため、エージェントのコードを変更せずに新しいバージョンを昇格できます.*

## まとめと次のステップ

Foundry toolbox は、多種多様なツールを1つの MCP エンドポイントの背後にまとめ、サインインには
Microsoft Entra ID を使用します。Inspector と Python でそのツールを一覧表示しました
どのツールも実行せずに確認しました。忘れずに [リソースをクリーンアップして](#clean-up-when-you-finish),
その後、 [学習パスに戻ってください](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->