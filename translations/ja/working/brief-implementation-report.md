# 本番ギャップ概要：実装レポート

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レポート日:** 2026-12-05.
**概要:** 「MCP for Beginners：現行コースで本番対応に足りない点」
を監査した。基準は `063e064` 安定版リビジョン2026-07-28。
**ブランチのベース:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**対象範囲:** モジュール00～12、ルート文書、CIの英語ソース。以下のファイルは
`translations/` にも `translated_images/` 編集を加えていない。

> [!NOTE]
> このレポートは、次に記載された未解決ギャップの説明に優先する。
> [2026-07-28の移行インベントリ](mcp-2026-07-28-migration.md) 両者の
> 内容が異なる箇所に適用する。このインベントリは、日付入りの監査履歴として変更せずに保持する。

## 結果の読み方

**不足していたクライアント／/サーバーゲートを実装した.** 計画との照合
を12月5日に行ったところ、元のゲートはサーバーのみをテストしていたことが判明した。追加の対応では、必須の上流クライアントシナリオ32件すべてと、否定系クライアントを追加し、
証跡を保持した。36行のマトリックスは、以下の教育用
フィクスチャ/基準に照らしてOKであり
、本番対応の認定ではない。標準の
サーバー障害5件を修正し、 **29件は明示的に
レッスンの対象範囲では未実装として基準化している**.

- <strong>テスト済み</strong> とは、チェックイン済みのテストがその動作を検証し、以下の環境で合格したことを意味する。
  環境。
- <strong>教育済み</strong> とは、レッスンでルールを説明しているものの、コースのサンプルには実行可能な実装面がないことを意味する。
  理由も記載する。
- <strong>未検証</strong> とは、実行されていないチェックとその理由を意味する。
- ギャップマトリックスのOKステータスは、概要で推奨された対応が実施され、そのフィクスチャまたはテストが合格したことを意味する。
  コース内のすべての実装を認定するものではない。
  。

## 環境

