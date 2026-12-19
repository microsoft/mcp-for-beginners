# 本番環境とのギャップに関する概要：実装報告

このレッスンは、 [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**報告日:** 2026-12-05.
**概要:** 「初心者向けMCP：現行コースが本番環境向けに不足している点」
を `063e064` 安定版リビジョン2026-07-28に照らして監査。
**ブランチのベース:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**対象範囲:** モジュール00～12の英語ソース、ルート文書、CI。
`translations/` または `translated_images/` 以下のファイルは編集していない。

> [!NOTE]
> この報告書は、次の文書に記載された未解決のギャップに関する記述に優先する。
> [2026-07-28移行インベントリ](mcp-2026-07-28-migration.md) 両者の記述が
> 異なる場合に限る。このインベントリは、日付付き監査履歴として変更せずに保管する。

## 結果の読み方

**不足していたクライアント／/サーバーゲートを実装した.** 計画の照合
を12月5日に実施したところ、当初のゲートはサーバーのみをテストしていたことが判明した。その後の対応では、必須の上流クライアントシナリオ全32件と、ネガティブクライアントを追加し、
証跡も保持した。マトリックスの36行は、以下の教育用
フィクスチャ/基準ではOKだが、本番環境への対応を認定するものではない。主要な
サーバー障害5件を修正し、
残る29件は明示的に **レッスンの対象範囲では
未実装としてベースライン化**.

- <strong>テスト済み</strong> とは、チェックイン済みテストがその動作を実行し、以下の環境で合格したことを
  意味する。
- <strong>教育済み</strong> とは、レッスンでルールを説明しているものの、コースのサンプルに実行可能な適用箇所がないことを
  意味する。その理由も記載する。
- <strong>未検証</strong> とは、実行されていないチェックと、その理由を
- 意味する。ギャップマトリックスのOKステータスは、概要で推奨された対応を実施し、フィクスチャまたはテストに合格したことを
  意味する。コース内のすべての
  実装を認定するものではない。

## 環境

| ツール | 使用バージョン | リポジトリの対象 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ビルドマシンでは利用不可。正確なパッチ上では未検証) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上流適合性 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` の `c37eec8` | 参照先： [適合性の固定バージョン](#open-decisions-and-defaults) |

すべてのローカル実行はWindows 11で行った。パッケージの復元には社内ミラーを使用したため、
公開npmまたはPyPIからの復元は未検証。

上記のローカル環境は、次のものとは別である。
[観測されたGitHub Actionsの実行](#observed-github-actions)。
[日付付きのリモート観測](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
では、認証情報やツール呼び出しを使わず、同じPythonクライアントを使用した。

## セクション10の再現

| コマンド | 結果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | localhostを含む5件のテストがOK/127.0.0.1のOriginを許可し、外部Originは拒否 |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5件のテストがOK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8件合格 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18件合格 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6件合格 |

5つのコマンドすべてを、リモート観測の変更後である12月5日に再実行した。
ループバックOriginの変更後、3.17のプロトコルテストと上流
サーバーの両方を再実行した。レッスン用サーバーは既知29件、予期しない障害0件、古い障害0件で、
参照フィクスチャはベースラインなしで必須シナリオ37件すべてに合格した。拡張移行スイートも別途
合格した： **25件のテスト、
21件のサブテスト。**; 5件の観測テストではループバックまたは固定フレームのみを使用する。

3.18のHTTP準備状況プローブは、初回の低速実行時にタイムアウトしなくなった。修正は
に含まれ、 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
アサーションは一切弱めていない。

### サンプルCIと言語別スイート

サンプルランナーは [`samples_ci.py`](../../../.github/scripts/samples_ci.py)で、
により駆動される。 [`samples.json`](../../../.github/samples.json)独自のユニットテストは合格した (55件OK。
リモートキャプチャに変更があった場合に、オフライン移行スイートが選択されることも含む。).
これらはスイートごとの結果であり、コース全体の合格率ではない。

| エコシステム | 結果 | 未実行の理由 |
| --- | --- | --- |
| npm (TypeScript) | 合格 | なし |
| pip (Python) | 合格 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 未検証 (AI Toolkitホストが必要)。モジュール05のスイートコマンドは合格する (33件合格)が、ミラーの同期が遅れているためCIでのインストールは未検証 `openai==3.61.0`（上流のDependabot固定バージョン） |
| NuGet (.NET) | 合格 | なし |
| Maven (Java) | 合格 | なし |
| Cargo (Rust) | 合格 | `03-llm-client` と、 `06-http-streaming` HTTPサーバーにはCコンパイラが必要 `ring`/`aws-lc-sys`。このマシンでは未検証 |
| 上流適合性 | 追加のローカル実行：必須クライアントシナリオ32件に合格 (402件のチェック)。必須フィクスチャサーバーシナリオ37件に合格。ネガティブコントロール2件は想定どおりに失敗。正規サーバーは既知29件、予期しない障害0件、古い障害0件 | 以前のGitHub Actionsは `def2bac38` サーバーのみを対象とし、正規サーバーの障害34件を記録していた。追加対応の検証にはならない |

単独の `pytest` は `05-AdvancedTopics` ラボフォルダーを収集する際に
を `client.py` と `server.py` 再帰的に処理し、名前が衝突していた。
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 現在は対象を制限する
ことで、CIコマンドと一致させている。各ラボは独自の
`unittest` コマンドを保持する。

### 観測されたGitHub Actions

この [適合性実行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
は、 **2026-12-05 01:58:02 UTC** に
`def2bac38bfe60a1c4e59e6d28f708eaef134846`正常に完了した。ログには以下が記録されている：

- 正規サーバー：ベースライン化された既知の障害34件、予期しない障害0件、古い障害0件。
- フィクスチャサーバー：必須チェックの失敗なし。
- ネガティブフィクスチャ：想定されたバージョンチェック3件のみで終了コード1。

同じリビジョンの [サンプルCI実行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
は、 **2026-12-05 02:08:12 UTC**:
に正常完了し、 **全58ジョブが** 成功した (（選択ジョブ1件とサンプルジョブ57件）。)これには以下が含まれる：
TypeScriptの認証テスト、ワイヤードライバー、Python、/.NETコントラクト、Java、/Rustの各スイート。
ワークフローは `ubuntu-24.04`上で実行され、
新しいオフラインのリモート観測テストを含むレッスン3.20の5つの言語ジョブも合格した。これらはワークフロージョブの
結果であり、コース全体のテストケース合格率ではない。

これらの実行は、次に示された以前の証跡に優先する。 `da9ffd081`報告書の
以前のLinux検証保留という但し書きも含む。証明されるのは記載されたリビジョンのみであり、キュー内のジョブや以前のリビジョンでの合格は、新しいコミットの合格を証明しない。
いずれも新しいコミットの合格を証明しない。

### 適合性の追加対応、12月5日

新しい [クライアントゲート](../.github/conformance/README.md#sdk-client-and-negative-client)
には障害ベースラインがない。スコープ昇格、メタデータ、ヘッダーミラーリング、MRTRを含む必須シナリオ32件すべてに合格した。
、スコープ昇格、メタデータ、ヘッダーミラーリング、MRTRを含む。
追加の情報提供用シナリオ7件は、このドライバーでは明示的に未対応とされ、上流での失敗は別途保持されている。
上流での失敗は別途記録されている。

メタデータ欠落時のクライアントが失敗するのは
`request-metadata:sep-2575-client-populates-meta`のみ。7つのランナーテストで、結果の欠落、予期しない合格、誤った失敗を検証する。2つの実ゲートウェイテストで、修正済みのサブスクリプションストリームとIDメタデータを検証する。§10の5つのコマンドはすべて、変更後も記録済みの合格数を維持する。
。2つの実ゲートウェイテストでは
修正済みのサブスクリプションストリームとIDメタデータを検証する。§10の5つのコマンドはすべて、変更後も記録済みの合格数を維持する。
変更後も記録済みの合格数を維持する。

正規ベースラインは、バッファリングされたlisten応答の修正、レプリカバージョンメタデータの追加、3.17のHTTP言語ポートでループバックのみのOriginを許可したことで、34件から29件に減少した。
レプリカバージョンメタデータを追加し、3.17のHTTP言語ポートでループバックのみのOriginを許可した。
を許可した。
残る各項目には `not implemented in lesson scope`と表示されている。
2ツールのバスケットサンプルでは、これらの上流フィクスチャ機能を利用できない。
これとは別に、完全な参照フィクスチャはベースラインなしで必須サーバーシナリオ37件すべてに合格する。
このフィクスチャの結果は、レッスンサンプルを認定するものではない。

固定された `json-schema-ref-no-deref` クライアントモックでは、旧式のライフサイクルを明示的に
選択する必要がある。合格が証明するのは安全な `$ref` 処理であり、7月のワイヤー
サポートではない。ドライバーは、この例外を他のワイヤー証跡とともに記録している。

## 更新済みギャップマトリックス

各行では、該当領域について概要で使われた表現を維持している。概要中の行番号は
監査対象コミットのもの。

| 仕様領域 | 以前 | 現在 | 証跡 | 残る課題または阻害要因 |
| --- | --- | --- | --- | --- |
| 最新のリクエストエンベロープとバージョンエラー | OK | OK | 注釈付きエンベロープは [最初のサーバー](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) チェックに含まれる `-32022` と `supported`/`requested` | なし |
| クライアントは最初に探索する必要があるか？ | 誤り | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) は「このクライアントが最初に探索する」と記載し、有効な最初のリクエストを2つ示す。 [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) を送信する `tools/list` のが、5言語で最初の最新リクエストとなる | なし |
| IDフィールドと認証の区別 | 不整合 | OK | [Security](../02-Security/README.md) と [Core Concepts](../01-CoreConcepts/README.md) の説明は一致している：IDはSHOULDであり、サンプルにおける慣例である。 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | なし |
| stdioの互換性とフォールバック | 浅い | OK | 固定ピアを [レッスン3.20に追加](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (リモート観測の安全策を含む25件のテスト) さらにTypeScript、C#、Rust、Javaの各ポート。権限エラーはフォールバックと区別している | リモート観測は、ホスト環境での7月時点のサポートを証明しない |
| セッションなし。サーバー発行のハンドル | OK | OK | 「クレームチケット」という表現は [3.17](../03-GettingStarted/17-stateless-core/README.md)にあり、呼び出し元Aのハンドルは呼び出し元Bに拒否される [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | なし |
| 必須HTTPヘッダーと旧式GET | OK | OK | ネガティブなヘッダーケースを [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)で再利用。これには `test_tools_list_without_mcp_name_passes` | なし |
| カスタムパラメーターのミラーリングとゲートウェイポリシー | 浅い | OK | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md)：秘密情報を含まない注釈付き `region`、有効な/無効な注釈、本文の不一致。Python (44件のテスト) および [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 任意のAPIMポリシーは実稼働ゲートウェイに適用されていない (未検証。有料リソースなし) |
| SSE応答の欠落、リトライ | 浅い | OK | ゲートウェイの応答欠落テスト (新しいリクエストIDでも書き込みを繰り返さない); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [リアルタイムトレース](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | リアルタイムトレースではインメモリトランスポートを使用 |
| サブスクリプションとリクエスト通知 | 浅い | OK | [レッスン3.19](../03-GettingStarted/19-subscriptions/README.md)：確認応答、フィルター、サブスクリプションID、切断と再リッスン、 `test_graceful_close_then_relisten_and_refetch`; [ワイヤーレコーダー](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Pythonのみ |
| キャッシュフィールドと安定したツール順序 | OK | OK | 3.17のチェック； [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | なし |
| プライベートキャッシュ、ページネーション、プロンプトキャッシュのコスト効率 | 浅い | OK | [キャッシュラボ](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13：コールド/ウォーム/期限切れの回数、異なるカーソル、呼び出し元の切り替え、1回の `listChanged` 無効化。MRTRはキャッシュされず、プロンプトプレフィックスの安定性は別途測定); [TypeScriptポート](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | プロンプトプレフィックスの安定性は、プロバイダーのキャッシュヒットではなくバイト数で測定する |
| リソースおよび予約済みエラー | OK | OK | エラー早見表は [2026-07-28 ガイド](../01-CoreConcepts/mcp-2026-07-28.md) で扱う `-32021`、旧サーバー `-32002` および予約済み範囲 | なし |
| 削除されたメソッドと非推奨の Logging | OK | OK | リファレンスカードのログレベルに関する注記、 `ping` および `logging/setLevel` 返却 `404` とともに `-32601` における [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | なし |
| MCP ホップでのトレース伝播 | 不十分 | OK | W3C `traceparent`/`tracestate`/`baggage` ゲートウェイテストでのアサーション。2つのプロセス間で相関付けられたトレース [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | エクスポーターバックエンドは実行しない |
| MRTR および `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 未知の値を拒否し、「未指定は完全を意味する」の適用対象を以前のピアに限定する | なし |
| URL モードの elicitation | 不十分 | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：宛先の厳密な指定、同意、事前取得なし、フレームにシークレットを含めない、結果を再試行、 `elicitation/complete`。Java との同等性 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ブラウザーは起動しない。宛先にはループバックのフィクスチャを使用 |
| Roots/互換性の概念としての Sampling | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) URL とリダイレクトを維持する。 [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 明示的な引数を先頭に置く。 [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 「モデルを直接呼び出す」 | なし |
| 汎用拡張機能ネゴシエーション | 不十分 | OK | 拡張機能あり・なしで同じリクエストを [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) で実行 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)。EMA 非サポート時のフォールバック | なし |
| 拡張機能のリリースポリシー | 古い | OK | Experimental、Beta、Stable、およびパッケージ・ワイヤー・ホストの各サポートの違いを [2026-07-28 ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | なし |
| Async Tasks | 不十分 | OK | [Tasks ラボ](../05-AdvancedTopics/mcp-tasks/README.md)：オプトイン、即時実行とタスク、再起動、ジッター付きポーリング、 `tasks/update`、終端結果、キャンセル意図、呼び出し元の誤り。Python (21件のテスト) および C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks の仕様を固定 `ext-tasks@cc9aaac`。TypeScript または Rust の Tasks ラボはなし |
| MCP Apps | OK | OK | UI を持たないホストとの比較を [3.15](../03-GettingStarted/15-mcp-apps/README.md) | なし |
| エンタープライズ管理認証と M2M 拡張機能 | 不足 | OK | [エンタープライズ向け選択項目](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：HTTP トランスクリプト7件、Python (33件のテスト) および TypeScript (13)。対象者を3種類に明確に分け、対象者の誤りを拒否し、非サポート時のフォールバックを用意 | ローカル発行者のみ：実際の Entra と Okta、SAML アサーション、およびフィクスチャの `server/discover` は未検証 |
| Skills、Server Cards、Events | 不足 | OK | [比較ページ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) にステージと日付を記載。限定的な選択項目を1つ [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17件のテスト)。カードとスキルのチェックは [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills はホスト側のみでテスト |
| OAuth、リソースメタデータ、CIMD/DCR | OK | OK | 登録順序を [Security](../02-Security/README.md)に記載。DCR フォールバックテストは維持 | なし |
| RFC 9207 のミックスアップチェック | OK | OK | レッスンでは `flow.test.ts` ケースを示し、3つの発行者を明記 | なし |
| スコープとステップアップ | 不十分 | OK | スコープの和、回数を限定した再試行、拒否時も既存アクセスを維持：ゲートウェイのステップアップテスト | PKCE ブラウザーフローなし (未検証) |
| リフレッシュトークンとパスベースの発行者検出 | 不十分 | OK | エンタープライズテストで、パスを含む発行者検出の順序と拒否されたリフレッシュトークンを検証。どちらもアクセスを拡大しない | なし |
| トークンパススルー、代理権限、SSRF、ハンドル窃取 | OK | OK | 最新のエンドポイントに対する「state ハンドルの乗っ取り」を [Security](../02-Security/README.md) | なし |
| ツールポイズニング、注入されたツール出力、サプライチェーン | 不十分 | OK | オフラインゲートを [検出と信頼の区別](../06-CommunityContributions/discover-vs-trust/README.md)に記載：説明の変更には新たな承認が必要で、出力はデータのまま。ツール設計のチェックも実施 | なし |
| レジストリ/検出/公開 | 不十分 | OK | ローカルで `server.json` 固定されたスキーマに照らして検証済み。パッケージ ID と名前空間を照合。公開提出なし | なし |
| Inspector、コントラクト、回帰テスト | 不十分 | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) 必須の SDK クライアントシナリオ32件と必須のフィクスチャサーバーシナリオ37件、保持されたワイヤーレコード、および両ロールの厳密な失敗を確認するネガティブコントロールを含むようになった。 [追跡結果](#conformance-follow-up-december-5) | 正規サーバーには「」とラベル付けされた29件のチェックが残る `not implemented in lesson scope`。フィクスチャで問題がなかったことは、サーバーの適合性を証明しない。上流のクライアントモック1件は明示的にレガシー扱い。情報提供用シナリオ7件はこのドライバーでは未サポート。Inspector 2.17.0 は未検証のまま |
| スケールアウト、サーバーレス、コスト/レイテンシー | 不十分 | OK | [2レプリカのラボ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：別々のプロセス、共有ストア、レプリカの再利用、レイテンシー、相関付けられたトレース (7件のテスト) | ACA デプロイは任意の選択項目であり、実行していない (未検証。有料) |
| ツール設計と構造化された結果 | 不十分 | OK | [ツール設計](../08-BestPractices/tool-design/README.md) (37件のテスト)：配列およびスカラー出力、スキーマの失敗、範囲を限定した合成、ローカルのみ `$ref` | モデルのツール選択には、稼働中のモデルではなく決定論的なスタブを使用 |
| 空のページネーションカーソル | OK | OK | 空のカーソルと省略されたカーソルを別々にテスト [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | なし |
| 言語間の移行 | 不整合 | OK | 1つの [共通ワイヤートランスクリプト](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [カード](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 言語ごとに。 [機能マトリックス](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) と [日付入りの Learn キャプチャ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) および予期される未サポートの最新プローブ | Go と Ruby は参考ノートのみ。Foundry のホスト型リビジョンは未検証のまま |
| コントリビューター向けガイダンスと証拠の鮮度 | 古い | OK | [AGENTS.md](../AGENTS.md) では 00–12、C の# 2.4.1 行、および明示的な置き換え規則を使用 | なし |

## 規範チェックリストのカバレッジ

| チェックリスト項目 | レッスン | テスト | 結果 |
| --- | --- | --- | --- |
| M1 セッションなし。ハンドルは認可情報ではない | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Security](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (呼び出し元 B は呼び出し元 A のハンドルを使用できない); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | テスト済み |
| M2 初期化なし。リクエストごとの `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [最初のサーバー](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | テスト済み |
| M3 `server/discover`。stdio プローブの規則 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) およびポート | テスト済み |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | テスト済み (Python) |
| M5 なし `ping`/`logging/setLevel`。リクエストごとの `logLevel` | [2026-07-28 ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | テスト済み |
| M6 Tasks はオプトイン。取得/更新/キャンセル | [Tasks ラボ](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | テスト済み |
| M7 MRTR `input_required`、新しい ID、不透明で境界付けされた状態 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | テスト済み |
| M8 `resultType`。未知の値は拒否。省略を許すのは旧ピアのみ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | テスト済み |
| M9 SSE 再開なし。新しい ID。アプリケーションレベルのリプレイ安全性 | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [サイドカー](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | テスト済み |
| m1 拡張機能ネゴシエーション | [Tasks ラボ](../05-AdvancedTopics/mcp-tasks/README.md), [Beta の選択項目](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | テスト済み |
| m2 における W3C トレースキー `_meta` | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [2つのレプリカ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | テスト済み |
| m3 決定論的な `tools/list` 順序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | テスト済み |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`。認証情報ではない | [ゲートウェイラボ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | テスト済み |
| m5 `ttlMs`/`cacheScope`。プライベートキャッシュ。TTL はポーリングではない | [キャッシュラボ](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | テスト済み |
| m6 リソースなし `-32602`。旧形式を受け入れる `-32002` | [2026-07-28 ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` をテスト済み。受け入れを `-32002` 解説 (旧リソースサーバーのフィクスチャなし) |
| m7 RFC 9207 `iss` | [Security](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`。エンタープライズテスト | テスト済み |
| m8 DCR `application_type` | [Security](../02-Security/README.md), [エンタープライズトランスクリプト 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR テスト。 [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | テスト済み |
| m9 発行者ごとにキー設定された認証情報 | [Security](../02-Security/README.md) | `flow.test.ts`。エンタープライズ向け Python および TypeScript テスト | テスト済み |
| m10 JSON Schema 2020-12；任意のJSON値。ネットワークなし `$ref`；合成範囲を制限 | [ツール設計](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20出力スキーマテスト | テスト済み |
| m11 なし `elicitation/complete`；機密入力にはURLモード | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | テスト済み |
| m12 エラーの割り当て | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` ゲートウェイ、 `-32021` タスク、 `-32022` 3.17 | テスト済み。「決して出力しない `-32002` または `-32042`」と教える |
| D1 ルート、サンプリング、プロトコルログ記録 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 置き換えをテスト済み：明示的なハンドル拒否を `test_advanced.py`で `logLevel` リクエストごとに [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 置き換えをテスト済み。2027-07-28の適格日を教えているが、削除の約束ではない |
| D2 旧HTTP+SSE | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | 従来型のベア `404` で `05-AdvancedTopics/tests/conftest.py` | テスト済み |
| D3 サンプリング `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | なし | 現行のサンプルではSamplingを送信しないと説明 |
| D4 DCR互換性のみ | [セキュリティ](../02-Security/README.md) | DCRフォールバックテストを維持 | テスト済み |
| PR 2710 数値境界 | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | なし | 実行時の表面を伴わないスキーマジェネレーターの修正として説明 |
| SEP-2596のライフサイクル、SEP-1850のプロセス | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md) | なし | RPCではなくプロセスとして説明 |
| SEP-2207更新トークン | [エンタープライズ向け選択項目](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 更新トークンテストを見送り | テスト済み |
| SEP-2350スコープ蓄積 | [ゲートウェイの演習](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ステップアップテスト | テスト済み |
| SEP-2351 ASメタデータの順序 | [エンタープライズ向け選択項目](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | パス付き発行者テスト | テスト済み |
| PR 2463のリスト＝認可済みセット。空の場合もある | [2026-07-28ガイド](../01-CoreConcepts/mcp-2026-07-28.md), [キャッシュ演習](../04-PracticalImplementation/caching/README.md) | 呼び出し元の切り替えを `test_caching.py` | 説明。呼び出し元ごとのリストを検証するが、空の認可済みリストは検証しない |
| ページネーション：空のカーソル、単一スコープ、ジッター/バックオフ | [ページネーション](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | テスト済み |
| キャンセルとHTTPフレーミング | [プロトコル機能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | テスト済み |
| SSEキープアライブ、 `X-Accel-Buffering: no` | [プロトコル機能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | テスト済み |
| stdioのライフタイム、シャットダウン、リクエストIDの一意性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [リアルタイム](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdinクローズテスト。リクエストIDテストは [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | テスト済み |
| フォームにシークレットを含めない。Rootsは強制機構ではない。補完は100件に制限 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | フレーム内のシークレットのテストを `test_url_mode.py` | フォームはテスト済み。100件の上限は説明済み (コースのサンプルでは補完を実装しない) |
| SEP-2484はSEPゲート | [適合性README](../.github/conformance/README.md) | なし | 説明済み |
| 拡張機能：Apps (安定版) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 既存のAppsホストプロジェクト | UIなしのホストとの比較を含めて説明 |
| 拡張機能：EMA、クライアント認証情報 (安定版) | [エンタープライズ向け選択項目](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | テスト済み (ローカル発行者) |
| 拡張機能：Tasks (ベータ版) | [Tasks演習](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` はタスクID。キャンセルは完了を意味しない | テスト済み |
| 拡張機能：Skills、Server Cards、Events (ベータ版) | [比較ページ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | テスト済み (選択項目) |
| 拡張機能：実験的機能 | [比較ページ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | なし | リビジョンを固定し、選択項目のみと説明 |

## 変更の概要

| 簡潔なセクション | 項目 | 変更内容 | ファイル | テスト | 結果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ギャップ1：プライベートキャッシュ | 2つのプリンシパルを使うキャッシュクライアント。1つの `listChanged` 無効化。MRTRは決してキャッシュしない | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 合格 |
| §1, §6.2 | ギャップ2：リッスンと復旧 | 2つのキャプチャ済みストリーム、再リッスン、操作キーを扱うレッスン3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 合格 |
| §1, §6.3 | ギャップ3：永続的なTasks | PythonとCのTasks演習# (Tasksパッケージ2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 合格 |
| §1, §6.5 | ギャップ4：ゲートウェイ | `x-mcp-header` ミラーリング、認証済みポリシー、ステップアップ、W3Cトレース | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44、TypeScript 27 | 合格 |
| §1, §6.7 | ギャップ5：移行ゲート | 5言語の固定済みピアを扱うレッスン3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25、TypeScript 30、C# 7、Rust 13、Java 19 | 合格 |
| §2 | SDK移行カード | TypeScript、Python、C#、RustとJavaのカード。Go/Rubyリファレンスノート。ティアとツールに関する注記 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | レッスン3.20のスイート | 合格 |
| §2, §4 | C# 2.4.1 | 回帰テスト後にピンを2.4.0から更新。Tasksパッケージを追加 | `.csproj` モジュール03～05のファイル | NuGetスイート | 合格 |
| §3 | ギャップマトリクスの行 | 残存注記を含め、全36行がOKに | 参照 [ギャップマトリクス](#updated-gap-matrix) | 記載のとおり | 合格 |
| §4 | 3.18準備状況プローブ | 実際の応答を待機。アサーションは弱めていない | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10の実行 | 合格 |
| §4 | JavaとRustの同等性 | コアのみのJava 3.17/3.18フィクスチャとJava 3.20の旧ピア移植版。Discover選択を含むRust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | MavenとCargoのスイート | 合格 |
| §4 | ホスト環境に関する注意事項 | Foundryのページに、ホストされたエンドポイントのリビジョンは証明されていないと記載 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | なし (説明文) | 完了 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 古いナビゲーションラベルを廃止し、URLは維持。ライフサイクルに関する文を改訂 | レッスンのREADME | なし (説明文) | 完了 |
| §5 | リアルタイムとサイドカー | 「あとでもう一度聞く」「変更があったら知らせる」「進捗を教える」を並べ、それぞれに失敗トレースを1つ記載 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 合格 |
| §6.4 | URLモードの同意 | フォーム対URLモード、正確な宛先、同意、事前フェッチなし、結果確認の再試行 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 合格 |
| §6.6 | Discoverは信頼を意味しない | レジストリ、Server Cards、 `server/discover` と `tools/list` を比較。ローカル `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 合格 |
| §6.8 | エンタープライズ向け選択項目 | ユーザー委任、M2M、EMA ID-JAG、3つのオーディエンス、フォールバック | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33、TypeScript 13 | 合格 |
| §6.9 | 2つのレプリカ | 別プロセス、共有ストア、再利用されたレプリカ、レイテンシ、トレース | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 合格。ACA未検証 |
| §3 | ツール設計 | 構造化結果とスキーマの安全性 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 合格 |
| §3 | ベータ版拡張機能 | ステージ別の比較とEventsの選択項目1つ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 合格 |
| §3, §7 | 適合性ゲート | 固定済みクライアントおよびサーバースイート、ネガティブコントロール、ストリーミング/ID/標準サーバーでのオリジン修復 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [ゲートウェイ](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | クライアントシナリオ32件、フィクスチャサーバーシナリオ37件、両方のネガティブコントロール、ゲートウェイ回帰テスト | フィクスチャは問題なく合格。レッスンのサンプルには、明示的に範囲を定めたベースラインチェック29件を維持 |
| §7 後日 | 日付入りのリモート観測 | 拒否された7月のDiscoverプローブと、独立して選択したレガシー接続が2025-06-18をネゴシエートした記録を取得。認証情報やツール呼び出しはなし | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 5件 `RemoteObservationTests` 移行スイートの25テスト中。ローカルピアと保持済みフレームのみ | 合格。7月のリモート対応は主張しない |
| §8 | 網羅範囲 | すべてのチェックリスト項目を対応付け | 参照 [網羅範囲](#coverage-of-the-normative-checklist) | 記載のとおり | 完了 |
| §0.7 | 貢献者向けガイダンス | 00～12の範囲、日付入りSDK表、上書きルール | [AGENTS.md](../AGENTS.md), [変更履歴](../changelog.md) | なし (説明文) | 完了 |
| §10 | コレクションの修正 | ベア `pytest` モジュール05ではモジュールのスイートのみを実行 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33件合格 | 合格 |

## ロードマップの完了定義

| フェーズ | 完了の定義 | ステータス |
| --- | --- | --- |
| 現在 | 学習者向け経路で、汎用的なハンドシェイクや最初の呼び出しに関する主張をしない | 達成：Inspectorとクライアントのレッスンを改訂。共有トランスクリプトが送信する `tools/list` 最初の |
| 現在 | キーがプリンシパル間で共有されるとキャッシュテストが失敗する | 達成： `test_caching.py` パーティション分割と呼び出し元切り替えのテスト |
| 現在 | CIで正確な上流バージョン、リビジョン、シナリオを指定。ネガティブフィクスチャでジョブを失敗させる | 達成： `conformance.yml` バージョン、リビジョン、要件セットを固定し、 `broken_server.py` 失敗する `sep-2575`. [GitHub Actionsの証跡](#observed-github-actions) 指定されたリビジョンで |
| 現在 | .NET パッチを評価済み | 達成：2.4.1 をレビューし、ピン留めを更新 |
| 次 | 独立した2つのストリームを記録 | 達成：3.19 wire recorder |
| 次 | クライアントの再起動後もタスクは存続する。オプトインしない場合、Tasks は使用されない | 達成： `test_tasks.py` |
| 次 | ヘッダー/本文の整合性と識別情報を検証済み | 達成：ゲートウェイのテスト |
| 次 | 本番環境の認証情報を必要とするテストはない | ローカル発行者、ループバックピア、固定データのみを使用 |
| 後回し | すべてのセルについて、根拠または UNVERIFIED の理由を記載した機能マトリックス | 達成： [機能マトリックス](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 後回し | 日付入りのリモート観測 | 公開 Learn エンドポイントについて達成： [UTC の日付入りフレームと再現手順](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 想定どおり未サポートの7月のプローブを、2025-06-18 のカタログと区別する。Foundry とインタラクティブホストは引き続き UNVERIFIED |
| 後回し | 公開後に Beta 拡張機能と2027年3月の目標を再確認する | ブリーフの要件に従い、タグ付きの安定版リビジョンが存在するまで延期 |

### 実装受け入れ状況の照合

Now フェーズのサーバースモークゲートは、§3 の推奨事項全体を網羅していたわけではない。
フォローアップでは、シナリオに対応した SDK クライアント、必須のクライアント
シナリオ32件すべて、独立したクライアント CI ジョブ、保存された実行結果を追加する。
[適合性に関する制限事項](../.github/conformance/README.md#read-the-results-with-care)
引き続き、完全なフィクスチャカバレッジと正規のバスケットサーバーを区別し、
未サポートの参考シナリオと必須の失敗ケースも区別する。

以前未解決だった実装項目を、それぞれのコミットと実行証拠に照らして照合した。
ユーザーの要望により、翻訳の追跡は対象外とした。
翻訳は自動生成されるため。

## 未決定事項とデフォルト

メンテナーはこれらのデフォルトを確認すること。

1. **必須の相互運用性ゲート:** Python と TypeScript。正規の
   適合性ターゲットは lesson 3.17 の Python サーバー。
2. **保証対象の拡張機能:** Apps (安定版) および Tasks (Beta)。それ以外はすべて
   任意項目。
3. **有料クラウドへのデプロイ:** 評価対象の成果ではなく、任意項目。
4. **すべてのセルを保証するものではない:** Java の拡張機能の制限、ホスト環境に関する2つの
   注意事項、Go モジュールの欠落は、機能マトリックスに記載されている。
5. **適合性のバージョン固定:** ブリーフで指定されていた v0.1.16 は、7月の
   要件セットより前のものです。ゲートでは `0.2.0-alpha.12` を `c37eec8` に固定します
   `--requirements 2026-07-28`。これを、7月の要件セットを
   含む最初の安定版に置き換えてください。

### メンテナー向け注記

- TypeScript、C# および Rust `Auto` は、 `initialize` stdio の後に
  `-32010`へフォールバックする。ラボではこのダウングレードを防止している。この防止策は実践上のものであり、
  仕様上の規則ではない。上流への課題はまだ報告されていない。
- 一部の lockfile では、社内 npm プロキシが `resolved` URL に現れる。
- Aspire と Foundry のサンプルは、依存関係を通じて古い MCP パッケージを引き続き取得する。
- `openai==3.61.0` (上流の Dependabot によるピン留め) はビルドマシンの
  ミラーになく、モジュール05の CI インストールをローカルで再現できなかった。
- markdownlint (のデフォルトルールでは、ベース) コミットと比べて新たなルール違反はない。例外は行の長さ
  MD013（既存のベースライン） (と、) にある MD034 の1件
  `08-BestPractices/tool-design/README.md`。そのメールアドレスをプレーンな形で意図的に残しているのは、
  `test_lesson_readme_lists_every_fixture_request` README に各フィクスチャ要求がそのまま
  含まれているかを確認するため。

## 未検証の項目

| 項目 | 理由 |
| --- | --- |
| Python 3.13.17 を使ったローカルの Windows 実行 | ローカルで利用できたのは 3.13.14 のみ。確認された Linux ワークフローは 3.13.17 に設定されている |
| 公開 npm および PyPI からの復元 | 復元には社内ミラーを使用 |
| クライアントゲートの参考シナリオ | 未実装の拡張機能に関する7つの/リリース後のケースは、7月の評価対象にはせず、未サポートとして保持する。必須シナリオは実行している |
| Inspector 2.17.0 | 対話型ブラウザーセッションが必要 |
| APIM ポリシー | 適用していない。有料ゲートウェイが必要になるため |
| ACA の2レプリカデプロイ | 任意の有料項目 |
| 実際の Entra または Okta、SAML、PKCE のブラウザーフロー | 設計上、ローカル発行者のみを使用 |
| C コンパイラーが必要な、ローカルの Windows Rust サンプル | ローカルマシンにコンパイラーがない。指定されたリビジョンのサンプル CI ジョブは Linux 上で成功した |
| モジュール10の AI Toolkit ホスト統合 | オフラインのサンプル CI ジョブは成功したが、実際の AI Toolkit ホストは試していない |
| Foundry のホストされたリビジョンとインタラクティブホストとの相互運用性 | 日付入りのリモート観測が対象とするのは、公開 Learn エンドポイントと Python SDK クライアントのみ。テナントのエンドポイント、実際の認証情報、Inspector、VS Code は使用していない |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 実際のピアから | テストスイートは SDK を直接使用する。これらのエラーを送信する固定ピアはないため、スタブトランスポートでカバーする |
| Tasks の仕様で `ext-tasks@cc9aaac` | Beta 拡張機能は変更される可能性がある |
| TypeScript または Rust の Tasks、Rust 3.18、Python 以外のサブスクリプション | ブリーフで必須とされる言語の対象外 |

## 翻訳に関するフォローアップ

ユーザーの要望により対象外。翻訳は自動生成される。
翻訳済みファイルや翻訳設定は変更していない。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->