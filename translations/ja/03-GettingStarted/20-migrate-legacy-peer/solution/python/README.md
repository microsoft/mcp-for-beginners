# Pythonで11月版ピアを移行する

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

凍結された旧版と新版のMCPピアを調査し、許可した場合に限って2025-11-25にフォールバックし、
それを許可した場合に限って2025-11-25にフォールバックし、ワイヤ上の情報から実行されたリビジョンを証明します。まず
[レッスン概要](../../README.md) を先にお読みください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリでは、

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSでは/Linuxでは、次のコマンドで有効化します `source .venv/bin/activate` 代わりに使用します。唯一の
固定バージョンはMCP SDK 2.3.0です。テストではさらに `jsonschema`も使用します。これはSDKがすでに
に依存しています。pytestで実行するには、こちらもインストールしてください `"pytest>=9.2.0,<10"` もインストールしてください。

## このフォルダーの内容

| ファイル | 役割 |
| --- | --- |
| `modern_peer.py` | 移行後のサーバー。 `MCPServer` SDK 2.3.0のものは2026-07-28を提供し、引き続き `initialize` ハンドシェイクを受け入れます。 |
| `legacy_peer.py` | 凍結された2025-11-25サーバー。 `--discover-error` 応答方法を選択します `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`、または `silent`. |
| `broken_peer.py` | 応答もせず (`--mode silent`) 非JSONを書き込むこともないピア (`--mode garbage`). |
| `auth_error_peer.py` | 厳格な2026-07-28ピア。 `WEATHER_TOKEN=let-me-in` が設定されていない限り、呼び出しを-32010で拒否します。 `--guard-discover` プローブも拒否します。 |
| `http_peer.py` | プローブに401、403、または空の400で応答するローカルのStreamable HTTPピア。テスト専用です。 |
| `frozen_wire.py` | 凍結されたピア用の標準ライブラリによるJSON-RPCヘルパー。SDKをインポートしないため、アップグレードしても送信バイト列は変わりません。 |
| `probe_client.py` | クライアント：記録用トランスポート、フォールバックポリシー、および `prove_revision`. |
| `observe_learn.py` | 任意で明示的に行う `--live` 公開Learnエンドポイントの観測：ディスカバリー、または独立して選択されたレガシーカタログの一覧表示。ツール呼び出しは行いません。 |
| `traces/*.jsonl` | コミット済みの変更前、変更後、フォールバックのトレース。 |
| `test_migration.py` | 日付付きリモート証拠の解釈を含む、オフラインテスト25件。 |

## 実行

各ピアを試します。デフォルトのプローブタイムアウトは10秒です。起動したばかりの
`MCPServer` は起動に数秒かかることがあります。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

期待される出力は次の順です。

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

2番目と4番目のコマンドは終了コード1で終了します。追加してください `--trace my-run.jsonl` に
任意のコマンドを付けると、そのJSON Linesトレースを保持できます。

コミット済みのトレースを書き換えるには、次を実行します `python -W error probe_client.py --record-traces`.
出力はバイト単位で安定しているため、 `git diff traces` SDKまたは
ピアがワイヤ上の内容を変更しない限り、空のままです。

任意の [リモート観測](../../remote-observations/README.md) では、
凍結されたピアと日付付きの公開エンドポイントを比較します。ネットワークを使うコマンドには
`--live`が必要です。以下のテストはどれもこのサービスに接続しません。

## 検証

```powershell
python -W error -m unittest -v test_migration
```

または、pytestをインストール済みなら、 `python -m pytest -q`。期待される結果は
`Ran 25 tests` と `OK`です。
テストスイートの所要時間は約20～60秒で、その大半はピアプロセスの起動時間です。各ピアは
ローカルで動作するため、ネットワークは不要です。無応答ピアを待つテストでは、テストから渡される
0.5秒のタイムアウトを使用し、sleepは一切行いません。

| テスト | 検証内容 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) 次のことを検証します。 `DiscoverResult` 2026-07-28が選択され、ツール使用前の唯一のリクエストが `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 認識された `-32022` の場合、 `data.supported` 共通バージョンで一度だけ再試行し、決して送信しません `initialize`。SDKピアと厳格なピアの両方で実行されます。 |
| `test_no_mutual_version_never_falls_back` | (b) 次のことを検証します。 `-32022` 共通バージョンがない場合は `NoMutualVersionError`が発生し、フォールバックは行われません。 |
| `test_other_modern_errors_never_fall_back` | `-32020` および `-32021` はピアが新しいことを示すため、フォールバックは発生しません。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601、-32602、-32000、およびディスカバリー結果以外の応答はすべてフォールバックするため、フォールバックの条件は特定のエラーコードに限定されません。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 注入されたタイムアウトまで応答がない場合、許可されていればフォールバックし、そうでなければ拒否されます。 |
| `test_dead_peer_fails_within_the_bound` | プローブにも `initialize` 応答しないピアは制限時間内に失敗し、トレースは証明済みになりません。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | サイレントなダウングレードは失敗します。2026-07-28を必須とするクライアントは `DowngradeRefusedError`を発生させ、 `require_modern` を発生させます `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` プローブを送信しません。旧ピアは `tools/call`を実行し、SDKはその後応答を拒否し、トレースガードがそれを検出します。 |
| `test_permission_error_on_the_probe_never_falls_back` | プローブに対する-32010権限エラーでは、 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 拒否された呼び出しは新しいバージョンでの失敗であり、ダウングレードの理由にはなりません。トークンを指定すれば、同じ呼び出しが成功します。 |
| `test_http_401_and_403_never_trigger_downgrade` | プローブに対するHTTP 401および403は `PermissionDeniedError` を発生させ、レガシーが許可されていてもフォールバックしません。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空のHTTP 400はレガシーの証拠となるため、許可されている場合に限りフォールバックします。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ラボのポリシーがより厳格である理由を説明します。SDK 2.3.0は `mode="auto"` 単独の401でダウングレードします。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 通知された内容に照らして検証します `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 否定的なケースです。スキーマに適合しない内容は、どちらの時代でも拒否されます。 |
| `test_unsupported_feature_is_reported_not_failed` | 能力またはツールが見つからない場合は `unsupported` として報告され、何も送信されません。 |
| `test_committed_traces_prove_old_and_new` | コミット済みのトレースは2025-11-25 (以前), 2026-07-28 (以後)と、意図的なフォールバックを証明します。 |
| `test_fresh_captures_match_the_committed_traces` | 新たに取得したトレースがコミット済みのトレースと一致するため、ワイヤ上の変更がひそかに起きてもCIで失敗します。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` の `float` パラメーターは、ツール登録時に `InvalidSignature` を発生させます。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 新しいバージョンでの観測に失敗しても、レガシーのハンドシェイクがひそかに始まることはありません。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 別途レガシーを明示的に有効にすると、ネゴシエートされたリビジョンを記録し、ツールを実行せずにカタログページを一覧表示します。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401および403は成功した互換性観測として扱われず、引き続きエラーになります。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | を省略すると `--live` ネットワーク接続や出力ファイルの作成が始まる前に失敗します。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 日付付きLearnキャプチャは、7月のワイヤ証拠ゲートを通過できません。 |

このフォルダーのコンパイルを確認するには、次を実行します `python -m compileall -q .`.

に戻る [レッスン概要](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->