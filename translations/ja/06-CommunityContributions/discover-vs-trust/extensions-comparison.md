# スキル、サーバーカード、イベントの比較

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

スキル、サーバーカード、イベントは、MCPの公式拡張機能です。3つとも
は <strong>ベータ</strong>: "実際に使用してかまいません。破壊的変更は文書化されます。」どれも
本来のものと取り違えやすく、いずれも何かを実行する許可を与える
ものではありません。このページでは、それぞれが標準化する内容、フローの
仕組み、そして何を保証しないかを説明します。

ホテルを想像してください。スキルは、フロントが手渡す手順書で、
渡したフロントの印が押されています。サーバーカードは、入口の看板です。
イベントは、荷物が届いたときにフロントから部屋へ電話がかかってくることです。
手順書に従う前に目を通し、フロントの人と看板を照らし合わせたうえで、
荷物を受け取りに降りるかどうかは自分で判断するでしょう。

拡張機能はデフォルトで無効です。サーバーは拡張機能を
`server/discover`で通知し、クライアントはオプトインし、その通知を確認した後にのみ
このラボで固定しているPython SDK `mcp==2.3.0`には、組み込みの
3つのいずれについてもサポートがありません。ソースを検索しても `skills/list`,
`skills/get`, `events/list`, `events/poll`も `server-card`も見つかりません。そのため、
このページで実行できるのは、ラボが手作業で実装するサーバーカードの
任意演習だけです。

## 一覧

