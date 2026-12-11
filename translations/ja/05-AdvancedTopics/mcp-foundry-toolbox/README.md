# Foundry Toolboxでホステッドエージェントを構築する

**任意 — クラウドが必要.** このレッスンは無料の初心者向けトラックには含まれません。

**ステージ5・上級・任意.** **所要時間の目安:** 60～90分。
クラウドのプロビジョニング時間を除く。 **前提条件:**
[Foundry Toolboxとは？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(レッスン3.16) および
[MCPをFoundryエージェントに統合する](../mcp-foundry-agent-integration/README.md)
(レッスン5.13).

> [!WARNING]
> **Azureの (有料リソースが必要).** Azureサブスクリプション、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> プロジェクトとツールボックス、デプロイ済みモデルが必要です。これらのリソースは、存在している間は料金が発生する場合があります。
> 無料の初心者向けトラックを進めている場合は、このレッスンをスキップしてください。
> コースの後半でこのレッスンが必須になることはありません。完了したら、次の手順に従ってください。
> [完了後にクリーンアップする](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> このレッスンが対象とするのは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホステッドエンドポイントに関する注意:** この対象が適用されるのは、このコースのローカルコードと
ツールのみで、Microsoftのホステッドサービスには適用されません。このレッスンでは、ホステッドFoundry ToolboxエンドポイントがどのMCPリビジョンに対応するかを保証しておらず、コースでも
そのエンドポイントを
に対してテストしていません。ここでのサンプルは、ツールボックスを `2026-07-28`経由して呼び出します。
Microsoftのエージェントライブラリを使っているため、プロトコルバージョンは表示されません。
何らかの `2026-07-28` 動作を前提にする前に、
[Foundry Toolboxのドキュメント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
を確認し、
[レッスン3.16の一覧表示スクリプト](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
を実行して、ツールボックスがネゴシエートするバージョンを表示してください。進捗を次で確認できます。
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 学習内容

このレッスンを終えると、次のことができるようになります。

- Foundry
  ツールボックスからツールを取得する、Pythonまたは.NETのホステッドエージェントを実行する。
- が `require_approval=always` 単独ではツール呼び出しを停止しないことを示し、
  呼び出し側に承認チェックを追加して、先にユーザーに確認する。
- エージェントを特定のツールボックスバージョンに固定し、昇格の仕組みを説明する。
- 大規模なツールボックスでツール検索を有効にするタイミングを説明する。
- ツールボックスがユーザーに代わって下流ツールにサインインする仕組みを説明する。

## Toolkit、Toolbox、bridgeはそれぞれ別物

**Foundry Toolkit** は、
ツールボックス用のひな形コードを生成できるVS Code拡張機能です。 **Foundry Toolbox** は、このレッスンで使用するマネージドMCPエンドポイントです。
**MCP bridge** （ [レッスン5.13](../mcp-foundry-agent-integration/README.md) ）
は、独自のコードからエージェントにMCPツールを渡すコース内のパターンです。詳しくは、
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
と次の用語集項目を参照してください。
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) および
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## サンプルの構成

各サンプルは2つのプログラムで構成されます。

- 1つは <strong>ホステッドエージェント</strong> で、Responsesプロトコルを提供し、
  `http://localhost:8088`を介してMCPでツールボックスに接続します。
  Microsoft Entraトークンを使い、モデルがツールを選択できるようにします。
- もう1つは小さな <strong>呼び出し側</strong> で、エージェントに質問を送信します。エージェントが承認を必要とするツールを
  実行しようとすると、呼び出し側はツール名と引数を表示し、
  実行前に確認します。 `y/N` 実行前に確認します。

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*テキストによる説明:* 呼び出し側に質問すると、呼び出し側は質問を
ホステッドエージェントに送信します。エージェントはツールボックスのツールを一覧表示します。モデルが承認を必要とするツールを選択すると、
エージェントはツールを呼び出す代わりに、承認リクエストを返します。
呼び出し側はツール名と引数を表示し、 `y`.
回答を同じ会話に送り返します。承認した場合に限り、エージェントはツールを呼び出し、
それ以外の場合はツールを使わずに回答します。

| 言語 | ホステッドエージェント | 呼び出し側 | 承認チェック |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

セットアップと実行手順は、 [Python README](python/README.md) および
[.NET README](dotnet/README.md).

## 承認は自分のコードで処理する

ツールボックスでは、ツールに `require_approval=always`
([Configure require_approval を設定できます。](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
この設定は <strong>メタデータ</strong>. です。ツールボックスのMCPエンドポイントは、 <strong>そのツールの実行を</strong>
`tools/call` ブロックしないため、誰にも確認せずにエージェントが呼び出せます。
システムプロンプトに「必ず最初に確認する」と書いても、強制力はありません。
エージェントを実行するコードで一時停止し、ユーザーに確認して、
「はい」と答えた後にだけ再開する必要があります。詳しくは、
[ツールの承認を強制する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

エージェントフレームワークは役立ちますが、チェックそのものではありません。

- Pythonでは、 `FoundryToolbox` は、ツールの `require_approval` メタデータ
  を、 `approval_mode`を指定しない場合に読み取り、そのツールへの呼び出しを
  `mcp_approval_request`.
- .NETでは、 `AddFoundryToolboxes` は、 `always` ツールをラップし、
  実行する代わりに承認リクエストを生成します。

どちらも <strong>作成する</strong> のはリクエストだけです。人に見せて、
回答を送り返す処理は別途必要です。このサンプルでは呼び出し側がそれを行い、判断は
テスト可能な小さな関数1つで行います。

- 入力が `y` の場合に限って `yes`.
- 承認します。 <strong>それ以外は</strong> 拒否します。空行も含みます。
- また、 **拒否します。** 確認する人がいない場合も (（たとえば、入力がパイプ経由の場合や、
  プログラムがCIで実行される場合）。).
- さらに、 **拒否します。** 受け取っていないリクエストや、ツール名が欠けているリクエスト、
  引数がJSONオブジェクトではないリクエストも対象です。
- 回答は、対応する `mcp_approval_response` を含む
  `approval_request_id`同じ会話内の (`previous_response_id`).

Python (`approval.py`（抜粋版。完全版では拒否理由も表示します）):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) も同じルールに従います。 `ApprovalGate.Decide`.

> [!IMPORTANT]
> **応答の保存を無効にしない.** ホステッドエージェントは、保留中の各承認リクエストを保持し、回答と照合できるようにします。呼び出し側が
> を送信すると、Pythonホストはその状態を保存せず、
> `"store": false`を照合できなくなります。サンプルでは
> `mcp_approval_response` を設定しません。 `store`.

Learnでは、 `require_approval: never` を使うことを推奨しています。
実行環境で一時停止し、回答を受け取って再開できる場合に限ります。このサンプルはそれが可能なため、
`always`を保持します。コース内の他の承認関連資料との違いを確認してください。

- 次の承認ガイダンス： [クライアントにLLMを追加する](../../03-GettingStarted/03-llm-client/README.md).
- 型付きの`yes` 承認は [レッスン5.13](../mcp-foundry-agent-integration/README.md).
- [承認はエージェント側で処理する](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  （レッスン3.16）。
- 「 [セキュリティモジュール](../../02-Security/README.md).

## ツールボックスのバージョンを固定する

ツールボックスを変更するたびに、新しい不変の <strong>バージョン</strong>
([ツールボックスのバージョンを管理する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
最初のバージョンがツールボックスの `default_version`になります。後続のバージョンは、
にエージェントへ反映されません。
[既定に昇格する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

ツールボックスには2つのエンドポイントがあります。
([ツールボックスのMCPエンドポイントを取得する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 役割 | エンドポイント | 動作 |
| --- | --- | --- |
| 利用者 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 常に現在の `default_version` |
| 開発者 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | そのバージョンだけを提供 |

用途に合った方を選びます。
([ツールボックスのエンドポイントを選択する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>既定に追従</strong> (利用者エンドポイント)。新しいバージョンを昇格すると、
  再デプロイせずにエージェントのツールが変更されます。両方のサンプルでは、これが既定の動作です。
- <strong>バージョンを固定</strong> (開発者エンドポイント)を使うと、エージェントのツールは
  設定を変更するまで同じままです。バージョンを昇格する前のテストや、
  エージェントごとの段階的な変更展開に使用します。

Pythonサンプルでは、 `TOOLBOX_ENDPOINT` を
に設定してバージョンを固定します。これは `TOOLBOX_NAME`より優先されます。.NETサンプルでは、
を `AddFoundryToolboxes` ツールボックス名とともに使用します。これは利用者
エンドポイントに接続し、既定のバージョンに追従します。

## 大規模なツールボックスでツールを見つける

ツールボックスに多数のツールがある場合、説明をすべてモデルに送ると
コンテキストを浪費し、誤った選択が増える可能性があります。
[ツール検索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
で解決できます。ツールボックスに `{"type": "toolbox_search"}` を追加するか、Foundry Toolkitで **ツール
検索** を選択します。すると、 `tools/list` ツールボックスのツールを非表示にし、代わりに
2つのヘルパーツールを返します。
([ツール検索の仕組み](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` は自然言語の `query` と、任意の `limit`
  (（既定値は5、最大値は10）) を受け取り、最も一致度の高いツール定義を返します。
  BM25で順位付けされます。
- `call_tool` は、検出したツールを名前で実行します。

Learnでは、ツールボックスに10～15個を超えるツールがある場合にツール検索を推奨しています。重要なツールを見つけやすくするには、
または `pin` を `additional_search_text` ツールに設定してください。
([ツール検出を細かく調整する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

承認も引き続き適用されます。呼び出し側のチェックでは、承認リクエストに含まれる <strong>実際の</strong> ツール名と
引数を確認できます。リクエストを承認する前によく読んでください。
`call_tool` サンプルでは、ツール検索を使うためのコード変更は不要です。

## ユーザーに代わってサインインする

エージェントは常に、自身のEntra IDを使ってツールボックスにサインインします（ (ローカル実行時に使用する
開発者の資格情報)）。一部の下流ツールでは、
誰が <strong>どのユーザーとして</strong> 要求しているかを把握する必要もあります。たとえば、そのユーザー自身のメールや
ファイルだけを読み取る場合です。設定するのはエージェントの **コードではなく、ツールのプロジェクト接続です。**, （
エージェント ([Microsoft Entraユーザー委任を構成する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

接続の認証タイプを選ぶ
([認証タイプを選択する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 認証タイプ | 誰が処理するか | 補足 |
| --- | --- | --- |
| `UserEntraToken` | ユーザーに代わり、FoundryまたはエージェントのIDを使用 | 受信したエージェントリクエストのユーザーコンテキストを使用 |
| `AgentOnBehalfOfUser` (<strong>プレビュー</strong>) | ユーザーに代わり、エージェントのIDを使用 | 次のものが必要： `AgentBlueprint` エンドポイントスキーム |
| `OAuth2` | 会話中にユーザーがツールにサインイン | ユーザーが別途OAuthの同意手続きを行う |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*テキストによる説明:* ユーザーがクライアントアプリにサインインし、クライアントアプリが
リクエストをホステッドエージェントに送信します。エージェントは独自のトークンとリクエストの呼び出しIDを使ってツールボックスを呼び出します。
ツールボックスはツールの接続を検索し、そのユーザー用の委任トークンを取得して、下流ツールを呼び出します。
ツールは
そのユーザーに閲覧が許可されたデータのみを返します。

次のルールに注意してください。

- ホステッドエージェント統合では、リクエストの呼び出しIDがツールボックスに渡されます。
  このため、 (この `x-agent-foundry-call-id` ヘッダー)をハードコードしたり、再利用したりしないでください。
  別のリクエストのものを使うのも禁止です。
- [OpenAPIツールはOAuthのIDパススルーに対応していません](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  ツールボックス内でも同様です。匿名認証、キー認証、マネージドID認証を使用してください。
  これらのツールには、それらを使用してください。
- 異なる2人のユーザーでテストし、それぞれが自分のデータだけを参照できることを確認します。
  トークンや同意リンクをログに記録しないでください。

概念については、
[ユーザー委任のオプション](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
および
[エージェントをツールボックスに接続する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## プレビュー機能

これらのツールボックス機能は <strong>プレビュー</strong>. 段階です。変更される可能性があり、
すべてのリージョンで利用できるとは限りません。

- <strong>スキル</strong> (<strong>プレビュー</strong>):
  [スキル](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **マネージド コネクタ** (<strong>プレビュー</strong>)：次のものを基盤とする
  [コネクタの名前空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間実行タスク</strong> (<strong>プレビュー</strong>):
  [長時間実行オペレーション](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  この機能を MCP 仕様に関連付けています `2025-11-25`。このコースでは
  これに対するテストを実施していません `2026-07-28`。詳しくは
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 認証 (<strong>プレビュー</strong>)：以下を参照してください
  [ユーザーに代わってサインインする](#sign-in-on-the-users-behalf).

サンプルはプレビュー機能に依存していません。

## サンプルを実行する

1. 少なくとも1つのツールを含むツールボックスを作成するか、既存のものを再利用します。承認チェックが
   機能するように、1つのツールに `require_approval=always`を設定します。以下の手順に従ってください
   [ツールボックスのエンドポイントを取得する](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   レッスン3.16で説明しています。
2. 以下の手順に従って [Python README](python/README.md) または
   [.NET README](dotnet/README.md) セットアップし、 `.env`エージェントを起動して、
   呼び出し元を実行します。
3. 承認ツールが必要な質問をします。まず `n` と回答し、
   ツールが実行されないことを確認します。その後、もう一度質問して `y`.
4. オフライン テストを実行します。Azure を使わずに承認ルールを確認できます。

## その他の言語

Microsoft は、ツールボックスの統合を **Python と .NET** のみで提供しているため、この
レッスンには TypeScript、Java、Rust のサンプルは含まれていません。別の言語で実装するには、
プレーンな MCP Streamable HTTP クライアントと、独自の Entra サインイン処理、
`https://ai.azure.com/.default`そして独自のホスト型エージェントの
ランタイム コントラクトの実装が必要です
([ホスト型エージェントでツールボックスを使用する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
その他の言語のサンプルは今後提供する予定です。現在、
MCP 仕様に対するテスト待ちです `2026-07-28`。進捗は
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完了後にクリーンアップする

作成したリソースを削除して、課金を止めます。次を使用します
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 以降と `microsoft.foundry` 拡張機能):

1. ローカル エージェントを停止します (Ctrl+C) して、次を削除します `.env`
   ファイル。Python ホストを実行した場合は、そのローカル状態フォルダーも削除できます
   (`~/.agentserver/state_stores`、または次の場所にあるフォルダーを削除します `AGENTSERVER_STATE_ROOT`).
2. ツールボックスを削除します。削除すると、そのエンドポイントは機能しなくなります。

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ツールボックスが次のファイルで宣言されている場合 `azure.yaml`, `azd deploy --all`
   再作成されるため、そこから削除します `azure.yaml` も削除します。
3. このレッスンのためだけに作成した接続も削除します。

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. もし `azd` このレッスン用に Foundry プロジェクトを作成した場合は、次を実行します `azd down` その
   フォルダーから実行します。これにより、プロジェクトのリソース グループとその中のすべてが完全に削除されます。
   共有プロジェクトに対しては実行しないでください。
   既存の <strong>既存の</strong> プロジェクトを選択した場合、 `azd down` プロジェクトとそのリソース グループはそのまま残り、
   デプロイしたホスト型エージェントもそのまま残ります。不要になったものは
   個別に (たとえば Foundry ポータルで).
5. このレッスンのためだけにリソース グループを作成した場合は、
   代わりに Azure portal で削除できます。

以下を参照してください [リソースのクリーンアップ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## トラブルシューティング

| 症状 | 確認すること |
| --- | --- |
| エージェントが設定不足エラーで終了する | コピーします `.env.example` に `.env` 入力し、すべての値を設定します。 |
| ツールボックスから HTTP 401 または 403 が返される | 次を使用して再度サインインし `az login`、プロジェクトでの自分のロールを確認します。以下を参照してください [ツールボックスに対するエージェントの認証](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| エージェントは起動するが、ツールがない | 次を確認し `TOOLBOX_NAME` 、既定のバージョンにツールがあることを確認します。以下を参照してください [接続のトラブルシューティング](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 承認プロンプトが表示されない | ツールは `require_approval=always` そのバージョンで承認必須としてマークされていません。バージョンを確認するか、特定のバージョンに固定してください。 |
| 承認の回答が拒否される | 呼び出し元が新しい会話で回答を送信したか、ストレージが無効になっています。次を使って回答を送信し `previous_response_id` 、次を設定しないでください `store` に `false`. |
| 呼び出し元が確認せずに拒否する | 入力が対話型ではない (パイプ入力または CI)。呼び出し元をターミナルで実行してください。 |
| その他の問題 | 以下を参照してください [レッスン3.16のトラブルシューティング](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) および [トラブルシューティング](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。サポートへの問い合わせには、トークンを決して含めないでください。 |

## 理解度を確認する

1. ツールに `require_approval=always`が設定されています。承認されていない呼び出しを阻止するのは何ですか？
   *あなたのコードです。呼び出し元がユーザーに確認し、明示的な「はい」の場合にのみ承認します。
   ツールボックスのエンドポイントは呼び出しをブロックしません.*
2. 呼び出し元がターミナルのない CI で実行されています。承認チェックはどうするべきですか？
   *呼び出しを拒否する.*
3. ツールボックスのバージョン3を作成しましたが、エージェントはバージョン2を使い続けています。なぜですか？
   *バージョン3が既定に昇格されていません。既定に昇格するか、エージェントを
   バージョン3の開発者エンドポイント.*
4. に固定してください。ツール検索を有効にするのはどのような場合ですか？ *ツールボックスに多数のツールがある場合 (学習コンテンツでは
   10～15個を超える場合を推奨しています).*

## まとめと次のステップ

Foundry ツールボックスからツールを取得するホスト型エージェントを実行し、
ツールボックス自体は強制しないため、独自のコードに承認チェックを追加しました。
`require_approval`。また、バージョンの固定、大規模なツールボックスの検索、
ユーザーに代わってサインインする方法も確認しました。忘れずに [クリーンアップしてから、](#clean-up-when-you-finish),
に戻ってください [「高度なトピック」の概要](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->