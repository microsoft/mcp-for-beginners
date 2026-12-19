# Chuyển đổi peer tháng 11 trong Python

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Thăm dò các peer MCP cũ và mới được đóng băng, chỉ dự phòng về 2025-11-25 khi bạn cho phép
điều đó, và chứng minh từ dữ liệu trên dây phiên bản nào đã chạy. Trước tiên, hãy đọc
[tổng quan bài học](../../README.md) trước.

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, kích hoạt bằng `source .venv/bin/activate` thay vào đó. Gói duy nhất được
ghim phiên bản là MCP SDK 2.3.0. Các bài kiểm thử cũng sử dụng `jsonschema`, vốn đã được SDK
phụ thuộc vào. Để chạy chúng bằng pytest, hãy cài đặt `"pytest>=9.2.0,<10"` cả gói đó.

## Thư mục này có gì

| Tệp | Vai trò |
| --- | --- |
| `modern_peer.py` | Máy chủ đã được chuyển đổi. `MCPServer` từ SDK 2.3.0 phục vụ 2026-07-28 và vẫn chấp nhận một `initialize` bắt tay. |
| `legacy_peer.py` | Máy chủ 2025-11-25 được đóng băng. `--discover-error` quyết định cách phản hồi `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, hoặc `silent`. |
| `broken_peer.py` | Một peer không bao giờ phản hồi (`--mode silent`) hoặc ghi dữ liệu không phải JSON (`--mode garbage`). |
| `auth_error_peer.py` | Một peer 2026-07-28 nghiêm ngặt từ chối lời gọi với mã -32010 trừ khi `WEATHER_TOKEN=let-me-in` được thiết lập. `--guard-discover` cũng từ chối thăm dò. |
| `http_peer.py` | Một peer Streamable HTTP cục bộ phản hồi yêu cầu thăm dò bằng mã 401, 403 hoặc 400 rỗng. Chỉ dùng để kiểm thử. |
| `frozen_wire.py` | Các trình trợ giúp JSON-RPC dùng thư viện chuẩn cho những peer được đóng băng. Chúng không nhập SDK, vì vậy việc nâng cấp không thể làm thay đổi các byte của chúng. |
| `probe_client.py` | Máy khách: một transport ghi lại dữ liệu, chính sách dự phòng và `prove_revision`. |
| `observe_learn.py` | Tùy chọn, có nêu rõ `--live` việc quan sát endpoint Learn công khai: khám phá hoặc liệt kê danh mục cũ được chọn độc lập, tuyệt đối không gọi công cụ. |
| `traces/*.jsonl` | Các dấu vết trước, sau và khi dự phòng đã được lưu trong kho mã. |
| `test_migration.py` | 25 bài kiểm thử ngoại tuyến, bao gồm cả cách diễn giải bằng chứng từ xa có ngày tháng. |

## Chạy

Thử từng peer. Thời gian chờ thăm dò mặc định là 10 giây, vì một
`MCPServer` có thể cần vài giây để khởi động.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Đầu ra dự kiến, theo thứ tự:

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

Lệnh thứ hai và thứ tư thoát với mã 1. Thêm `--trace my-run.jsonl` vào
bất kỳ lệnh nào để giữ lại dấu vết JSON Lines của lệnh đó.

Để ghi lại các dấu vết đã lưu trong kho mã, hãy chạy `python -W error probe_client.py --record-traces`.
Đầu ra ổn định ở cấp độ byte, vì vậy `git diff traces` vẫn trống, trừ khi SDK hoặc một
peer thay đổi dữ liệu truyền trên dây.

Tùy chọn [quan sát từ xa](../../remote-observations/README.md) đối chiếu
các peer được đóng băng với một endpoint công khai có ngày tháng. Các lệnh mạng của phần này yêu cầu
`--live`; không bài kiểm thử nào bên dưới kết nối đến dịch vụ đó.

## Xác minh

```powershell
python -W error -m unittest -v test_migration
```

Hoặc, nếu đã cài pytest, `python -m pytest -q`. Kết quả mong đợi là
`Ran 25 tests` và `OK`. Bộ
kiểm thử mất khoảng 20–60 giây, chủ yếu do khởi chạy các tiến trình peer. Mọi peer
đều chạy cục bộ nên không cần mạng. Các bài kiểm thử chờ peer im lặng sử dụng thời gian chờ
0,5 giây do bài kiểm thử truyền vào, và không có lệnh sleep nào.

| Bài kiểm thử | Điều được chứng minh |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Một `DiscoverResult` chọn 2026-07-28, và yêu cầu duy nhất trước khi dùng công cụ là `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Một `-32022` được nhận diện `data.supported` thử lại một lần với phiên bản chung và không bao giờ gửi `initialize`. Bài kiểm thử chạy với peer SDK và peer nghiêm ngặt. |
| `test_no_mutual_version_never_falls_back` | (b) Một `-32022` không có phiên bản chung sẽ phát sinh lỗi `NoMutualVersionError`, chứ không dự phòng. |
| `test_other_modern_errors_never_fall_back` | `-32020` và `-32021` chứng minh peer là phiên bản mới, vì vậy chúng không bao giờ kích hoạt dự phòng. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 và kết quả không tìm thấy đều dẫn đến dự phòng, nên việc dự phòng không phụ thuộc vào một mã lỗi cụ thể. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Không nhận được phản hồi trong thời gian chờ được chỉ định thì sẽ dự phòng nếu được phép, nếu không sẽ bị từ chối. |
| `test_dead_peer_fails_within_the_bound` | Một peer không phản hồi cả yêu cầu thăm dò lẫn `initialize` sẽ khiến bài kiểm thử thất bại trong giới hạn thời gian, và dấu vết vẫn không được xác nhận. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Việc âm thầm hạ cấp sẽ thất bại: máy khách yêu cầu 2026-07-28 sẽ phát sinh lỗi `DowngradeRefusedError`, còn `require_modern` sẽ phát sinh lỗi `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` không gửi yêu cầu thăm dò. Peer cũ chạy `tools/call`, sau đó SDK từ chối phản hồi và bộ bảo vệ dấu vết phát hiện điều đó. |
| `test_permission_error_on_the_probe_never_falls_back` | Lỗi quyền truy cập -32010 khi thăm dò không bao giờ kích hoạt `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Lời gọi bị từ chối là lỗi trong kỷ nguyên hiện đại, không phải lý do để hạ cấp. Với token, cùng lời gọi đó sẽ thành công. |
| `test_http_401_and_403_never_trigger_downgrade` | Mã HTTP 401 và 403 khi thăm dò sẽ phát sinh lỗi `PermissionDeniedError` ngay cả khi đã cho phép dùng phiên bản cũ. |
| `test_http_empty_400_falls_back_only_when_allowed` | HTTP 400 rỗng là bằng chứng của phiên bản cũ, nên chỉ dự phòng khi được cho phép. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Giải thích vì sao chính sách của phòng thí nghiệm nghiêm ngặt hơn: SDK 2.3.0 `mode="auto"` hạ cấp khi nhận được phản hồi 401 đơn thuần. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` xác thực dựa trên `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Trường hợp âm tính. Nội dung phá vỡ lược đồ sẽ bị từ chối ở cả hai kỷ nguyên. |
| `test_unsupported_feature_is_reported_not_failed` | Thiếu khả năng hoặc công cụ sẽ được báo cáo là `unsupported` và không gửi bất kỳ thứ gì. |
| `test_committed_traces_prove_old_and_new` | Các dấu vết đã lưu trong kho mã chứng minh 2025-11-25 (trước), 2026-07-28 (sau)và một lần dự phòng có chủ ý. |
| `test_fresh_captures_match_the_committed_traces` | Bản ghi mới khớp với dấu vết đã lưu trong kho mã, vì vậy thay đổi âm thầm trên đường truyền sẽ khiến CI thất bại. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` trên một `float` tham số sẽ phát sinh lỗi `InvalidSignature` khi bạn đăng ký công cụ. |
| `test_observer_refuses_legacy_without_sending_initialize` | Một lần quan sát phiên bản hiện đại thất bại sẽ không âm thầm bắt đầu quy trình bắt tay phiên bản cũ. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Một tùy chọn riêng cho phiên bản cũ ghi lại phiên bản đã thương lượng và liệt kê một trang danh mục mà không thực thi công cụ. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 và 403 vẫn là lỗi, không phải quan sát tương thích thành công. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Bỏ qua `--live` sẽ khiến thao tác thất bại trước khi có bất kỳ kết nối mạng hay tệp đầu ra nào. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Các bản ghi Learn có ngày tháng không thể vượt qua cổng kiểm tra bằng chứng trên dây của tháng 7. |

Để kiểm tra biên dịch thư mục, hãy chạy `python -m compileall -q .`.

Quay lại [tổng quan bài học](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->