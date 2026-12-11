# Python で November ピアを移行する

> このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

固定された旧版と新版の MCP ピアをプローブし、許可した場合に限って 2025-11-25 にフォールバックし、
ワイヤ上でどのリビジョンが実行されたかを証明します。まず
[レッスンの概要](../../README.md) をお読みください。

## 前提条件とセットアップ

Python 3.13.17 を使用してください。このディレクトリで:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux では、次のコマンドで有効化し、 `source .venv/bin/activate` を代わりに使います。唯一の
固定バージョンは MCP SDK 2.3.0 です。テストでは `jsonschema`も使いますが、これは SDK がすでに
依存関係として使用しています。pytest で実行するには、 `"pytest>=9.2.0,<10"` もインストールしてください。

## このフォルダーの内容

| ファイル | 役割 |
| --- | --- |
| `modern_peer.py` | 移行後のサーバー。 `MCPServer` SDK 2.3.0 から 2026-07-28 を提供し、引き続き `initialize` ハンドシェイクを受け付けます。 |
| `legacy_peer.py` | 固定された 2025-11-25 サーバー。 `--discover-error` 応答方法を選ぶ `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`か、 `silent`. |
| `broken_peer.py` | 応答を一切返さないピア (`--mode silent`) または非 JSON を書き込むピア (`--mode garbage`). |
| `auth_error_peer.py` | 厳格な 2026-07-28 ピア。 `WEATHER_TOKEN=let-me-in` が設定されていない場合は、呼び出しを -32010 で拒否します。 `--guard-discover` プローブも拒否します。 |
| `http_peer.py` | プローブに 401、403、または空の 400 で応答するローカルの Streamable HTTP ピア。テスト専用です。 |
| `frozen_wire.py` | 固定ピア用の標準ライブラリによる JSON-RPC ヘルパー。SDK をインポートしないため、アップグレードによって送信バイト列が変わることはありません。 |
| `probe_client.py` | クライアント: 記録用トランスポート、フォールバックポリシー、および `prove_revision`. |
| `observe_learn.py` | 任意で明示的に行う `--live` 公開 Learn エンドポイントの観測。ディスカバリー、または独立して選択したレガシーカタログの一覧表示のみで、ツール呼び出しは行いません。 |
| `traces/*.jsonl` | コミット済みの前後比較トレースとフォールバックトレース。 |
| `test_migration.py` | 日付付きのリモート証拠の解釈を含む、オフラインテスト 25 件。 |

## 実行

各ピアを試してください。デフォルトのプローブタイムアウトは 10 秒です。起動したばかりの
`MCPServer` 起動には数秒かかることがあります。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

期待される出力は、次の順です:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

2 番目と 4 番目のコマンドは終了コード 1 で終了します。 `--trace my-run.jsonl` 任意のコマンドに
を追加すると、JSON Lines トレースが保持されます。

コミット済みのトレースを書き換えるには、 `python -W error probe_client.py --record-traces`.
出力はバイト単位で安定しているため、 `git diff traces` SDK または
ピアがワイヤ上の内容を変更しない限り、空のままです。

任意の [リモート観測](../../remote-observations/README.md) では、
固定ピアと日付付きの公開エンドポイントを比較します。ネットワークコマンドには
`--live`が必要です。以下のテストはいずれもこのサービスに接続しません。

## 検証

```powershell
python -W error -m unittest -v test_migration
```

または、pytest をインストールした状態で、 `python -m pytest -q`を実行してください。想定される結果は
`Ran 25 tests` と `OK`です。
テストスイートの所要時間は約 20～60 秒で、その大半はピアプロセスの起動にかかります。各ピアは
ローカルで実行されるため、ネットワークは不要です。応答しないピアを待つテストでは、テストから渡される
0.5 秒のタイムアウトを使い、スリープは一切行いません。

| テスト | 検証内容 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) 2026-07-28 が選択され、ツール使用前の唯一のリクエストが `DiscoverResult` であること。 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 認識された `-32022` に対し、 `data.supported` 共通バージョンで一度だけ再試行し、 `initialize`を一切送信しないこと。SDK ピアと厳格なピアで実行します。 |
| `test_no_mutual_version_never_falls_back` | (b) 共通バージョンがない場合、 `-32022` が発生し、 `NoMutualVersionError`へのフォールバックは行われないこと。 |
| `test_other_modern_errors_never_fall_back` | `-32020` と `-32021` によってピアが新しいことを確認できるため、フォールバックは決して発生しません。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601、-32602、-32000、および「discover ではない」という結果はいずれもフォールバックするため、フォールバックの条件は単一のエラーコードに限定されません。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 指定されたタイムアウト内に応答がなければ、許可されている場合はフォールバックし、そうでなければ拒否します。 |
| `test_dead_peer_fails_within_the_bound` | プローブにも `initialize` にも応答しないピアは、制限時間内に失敗し、トレースは証明済みになりません。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 気付かれないダウングレードは失敗します。2026-07-28 を必須とするクライアントは `DowngradeRefusedError`を発生させ、 `require_modern` は `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` プローブを送信しません。旧ピアは `tools/call`を実行し、SDK はその応答を拒否し、トレースガードがこれを検出します。 |
| `test_permission_error_on_the_probe_never_falls_back` | プローブ時の -32010 権限エラーによって `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | が起きることはありません。現行方式で呼び出しが拒否された場合は失敗であり、ダウングレードの理由にはなりません。トークンを指定すれば、同じ呼び出しが成功します。 |
| `test_http_401_and_403_never_trigger_downgrade` | プローブ時の HTTP 401 と 403 は `PermissionDeniedError` を発生させます。レガシーが許可されていても同様です。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空の HTTP 400 はレガシーの証拠となるため、許可されている場合に限ってフォールバックします。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | このラボのポリシーがより厳格である理由を説明します。SDK 2.3.0 は `mode="auto"` 401 だけでダウングレードします。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 広告された `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | に照らして検証します。否定ケース: スキーマに適合しないコンテンツは、どちらの方式でも拒否されます。 |
| `test_unsupported_feature_is_reported_not_failed` | 機能またはツールが見つからない場合は `unsupported` として報告され、何も送信されません。 |
| `test_committed_traces_prove_old_and_new` | コミット済みのトレースは、2025-11-25 が (前), 2026-07-28 (後)であり、意図的なフォールバックが行われたことを証明します。 |
| `test_fresh_captures_match_the_committed_traces` | 新たに取得したトレースがコミット済みのトレースと一致するため、ワイヤ上の気付かれない変更は CI で失敗します。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ツールを登録するときに `float` パラメーターを指定すると `InvalidSignature` が発生します。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 現行方式での観測に失敗しても、レガシーのハンドシェイクが気付かれないまま始まることはありません。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 別途レガシーをオプトインすると、ネゴシエートされたリビジョンを記録し、ツールを実行せずにカタログページを一覧表示します。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 と 403 はエラーのままであり、互換性の観測成功とは見なされません。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | を省略すると、 `--live` ネットワーク接続や出力ファイルの作成が行われる前に失敗します。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 日付付きの Learn キャプチャは、7 月のワイヤ証拠ゲートを通過できません。 |

このフォルダーのコンパイルを確認するには、 `python -m compileall -q .`.

に戻る [レッスンの概要](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->