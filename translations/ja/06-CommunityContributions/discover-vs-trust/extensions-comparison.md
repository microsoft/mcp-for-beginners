# Skills、Server Cards、Eventsの比較

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills、Server Cards、EventsはMCPの公式拡張機能です。この3つはいずれも
で <strong>ベータ</strong>: "実際の利用を歓迎します。破壊的変更は文書化されます。」各機能は
本来の用途とは異なるものと誤解しやすく、どれも何かを実行する許可を与えるものではありません。
このページでは、それぞれが標準化する内容、フローの
仕組み、そして何を証明しないのかを説明します。

ホテルにたとえてみましょう。Skillは、フロントがあなたに渡す印刷された手順書で、
渡したフロントの印が押されています。Server Cardはホテルの正面にある看板です。
Eventは、荷物が届いたときにフロントから客室へ電話がかかってくることです。
手順に従う前に内容を読み、フロントにいる人と看板を照合し、
それでも荷物を受け取りに行くかどうかは自分で判断するでしょう。

拡張機能はデフォルトで無効です。サーバーは拡張機能を
`server/discover`で通知し、クライアントはオプトインしてその
通知を確認した後にのみ使用します。このラボが固定しているPython SDK `mcp==2.3.0`には、組み込みの
サポートはありません。ソースを検索しても、3つの機能について `skills/list`,
`skills/get`, `events/list`, `events/poll`も `server-card`も見つかりません。だからこそ、
このページで実行できるのはServer Cardの選択課題のみで、これはラボが
手作業で実装しています。

