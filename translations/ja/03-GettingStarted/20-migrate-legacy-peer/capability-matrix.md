# 各言語で証明される内容の機能マトリックス

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このページでは、各言語でこのコースがどの MCP `2026-07-28` 動作をどのように証明するかを示します。各セルは次のいずれかです。
動作をどのように証明するかを示します。各セルは次のいずれかです。

- <strong>テスト済み</strong>: サンプル CI のテストでその動作を実行し、
  正しい理由で失敗します。セルにはテスト名を記載します。
- <strong>未対応と想定</strong>: 固定された SDK にその機能がありません。これは
  既知の制限であり、失敗ではありません。
- <strong>未実装</strong>: この組み合わせに対するサンプルはコースにありません。セルには
  その理由を記載します。
- <strong>未検証</strong>: サンプルまたはスニペットはありますが、このリポジトリのテストでは
  その動作を実行しません。セルには理由を記載します。

Go は参照用の列のみです。コースには Go のトラックがないため、Go のセルは評価
されていません。 [Go と Ruby の参照用注記](cards/reference-go-ruby.md).

最終確認日: 2026-12-05。以下の固定バージョンを基準に確認: [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0、Node アダプター 2.1.2 を使用する TypeScript 2.4.0、C# 2.4.1、Java
2.2.0、Rust `rmcp` 3.12.1。「テスト済み」のセルはすべて、ローカルのサンプル CI
実行で 2026-12-04 と 2026-12-05 に合格しました。

> [!IMPORTANT]
> このマトリックスは、すべてのセルを保証するものではありません。Java 2.2.0 のモダン API は Tasks
> に対応しておらず、ホスト型 Foundry エンドポイント 2 つはワイヤー上のリビジョンを証明しておらず、
> コースには Go モジュールがありません。このページの再基準化は、タグ付きの安定版
> MCP リビジョンに対してのみ行ってください。

## コアプロトコル

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| 共通の 9 ステップのワイヤートランスクリプト: 検出、 `_meta`, `-32022`, `tools/list` 最初のモダンリクエストとして、identity は任意 | テスト済み: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) に対して `solution/python` | テスト済み: `npm test` 実行 `test_transcript.py` に対して `solution/typescript` | テスト済み: `test_transcript.py` に対して `solution/dotnet` | テスト済み: `test_transcript.py` に対して `solution/java` | テスト済み: `test_transcript.py` に対して `solution/rust` | 参照のみ |
| レプリカ間で呼び出し元にバインドされるステートレスハンドル (M1) | テスト済み: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | 同じスクリプトを通じてテスト済み: `npm test` | 同じスクリプトを使ってテスト済み: `solution/dotnet` | テスト済み: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | テスト済み: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | 参照のみ |
| stdio でのリクエストごとのバージョン確認 (M2) | テスト済み: `17 test_protocol.py` | ラベル付きの回避策を使用してテスト済み: SDK 2.4.0 は `serveStdio` 最初のリクエストのみを確認します。 [TypeScript カードを参照](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | テスト済み: `17 test_protocol.py` | テスト済み: `17 test_protocol.py` | テスト済み: `17 test_protocol.py` | 参照のみ |
| SDK クライアントがリビジョンを固定 (`ProtocolVersion`。null 許容の構造化出力、注釈付きコンテンツ) | テスト済み: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | テスト済み: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | テスト済み: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | 未検証: Java カードにはモダンクライアントが示されていますが、テストがあるのはサーバーと URL クライアントのみです | テスト済み: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | 参照のみ |
| 旧式ピアへのフォールバック、サイレントダウングレード防止、未対応と失敗の区別 (レッスン 3.20) | テスト済み: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)リモート証拠の日付確認を含む 25 件のテスト | テスト済み: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` ケース。ダウングレードされない権限エラーと、不正な `structuredContent` | テスト済み: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`7 件の確認。SDK は stdio の `-32010` プローブエラー時にフォールバックするため、ラッパーはこれを拒否 | テスト済み: [`solution/java`](solution/java/README.md)SDK 2.2.0 のモダン API に対する JUnit テスト 19 件。自動フォールバックはないため、ダウングレードは明示的なオプトインであり、厳格なクライアントは明確に失敗します | テスト済み: [`solution/rust`](solution/rust/README.md), 13 `cargo test` ケース。 `Discover` 拒否 `-32010`, `Auto` フォールバック | 参照のみ |
| 上流との適合性、 `0.2.0-alpha.12` における `c37eec8` | 両方のロールに対する必須の SDK クライアントシナリオ 32 件とネガティブコントロールをテスト済み。 [`conformance.yml`](../../../../.github/workflows/conformance.yml)。参照用フィクスチャは 37 件を通過/基準なしで必須のサーバーシナリオ 37 件。これは、29 件の確認が「ラベル付き」とされている標準のバスケットサーバーを認定するものではありません `not implemented in lesson scope`. [1 つのクライアントハーネスのモックは、明示的に旧式です](../../.github/conformance/README.md#sdk-client-and-negative-client) | 未実装: 設計上、標準言語は 1 つのみ | 未実装: 設計上、標準言語は 1 つのみ | 未実装: 設計上、標準言語は 1 つのみ | 未実装: 設計上、標準言語は 1 つのみ | 参照のみ |

## インタラクションパターン

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`、新しいリクエスト ID、不透明なバインド済み状態 (M7) | テスト済み: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | テスト済み: `npm test` 実行 `18 test_protocol.py` | テスト済み: `18 test_protocol.py` に対して `solution/dotnet` | 未実装: Java 3.18 のサンプルは URL モードのクライアントのみ | 未実装: Rust 3.18 のサンプルはありません。 [Rust カードには](cards/rust.md) MRTR 対応のレスポンス型が記載されています | 参照のみ |
| 不明 `resultType` 拒否。存在しない場合に完了とみなすのは、以前のピアのみ (M8) | テスト済み: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 未実装 | 未実装 | テスト済み: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) 1 つを書き換え `resultType` | 未実装 | 参照のみ |
| URL モードの elicitation: 宛先の厳密な指定、同意、先読みなし、結果を得るための再試行 (m11) | テスト済み: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 未実装 | 未実装 | テスト済み (クライアント間の同等性): `UrlClientTest` および `parity_check.py` | 未実装 | 参照のみ |
| `subscriptions/listen`: ack、フィルター、再リッスン、再生なし。呼び出しストリーム上で進捗を通知 (M4、M9) | テスト済み: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 未実装: ブリーフでは TS または Python を指定 | 未実装 | 未実装 | 未実装 | 参照のみ |
| 認可コンテキストをまたぐプライベートキャッシュ。 `listChanged` 無効化は 1 回 (m5) | テスト済み: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | テスト済み: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 未実装 | 未実装 | 未実装 | 参照のみ |

## 拡張機能

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (安定版) テキストフォールバックあり | 未実装 | テスト済み: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | 未実装 | 未実装 | 未実装 | 参照のみ |
| Tasks (ベータ): オプトイン、ポーリング、 `tasks/update`、キャンセル、呼び出し元のバインド、再起動 (M6) | テスト済み: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | 未実装 | テスト済み: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) を使用 `ModelContextProtocol.Extensions.Tasks` | 未対応と想定: Java SDK 2.2.0 のモダン API は Tasks に対応していません | 未実装 | 参照のみ |
| 拡張機能あり／なしでの拡張機能ネゴシエーション (m1) | テスト済み: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | 未実装 | テスト済み: `SelfTest.cs` | 未対応と想定: Java の拡張機能を検証するものがありません | 未実装 | 参照のみ |
| イベント (ベータ) 任意選択 | テスト済み: `test_events.py` | 未実装 | 未実装 | 未実装 | 未実装 | 参照のみ |
| Enterprise-Managed Authorization とクライアント認証情報 (安定版) | テスト済み: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | テスト済み: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts)。コア契約のみ | 未実装 | 未実装 | 未実装 | 参照のみ |

## トランスポート、ゲートウェイ、認可

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` 本文と一致すること。 `400` を使用 `-32020` (m4) | テスト済み: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | テスト済み: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 未実装 | 未実装 | 未実装 | 参照のみ |
| 投影されたヘッダーでは認可されないこと。スコープ拒否とステップアップ | テスト済み: `test_gateway.py` | テスト済み: `gateway.test.ts` | 未実装 | 未実装 | 未実装 | 参照のみ |
| ホップをまたぐ W3C トレースコンテキスト (m2) | テスト済み: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | テスト済み: `gateway.test.ts` | 未実装 | 未実装 | 未実装 | 参照のみ |
| RFC 9207 `iss` トークンリクエスト前の確認 (m7) | テスト済み: `test_gateway.py` ステップアップのテスト。 `test_enterprise_auth.py` | テスト済み: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | 未実装 | 未実装 | 未実装 | 参照のみ |
| まず CIMD を使用し、互換性のため DCR にフォールバック (D4、m8) | テスト済み: `test_enterprise_auth.py` 登録テスト | テスト済み: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | 未実装 | 未実装 | 未実装 | 参照のみ |

## リモートでの観測

2026-12-05 **01:47 UTC 時点で**, Python が `mcp==2.3.0` 公開されている Microsoft の
Learn エンドポイントを観測しました。 [日付入りのキャプチャと再現手順では、](remote-observations/README.md)
モダンプローブの失敗と、明示的に選択された旧式接続を区別しています。

| リモートの動作 | 証拠とステータス |
| --- | --- |
| 7 月 `server/discover` | 未対応と観測: HTTP 200 が `-32601`を返しました。厳格なクライアントはダウングレードを拒否しました。7 月時点での対応は確認されていません。 |
| 旧式の初期化とカタログ一覧取得 | 観測済み: 別の接続でネゴシエーションが行われ、 **2025-06-18** 3 つの公開ツールが一覧表示されました。ツールは呼び出されていません。 |
| 認可、サブスクリプション、拡張機能、ツールの実行 | 未検証: メタデータのみ。通知された機能は実行して確認していません。 |
| Foundry Toolbox のホスト型エンドポイント | 未検証: プロジェクトのエンドポイントや認証情報は使用していません。 [3.16](../16-foundry-toolbox/README.md) および [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) には引き続き注意点があります。これらのクライアントは CI でローカルのフィクスチャを使用しています。 |
| Inspector、VS Code、その他の対話型ホスト | この観測では未検証: これらのホストではなく、Python SDK クライアントを使用しています。 |

ローカルの `RemoteObservationTests` では、接続せずにこれらのキャプチャを確認します
Microsoft Learn（7月の
サポートを証明するものではないという否定的な主張を含む）。ホストされたエンドポイントは、SDKやこれらのスナップショットとは独立して変更される可能性があります。観察結果をプロトコルの保証に格上げしないでください。
Microsoft Learn（7月の

## このページの更新方法

1. サンプルCIで実行されるテストがある場合、または明記された
   UNVERIFIEDの理由がある場合に限り、セルを追加または変更してください。
2. 確認した日付とSDKの固定バージョンを記録してください。
3. SDKに、以前は <strong>サポート対象外と想定されていた</strong>, セルを変更してください
   ただし、テストに合格した後に限ります。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->