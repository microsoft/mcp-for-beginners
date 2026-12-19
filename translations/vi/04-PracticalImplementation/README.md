# Triển khai thực tế

[![Xây dựng, kiểm thử và triển khai ứng dụng MCP](../../../translated_images/vi/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Dùng mã nguồn có phiên bản bên dưới khi video trình bày cú pháp SDK cũ hơn.

Chương này biến các khái niệm MCP thành công cụ, tài nguyên, lời nhắc và
ứng dụng khách hoạt động. Bắt đầu với một ví dụ cục bộ, thử nghiệm hành vi giao thức, rồi
xem xét các biện pháp kiểm soát bổ sung cần thiết cho triển khai từ xa.

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian thực hành ước tính:** 60–120 phút,
không tính thời gian thiết lập, tải xuống và cấp phát tài nguyên đám mây.

## Trước khi bắt đầu

Hoàn thành các bài học [kiểm thử](../03-GettingStarted/08-testing/README.md) và
[triển khai](../03-GettingStarted/09-deployment/README.md) trước tiên.
Bạn cần biết cách chạy máy chủ cục bộ, dùng ứng dụng khách để gọi công cụ và
giải thích vì sao truy cập từ xa cần xác thực và phân quyền. Chọn
một ngôn ngữ bạn có thể đọc; bạn không cần cài đặt mọi môi trường chạy.

Một **SDK** (bộ công cụ phát triển phần mềm) là tập hợp các thư viện dùng để xây dựng
phần mềm. **stdio** (đầu vào/đầu ra tiêu chuẩn) cho phép ứng dụng khách trao đổi thông điệp
với một tiến trình do nó khởi chạy. Một **bộ nhớ đệm** lưu kết quả để có thể dùng lại;
siêu dữ liệu bộ nhớ đệm cho ứng dụng khách biết liệu và trong bao lâu có thể dùng lại kết quả. Một
**cổng kết nối** nằm giữa ứng dụng khách và máy chủ, có thể kiểm tra hoặc định tuyến các
yêu cầu mạng.

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Triển khai các tính năng MCP bằng SDK chính thức.
- Gỡ lỗi và kiểm thử tương tác thực tế giữa ứng dụng khách và máy chủ.
- Xây dựng công cụ, tài nguyên và lời nhắc có thể tái sử dụng.
- Thiết kế quy trình kết hợp nhiều công cụ.
- Giải thích về phân trang, xử lý lỗi và ranh giới triển khai từ xa.

## Thực hành: chọn một ví dụ

1. Chọn một hàng và làm theo hướng dẫn thiết lập, kiểm thử. Python là điểm
   khởi đầu hữu ích nếu bạn muốn xem cả máy chủ lẫn ứng dụng khách.
2. Tìm một công cụ đã đăng ký và theo dõi đầu vào của nó qua lời gọi từ ứng dụng khách
   và kết quả. Sau đó tìm một tài nguyên hoặc lời nhắc, nếu ví dụ đó có.
3. Chạy kiểm tra đầu vào không hợp lệ trong các bài kiểm thử của ví dụ. Xác định xem
   lỗi đó là lỗi xác thực dữ liệu, lỗi công cụ hay sự cố kết nối.
4. Quay lại đây để làm bài tập và phần kiểm tra kiến thức bên dưới.

Các tệp README của ví dụ dùng lệnh PowerShell; hãy chạy chúng từ đúng
thư mục được nêu. Cách thiết lập và các phần phụ thuộc thay đổi theo ngôn ngữ.

| Ví dụ | SDK mục tiêu | Môi trường chạy mục tiêu | Trọng tâm |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Máy chủ HTTP và điều phối Aspire cục bộ |
| [Java](samples/java/containerapp/README.md) | SDK Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Tích hợp Spring và ranh giới nhà cung cấp |
| [JavaScript](samples/javascript/README.md) | Máy chủ mô-đun/ứng dụng khách `2.4.0` | Node.js `26.14.0` | Công cụ hoàn tất, mẫu tài nguyên, sự kiện |
| [TypeScript](samples/typescript/README.md) | Máy chủ mô-đun/ứng dụng khách `2.4.0` | Node.js `26.14.0` | Phiên bản có kiểu tương ứng và các bài kiểm thử giao thức dùng chung |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Công cụ, tài nguyên, lời nhắc, ứng dụng khách hoàn chỉnh |
| [Phân trang](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Các trang danh mục có giới hạn và con trỏ đã được xác thực |
| [Bộ nhớ đệm](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` và `cacheScope` gợi ý, chế độ bộ nhớ đệm, kho lưu trữ dùng chung |

Đây là các mục tiêu kiểm định, không phải cam kết rằng mọi máy chủ hoặc
dịch vụ bên ngoài đều hỗ trợ bản sửa đổi này. Bản phát hành SDK và bản sửa đổi giao thức
có số phiên bản khác nhau. Hãy làm theo hướng dẫn thiết lập và bằng chứng riêng của từng ví dụ.

Các công cụ hoàn tất của Node và Python sử dụng `demo-model` và phản hồi mô phỏng.
Chúng không gọi nhà cung cấp hay chứng minh chất lượng mô hình, độ trễ hoặc mức sử dụng token thực tế.
Các bài kiểm thử đưa vào các ranh giới nhà cung cấp khi phù hợp; các lời gọi đám mây trực tiếp
được kiểm tra riêng.

Tài liệu tham khảo chính thức:

- [Tổng quan SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Đặc tả hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/)

## Triển khai các thành phần nguyên thủy của máy chủ

**Tài nguyên** cung cấp ngữ cảnh thông qua URI. Liệt kê tài nguyên hoặc mẫu tài nguyên,
rồi đọc một URI cụ thể. Ví dụ Python cung cấp `models://` và một
`greeting://{name}` mẫu. Việc truy cập tài nguyên vẫn cần được phân quyền khi
dữ liệu không công khai.

**Lời nhắc** cung cấp các thông điệp có thể tái sử dụng mà ứng dụng có thể trình bày cho một
mô hình. Lời nhắc Python `review_code` chèn mã được cung cấp vào một yêu cầu
đánh giá; nó không chạy mã hay tự thực hiện việc đánh giá.

**Công cụ** cung cấp các thao tác có thể gọi cùng với lược đồ đầu vào. Mô hình có thể đề xuất một
lời gọi, nhưng máy chủ chủ quản kiểm soát việc thực thi, phê duyệt của người dùng và quyền truy cập. Xác thực
đối số, phân quyền cho thao tác được yêu cầu và trả về lỗi dễ nhận biết khi
thất bại. Chỉ xác thực lược đồ không đồng nghĩa với việc phân quyền cho hành động.

Đọc mã nguồn được liên kết thay vì sao chép các đoạn `.tool(...)`cũ hơn, khởi tạo,
hoặc gọi lại từ máy chủ đến ứng dụng khách. Các ví dụ Node dùng cách đăng ký SDK mô-đun
và điểm vào hiện đại `serveStdio` . Ứng dụng khách Python ghim
bản sửa đổi và gửi yêu cầu khám phá một cách tường minh, tránh bộ nhớ đệm khám phá được ghim giả lập của SDK.
của SDK.

## Kiểm thử hành vi giao thức

Giao thức hiện đại không dùng `initialize`,
`notifications/initialized`, hoặc `Mcp-Session-Id`. Mỗi yêu cầu mang theo
phiên bản và siêu dữ liệu ứng dụng khách. Máy chủ triển khai `server/discover`, trả về
siêu dữ liệu máy chủ và từ chối các bản sửa đổi không được hỗ trợ.

Các bài kiểm thử khởi chạy ứng dụng khách và máy chủ thực. Một số trao đổi thông điệp giữa
các tiến trình qua stdio; số khác gửi yêu cầu HTTP đến địa chỉ loopback, chỉ
truy cập được trên máy của bạn. Một số bài kiểm thử còn kiểm tra thông điệp gốc,
bao gồm kiểu kết quả và siêu dữ liệu bộ nhớ đệm, thay vì chỉ xem phần hiển thị đã
được định dạng của Inspector.

Bộ kiểm thử dùng chung của Node cài đặt cả hai biến thể ngôn ngữ, biên dịch TypeScript
và chỉ chạy một lần từ JavaScript. Bộ kiểm thử Python cũng khởi chạy chương trình phân trang
và bộ nhớ đệm. Làm theo README của chúng để biết chính xác các lệnh.

Không ghi nhật ký ra stdout đối với máy chủ stdio. Hãy chẩn đoán lỗi trước khi thử lại;
thử lại thao tác ghi mà không có khóa thao tác ở cấp ứng dụng và bước đối soát có thể
lặp lại tác dụng phụ. Khóa thao tác là mã định danh mà ứng dụng
dùng để nhận biết các lần thử lại của cùng một thao tác ghi; máy chủ phải kiểm tra và ghi nhận
khóa đó thì cơ chế bảo vệ mới có tác dụng. Đối soát nghĩa là kiểm tra xem thao tác ghi
đã có hiệu lực hay chưa trước khi quyết định bước tiếp theo. Với danh sách lớn hơn,
hãy làm theo bài tập [về phân trang](pagination/README.md).

## Thiết lập CLI của Inspector

Inspector là công cụ tùy chọn để gửi yêu cầu đến máy chủ MCP; các bài kiểm thử ví dụ
không yêu cầu công cụ này. Làm theo hướng dẫn [biên dịch từ mã nguồn](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
để biên dịch Inspector `2.18.0`, sau đó đặt đường dẫn CLI trong PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Quay lại thư mục của ví dụ đã chọn và chạy các lệnh CLI được tài liệu hướng dẫn.
Luôn chỉ định `--protocol-era modern`: nếu không, các lệnh tùy biến sẽ mặc định dùng
phiên bản cũ. `--connect-timeout 15000` tính bằng mili giây. Dùng một tùy chọn
`--tool-arg` cho nhiều `key=value` đối số.

Thao tác này biên dịch CLI, không phải ứng dụng web tương tác. Chỉ dùng
dữ liệu ví dụ không nhạy cảm và xem xét các phần phụ thuộc trước khi dùng dữ liệu riêng tư.

## Bảo mật triển khai từ xa

Các ví dụ stdio cục bộ dựa vào việc khởi chạy tiến trình đáng tin cậy. Đưa một ví dụ ra sau
bộ lắng nghe mạng không tự động bổ sung xác thực hay phân quyền.
Với Streamable HTTP, mỗi yêu cầu cần có `Mcp-Method` tương ứng và, khi
được yêu cầu, các `Mcp-Name` header. Cổng kết nối phải giữ nguyên phần thân và siêu dữ liệu
bắt buộc, xác thực hoặc chuyển tiếp đúng thách thức xác thực và
không đưa trở lại session-ID đã bị loại bỏ hoặc luồng `/sse` cũ.

Azure API Management là một ví dụ về cổng kết nối. Nó có thể áp dụng chính sách và
giới hạn tốc độ yêu cầu, nhưng máy chủ vẫn phải kiểm tra rằng token được cấp
cho chính nó và người gọi được phép thực hiện thao tác được yêu cầu. Đừng chuyển tiếp thẳng một
token dành cho tài nguyên khác đến dịch vụ phụ trợ.
Loại bỏ thông tin xác thực và nội dung yêu cầu nhạy cảm khỏi nhật ký.

Thực hiện bài tập triển khai này sau khi ví dụ cục bộ chạy thành công:

1. Chọn ví dụ HTTP và ghi lại cổng, điểm cuối và môi trường chạy thực tế.
2. Đóng gói mã nguồn hiện tại, không dùng mẫu bên ngoài cũ được cho là
   tương thích với giao thức. Lưu bí mật trong kho bí mật của nền tảng.
3. Cấu hình HTTPS và phân quyền trước khi mở quyền truy cập công khai. Kiểm tra để
   đảm bảo token dành cho máy chủ này và chỉ cấp những quyền mà
   người gọi cần.
4. Cấu hình cách xử lý/header của yêu cầu từ cổng kết nối và giới hạn kích thước yêu cầu,
   thời gian thực thi và tốc độ.
5. Dùng ứng dụng khách SDK thực để xác minh việc khám phá và một thao tác được phép thông qua
   cổng kết nối. Đồng thời xác minh rằng token bị thiếu, sai đối tượng nhận, không đủ
   quyền và header tên/phương thức mâu thuẫn đều dẫn đến thất bại.
6. Kiểm tra việc dọn dẹp, luân chuyển thông tin xác thực và khả năng quan sát mà không ghi nhật ký
   token hoặc nội dung riêng tư thô.

Các ví dụ cục bộ không cấu hình triển khai từ xa, nhà cung cấp danh tính
hay chính sách cổng kết nối. Hãy xác minh riêng từng phần trước khi công khai dịch vụ.
Việc cấp phát tài nguyên có thể phát sinh chi phí; hãy dùng gói đăng ký thử nghiệm và dọn dẹp
tài nguyên.

Xem [đặc tả phân quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [các bài học về bảo mật](../02-Security/README.md) trước khi triển khai.

## Bài tập

Thiết kế một quy trình cho vấn đề trong lĩnh vực của bạn:

1. Xác định ba hoặc bốn thao tác hữu ích cùng các quyền cần thiết.
2. Vẽ sơ đồ tương tác giữa máy chủ chủ quản, nhà cung cấp mô hình, ứng dụng khách MCP và máy chủ.
3. Triển khai một thao tác bằng mẫu SDK thực tế của một ví dụ có thể chạy.
4. Thêm lời nhắc mô tả cách sử dụng mà không cấp thêm quyền.
5. Kiểm thử thực thi thành công, đầu vào không hợp lệ, từ chối và yêu cầu lặp lại.
6. Quyết định trạng thái nào cần mã định danh rõ ràng, thời hạn hết hiệu lực hoặc khóa thao tác.

## Kiểm tra mức độ hiểu bài

1. Công cụ, tài nguyên và lời nhắc khác nhau như thế nào?
2. Vì sao chỉ xác thực lược đồ không phân quyền cho một lời gọi công cụ?
3. Ứng dụng khách phải xử lý con trỏ phân trang như thế nào?

**Đáp án:** Công cụ thực hiện một thao tác, tài nguyên cung cấp ngữ cảnh và
lời nhắc cung cấp các thông điệp có thể tái sử dụng. Phân quyền quyết định riêng việc
người gọi có được phép thực hiện thao tác hay không. Gửi lại con trỏ nguyên vẹn cho đến khi
máy chủ không trả về con trỏ tiếp theo.

## Tóm tắt và bước tiếp theo

Bạn đã lần theo một thao tác MCP cục bộ và xem xét những thay đổi ở ranh giới
mạng. Hãy tiếp tục với [phân trang](pagination/README.md) và
[bộ nhớ đệm](caching/README.md) để thực hiện các bài tập tùy chọn tập trung, sau đó áp dụng những gì
bạn đã học trong
[các phương pháp hay nhất](../08-BestPractices/README.md) và
[nghiên cứu tình huống](../09-CaseStudy/README.md). Để tìm hiểu sâu hơn theo nhánh tùy chọn, hãy xem
[các chủ đề nâng cao](../05-AdvancedTopics/README.md).

**Bài học trước:** [Triển khai máy chủ MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->