## 概要

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| <strong>拡張機能</strong> | `io.modelcontextprotocol/skills` | MCP Server Card、メディアタイプ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>段階</strong> | ベータ、移行先は未発表 | ベータ、移行先は未発表 | ベータ、移行先は未発表 |
| **拡張機能の概要でベータと表示された日付：** | 2026-10-29 (仕様も同日に `specification/beta/` 移行) | 2026-10-29 | 2026-11-20 (仕様が2026-11-19にベータとして追加) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)、最終版。開始日2026-04-23、マージ日2026-09-13。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)、最終版。開始日2026-01-21、マージ日2026-10-06。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)、最終版。開始日2026-10-05、マージ日2026-11-19。 |
| <strong>標準化する内容</strong> | MCP経由でAgent Skillsを提供： `skills/list`, `skills/get`、任意の `resources/directory/read`、そしてフロントマターとファイルダイジェストのマニフェストを含むSkillエントリー。ファイルは次の方法で読み取ります： `resources/read`. | 接続前にサーバー1台の識別情報と接続情報を記述するJSONドキュメント。AI Catalogから次の場所で検索します： `/.well-known/ai-catalog.json` | 引数を指定して上流イベントを購読： `events/list`、その後ポーリング (`events/poll`)、プッシュ (`events/stream`)、またはWebhook (`events/subscribe`) による配信。再開可能なカーソルを使用 |
| <strong>提供元</strong> | MCP接続を介して接続されたMCPサーバー | HTTPオリジン上のサーバー運用者。カタログから別ドメイン上のカードを参照することもできます。 | メールやインシデントなどの上流システムを中継する、接続されたMCPサーバー |
| <strong>読み取るタイミング</strong> | 次の後： `server/discover` 拡張機能を通知した後、ホストがSkillリストを作成するとき、またはモデルやユーザーがSkillを選択したとき | たとえば接続を設定するために、リモートHTTPサーバーへ接続する前 | 次の後： `server/discover` 拡張機能を通知した後、購読時およびイベント受信のたび |
| <strong>証明しないこと</strong> | Skillが安全であることや、想定した作成者によるものであること。ダイジェストが証明するのは、ファイルがエントリーと一致することだけで、どちらも信頼できるとは限りません。Skill名は作成者や推薦を示しません。 | 権威ある情報であること。クライアントは、セキュリティやアクセス制御の判断でカードの内容を権威あるものとして扱ってはなりません。拡張機能のサポート状況はユーザーごとに異なる場合があります。カードにツールは記載されません。 | ペイロードが真実または安全であること。ペイロードはツールの結果と同様に信頼できません。イベントを受信しても、エージェントが行動する許可にはなりません。 |
| **次のものとは異なります：** | 次のようなベンダー提供のSkill： [Microsoft FoundryエージェントのSkill (プレビュー)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)これは、その製品内で作成・バージョン管理するものです。ローカルファイルシステムのSkillについて、ホストはMCP提供のSkillになりすまさせてはなりません。ツールはモデルに指示するのではなく、サーバー上で実行されます。 | レジストリ `server.json`公開者が認証済み名前空間でMCP Registryに登録するもの。 `server/discover`は接続ごとに変わるライブ情報です。呼び出しを許可されたツールのユーザー別カタログとは異なります。 | `notifications/tools/list_changed` およびその他の `list_changed` ファミリーは、リストが変更されたことだけを示し、引数、ペイロード、カーソルは含みません。 `notifications/resources/updated`。Tasksは、クライアント自身が開始した操作を追跡します。 |
| **このラボでのサポート `mcp==2.3.0`** | なし | なし。このラボでは独自のコードでカードを取得し、検証します。 | なし |
| <strong>このラボでの扱い</strong> | ここで比較するのみ。実行はしない | ベータ [の選択課題](README.md#elective-check-a-server-card-against-serverdiscover) | ここで比較するのみ。実行はしない |

レジストリの掲載情報、Server Card、 `server/discover`、および `tools/list`
を並べて確認するには、次を参照してください：
[サーバーについて知る4つの方法](README.md#four-ways-to-learn-about-a-server).

## オリジンに紐づくSkillsの検出

Skillの識別情報は、提供元サーバーに対するホストのラベルと、そのSkillのURIの組み合わせです。
2つのサーバーがどちらも
`skill://refunds/SKILL.md`を提供していても、それらは互いに無関係なSkillです。

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. サーバーは次を宣言します： `resources` および `io.modelcontextprotocol/skills` を
   `server/discover`。クライアントは `skills/list` および `skills/get` を、次の後にのみ呼び出します：
   宣言を確認する。
2. `skills/list` は各Skillのフロントマターと、ファイルのSHA-256ダイジェストおよびサイズを含む完全なマニフェストを返します。ホストがURIしか持っていない場合は、
   がそのエントリーだけを返します。
   `skills/get` 不明なURIに対しては `-32602`.
3. ホストが一覧にあるファイルを読み取るときは、サイズとダイジェストを検証しなければならず、一致しない内容を使用してはなりません。また、
   フロントマターをエントリーと
   `SKILL.md` 照合しなければなりません。
4. ホストは、Skillの内容がモデルコンテキストに入る時点で、提供元サーバーのタグを付けなければなりません。また、サーバーはホストが割り当てたラベルで識別しなければならず、
   によって識別してはなりません。
   で識別してはなりません。 `serverInfo.name`.
5. ホストが承認を永続化する場合、その承認はエントリー内のすべての `uri` および
   `digest` に紐づけなければなりません。内容が異なる場合、承認は取り消され、
   読み込みまたは実行の前に、ホストは再度確認しなければなりません。

検出は許可を意味しません。ホストはSkillの内容を信頼できない入力として扱い、
他のコンテキストより高い権限のものとして扱ってはなりません。ホスト側のコード
実行と `allowed-tools` フィールドには、Skillごとの明示的な承認が必要です。
仕様では、承認が得られるまでホストが読み込み自体を保留することも認められています。このラボでは、
そのようにし、マニフェストが変更されるたびに再確認する運用を採用しています。

「 [Skillsの選択課題](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
では、記録済みスナップショットを使って、各番号の手順を
`SkillsElectiveTests` 内で検証します。
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
このラボにはライブの `skills/list` サーバーはありません。

## 公開Server Cardの取得

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ドメインレベルの検出を行うクライアントは、次を試すべきです：
   `/.well-known/ai-catalog.json`.
2. Server Cardのエントリーには `identifier`、 `type` の
   `application/mcp-server-card+json`、および次のうちちょうど1つが含まれます： `url` または `data`.
3. クライアントは次を送信するべきです： `Accept: application/mcp-server-card+json` カードを
   取得したとき。サーバーはカードを次の場所でホストしてもかまいません：
   `<streamable-http-url>/server-card`.
4. 本番環境でホストするカードにはHTTPSが必須です。HTTPが使えるのはローカル開発のみです。
   そのため、この選択課題は `127.0.0.1`.
5. クライアントはカードの申告内容をライブ接続と照合し、食い違う場合は実行時の値を優先するべきです。クライアントはカードの
   内容をセキュリティやアクセス制御の判断で権威あるものとして扱ってはなりません。
   カードの内容をセキュリティやアクセス制御の判断で権威あるものとして扱ってはなりません。

検出は許可を意味しません。カードは公開された事前説明です。
ツールを列挙するものではなく、ユーザーごとの情報でもありません。また、拡張機能のサポートは
でネゴシエーションされます。 `server/discover`.

## 上流Eventsの配信

このシーケンスはポーリングによる配信を示します。プッシュとWebhookでも同じ
形式のイベントが配信されます。

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. クライアントは次を送信してはなりません： `events/*` 拡張機能を
   通知していないサーバーへのリクエスト。
2. `events/list` は各イベントタイプを記述します。クライアントは名前と
   引数を指定して購読し、 `null` カーソルは「今から開始」を意味します。
3. 各イベントは `{eventId, name, timestamp, data, cursor}`です。クライアントは
   カーソルを保存し、そこから再開します。
4. `truncated: true` はイベントがスキップされた可能性を意味します。クライアントは
   これを欠落として扱い、新しいカーソルを保存するべきです。
5. ペイロードはツールの結果と同じ注意を払って扱わなければならず、
   モデルに渡す前にサニタイズするか、サンドボックス化するべきです。

検出は許可を意味しません。イベントを受信しても、エージェントが
行動する許可にはなりません。その後のツール呼び出しには通常のMCP認可が適用され、
このラボのようなホストでは、同じツール承認ゲートを通過します。

> [!NOTE]
> これら3つのフローはベータで、選択制です。ラボを完了するために利用する必要はありません。
> 現在の段階については、 [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview)
> を確認してから、いずれかを利用してください。

## 出典と根拠

段階と日付：

- [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview),
  各段階のラベルとベータの説明の出典です。履歴では、ラベルの日付として次が記録されています：
  `modelcontextprotocol/modelcontextprotocol` には次の日付が記録されています：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29、SkillsとServer
  Cards) および `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20、Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「Skills仕様を仕様/ベータ/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「Events拡張機能仕様をベータとして追加」、2026-11-19。
- SEPのプルリクエストの日付はGitHubから取得：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  および [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

フローとルール：

- Skills：
  [概要](https://modelcontextprotocol.io/extensions/skills/overview) および
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (機能ネゴシエーションL35-67、Skill URI L196-205、整合性L476-512、
  セキュリティに関する考慮事項L921-958).
- Server Cards：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) および
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、カタログエントリーL33-43、クライアントフローL102-126、
  整合性L146-179、ホスト場所L181-200、トランスポートセキュリティ
  L287-290).
- Events：
  [概要](https://modelcontextprotocol.io/extensions/events/overview) および
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (はじめにL11-17、フォールバックL78、ポーリングカーソルL281、欠落L689、
  信頼できないペイロードL823-831、認可L837-843).
- ベンダー提供のSkill：
  [Microsoft FoundryエージェントでSkillを使用する (プレビュー)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  この機能がMCP提供のSkillを利用できるかどうかは未検証です。
- SDKのサポート：インストール済みの `mcp==2.3.0` パッケージ内で上記のメソッド
  名と拡張機能識別子を検索しましたが、一致はありませんでした。

次に戻る： [ラボ](README.md) または [コミュニティへの貢献](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->