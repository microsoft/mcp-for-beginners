# Foundry Toolboxでホステッドエージェントを構築する

**任意・クラウドが必要.** このレッスンは無料の初心者向けトラックの対象外です。

**ステージ5・上級・任意.** **所要時間の目安:** 60～90分、
クラウドのプロビジョニング時間を除く。 **前提条件:**
[Foundry Toolboxとは](../../03-GettingStarted/16-foundry-toolbox/README.md)
(レッスン3.16) および
[FoundryエージェントにMCPを統合する](../mcp-foundry-agent-integration/README.md)
(レッスン5.13).

> [!WARNING]
> **Azureの (有料リソースが必要).** Azureサブスクリプション、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> プロジェクトとツールボックス、およびデプロイ済みモデルが必要です。これらのリソースは存在している間、費用が発生する可能性があります
> 。無料の初心者向けトラックに取り組んでいる場合は、このレッスンをスキップしてください
> 。コースの後半でこれらのリソースを使うことはありません。完了したら、
> [終了時のクリーンアップ](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホステッドエンドポイントに関する注意:** この対象バージョンが適用されるのは、このコースのローカルコードと
ツールのみです。Microsoftのホステッドサービスを対象とするものではありません。このレッスンでは、ホステッドFoundry ToolboxエンドポイントがどのMCP
リビジョンを使用しているかを確認しておらず、コースでもそのエンドポイントを
に対してテストしていません `2026-07-28`。
サンプルでは、
の動作を前提とする前に、 `2026-07-28` を確認してください。
[Foundry Toolboxのドキュメント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
を確認し、
[レッスン3.16の一覧表示スクリプト](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
を実行してください。このスクリプトはツールボックスがネゴシエートするバージョンを表示します。進捗は
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 学習内容

このレッスンを終えると、次のことができるようになります。

- Foundry
  ツールボックスからツールを取得するホステッドエージェントを、Pythonまたは.NETで実行する。
- を指定しても `require_approval=always` ツール呼び出しが自動的に止まるわけではないことを示し、
  ユーザーに事前確認する呼び出し側の承認チェックを追加する。
- エージェントを特定のツールボックスバージョンに固定し、昇格の仕組みを説明する。
- 大規模なツールボックスでツール検索を有効にするタイミングを説明する。
- ツールボックスがユーザーに代わって下流ツールにサインインする仕組みを説明する。

## Toolkit、Toolbox、ブリッジはそれぞれ別のもの

**Foundry Toolkit** は、
ツールボックス用のスターターコードを生成できるVS Code拡張機能です。 **Foundry Toolbox** は、このレッスンで使用するマネージドMCPエンドポイントです。
**MCPブリッジ** （ [レッスン5.13](../mcp-foundry-agent-integration/README.md) ）
は、独自のコードからエージェントにMCPツールを渡すコース内のパターンです。
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
と、次の用語集の項目を参照してください。
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) および
[MCPブリッジ](../../00-Introduction/glossary.md#mcp-bridge).

## サンプルの構成

各サンプルは2つのプログラムで構成されています。

- 1つ目は、 <strong>ホステッドエージェント</strong> で、Responsesプロトコルを
  `http://localhost:8088`上で提供します。Microsoft Entraトークンを使ってMCP経由でツールボックスに接続し、
  モデルがツールを選択できるようにします。
- もう1つは小規模な <strong>呼び出し側</strong> で、エージェントに質問を送ります。エージェントが承認を必要とするツールの実行を求めると、呼び出し側は
  ツール名と
  引数を表示して、実行前に確認を求めます。 `y/N` 実行前に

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

*テキストによる説明:* あなたが呼び出し側に質問すると、呼び出し側はその質問を
ホステッドエージェントに送ります。エージェントはツールボックスのツール一覧を取得します。モデルが承認を必要とする
ツールを選ぶと、エージェントはツールを呼び出さずに承認要求を返します。
呼び出し側はツール名と引数を表示し、 `y`.
あなたの回答を同じ会話に返します。承認した場合に限り、エージェントはツールを呼び出し、
承認しなかった場合は、ツールを使わずに回答します。

| 言語 | ホステッドエージェント | 呼び出し側 | 承認チェック |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

セットアップと実行の手順は、 [Python README](python/README.md) および
[.NET README](dotnet/README.md).

## 承認は自分のコードで処理する

ツールボックスでは、ツールに `require_approval=always`
([Configure require_approval を設定できます](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
この設定は <strong>メタデータ</strong>. ツールボックスのMCPエンドポイントは、そのツールの <strong>実行をブロックしません</strong>
`tools/call` 。そのため、誰にも確認せずにエージェントがツールを呼び出す可能性があります。
システムプロンプトに「必ず先に確認する」と書いても、
それを強制することはできません。エージェントを実行するコードで一時停止し、ユーザーに確認して、
「はい」と回答された後にのみ再開する必要があります。詳しくは、
[ツールの承認を強制する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

エージェントフレームワークは役立ちますが、それ自体がチェックを行うわけではありません。

- Pythonでは、 `FoundryToolbox` を設定しない場合、ツールの `require_approval` メタデータ
  を読み取り、 `approval_mode`そのツールの呼び出しを承認要求に変換します。
  `mcp_approval_request`.
- .NETでは、 `AddFoundryToolboxes` がツールをラップし、 `always` ツールが
  実行される代わりに承認要求を返すようにします。

どちらも <strong>要求を作成する</strong> だけです。ユーザーに要求を表示し、
回答を返す処理は別途必要です。このサンプルでは呼び出し側がその役割を担い、判断は
テスト可能な小さな関数1つで行います。

- と入力した場合のみ承認します。 `y` または `yes`.
- それ以外は <strong>拒否し</strong> 、空行の場合も同様です。
- また、 <strong>拒否します</strong> 確認する相手がいない場合は (（たとえば、入力がパイプ経由の場合や、
  プログラムがCIで実行される場合）。).
- さらに、 **受け取っていない要求や、ツール名がない要求、** JSONオブジェクトではない引数を含む要求も拒否します。
  引数がJSONオブジェクトではない場合も同様です。
- 回答は、対応する `mcp_approval_response` を含めた
  `approval_request_id`として、同じ会話に送信します。 (`previous_response_id`).

Python版 (`approval.py`（簡略版。完全版では拒否した理由も表示します）):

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

.NET版 (`ApprovalGate.cs`) も同じルールに従います。 `ApprovalGate.Decide`.

> [!IMPORTANT]
> **レスポンスの保存を無効にしない.** ホステッドエージェントは、保留中の各承認要求を保持し、回答と照合できるようにします。呼び出し側が
> を送信すると、要求の状態が保存されません。そのため、Pythonホストではあなたの
> `"store": false`回答を照合できなくなります。サンプルでは
> `mcp_approval_response` を設定していません。 `store`.

Learnでは、 `require_approval: never` を使うことが推奨されています
回答を収集して再開するためにランタイムを一時停止できる場合を除きます。このサンプルでは一時停止できるため、
`always`を保持しています。これをコース内の他の承認関連資料と比較してください。

- 次の承認ガイダンス： [クライアントにLLMを追加する](../../03-GettingStarted/03-llm-client/README.md).
- 型付き`yes` 承認については、 [レッスン5.13](../mcp-foundry-agent-integration/README.md).
- [承認はエージェント側で処理する](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  （レッスン3.16）
- および [セキュリティモジュール](../../02-Security/README.md).

## ツールボックスのバージョンを固定する

ツールボックスを変更するたびに、新しい不変の <strong>バージョン</strong>
([ツールボックスのバージョンを管理する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
最初のバージョンがツールボックスの `default_version`になります。その後のバージョンは、
を既定に昇格するまでエージェントに反映されません。
[既定に昇格する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

ツールボックスには2種類のエンドポイントがあります。
([ツールボックスのMCPエンドポイントを取得する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 役割 | エンドポイント | 動作 |
| --- | --- | --- |
| コンシューマー | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 常に現在の `default_version` |
| 開発者 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | そのバージョンを正確に提供する |

用途に合った方を選ぶ
([ツールボックスのエンドポイントを選ぶ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>既定に追従する</strong> (コンシューマーエンドポイント)。新しいバージョンを昇格すると、
  再デプロイせずにエージェントのツールが変更されます。どちらのサンプルも既定ではこの方式を使います。
- <strong>バージョンを固定する</strong> (開発者エンドポイント)。エージェントのツールは、
  構成を変更するまで同じままです。バージョンを昇格する前のテストや、
  エージェントごとに段階的に変更を展開する場合に使います。

Pythonサンプルでバージョンを固定するには、 `TOOLBOX_ENDPOINT` を
開発者エンドポイントに設定します。これは `TOOLBOX_NAME`より優先されます。.NETサンプルでは、
を `AddFoundryToolboxes` ツールボックス名とともに使い、コンシューマー
エンドポイントに接続して既定のバージョンに追従します。

## 大規模なツールボックスでツールを見つける

ツールボックスに多数のツールがある場合、すべての説明をモデルに送ると
コンテキストを無駄に消費し、誤った選択をする可能性も高まります。
[ツール検索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
を使えば解決できます。ツールボックスに `{"type": "toolbox_search"}` を追加するか、Foundry Toolkitで **ツール
検索** を選択します。すると、 `tools/list` ツールボックス内のツールは非表示になり、代わりに
2つの補助ツールが返されます。
([ツール検索の仕組み](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` は自然言語の `query` と、任意の `limit`
  (（既定値は5、最大値は10）) を受け取り、最も一致するツール定義を
  BM25で順位付けして返します。
- `call_tool` は、名前を指定して検索済みのツールを実行します。

Learnでは、ツールボックスに10～15個を超えるツールがある場合にツール検索を推奨しています。重要なツールを見つけやすくするには、
または `pin` を設定するか、 `additional_search_text` ツールに設定します。
([ツール検出を微調整する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

承認は引き続き適用されます。呼び出し側のチェックには、 <strong>実際の</strong> ツール名と
承認要求内の引数が表示されるため、承認前によく確認してください。
`call_tool` サンプルでは、コードを変更せずにツール検索を使用できます。

## ユーザーに代わってサインインする

エージェントは常に、自身のEntra IDを使ってツールボックスにサインインします (ローカル実行時の
開発者の資格情報を使う場合も同様です)。下流ツールによっては、
誰が <strong>ユーザー</strong> として要求しているかを識別する必要があります。たとえば、そのユーザー自身のメールや
ファイルだけを読み取る場合です。これはツールの <strong>プロジェクト接続</strong>, で設定します。エージェントの
コードではありません。 ([Microsoft Entraユーザー委任を構成する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

接続の認証タイプを選択する
([認証タイプを選択する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 認証タイプ | 操作する主体 | 備考 |
| --- | --- | --- |
| `UserEntraToken` | FoundryまたはエージェントのIDが、ユーザーに代わって操作する | 受信したエージェント要求のユーザーコンテキストを使用する |
| `AgentOnBehalfOfUser` (<strong>プレビュー</strong>) | エージェントのIDがユーザーに代わって操作する | には、 `AgentBlueprint` エンドポイントのスキームが必要 |
| `OAuth2` | 会話中にユーザーがツールにサインインする | ユーザーが別途OAuthの同意を完了する |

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

*テキストによる説明:* ユーザーがクライアントアプリにサインインし、そのアプリが
要求をホステッドエージェントに送信します。エージェントは自身のトークンと要求の呼び出しIDを使ってツールボックスを呼び出します。
ツールボックスはツールの接続を検索し、そのユーザーの委任トークンを取得して、下流ツールを呼び出します。
ツールは
そのユーザーが閲覧できるデータのみを返します。

次のルールに注意してください。

- ホステッドエージェントの統合では、要求の呼び出しIDがツールボックスに渡されます。
  あなたが使う (には `x-agent-foundry-call-id` ヘッダーが含まれます)。このIDをハードコードしたり、別の要求のIDを再利用したりしないでください。
  別の要求からのIDを再利用しないでください。
- [OpenAPIツールはOAuth IDの引き継ぎに対応していません](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  ツールボックス内でも同様です。匿名認証、キー認証、またはマネージドID認証を使用してください。
  それらには匿名認証、キー認証、またはマネージドID認証を使用してください。
- 異なる2人のユーザーでテストし、それぞれが自分のデータのみを閲覧できることを確認してください。
  トークンや同意リンクをログに記録しないでください。

概念については、
[ユーザー委任の選択肢](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
および
[エージェントをツールボックスに接続する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## プレビュー機能

これらのツールボックス機能は <strong>プレビュー</strong>. 段階にあります。変更される可能性があり、すべてのリージョンで
利用できるとは限りません。

- <strong>スキル</strong> (<strong>プレビュー</strong>):
  [スキル](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **マネージド コネクタ** (<strong>プレビュー</strong>)：
  [コネクタ名前空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間実行タスク</strong> (<strong>プレビュー</strong>):
  [長時間実行オペレーション](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn では、この機能と MCP 仕様の関連付けについて説明しています `2025-11-25`。このコース
  に対するテストは行っていません `2026-07-28`。詳細は
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 認証 (<strong>プレビュー</strong>)：詳細は
  [ユーザーに代わってサインインする](#sign-in-on-the-users-behalf).

サンプルはプレビュー機能に依存しません。

## サンプルを実行する

1. 少なくとも 1 つのツールを含むツールボックスを作成するか、既存のものを再利用します。承認チェックが
   機能することを確認するには、ツールを 1 つ `require_approval=always`。
   [ツールボックスのエンドポイントを取得する](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   レッスン 3.16 を参照してください。
2. 次の手順に従って [Python の README](python/README.md) または
   [.NET の README](dotnet/README.md) セットアップし `.env`を起動して実行します
   呼び出し元。
3. 承認ツールが必要な質問をします。最初に `n` 答えて、
   ツールが実行されないことを確認します。次にもう一度質問して、 `y`.
4. オフラインテストを実行します。Azure を使用せずに承認ルールを確認できます。

## その他の言語

Microsoft がツールボックスとの統合を提供しているのは、 **Python と .NET** のみです。そのため、この
レッスンには TypeScript、Java、Rust のサンプルは含まれていません。別の言語では、
独自の MCP Streamable HTTP クライアントと、
`https://ai.azure.com/.default`独自の Entra サインイン、およびホストされたエージェントの
ランタイム契約
([ホストされたエージェントでツールボックスを使用する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
他の言語のサンプルは今後提供予定です。現在、
MCP 仕様 `2026-07-28`に基づくテスト待ちです。進捗は
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 終了後にクリーンアップする

作成したリソースを削除して、課金を止めます。
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 以降と `microsoft.foundry` 拡張機能):

1. ローカル エージェントを停止する (Ctrl+C) し、 `.env`
   ファイルを削除します。Python ホストを実行した場合は、そのローカル状態フォルダーも削除できます
   (`~/.agentserver/state_stores`、または `AGENTSERVER_STATE_ROOT`).
2. ツールボックスを削除します。削除後は、そのエンドポイントは機能しなくなります。

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ツールボックスが次の場所で宣言されている場合は、 `azure.yaml`, `azd deploy --all`
   を実行すると再作成されます。 `azure.yaml` からも削除してください。
3. このレッスン専用に作成した接続があれば削除します。

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. このレッスン用に Foundry プロジェクトを `azd` 作成した場合は、 `azd down` から実行します。
   そのフォルダーにあるプロジェクトのリソース グループと、その中のすべてのものが完全に削除されるため、共有プロジェクトに対しては実行しないでください。
   既存の
   プロジェクトを **選択した場合は、** プロジェクトとそのリソース グループ、 `azd down` およびデプロイしたホスト エージェントはそのまま残ります。不要になったものは
   個別に削除してください。
   たとえば、 (Foundry ポータルで削除できます。).
5. このレッスン専用にリソース グループを作成した場合は、
   代わりに Azure portal から削除できます。

「 [リソースをクリーンアップする](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## トラブルシューティング

| 症状 | 確認する項目 |
| --- | --- |
| 設定が見つからないというエラーでエージェントが終了する | 次を `.env.example` にコピーし、 `.env` すべての値を入力してください。 |
| ツールボックスから HTTP 401 または 403 が返される | 次を使用してもう一度サインインし、 `az login`プロジェクトでの自分のロールを確認してください。 [エージェントをツールボックスに認証する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| エージェントは起動するが、ツールがない | を確認し、デフォルト バージョンにツールがあることを確認してください。 `TOOLBOX_NAME` 接続のトラブルシューティング [を参照してください。](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 承認プロンプトが表示されない | エージェントが使用するバージョンで、ツールに `require_approval=always` が設定されていません。バージョンを確認するか、固定してください。 |
| 承認の回答が拒否される | 呼び出し元が新しい会話で回答を送信したか、ストレージがオフになっています。回答を次のものと一緒に送信し、 `previous_response_id` を `store` に設定しないでください。 `false`. |
| 呼び出し元が質問せずに拒否する | 入力が対話形式ではありません (パイプ入力または CI)。呼び出し元をターミナルで実行してください。 |
| その他の問題 | 次を参照してください： [レッスン 3.16 のトラブルシューティング](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) および [トラブルシューティング](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。サポートへの問い合わせにトークンを含めないでください。 |

## 理解度を確認する

1. ツールに `require_approval=always`が設定されています。未承認の呼び出しを防ぐものは何ですか？
   *コードです。呼び出し元がユーザーに確認し、明示的な「はい」があった場合にのみ承認します。
   ツールボックスのエンドポイントが呼び出しをブロックするわけではありません.*
2. 呼び出し元がターミナルのない CI で実行されています。承認チェックではどうすべきですか？
   *呼び出しを拒否する.*
3. ツールボックスのバージョン 3 を作成しましたが、エージェントはまだバージョン 2 を使用しています。なぜですか？
   *バージョン 3 がデフォルトに昇格されていません。昇格するか、エージェントを
   バージョン 3 の開発者エンドポイント.*
4. に固定してください。ツール検索を有効にするのはどのような場合ですか？ *ツールボックスに多数のツールがある場合 (Learn の
   では、10～15 個を超える).*

## まとめと次のステップ

Foundry ツールボックスからツールを取得するホスト エージェントを実行し、
ツールボックスでは強制されないため、独自のコードに承認チェックを追加しました。
`require_approval`。また、バージョンの固定、大規模なツールボックスの検索、
およびユーザーに代わってサインインする方法も確認しました。忘れずに [クリーンアップし、](#clean-up-when-you-finish),
その後、 [「高度なトピック」の概要に戻ってください。](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->