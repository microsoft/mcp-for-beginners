# Bài thực hành Rust với peer cũ

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dự án Cargo này chạy bài thực hành peer cũ//peer hiện đại bằng
SDK Rust chính thức, `rmcp` 3.12.1. Các bài kiểm thử khởi chạy các peer Python được đóng băng trong
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), kết nối với từng chế độ vòng đời rmcp và ghi lại
mọi thông điệp JSON-RPC. Chúng chứng minh bản sửa đổi nào đã chạy, báo lỗi nếu âm thầm hạ cấp và phân biệt tính năng không được hỗ trợ với tính năng bị lỗi.
Chúng chứng minh bản sửa đổi nào đã chạy, báo lỗi nếu âm thầm hạ cấp và phân biệt tính năng không được hỗ trợ với tính năng bị lỗi.
Hãy đọc [bài học](../../README.md) và
[thẻ di trú Rust](../../cards/rust.md) trước.

## Điều kiện tiên quyết

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Crate này ghim
  `rmcp = "=3.12.1"`, và `Cargo.lock` được đưa vào kho mã, vì vậy hãy luôn truyền
  `--locked`.
- Python 3.13 trên `PATH` làm `python`. Các peer chỉ dùng thư viện chuẩn,
  vì vậy không cần cài đặt gì. Để dùng một trình thông dịch khác, hãy đặt biến `PYTHON`
  môi trường trỏ đến đường dẫn của nó.

Các bài kiểm thử HTTP dùng transport reqwest của rmcp không có TLS, vì vậy quá trình biên dịch không
cần trình biên dịch C. Với bộ công cụ GNU trên Windows, hãy làm theo
[ghi chú về bộ công cụ GNU trên Windows](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
trong bài học 17.

## Chạy các bài kiểm thử

Từ thư mục này:

```powershell
cargo test --locked
```

Mong đợi bốn dòng kết quả, mỗi dòng cho một tệp nhị phân kiểm thử:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` mất khoảng 13 giây, vì `Auto` chờ 10 giây
một peer im lặng trước khi chuyển phương án dự phòng. Mỗi lần khởi động đều có giới hạn thời gian,
vì vậy peer bị lỗi sẽ khiến bài kiểm thử thất bại thay vì treo.

## Nội dung của dự án

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) chứa các hàm trợ giúp. Chúng mô phỏng
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` bao bọc mọi transport máy khách rmcp và ghi từng thông điệp vào một
    `Trace`, theo cùng `{"dir", "message"}` định dạng với các bản ghi Python.
  - `connect` gọi `serve_with_lifecycle` bên trong `tokio::time::timeout`.
  - `refuse_downgrade` sẽ thất bại trừ khi rmcp chọn 2026-07-28.
  - `prove_revision` và `require_modern` xác định chỉ dựa vào bản ghi xem
    bản sửa đổi nào đã chạy.
  - `try_tool` và `try_resources` trả về `ok`, `unsupported`, hoặc `failed`.
  - `check_output` kiểm tra `structuredContent` theo
    `outputSchema`. Phần này bao quát `type`, `properties`, `required`, và `items`,
    đủ dùng cho công cụ trong bài học này. Trong môi trường production, hãy dùng trình xác thực JSON Schema đầy đủ
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) bao quát cách `Discover` và `Auto`
  chọn một bản sửa đổi.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) bao quát các phản hồi Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) bao quát các kết quả không được hỗ trợ và bị lỗi
  cùng lược đồ đầu ra.

Các peer là:

