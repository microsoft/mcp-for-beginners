# Thẻ chuyển đổi Rust

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng thẻ này để chuyển một đối tác MCP Rust từ bản sửa đổi 2025-11-25 sang
2026-07-28 bằng SDK chính thức, `rmcp` . Thẻ trình bày cách máy khách
chọn một bản sửa đổi, các kiểu phản hồi có nhận biết MRTR và nơi trạng thái máy chủ
được lưu. Không có bài tập phần mở rộng.

Các liên kết nguồn trỏ đến
[`rmcp-v3.12.1` thẻ](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Các đường dẫn tính từ `crates/rmcp/src`.

## Chọn điểm khởi đầu

- **Máy khách.** `ServiceExt::serve` vẫn chạy phần `initialize`
  bắt tay (`service/client.rs`, dòng 746). Để giao tiếp bằng 2026-07-28, hãy gọi
  `ClientServiceExt::serve_with_lifecycle` (dòng 768) với một
  `ClientLifecycleMode` (các dòng 749–762).
  [ghi chú phát hành rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  cho biết máy khách “chọn tham gia vòng đời này bằng `serve_with_lifecycle` và
  `ClientLifecycleMode::Discover` hoặc `Auto`".
- **Máy chủ.** Trả về các phiên bản bạn hỗ trợ từ
  `ServerHandler::supported_protocol_versions`. Nếu danh sách không có phiên bản
  trong quá trình bắt tay, rmcp sẽ từ chối `initialize` bằng `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, các dòng 478–505). Qua
  HTTP, hãy dùng `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (được đổi tên từ `with_stateful_mode` trong
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cách Discover và Auto chọn bản sửa đổi

Cả hai chế độ đều gửi `server/discover` trước, thông qua `discover_startup`
(`service/client.rs`, các dòng 1070–1190):

- Trường `_meta` của yêu cầu đặt tên cho từng mục trong `preferred_versions` lần lượt.
  Phiên bản trong `ClientConfig::with_protocol_version` không được dùng ở đây.
- Trong một `DiscoverResult`, rmcp chọn phiên bản ưu tiên đầu tiên mà
  máy chủ liệt kê (`select_protocol_version`, dòng 326). Nếu không có phiên bản nào khớp, nó
  trả về `NoCompatibleProtocolVersion` (dòng 1126)rỗng sẽ
  `preferred_versions` trả về `NoPreferredProtocolVersion` (dòng 1083).
- Trong `-32022`, rmcp thử lại bằng phiên bản ưu tiên tiếp theo mà trường
  `data.supported` liệt kê, hoặc trả về `NoCompatibleProtocolVersion`
  (dòng 1169).
- Một phản hồi thành công không phải là `DiscoverResult`, chẳng hạn như `{}`, sẽ trả về
  `ExpectedInitResult` (dòng 1143). Không chế độ nào chuyển về phiên bản dự phòng.
- Bất kỳ lỗi JSON-RPC tương quan nào khác đều đánh dấu đối tác là hệ thống cũ (dòng 1187),
  ngoại trừ `-32021` và `-32020`, vốn là các phản hồi từ chối của hệ thống hiện đại
  (`is_modern_rejection_code`, dòng 973). Lỗi truyền tải được trả về, không bị
  coi là hệ thống cũ.
- Qua Streamable HTTP, phản hồi 4xx cho `server/discover` sẽ trở thành một lỗi JSON-RPC tương quan. rmcp giữ nguyên lỗi của máy chủ hoặc tạo
  nếu phần thân rỗng hoặc là văn bản thuần. 401 và 403 vẫn là lỗi truyền tải `-32600`
  các dòng 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Các chế độ chỉ khác nhau ở bước tiếp theo).

các dòng 886–964 (`service/client.rs`,
không bao giờ gửi):

- **`Initialize`** . Nó thực hiện `server/discover`bắt tay với `initialize`
  phiên bản. `ClientConfig` trả về lỗi của đối tác hệ thống cũ:
- **`Discover { preferred_versions }`** “Chế độ Discover không chuyển về phiên bản dự phòng”
  dòng 902 (. Chế độ này không có thời gian chờ tích hợp,)nên cứ tiếp tục chờ nếu đối tác không phản hồi.
  chạy
- **`Auto { preferred_versions, legacy_version }`** sau khi nhận phản hồi từ hệ thống cũ. Nếu thất bại, nó trả về `initialize` cùng cả hai
  lỗi `LegacyFallbackFailed` các dòng 924–937
  . Chế độ này cũng chuyển về phiên bản dự phòng nếu đối tác không phản hồi trong (10 giây), dòng 764
  , rồi bỏ qua (`DEFAULT_AUTO_DISCOVER_TIMEOUT`phản hồi Discover đến muộn)các dòng 939–951
  . Phương án dự phòng (dùng)nếu nó `initialize` , nếu không thì dùng
  `legacy_version` phiên bản `Some`các dòng 926–928 và 941–943 `ClientConfig` Phiên bản
  (mặc định là).

, tức là `ClientConfig` , các dòng 156–159 và 176 `ProtocolVersion::LATEST`. Bản sửa đổi đó không có bước
2026-07-28 (`model.rs`bắt tay, vì vậy phương án dự phòng không ghim phiên bản sẽ gửi)với
. Hãy ghim phiên bản bằng `Auto` , dòng 201 `initialize` . Không thể cấu hình thời gian chờ 10 giây thông qua
`"protocolVersion": "2026-07-28"`dòng 862
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`Lựa chọn được đo lường)Chúng tôi chạy mọi chế độ với các đối tác được cố định cho bài học, dùng
`serve_with_lifecycle` (ví dụ trong).

### lời giải lõi Rust không trạng thái

Năm hàng đầu tiên dùng `lifecycle`
. Các hàng HTTP
[dùng](../../17-stateless-core/solution/rust/README.md).
. Ngày tháng là bản sửa đổi mà `legacy_peer.py --discover-error <reply>`đã báo cáo; giá trị khác là lỗi khởi động.
cho kết quả giống nhau dù có ghim `http_peer.py --discover-status <status>`Phản hồi của đối tác
Không có kết quả sau 20 giây `peer_info().protocol_version` 2025-11-25 sau 10 giây
HTTP 400, phần thân rỗng `Auto` HTTP 401
`legacy_version`.

| HTTP 403 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Máy chủ Rust 17 | Việc ghim phiên bản có ý nghĩa trên đường truyền, không phải trong bảng này. Khi chuyển sang phương án dự phòng, nếu không ghim phiên bản thì |
| gửi | 2025-11-25 | `-32600` | 2025-11-25 |
| với | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| , còn khi ghim phiên bản thì | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| gửi 2025-11-25. | `-32022` | 2026-07-28 | 2026-07-28 |

Ý nghĩa đối với máy khách của bạn: `Auto`
hạ cấp khi gặp bất kỳ lỗi nào trông giống lỗi của hệ thống cũ, kể cả `initialize` và `"protocolVersion": "2026-07-28"`, cũng như khi đối tác phản hồi chậm. Sau khi khởi động, hãy kiểm tra `Auto`
và ghi nhật ký hoặc từ chối hạ cấp.

không hạ cấp khi gặp HTTP 401 hoặc 403, vì vậy lớp trung gian xác thực không thể buộc nó

- `Auto` dùng quy trình bắt tay của hệ thống cũ. `-32602` không bao giờ hạ cấp, nhưng sẽ không hết thời gian chờ nếu đối tác im lặng.
  `-32000`Bọc
  `peer_info().protocol_version` trong
- `Auto` Máy khách
  không thể kết nối với máy chủ chỉ hỗ trợ 2026-07-28.
- `Discover` Máy khách HTTP Rust hiện có dùng Discover
  trong bài học 06 gọi `serve_with_lifecycle` với `tokio::time::timeout`.
- qua `Initialize` các dòng 20–27

## . Nó in ra bản sửa đổi đã chọn từ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
các dòng 32 và 40 `serve_with_lifecycle` . Lời gọi
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
các dòng 14–18 `StreamableHttpClientTransport` (không ảnh hưởng đến)việc chọn Discover.
Vì không có phương án dự phòng, nó thất bại với mọi đối tác hệ thống cũ. Với `peer_info()` (, nó thoát với)khi nhận phản hồi 400 có phần thân rỗng,
`with_protocol_version(V_2026_07_28)` khi gặp (401 và) khi gặp 403. Kiểm thử khói của nó xác nhận các yêu cầu
đều là

, sau đó
`http_peer.py`, với `-32600` , theo từng yêu cầu là `AuthRequired` , và không có
Các kiểu phản hồi có nhận biết MRTR `InsufficientScope` Máy chủ
trả về `server/discover`, `tools/list`, không phải `tools/call`, dòng 639
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`và `_meta`trả về
`Mcp-Session-Id`.

## và

- **các dòng 511 và 553.** `ServerHandler::call_tool` là `CallToolResponse`, hoặc
  `CallToolResult` (`handler/server.rs`, các dòng 105–113). `get_prompt` , và
  `read_resource` chuyển đổi bằng `GetPromptResponse` dòng 115 `ReadResourceResponse`
  (. rmcp chỉ gửi). `CallToolResponse` cho các đối tác dùng 2026-07-28 `Complete`, `InputRequired`, các dòng 86–113
  `Task` (`model/mrtr.rs`Máy khách)trả lời `CallToolResult` lượt
  `.into()` (thông qua)của bạn, tối đa `input_required` , rồi
  (`handler/server.rs`trả về một).
- **cuối cùng.** `RunningService::call_tool` , dòng 2417; `input_required` , dòng 53
  gửi một lượt và coi phản hồi MRTR hoặc tác vụ là không mong đợi `ClientHandler`dòng 1832 `DEFAULT_MRTR_MAX_ROUNDS` (10). Để kiểm tra phản hồi thô, hãy dùng
  dòng 1583 `CallToolResult` (`service/client.rs`Máy chủ của bài học 17 chỉ trả về kết quả
  `model/mrtr.rs`. Nó không kiểm tra). `Peer::call_tool` hoặc
  Giữ trạng thái bên ngoài trình xử lý từng yêu cầu (Ghi chú phát hành rmcp-v3.0.0 cho biết: “RMCP tạo trình xử lý mới cho mỗi)yêu cầu, vì vậy trạng thái bền vững phải nằm bên ngoài trình xử lý.” Tài liệu
  `call_tool_once` (bổ sung rằng các yêu cầu 2026-07-28 “luôn được).

phục vụ theo cách không trạng thái”, bất kể thiết lập phiên hệ thống cũ `Complete` , các dòng 227–230
`InputRequired` Máy chủ của bài học 17 lưu các giỏ hàng trong một `Task`.

## đối tượng

và sao chép nó vào từng trình xử lý trong factory dịch vụ
trong
`StreamableHttpServerConfig` Mỗi handle được gắn với bên gọi đã tạo ra nó, vì vậy máy khách chuyển
giữa các bản sao vẫn giữ được giỏ hàng của mình và những bên gọi khác không thể dùng nó.
(`transport/streamable_http_server/tower.rs`Cấp độ và phần mở rộng).

Rust thuộc Cấp độ 1 trong `Store` (danh sách SDK
`Arc<Mutex<HashMap>>`) Trang cấp độ SDK
(`replica_app` cho biết SDK Cấp độ 1 “triển khai mọi tính năng không thử nghiệm” và rằng
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

“các phần mở rộng giao thức
chẳng hạn như Tasks và MCP Apps

## không bắt buộc đối với bất kỳ

cấp độ nào”. rmcp 3.12.1 có các kiểu cho phần mở rộng [, nhưng bài học này không kiểm thử chúng. Đừng khẳng định Rust hỗ trợ phần mở rộng](https://modelcontextprotocol.io/docs/sdk).
dựa trên thẻ này. [Chạy bài tập với đối tác cũ](https://modelcontextprotocol.io/community/sdk-tiers)
Bài tập đối tác cũ Rust
chạy các bài kiểm thử đối tác cũ (và đối tác hiện đại của bài học với các đối tác Python được cố định. Từ) , hãy chạy
và mong đợi 13 bài kiểm thử thành công trong bốn tệp nhị phân. `io.modelcontextprotocol/tasks`
Các bài kiểm thử xác nhận bảng lựa chọn đã đo lường và bổ sung rằng:
trả về lỗi của đối tác hệ thống cũ sau khi chỉ gửi

## , vì vậy nó không bao giờ âm thầm hạ cấp.

Thông số kỹ thuật [Chọn điểm khởi đầu](../solution/rust/README.md) đang chạy với
đối tác cũ/Kiểm thử
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`hãy chạy
`cargo test --locked` và mong đợi 13 bài kiểm thử thành công trong bốn tệp nhị phân.

Các bài kiểm thử xác nhận bảng lựa chọn đã đo lường và bổ sung rằng:

- **`Discover`** trả về lỗi của đối tác hệ thống cũ sau khi chỉ gửi
  `server/discover`, vì vậy nó không bao giờ âm thầm hạ cấp.
- **`Auto`** gửi `initialize` và chọn ngày 2025-11-25 cho `-32601`,
  `-32602`, `-32000`, một phản hồi HTTP 400 trống và 10 giây im lặng. Nó cũng
  dùng dự phòng cho `-32010` từ probe. Với một peer hiện đại nghiêm ngặt, điều đó
  kết thúc bằng `LegacyFallbackFailed` với cả hai lỗi.
- Sau khi `Auto` dùng dự phòng, `initialize` không có thời hạn chờ, vì vậy hãy bọc quá trình khởi động trong
  `tokio::time::timeout` ở cả hai chế độ.
- rmcp không xác thực `structuredContent` đối chiếu với `outputSchema` ở phía
  máy khách, vì vậy bài thực hành `try_tool` thì có.

## Chạy kiểm tra tính tương đương

Dùng Rust 1.100.1 và Python 3.13.17 với `mcp==2.3.0`. Từ
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Dự kiến:

- **Cargo:** `4 passed` (bài kiểm thử đơn vị) và `2 passed` (`tests/wire.rs`).
- **Kiểm thử giao thức:** `Ran 5 tests` và `OK`.
- **Kiểm thử bản ghi phiên:** `Ran 1 test` và `OK`. Bài kiểm thử phát lại cả chín bước
  của bản ghi wire dùng chung.

Để tái tạo một hàng trong bảng lựa chọn, hãy chạy `lifecycle` ví dụ với một
chế độ (`initialize`, `discover`, `auto`, hoặc `auto-pinned`) và một peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Dự kiến `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Với
`discover`, dự kiến `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` và mã thoát 1. Thời gian có thể khác nhau.

Với một peer HTTP, khởi chạy `http_peer.py` trong một terminal. Nó in ra
`Serving http://127.0.0.1:<port>/mcp`. Trong terminal thứ hai, truyền URL đó:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Để chạy kiểm thử smoke của client bài học 06, từ
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Dự kiến `1 passed` từ `tests/smoke.rs`.

Các kiểm tra này bao gồm khám phá, phong bì cho từng yêu cầu và lỗi phiên bản,
gợi ý bộ nhớ đệm với thứ tự công cụ cố định, một handle gắn với bên gọi qua hai
bản sao, và lựa chọn vòng đời đối chiếu với các peer đã đóng băng. Chúng không bao gồm
MRTR `input_required` vòng, `subscriptions/listen`, tài nguyên hoặc bất kỳ
tiện ích mở rộng nào.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->