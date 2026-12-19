# 在 Python 中迁移一个 November 对端

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探测冻结的旧版和新版 MCP 对端，仅在你允许时回退到 2025-11-25
，并通过线上数据证明实际运行的是哪个修订版。请先阅读
[课程概览](../../README.md) 。

## 先决条件和设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用以下命令激活 `source .venv/bin/activate` 。唯一的
固定版本是 MCP SDK 2.3.0。测试还使用 `jsonschema`，SDK 已经
依赖此项。要使用 pytest 运行测试，还需安装 `"pytest>=9.2.0,<10"` 。

## 此文件夹的内容

| 文件 | 作用 |
| --- | --- |
| `modern_peer.py` | 迁移后的服务器。 `MCPServer` 来自 SDK 2.3.0，提供 2026-07-28，同时仍接受 `initialize` 握手。 |
| `legacy_peer.py` | 冻结的 2025-11-25 服务器。 `--discover-error` 会选择如何响应 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`，或 `silent`. |
| `broken_peer.py` | 一个从不响应 (`--mode silent`) 或写入非 JSON 内容的对端 (`--mode garbage`). |
| `auth_error_peer.py` | 一个严格的 2026-07-28 对端，除非设置了 `WEATHER_TOKEN=let-me-in` ，否则会以 -32010 拒绝调用。 `--guard-discover` 也会拒绝探测。 |
| `http_peer.py` | 本地 Streamable HTTP 对端，对探测响应 401、403 或空的 400。仅用于测试。 |
| `frozen_wire.py` | 用于冻结对端的标准库 JSON-RPC 辅助程序。它们不导入 SDK，因此升级不会改变它们发出的字节。 |
| `probe_client.py` | 客户端：记录传输、回退策略和 `prove_revision`. |
| `observe_learn.py` | 可选的显式 `--live` 对公开 Learn 端点的观察：发现服务，或独立选择旧版目录列表；绝不调用工具。 |
| `traces/*.jsonl` | 已提交的回退前、回退后和回退跟踪记录。 |
| `test_migration.py` | 25 个离线测试，包括对带日期的远程证据的解读。 |

## 运行

依次尝试各个对端。默认探测超时为 10 秒，因为冷启动的
`MCPServer` 可能需要几秒钟。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

预期输出，按顺序如下：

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

第二条和第四条命令以代码 1 退出。添加 `--trace my-run.jsonl` 到
任意命令后，可保留其 JSON Lines 跟踪记录。

要重写已提交的跟踪记录，请运行 `python -W error probe_client.py --record-traces`.
输出的字节保持稳定，因此除非 SDK 或某个 `git diff traces` 对端改变线上传输内容，否则
会保持为空。

可选的 [远程观察](../../remote-observations/README.md) 将
冻结的对端与带日期的公开端点进行对比。其网络命令需要
`--live`；以下测试都不会联系该服务。

## 验证

```powershell
python -W error -m unittest -v test_migration
```

或者，安装 pytest 后， `python -m pytest -q`。预期结果为
`Ran 25 tests` 和 `OK`。整个
测试套件耗时约 20–60 秒，主要用于启动对端进程。每个对端
都在本地运行，因此无需网络。等待无响应对端的测试使用
0.5 秒超时，该超时由测试传入，不会执行任何休眠操作。

| 测试 | 验证内容 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) 一个 `DiscoverResult` 会选择 2026-07-28，而工具使用前唯一的请求是 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 收到可识别的 `-32022` 后， `data.supported` 会在双方兼容的版本上重试一次，并且绝不会发送 `initialize`。此测试会对 SDK 对端和严格对端运行。 |
| `test_no_mutual_version_never_falls_back` | (b) 如果 `-32022` 没有双方兼容的版本，则会引发 `NoMutualVersionError`，而不是回退。 |
| `test_other_modern_errors_never_fall_back` | `-32020` 和 `-32021` 可证明对端是新版，因此不会触发回退。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601、-32602、-32000 以及非发现结果都会触发回退，因此回退并非只针对某个错误代码。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 在注入的超时时间内没有收到回复时，如果允许回退，就会回退；否则会拒绝。 |
| `test_dead_peer_fails_within_the_bound` | 既不响应探测，也不响应 `initialize` 的对端会在限定时间内失败，且跟踪记录无法证明版本。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 静默降级会失败：要求使用 2026-07-28 的客户端会引发 `DowngradeRefusedError`，而 `require_modern` 会引发 `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 不会发送探测。旧版对端会运行 `tools/call`，随后 SDK 会拒绝该回复，跟踪记录保护机制也会发出标记。 |
| `test_permission_error_on_the_probe_never_falls_back` | 探测时出现 -32010 权限错误绝不会触发 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 拒绝调用意味着新版环境中的失败，而不是降级的理由。使用令牌时，同一个调用会成功。 |
| `test_http_401_and_403_never_trigger_downgrade` | 探测时出现 HTTP 401 和 403 会引发 `PermissionDeniedError` 即使允许使用旧版也是如此。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空的 HTTP 400 属于旧版证据，因此只有在允许时才会回退。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 说明了为何实验室的策略更严格：SDK 2.3.0 在遇到单独的 401 时会 `mode="auto"` 降级。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 会根据公布的内容进行验证 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 反例。破坏架构的内容在两个时期都会被拒绝。 |
| `test_unsupported_feature_is_reported_not_failed` | 缺少能力或工具时会报告为 `unsupported` 且不会发送任何内容。 |
| `test_committed_traces_prove_old_and_new` | 已提交的跟踪记录证明 2025-11-25 (之前), 2026-07-28 (之后)，以及一次有意触发的回退。 |
| `test_fresh_captures_match_the_committed_traces` | 新捕获的记录与已提交的跟踪记录一致，因此线上数据发生静默变化会导致 CI 失败。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 在 `float` 参数上会在注册工具时引发 `InvalidSignature` 。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 新版观察失败时，绝不会静默启动旧版握手。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 单独启用旧版选项会记录协商出的修订版，并在不执行工具的情况下列出目录页面。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 和 403 仍然是错误，不会被视为成功的兼容性观察。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 省略 `--live` 会在建立任何网络连接或创建输出文件之前失败。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 带日期的 Learn 捕获记录无法通过 July 线上证据门槛。 |

要检查此文件夹能否编译，请运行 `python -m compileall -q .`.

返回 [课程概览](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->