| | スキル | サーバーカード | イベント |
| --- | --- | --- | --- |
| <strong>拡張機能</strong> | `io.modelcontextprotocol/skills` | MCP Server Card、メディアタイプ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>段階</strong> | ベータ、移行先は未発表 | ベータ、移行先は未発表 | ベータ、移行先は未発表 |
| **以降、拡張機能の概要にベータのラベルが付いています。** | 2026-10-29 (仕様も同日に移行したため `specification/beta/` その日) | 2026-10-29 | 2026-11-20 (仕様は2026-11-19にベータとして追加) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)、最終版。提出日2026-04-23、マージ日2026-09-13。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)、最終版。提出日2026-01-21、マージ日2026-10-06。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)、最終版。提出日2026-10-05、マージ日2026-11-19。 |
| <strong>標準化する内容</strong> | MCP経由でエージェントスキルを提供すること: `skills/list`, `skills/get`、任意の `resources/directory/read`、およびフロントマターとファイルダイジェストのマニフェストを含むスキルエントリー。ファイルの読み取りには `resources/read`. | 接続前に1つのサーバーのIDと接続情報を記述するJSONドキュメント。AI Catalogで検索でき、 `/.well-known/ai-catalog.json` | 引数を使った上流イベントの購読: `events/list`、その後のポーリング (`events/poll`)、プッシュ (`events/stream`)、または再開可能なカーソルを使ったWebhook (`events/subscribe`) 配信 |
| <strong>提供元</strong> | MCP接続経由で接続されたMCPサーバー | HTTPオリジン上のサーバー運営者。カタログから別ドメインのカードを参照することもできます。 | メールやインシデントなどの上流システムを橋渡しする、接続済みのMCPサーバー |
| <strong>読み取るタイミング</strong> | 後、 `server/discover` が拡張機能を通知したとき。ホストがスキル一覧を作成するとき、またはモデルやユーザーがスキルを選択したとき | 接続前。たとえばリモートHTTPサーバーへの接続を設定するとき | 後、 `server/discover` が拡張機能を通知したとき。購読時とイベントが届くたび |
| <strong>保証しないこと</strong> | スキルが安全であることや、想定した作成者によるものであること。ダイジェストが証明するのは、ファイルがエントリーと一致することだけで、どちらかが信頼できることではありません。スキル名から作成者や推奨者は分かりません。 | 権威ある情報であること。クライアントは、セキュリティやアクセス制御の判断にカードの内容を権威あるものとして扱ってはなりません。拡張機能のサポート状況はユーザーごとに異なる場合があります。カードにツールは記載されません。 | ペイロードが真実または安全であること。ペイロードはツールの結果と同様に信頼できません。イベントを受信しても、エージェントに行動の許可が与えられるわけではありません。 |
| <strong>同じではないもの</strong> | 次のようなベンダー提供のスキル: [Microsoft Foundryエージェントのスキル (プレビュー)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)。これはその製品内で作成し、バージョン管理するものです。ホストがMCP提供のスキルを模倣させてはならない、ローカルファイルシステム上のスキル。モデルに指示するのではなく、サーバー上で実行されるツール。 | レジストリ `server.json`。公開者が認証済みの名前空間を使ってMCP Registryに登録するものです。 `server/discover`。接続ごとに変化するライブ情報です。呼び出しを許可されたツールをユーザーごとに示すカタログ。 | `notifications/tools/list_changed` その他の `list_changed` ファミリー。変更されたリストを示すだけで、引数、ペイロード、カーソルは含みません。 `notifications/resources/updated`。クライアント自身が開始した操作を追跡するタスク。 |
| **このラボでのサポート `mcp==2.3.0`** | なし | なし。このラボでは独自のコードでカードを取得し、検証します。 | なし |
| <strong>このラボでの扱い</strong> | ここで比較するのみ。実行しない | ここでの [ベータ任意演習](README.md#elective-check-a-server-card-against-serverdiscover) | ここで比較するのみ。実行しない |

レジストリの掲載情報、サーバーカード、 `server/discover`、 `tools/list`
を並べて比較するには、
[サーバーを知る4つの方法](README.md#four-ways-to-learn-about-a-server).

## オリジンに紐付いたスキルの検出

スキルのIDは、提供元サーバーに対するホストのラベルと、スキルのURIの組み合わせです。
2つのサーバーがどちらも
`skill://refunds/SKILL.md`を提供していても、それらは互いに無関係なスキルです。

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

1. サーバーは `resources` と `io.modelcontextprotocol/skills` を
   `server/discover`で宣言します。クライアントは `skills/list` と `skills/get` の後にのみ呼び出します。
   その宣言を確認した
2. `skills/list` は、各スキルのフロントマターと、SHA-256ダイジェストおよびサイズを含む全ファイルのマニフェストを返します。ホストがURIしか持たない場合は、
   が該当するエントリーを1つ返します。未知のURIに対しては
   `skills/get` が返されます。 `-32602`.
3. ホストが一覧にあるファイルを読み込む際は、サイズとダイジェストを必ず検証し、
   一致しない内容を使用してはなりません。また、
   `SKILL.md` のフロントマターをエントリーと照合しなければなりません。
4. ホストは、スキルの内容がモデルコンテキストに入る時点で、提供元サーバーのタグを付けなければなりません。また、サーバーはホストが割り当てたラベルで識別しなければならず、
   によって識別してはなりません。
   で識別してはなりません。 `serverInfo.name`.
5. ホストが承認を保存する場合、その承認はエントリー内の各 `uri` および
   `digest` に紐付けなければなりません。内容が異なる場合は承認が取り消され、読み込みまたは実行の前に
   ホストは再度確認を求めなければなりません。

検出は許可ではありません。ホストはスキルの内容を信頼できない入力として扱わなければならず、
他のコンテキストより高い権限を持つものとして扱ってはなりません。ホスト側でのコード
実行と `allowed-tools` フィールドには、スキルごとの明示的な承認が必要です。
仕様では承認を得るまで読み込み自体を保留できます。このラボではそうすること、そしてマニフェストが変更されるたびに
再度確認を求めることを推奨します。

この [スキルの任意演習](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
では、記録済みスナップショットを使って各番号付きステップを検証します。
`SkillsElectiveTests` の
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ライブ `skills/list` サーバーはこのラボにありません。

## 公開サーバーカードの取得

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

1. ドメイン単位の検出を行うクライアントは、
   `/.well-known/ai-catalog.json`.
2. サーバーカードのエントリーには `identifier`、 `type` の
   `application/mcp-server-card+json`、さらに `url` または `data`.
3. クライアントは `Accept: application/mcp-server-card+json` カードを取得するとき、
   を送信することが推奨されます。サーバーはカードを
   `<streamable-http-url>/server-card`.
4. でホストしてもかまいません。ホストされたカードは、本番環境ではHTTPSを使用しなければなりません。HTTPはローカル開発に限られます。
   このため、任意演習は `127.0.0.1`.
5. クライアントはカードの記述内容をライブ接続と照合して確認し、内容に食い違いがあれば実行時の値を優先することが推奨されます。クライアントはカードの
   内容をセキュリティやアクセス制御の判断において権威あるものとして扱ってはなりません。
   扱ってはなりません。

検出は許可ではありません。カードは公開される事前説明です。
カードにはツールは列挙されず、ユーザーごとの情報でもなく、拡張機能のサポート状況は
でネゴシエートされます。 `server/discover`.

## 上流イベントの配信

このシーケンスはポーリングによる配信を示します。プッシュとWebhookでも同じ
イベント構造が使われます。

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

1. クライアントは `events/*` 拡張機能を
   通知していないサーバーにリクエストを送信してはなりません。
2. `events/list` は各イベントタイプを記述します。クライアントは名前と
   引数を指定して購読し、 `null` カーソルを指定すると「現在から開始」を意味します。
3. 各イベントは `{eventId, name, timestamp, data, cursor}`です。クライアントは
   カーソルを保存し、そこから再開します。
4. `truncated: true` はイベントが抜け落ちた可能性を意味します。クライアントは
   これを欠落として扱い、新しいカーソルを保存することが推奨されます。
5. ペイロードはツールの結果と同様に慎重に扱わなければならず、
   クライアントはモデルに渡す前にサニタイズするか、サンドボックスで処理することが推奨されます。

検出は許可ではありません。イベントを受信しても、エージェントに行動の許可が
与えられるわけではありません。後続のツール呼び出しには通常のMCP認可が適用され、このラボのような
ホストでは、同じツール承認ゲートを通ります。

> [!NOTE]
> この3つのフローはベータ版の任意機能です。ラボを完了するのに使う必要はありません。構築する前に
> を確認し、 [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview)
> で現在の段階を確認してください。

## 情報源と出典

段階と段階の日付:

- [拡張機能の概要](https://modelcontextprotocol.io/extensions/overview),
  は各段階のラベルとベータの説明の出典です。履歴にはラベルの日付が記録されています:
  `modelcontextprotocol/modelcontextprotocol` の日付はラベルを示しています:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29、スキルとサーバー
  カード) 、および `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20、イベント).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「スキル仕様を仕様/ベータ/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「イベント拡張仕様をベータとして追加」、2026-11-19。
- SEPのプルリクエストの日付はGitHubから取得しています:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  および [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

フローとルール:

- スキル:
  [概要](https://modelcontextprotocol.io/extensions/skills/overview) および
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力ネゴシエーション L35-67、スキルURI L196-205、整合性 L476-512、
  セキュリティに関する考慮事項 L921-958).
- サーバーカード:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) および
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、カタログエントリー L33-43、クライアントフロー L102-126、
  整合性 L146-179、ホスト場所 L181-200、トランスポートセキュリティ
  L287-290).
- イベント:
  [概要](https://modelcontextprotocol.io/extensions/events/overview) および
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (導入 L11-17、フォールバック L78、ポーリングカーソル L281、欠落 L689、
  信頼できないペイロード L823-831、認可 L837-843).
- ベンダー提供のスキル:
  [Microsoft Foundryエージェントでスキルを使用する (プレビュー)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  その機能がMCP提供のスキルを利用できるかどうかは未検証です。
- SDKのサポート: インストール済みの `mcp==2.3.0` パッケージで上記のメソッド
  名と拡張機能識別子を検索しましたが、一致するものはありませんでした。

に戻る: [ラボ](README.md) または [コミュニティへの貢献](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->