| Peer | Hành vi |
| --- | --- |
| `auth_error_peer.py` với `WEATHER_TOKEN=let-me-in` | Máy chủ nghiêm ngặt theo 2026-07-28. Máy chủ từ chối `initialize` với `-32022`. Nếu không có token, `get_forecast` trả về `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Máy chủ 2025-11-25 được đóng băng, chỉ có khả năng `tools` . `<reply>` quyết định cách nó phản hồi `server/discover`. |
| `broken_peer.py --mode silent` | Đọc yêu cầu và không bao giờ phản hồi. |
| `http_peer.py --discover-status <status>` | Máy chủ Streamable HTTP 2025-11-25 được đóng băng, phản hồi `server/discover` với `<status>`. |

## Mỗi bài kiểm thử chứng minh điều gì

| Bài kiểm thử | Điều được chứng minh | Quy tắc đặc tả |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` chọn 2026-07-28. Trên dây là `server/discover`, `tools/list`, `tools/call`, không có `initialize`. `get_forecast` trả về `structuredContent` khớp với `outputSchema`, và `require_modern` chấp nhận bản ghi. | Máy khách tương thích hai thời kỳ "**NÊN** thăm dò bằng `server/discover` trước khi gửi bất kỳ yêu cầu nào khác" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Với `-32601`, `-32602`, và `-32000`, `Discover` trả về lỗi của peer sau khi chỉ gửi `server/discover`. `Auto` gửi `initialize` với 2025-11-25 rồi chọn 2025-11-25, và `refuse_downgrade` bắt được lỗi đó. Kết quả `{}` khiến cả hai chế độ dừng với `ExpectedInitResult`. Với peer hiện đại, `Auto` cũng chọn 2026-07-28. | "Không được **PHÉP** gắn phương án dự phòng với một mã lỗi cụ thể duy nhất" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Máy khách chỉ hỗ trợ hiện đại khi gặp máy chủ cũ sẽ thất bại: "Trên stdio, máy khách **NÊN** gửi `server/discover` đầu tiên để thất bại một cách xác định; sau đó máy khách đưa ra lỗi có thể xử lý cho người dùng" ([quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Nếu không có `legacy_version`, phương án dự phòng `initialize` yêu cầu 2026-07-28, tức là `ClientConfig` . Peer cũ vẫn phản hồi 2025-11-25. | hành vi của SDK. Xem [thẻ](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Bộ bảo vệ bản ghi từ chối bản ghi 2025-11-25 dù lời gọi công cụ đã hoạt động. Lời gọi thất bại `Discover` để lại một bản ghi chưa được chứng minh, và bộ bảo vệ cũng từ chối bản ghi đó. | Cùng quy tắc quản lý phiên bản: đưa ra lỗi có thể xử lý, đừng âm thầm chạy tiếp. |
| `silent_peers_are_bounded` | `Auto` chuyển sang phương án dự phòng sau 10 giây im lặng. `Discover` không bao giờ tự trả về, vì vậy giới hạn của bên gọi (ở đây là 3 giây) sẽ dừng nó. Sau khi `Auto` chuyển sang phương án dự phòng, nó chờ `initialize` không có giới hạn riêng, vì vậy peer chết chỉ bị dừng khi đạt giới hạn của bên gọi (ở đây là 13 giây). | Peer "không phản hồi trong khoảng thời gian chờ hợp lý" được xem là peer cũ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Lỗi 401 hoặc 403 trên `server/discover` khiến cả hai chế độ dừng, với `WWW-Authenticate` thử thách từ `auth_challenge()`. Cả hai đều không gửi `initialize`. | 401 và 403 đến từ [ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), chứ không phải quản lý phiên bản, nên chúng không phải bằng chứng về thời kỳ (chính sách của bài học). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp chuyển lỗi 400 rỗng thành `-32600`. `Discover` trả về nó; `Auto` chuyển sang phương án dự phòng 2025-11-25. | Máy khách tương thích hai thời kỳ "**CÓ THỂ** xác định máy chủ triển khai thời kỳ nào bằng cách thử một yêu cầu hiện đại trước. Trên `400 Bad Request`, máy khách **NÊN** kiểm tra nội dung phản hồi trước khi chuyển sang phương án dự phòng" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Peer cũ không có `resources` khả năng và không có `get_alerts` công cụ. Cả hai đều `unsupported`, và trên dây không có `resources/list` và chỉ có một `tools/call`, cho `get_forecast`. | Cả hai bên **PHẢI** "Chỉ sử dụng các khả năng đã được thương lượng thành công" ([vòng đời 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Nếu không có token, `get_forecast` trả về `-32010`. Kết quả là `failed`, máy khách vẫn ở 2026-07-28 và không có gì gửi `initialize`, trong cả hai chế độ. | Chỉ phép thăm dò mới quyết định thời kỳ. Lời gọi thất bại là không điều tra được (chính sách của bài học). |
| `a_guarded_discover_fails_both_modes` | Khi peer từ chối `server/discover` với `-32010`, `Discover` trả về `-32010`. `Auto` xem đó là peer cũ, gửi `initialize`và trả về `LegacyFallbackFailed` với `-32010` cùng phản hồi của máy chủ nghiêm ngặt `-32022`. | Bất kỳ phản hồi nào không phải lỗi hiện đại được nhận diện đều "xác định máy chủ cũ" ([quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Chính sách của bài học không chuyển sang phương án dự phòng khi gặp lỗi quyền; trong Rust, hãy dùng `Discover` cho trường hợp đó. |
| `output_that_breaks_the_schema_is_a_failure` | Với `--bad-output`, `call_tool` trả về giá trị `structuredContent` không hợp lệ dưới dạng thành công. `try_tool` báo cáo `failed`, trong cả hai thời kỳ. | "Máy chủ **PHẢI** cung cấp kết quả có cấu trúc phù hợp với lược đồ này. Máy khách **NÊN** xác thực kết quả có cấu trúc theo lược đồ này" ([công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Hai bài kiểm thử đơn vị trong `src/lib.rs` kiểm tra `check_output` và rằng
`prove_revision` đánh dấu yêu cầu không có phiên bản 2026-07-28 `_meta` .

## rmcp làm gì và không làm gì

Chúng tôi đã quan sát các hành vi này trong rmcp 3.12.1. Các dòng mã nguồn nằm trong
[thẻ di trú Rust](../../cards/rust.md).

- `Discover` không bao giờ chuyển sang phương án dự phòng. Nó trả về lỗi của peer và không có
  giới hạn thời gian riêng.
- `Auto` chuyển sang phương án dự phòng khi gặp bất kỳ lỗi JSON-RPC nào trong lúc thăm dò, ngoại trừ các lỗi hiện đại
  này `-32022`, `-32021`, và `-32020`. Các bài kiểm thử cho thấy điều này với `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), và `-32010`. Nó cũng chuyển sang phương án dự phòng sau
  10 giây im lặng. Không thể cấu hình thời gian chờ này.
- Sau khi `Auto` chuyển sang phương án dự phòng, yêu cầu `initialize` không có giới hạn thời gian. Hãy bọc
  quá trình khởi động trong `tokio::time::timeout` ở cả hai chế độ.
- Một phản hồi thành công không phải `DiscoverResult`, chẳng hạn như `{}`, khiến cả hai chế độ dừng
  với `ExpectedInitResult`. Bảng stdio trong bài học xếp phản hồi đó là peer
  cũ, vì vậy `Auto` không chuyển sang phương án dự phòng trong trường hợp bài học cho phép.
- Qua HTTP, lỗi 401 hoặc 403 vẫn là lỗi transport, vì vậy `Auto` không
  hạ cấp. `auth_challenge()` trả về giá trị `WWW-Authenticate` cho cả hai,
  nhưng `is_authorization_required()` chỉ dành `true` cho 401.
- rmcp không kiểm tra `structuredContent` theo `outputSchema` ở phía
  máy khách. Hãy tự xác thực, như `try_tool` thực hiện.

## CHƯA XÁC MINH

- **Các nền tảng khác.** Chúng tôi chỉ chạy các bài kiểm thử trên Windows với bộ
  `x86_64-pc-windows-gnu` công cụ. Chưa chạy bản dựng Linux, macOS và MSVC
  .
- **Định dạng và lint.** `rustfmt` và `clippy` chưa được cài đặt trong bộ
  công cụ xác thực, vì vậy `cargo fmt --check` và `cargo clippy` chưa được
  chạy.
- **Chưa bao quát.** Các bài kiểm thử không thử nghiệm `-32022` thử lại,
  `-32020` hoặc `-32021` trên phép thăm dò, các vòng MRTR `input_required` hay phần mở rộng Tasks. Không peer được đóng băng nào trong bài học này tạo ra những phản hồi đó.
  hay phần mở rộng Tasks. Không peer được đóng băng nào trong bài học này tạo ra những phản hồi đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->