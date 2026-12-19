# Lõi không trạng thái bằng Rust

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu discovery, metadata cho từng lần gọi, handle tường minh và
ủy quyền bằng SDK Rust chính thức (`rmcp`). Đọc
[bài học và cảnh báo về danh tính chỉ dùng cục bộ](../../README.md) trước khi chạy chế độ HTTP
. Bản chuyển thể này có cùng công cụ, hành vi giao thức và bài kiểm thử như bản Python,
TypeScript và C# solutions.

## Điều kiện tiên quyết và thiết lập

Dùng Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Crate ghim
`rmcp = "=3.12.1"`; `Cargo.lock` đã được commit, vì vậy luôn truyền `--locked`. Trong
thư mục này:

```powershell
cargo build --locked
```

Build trước khi chạy client: nó khởi chạy tệp thực thi cùng cấp `server` từ
cùng `target` thư mục. Python 3.13.17 với `mcp==2.3.0` chỉ cần cho
các bài kiểm thử giao thức dùng chung trong [Xác minh](#verify).

## Chạy

```powershell
cargo run --locked --quiet --bin client
```

Kết quả dự kiến:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Với HTTP, hãy để máy chủ này chạy. Máy chủ in ra
`{"url":"http://127.0.0.1:8017/mcp"}`; truyền `--port 0` để dùng cổng tạm thời.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Trong một cửa sổ terminal khác:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Kết quả mong đợi có cùng các dòng, ngoại trừ `Created on A; continued on B` (thứ tự có thể bị
đảo ngược). Dừng máy chủ bằng Ctrl+C.

## Xác minh

Chạy các lệnh này từ thư mục này sau khi `cargo build --locked`. Trên macOS hoặc Linux,
hãy dùng `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Mong đợi `4 passed` (unit) và `2 passed` (`tests/wire.rs`) từ Cargo, năm bài kiểm thử giao thức
đạt, một bài kiểm thử transcript đạt (chín bước giao thức), và hai
công cụ được liệt kê. Kết quả `tools/call` bao gồm một `basket_id` và
`"replica": "stdio"`.

Trỏ các harness Python đến tệp thực thi đã build, không phải `cargo run`. Mỗi harness
chờ 15 giây cho mỗi phản hồi, và thời gian `cargo run` biên dịch lần đầu cũng được tính vào
thời gian chờ đó.

## rmcp làm gì và không làm gì ở đây

rmcp 3.12.1 cung cấp những điều sau mà không cần thêm mã nào trong ví dụ này:

- `server/discover` và các bước `_meta` kiểm tra theo từng yêu cầu. Phiên bản không được hỗ trợ
  sẽ trả về `-32022`; thiếu metadata sẽ trả về `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, các trường gợi ý bộ nhớ đệm và `Mcp-Method`/`Mcp-Name`
  xác thực header (`-32020`).
- Vòng đời client, metadata theo từng yêu cầu, các lượt MRTR trong
  `RunningService::call_tool`, và các header HTTP tiêu chuẩn.
- Loopback `Host` và `Origin` kiểm tra; chỉ chấp nhận `localhost` và `127.0.0.1` origin
  sử dụng HTTP.

Ví dụ này triển khai:

- **Thứ tự công cụ.** `ToolRouter::list_all()` sắp xếp công cụ theo tên
  (`handler/server/router/tool.rs`), vì vậy `list_tools` được viết thủ công để giữ
  `create_basket` trước `add_document`. Nó đặt `ttlMs: 0` và
  `cacheScope: "private"`.
- **Phép `1900-01-01` thăm dò có chủ ý.** Qua STDIO, client ghi đè
  `_meta` cho một yêu cầu bằng `PeerRequestOptions::with_meta`. Qua HTTP, nó
  gửi POST thô: lớp truyền tải SDK chỉ thêm `Mcp-Method` cho
  phiên bản 2026-07-28 trở lên (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Danh tính, bản sao và gateway.** Middleware axum thực thi
  các token dùng trong bài học và chỉ chấp nhận Origin loopback. rmcp sao chép yêu cầu HTTP
  `Parts` vào ngữ cảnh yêu cầu, nhờ đó handler có thể đọc thông tin người gọi.
  Hai bản sao và gateway round-robin được triển khai bằng axum, không phải rmcp.
- **Handle.** Kho lưu trữ, handle ngẫu nhiên 24 byte, thời hạn năm phút và
  giới hạn 100 giỏ hàng nằm trong `Store`, được chia sẻ thông qua một `Arc`.

Ví dụ này không cung cấp tài nguyên, nên không kiểm tra xem `resources/read`
có trả về `-32602` khi thiếu tài nguyên hay không. Nó cũng không kiểm thử kết quả MRTR
`input_required` , `subscriptions/listen`, hoặc phần mở rộng Tasks. rmcp
có kiểu dữ liệu cho tất cả những mục này, nhưng bài học này không xác minh chúng.

### Ghi chú về bộ công cụ GNU trên Windows

Chúng tôi đã xác thực bằng `x86_64-pc-windows-gnu`, vì bộ công cụ MSVC cần
Visual Studio Build Tools. Với bộ công cụ GNU:

- Phần `windows-link` phụ thuộc cần `dlltool`, vốn cần một trình hợp dịch
  (`as.exe`) mà bộ công cụ Rust GNU không cung cấp. Tệp
  `dlltool` của bộ công cụ chạy `as` từ thư mục riêng của nó, chứ không phải từ `PATH`, vì vậy hãy sao chép một bản MinGW-w64
  binutils `as.exe` (và các DLL bên cạnh nó) vào
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Khi chạy lại, một lần
  chỉ đặt `as.exe` trên `PATH` đã thất bại với `CreateProcess`.
- MinGW `dlltool` không chạy được với đường dẫn dài hơn 260 ký tự. Nếu quá trình build
  báo `Can't open def file`, hãy đặt một `CARGO_TARGET_DIR`ngắn, chẳng hạn như
  `C:\t`. Khi đó các tệp nhị phân sẽ nằm ở đó thay vì `target\debug`.

Các bước này chỉ áp dụng cho bộ công cụ GNU trên Windows. Các bản build Linux, macOS và MSVC
không được chạy cho ví dụ này.

## Các thay đổi khi chuyển đổi

Đây là những thay đổi từ máy chủ và client rmcp 2.x thuộc giai đoạn khoảng 2025-11-25 sang ví dụ
2026-07-28 này. rmcp 3.0.0 là bản phát hành đầu tiên hỗ trợ 2026-07-28.

- **Khởi chạy client.** Trong rmcp 2.x, `client_config.serve(transport)` chạy
  `initialize`, rồi `notifications/initialized`. Client này gọi
  `serve_with_lifecycle` với
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Nó gửi `server/discover` và chọn phiên bản ưu tiên đầu tiên mà
  máy chủ liệt kê.
- **Bắt tay.** Một phiên 2025-11-25 được thương lượng một lần. 2026-07-28 không có
  bắt tay. Máy chủ này chỉ liệt kê 2026-07-28, vì vậy rmcp từ chối một
  `initialize` cũ bằng `-32022`.
- **Metadata yêu cầu.** Trong 2025-11-25, phiên chứa phiên bản và
  capability. Giờ đây, mỗi yêu cầu đều mang theo `_meta` cùng phiên bản giao thức,
  thông tin client và capability của client. Máy chủ từ chối phiên bản
  không được hỗ trợ (`-32022`) hoặc các trường bị thiếu (`-32602`).
- **HTTP.** Máy chủ 2025-11-25 sử dụng `Mcp-Session-Id`, một luồng GET và
  `with_stateful_mode`. Máy chủ này không gửi header phiên. Nó dùng
  `with_legacy_session_mode(false)` (được đổi tên từ `with_stateful_mode`) và
  `with_stateless_protocol_metadata_required(true)`.
- **Trạng thái máy chủ.** Trước đây, trạng thái handler tồn tại suốt một phiên. Với HTTP, rmcp
  giờ tạo một handler mới cho mỗi yêu cầu, vì vậy kho giỏ hàng nằm bên ngoài
  nó.
- **Kết quả công cụ.** `call_tool` trước đây trả về `CallToolResult`. Giờ đây nó
  trả về kết quả nhận biết MRTR `CallToolResponse`; `.into()` chuyển đổi một
  `CallToolResult`.
- **Chính sách phiên bản.** Trước đây, phiên bản được ngầm định. Giờ đây
  `supported_protocol_versions()` và `get_info().with_protocol_version(...)`
  chỉ rõ 2026-07-28. Client sử dụng `Discover`, chứ không phải `Auto`, vì vậy một đối tác cũ
  sẽ gây lỗi, chứ không âm thầm hạ cấp.

Để biết cách `Discover` và `Auto` chọn giao thức, hãy xem
[thẻ chuyển đổi Rust](../../../20-migrate-legacy-peer/cards/rust.md). Để
tự so sánh các chế độ, hãy chạy `lifecycle` ví dụ với một đối tác:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Mong đợi `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Các
chế độ là `initialize`, `discover`, `auto`, và `auto-pinned`. Với một đối tác HTTP,
hãy truyền `http <url>` thay vì một lệnh.

Nguồn:

- [ghi chú phát hành rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  và [hướng dẫn chuyển đổi RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [bản phát hành rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  và [nhật ký thay đổi](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Nhật ký thay đổi của đặc tả [nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [vòng đời](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  và [truyền tải Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->