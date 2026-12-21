# Danh mục kiểm kê di trú MCP 2026-07-28

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ngày kiểm kê:** 2026-12-04.
**Mốc cơ sở:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Trạng thái:** kiểm kê với kết quả di trú ở tầng 1, xóa ở tầng 2 và mẫu ở tầng 3;
không phải chứng nhận hoàn tất trên toàn kho lưu trữ.
Tầng 1 (di trú) các kết quả được ghi lại trong
[Kết quả tầng 1](#layer-1-outcomes-migration-pr). Các lần xóa thực tế được ghi lại
trong [sổ theo dõi xóa](#removal-ledger) và
[Kết quả tầng 2](#layer-2-outcomes-removal-pr). Các ví dụ mới có thể chạy và
các thiếu sót còn lại được ghi lại trong [Kết quả tầng 3](#layer-3-outcomes-feature-pr).

## Phạm vi và phương pháp

Trước khi chỉnh sửa bất kỳ tệp nào trong kho lưu trữ, toàn bộ 13.887 đường dẫn được theo dõi đã được liệt kê.
Các tệp văn bản, bao gồm mọi bản dịch được theo dõi, đã được tìm kiếm các mẫu
về phiên bản, vòng đời, Roots, Sampling, Logging, truyền tải, Tasks và tiến trình
. Các tệp kê khai phụ thuộc được kiểm kê độc lập với kết quả khớp từ khóa.
Kiểm kê ghi nhận 77 tệp kê khai, 160 README mẫu hoặc mô-đun bài học tiếng Anh/hoặc README mẫu hay mô-đun
mục Markdown, 156 tệp tiếng Anh khớp với các thuật ngữ giao thức cũ hoặc mới và
2.896 tệp đã dịch khớp trong 55 thư mục ngôn ngữ.
Đây là số lượng tệp, không phải số lượng mẫu bị lỗi.

Các tìm kiếm bao gồm `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, kho lưu trữ phiên,
định tuyến cố định, `roots/list`, `list_roots`, `listRoots`, callback roots/thay đổi
thông báo, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, đăng ký nhận tài nguyên, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, và tiến trình từ máy khách đến máy chủ.
Tập phần mở rộng cũng bao gồm sổ tay, tập lệnh, tệp kê khai và tệp khóa.

Phần lớn các mẫu đã được chuyển đổi trong những thay đổi trước đây. Một từ khớp không phải là
bằng chứng về hành vi giao thức cũ. Ví dụ: các kiểm thử phủ định xác nhận rằng một
tiêu đề đã bị loại bỏ không còn xuất hiện; bài học Apps có một công cụ thông thường tên là `ping`; và Java
sử dụng `initialize` để tạo khóa. Không trường hợp nào trong số đó là cơ chế giữ kết nối của giao thức.

## Nguồn có thẩm quyền và những điểm khác biệt so với yêu cầu

Hãy đọc trước khi phân loại mẫu:

- [Nhật ký thay đổi cuối cùng](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Danh mục tính năng không còn được khuyến nghị](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Bài đăng blog về bản phát hành ứng viên](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Các nội dung không còn được khuyến nghị trong Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Bài học di trú hiện có](../01-CoreConcepts/mcp-2026-07-28.md)
- [Quy tắc phiên bản cuối cùng](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Quy tắc MRTR cuối cùng](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Phần mở rộng Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Nhóm tính năng được yêu cầu | Trạng thái đã xác minh và hệ quả triển khai |
| --- | --- |
| Bắt tay, tiêu đề phiên giao thức, cơ chế giữ kết nối của giao thức | Đã bị loại khỏi lõi hiện đại; giữ lại các kiểm thử phủ định và tài liệu tương thích có chủ đích, không giữ cách dùng đang được khuyến nghị. |
| Các khả năng Roots, Sampling, Logging | Không còn được khuyến nghị, nhưng chưa bị loại bỏ; thời điểm sớm nhất đủ điều kiện để loại bỏ là một bản sửa đổi vào hoặc sau 2027-07-28. Không đưa chúng vào ví dụ mới. |
| Phương án thay thế Sampling | Danh mục quy chuẩn khuyến nghị dùng trực tiếp các API của nhà cung cấp. MRTR thay đổi cách gửi payload Sampling vẫn còn không được khuyến nghị; điều đó không biến Sampling thành tính năng đang hoạt động và không còn bị khuyến nghị. Ưu tiên các ví dụ dùng trực tiếp nhà cung cấp hiện có. |
| Elicitation | Sử dụng MRTR. Các `inputRequests` giá trị cuối cùng chứa `method` và `params`; không sao chép cấu trúc `type`/`schema` đã lỗi thời trong bài đăng blog về bản phát hành ứng viên. |
| Phương án thay thế Roots | Sử dụng đối số công cụ tường minh, URI tài nguyên hoặc cấu hình máy chủ. Yêu cầu Roots được nhúng là hỗ trợ tương thích, không phải thiết kế mới được ưu tiên. |
| Siêu dữ liệu yêu cầu | Bắt buộc phải có phiên bản giao thức và các khả năng của máy khách; danh tính máy khách được KHUYẾN NGHỊ, không BẮT BUỘC. Hãy gửi danh tính trong các ví dụ này. Đây không phải xác thực. |
| Khám phá và định tuyến HTTP | Triển khai khám phá; phản ánh phương thức và phiên bản giao thức trong tiêu đề HTTP. `Mcp-Name` áp dụng cho các thao tác có tên, không áp dụng tùy tiện cho mọi RPC. |
| Kết quả và gợi ý bộ nhớ đệm | Kết quả lõi thông thường sử dụng `complete`; MRTR sử dụng `input_required`. Kết quả khám phá đã hoàn tất có thể được lưu vào bộ nhớ đệm/liệt kê/các kết quả đọc cần có `ttlMs` và `cacheScope`; không phải kết quả nào cũng có thể lưu vào bộ nhớ đệm. |
| Tasks | Phần mở rộng đưa vào `resultType: "task"`. Hãy giữ lại nó thay vì buộc mọi phản hồi phải `complete`lấy/cập nhật/hủy; các thao tác kết quả liệt kê đã bị loại bỏ/không phải là phương án thay thế. |
| Thông báo và truyền phát | Sử dụng đăng ký nhận thay đổi qua phản hồi POST có bật tham gia. Tiến trình đi từ máy chủ đến máy khách và thuộc phạm vi yêu cầu. Không có GET độc lập hoặc khả năng phát lại sự kiện/để tiếp tục. |
| Nhật ký | Ưu tiên ghi nhật ký của ngôn ngữ ra stderr và OpenTelemetry. Ghi nhật ký giao thức theo từng yêu cầu vẫn là hành vi tương thích không còn được khuyến nghị, không phải ví dụ về khả năng quan sát mới. |
| Ủy quyền và lược đồ | Xác thực issuer nếu có trước khi đổi mã; ràng buộc thông tin xác thực với issuer; ưu tiên CIMD/đăng ký trước thay vì DCR. Hãy sử dụng hỗ trợ JSON Schema 2020-12 thực tế, bao gồm tham chiếu cục bộ và xác thực có giới hạn. |
| Kiểm toán số kết quả khớp bằng không theo nghĩa đen | Không tương thích với các bản dịch được giữ lại, báo cáo di trú lịch sử bắt buộc/các chú thích, kiểm thử phủ định và payload tương thích được nhúng hợp lệ. Báo cáo số kết quả khớp thô và phân loại từng ngoại lệ; không xóa các kiểm thử hữu ích hoặc viết lại lịch sử để tạo ra con số không. |

Tuyên bố trong danh mục tính năng không còn được khuyến nghị rằng chưa có tính năng nào bị loại bỏ *theo
chính sách vòng đời* không phủ nhận các thay đổi gây lỗi tương thích trong nhật ký thay đổi.
Đặc tả cuối cùng, chứ không phải bài đăng blog lịch sử về bản phát hành ứng viên, là tài liệu chi phối.

## Hỗ trợ SDK

Đã kiểm tra ghi chú phát hành thay vì suy đoán khả năng hỗ trợ giao thức từ phiên bản chính
Phiên bản tối thiểu được hỗ trợ và mục tiêu/được ghim đã kiểm thử của kho lưu trữ là hai thứ riêng biệt.
Giữ lại các mục tiêu hiện tại theo yêu cầu của [AGENTS.md](../AGENTS.md), thay vì
hạ cấp các mẫu đã di trú xuống bản phát hành đầu tiên có hỗ trợ.
Không có mẫu nào là LEGACY chỉ vì thiếu trình biên dịch cục bộ hoặc bản sao gói.

| SDK | Bản hỗ trợ ổn định đầu tiên được xác lập qua bằng chứng phát hành | Mục tiêu hiện có của kho lưu trữ | Lưu ý |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Sử dụng `MCPServer` và phiên bản hiện đại `Client`; kiểm tra lưu lượng khám phá thực tế. |
| TypeScript/SDK JavaScript dạng mô-đun | [lõi 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) và các gói dạng mô-đun tương ứng | 2.4.0; bộ điều hợp Node 2.1.2 | Bộ điều hợp nguyên khối cũ/không phải mục tiêu. Các gói có phiên bản bộ điều hợp riêng. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Xác minh việc khám phá/và thương lượng theo từng yêu cầu, không chỉ kiểm tra tham chiếu gói. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Sử dụng `io.modelcontextprotocol.modern`. Ghi chú phát hành nêu rõ các phần mở rộng máy khách hiện đại vẫn chưa được hỗ trợ. |
| Spring AI | [Bản phát hành hỗ trợ đã xác minh 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Tường minh `MODERN` có trong các cấu hình máy chủ. Chưa xác định độc lập bản phát hành hỗ trợ sớm nhất. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` vẫn chọn vòng đời cũ; hãy dùng vòng đời khám phá tường minh. |
| Inspector | [Bản ổn định hiện tại 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Bản phát hành có các bản sửa lỗi bảo mật. Không thay bằng phiên bản mặc định cũ hơn từ kho mirror. |

## Kiểm kê mẫu và quyết định

Các đường dẫn có dấu ngoặc nhọn liệt kê các thư mục cùng cấp, không phải các dự án chưa được kiểm tra bổ sung.
`ok` có nghĩa là không xác định được cách dùng bị cấm nào đang hoạt động trong kiểm kê tĩnh; việc thực thi
vẫn **CHƯA ĐƯỢC XÁC MINH** cho đến khi được ghi lại bên dưới. Phiên bản SDK hỗ trợ không phải là
khẳng định rằng mọi phần mở rộng tùy chọn đều được triển khai. Các tệp kê khai kiểm thử dùng chung kế thừa
SDK của mẫu sở hữu chúng; ví dụ chỉ dùng SDK đám mây không phải là SDK máy chủ MCP.

| tệp/thư mục | bài học | ngôn ngữ/SDK | các tính năng được sử dụng | trạng thái (đã loại bỏ/không còn được khuyến nghị/được) | SDK có hỗ trợ 2026-07-28 không? (Có/Không + phiên bản) | quyết định (DI TRÚ / XÓA / DI SẢN / GIỮ) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Bảo mật | SDK TypeScript dạng mô-đun | HTTP hiện đại, CIMD, kiểm tra issuer, tương thích DCR tường minh | được | Có, 2.4.0 | GIỮ |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Máy chủ đầu tiên | C#, Spring AI, Python, Rust, TypeScript | Khám phá, công cụ, stdio/HTTP, siêu dữ liệu | được | Có, 2.4.0 / 2.1.0 với Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | GIỮ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Máy khách | C#, Java, Python, Rust, TypeScript | Khám phá hiện đại và các lời gọi máy tính | được | Có, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | GIỮ |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Danh sách máy khách | C#, Java, Python, TypeScript | Các ví dụ máy khách hiện đại được bộ kiểm thử bao quát | được | Có, phiên bản được ghim trong bộ kiểm thử sở hữu | GIỮ |
| `03-GettingStarted/02-client/client_example_rust.rs` | Danh sách máy khách mồ côi | Rust | Cũ `serve()` và đường dẫn máy tính cùng cấp không tồn tại | đã xóa | Có, rmcp 3.12.1 hỗ trợ phương án thay thế | XÓA: đã hoàn tất ở tầng 2; trùng với giải pháp Rust có thể chạy |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Máy khách mô hình | C#, Java, Python, Rust, TypeScript | Tích hợp trực tiếp nhà cung cấp và điều phối công cụ | được | Có, các tệp kê khai sở hữu sử dụng mục tiêu hiện tại | GIỮ |
| `03-GettingStarted/04-vscode/solution` | VS Code | Cấu hình máy chủ | Khởi chạy máy tính cục bộ | được | Có, tham chiếu các máy chủ hiện đại; hỗ trợ máy chủ là riêng biệt | GIỮ |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Truyền tải cục bộ hiện đại | được | Có, 2.4.0 / 2.3.0 | GIỮ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Máy chủ mô-đun hiện tại nhưng mô tả gói đã lỗi thời | được | Có, 2.4.0 | DI TRÚ: sửa nhãn đặc tả và xác minh tệp thực thi. **Đã hoàn tất ở tầng 1:** `package.json` mô tả hiện ghi 2026-07-28; đã xác minh bản dựng, giao thức stdio thô và Inspector 2.17.0 (xem kết quả) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP truyền phát | C#, Python | Tiến trình theo phạm vi yêu cầu và các lời gọi không trạng thái | được | Có, 2.4.0 / 2.3.0 | GIỮ |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP truyền phát | Java/Spring AI | Máy khách hiện đại, máy chủ MODERN, tiến trình | được | Có, 2.2.0 / Spring AI 2.1.0 | GIỮ |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP truyền phát | Rust | Khám phá tường minh, HTTP không trạng thái | được | Có, 3.12.1 | GIỮ |
| `03-GettingStarted/07-aitk/solution` | Bài tập bộ công cụ | Danh sách Python | Công cụ tính căn bậc hai | được | Có, giải pháp Python 2.3.0 được tham chiếu | GIỮ |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Máy chủ nâng cao | Python/TypeScript | Lược đồ và trình xử lý công cụ cấp thấp | được | Có, 2.3.0 / 2.4.0 | GIỮ |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Xác thực bearer cục bộ | Python/TypeScript | Điểm cuối hiện đại được bảo vệ | được | Có, 2.3.0 / 2.4.0 | GIỮ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Bài thực hành JWT | Thư viện JWT, không có SDK MCP | Bài tập xác minh token | được | Có thông qua các mẫu xác thực hiện đại đi kèm; không có phần phụ thuộc MCP độc lập | GIỮ |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Xác thực theo phạm vi | Python/TypeScript | Token truy cập JWT và công cụ hiện đại | được | Có, 2.3.0 / 2.4.0 | GIỮ |
| `03-GettingStarted/14-sampling/code/python` | Yêu cầu mô hình do máy khách sở hữu | Python | MRTR nhúng Sampling không còn được khuyến nghị, callback nhà cung cấp, so sánh với LLM trực tiếp | không còn được khuyến nghị | Có, 2.3.0; không phải ngoại lệ do SDK không hỗ trợ | XÓA: đã hoàn tất ở tầng 2; có giải pháp thay thế dùng trực tiếp nhà cung cấp và Elicitation được liên kết |
| `03-GettingStarted/14-sampling/solution/python` | Gán mô tả sản phẩm | Python | Cùng payload Sampling đã lỗi thời qua MRTR | đã lỗi thời | Y, 2.3.0 | XÓA: đã thực hiện ở lớp 2; các điểm học tập hữu ích được giữ lại trong ghi chú thay thế |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Tài nguyên giao diện người dùng, máy chủ lưu trữ được cách ly, lời gọi công cụ ứng dụng | ổn | Y, core 2.4.0; ext-apps 2.0.4 | GIỮ; phân biệt tên công cụ ứng dụng với RPC core đã bị xóa |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Trình khởi chạy Apps | Trình bao npm | Khởi chạy dự án con | ổn | Y thông qua manifest của dự án con | GIỮ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK của nhà cung cấp | Khám phá Toolbox trên dịch vụ bên ngoài | ổn | Y, MCP 2.3.0; chưa xác minh dịch vụ đang hoạt động | GIỮ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Máy tính | Cả sáu ngôn ngữ chính | Công cụ, khám phá, các phương thức truyền tải hiện đại | ổn | Y, các phiên bản đích hiện tại được ghim | GIỮ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Kiểm tra dùng chung | C#, Node, Python | Hành vi hiện đại tích cực và các xác nhận phương thức đã bị xóa không còn được hỗ trợ | ổn | Y, các phiên bản được ghim của mẫu sở hữu | CHUYỂN ĐỔI chỉ các bài kiểm tra gắn với những/mẫu đã bị xóa; giữ lại các xác nhận phủ định |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Triển khai thực tế | C#/Aspire | HTTP hiện đại và các mặc định dịch vụ | ổn | Y, MCP 2.4.0; các dự án hạ tầng không phụ thuộc MCP | GIỮ |
| `04-PracticalImplementation/samples/java/containerapp` | An toàn nội dung | Java/LangChain4j | Lời gọi công cụ hiện đại và nhà cung cấp an toàn bên ngoài | ổn | Y, đã cấu hình máy khách hiện đại; nhà cung cấp yêu cầu thông tin xác thực | GIỮ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Máy chủ thực tế | JavaScript, TypeScript, Python | Công cụ hiện đại/tài nguyên/prompt | ổn | Y, 2.4.0 / 2.3.0 | GIỮ |
| `04-PracticalImplementation/pagination` | Phân trang | Python | Liệt kê có giới hạn và con trỏ | ổn | Y, bộ kiểm thử Python dùng chung 2.3.0 | GIỮ |
| `05-AdvancedTopics/samples` và requirements gốc | Bộ nâng cao dùng chung | Python | Handle tường minh, elicitation MRTR, tiến độ, nhà cung cấp trực tiếp, truyền tải hàng đợi | ổn | Y, 2.3.0 | GIỮ; mở rộng phạm vi ngôn ngữ riêng |
| `05-AdvancedTopics/mcp-root-contexts` | Ngữ cảnh tường minh | Bộ dùng chung Python | Đối số tường minh/tài nguyên và handle được ủy quyền, không phải khả năng Roots | ổn | Y, 2.3.0 | GIỮ: đã là nội dung thay thế hữu ích |
| `05-AdvancedTopics/mcp-sampling` | Tạo nội dung trực tiếp từ nhà cung cấp | Bộ dùng chung Python | API Responses của nhà cung cấp, không phải Sampling của giao thức | ổn | Y, 2.3.0 | GIỮ: phương án thay thế được registry khuyến nghị |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Máy chủ hiện đại được bảo vệ | ổn | Y, 2.2.0 / 2.1.0 | GIỮ |
| `05-AdvancedTopics/web-search-mcp` | Tìm kiếm web | Bộ dùng chung Python | Công cụ tìm kiếm và lời gọi trực tiếp đến nhà cung cấp | ổn | Y, 2.3.0 | GIỮ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Tích hợp tác nhân | Python/notebook | Cầu nối MCP cục bộ và ranh giới đám mây | ổn | Y, phiên bản dùng chung được ghim ở 2.3.0; chưa xác minh dịch vụ đang hoạt động | GIỮ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Tác nhân được lưu trữ | Nhà cung cấp/SDK tác nhân | Phê duyệt Toolbox bên ngoài và tìm kiếm công cụ | ổn | Không có SDK máy chủ MCP trực tiếp; chưa xác minh giao thức bên ngoài | GIỮ, nêu rõ các lưu ý về phiên bản dịch vụ |
| `06-CommunityContributions/samples/python` | Đóng góp CSV | Python | Công cụ hiện đại và đầu vào CSV có giới hạn | ổn | Y, 2.3.0 | GIỮ |
| `07-LessonsfromEarlyAdoption/samples/python` | Các tình huống áp dụng sớm | Python | Công cụ hiện đại và bài kiểm tra tách biệt nhà cung cấp | ổn | Y, 2.3.0 | GIỮ |
| `08-BestPractices/samples/python` | Các phương pháp hay nhất | Python | Xác thực công cụ, hành vi có giới hạn, metadata hiện đại | ổn | Y, 2.3.0 | GIỮ |
| `08-BestPractices/reliability-sidecars/python` | Sidecar độ tin cậy | Python, không phụ thuộc MCP | Thử lại và tính lũy đẳng ở cấp ứng dụng | ổn | Không có SDK wire; có thể dùng cùng các máy chủ hiện đại | GIỮ |
| `09-CaseStudy/docs-mcp/solution/python` | Truy xuất tài liệu | Python | Công cụ tài liệu hiện đại và kế hoạch học tập | ổn | Y, 2.3.0 | GIỮ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Tài liệu trình biên tập | Cấu hình máy chủ lưu trữ | Máy chủ bên ngoài trong VS Code | ổn | Máy chủ lưu trữ bên ngoài/chưa xác minh hành vi máy chủ | GIỮ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` và pyproject gốc | Phòng thực hành quy trình | Python | Trình duyệt/thời tiết/Công cụ GitHub, khám phá, phê duyệt tường minh | ổn | Y, 2.3.0 | GIỮ |
| `11-MCPServerHandsOnLabs/solution` và requirements-test | Cơ sở dữ liệu/Phòng thực hành RAG | Python | Công cụ hiện đại, MRTR, lời gọi ghi nhật ký giao thức đã lỗi thời | đã lỗi thời | Y, 2.3.0 | CHUYỂN việc ghi log sang stderr và cập nhật các kiểm tra phụ thuộc/tài liệu. **Đã xong ở lớp 1:** `sales_summary` ghi log vào stderr thông qua `logging`; kiểm thử wire, năm README phòng thực hành và `VALIDATION.md` đã cập nhật (xem kết quả) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Văn xuôi bài học tiếng Anh | Chương trình học | Tài liệu và đoạn mã nội tuyến | Giải thích hiện tại cùng các tham chiếu/đến việc ngừng hỗ trợ trong lịch sử | ổn | Áp dụng bảng SDK sở hữu cho các đoạn mã | CHUYỂN ĐỔI các khuyến nghị còn lại/chỉ điều hướng; giữ nguyên các cảnh báo chính xác |
| `01-CoreConcepts/mcp-2026-07-28.md` | Có gì thay đổi | So sánh lịch sử | Ví dụ wire trước đây/và sau này có chủ ý | ổn | Không phải mẫu cũ có thể chạy được | GIỮ; tuyệt đối không xóa |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Bằng chứng lịch sử | Tài liệu | Các bản sửa đổi trước đây và hạn chế đã ghi nhận | ổn | Không phải mẫu có thể chạy | GIỮ lịch sử; bổ sung kết quả hiện tại |
| `translations/**`, `translated_images/**` | Chương trình học được tạo tự động | Các bản sao được tạo tự động | Tham chiếu giao thức cũ, bao gồm cả các bài học tiếng Anh đã bị xóa | đã lỗi thời/tham chiếu đã bị xóa | Không suy ra mức hỗ trợ SDK từ văn xuôi đã dịch | GIỮ nguyên trạng; tạo lại từ các nguồn tiếng Anh bị ảnh hưởng |

Không có mẫu LEGACY nào được xác nhận là dùng SDK không được hỗ trợ trong danh mục ban đầu này.
Đừng gắn nhãn legacy sai cho một SDK có khả năng hiện đại chỉ vì quá trình thực thi thất bại
trên máy này. Tính năng không được hỗ trợ thuộc về bảng khoảng trống.

## Sổ theo dõi nội dung bị xóa

Lớp 2 xóa các tệp sau khỏi nền tảng lớp 1. Các đường dẫn dưới đây là
bản ghi lịch sử, không phải liên kết tới các tệp không còn tồn tại. Bài học
có gì thay đổi được bảo vệ và các bản dịch được tạo tự động không bị thay đổi.

| Khu vực thực sự bị xóa hoặc được giữ lại | Lý do | Nội dung thay thế |
| --- | --- | --- |
| XÓA `03-GettingStarted/02-client/client_example_rust.rs` | Vòng đời cũ; trùng lặp với máy khách Rust hiện đại có thể chạy và không có manifest riêng/để chạy kiểm thử; tham chiếu đến máy chủ cùng cấp không tồn tại | [Giải pháp Rust hiện đại](../03-GettingStarted/02-client/solution/rust/README.md); bài học máy khách vẫn giữ liên kết đó và bổ sung ghi chú thay thế |
| XÓA `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Truyền tải MRTR hiện đại nhưng Sampling vẫn không được khuyến nghị; phần so sánh với nhà cung cấp trực tiếp trùng lặp nội dung hướng dẫn tạo nội dung hiện có | [Máy khách mô hình dùng nhà cung cấp trực tiếp](../03-GettingStarted/03-llm-client/README.md), [tạo nội dung trực tiếp](../05-AdvancedTopics/mcp-sampling/README.md), và [elicitation MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| XÓA `03-GettingStarted/14-sampling/solution/README.md` và `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Bài tập sản phẩm lặp lại cùng khả năng đã lỗi thời và phụ thuộc vào trình trợ giúp nhà cung cấp đã bị xóa | [Ghi chú thay thế bài học](../03-GettingStarted/14-sampling/README.md); không có bài tập trùng lặp hay liên kết mẫu tương lai bị hỏng |
| XÓA các phần hướng dẫn và đoạn mã khỏi `03-GettingStarted/14-sampling/README.md` | Văn bản cũ đã trình bày sai rằng MRTR khiến Sampling trở thành tính năng hiện hành | Ghi chú thay thế ngắn tại tuyến hiện có, cùng các liên kết đến elicitation hiện hành/trực tiếp từ nhà cung cấp và thông báo ngừng hỗ trợ chính thức/trong changelog |
| XÓA `03-GettingStarted/tests/python/test_sampling.py`; chỉ thay thế các kiểm tra bảo vệ không phụ thuộc vào khả năng | Danh mục riêng cho mẫu/các kiểm tra nhà cung cấp không còn mẫu sở hữu; xóa phần bảo vệ tiếp nối không liên quan sẽ làm giảm phạm vi kiểm thử | [Bộ kiểm thử elicitation chỉ dùng để kiểm thử](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Kiểm thử hồi quy MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), và các kiểm thử hiện có cho [nhà cung cấp trực tiếp](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` giữ nguyên ràng buộc chủ thể đã xác thực |
| Roots độc lập/Tên thư mục bài học Sampling trong Module 05 | Không phải ứng viên xóa: nội dung đã hướng dẫn ngữ cảnh tường minh/API trực tiếp | Giữ các nội dung thay thế hiện tại và làm rõ ghi chú ngừng hỗ trợ |
| Tên công cụ ứng dụng Apps `ping` | Không phải RPC core đã bị xóa; tên thông thường `tools/call` do ứng dụng tự định nghĩa | Giữ chức năng Apps; chỉ làm rõ hoặc đổi tên nếu cần để tránh nhầm lẫn |

Đã xóa tổng cộng 15 tệp: danh sách Rust, 13 tệp mã/tài liệu
của bài học 14 và tệp kiểm thử Sampling. Tuyến bài học vẫn còn dưới dạng ghi chú ngắn.
Không thay đổi phiên bản SDK; việc xóa hai manifest lỗi thời không phải là nâng phiên bản.

Các sửa chữa điều hướng đến bao gồm nội dung gốc `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, bài học máy khách và máy chủ nâng cao, Apps
điều hướng, tài liệu kiểm thử Python dùng chung và mục `changelog.md`
hiện tại. Các đề cập trong lịch sử kiểm tra/đường dẫn vẫn là lịch sử, không phải liên kết hay chỉ dẫn đang hoạt động
. `.github/samples.json` không còn đăng ký cả hai
mẫu đã xóa, các kiểm tra đoạn mã tài liệu không còn yêu cầu khối mã Python
trong ghi chú thay thế, và các kiểm thử hồi quy lựa chọn CI từ chối các thư mục gốc đã nghỉ.

Tính toàn vẹn của phần tiếp nối, thời hạn hết hiệu lực, ràng buộc/với bên gọi yêu cầu và phát lại giống hệt
vẫn được kiểm thử thông qua elicitation SDK thực. Bộ kiểm thử chỉ dùng để kiểm thử không phải là một
mẫu thiếu sót mới, hệ thống phê duyệt sản xuất hay phương án thay thế cho lớp 3.

## Bản đồ chương trình học

Ngôn ngữ mô tả mã nguồn có thể chạy hoặc các đoạn mã được minh họa, không phải bản dịch.
Module 03 thường hỗ trợ Python, TypeScript, C#, Java và Rust; máy tính JavaScript
cũng là một ví dụ chính thức. Module 05 chủ yếu dùng Python cùng với Java
OAuth và Python/C# cho các tác nhân được lưu trữ. Việc thiếu ngôn ngữ bên dưới không có nghĩa là SDK bị lỗi.

| Module/bài học | Khái niệm | Ngôn ngữ hoặc hình thức |
| --- | --- | --- |
| 00 Giới thiệu; bảng thuật ngữ | Máy chủ lưu trữ, máy khách, máy chủ, thuật ngữ | Khái niệm |
| 01 Khái niệm cốt lõi; có gì thay đổi | Công cụ/tài nguyên/prompt, metadata, khám phá, khác biệt lịch sử | Python, JavaScript, C#, đoạn mã Java; sơ đồ chuyển đổi |
| 02 Bảo mật; biện pháp kiểm soát bảo mật; trang phương pháp hay nhất và tham khảo nhanh | Ranh giới ủy quyền, chèn prompt, độ tin cậy, phạm vi quyền | Khái niệm, mẫu CIMD bằng TypeScript |
| 02 Azure Content Safety và hướng dẫn triển khai | Ranh giới an toàn của nhà cung cấp | Khái niệm liên kết với các mẫu thực hành |
| 03.01 Máy chủ đầu tiên | Công cụ và phương thức truyền tải | Python, TypeScript, C#, Java, Rust |
| 03.02 Máy khách | Khám phá, liệt kê công cụ/gọi | Python, TypeScript, C#, Java, Rust |
| 03.03 Máy khách LLM | Tích hợp nhà cung cấp trực tiếp do máy khách quản lý | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Cấu hình máy chủ lưu trữ | JSON và liên kết tới máy chủ có thể chạy |
| 03.05 Stdio | Truyền tải tiến trình cục bộ, tuân thủ kỷ luật stderr | Python, TypeScript, C# |
| 03.06 HTTP truyền phát | HTTP phi trạng thái, tiến độ theo phạm vi yêu cầu | Python, C#, Java, Rust |
| 03.07 Bộ công cụ | Máy chủ lưu trữ/thử nghiệm mô hình | Bài tập Python và hướng dẫn máy chủ lưu trữ |
| 03.08 Kiểm thử | Xác nhận wire và mô phỏng nhà cung cấp | Bộ kiểm thử Python, Node, C dùng chung#, Java, Rust |
| 03.09 Triển khai | Triển khai phi trạng thái và ủy quyền | Khái niệm |
| 03.10 Nâng cao | Công cụ cấp thấp và xác thực | Python, TypeScript |
| 03.11 Xác thực đơn giản | Bearer/JWT access token, phạm vi quyền | Python, TypeScript |
| 03.12 Máy chủ lưu trữ | Cấu hình riêng cho máy chủ lưu trữ | JSON và hướng dẫn |
| 03.13 Inspector | Khám phá công cụ, thực thi, gỡ lỗi | Lệnh Inspector |
| 03.14 Ghi chú thay thế Sampling | Tham chiếu đến nhà cung cấp trực tiếp và elicitation; hướng dẫn Sampling đã lỗi thời bị xóa ở lớp 2 | Chỉ tham khảo; không có bản minh họa Sampling có thể chạy |
| 03.15 Apps | Tài nguyên giao diện người dùng, công cụ, máy chủ lưu trữ được cách ly | Chỉ TypeScript |
| 03.16 Foundry Toolbox | Công cụ Toolbox bên ngoài | Python; cần đám mây |
| 03.17 Core phi trạng thái | Khám phá, metadata, handle tường minh, trình lắng nghe luân phiên, gợi ý bộ nhớ đệm riêng tư | Python, TypeScript, C# |
| 03.18 Đầu vào nhiều lượt trao đổi | Elicitation, quyết định của người dùng, trạng thái được bảo vệ, ID thử lại, giới hạn phát lại | Python, TypeScript, C# |
| 03 Máy tính | Triển khai công cụ, lỗi, kiểm tra wire hiện đại | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Triển khai thực tế; phân trang | Công cụ/tài nguyên/prompt, an toàn nội dung, triển khai, phân trang | Python, TypeScript, JavaScript, C#, Java; phân trang bằng Python |
| 05.01 Tích hợp | Ranh giới nhà cung cấp | Python dùng chung |
| 05.02 Đa phương thức | Hình ảnh có kiểu/âm thanh/nội dung văn bản | Python dùng chung |
| 05.03 OAuth | MCP hiện đại được bảo vệ bằng OAuth | Java/Spring AI |
| 05.04 Ngữ cảnh tường minh | Đối số trong danh sách cho phép, URI tài nguyên, handle hết hạn | Python dùng chung |
| 05.05 Định tuyến | Định tuyến ở cấp ứng dụng; hướng dẫn về header | Python dùng chung; không có cổng header có thể chạy |
| 05.06 Tạo nội dung trực tiếp | API nhà cung cấp trực tiếp, ngân sách, xử lý lỗi | Python dùng chung |
| 05.07 Mở rộng quy mô | Bản sao và trạng thái ứng dụng | Mang tính khái niệm; không có ví dụ round-robin có thể chạy |
| 05.08 Bảo mật | Ủy quyền theo từng thao tác | Liên kết và hướng dẫn Python |
| 05.09 Tìm kiếm trên web | Công cụ dựa trên nhà cung cấp | Python |
| 05.10 Truyền phát thời gian thực | Tiến độ có giới hạn/hủy | Python dùng chung; không có ví dụ đăng ký có thể chạy |
| 05.11 Tìm kiếm thời gian thực | Truy vấn nhận biết ngữ cảnh | Python dùng chung |
| 05.12 Entra | Danh tính và ủy quyền | Hướng dẫn; ranh giới đám mây |
| 05.13 Tích hợp tác nhân Foundry | Cầu nối MCP và cô lập nhà cung cấp | Python/sổ tay |
| 05.14 Thiết kế ngữ cảnh | Ngân sách ngữ cảnh và truy xuất | Python dùng chung |
| 05.15 Truyền tải tùy chỉnh | Hàng đợi trong tiến trình mang thông điệp MCP thực tế | Python |
| 05.16 Tính năng giao thức | Khám phá, yêu cầu thông tin MRTR, tiến độ, gợi ý bộ nhớ đệm | Python dùng chung |
| 05.17 Tác nhân đối kháng | Công cụ dùng chung, vai trò suy luận đối lập | Python dùng chung |
| 05.18 Tác nhân được lưu trữ | Khám phá hộp công cụ, phê duyệt, tìm kiếm công cụ | Python, C#; cần có đám mây |
| 06 Cộng đồng | Thiết kế đóng góp và công cụ CSV có giới hạn | Python |
| 07 Áp dụng sớm; máy chủ Microsoft | Đánh đổi theo kịch bản và ranh giới máy chủ/dịch vụ | Kịch bản Python và hướng dẫn khái niệm |
| 08 Thực tiễn tốt nhất; sidecar độ tin cậy | Xác thực, thử lại, tính lũy đẳng, hủy | Python |
| 09 Chỉ mục nghiên cứu tình huống | Mẫu triển khai thực tế và lưu ý | Mang tính khái niệm |
| 09 Azure DevOps/YouTube | Tự động hóa bên ngoài và phê duyệt thao tác ghi | Mang tính khái niệm/bên ngoài |
| 09 API Management | Cổng kết nối API-thành-công-cụ | Bên ngoài/hướng dẫn đám mây |
| 09 Docs MCP, kịch bản 1-3 | Truy xuất, kế hoạch học tập, tích hợp trình soạn thảo | Python và cấu hình máy chủ |
| 09 Publora | Xuất bản từ xa và ủy quyền | Hướng dẫn dịch vụ bên ngoài |
| 09 Tác nhân du lịch | Điều phối tác nhân | Hướng dẫn mẫu bên ngoài |
| 10 Bài thực hành 1 | Mô hình và máy chủ | Cấu hình bộ công cụ |
| 10 Bài thực hành 2 | Công cụ trình duyệt và ứng dụng khách mô hình | Python |
| 10 Bài thực hành 3 | Máy chủ thời tiết và Inspector | Python |
| 10 Bài thực hành 4 | GitHub được ủy quyền/Tự động hóa VS Code | Python |
| 11.00 Giới thiệu | Tích hợp cơ sở dữ liệu | Giải pháp bán lẻ dùng chung bằng Python |
| 11.01 Kiến trúc | Kho lưu trữ/ranh giới nhà cung cấp | Giải pháp bán lẻ dùng chung bằng Python |
| 11.02 Bảo mật | Ủy quyền cửa hàng và phân vùng khách hàng | Giải pháp bán lẻ dùng chung bằng Python |
| 11.03 Thiết lập | Phụ thuộc và dịch vụ cục bộ | Python, SQL, container |
| 11.04 Cơ sở dữ liệu | Lược đồ, bảo mật hàng, vector | SQL |
| 11.05 Máy chủ MCP | Vòng đời hiện đại và MRTR | Python |
| 11.06 Công cụ | Truy vấn bán lẻ có giới hạn | Python |
| 11.07 Tìm kiếm ngữ nghĩa | Ranh giới nhúng và truy xuất | Python, PostgreSQL/pgvector |
| 11.08 Kiểm thử | Tích hợp giao thức và cơ sở dữ liệu | Python |
| 11.09 VS Code | Cấu hình máy chủ cục bộ | JSON |
| 11.10 Triển khai | Ranh giới từ xa được bảo vệ | Hướng dẫn; mẫu cục bộ dùng stdio |
| 11.11 Giám sát | Nhật ký ứng dụng và số liệu | Python; cần chuyển đổi ghi nhật ký giao thức |
| 11.12 Thực tiễn tốt nhất | Ủy quyền, xử lý lỗi, vận hành | Giải pháp dùng chung bằng Python |
| 12 Công cụ; 12.01 Ứng dụng Copilot | Thiết lập máy chủ và phê duyệt công cụ | Cấu hình và hướng dẫn |

## Phân tích khoảng trống

P1 là máy chủ cốt lõi/tính đúng đắn của ứng dụng khách và thay thế nội dung hướng dẫn đã bị loại bỏ.
P2 là các phần mở rộng tùy chọn, chiều sâu vận hành và bổ sung tương đương ngôn ngữ.
P3 là tài liệu sư phạm bổ trợ. Các lộ trình đề xuất không phải liên kết cho đến khi chúng tồn tại.
Tìm kiếm trên toàn bộ kho mã nguồn không phát hiện ví dụ có thể chạy rõ ràng về `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, hoặc JSON Schema `2020-12` bài thực hành.
SDK hỗ trợ ngầm không đồng nghĩa với bài học thực hành tính năng đó.

| khái niệm | đã được đề cập hiện nay? (ở đâu) | khoảng trống | mẫu đề xuất | mô-đun đích | ngôn ngữ | mức ưu tiên (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Yêu cầu không trạng thái và handle tường minh | [03.17](../03-GettingStarted/17-stateless-core/README.md), được bổ sung ở lớp 3 | Đã hoàn tất cho ba ngôn ngữ; lưu trữ phân tán vẫn nằm ngoài phạm vi | Kho ứng dụng dùng chung, handle giỏ hàng tường minh, hai trình lắng nghe, không cần ghim phiên | 03 | Python, TypeScript, C# | P1 |
| Khám phá và chọn phiên bản | [03.17](../03-GettingStarted/17-stateless-core/README.md), được bổ sung ở lớp 3 | Đã hoàn tất cho ba ngôn ngữ; các phiên bản Python chính xác đã được xác minh trong CI | Khám phá STDIO thực tế, lỗi phiên bản mở không được hỗ trợ, khôi phục HTTP, chỉ dùng ứng dụng khách SDK hiện đại | 03 | Python, TypeScript, C# | P1 |
| Yêu cầu thông tin MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), được bổ sung ở lớp 3 | Đã hoàn tất cho ba ngôn ngữ; các phiên bản Python chính xác đã được xác minh trong CI | Thông tin đầu vào không nhạy cảm của người dùng, chấp nhận/từ chối/hủy, trạng thái được bảo vệ, phản hồi chính xác và ID mới | 03 | Python, TypeScript, C# | P1 |
| Thay thế Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), được bổ sung ở lớp 3 | Đã hoàn tất cho ba ngôn ngữ | Khóa tài liệu trong danh sách cho phép dưới dạng đối số thông thường; không có đường dẫn tùy ý hoặc khả năng Roots | 03 | Python, TypeScript, C# | P1 |
| Thay thế Sampling | Ứng dụng khách nhà cung cấp trực tiếp trong 03.03; tạo sinh trong 05.06; [ghi chú thay thế](../03-GettingStarted/14-sampling/README.md) | Đã hoàn tất nhờ tái sử dụng và liên kết ngữ cảnh đầu vào người dùng đa ngôn ngữ mới/ngữ cảnh | Không có mẫu payload Sampling trùng lặp; MRTR không làm Sampling hết bị đánh dấu không dùng nữa | 03 và 05 | Ứng dụng khách Python, TypeScript, C hiện có#, Java, Rust | P1 |
| Đăng ký thay đổi | Nội dung mô tả trong bài học giao thức/truyền phát | Không có luồng tham gia tự nguyện có thể chạy, xác nhận, gắn thẻ thông báo, dọn dẹp khi ngắt kết nối | `mcp-subscriptions` | 05 | Python, TypeScript, C# sau khi xác minh mã nguồn | P2 |
| Phần mở rộng Tasks | Nội dung mô tả trong bài học khái niệm cốt lõi và chuyển đổi | Không có vòng đời tác vụ bền vững có thể chạy:/lấy/cập nhật/hủy | `mcp-tasks` với thương lượng phần mở rộng tường minh và lỗi trạng thái cuối | 05 | Python, TypeScript, C# sau khi xác minh mã nguồn; đã xác nhận khoảng trống phần mở rộng ứng dụng khách hiện đại Java 2.2 | P2 |
| MCP Apps | Máy chủ TypeScript có thể chạy/máy chủ trong 03.15 | Python/C# tương đương và ma trận máy chủ | Mở rộng bài học hiện có, không tạo bản sao TypeScript khác | 03.15 | Python, C# chỉ khi API SDK phần mở rộng đã được xác minh | P2 |
| Phạm vi bộ nhớ đệm và tiêu đề định tuyến | [03.17](../03-GettingStarted/17-stateless-core/README.md) kiểm tra cổng và giao thức | Tính nhất quán của tiêu đề/đã bao quát gợi ý riêng tư TTL bằng không; việc cô lập khi trúng bộ nhớ đệm vẫn được hoãn | Không triển khai bộ nhớ đệm hoặc tuyên bố đã kiểm thử tái sử dụng bộ nhớ đệm | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry và stderr | Logger stderr và nội dung mô tả giám sát | Không có bài thực hành truyền tiếp ngữ cảnh trace; hệ thống bán lẻ vẫn phát nhật ký giao thức đã lỗi thời | `mcp-observability`, tường minh `_meta` ngữ cảnh cùng với thu thập stderr | 05 | Python, TypeScript, C# sau khi xác minh mã nguồn | P2 |
| Tăng cường bảo mật ủy quyền | Mẫu CIMD TypeScript và kiểm thử issuer | Bổ sung tương đương cho các ngôn ngữ khác; không thể mặc định là đã kiểm thử dịch vụ xác thực bên ngoài | Mở rộng bài học xác thực hiện có thay vì tạo bản sao | 02 | Python, C# sau khi xác minh hỗ trợ SDK xác thực | P2 |
| JSON Schema 2020-12 đầy đủ | Các lược đồ được tạo thông thường | Không có minh họa tập trung về `$defs`/`$ref`/tổ hợp và đầu ra không phải đối tượng | `mcp-json-schema` với phân giải tham chiếu chỉ cục bộ và giới hạn xác thực | 05 | Python, TypeScript, C# sau khi xác minh mã nguồn | P2 |
| Trước/sau khi chuyển đổi | Bài học 01 có bảo vệ về những thay đổi | Không có bản so sánh chuyển đổi song song có thể chạy | Thêm bản diff có chú thích vào bài học hiện có sau khi các ví dụ thay thế được kiểm chứng | 01 | Ưu tiên Python; không khôi phục các khuyến nghị cũ | P3 |

## Kế hoạch xác minh và bằng chứng

**Đã hoàn tất kiểm kê:** quét toàn bộ tệp được theo dõi, manifest SDK, bản đồ chủ đề tiếng Anh,
đối chiếu thông số kỹ thuật chính thức và kiểm tra hỗ trợ trong ghi chú phát hành.
**Bằng chứng thực thi lớp 1:** được ghi lại trong
[Kết quả lớp 1](#layer-1-outcomes-migration-pr). Các mẫu không được lớp 1
thay đổi thì không được chạy lại, và các tuyên bố kiểm thử kho mã trước đây không phải
bằng chứng mới.

Khảo sát môi trường ban đầu chỉ tìm thấy trình khởi chạy Python của Windows Store, không có
lệnh Node/npm/Java/Maven/hoặc Rust trong PATH, và một trình khởi chạy .NET nhưng không có
SDK nào được báo cáo đã cài đặt. Lần thử kiểm kê Python không khởi chạy tiến trình Python và
đã dừng; bản kiểm kê hoàn tất dùng PowerShell/thay cho .NET.
Thử cấp phát công cụ trong môi trường cô lập sau khi gặp lỗi thiếu công cụ cụ thể, mà không
thay đổi cài đặt máy dùng chung. Không quy lỗi runtime không khả dụng cho
sandbox hoặc gán nhãn sai cho mẫu là LEGACY.

Với mỗi mẫu mới hoặc đã thay đổi, hãy ghi lại:/SDK, runtime chính xác,/lệnh build,/lệnh kiểm thử,
mã thoát, lỗi phiên bản giao thức, metadata yêu cầu,/gợi ý bộ nhớ đệm, `resultType`, các tính năng được cung cấp,
và kết quả Inspector 2.17.0. Coi cảnh báo về tính năng không dùng nữa là lỗi.
Đối với HTTP thô, hãy xác thực các tiêu đề bắt buộc và việc không có trạng thái phiên giao thức.
Chỉ mô phỏng ranh giới nhà cung cấp trong kiểm thử; báo cáo riêng các kiểm tra với nhà cung cấp thực tế.
Dọn dẹp mọi tiến trình được khởi chạy để xác minh.

Chạy xác thực đích liên kết và fragment cục bộ trên tiếng Anh và các bản dịch,
phân biệt lỗi bản dịch có từ trước với hồi quy. Không thể sửa thủ công các tệp
bản dịch. Tình trạng khả dụng của liên kết ngoài là một kiểm tra mạng riêng;
grep Markdown chỉ kiểm tra cú pháp không phải là công cụ kiểm tra liên kết.
Không tuyên bố không có liên kết hỏng khi vẫn còn hạng mục chưa kiểm tra hoặc còn lỗi.

## Kết quả lớp 1 (PR chuyển đổi)

Ngày: 2026-12-04. Nhánh `leestott-migrate-samples-mcp-2026-07-28`.

### Các thay đổi đã thực hiện

| Đường dẫn | Thay đổi | Lý do |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` nhật ký `sales_summary row_count=<n>` thông qua Python `logging` (stderr) thay vì `ctx.session.send_log_message` | Khả năng Logging của giao thức đã bị đánh dấu không dùng nữa vào 2026-07-28; helper SDK phát sinh `MCPDeprecationWarning` (4 cảnh báo trong lần chạy cơ sở) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Các lệnh gọi `logging.basicConfig(level=logging.INFO)` trong điểm vào máy chủ kiểm thử | Đảm bảo dòng stderr có thể quan sát được trong kiểm thử giao thức |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture thu thập stderr; `test_wire_mrtr_and_stderr_logging` xác nhận không có `notifications/message` ngay cả khi có `io.modelcontextprotocol/logLevel: info`, xác nhận dòng stderr và xác nhận lần thử lại không gửi thông báo nhật ký | Thay thế xác nhận rằng có thông báo nhật ký giao thức đến |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Văn bản bài học hiện nêu rằng nhật ký vận hành được ghi vào stderr và không phát thông báo nhật ký giao thức; `08-Testing` hiển thị một lệnh `-W error` pytest | Giữ cho bài học tiếng Anh nhất quán với mã nguồn |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Các hàng đã cập nhật cùng tiểu mục "xác minh lại ngày 2026-12-04" | Ghi lại sai lệch và bằng chứng |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` ghi là 2026-07-28 (đáng lẽ là 2025-11-25) | Nhãn đã cũ; mã nguồn vốn đã dùng `serveStdio` với `legacy: "reject"` |
| `changelog.md` | Mục mới "December 4, 2026" | Quy ước của kho mã cho các thay đổi quan trọng |

### Nâng phiên bản SDK

Không có. Mọi manifest đều đã khớp với phiên bản mục tiêu trong AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 với bộ điều hợp Node 2.1.2, C# 2.4.0 trên net10.0, SDK Java
2.2.0 với Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Các phiên bản hỗ trợ tối thiểu trong bảng SDK phía trên được báo cáo riêng và không có phiên bản nào bị hạ cấp.
ở trên được báo cáo riêng và không có phiên bản nào bị hạ cấp.

### Đã xác minh điểm vào (đánh giá tĩnh, không cần thay đổi)

| Khu vực | Bằng chứng | Kết quả |
| --- | --- | --- |
| TypeScript/ứng dụng khách JavaScript | `versionNegotiation` được ghim ở 2026-07-28 | Hiện đại; không thay đổi |
| TypeScript/máy chủ stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Hiện đại; không thay đổi |
| TypeScript/máy chủ HTTP JavaScript | `createMcpHandler` truyền tải theo từng yêu cầu | Hiện đại; không thay đổi |
| C# | Mọi ứng dụng khách đều đặt `McpClientOptions { ProtocolVersion = "2026-07-28" }`; máy chủ HTTP dùng `WithHttpTransport(o => o.Stateless = true)` | Hiện đại; không thay đổi |
| Java | Mọi import đều là `io.modelcontextprotocol.modern.*`; máy chủ Spring AI chọn `MODERN` | Hiện đại; không thay đổi |
| Máy chủ stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Chúng gọi `.serve(stdio())` nhưng ghi đè `supported_protocol_versions()` thành `[V_2026_07_28]` chỉ. Trong rmcp 3.12.1, `serve_server_with_ct_inner` trả lời `server/discover`, chấp nhận yêu cầu đầu tiên có `_meta`nội dung nhúng đầy đủ, và từ chối `initialize` vì `negotiate_protocol_version` không tìm thấy phiên bản nào có bắt tay. Lưu ý kiểm kê về `serve()` áp dụng ở phía ứng dụng khách. | Theo đọc mã nguồn thì hiện đại; **CHƯA XÁC MINH bằng thực thi** (chưa cấp phát bộ công cụ Rust; không có tệp Rust nào bị thay đổi) |
| Python `docs_client.py` | Mặc định là `PROTOCOL_VERSION` với một `send_discover`; `--legacy-server` chỉ bật khi chỉ định rõ một điểm cuối bên ngoài, in thông báo ra stderr và bị từ chối đối với bản demo đi kèm | Tùy chọn tương thích có chủ ý; không thay đổi |
| Python `ClientSession(*streams)` trong `05-AdvancedTopics/samples/queue_transport.py` | Chạy với `python -W error`: quá trình khám phá liệt kê ngày 2026-07-28, `tools/list` và `tools/call` thành công, mã thoát 0 | Hiện đại; không thay đổi |
| Mồ côi `client_example_rust.rs`, các thư mục lấy mẫu lesson-14 | Không bị động đến | Thuộc lớp loại bỏ |

### Bằng chứng xác thực

Các môi trường chạy trên máy chủ được cấp trong một thư mục phiên biệt lập; không có môi trường dùng chung nào
bị thay đổi. Python 3.13.17 (gói NuGet chính thức), Node 26.14.0
(đã được xác minh SHA-256 với bản chính thức `SHASUMS256.txt`) và npm 11.21.3.

| Kiểm tra | Lệnh (từ thư mục đã nêu) | Kết quả |
| --- | --- | --- |
| Mốc cơ sở Labs trước khi sửa | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` trong `11-MCPServerHandsOnLabs/solution` | 39 đạt, 1 bỏ qua, 4 `MCPDeprecationWarning` từ `server.py:99` |
| Bộ lọc bắt được mã cũ | Cùng lệnh với `server.py` được khôi phục | 4 lỗi |
| Labs sau khi sửa | Cùng lệnh | 39 đạt, 1 bỏ qua, không có cảnh báo (lần chạy cuối 2026-12-04 16:42 UTC) |
| Cài đặt và biên dịch Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Không có yêu cầu phụ thuộc bị hỏng; mã thoát 0 |
| Bản dựng stdio TypeScript | `npm ci` sau đó `npm run build` trong `03-GettingStarted/05-stdio-server/solution/typescript` | Mã thoát 0 |
| Giao thức stdio TypeScript | JSON-RPC thô qua stdio | `server/discover` trả về `resultType: "complete"` với `supportedVersions: ["2026-07-28"]`; `tools/list` và `tools/call` thành công; `ping` và `initialize` trả về -32601; stdout chỉ chứa JSON-RPC |
| Inspector stdio TypeScript | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` và `tools/call` | Thành công |
| Mẫu truyền tải Queue | `python -W error queue_transport.py` trong `05-AdvancedTopics/samples` | Mã thoát 0 |
| Kiểm tra lint Markdown | `markdownlint-cli2` trên 7 tệp Markdown đã thay đổi, so sánh với phiên bản cơ sở | 351 phát hiện trước và sau; không có phát hiện mới (Tất cả đều có từ trước, chủ yếu là MD013/MD022/MD032 trong các mục `changelog.md` cũ) |
| Liên kết và đoạn neo cục bộ | Tập lệnh trên 7 tệp Markdown đã thay đổi | Đã kiểm tra 80 liên kết cục bộ, 0 liên kết đích bị thiếu, 0 đoạn neo lỗi |

### Các mục CHƯA XÁC MINH và trở ngại

- **Kiểm thử cơ sở dữ liệu Labs.** Một kiểm thử bị bỏ qua vì `TEST_DATABASE_URL` chưa được thiết lập. Không có PostgreSQL trực tiếp/hay pgvector khả dụng.
- **Bản `httpx2` ghim.** `requirements-test.txt` ghim phiên bản 2.17.0; chỉ mục duy nhất có thể truy cập (là một proxy gói Microsoft lỗi thời) chỉ lên đến phiên bản 2.16.2 và `files.pythonhosted.org` không thiết lập được bắt tay TLS từ máy chủ này. Bộ kiểm thử Labs cục bộ chạy với phiên bản 2.16.2. Không sử dụng cờ bỏ qua TLS hay cài đặt toàn cục. **Cập nhật CI upstream do điều phối viên báo cáo:** [tác vụ Labs Linux lớp 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) đã cài đặt chính xác phiên bản `mcp==2.3.0` và `httpx2==2.17.0`; `python -m pytest -q` trả về `39 passed, 1 skipped in 3.00s` ở `2026-12-04T16:51:34.6614726Z`. Điều này giải quyết việc chạy Labs ngoại tuyến với phiên bản ghim chính xác trong CI, chứ không khắc phục hạn chế của mirror cục bộ.
- **Inspector cho máy chủ Labs.** Không chạy lại cho thay đổi này; lần chạy được ghi nhận trước đó nằm trong `VALIDATION.md`. Kiểm thử giao thức stdio kiểm tra cùng hành vi.
- **Chế độ web của Inspector.** Inspector 2.17.0 mặc định dùng giao thức đời cũ, vì vậy các lần chạy CLI tùy ý với máy chủ chỉ hỗ trợ phiên bản hiện đại sẽ bị từ chối trừ khi `--protocol-era modern` được truyền vào. Các `npm run inspector` script và README hiện có không bị thay đổi; người dùng chọn thời đại hiện đại trong giao diện. Chỉ ghi nhận như một quan sát.
- **Ghim phiên bản stdio TypeScript.** `serveStdio` ghim kết nối theo phiên bản của yêu cầu đầu tiên. Một `protocolVersion` không hợp lệ trong yêu cầu đầu tiên sẽ trả về -32022, nhưng phiên bản khác sau một yêu cầu đầu tiên hợp lệ thì không bị từ chối. Điều này phù hợp với ghi chú di chuyển của TypeScript SDK 2.4.0 và không phải lỗi trong mẫu.
- **Không thực thi trong lớp 1:** các mẫu Java, C# và Rust (không có JDK/Maven, .NET SDK hay bộ công cụ Rust được cấp, và không có mã nào trong số đó bị thay đổi), cùng các bộ kiểm thử mẫu mà lớp 1 không động đến. Không nên hiểu những điều này là thiếu hỗ trợ hay trạng thái LEGACY.
- **Mốc cơ sở liên kết trong kho lưu trữ (do điều phối viên báo cáo).** Đã kiểm tra 8.375 tệp Markdown được theo dõi và 36.470 mục tiêu cục bộ tiềm năng, đồng thời lọc 56 kết quả dương tính giả trong mã nội tuyến. Mục tiêu cục bộ bị thiếu: tiếng Anh 0, bản dịch được tạo tự động 2.413 (ví dụ `translations/ar/01-CoreConcepts/README.md:71` đến `./mcp-2026-07-28-release-candidate.md`, và `translations/ar/02-Security/README.md:492` đến `./mcp-security-best-practices-2025.md`). Những mục này đã tồn tại trước công việc này và không thể chỉnh sửa thủ công. Các liên kết HTTP bên ngoài (54.630 lần xuất hiện) và 973 liên kết có đoạn neo không được kiểm tra, vì vậy không khẳng định toàn kho lưu trữ không có liên kết hỏng.

### Các ngoại lệ grep đã phân loại

Cố ý không tạo kết quả grep khớp bằng không tuyệt đối. Các kết quả còn lại ngoài
bài học di trú được bảo vệ gồm:

- Các khẳng định phủ định rằng `Mcp-Session-Id` không có: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, và các kiểm thử Java và Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, khẳng định rằng `ping` và `logging/setLevel` bị từ chối.
- Văn bản lịch sử hoặc giải thích `2025-11-25` trong `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` và `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` và `03-GettingStarted/tests/python/test_sampling.py` đã có trong lớp 1; cả hai được loại bỏ ở lớp 2.
- Toàn bộ `translations/` nội dung, được tạo lại thay vì chỉnh sửa.

### Các tệp tiếng Anh cần tạo lại bản dịch

Chỉ Markdown được dịch. `translations/` không bị sửa đổi.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Các thay đổi không phải Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) và báo cáo công việc này không cần tạo lại.

## Kết quả lớp 2 (PR loại bỏ)

Ngày: 2026-12-04. Nhánh `leestott-mcp-invalid-sample-removals`.
Cơ sở: `leestott-migrate-samples-mcp-2026-07-28` tại
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Sổ ghi [các mục bị loại bỏ](#removal-ledger) ghi lại từng nội dung thực sự bị xóa và phần được
thay thế. Không nâng cấp SDK, không thêm mẫu chương trình học mới, không chỉnh sửa bản dịch thủ công.

### Bằng chứng xác thực cho các nội dung bị loại bỏ

Môi trường chạy cục bộ: CPython 3.13.17 biệt lập; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, và httpx2 **2.16.2**.
Phiên bản nhà cung cấp này là bản thay thế dùng để chẩn đoán, không phải phiên bản
OpenAI 3.61.0 được ghim trong kho; xem hạn chế bên dưới. Không hạ cấp manifest.
Node 26.14.0 chạy trực tiếp trình khởi chạy Inspector 2.17.0 đã lưu trong bộ nhớ đệm, với
`MCP_CATALOG_PATH` được giới hạn trong các tạo tác của phiên thay vì thư mục home của người dùng.
Tất cả lệnh bên dưới đều chạy từ thư mục gốc của kho lưu trữ, trừ khi có nêu khác.

| Kiểm tra | Lệnh hoặc bằng chứng | Kết quả |
| --- | --- | --- |
| Các kiểm thử hồi quy xác thực tiếp nối có mục tiêu/xác thực | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 đạt trong 4,20 giây; không có cảnh báo |
| Bộ kiểm thử Python còn lại của Module 03 | Cùng các cờ cảnh báo với `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 đạt trong 39,72 giây; stdio SDK thực/HTTP, ranh giới nhà cung cấp trực tiếp được mô phỏng, không có cảnh báo |
| Thu thập, phụ thuộc, cú pháp | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | Đã thu thập 47; không có yêu cầu phụ thuộc bị hỏng; mã thoát 0 |
| Lựa chọn bộ kiểm thử và registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 đạt; đã chọn 30 gốc bộ kiểm thử có thể thực thi; không có gốc mẫu đã ngừng dùng |
| Bản thay thế MRTR hiện tại | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Mã thoát 0; `Protocol: 2026-07-28 complete`, bảy công cụ, tài nguyên/kết quả prompt, `beginner brief about weather`, ba quan sát |
| Inspector, fixture chỉ dùng cho kiểm thử | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; chạy lại với `--method tools/call --tool-name list_records` | Liệt kê `record` và `list_records`; trả về danh sách rỗng, `isError: false`; mã thoát 0 |
| Inspector, máy chủ MRTR còn lại | Cùng `tools/list` lệnh với `05-AdvancedTopics/samples/advanced_server.py` | Bảy công cụ hiện tại; mã thoát 0. Tính năng elicitation tương tác được kiểm tra bằng các kiểm thử ứng dụng khách SDK/chứ không phải bằng lệnh CLI này |
| Tất cả liên kết và đoạn neo cục bộ tiếng Anh | Chỉ đọc `md_link_audit.py --english` từ phiên lớp 1, với báo cáo JSON trong phiên này | 177 tệp Markdown tiếng Anh, 1.696 liên kết cục bộ, 0 mục tiêu bị thiếu, 0 đoạn neo lỗi; không tải 1.061 liên kết bên ngoài |
| Các mục tiêu cục bộ trên toàn kho lưu trữ | Nội tuyến của điều phối viên/kiểm tra PowerShell tham chiếu, sau khi đưa các nội dung xóa vào vùng staging | 8.372 tệp Markdown, 36.370 mục tiêu đích cục bộ tiềm năng, tiếng Anh thiếu 0; bản dịch được tạo tự động thiếu 2.468 |
| Các tệp được bảo vệ và nội dung xóa | `git diff --cached --exit-code` đối với bản dịch, hình ảnh đã dịch, bài học what's-changed và cả hai bài học thay thế Module 05; kiểm tra sự tồn tại của hệ thống tệp cho tất cả đường dẫn đã xóa | Nội dung được bảo vệ không thay đổi; các mục tiêu đã xóa không còn tồn tại |

Phạm vi bao phủ được giữ nguyên: kết quả `input_required` trung gian và hoàn tất, quá trình khám phá,
gợi ý bộ nhớ đệm, lỗi phiên bản không được hỗ trợ, thiếu khả năng elicitation,
trạng thái bị giả mạo/hết hạn, đối số thay đổi, tái sử dụng sai công cụ, ràng buộc chủ thể đã xác thực
được chấp nhận/bị từ chối/đầu vào bị hủy và phát lại giống hệt.
Các lần thử lại ủy quyền thô hiện dùng ID JSON-RPC mới. Các khẳng định kiểm thử âm tính hiện có trên giao thức
đối với các tiêu đề đã loại bỏ/và phương thức vẫn được giữ nguyên.

### Các hạn chế còn lại của việc loại bỏ

- **Lint Markdown chưa sạch.** Mặc định `markdownlint-cli2` trên mười
  tệp Markdown đã thay đổi báo cáo 757 phát hiện so với 747 ở mốc cơ sở
  lớp 1. Chỉ MD013 (độ dài dòng 80 cột) xuất hiện trên các dòng được thêm, chủ yếu là
  các bảng bằng chứng/kiểm kê bắt buộc; không có lỗi quy tắc mới ngoài độ dài.
  Kho lưu trữ yêu cầu độ dài hợp lý, không phải giới hạn cứng. Định dạng hiện có
  không được viết lại trong lớp loại bỏ này.
- **Bộ phụ thuộc cục bộ chính xác: CHƯA XÁC MINH.** Proxy gói được cấu hình
  chỉ có OpenAI đến phiên bản 3.60.0, vì vậy việc cài đặt
  `openai==3.61.0` yêu cầu hiện không thay đổi sẽ thất bại. PyPI trực tiếp không thiết lập được bắt tay TLS tới
  `files.pythonhosted.org`. Lần chạy 47 kiểm thử sử dụng OpenAI 3.60.0 để chẩn đoán;
  không chứng minh được phiên bản nhà cung cấp đã ghim chính xác. Không sử dụng ghi đè TLS không an toàn,
  thay đổi cài đặt trên máy dùng chung hay thay đổi phiên bản ghim trong kho lưu trữ.
- **Cần tạo lại các bản dịch được tạo tự động.** 2.468 mục tiêu cục bộ bị thiếu
  bao gồm mốc cơ sở 2.413 mục tiêu cộng thêm **55 liên kết cũ mới**:
  `translations/<language>/03-GettingStarted/02-client/README.md` vẫn liên kết
  đến `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Mã nguồn ứng dụng khách tiếng Anh hiện trỏ đến giải pháp có thể chạy. Hãy tạo lại
  cả 55 bản tương ứng thay vì chỉnh sửa thủ công hoặc giữ lại một đoạn mã giả không hợp lệ.
- **Phạm vi liên kết.** Kiểm tra regex trên toàn kho lưu trữ không tải 54.491
  mục liên kết ngoài tiềm năng hoặc xác thực 981 mục có đoạn neo.
  Cuộc kiểm tra riêng cho tiếng Anh xác thực các đoạn Markdown cục bộ, không xác thực toàn bộ
  đoạn neo đã dịch hay toàn bộ trang web được kết xuất. Số lượng mục tiềm năng khác với
  lần kiểm tra ban đầu vì kết quả dương tính giả trong mã nội tuyến được lọc sớm hơn.
  Đây là kết quả không có tham chiếu cục bộ tiếng Anh nào bị hỏng, không phải toàn kho lưu trữ không có liên kết hỏng.
- **Môi trường chạy của các mẫu không thay đổi.** Rust, Java và C# không được thực thi cục bộ;
  không cài SDK tương ứng và mã nguồn của chúng không bị thay đổi.
  Các lệnh gọi nhà cung cấp trực tiếp và ủy quyền trên đám mây vẫn **CHƯA XÁC MINH** do không có
  thông tin xác thực. Fixture mới chỉ dùng cho kiểm thử, không phải bài học mới có thể triển khai.
- **Không cố ý khẳng định rằng kết quả tìm kiếm số 0 theo nghĩa đen.** Các từ chỉ tính năng đã bị xóa
  vẫn xuất hiện trong các bài kiểm thử âm tính, hồ sơ lịch sử, giải thích về việc ngừng hỗ trợ,
  bài học what's-changed được bảo vệ, bản dịch bất biến và tên công cụ
  Apps. Các bản triển khai Sampling đang hoạt động của bài học 14 đã bị xóa; tên
  không bị che giấu để tạo ra số đếm bằng không.

### Nguồn tiếng Anh để tái tạo layer 2

Hãy tái tạo các nguồn tiếng Anh đã thay đổi này bằng những ngôn ngữ được tạo liệt kê
bên dưới; không chỉnh sửa thủ công các tệp đã dịch:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Đối chiếu hoặc xóa các bản được tạo đã lỗi thời tương ứng với những nguồn đã xóa này
thông qua quy trình dịch thuật:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Báo cáo làm việc này cùng các tệp fixture/cấu hình/và kiểm thử không phải Markdown không
cần tái tạo bản dịch. Các liên kết đã tạo hiện có có thể vẫn lỗi thời
cho đến khi quy trình đó chạy; chúng không được giả vờ là đã sửa trong PR này.

### Yêu cầu dọn dẹp bản dịch: bị chặn

Một yêu cầu tiếp theo đề nghị xóa các bản dịch lỗi thời. Kiểm tra đường dẫn được theo dõi
đã tìm thấy **165 tệp đã dịch thực sự bị mồ côi**: ba đường dẫn README tiếng Anh đã xóa
đều có bản tương ứng trong cả 55 ngôn ngữ được tạo.
55 README gốc đã dịch của bài học 14 vẫn có nguồn tiếng Anh (hiện là
ghi chú thay thế), cũng như 55 bài học client có liên kết Rust đã lỗi thời
trong đó. 110 tệp này cần được tái tạo, không phải xóa toàn bộ.

Quy trình Co-op Translator đã được tài liệu hóa không có trên nhánh này:
`.github/workflows/` chỉ chứa `samples-ci.yml`. Quy trình
trực tiếp của kho lưu trữ cũng không có quy trình dọn dẹp/bản dịch. Vì vậy,
không thể chạy dọn dẹp tự động. Không chỉnh sửa thủ công các tệp được tạo hay
dùng giải pháp thay thế bằng tập lệnh xóa. Người duy trì kho lưu trữ cần khôi phục
quy trình dịch thuật được phê duyệt để đối chiếu 165 tệp mồ côi và
tái tạo các nguồn bị ảnh hưởng; PR này không khẳng định việc đó đã diễn ra.

## Kết quả layer 3 (PR tính năng)

Ngày: 2026-12-04. Các mẫu mới dùng các phiên bản ghim mục tiêu hiện có của kho lưu trữ, thay
vì hạ xuống các phiên bản tối thiểu hỗ trợ lần đầu. Không chỉnh sửa bản dịch được tạo.

### Mẫu lõi phi trạng thái

Đã thêm [03.17](../03-GettingStarted/17-stateless-core/README.md) bằng Python,
TypeScript và C# cùng máy chủ và SDK client. Hai listener HTTP độc lập
dùng chung một kho lưu trữ trong tiến trình có giới hạn; listener thứ ba chuyển tiếp theo vòng tròn.
Điều này chứng minh handle dùng chung giữa các listener, không chứng minh lưu trữ bền vững qua các tiến trình riêng biệt.
Tất cả listener chỉ lắng nghe trên loopback. Thông tin xác thực dùng cho mục đích giảng dạy công khai không phải
xác thực thật, và `clientInfo` không bao giờ cung cấp chủ sở hữu.

| Triển khai | Phiên bản ghim mới | Bằng chứng build/và chạy | Inspector 2.17.0, STDIO hiện đại |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Năm bài kiểm thử đạt trên Python 3.13.17 với `-W error`; httpx2 cục bộ là 2.16.2, nên việc xác thực HTTP với đúng phiên bản ghim là **CHƯA ĐƯỢC XÁC MINH** | `tools/list` và `tools/call create_basket` đã đạt trong cùng môi trường chẩn đoán |
| TypeScript | client dạng mô-đun/máy chủ/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; năm bài kiểm thử đạt trên Node 26.14.0 | `tools/list` và `tools/call create_basket` đạt |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | build SDK 10.0.404: không có cảnh báo/lỗi; năm bài kiểm thử đạt | `tools/list` và `tools/call create_basket` đạt |

Các lệnh nằm trong README của từng ngôn ngữ. Trình chạy kiểm thử dùng thư viện chuẩn chung
thực thi các bản triển khai SDK thực tế và ghi lại lưu lượng HTTP thực tế từ SDK client.
Nó xác minh việc khám phá, siêu dữ liệu trong mọi yêu cầu, định tuyến khớp
header, `complete`, gợi ý danh sách công cụ có TTL bằng không ở chế độ riêng tư/, thứ tự công cụ ổn định,
phiên bản không được hỗ trợ (`-32022`), thiếu siêu dữ liệu (`-32602`), header có tên
không khớp (`-32020`), tiếp tục giữa các bản sao, từ chối sai chủ sở hữu, không cho phép
các khóa tài liệu, thêm có tính lũy đẳng và từ chối tại ranh giới HTTP cục bộ.
Các tiến trình STDIO mới kiểm tra độc lập việc từ chối phiên bản mở đầu.

Quá trình rà soát phát hiện lỗi gateway TypeScript bị che khuất do trình ghi kiểm thử chuẩn hóa
header. Các yêu cầu chia thành nhiều chunk được gửi trực tiếp tái hiện HTTP 500 trước
khi sửa lỗi. Gateway hiện loại bỏ `Transfer-Encoding` header
cùng với `Content-Length` trước khi chuyển tiếp phần thân đã đệm bằng `fetch`.
Bài kiểm thử chung giữa các bản sao gửi các yêu cầu tạo và tiếp tục thực sự được chia chunk
trực tiếp qua cả ba gateway, không qua trình ghi.

Lệnh khôi phục đúng phiên bản ghim của Python thất bại với proxy đã cấu hình vì nó dừng
ở httpx2 2.16.2. Thử lại an toàn với PyPI tìm thấy 2.17.0 nhưng bắt tay TLS
đến files.pythonhosted.org thất bại. Không hạ phiên bản ghim và không tắt xác minh TLS
đã bị tắt. CI với đúng phiên bản ghim sau đó đã đạt, như ghi bên dưới. Nhật ký tắt máy C của Inspector# có
bao gồm việc hủy đăng ký tự động; các lệnh thoát với mã không.
Đây không phải cảnh báo ngừng hỗ trợ hay bài học về subscriptions đã được kiểm thử.

### Mẫu nhiều lượt trao đổi

Đã thêm [03.18](../03-GettingStarted/18-multi-round-trip/README.md) trong cùng ba
ngôn ngữ với cùng các phiên bản SDK/và runtime được ghim. Công cụ chỉ đọc `preview_note` này
yêu cầu chọn một tùy chọn phong cách không nhạy cảm. Python/và TypeScript hiển thị các lần thử lại rõ ràng;
C# dùng trình xử lý đầu vào của SDK. Tất cả client đều chờ quyết định.

| Triển khai | Bảo vệ trạng thái và xử lý capability | Bằng chứng build/và chạy | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, khóa ngẫu nhiên, ràng buộc người gọi/yêu cầu; cổng kiểm tra form-capability rõ ràng | Năm bài kiểm thử đạt với `-W error`; httpx2 2.16.2 cục bộ nghĩa là việc xác minh đúng phiên bản 2.17.0 **CHƯA ĐƯỢC XÁC MINH** | Khám phá STDIO hiện đại và `tools/list` đạt |
| TypeScript | bộ mã hóa có chữ ký của SDK, khóa ngẫu nhiên, ràng buộc người gọi/theo phương thức, kiểm tra tool/topic, TTL; SDK kiểm tra từng yêu cầu đầu vào mới | Build đạt; năm bài kiểm thử đạt | Khám phá STDIO hiện đại và `tools/list` đạt |
| C# | Bảo vệ dữ liệu tạm thời có giới hạn thời gian, ràng buộc người gọi/theo phương thức/theo tool/và topic; ngoại lệ capability rõ ràng | Build: không có cảnh báo/lỗi; năm bài kiểm thử đạt | Khám phá STDIO hiện đại và `tools/list` đạt |

Phạm vi bao gồm kết quả thô `input_required` và `complete` kết quả, thiếu/chỉ có URL
capability form, kiểm tra lại capability khi nhắc lại, chấp nhận/từ chối/hủy, kiểu
không hợp lệ, thiếu câu trả lời, trạng thái bị sửa đổi, hết hạn, người gọi khác/topic và
phát lại an toàn phần xem trước chỉ đọc. Các SDK client thực tế được kiểm thử qua
STDIO và HTTP, bao gồm từ chối/hủy/đầu vào không được nhận diện. Lưu lượng HTTP được ghi lại
chứng minh ID thử lại mới, phản hồi trạng thái chính xác, đối số không đổi,
`inputResponses`capability form, siêu dữ liệu và header định tuyến.
Các lần chạy Inspector chỉ chứng minh việc khám phá, **không chứng minh** hoàn tất tương tác.

Python và C# từ chối khi thiếu capability form trong mọi lần gọi tool. TypeScript
kiểm tra một yêu cầu đầu vào mới; kết quả hoàn chỉnh sau một câu trả lời đã có
không cần kiểm tra capability đầu vào lần nữa. Không ngôn ngữ nào coi tính toàn vẹn trạng thái là
cơ chế chỉ dùng một lần. Token TypeScript được ký, không được mã hóa. Tất cả khóa
đều chỉ tồn tại trong tiến trình; không tuyên bố đã kiểm thử danh tính dùng trong production, kho nonce bền vững, dịch vụ khóa phân tán
hay nhà cung cấp bên ngoài.

### Các khoảng trống còn lại và giới hạn xác thực

- Đã có triển khai P1 và tính tương đồng với ngôn ngữ chính. Việc thực thi đúng phiên bản phụ thuộc
  của Python vẫn bị môi trường cục bộ chặn, không phải thiếu sót của SDK;
  CI Linux với đúng phiên bản ghim cho cả hai mẫu Python mới sau đó đã đạt.
  CI Linux của layer 2 cài riêng mcp 2.3.0 và đạt 47 bài kiểm thử dùng chung
  ([chạy 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  điều đó không phải bằng chứng cho các mẫu mới này hay httpx2 2.17.0.
- P2 subscriptions, Tasks, truyền OpenTelemetry, các bài thực hành JSON Schema nâng cao
  cách ly khi cache-hit và tính tương đồng bổ sung giữa các ngôn ngữ xác thực/của Apps
  được hoãn lại. Các ví dụ Apps/CIMD hiện có của TypeScript không bị nhân đôi.
  Giới hạn extension modern-client của Java 2.2 vẫn là khoảng trống trong ghi chú phát hành đã
  được xác lập riêng; không suy diễn thêm tuyên bố nào về SDK không được hỗ trợ.
- Cả hai nhóm đều được đăng ký trong cơ chế CI mẫu hiện có. Các thay đổi ở
  trình chạy chung chọn cả sáu mẫu; bài kiểm thử riêng theo bài học chọn
  ba biến thể ngôn ngữ tương ứng. Bộ kiểm thử selector đạt 53 bài.
- Cả tám README mới đều đạt markdownlint-cli2 0.24.2 khi tắt MD013
  vì kho lưu trữ này không áp đặt giới hạn cứng về độ dài dòng. Tài liệu của các dependency
  `node_modules` được loại trừ.
- Các đích cục bộ tiếng Anh và phần tiêu đề được kiểm tra riêng, không gộp với
  URL bên ngoài và bản dịch được tạo. Kiểm tra nguồn đã staging rà soát
  185 tệp tiếng Anh và 1.748 liên kết cục bộ: không có đích bị thiếu và không có
  fragment sai; không truy cập 1.087 liên kết bên ngoài. Tính khả dụng HTTP bên ngoài và
  việc sửa bản dịch được tạo vẫn **CHƯA ĐƯỢC XÁC MINH** tại đây; trở ngại dọn dẹp layer 2
  vẫn còn hiệu lực. Không khẳng định toàn kho lưu trữ không có liên kết hỏng.
- Kiểm tra mẫu tệp được theo dõi lặp lại vẫn tìm thấy giải thích lịch sử,
  bài kiểm thử âm tính, nội dung tương thích hiện có và bản dịch được tạo.
  Máy chủ mới không triển khai các thao tác đã bị xóa; các xác nhận về sự vắng mặt trong
  trình chạy chung là có chủ ý. Không xóa danh mục lịch sử để
  tạo ra kết quả không khớp nào theo nghĩa đen.

### Theo dõi bảo mật

Việc phân loại issue đang mở không tìm thấy issue thông thường nào báo cáo lỗi bảo mật.
Các cảnh báo Dependabot 1599/và 1601 xác định `python-dotenv==1.2.1` trong giải pháp Python
model-client và scoped-auth. Một commit riêng ghim cả hai ở phiên bản 1.2.2,
bản phát hành đầu tiên đã vá
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Sáu bài kiểm thử tập trung cho model-client/và auth đã đạt, với cảnh báo được coi là lỗi.
Các mẫu này tải tệp dotenv; không tìm thấy việc sử dụng các API viết lại bị ảnh hưởng trong khuyến cáo,
nên không khẳng định mẫu có thể bị khai thác.

Các kiểm tra GitHub trực tiếp báo cáo 1599/và 1601 vẫn mở cho đến khi bản sửa này được đưa lên nhánh mặc định
và được quét lại. Các cảnh báo 1602/và 1603 hiện đã được sửa sau khi phần gỡ bỏ của bài học 14
được đưa lên main; 1310 đã được sửa từ trước. Không có cảnh báo nào bị đóng thủ công.

Lần npm restore cuối cùng cũng phát hiện hai cảnh báo bắc cầu `cross-spawn` trong
cả hai tệp khóa TypeScript mới: mức nghiêm trọng cao
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
và mức cao [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Cả hai đều ảnh hưởng đến phiên bản 7.0.6 đã được phân giải và được vá trong 7.1.0. Các client mẫu
khởi chạy các tệp thực thi đã sửa thay vì chấp nhận lệnh tùy ý; phát hiện dependency này
không có nghĩa là đã chứng minh mẫu có thể bị khai thác.

Mirror npm đã cấu hình không có phiên bản 7.1.0 và TLS trực tiếp tới npm registry thất bại.
Theo quy ước hiện có của bài học 3.05, cả hai manifest mới giờ ghi đè
`cross-spawn` bằng kho lưu trữ bản phát hành 7.1.0 upstream tại commit bất biến
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Thẻ phát hành có chú thích đã được kiểm tra
qua GitHub; chữ ký GPG của thẻ chưa được xác minh. npm tạo các mục khóa và
giá trị toàn vẹn SHA-512, còn `npm ci` đã xác minh kho lưu trữ. `npm ls cross-spawn`
chỉ báo cáo 7.1.0 trong mỗi mẫu. Cả hai build và toàn bộ mười bài kiểm thử TypeScript
đều đạt lại. Các phiên bản ghim MCP SDK không đổi.

Một lệnh tiếp theo `npm audit --json` thất bại với HTTP 429 tại proxy kiểm tra đã cấu hình
giới hạn đó. Không thử chạy kiểm tra trùng lặp của mẫu thứ hai sau khi gặp giới hạn tốc độ.
Do đó, một lần npm audit đầy đủ mới là **CHƯA ĐƯỢC XÁC MINH**, và không phải là lời
khẳng định không có lỗ hổng; các dải phiên bản bị ảnh hưởng bởi hai cảnh báo cụ thể và phiên bản upstream đã vá được
xác minh độc lập qua GitHub.

### Bằng chứng CI sau khi mở PR tính năng

[Lần chạy 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
hoàn tất thành công tại revision `271314b463f09e460101b68ab10130c1373491f5`,
trước phần theo dõi riêng về cross-spawn. Cả sáu tác vụ mẫu mới đều đạt.
Tác vụ Python phi trạng thái `145239511138` đã cài đặt `httpx2==2.17.0` và đạt
năm bài kiểm thử trong 5.978 giây; tác vụ MRTR `145239511018` đã cài cùng phiên bản ghim chính xác và
đạt năm bài kiểm thử trong 9.536 giây. Điều này xác nhận việc thực thi đúng phiên bản ghim cho các
nguồn Python không thay đổi đó mà không che giấu giới hạn của mirror cục bộ.
Tác vụ Python dùng chung `145239515462` đã cài dotenv 1.2.2 và đạt 47 bài kiểm thử.
Các thay đổi TypeScript chỉ liên quan đến dependency được thực hiện sau đó đã được build và kiểm thử lại
tại chỗ; lần chạy CI sớm hơn này không phải bằng chứng cho các tệp khóa cuối cùng của chúng.

### Nguồn tiếng Anh để tái tạo layer 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Báo cáo công việc và mã/cấu hình/các tệp kiểm thử không cần dịch.
Lớp loại bỏ đã được hợp nhất qua PR 1353; PR tính năng nhắm đến main
mà không cần rebase hoặc đưa các phần đã xóa đó vào lần nữa.

## Tách PR và tạo lại bản dịch

1. `chore(samples): migrate to MCP spec 2026-07-28`: danh mục này, các phần còn sót lại
   các bản di trú, kiểm thử phụ thuộc/tài liệu và bằng chứng xác thực thực tế.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: các mục đã xóa thuộc phạm vi được duyệt
   ghi chú thay thế, liên kết và đăng ký bộ kiểm thử; liệt kê lý do.
3. `feat(samples): add MCP 2026-07-28 samples`: trước tiên là các mẫu P1, mỗi
   mẫu mới trong một commit riêng, đảm bảo tính tương đương ngôn ngữ có thể chạy được, sau đó chỉ thêm P2 khi được hỗ trợ và xác minh.

Mỗi PR phải bao gồm các bảng liên quan, những thay đổi phiên bản thực tế (bao gồm
"không có" nếu các phiên bản đã ghim khớp nhau), bằng chứng thực thi, các vấn đề còn tồn đọng và
danh sách chính xác các tệp tiếng Anh cần tạo lại bản dịch.
Các PR sau phụ thuộc vào lớp trước đó; không đưa nội dung mới vào trước khi
lớp loại bỏ được xem xét. Không tự động hợp nhất bất kỳ PR nào.

Danh sách nguồn tiếng Anh thực tế của lớp 1 nằm trong
[Kết quả lớp 1](#english-files-needing-translation-regeneration); danh sách của lớp 2 nằm trong
Kết quả lớp 2 [Kết quả lớp 2](#english-sources-for-layer-2-regeneration).
Lớp 3 phải bổ sung `git diff --name-only` danh sách riêng. Các ngôn ngữ được tạo tương ứng là:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Cũng có thể cần tạo lại bản dịch cho các bản di trú tiếng Anh có trước ảnh chụp trạng thái này:
2.896 bản dịch tương ứng vẫn chứa thuật ngữ giao thức. Con số đó là
một dấu hiệu trong danh mục, không phải bằng chứng cho thấy tất cả các bản dịch đó đều không chính xác.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->