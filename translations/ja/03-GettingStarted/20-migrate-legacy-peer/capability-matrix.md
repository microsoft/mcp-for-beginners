# 機能マトリックス：各言語で実証される内容

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このページでは、どのMCP `2026-07-28` の動作を各言語でこのコースがどのように実証するかを示します。各セルは次のいずれかです：
とその方法を示します。各セルは次のいずれかです：

- <strong>テスト済み</strong>: サンプルCIのテストで動作を検証し、適切な理由で失敗します。
  セルにはテスト名が記載されています。
- <strong>未対応と想定</strong>: 固定バージョンのSDKではこの機能を提供していません。これは
  既知の制限であり、失敗ではありません。
- <strong>未実装</strong>: この組み合わせのサンプルはコースにありません。セルにその
  理由を記載しています。
- <strong>未検証</strong>: サンプルまたはスニペットはありますが、このリポジトリのテストでは動作を
  実行していません。セルにその理由を記載しています。

Goは参照用の列にすぎません。コースにGoトラックはないため、Goのセルは
評価対象外です。 [GoとRubyの参考情報](cards/reference-go-ruby.md).

最終確認日：2026-12-05。以下の固定バージョンを対象としました： [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0、Nodeアダプター2.1.2を使用するTypeScript 2.4.0、C# 2.4.1、Java
2.2.0、Rust `rmcp` 3.12.1。「テスト済み」のセルはすべて、ローカルのサンプルCI実行で
2026-12-04と2026-12-05に合格しました。

> [!IMPORTANT]
> このマトリックスは、すべてのセルを保証するものではありません。Java 2.2.0の最新APIはTasksを
> サポートしておらず、ホスト型Foundryエンドポイントのうち2つはワイヤリビジョンを明示せず、
> コースにはGoモジュールがありません。このページの再基準化は、タグ付きの安定版
> MCPリビジョンのみを対象にしてください。

## コアプロトコル

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| 共通の9段階ワイヤトランスクリプト：検出、 `_meta`, `-32022`, `tools/list` 最初の最新リクエストとして、identityは任意 | テスト済み： [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) に対して `solution/python` | テスト済み： `npm test` 次を実行 `test_transcript.py` に対して `solution/typescript` | テスト済み： `test_transcript.py` に対して `solution/dotnet` | テスト済み： `test_transcript.py` に対して `solution/java` | テスト済み： `test_transcript.py` に対して `solution/rust` | 参照のみ |
| レプリカ間で呼び出し元にバインドされたステートレスハンドル (M1) | テスト済み： [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | 同じスクリプトを通じてテスト済み： `npm test` | 同じスクリプトを対象にテスト済み： `solution/dotnet` | テスト済み： `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | テスト済み： `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | 参照のみ |
| stdioでリクエストごとにバージョンを確認 (M2) | テスト済み： `17 test_protocol.py` | ラベル付きの回避策を使用してテスト済み：SDK 2.4.0は `serveStdio` 最初のリクエストのみを確認します。 [TypeScriptカード](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | テスト済み： `17 test_protocol.py` | テスト済み： `17 test_protocol.py` | テスト済み： `17 test_protocol.py` | 参照のみ |
| SDKクライアントがリビジョンを固定 (`ProtocolVersion`、null許容の構造化出力、注釈付きコンテンツ) | テスト済み： [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | テスト済み： [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | テスト済み： [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | 未検証：Javaカードには最新クライアントが記載されていますが、テストがあるのはサーバーとURLクライアントのみです | テスト済み： `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | 参照のみ |
| 旧ピアへのフォールバック、サイレントダウングレードの防止、未対応と失敗の区別 (レッスン3.20) | テスト済み： [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)日付付きのリモート証拠確認を含む25件のテスト | テスト済み： [`solution/typescript`](solution/typescript/README.md), 30 `node --test` 権限エラーがダウングレードを決して引き起こさないケースと、不正な `structuredContent` | テスト済み： [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`7件のチェック。SDKはstdioの `-32010` プローブエラー時にフォールバックするため、ラッパーでそれを拒否 | テスト済み： [`solution/java`](solution/java/README.md)SDK 2.2.0の最新APIに対するJUnitテスト19件。自動フォールバックはなく、ダウングレードは明示的なオプトインであり、厳格なクライアントは明確にエラーを返します | テスト済み： [`solution/rust`](solution/rust/README.md), 13 `cargo test` ケース； `Discover` 拒否 `-32010`, `Auto` フォールバック | 参照のみ |
| 上流の適合性、 `0.2.0-alpha.12` に対して `c37eec8` | 両方の役割について必須のSDKクライアントシナリオ32件とネガティブコントロールをテスト済み： [`conformance.yml`](../../../../.github/workflows/conformance.yml)。参照フィクスチャは37件に合格/基準値なしで必須サーバーシナリオ37件に合格。ただし、29件のチェックが「 `not implemented in lesson scope`. [クライアントハーネスのモック1つは明示的にレガシー](../../.github/conformance/README.md#sdk-client-and-negative-client) | 未実装：設計上、正規の言語は1つ | 未実装：設計上、正規の言語は1つ | 未実装：設計上、正規の言語は1つ | 未実装：設計上、正規の言語は1つ | 参照のみ |

## インタラクションパターン

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`、新しいリクエストID、不透明なバインド済み状態 (M7) | テスト済み： [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | テスト済み： `npm test` 次を実行 `18 test_protocol.py` | テスト済み： `18 test_protocol.py` に対して `solution/dotnet` | 未実装：Java 3.18のサンプルはURLモードのクライアントのみ | 未実装：Rust 3.18のサンプルはありません。 [Rustカード](cards/rust.md) にはMRTR対応のレスポンスタイプが記載されています | 参照のみ |
| 不明 `resultType` は拒否。欠落は以前のピアに限り完了を意味する (M8) | テスト済み： [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 未実装 | 未実装 | テスト済み： [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) 1つを書き換える `resultType` | 未実装 | 参照のみ |
| URLモードのエリシテーション：宛先の厳密な一致、同意、事前取得なし、結果確認の再試行 (m11) | テスト済み： [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 未実装 | 未実装 | テスト済み (クライアント間の同等性): `UrlClientTest` および `parity_check.py` | 未実装 | 参照のみ |
| `subscriptions/listen`：確認応答、フィルター、再リスン、再生なし；呼び出しストリーム上の進捗 (M4、M9) | テスト済み： [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 未実装：ブリーフではTSまたはPythonを指定 | 未実装 | 未実装 | 未実装 | 参照のみ |
| 認可コンテキスト間のプライベートキャッシュ； `listChanged` 一度だけ無効化 (m5) | テスト済み： [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | テスト済み： [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 未実装 | 未実装 | 未実装 | 参照のみ |

## 拡張機能

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (安定版) テキストへのフォールバック付き | 未実装 | テスト済み： [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | 未実装 | 未実装 | 未実装 | 参照のみ |
| Tasks (ベータ)：オプトイン、ポーリング、 `tasks/update`、キャンセル、呼び出し元のバインド、再起動 (M6) | テスト済み： [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | 未実装 | テスト済み： [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) を使用 `ModelContextProtocol.Extensions.Tasks` | 未対応と想定：Java SDK 2.2.0の最新APIはTasksをサポートしていません | 未実装 | 参照のみ |
| 拡張機能あり・なしでの拡張機能ネゴシエーション (m1) | テスト済み： `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | 未実装 | テスト済み： `SelfTest.cs` | 未対応と想定：Javaの拡張機能を検証するものはありません | 未実装 | 参照のみ |
| Events (ベータ) 任意 | テスト済み： `test_events.py` | 未実装 | 未実装 | 未実装 | 未実装 | 参照のみ |
| エンタープライズ管理の認可とクライアント認証情報 (安定版) | テスト済み： [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | テスト済み： [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts)、コア契約のみ | 未実装 | 未実装 | 未実装 | 参照のみ |

## トランスポート、ゲートウェイ、認可

| 動作 | Python | TypeScript | C# | Java | Rust | Go (参照) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` 本文と一致； `400` を使用 `-32020` (m4) | テスト済み： [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | テスト済み： [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 未実装 | 未実装 | 未実装 | 参照のみ |
| 投影されたヘッダーでは認可しない；スコープ拒否とステップアップ | テスト済み： `test_gateway.py` | テスト済み： `gateway.test.ts` | 未実装 | 未実装 | 未実装 | 参照のみ |
| ホップを通じたW3Cトレースコンテキスト (m2) | テスト済み： `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | テスト済み： `gateway.test.ts` | 未実装 | 未実装 | 未実装 | 参照のみ |
| RFC 9207 `iss` トークンリクエスト前の確認 (m7) | テスト済み： `test_gateway.py` ステップアップのテスト； `test_enterprise_auth.py` | テスト済み： [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | 未実装 | 未実装 | 未実装 | 参照のみ |
| まずCIMD、互換性フォールバックとしてDCR (D4、m8) | テスト済み： `test_enterprise_auth.py` 登録テスト | テスト済み： [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | 未実装 | 未実装 | 未実装 | 参照のみ |

## リモートでの観察

において、 **2026-12-05 01:47 UTC**, Pythonが `mcp==2.3.0` 公開Microsoft Learn
エンドポイントを観察しました。 [日付付きのキャプチャと再現手順は](remote-observations/README.md)
最新プローブの失敗と、明示的に選択されたレガシー接続を区別します。

| リモート動作 | 証拠とステータス |
| --- | --- |
| 7月 `server/discover` | 未対応を観察：HTTP 200の応答に `-32601`が含まれていました。厳格なクライアントはダウングレードを拒否しました。7月時点でのサポートは確認されていません。 |
| レガシー初期化とカタログ一覧取得 | 観察結果：別の接続でネゴシエーションされ、 **2025-06-18** 公開ツール3つが一覧表示されました。ツールは呼び出されていません。 |
| 認可、サブスクリプション、拡張機能、ツール実行 | 未検証：メタデータのみ。公開された機能は実際に試されていません。 |
| Foundry Toolboxのホスト型エンドポイント | 未検証：プロジェクトのエンドポイントも認証情報も使用していません。 [3.16](../16-foundry-toolbox/README.md) と [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) には引き続き注意事項があります。CIではクライアントがローカルのフィクスチャを使用します。 |
| Inspector、VS Code、その他の対話型ホスト | この観察では未検証：これらのホストではなく、Python SDKクライアントを使用しています。 |

ローカルの `RemoteObservationTests` は、接続せずにこれらのキャプチャを確認します
Microsoft Learnも含め、否定的な主張は7月の
対応を証明するものではありません。ホストされたエンドポイントは、SDKやこれらの
スナップショットとは独立して変更される可能性があります。観察結果をプロトコルの保証として扱わないでください。

## このページの更新方法

1. サンプルCIで実行されるテスト、または明記された
   UNVERIFIEDの理由がある場合にのみ、セルを追加または変更してください。
2. 確認した日付とSDKのバージョン固定を記録してください。
3. SDKに、これまで <strong>未対応と予想されていた</strong>, 機能が追加された場合は、
   テストに合格した後にのみセルを変更してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->