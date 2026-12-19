# Ma trận năng lực: từng ngôn ngữ chứng minh điều gì

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Trang này cho biết những `2026-07-28` hành vi nào của MCP được khóa học này chứng minh trong từng
ngôn ngữ và bằng cách nào. Mỗi ô thuộc một trong các loại sau:

- **Đã kiểm thử**: một bài kiểm thử trong CI mẫu kiểm tra hành vi và thất bại vì
  đúng lý do. Ô nêu tên bài kiểm thử.
- **Dự kiến không được hỗ trợ**: SDK đã ghim phiên bản không cung cấp tính năng này. Đây là
  giới hạn đã biết, không phải lỗi.
- **Chưa xây dựng**: khóa học không có ví dụ cho cặp này. Ô nêu
  lý do.
- **CHƯA XÁC MINH**: có ví dụ hoặc đoạn mã, nhưng không có bài kiểm thử nào trong kho lưu trữ
  thực thi hành vi này. Ô nêu lý do.

Go chỉ là cột tham chiếu. Khóa học không có lộ trình Go, vì vậy không có ô Go nào được
đánh giá. Xem ghi chú tham chiếu về [Go và Ruby](cards/reference-go-ruby.md).

Kiểm tra lần cuối vào 2026-12-05 theo các phiên bản ghim trong [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 với bộ điều hợp Node 2.1.2, C# 2.4.1, Java
2.2.0 và Rust `rmcp` 3.12.1. Tất cả các ô “Đã kiểm thử” đều đạt trong lần chạy CI mẫu cục bộ
vào 2026-12-04 và 2026-12-05.

> [!IMPORTANT]
> Ma trận này không cam kết cho mọi ô. API hiện đại của Java 2.2.0 không hỗ trợ Tasks,
> hai endpoint Foundry được lưu trữ không xác nhận phiên bản giao thức truyền tải, và
> khóa học không có mô-đun Go. Chỉ thiết lập lại đường cơ sở của trang này dựa trên một
> bản MCP ổn định đã gắn thẻ.

## Giao thức cốt lõi

| Hành vi | Python | TypeScript | C# | Java | Rust | Go (tham chiếu) |
| --- | --- | --- | --- | --- | --- | --- |
| Bản ghi giao thức truyền tải chung gồm chín bước: khám phá, `_meta`, `-32022`, `tools/list` là yêu cầu hiện đại đầu tiên, danh tính là tùy chọn | Đã kiểm thử: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) với `solution/python` | Đã kiểm thử: `npm test` chạy `test_transcript.py` với `solution/typescript` | Đã kiểm thử: `test_transcript.py` với `solution/dotnet` | Đã kiểm thử: `test_transcript.py` với `solution/java` | Đã kiểm thử: `test_transcript.py` với `solution/rust` | Chỉ tham chiếu |
| Các handle không trạng thái được ràng buộc với bên gọi qua nhiều bản sao (M1) | Đã kiểm thử: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Đã kiểm thử: cùng một tập lệnh qua `npm test` | Đã kiểm thử: cùng một tập lệnh đối với `solution/dotnet` | Đã kiểm thử: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Đã kiểm thử: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Chỉ tham chiếu |
| Kiểm tra phiên bản theo từng yêu cầu trên stdio (M2) | Đã kiểm thử: `17 test_protocol.py` | Đã kiểm thử, có giải pháp thay thế được ghi nhãn: SDK 2.4.0 `serveStdio` chỉ kiểm tra yêu cầu đầu tiên. Xem [thẻ TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Đã kiểm thử: `17 test_protocol.py` | Đã kiểm thử: `17 test_protocol.py` | Đã kiểm thử: `17 test_protocol.py` | Chỉ tham chiếu |
| Client SDK ghim phiên bản (`ProtocolVersion`, đầu ra có cấu trúc nullable, nội dung có chú giải) | Đã kiểm thử: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Đã kiểm thử: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Đã kiểm thử: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | CHƯA XÁC MINH: thẻ Java trình bày client hiện đại, nhưng chỉ server và client URL có bài kiểm thử | Đã kiểm thử: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Chỉ tham chiếu |
| Dự phòng cho peer cũ, bảo vệ chống hạ cấp âm thầm, không được hỗ trợ so với thất bại (bài học 3.20) | Đã kiểm thử: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 bài kiểm thử, bao gồm các lần kiểm tra bằng chứng từ xa có ghi ngày | Đã kiểm thử: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` trường hợp, bao gồm lỗi quyền không bao giờ dẫn đến hạ cấp và một yêu cầu không hợp lệ `structuredContent` | Đã kiểm thử: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 lần kiểm tra; SDK chuyển về phương án dự phòng khi gặp lỗi thăm dò `-32010` stdio, vì vậy trình bao phòng thực hành từ chối phương án đó | Đã kiểm thử: [`solution/java`](solution/java/README.md), 19 bài kiểm thử JUnit trên API hiện đại của SDK 2.2.0; không tự động dự phòng, nên việc hạ cấp phải được chủ động cho phép và client nghiêm ngặt sẽ báo lỗi rõ ràng | Đã kiểm thử: [`solution/rust`](solution/rust/README.md), 13 `cargo test` trường hợp; `Discover` từ chối `-32010`, `Auto` chuyển về phương án dự phòng | Chỉ tham chiếu |
| Mức độ tuân thủ theo upstream, `0.2.0-alpha.12` tại `c37eec8` | Đã kiểm thử: 32 tình huống client SDK bắt buộc và các kiểm soát âm tính cho cả hai vai trò trong [`conformance.yml`](../../../../.github/workflows/conformance.yml). Bộ fixture tham chiếu đạt 37/tình huống server bắt buộc mà không cần đường cơ sở; điều này không chứng nhận server basket chính tắc, vốn giữ lại 29 lần kiểm tra được gắn nhãn `not implemented in lesson scope`. [Một mock trong bộ kiểm thử client được ghi rõ là phiên bản cũ](../../.github/conformance/README.md#sdk-client-and-negative-client) | Chưa xây dựng: theo thiết kế, mỗi lần chỉ có một ngôn ngữ chính tắc | Chưa xây dựng: theo thiết kế, mỗi lần chỉ có một ngôn ngữ chính tắc | Chưa xây dựng: theo thiết kế, mỗi lần chỉ có một ngôn ngữ chính tắc | Chưa xây dựng: theo thiết kế, mỗi lần chỉ có một ngôn ngữ chính tắc | Chỉ tham chiếu |

## Mẫu tương tác

| Hành vi | Python | TypeScript | C# | Java | Rust | Go (tham chiếu) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID yêu cầu mới, trạng thái ràng buộc dạng opaque (M7) | Đã kiểm thử: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Đã kiểm thử: `npm test` chạy `18 test_protocol.py` | Đã kiểm thử: `18 test_protocol.py` với `solution/dotnet` | Chưa xây dựng: ví dụ Java 3.18 chỉ là client chế độ URL | Chưa xây dựng: không có ví dụ Rust 3.18; [thẻ Rust](cards/rust.md) nêu các kiểu phản hồi nhận biết MRTR | Chỉ tham chiếu |
| Không xác định `resultType` bị từ chối; chỉ với peer đời cũ hơn thì việc không có giá trị mới có nghĩa là hoàn tất (M8) | Đã kiểm thử: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Chưa xây dựng | Chưa xây dựng | Đã kiểm thử: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) viết lại một `resultType` | Chưa xây dựng | Chỉ tham chiếu |
| Gợi ý chọn chế độ URL: đích chính xác, sự đồng ý, không tải trước, thử lại để xác định kết quả (m11) | Đã kiểm thử: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Chưa xây dựng | Chưa xây dựng | Đã kiểm thử (tính tương đương của client): `UrlClientTest` và `parity_check.py` | Chưa xây dựng | Chỉ tham chiếu |
| `subscriptions/listen`: xác nhận, bộ lọc, đăng ký lại, không phát lại; cập nhật tiến độ trên luồng lệnh gọi (M4, M9) | Đã kiểm thử: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Chưa xây dựng: yêu cầu chỉ định TS hoặc Python | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| Bộ nhớ đệm riêng tư giữa các ngữ cảnh ủy quyền; `listChanged` chỉ vô hiệu hóa một lần (m5) | Đã kiểm thử: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Đã kiểm thử: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |

## Phần mở rộng

| Hành vi | Python | TypeScript | C# | Java | Rust | Go (tham chiếu) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Ổn định) có phương án dự phòng bằng văn bản | Chưa xây dựng | Đã kiểm thử: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| Tasks (Beta): chọn tham gia, thăm dò, `tasks/update`, hủy, ràng buộc bên gọi, khởi động lại (M6) | Đã kiểm thử: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Chưa xây dựng | Đã kiểm thử: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) với `ModelContextProtocol.Extensions.Tasks` | Dự kiến không được hỗ trợ: API hiện đại của Java SDK 2.2.0 không có Tasks | Chưa xây dựng | Chỉ tham chiếu |
| Thương lượng phần mở rộng có và không có phần mở rộng đó (m1) | Đã kiểm thử: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Chưa xây dựng | Đã kiểm thử: `SelfTest.cs` | Dự kiến không được hỗ trợ: không có phần mở rộng Java nào được kiểm thử | Chưa xây dựng | Chỉ tham chiếu |
| Sự kiện (Beta) tùy chọn | Đã kiểm thử: `test_events.py` | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| Ủy quyền do doanh nghiệp quản lý và thông tin xác thực client (Ổn định) | Đã kiểm thử: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Đã kiểm thử: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), chỉ hợp đồng cốt lõi | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |

## Giao vận, gateway và ủy quyền

| Hành vi | Python | TypeScript | C# | Java | Rust | Go (tham chiếu) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` khớp với phần thân; `400` với `-32020` (m4) | Đã kiểm thử: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Đã kiểm thử: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| Header được chiếu không bao giờ cấp quyền; từ chối phạm vi và nâng cấp xác thực | Đã kiểm thử: `test_gateway.py` | Đã kiểm thử: `gateway.test.ts` | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| Ngữ cảnh truy vết W3C xuyên suốt chặng trung gian (m2) | Đã kiểm thử: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Đã kiểm thử: `gateway.test.ts` | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| RFC 9207 `iss` kiểm tra trước yêu cầu token (m7) | Đã kiểm thử: `test_gateway.py` các bài kiểm thử nâng cấp xác thực; `test_enterprise_auth.py` | Đã kiểm thử: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |
| Ưu tiên CIMD, DCR làm phương án tương thích dự phòng (D4, m8) | Đã kiểm thử: `test_enterprise_auth.py` các bài kiểm thử đăng ký | Đã kiểm thử: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Chưa xây dựng | Chưa xây dựng | Chưa xây dựng | Chỉ tham chiếu |

## Quan sát từ xa

Vào **2026-12-05 lúc 01:47 UTC**, Python `mcp==2.3.0` đã quan sát endpoint Microsoft Learn công khai. Các
bản ghi có ghi ngày và cách tái hiện [riêng biệt hóa lần thăm dò hiện đại thất bại với kết nối cũ được chọn rõ ràng.](remote-observations/README.md)
Tài liệu này phân biệt lần thăm dò hiện đại thất bại với kết nối cũ được chọn rõ ràng.

| Hành vi từ xa | Bằng chứng và trạng thái |
| --- | --- |
| Tháng 7 `server/discover` | Đã quan sát thấy không được hỗ trợ: HTTP 200 trả về `-32601`. Client nghiêm ngặt đã từ chối hạ cấp; chưa xác lập được hỗ trợ trong tháng 7. |
| Khởi tạo và liệt kê danh mục kiểu cũ | Đã quan sát thấy: một kết nối riêng đã thương lượng **2025-06-18** và liệt kê ba công cụ công khai. Không gọi công cụ nào. |
| Ủy quyền, đăng ký nhận, phần mở rộng và thực thi công cụ | CHƯA XÁC MINH: chỉ có siêu dữ liệu; các năng lực được quảng bá chưa được kiểm tra. |
| Các endpoint Foundry Toolbox được lưu trữ | CHƯA XÁC MINH: không sử dụng endpoint dự án hoặc thông tin xác thực. [3.16](../16-foundry-toolbox/README.md) và [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) vẫn giữ các lưu ý hạn chế; client của chúng dùng fixture cục bộ trong CI. |
| Inspector, VS Code và các host tương tác khác | CHƯA XÁC MINH qua quan sát này: quan sát sử dụng client Python SDK, không phải các host đó. |

Các kiểm tra cục bộ `RemoteObservationTests` xác minh các bản ghi này mà không liên hệ
Microsoft Learn, bao gồm cả một khẳng định phủ định không chứng minh được khả năng hỗ trợ vào tháng 7
khả năng hỗ trợ. Một endpoint được lưu trữ có thể thay đổi độc lập với SDK của nó hoặc các
bản chụp này; đừng biến một quan sát thành cam kết về giao thức.

## Cách cập nhật trang này

1. Chỉ thêm hoặc thay đổi một ô khi có bài kiểm thử được CI của mẫu chạy, hoặc nêu rõ
   lý do CHƯA ĐƯỢC XÁC MINH.
2. Ghi lại ngày và các phiên bản SDK đã ghim mà bạn đã kiểm tra.
3. Nếu một SDK bổ sung tính năng trước đây được **Dự kiến không được hỗ trợ**, hãy thay đổi ô
   chỉ sau khi bài kiểm thử đạt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->