| ツール | 使用バージョン | リポジトリの対象 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ビルドマシンでは利用不可。正確なパッチについては未検証) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上流適合性 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 時点 `c37eec8` | 参照先 [適合性の固定バージョン](#open-decisions-and-defaults) |

ローカル実行はすべてWindows 11で行った。パッケージの復元には内部ミラーを使用したため、
公開npmまたはPyPIからの復元は未検証。

上記のローカル環境は、次に示すものとは別である。
[観測されたGitHub Actionsの実行](#observed-github-actions)。
[日付付きのリモート観測](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
では、認証情報やツール呼び出しを使わず、同じPythonクライアントを使用した。

## 第10節の再現

| コマンド | 結果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | localhostの/127.0.0.1 Origin許可と外部Origin拒否を含む5件のテストがOK |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5件のテストがOK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8件合格 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18件合格 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6件合格 |

5つのコマンドはすべて、リモート観測の変更後、12月5日に再実行した。
ループバックOriginの変更後、3.17プロトコルテストと両方の上流
サーバー実行を再実行した。レッスンのサーバーでは既知29件、予期しない失敗0件、古い基準化チェック0件であり、参照フィクスチャは基準化なしで必須シナリオ37件すべてに合格した。
。拡張移行スイートも別途合格した。
25件のテスト、 **21件のサブテスト
。**; 5件の観測テストはループバックまたは凍結フレームのみを使用する。

3.18のHTTP準備状態プローブは、初回のコールド実行でタイムアウトしなくなった。修正は
に含まれ、 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
アサーションは弱めていない。

### サンプルCIと言語別スイート

サンプルランナーは [`samples_ci.py`](../../../.github/scripts/samples_ci.py)であり、
が駆動する。 [`samples.json`](../../../.github/samples.json)独自の単体テストは合格した (55件OK。
リモートキャプチャが変更されたときに、オフライン移行スイートを選択する処理を含む).
これらはスイートごとの結果であり、コース全体の合格率ではない。

| エコシステム | 結果 | 未実行。その理由 |
| --- | --- | --- |
| npm (TypeScript) | 合格 | なし |
| pip (Python) | 合格 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 未検証 (にはAI Toolkitホストが必要)。モジュール05のスイートコマンドは合格する (33件合格)が、ミラーの更新が遅れているため、そのCIインストールは未検証 `openai==3.61.0`。上流Dependabotの固定バージョン |
| NuGet (.NET) | 合格 | なし |
| Maven (Java) | 合格 | なし |
| Cargo (Rust) | 合格 | `03-llm-client` と `06-http-streaming` HTTPサーバーにはCコンパイラーが必要 `ring`/`aws-lc-sys`。このマシンでは未検証 |
| 上流適合性 | 追加のローカル実行：必須クライアントシナリオ32件が合格 (402件のチェック)。必須フィクスチャサーバーシナリオ37件が合格。否定系コントロール2件は、どちらも期待どおりに失敗。標準サーバーは既知29件、予期しない失敗0件、古い失敗0件 | 以前のGitHub Actionsは `def2bac38` サーバーのみを対象としており、標準の失敗34件を記録していた。追加対応の証明にはならない |

単独の `pytest` は `05-AdvancedTopics` ラボのフォルダーを収集するために使われていた
が、 `client.py` と `server.py` の名前が衝突していた。
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 現在は対象を限定し
モジュールのスイートのみを収集するため、CIコマンドと一致する。各ラボには独自の
`unittest` コマンドがある。

### 観測されたGitHub Actions

この [適合性実行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
は次の日時に正常に完了した。 **2026-12-05 01:58:02 UTC** 対象は
`def2bac38bfe60a1c4e59e6d28f708eaef134846`。ログには次の内容が記録されている。

- 標準サーバー：基準化された既知の失敗34件、予期しない失敗0件、古い失敗0件。
- フィクスチャサーバー：必須チェックの失敗なし。
- 否定系フィクスチャ：期待されたバージョンチェック3件のみで終了コード1。

同じリビジョンの [サンプルCI実行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
も次の日時に正常に完了した。 **2026-12-05 02:08:12 UTC**:
すべての **58件のジョブが** 成功した (選択処理と57件のサンプルジョブ)。次のスイートも含まれる。
TypeScript認証テスト、ワイヤードライバー、Python/.NETコントラクト、Java/Rustスイート。
ワークフローは `ubuntu-24.04`上で実行された。新しいオフラインのリモート観測テストを含む、レッスン3.20の5つの言語ジョブは合格した。これらはワークフロージョブの
結果であり、コース全体のテストケース合格率ではない。
。

これらの実行は、次にある以前の証跡に優先する。 `da9ffd081`。これにはレポートの
以前のLinux検証待ちに関する注意書きも含まれる。証明対象は記載されたリビジョンのみであり、キューに入ったジョブも、以前のリビジョンでの合格も、新しいコミットを保証しない。
。

### 適合性の追加確認、12月5日

新しい [クライアントゲート](../.github/conformance/README.md#sdk-client-and-negative-client)
には失敗の基準がない。必須シナリオ32件すべてが合格し、
発行者の否定系ケース、スコープの段階的拡大、メタデータ、ヘッダーのミラーリング、MRTRを含む。
追加の情報提供用シナリオ7件は、このドライバーでは明示的に未対応であり、それらの上流での失敗は別途保持されている。
。

メタデータ欠落時のクライアントが失敗するのは
`request-metadata:sep-2575-client-populates-meta`の場合のみ。ランナーテスト7件で、結果の欠落、予期しない成功、誤った失敗を検証する。
実際のゲートウェイテスト2件で、修正済みのサブスクリプションストリームとIDメタデータを検証する。§10の5つのコマンドはいずれも、変更後も記録済みの合格数を維持している。
。
。

標準ベースラインは、バッファーされたlisten応答の修正、レプリカのバージョンメタデータの追加、3.17のHTTP言語ポートでループバックOriginのみを許可したことにより、34件から29件に減った。
。
。
残りの各項目には `not implemented in lesson scope`というラベルが付いている。
2ツールのバスケットサンプルでは、上流フィクスチャの機能を利用できない。
これとは別に、完全版の参照フィクスチャは、基準化なしで必須サーバーシナリオ37件すべてに合格する。
このフィクスチャの結果は、レッスンのサンプルを認定するものではない。

固定された `json-schema-ref-no-deref` クライアントモックには、古いライフサイクルを明示的に
選択する必要がある。合格が証明するのは安全な `$ref` 処理であり、7月のワイヤー
対応ではない。ドライバーはこの例外を、他のワイヤー証跡とともに記録する。

## 更新後のギャップマトリックス

各行では、対象領域について概要の表現を維持している。概要の行番号は
監査対象のコミットを指す。

| 仕様領域 | 以前 | 現在 | 証跡 | 残る項目または阻害要因 |
| --- | --- | --- | --- | --- |
| 最新のリクエストエンベロープとバージョンエラー | OK | OK | 注釈付きエンベロープは [最初のサーバーの](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) チェック内 `-32022` にある。 `supported`/`requested` | なし |
| クライアントが先に検出する必要があるか？ | 誤り | OK | [Inspectorは](../03-GettingStarted/13-mcp-inspector/README.md) 「このクライアントは先に検出する」と記述し、最初に送信できる有効なリクエストを2つ示す。 [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) を `tools/list` 5つの言語で最初の最新リクエストとして送信する | なし |
| IDフィールドと認証の区別 | 不一致 | OK | [Security](../02-Security/README.md) と [Core Concepts](../01-CoreConcepts/README.md) は、IDがSHOULDであり、サンプル上の規約である点で一致している。 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | なし |
| Stdioの互換性とフォールバック | 表面的 | OK | 凍結ピアは [レッスン3.20にある](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (リモート観測の安全対策を含む25件のテスト) と、TypeScript、C#、Rust、Javaのポート。権限エラーはフォールバックと分けて扱う | リモート観測は、ホストされた7月時点のサポートを証明しない |
| セッションなし。サーバー発行ハンドル | OK | OK | 「Claim ticket」という表現は [3.17](../03-GettingStarted/17-stateless-core/README.md)にある。呼び出し元Aのハンドルは呼び出し元Bから拒否される [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | なし |
| 必須HTTPヘッダーと廃止されたGET | OK | OK | 否定系ヘッダーケースを [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)で再利用している。次を含む。 `test_tools_list_without_mcp_name_passes` | なし |
| カスタムパラメータのミラーリングとゲートウェイポリシー | 表面的 | OK | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md)：秘密情報ではない注釈付き `region`、有効な/無効な注釈、本文の不一致。Pythonでは (44件のテスト) 、および [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 任意のAPIMポリシーは、稼働中のゲートウェイには適用されていない (未検証。有料リソースなし) |
| SSE応答の欠落、再試行 | 表面的 | OK | ゲートウェイの応答欠落テストでは (新しいリクエストIDを使っても書き込みを繰り返さない); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [リアルタイムトレース](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | リアルタイムトレースはメモリ内トランスポートを使用する |
| サブスクリプションとリクエスト通知の違い | 表面的 | OK | [レッスン3.19](../03-GettingStarted/19-subscriptions/README.md)：ack、フィルター、サブスクリプションID、切断と再listen、 `test_graceful_close_then_relisten_and_refetch`; [ワイヤーレコーダー](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Pythonのみ |
| キャッシュフィールドとツール順序の安定性 | OK | OK | 3.17のチェック。 [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | なし |
| プライベートキャッシュ、ページネーション、プロンプトキャッシュのコスト | 表面的 | OK | [キャッシュラボ](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (：コールド時の/ウォーム時の/期限切れの件数、異なるカーソル、呼び出し元の切り替え、1回の `listChanged` 無効化。MRTRは決してキャッシュされず、プロンプトプレフィックスの安定性は別途測定); [TypeScriptポート](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | プロンプトプレフィックスの安定性は、プロバイダーのキャッシュヒットではなく、バイト単位で測定する |
| リソースおよび予約済みエラー | 合格 | 合格 | エラー早見表は [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) で扱い、 `-32021`、旧サーバー `-32002` および予約済み範囲も対象とする | なし |
| 削除されたメソッドと非推奨のLogging | 合格 | 合格 | リファレンスカードのログレベルに関する注記、 `ping` および `logging/setLevel` 戻り値 `404` と `-32601` に関する注記 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | なし |
| MCPホップでのトレース伝播 | 不十分 | 合格 | W3C `traceparent`/`tracestate`/`baggage` ゲートウェイテストでのアサーション、2つのプロセス間で相関付けられたトレース [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | エクスポーターバックエンドは実行しない |
| MRTRと `resultType` | 合格 | 合格 | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 未知の値を拒否し、「不在なら完全」を以前のピアに限定する | なし |
| URLモードのエリシテーション | 不十分 | 合格 | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：宛先の厳密な一致、同意、先読みなし、フレーム内にシークレットなし、結果確認の再試行、 `elicitation/complete`、Javaとの同等性 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ブラウザーは起動しない。宛先にはループバックのフィクスチャを使用 |
| Roots/互換性の概念としてのSampling | 合格 | 合格 | [3.14](../03-GettingStarted/14-sampling/README.md) URLとリダイレクトを維持する。 [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 明示的な引数を先に示す。 [5.6](../05-AdvancedTopics/mcp-sampling/README.md) は「モデルを直接呼び出す」 | なし |
| 汎用拡張ネゴシエーション | 不十分 | 合格 | 拡張あり・なしの同一リクエストを [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) で比較し、 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)EMAの非サポート時のフォールバックも確認 | なし |
| 拡張のリリースポリシー | 古い | 合格 | Experimental、Beta、Stable、およびパッケージ・ワイヤー・ホストのサポートの違いを [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | なし |
| Async Tasks | 不十分 | 合格 | [Tasksラボ](../05-AdvancedTopics/mcp-tasks/README.md)：オプトイン、即時実行とタスク実行、再起動、ジッターを伴うポーリング、 `tasks/update`、終端結果、キャンセル意図、呼び出し元の不一致。Pythonでは (21件のテスト) 、Cでは# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks仕様の固定バージョンは `ext-tasks@cc9aaac`。TypeScriptおよびRustのTasksラボはなし |
| MCP Apps | 合格 | 合格 | UIなしホストとの比較は [3.15](../03-GettingStarted/15-mcp-apps/README.md) | なし |
| エンタープライズ管理認証とM2M拡張 | 不足 | 合格 | [エンタープライズの選択課題](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：7つのHTTPトランスクリプト、Pythonで (33件のテスト) 、TypeScriptで (13)。対象者を3種類に分け、対象者不一致の拒否と非サポート時のフォールバックを確認 | ローカル発行者のみ。実際のEntraとOkta、SAMLアサーション、およびフィクスチャの `server/discover` は未検証 |
| Skills、Server Cards、Events | 不足 | 合格 | [比較ページ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) に段階と日付を記載。 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17件のテスト)でカードとスキルを確認 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skillsはホスト側のみでテスト |
| OAuth、リソースメタデータ、CIMD/DCR | 合格 | 合格 | 登録順序は [Security](../02-Security/README.md)に記載。DCRのフォールバックテストも維持 | なし |
| RFC 9207のミックスアップチェック | 合格 | 合格 | このレッスンでは `flow.test.ts` ケースへのリンクを示し、3つの発行者を明記 | なし |
| スコープとステップアップ認証 | 不十分 | 合格 | スコープの結合、上限付き再試行、拒否時も既存のアクセスを維持：ゲートウェイのステップアップテスト | PKCEブラウザーフローなし (未検証) |
| リフレッシュトークンとパスベースの発行者検出 | 不十分 | 合格 | エンタープライズテストで、パスを含む発行者の検出順序と拒否されたリフレッシュトークンを確認。どちらもアクセス範囲を拡大しない | なし |
| トークンパススルー、代理人問題、SSRF、ハンドル窃取 | 合格 | 合格 | 最新エンドポイントにおける「状態ハンドルの乗っ取り」を [Security](../02-Security/README.md) | で確認 |
| ツール汚染、注入されたツール出力、サプライチェーン | 不十分 | 合格 | オフラインゲートは [検出と信頼の区別](../06-CommunityContributions/discover-vs-trust/README.md)に記載：説明の変更には新たな承認が必要で、出力はデータのまま。ツール設計のチェックも実施 | なし |
| レジストリ/検出/公開 | 不十分 | 合格 | ローカルで `server.json` 固定されたスキーマに照らして検証。パッケージIDと名前空間を照合。公開提出は行わない | なし |
| Inspector、コントラクト、回帰テスト | 不十分 | 合格 | [`conformance.yml`](../../../.github/workflows/conformance.yml) 必須のSDKクライアントシナリオ32件とフィクスチャサーバーシナリオ37件、保持されたワイヤー記録、および両ロールでの厳密な失敗を確認するネガティブコントロールを追加。 [フォローアップ結果](#conformance-follow-up-december-5) | 標準サーバーには29件のチェックが残り、 `not implemented in lesson scope`とラベル付けされている。フィクスチャの正常結果はサーバーの適合性を証明しない。上流のクライアントモック1件は明示的にレガシー扱い。情報提供用シナリオ7件はこのドライバーではサポートされない。Inspector 2.17.0は未検証 |
| スケールアウト、サーバーレス、コスト/レイテンシー | 不十分 | 合格 | [2レプリカのラボ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：別々のプロセス、共有ストア、レプリカの再利用、レイテンシー、相関付けられたトレース (7件のテスト) | ACAデプロイは任意の選択課題であり、未実行 (未検証。有料) |
| ツール設計と構造化結果 | 不十分 | 合格 | [ツール設計](../08-BestPractices/tool-design/README.md) (37件のテスト)：配列・スカラー出力、スキーマエラー、上限付き合成、ローカルのみ `$ref` | モデルのツール選択にはライブモデルではなく決定論的なスタブを使用 |
| 空のページネーションカーソル | 合格 | 合格 | 空のカーソルと省略されたカーソルを個別にテスト [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | なし |
| 言語間の移行 | 不整合 | 合格 | 1つの [共有ワイヤートランスクリプト](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [カードを](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 言語ごとに用意。 [機能マトリクス](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) には [日付入りのLearnキャプチャ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) と、サポート対象外であることを期待する最新プローブを含む | GoとRubyは参考情報のみ。Foundryのホスト型リビジョンは未検証 |
| コントリビューター向けガイダンスと証拠の鮮度 | 古い | 合格 | [AGENTS.md](../AGENTS.md) では00～12を使用し、Cの# 2.4.1行と明示的な置き換えルールを記載 | なし |

## 規範チェックリストの網羅状況

| チェックリスト項目 | レッスン | テスト | 結果 |
| --- | --- | --- | --- |
| M1 セッションなし。ハンドルは認可情報ではない | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Security](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (呼び出し元Bは呼び出し元Aのハンドルを使えない); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | テスト済み |
| M2 initializeなし。リクエストごとに `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [最初のサーバー](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | テスト済み |
| M3 `server/discover`。stdioプローブのルール | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) とポート | テスト済み |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | テスト済み (Python) |
| M5 なし `ping`/`logging/setLevel`。リクエストごとに `logLevel` | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | テスト済み |
| M6 Tasksはオプトイン。取得、/更新、/キャンセル | [Tasksラボ](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | テスト済み |
| M7 MRTR `input_required`、新しいID、不透明で拘束された状態 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | テスト済み |
| M8 `resultType`。未知の値は拒否。省略を許すのは古いピアのみ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | テスト済み |
| M9 SSE再開なし。新しいID。アプリケーションレベルで再生安全性を確保 | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [サイドカー](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | テスト済み |
| m1 拡張ネゴシエーション | [Tasksラボ](../05-AdvancedTopics/mcp-tasks/README.md), [Betaの選択課題](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | テスト済み |
| m2 におけるW3Cトレースキー `_meta` | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [2レプリカ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | テスト済み |
| m3 決定論的な `tools/list` 順序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | テスト済み |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`。認証情報ではない | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | テスト済み |
| m5 `ttlMs`/`cacheScope`。プライベートキャッシュ。TTLはポーリングではない | [キャッシュラボ](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | テスト済み |
| m6 リソースが存在しない場合は `-32602`旧形式を受け入れる `-32002` | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` をテスト済み。受け入れを `-32002` 解説している (古いリソースサーバーのフィクスチャはなし) |
| m7 RFC 9207 `iss` | [Security](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`。エンタープライズテスト | テスト済み |
| m8 DCR `application_type` | [Security](../02-Security/README.md), [エンタープライズのトランスクリプト07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` のDCRテスト。 [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | テスト済み |
| m9 発行者ごとにキー付けされた認証情報 | [Security](../02-Security/README.md) | `flow.test.ts`。エンタープライズ向けPythonおよびTypeScriptテスト | テスト済み |
| m10 JSON Schema 2020-12；任意のJSON値；ネットワークなし `$ref`；合成範囲を限定 | [ツール設計](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20の出力スキーマテスト | テスト済み |
| m11 いいえ `elicitation/complete`；機密入力にはURLモードを使用 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | テスト済み |
| m12 エラー割り当て | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` ゲートウェイ、 `-32021` タスク、 `-32022` 3.17 | テスト済み。「決して出力しない `-32002` または `-32042`」と教える |
| D1 ルート、サンプリング、プロトコルロギング | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 置換をテスト済み：明示的なハンドル拒否を `test_advanced.py`で実施；リクエストごとの `logLevel` における [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 置換をテスト済み；2027-07-28の適格日を教えるが、削除の約束ではない |
| D2 旧HTTP+SSE | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | 従来の裸の `404` での `05-AdvancedTopics/tests/conftest.py` | テスト済み |
| D3 サンプリング `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | なし | 現行サンプルではSamplingを送信しないと説明 |
| D4 DCR互換性のみ | [セキュリティ](../02-Security/README.md) | DCRフォールバックテストを維持 | テスト済み |
| PR 2710の数値境界 | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | なし | 実行時の影響がないスキーマジェネレーター修正として説明 |
| SEP-2596のライフサイクル、SEP-1850のプロセス | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | なし | RPCではなくプロセスとして説明 |
| SEP-2207のリフレッシュトークン | [エンタープライズ選択科目](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | リフレッシュトークン拒否テスト | テスト済み |
| SEP-2350のスコープ累積 | [ゲートウェイ演習](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ステップアップテスト | テスト済み |
| SEP-2351のASメタデータ順序 | [エンタープライズ選択科目](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | パス付きissuerテスト | テスト済み |
| PR 2463：リストは認可済みセットで、空の場合もある | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md), [キャッシュ演習](../04-PracticalImplementation/caching/README.md) | 呼び出し元の切り替えを `test_caching.py` | 説明；呼び出し元ごとのリストは演習するが、空の認可済みリストは扱わない |
| ページネーション：空カーソル、単一スコープ、ジッター/バックオフ | [ページネーション](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | テスト済み |
| キャンセルとHTTPフレーミング | [プロトコル機能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | テスト済み |
| SSEキープアライブ、 `X-Accel-Buffering: no` | [プロトコル機能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | テスト済み |
| stdioのライフタイム、シャットダウン、リクエストIDの一意性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [リアルタイム](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdinクローズテスト；リクエストIDテストは [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | テスト済み |
| フォームにシークレットを含めない；Rootsは強制しない；補完は100件まで | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | フレーム内のシークレットテストは `test_url_mode.py` | フォームはテスト済み；100件の上限は説明済み (コースサンプルでは補完を実装しない) |
| SEP-2484はSEPのゲート | [適合性README](../.github/conformance/README.md) | なし | 説明済み |
| 拡張機能：Apps (安定版) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 既存のAppsホストプロジェクト | UIのないホストとの比較で説明 |
| 拡張機能：EMA、Client Credentials (安定版) | [エンタープライズ選択科目](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | テスト済み (ローカルissuer) |
| 拡張機能：Tasks (ベータ版) | [Tasks演習](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` がタスクID；キャンセルは完了ではない | テスト済み |
| 拡張機能：Skills、Server Cards、Events (ベータ版) | [比較ページ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | テスト済み (選択科目) |
| 拡張機能：Experimental | [比較ページ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | なし | リビジョンを固定し、選択科目のみと説明 |

## 変更の概要

| 概要セクション | 項目 | 変更内容 | ファイル | テスト | 結果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ギャップ1：プライベートキャッシュ | 2つのプリンシパルを使うキャッシュクライアント；1回の `listChanged` 無効化；MRTRは決してキャッシュしない | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 合格 |
| §1, §6.2 | ギャップ2：リッスンと復旧 | キャプチャした2つのストリーム、再リッスン、操作キーを扱うレッスン3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 合格 |
| §1, §6.3 | ギャップ3：永続的なTasks | PythonとCのTasks演習# (2.4.1 Tasksパッケージ) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 合格 |
| §1, §6.5 | ギャップ4：ゲートウェイ | `x-mcp-header` ミラーリング、認証済みポリシー、ステップアップ、W3Cトレース | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44、TypeScript 27 | 合格 |
| §1, §6.7 | ギャップ5：移行ゲート | 5言語の固定されたピアを使うレッスン3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25；TypeScript 30；C# 7；Rust 13；Java 19 | 合格 |
| §2 | SDK移行カード | TypeScript、Python、C#、RustとJavaのカード；Go/Rubyの参考ノート；ティアとツールに関する注記 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | レッスン3.20のテストスイート | 合格 |
| §2, §4 | C# 2.4.1 | 回帰実行後にピンを2.4.0から更新；Tasksパッケージを追加 | `.csproj` モジュール03～05のファイル | NuGetテストスイート | 合格 |
| §3 | ギャップマトリクスの行 | 残存注記付きで全36行がOKに | 参照： [ギャップマトリクス](#updated-gap-matrix) | 記載のとおり | 合格 |
| §4 | 3.18の準備状況プローブ | プローブは実際の応答を待機；アサーションは弱めていない | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10の実行 | 合格 |
| §4 | JavaとRustの同等性 | コアのみのJava 3.17/3.18のフィクスチャとJava 3.20の旧ピア移植；Discover選択を含むRust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | MavenおよびCargoのテストスイート | 合格 |
| §4 | ホスト環境に関する注意 | Foundryのページには、ホストされたエンドポイントのリビジョンは証明されていないと記載 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | なし (文章) | 完了 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 古いナビゲーションラベルを廃止し、URLは維持；ライフサイクルの文を改訂 | レッスンREADME | なし (文章) | 完了 |
| §5 | リアルタイムとサイドカー | 「後でもう一度確認」「変更時に知らせる」「進捗を知らせる」を並べ、それぞれに失敗トレースを1つずつ掲載 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 合格 |
| §6.4 | URLモードの同意 | フォームとURLモード、正確な宛先、同意、先読みなし、結果が得られない場合の再試行 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 合格 |
| §6.6 | Discoverは信頼性を意味しない | Registry、Server Cards、 `server/discover` と `tools/list` を比較；ローカル `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 合格 |
| §6.8 | エンタープライズ選択科目 | ユーザー委任、M2M、EMA ID-JAG、3つのaudience、フォールバック | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33、TypeScript 13 | 合格 |
| §6.9 | 2つのレプリカ | 個別プロセス、共有ストア、再利用レプリカ、レイテンシ、トレース | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 合格；ACAは未検証 |
| §3 | ツール設計 | 構造化結果とスキーマの安全性 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 合格 |
| §3 | ベータ拡張機能 | 段階ラベル付きの比較とEventsの選択科目1つ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 合格 |
| §3, §7 | 適合性ゲート | 固定したクライアントおよびサーバーのテストスイート；ネガティブコントロール；ストリーミング/identity/正規サーバーでのorigin修正 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [ゲートウェイ](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | クライアントシナリオ32件、フィクスチャサーバーシナリオ37件、両方のネガティブコントロールとゲートウェイ回帰テスト | フィクスチャは問題なく合格；レッスンサンプルには明示的に範囲を限定したベースラインチェック29件を維持 |
| §7 後日 | 日付付きのリモート観測 | 拒否された7月のDiscoverプローブと、独立して選択された2025-06-18をネゴシエートするレガシー接続を記録；認証情報やツール呼び出しはなし | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 5件 `RemoteObservationTests` 25件の移行テストスイート内；ローカルピアと保持フレームのみ | 合格；リモートでの7月サポートを主張しない |
| §8 | カバレッジ | すべてのチェックリスト項目を対応付け | 参照： [カバレッジ](#coverage-of-the-normative-checklist) | 記載のとおり | 完了 |
| §0.7 | コントリビューター向けガイダンス | 00～12の範囲、日付付きSDK表、優先規則 | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | なし (文章) | 完了 |
| §10 | コレクション修正 | 裸の `pytest` モジュール05内ではモジュールのテストスイートのみを実行 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33件合格 | 合格 |

## ロードマップの完了条件

| フェーズ | 完了条件 | ステータス |
| --- | --- | --- |
| 現在 | 学習者向け経路に普遍的なハンドシェイクや初回呼び出しの主張はない | 達成：Inspectorとクライアントのレッスンを改訂；共有トランスクリプトが送信 `tools/list` 最初の |
| 現在 | キーがプリンシパル間で共有されるとキャッシュテストが失敗する | 達成： `test_caching.py` パーティションと呼び出し元切り替えのテスト |
| 現在 | CIは正確な上流バージョン、リビジョン、シナリオを明示；ネガティブフィクスチャでジョブを失敗させる | 達成： `conformance.yml` バージョン、リビジョン、要件セットを固定； `broken_server.py` 失敗する `sep-2575`. [GitHub Actionsの証拠](#observed-github-actions) 記載されたリビジョンで |
| 現在 | .NETパッチを評価済み | 達成：2.4.1をレビューし、ピン留めを更新 |
| 次 | 2つの別個のストリームを取得 | 達成：3.19のワイヤーレコーダー |
| 次 | クライアントを再起動してもタスクは存続する。オプトインしない限りTasksは使用されない | 達成： `test_tasks.py` |
| 次 | ヘッダー/本文の整合性と識別情報を検証済み | 達成：ゲートウェイテスト |
| 次 | 本番環境の認証情報を必要とするテストはない | ローカル発行者、ループバックピア、固定データのみ |
| 後続 | すべてのセルに根拠を示した機能マトリックス、またはUNVERIFIEDの理由 | 達成： [機能マトリックス](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 後続 | 日付付きのリモート観測 | 公開Learnエンドポイントについて達成： [UTC日時付きフレームと再現手順](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 予想される未サポートの7月のプローブを2025-06-18のカタログと区別する。Foundryとインタラクティブホストは引き続きUNVERIFIED |
| 後続 | 公開後にBeta拡張機能と2027年3月の目標を再確認 | ブリーフの要件に従い、タグ付きの安定版リビジョンが存在するまで延期 |

### 実装受け入れの整合性確認

Nowフェーズのサーバースモークゲートは、§3の推奨事項のすべてではありませんでした。今回の
フォローアップでは、シナリオを考慮したSDKクライアント、必須のクライアント
シナリオ全32件、独立したクライアントCIジョブ、保存された結果を追加しています。
[適合性に関する制約](../.github/conformance/README.md#read-the-results-with-care)
は、全フィクスチャのカバレッジと標準バスケットサーバーを引き続き区別し、
未サポートの参考シナリオと必須の失敗ケースも区別します。

以前未解決だった実装項目は、コミットと実行証跡に照らして整合性を確認しました。
ユーザーの要望により、翻訳の追跡は対象外です。
翻訳は自動生成されるためです。

## 未決定事項とデフォルト

メンテナーはこれらのデフォルトを確認してください。

1. **必須の相互運用性ゲート:** PythonとTypeScript。標準の
   適合性ターゲットはlesson 3.17のPythonサーバーです。
2. **保証される拡張機能:** Apps (Stable) とTasks (Beta)。それ以外はすべて
   任意項目です。
3. **有料クラウドへのデプロイ:** 評価対象の成果ではなく、任意の選択項目です。
4. **すべてのセルを保証するものではない:** Javaの拡張機能の制限、ホスト環境に関する2つの
   注意点、Goモジュールの欠落は、機能マトリックスに記載されています。
5. **適合性のピン留め:** ブリーフではv0.1.16が指定されていましたが、これは7月の要件セットより前のバージョンです。ゲートでは
   をピン留めしています `0.2.0-alpha.12` 時点で `c37eec8` を含む
   `--requirements 2026-07-28`。7月の要件セットを含む最初の安定版リリースに置き換えてください。
   。

### メンテナー向け注記

- TypeScript、C# 、Rust `Auto` は `initialize` にフォールバックします（stdio
  `-32010`）。ラボではこのダウングレードを防止します。このガードは実践上のものであり、
  仕様上のルールではありません。上流へのIssueはまだ報告されていません。
- 内部npmプロキシが、一部のロックファイルの `resolved` URLに含まれています。
- AspireとFoundryのサンプルは、依存関係として古いMCPパッケージを引き続き取得します。
- `openai==3.61.0` (上流のDependabotによるピン留め) はビルドマシンの
  ミラーになく、モジュール05のCIインストールをローカルで再現できませんでした。
- markdownlint (のデフォルトルールでは) ベース
  コミットと比べて、新たなルール違反は検出されませんでした。ただし、行の長さ (MD013は既存のベースラインであり、) にMD034が1件あります
  `08-BestPractices/tool-design/README.md`。このメールアドレスだけの行は意図的に残しています。
  `test_lesson_readme_lists_every_fixture_request` READMEに各フィクスチャリクエストが
  原文どおりに含まれていることを確認します。

## 未検証項目

| 項目 | 理由 |
| --- | --- |
| Python 3.13.17でのローカルWindows実行 | ローカルで利用できたのは3.13.14のみでした。観測されたLinuxワークフローは3.13.17に設定されています |
| 公開npmおよびPyPIからの復元 | 復元には内部ミラーを使用しました |
| クライアントゲートの参考シナリオ | 実装されていない拡張機能の7つの/リリース後のケースは、7月の採点対象ではなく、未サポートとして保持されています。必須シナリオは実行されています |
| Inspector 2.17.0 | インタラクティブなブラウザーセッションが必要 |
| APIMポリシー | 適用されていません。有料ゲートウェイが必要になります |
| ACAの2レプリカデプロイ | 任意の有料選択項目 |
| 実際のEntraまたはOkta、SAML、PKCEのブラウザーフロー | 設計上、ローカル発行者のみ |
| Cコンパイラーが必要なローカルWindows Rustサンプル | ローカルマシンにコンパイラーがありません。記載されたリビジョンで、これらのサンプルCIジョブはLinux上で成功しました |
| モジュール10のAI Toolkitホスト統合 | オフラインのサンプルCIジョブは成功しましたが、実際のAI Toolkitホストを試すものではありません |
| Foundryのホストリビジョンとインタラクティブホストの相互運用性 | 日付付きのリモート観測が対象とするのは、公開LearnエンドポイントとPython SDKクライアントのみです。テナントエンドポイント、実際の認証情報、Inspector、VS Codeは使用していません |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 実際のピアからの | スイートはSDKを直接使用します。これらのエラーを送信する固定ピアはないため、スタブトランスポートでカバーしています |
| Tasks仕様のうち `ext-tasks@cc9aaac` | Beta拡張機能は変更される可能性があります |
| TypeScriptまたはRustのTasks、Rust 3.18、Python以外のサブスクリプション | ブリーフで必須とされた言語の範囲外 |

## 翻訳のフォローアップ

ユーザーの要望により対象外です。翻訳は自動生成されます。
翻訳済みファイルや翻訳設定は変更していません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->