# Kiểm toán xác thực chương trình đào tạo MCP

> **Đường cơ sở lịch sử, ngày 2 tháng 12 năm 2026:** Báo cáo một phần này giữ nguyên các
> ảnh chụp kiểm toán gốc và kết quả mẫu; đây không phải báo cáo trạng thái
> di chuyển hiện tại hay xác nhận an ninh. Xem
> [báo cáo khắc phục](./REMEDIATION_REPORT.md) để biết các thay đổi sau đó, phạm vi
> xác minh hiện tại và các trở ngại còn lại. Báo cáo đi kèm đó đang được
> gửi riêng trong [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> liên kết tương đối của báo cáo yêu cầu tích hợp PR đó.
>
> **Đính chính, ngày 3 tháng 12 năm 2026:** Việc kiểm tra trạng thái thực tế của từng bản ghi trong cuộc kiểm toán điều phối
> cho thấy cả hai bản xuất gồm 185 bản ghi đều có
> **184 cảnh báo đang mở** (21 nghiêm trọng, 45 cao, 96 trung bình, 22 thấp) và một cảnh báo mức trung bình
> đã được khắc phục vào ngày 23 tháng 10, trước cuộc kiểm toán này. Một truy vấn độc lập
> có phân trang đã xác nhận các trạng thái này. Biểu ngữ đẩy lên ghi 184 cảnh báo là
> chính xác; 185 bản ghi được trả về không có nghĩa là có 185 cảnh báo đang mở. Không ghi nhận việc đóng cảnh báo trực tiếp
> nhờ các bản vá được đề xuất. Các số liệu ban đầu dưới đây được giữ lại
> như báo cáo lịch sử, không phải tổng số liệu trạng thái hiện tại đã điều chỉnh; xem
> [báo cáo khắc phục](./REMEDIATION_REPORT.md) để biết đối soát cuối cùng.
> Các cảnh báo Dependabot đã bị loại bỏ
> các cảnh báo quét mã đang mở và cảnh báo của kho lưu trữ đều trả về
> 0; các số liệu này không xác lập phạm vi bao phủ của trình quét. Quét bí mật
> trả về HTTP 404 và cài đặt bảo mật trả về HTTP 403/và 404, nên những nội dung này
> vẫn **CHƯA ĐƯỢC XÁC MINH**. Các bản vá trong PR đang mở không đồng nghĩa với việc cảnh báo đã được đóng trực tiếp.

## Tóm tắt điều hành

**Trạng thái: một phần; không phải xác nhận an ninh.** Cuộc kiểm toán này bắt đầu từ
`main` vào `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` ngày 2 tháng 12,
2026. Các bản dịch được tạo tự động và hình ảnh đã dịch không được đưa vào.
Mô tả bản sửa đề cập đến các yêu cầu kéo đã chuẩn bị, không phải những thay đổi đã
được hợp nhất vào `main`.

Đặc tả hiện hành vẫn là **2026-07-28**. Một số ví dụ đã thử nghiệm
dùng phiên bản đó; tám máy chủ JavaScript/TypeScript đã thử nghiệm vẫn thương lượng
phiên bản 2025-11-25. Đây là ví dụ tương thích cũ, không phải các bản
triển khai giao thức hiện hành.

Cả hai ảnh chụp GitHub có phân trang đều chứa **185 cảnh báo Dependabot đang mở**.
Không có cảnh báo nào bị loại bỏ, không có yêu cầu kéo nào được hợp nhất và không có bí mật nào được
xoay vòng. Không thể truy cập tính năng quét bí mật; phản hồi cảnh báo quét mã trống
không chứng minh rằng CodeQL bao phủ kho lưu trữ.

| Mức độ nghiêm trọng | Đang hoạt động trước đó | Đang hoạt động sau đó | Số lượng mới nằm ngoài phạm vi ban đầu theo đối chiếu cục bộ | Đã sạch trong nhánh main được kiểm toán | Vẫn bị ảnh hưởng hoặc chưa được nâng cấp theo đối chiếu cục bộ |
|---|---:|---:|---:|---:|---:|
| Nghiêm trọng | 21 | 21 | 4 | 2 | 15 |
| Cao | 45 | 45 | 36 | 0 | 9 |
| Trung bình | 97 | 97 | 89 | 1 | 7 |
| Thấp | 22 | 22 | 20 | 0 | 2 |
| Tổng | 185 | 185 | 149 | 3 | 33 |

Đây là **số lượng bản ghi cảnh báo**, chứ không phải số lỗ hổng duy nhất. Các so sánh phạm vi cục bộ
không phải là việc GitHub giải quyết cảnh báo, một lượt quét tư vấn bảo mật toàn diện mới
hay bằng chứng về khả năng khai thác. Số lượng trên GitHub không thay đổi cho đến khi
người bảo trì hợp nhất các thay đổi phù hợp và GitHub tính toán lại cảnh báo.

Báo cáo đi kèm có giới hạn truy cập chứa Sổ đăng ký cảnh báo gồm 185 dòng, các so sánh phiên bản
ban đầu và cuối cùng, mã định danh tư vấn bảo mật, nhóm sửa lỗi, từng
trở ngại và danh mục đầy đủ. Các bản xuất cảnh báo có xác thực dạng thô và
các ứng viên bí mật đã biên tập được cố ý **không đưa vào
kho lưu trữ công khai này**, theo [SECURITY.md](./SECURITY.md).
Báo cáo đi kèm và bằng chứng lệnh được lưu giữ cùng phiên kiểm toán.

## Đường cơ sở

Các nguồn chính thức được kiểm tra vào **ngày 2026-12-02 UTC**. Phiên bản gói không phải là
phiên bản giao thức, và thông báo phát hành không chứng minh rằng một mẫu có thể biên dịch.

| Thành phần | Bản ổn định mới nhất được ghi nhận | Nguồn và điều kiện |
|---|---|---|
| Đặc tả MCP | 2026-07-28 | [Đặc tả](https://modelcontextprotocol.io/specification), [ghi chú phát hành](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Lịch sử phát hành đầy đủ có phân trang không có bản phát hành hay RC nào mới hơn; 2026-07-28-RC có trước bản phát hành chính thức. |
| Python `mcp` | 2.3.0 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 trở lên. |
| SDK TypeScript dạng mô-đun | 2.4.0 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core và server-legacy là các gói riêng biệt. Bản phát hành Node adapter là 2.1.2. |
| TypeScript nguyên khối `@modelcontextprotocol/sdk` | 1.32.2 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Không cài SDK nguyên khối 2.4.0 không tồn tại. |
| C# `ModelContextProtocol` | 2.4.0 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Việc thực thi thời gian chạy vẫn chưa được xác minh ở đây. |
| SDK Java | 2.2.0 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Bản phát hành chính thức](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI và SDK Java nền tảng có số phiên bản khác nhau. |
| Rust `rmcp` | 3.12.1 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Không có | Không tìm thấy tệp kê khai phụ thuộc Go nào được theo dõi trong các mô-đun tiếng Anh đã kiểm toán. |
| MCP Inspector | Bản phát hành 2.17.0 | [Bản phát hành chính thức](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Bản sao npm được cấu hình báo cáo phiên bản 2.16.0; tính tương đương giữa các nơi phát hành và việc thực thi Inspector 2.17.0 **CHƯA ĐƯỢC XÁC MINH**. |
| Ủy quyền | 2026-07-28 | [Yêu cầu ủy quyền chính thức](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Các phương pháp bảo mật tốt nhất | 2026-07-28 | [Hướng dẫn bảo mật chính thức](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Sổ đăng ký cảnh báo

Sổ đăng ký có giới hạn truy cập có một dòng cho mỗi cảnh báo đang hoạt động, bao gồm nguồn,
số hiệu, GHSA/CVE, mức độ nghiêm trọng và điểm CVSS được cung cấp, gói, hệ sinh thái, tệp kê khai,
mô-đun, phạm vi bị ảnh hưởng, phiên bản đã vá, quan hệ và phạm vi phụ thuộc,
PR Dependabot, số ngày tuổi theo UTC, phiên bản đường cơ sở, phiên bản cuối cùng và cách xử lý.
Các trường bị thiếu được ghi là **CHƯA ĐƯỢC XÁC MINH**, không suy đoán.

Bản xuất bao gồm tất cả các trang cảnh báo Dependabot đang mở và đã bị loại bỏ, cảnh báo quét mã đang mở
và cảnh báo của kho lưu trữ. Cả hai ảnh chụp đều trả về:

| Nguồn | Kết quả ghi nhận |
|---|---|
| Cảnh báo Dependabot đang mở | 185: 179 npm, 2 pip, 4 Rust |
| Cảnh báo Dependabot đã bị loại bỏ | 0 |
| Cảnh báo quét mã đang mở | 0; chưa xác minh việc bật trình quét và phạm vi ngôn ngữ |
| Cảnh báo quét bí mật đang mở | **CHƯA ĐƯỢC XÁC MINH: HTTP 404**, đã tắt hoặc không thể truy cập |
| Cảnh báo bảo mật của kho lưu trữ | 0 |
| PR Dependabot đang mở | 0; không có PR Dependabot nào để xem xét hoặc hợp nhất |

Ba cảnh báo đang hoạt động đã lỗi thời so với các tệp `main` khóa đã kiểm toán. Phần
phụ lục có giới hạn truy cập ghi lại bằng chứng chính xác và đề xuất tính toán lại trước khi
cân nhắc việc `inaccurate` loại bỏ. Không tính chúng vào các bản sửa này.
Các nhóm chưa được giải quyết khác đều có vai trò chủ sở hữu được nêu tên, trở ngại cụ thể và
biện pháp giảm thiểu tạm thời; kho lưu trữ chưa chỉ định chủ sở hữu cá nhân nào.

### Các yêu cầu kéo đã chuẩn bị

| Phạm vi | Yêu cầu kéo | Số bản ghi cảnh báo ban đầu được xử lý | Giới hạn |
|---|---|---:|---|
| Mô-đun 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Cả 12 kiểm thử xác thực đều đạt; điều này không có nghĩa là npm-audit không phát hiện vấn đề. |
| Mô-đun 03 npm và các máy tính | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Hai lệnh kiểm thử giữ chỗ thất bại; không thể cài đặt sạch basic-host; việc di chuyển SDK cũ chưa hoàn tất. |
| Tệp khóa bài thực hành Mô-đun 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Hai mục mồ côi trong tệp khóa đã được vá từ trước cũng bị xóa; các thao tác Git/trên máy tính để bàn bên ngoài chưa được thực hiện. |

Đã dùng cách phân giải nguyên bản của trình quản lý gói. Các giá trị toàn vẹn SHA512 hiện có
được giữ lại cho các cấu phần npm không thay đổi. Tệp khóa Python giữ nguyên URL tạo tác công khai
và mã băm ban đầu; đồ thị phụ thuộc khớp với quá trình tái tạo `uv`
nguyên bản. Không cố ý đưa vào URL registry dành riêng cho bản sao.
Mô-đun 04 không có thay đổi phụ thuộc ròng: nỗ lực cập nhật không giải quyết được
các cảnh báo còn lại.

## Danh mục

Danh mục tĩnh bao gồm **77 thư mục gốc mẫu tiềm năng/của bài thực hành** và **46
tệp kê khai phụ thuộc** trong các mô-đun từ 00 đến 12. Một số thư mục gốc là bài học bao quát
hoặc bài thực hành mã nhúng; điều này không có nghĩa là có 77 ứng dụng có thể chạy độc lập
hay đã liệt kê đầy đủ mọi đoạn mã trong khối mã.

<!-- audit:inventory-summary -->

| Loại được phát hiện | Thư mục gốc tiềm năng |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/đoạn mã nhúng | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Danh mục có giới hạn truy cập cung cấp các trường theo yêu cầu cho từng thư mục gốc: mô-đun, đường dẫn,
ngôn ngữ, môi trường chạy được khai báo, khai báo SDK MCP và phiên bản đã phân giải nếu
có, phiên bản giao thức được đề cập và quan sát thấy, dấu hiệu vận chuyển, trạng thái rà soát
xác thực, phát hiện kiểm thử, trạng thái rà soát các bước chạy trong README/và số lượng cảnh báo theo mức độ nghiêm trọng. Các trường hợp khớp từ khóa
được nêu rõ là không phải bằng chứng về hành vi ủy quyền
hay vận chuyển chính xác.

### Ghim phiên bản và quyết định tương thích

- Các gói TypeScript dạng mô-đun hiện hành trong mẫu xác thực phân giải thành SDK 2.4.0;
  các dải phiên bản trong tệp kê khai tương thích với nhánh ổn định đó.
- Các ví dụ SDK nguyên khối 1.x đã thử nghiệm vẫn thuộc phiên bản cũ. Giữ nguyên nhãn của chúng cho đến khi
  imports, API, tệp kê khai, client và kiểm tra giao thức được di chuyển đồng bộ; chỉ riêng việc
  biên dịch TypeScript thành công là chưa đủ.
- Phần giới hạn của Python trong `<2` nghiên cứu tình huống bảo đảm khả năng tương thích Chainlit/Semantic Kernel
  đã vượt qua lần phân giải mới với các ràng buộc `pip-audit`. Gỡ bỏ
  giới hạn mà chưa kiểm thử tích hợp là **CHƯA ĐƯỢC XÁC MINH**.
- Các khai báo Rust `rmcp` 2.1.0 tụt hậu so với bản ổn định 3.12.1. Các ví dụ Java dùng Spring
  AI 2.0.2 tụt hậu so với 2.1.0. Cần có bộ công cụ còn thiếu để xác nhận tính tương thích và khắc phục
  trong các điều kiện đó; không áp dụng nâng cấp phiên bản chính nào chưa được kiểm thử.
- Các khai báo C# ở phiên bản 2.4.0 khớp với đường cơ sở SDK được quan sát, nhưng việc khôi phục gói,
  biên dịch, kiểm thử và thực thi giao thức vẫn **CHƯA ĐƯỢC XÁC MINH**.
- Các phần phụ thuộc của Inspector bao gồm các cấu phần SDK cũ hơn và bản tiền phát hành. Sự
  khác biệt của bản sao khiến không thể khẳng định rằng Inspector mới nhất đã được cài đặt.

Phụ lục có giới hạn truy cập bao gồm chỉ mục ghim phiên bản theo dòng nguồn và các quyết định.
Các đề cập trong văn xuôi không tự động được xem là giới hạn phụ thuộc được thực thi.

## Tính phù hợp với đặc tả

Các trạng thái dưới đây áp dụng cho **bằng chứng được trích dẫn**, chứ không phải mọi trường hợp xuất hiện trong
kho lưu trữ. Tài liệu chính xác không đồng nghĩa với tính phù hợp lúc chạy.

<!-- audit:conformance -->

| Yêu cầu | Đánh giá | Tệp/bằng chứng dòng | Điều kiện |
|---|---|---|---|
| Lõi không trạng thái và siêu dữ liệu yêu cầu | Đúng trong hướng dẫn; mã cũ vẫn còn | `01-CoreConcepts/mcp-2026-07-28.md:73` | Đã vượt qua bảy lượt kiểm tra khám phá Python hiện đại; tám mục tiêu JS/TS đã thử nghiệm vẫn dùng quá trình bắt tay cũ. |
| Lỗi khám phá và phiên bản | Đúng trong hướng dẫn và tập con hiện đại đã thử nghiệm | `01-CoreConcepts/mcp-2026-07-28.md:73` | Bảy mục tiêu từ chối phiên bản không được hỗ trợ với mã -32022. |
| Tiêu đề định tuyến và GET đã bị loại bỏ/khả năng tiếp tục | Đúng trong hướng dẫn; các mẫu HTTP khác CHƯA ĐƯỢC XÁC MINH | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Kiểm thử HTTP xác thực đạt; không có xác nhận tính phù hợp HTTP trên toàn kho lưu trữ. |
| Yêu cầu và phản hồi đầu vào MRTR | Ví dụ sai đã được sửa | `01-CoreConcepts/mcp-2026-07-28.md:106` | Ví dụ hiện dùng method/params và lược đồ đối tượng; InputRequiredResult đã được xác thực theo kiểu của MCP 2.3.0. |
| resultType bắt buộc | Đã bổ sung giải thích còn thiếu; tập con đã thử nghiệm là chính xác | `01-CoreConcepts/mcp-2026-07-28.md:135` | Tất cả phản hồi smoke test hiện đại thành công được quan sát đều có trường complete. |
| Ping và logging đã bị loại bỏ/setLevel | Đã bổ sung giải thích còn thiếu | `01-CoreConcepts/mcp-2026-07-28.md:151` | Đã ghi lại mức nhật ký theo từng yêu cầu; chưa kiểm tra toàn diện việc vắng mặt các phương thức này. |
| Tasks và phần mở rộng | Đúng trong hướng dẫn; nhãn trong cẩm nang học tập đã được sửa | `01-CoreConcepts/mcp-2026-07-28.md:170` | Các tích hợp Tasks thử nghiệm chưa được thực thi đầy đủ. |
| Trường bộ nhớ đệm và danh sách xác định | Đã sửa phần giải thích chưa đầy đủ; tập con thử nghiệm đã được quan sát | `01-CoreConcepts/mcp-2026-07-28.md:144` | Đã kiểm tra các phản hồi smoke test hiện đại có thể lưu vào bộ nhớ đệm; danh sách công cụ lặp lại giữ nguyên thứ tự trong mỗi tiến trình. |
| Lỗi tài nguyên không tồn tại -32602 | Đúng trong hướng dẫn; phạm vi kiểm tra lỗi lúc chạy CHƯA ĐƯỢC XÁC MINH | `01-CoreConcepts/mcp-2026-07-28.md:225` | Không khẳng định rằng đã kiểm thử nhánh tài nguyên không tồn tại của mọi máy chủ. |
| Lấy mẫu 3.14 | Thông báo ngừng hỗ trợ và phần thay thế chính xác | `03-GettingStarted/14-sampling/README.md:4` | Các lệnh gọi thay thế dựa trên provider CHƯA ĐƯỢC XÁC MINH khi không có thông tin xác thực. |
| Các gốc 5.4 | Thông báo ngừng hỗ trợ và phần thay thế chính xác | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Các gốc được nêu rõ không phải là cơ chế kiểm soát quyền truy cập. |
| Lấy mẫu 5.6 | Thông báo ngừng hỗ trợ và phần thay thế chính xác | `05-AdvancedTopics/mcp-sampling/README.md:4` | Điều chỉnh/ví dụ về provider chưa được chạy kiểm tra toàn diện. |
| Các handle dùng chung giữa nhiều lệnh gọi | Đã chính xác trong hướng dẫn; đã bổ sung phần làm rõ về quyền hạn | `01-CoreConcepts/mcp-2026-07-28.md:93` | Đã ghi lại việc liên kết với bên gọi, phân quyền theo từng thao tác, thời hạn hết hiệu lực và thu hồi. |
| Máy chủ lưu trữ/máy khách/máy chủ/thuật ngữ mô hình | Chính xác trong các định nghĩa cốt lõi được lấy mẫu; chưa xác minh toàn bộ | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Máy chủ lưu trữ tạo các thành phần máy khách; ý định của mô hình tự nó không cấu thành việc triển khai truyền tải MCP. |

<!-- /audit:conformance -->

Bảy mục tiêu Python chấp nhận việc khám phá vào 2026-07-28 và từ chối phiên bản không được hỗ trợ
với `-32022`; tám mục tiêu JavaScript/TypeScript thương lượng phiên bản cũ
Các yêu cầu lặp lại `tools/list` có thứ tự ổn định trong
mỗi tiến trình đã kiểm tra. Điều này không chứng minh thứ tự nhất quán giữa các thực thể hoặc toàn bộ
các tình huống trong bộ kiểm thử tuân thủ.

## Kết quả mẫu

**ĐẠT** bên dưới nghĩa là bước kiểm tra được nêu đã đạt, không có nghĩa mọi tình huống được yêu cầu
từ đầu đến cuối đều đã đạt. **ĐÃ KHẮC PHỤC** chỉ ra lỗi đã được tái hiện và khắc phục
. **KHÔNG ĐẠT** nghĩa là bước kiểm tra đã thực thi nhưng không đạt. **BỊ CHẶN** nghĩa là phạm vi kiểm thử bắt buộc
chưa hoàn tất. Ma trận đầy đủ theo từng gốc được trình bày bên dưới.

<!-- audit:sample-results -->

| Gốc | Các bước kiểm tra đã thực thi | Trạng thái | Điều kiện kèm theo |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Gói npm ĐẠT | BỊ CHẶN | Các bước kiểm tra bản dựng/và cài đặt đã đạt; phạm vi kiểm thử tích hợp/đầy đủ cho mẫu vẫn chưa hoàn tất |
| `03-GettingStarted/01-first-server/solution/dotnet` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/01-first-server/solution/java` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/01-first-server/solution/python` | stdio ĐẠT (2026-07-28) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/01-first-server/solution/typescript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/02-client` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/02-client/solution/dotnet` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/02-client/solution/java` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/02-client/solution/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/02-client/solution/rust` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/02-client/solution/server` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/02-client/solution/typescript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/03-llm-client/solution/java` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/03-llm-client/solution/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/03-llm-client/solution/rust` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/03-llm-client/solution/typescript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio ĐẠT (2026-07-28) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/06-http-streaming/solution/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/10-advanced/code/python` | stdio ĐẠT (2026-07-28) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | Gói npm KHÔNG ĐẠT | KHÔNG ĐẠT | Bản dựng đã đạt; bài kiểm thử được khai báo chỉ là phần giữ chỗ và không đạt |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Gói npm ĐẠT | BỊ CHẶN | Các bước kiểm tra bản dựng/và cài đặt đã đạt; phạm vi kiểm thử tích hợp/đầy đủ cho mẫu vẫn chưa hoàn tất |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Gói npm ĐẠT | BỊ CHẶN | Các bước kiểm tra bản dựng/và cài đặt đã đạt; phạm vi kiểm thử tích hợp/đầy đủ cho mẫu vẫn chưa hoàn tất |
| `03-GettingStarted/11-simple-auth/solution/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Gói npm ĐẠT | BỊ CHẶN | Các bước kiểm tra bản dựng/và cài đặt đã đạt; phạm vi kiểm thử tích hợp/đầy đủ cho mẫu vẫn chưa hoàn tất |
| `03-GettingStarted/14-sampling/code/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/14-sampling/solution/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Gói npm KHÔNG ĐẠT | KHÔNG ĐẠT | Bản dựng đã đạt; bài kiểm thử được khai báo chỉ là phần giữ chỗ và không đạt |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Gói npm KHÔNG ĐẠT | BỊ CHẶN | Không thể cài đặt sạch do thiếu hiện vật cần thiết trên máy nhân bản |
| `03-GettingStarted/samples/csharp/src` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/samples/java/calculator` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/samples/javascript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | ĐÃ KHẮC PHỤC | Đã khắc phục lỗi giao thức stdout được tái hiện; kiểm thử hồi quy số học và chia cho không đã đạt |
| `03-GettingStarted/samples/python` | stdio ĐẠT (2026-07-28); 2 bài kiểm thử pytest và các bước kiểm tra trực tiếp hàm giao thức/ĐẠT | ĐẠT | Các bước kiểm tra stdio của máy tính đã đạt; đây không phải chứng nhận tuân thủ tổng quát |
| `03-GettingStarted/samples/rust` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `03-GettingStarted/samples/typescript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | ĐÃ KHẮC PHỤC | Đã khắc phục lỗi giao thức stdout được tái hiện; kiểm thử hồi quy số học và chia cho không đã đạt |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `04-PracticalImplementation/samples/java/containerapp` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `04-PracticalImplementation/samples/javascript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `04-PracticalImplementation/samples/python` | stdio ĐẠT (2026-07-28) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `04-PracticalImplementation/samples/typescript` | Gói npm ĐẠT; stdio ĐẠT (2025-11-25) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `05-AdvancedTopics` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `05-AdvancedTopics/mcp-oauth2-demo` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `05-AdvancedTopics/web-search-mcp` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `08-BestPractices/reliability-sidecars/python` | 6 trường hợp unittest ĐẠT | ĐẠT | Đã kiểm thử bài thực hành độ tin cậy cục bộ được ghi lại; không tuyên bố tích hợp với dịch vụ lưu trữ |
| `09-CaseStudy/docs-mcp/solution/python` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio ĐẠT (2026-07-28) | BỊ CHẶN | Kiểm tra nhanh stdio đã đạt; không phải xác thực toàn diện theo README/trên đám mây/qua HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Gói npm ĐẠT | BỊ CHẶN | Các bước kiểm tra bản dựng/và cài đặt đã đạt; phạm vi kiểm thử tích hợp/đầy đủ cho mẫu vẫn chưa hoàn tất |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BỊ CHẶN (2026-07-28) | BỊ CHẶN | Khám phá/kiểm tra thời tiết giả lập đã đạt; cố ý không gọi các công cụ Git bên ngoài và VS Code |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Gói npm ĐẠT | BỊ CHẶN | Các bước kiểm tra bản dựng/và cài đặt đã đạt; phạm vi kiểm thử tích hợp/đầy đủ cho mẫu vẫn chưa hoàn tất |
| `11-MCPServerHandsOnLabs/00-Introduction` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `11-MCPServerHandsOnLabs/01-Architecture` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `11-MCPServerHandsOnLabs/02-Security` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `11-MCPServerHandsOnLabs/03-Setup` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `11-MCPServerHandsOnLabs/04-Database` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Thời gian chạy CHƯA ĐƯỢC XÁC MINH; chỉ kiểm kê tĩnh | BỊ CHẶN | Thiết lập sạch chỉ dựa trên README, thời gian chạy/các lệnh gọi công cụ hoặc tích hợp bắt buộc chưa được kiểm thử đầy đủ |
| `11-MCPServerHandsOnLabs/06-Tools` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |
| `11-MCPServerHandsOnLabs/08-Testing` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |
| `11-MCPServerHandsOnLabs/09-VS-Code` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |
| `11-MCPServerHandsOnLabs/10-Deployment` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |
| `11-MCPServerHandsOnLabs/11-Monitoring` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | CHƯA XÁC MINH khi chạy; chỉ kiểm kê tĩnh | BỊ CHẶN | Chưa thực hiện đầy đủ thiết lập sạch chỉ từ README, các lệnh/công cụ khi chạy hoặc tích hợp bắt buộc |

<!-- /audit:sample-results -->

### Lệnh và đầu ra quan sát được

| Kiểm tra | Lệnh | Bằng chứng quan sát được |
|---|---|---|
| Kiểm tra dự án npm | Trong mỗi dự án trong số 17 dự án: `npm ci --ignore-scripts --no-audit --no-fund`, lệnh build đã khai báo, các bài kiểm thử đã khai báo nếu có | 14 nhóm lệnh thành công, 3 thất bại. Hầu hết dự án không có bài kiểm thử. Các tập lệnh vòng đời được chủ động vô hiệu hóa, vì vậy đây không phải là việc thực thi đúng nghĩa mọi quy trình thiết lập trong README. |
| Kiểm thử hồi quy máy tính | JavaScript `npm test`; TypeScript `npm test` build rồi chạy bài kiểm thử dùng chung | Cả hai đều thành công. Trước khi sửa lỗi, văn bản khởi động trong stdout khiến việc phân tích cú pháp JSON thất bại. Đã kiểm tra cả bốn công cụ số học và phép chia cho 0. |
| Xác thực TypeScript | `npm run build` và `npm test` | Build và 12 bài kiểm thử thành công. Chưa thử nghiệm đăng nhập qua nhà cung cấp xác thực bên ngoài. |
| Máy tính Python | `python -m pytest -q`; hiện có `test_calculator.py` | Hai bài kiểm thử pytest và các lượt kiểm tra trực tiếp giao thức/đều thành công. |
| Sidecar độ tin cậy | `python -m unittest discover` trong thư mục ví dụ của nó | Sáu bài kiểm thử thành công, bao gồm các trường hợp lỗi/khởi động lại/và đồng thời. |
| Kiểm tra nhanh giao thức Stdio | Theo từng phiên `smoke-stdio.py` khởi chạy từng máy chủ và gửi JSON-RPC | 14 PASS, 1 BỊ CHẶN. Đã thử nghiệm khám phá hoặc khởi tạo kiểu cũ, liệt kê công cụ lặp lại, các lệnh gọi công cụ an toàn đã được rà soát, tài nguyên được cung cấp/cùng các mẫu và lời nhắc. Các trường hiện đại bắt buộc `resultType` và trường bộ nhớ đệm đã được kiểm tra. |
| Cú pháp Python | Phân tích cú pháp tất cả tệp Python tiếng Anh được theo dõi bằng `ast.parse` | Đã phân tích cú pháp 39 tệp. Điều này không chứng minh tính đúng đắn khi chạy. |
| Khôi phục khóa phòng thí nghiệm | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Đã khôi phục cả hai tệp khóa chuẩn cuối cùng; mỗi tệp có 38 gói. Các kiểm tra nhanh dùng chính xác những môi trường phòng thí nghiệm này. |

Các dự án TypeScript nâng cao và MCP Apps my-app build thành công, nhưng các tập lệnh
kiểm thử đã khai báo của chúng chỉ là phần giữ chỗ bị lỗi. Basic-host không thể hoàn tất cài đặt sạch
vì mirror được cấu hình trả về 404 cho một tạo phẩm bắt buộc.
Không được âm thầm loại bỏ những lỗi này hoặc tuyên bố các mẫu đã được kiểm thử đầy đủ.

Node 24.23.0 và Python 3.13.14 được dùng trong công cụ kiểm toán cô lập. Máy chủ
có runtime .NET nhưng không có SDK .NET, cũng không có chuỗi công cụ Java/Maven hoặc Rust/Cargo.
Các bản build, bài kiểm thử, trình quét gốc và kiểm tra giao thức trực tiếp đó là **CHƯA XÁC MINH**.
Không thực hiện thay đổi runtime toàn cục nào trên máy dùng chung.

Mã dựa trên đám mây, việc ngừng sử dụng mô hình/tính khả dụng của triển khai, Azure
cấu hình, luồng OAuth trực tiếp qua nhà cung cấp, cô lập RLS cơ sở dữ liệu, tương tác VS Code
và hành vi HTTP ngoài các bài kiểm thử xác thực vẫn **CHƯA XÁC MINH**.
Không có thông tin xác thực nào được cung cấp. Không được mặc định các bí danh triển khai là
ID mô hình chuẩn. Không phải mọi đoạn trích README đều được biên dịch hoặc đối chiếu với
phần triển khai, và không bổ sung kiểm tra nhanh còn thiếu cho tất cả phòng thí nghiệm.

## Phát hiện bảo mật

### Rà soát nội dung

Tài liệu [hướng dẫn bảo mật nguồn](./02-Security/mcp-security-best-practices.md)
đã đề cập đến việc xác thực đối tượng nhận của mã thông báo, không chuyển tiếp, handle gắn với caller,
đặc quyền tối thiểu, ranh giới đầu vào, thay đổi định nghĩa công cụ và sự đồng thuận của proxy.
Mẫu [xác thực](./02-Security/samples/cimd-dcr-auth/README.md) phân biệt
việc xác thực của máy chủ tài nguyên với trách nhiệm của/máy chủ cấp quyền,
ưu tiên CIMD, ghi lại PKCE và các biện pháp kiểm soát SSRF, đồng thời đã kiểm thử JWT và
các bài kiểm thử phạm vi. Những nhận xét này không phải là một cuộc rà soát đầy đủ mọi đoạn mã bảo mật.

<!-- audit:security-coverage -->

| Chủ đề | Đánh giá | Tệp/bằng chứng dòng |
|---|---|---|
| OAuth 2.1 / PKCE | Có trong thiết lập xác thực; luồng nhà cung cấp trực tiếp CHƯA XÁC MINH | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Siêu dữ liệu tài nguyên được bảo vệ và chỉ báo tài nguyên | Có trong hướng dẫn xác thực; khả năng tương tác giữa các nhà cung cấp CHƯA XÁC MINH | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Xác thực đối tượng nhận / không chuyển tiếp | Có; JWT/các bài kiểm thử phạm vi trong mẫu xác thực đều thành công | `02-Security/mcp-security-best-practices.md:42` |
| Xác thực issuer theo RFC 9207 | Đã sửa quy tắc issuer bị thiếu có điều kiện; luồng trình duyệt client CHƯA XÁC MINH | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Ưu tiên CIMD / DCR không còn được khuyến nghị | Có; đã kiểm thử phân loại cơ chế | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Có; toàn bộ phần triển khai proxy CHƯA XÁC MINH | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Được ghi nhận là trách nhiệm của máy chủ cấp quyền; phạm vi triển khai CHƯA XÁC MINH | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Chiếm đoạt phiên và handle | Có đối với handle; mọi phiên cũ được giữ lại CHƯA XÁC MINH | `02-Security/mcp-security-best-practices.md:56` |
| Chèn lời nhắc, đầu độc và rug pull | Ranh giới/các biện pháp kiểm soát thay đổi siêu dữ liệu đã có; hiệu quả CHƯA XÁC MINH | `02-Security/mcp-security-best-practices.md:76` |
| Đặc quyền tối thiểu và xác thực đầu vào | Có; không chứng minh mọi ví dụ nhúng đều thực thi chúng | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | CHƯA XÁC MINH trên toàn bộ ví dụ HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Xử lý bí mật và token/ghi nhật ký PII | Phạm vi quét một phần; lịch sử và mọi đường dẫn ghi nhật ký CHƯA XÁC MINH | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID và RLS cơ sở dữ liệu | Đã kiểm tra văn bản chọn lọc; cô lập tenant và luồng danh tính trực tiếp CHƯA XÁC MINH | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Văn bản hướng dẫn đã sửa giải thích việc từ chối issuer bị thiếu có điều kiện`iss` ;
trạng thái MRTR được bảo vệ toàn vẹn và việc cấp quyền trong mọi thao tác handle.
Cơ sở dữ liệu, OAuth nâng cao, Entra ID và các ví dụ nhúng lớn khác
vẫn cần được kiểm tra khi chạy và rà soát ngữ nghĩa từng dòng. Không khẳng định rằng
mọi thao tác cấp quyền, shell, SQL, đường dẫn tệp, Origin, ghi nhật ký token hay xử lý PII
đều an toàn.

### Phạm vi rà soát mã

Trợ lý rà soát bảo mật có sẵn trong môi trường này chỉ chấp nhận
các tệp đã thay đổi và từ chối rà soát đường cơ sở khi diff ban đầu trống. Do đó
phản hồi về diff trống của công cụ **không phải** là đánh giá lỗ hổng đường cơ sở.
Ở đây không khẳng định có lỗ hổng mã nguồn đường cơ sở mới nào được xác nhận độc lập.

| # | Mức độ nghiêm trọng | Tệp | Dòng | Lỗ hổng | Độ tin cậy |
|---|----------|------|-------|---------------|------------|

Bảng trống ghi nhận **việc rà soát đường cơ sở chưa hoàn tất**, chứ không có nghĩa kho lưu trữ không có rủi ro.
Các cảnh báo phụ thuộc đã biết được liệt kê đầy đủ trong Sổ đăng ký cảnh báo bị hạn chế.
Các phát hiện mã nguồn có khả năng nhạy cảm phải tuân theo MSRC, không phải issue công khai.

### Trình quét phụ thuộc và bí mật

| Trình quét | Kết quả | Giới hạn phạm vi |
|---|---|---|
| `npm audit --package-lock-only --json` | Đã thử với cả 17 manifest npm; phần lớn bị chặn bởi HTTP 429 tại dịch vụ kiểm tra được cấu hình | Một lượt kiểm tra audit thành công sau đó ở dự án xác thực vẫn báo cáo một cảnh báo đã biết chưa được xử lý. Truy cập registry trực tiếp gặp lỗi TLS. Thất bại không đồng nghĩa không có lỗ hổng; phạm vi phát hiện cảnh báo mới vẫn chưa được xác minh. |
| `pip-audit` | Không có lỗ hổng đã biết trong cả năm manifest Python/đích phân giải đã được rà soát | Môi trường máy tính, requirements nâng cao, requirements bị giới hạn của nghiên cứu tình huống và cả hai môi trường phòng thí nghiệm đóng băng chính xác. pip của công cụ ban đầu đã lỗi thời được nâng cấp trong môi trường cô lập rồi kiểm tra lại. Đây là các lần phân giải mới hoặc kiểm tra môi trường chính xác như đã nêu, không phải quét mọi tệp khóa lịch sử. |
| Trình quét gốc NuGet | **CHƯA XÁC MINH** | `dotnet list package --vulnerable --include-transitive` cần SDK hiện không có. |
| OWASP dependency-check | **CHƯA XÁC MINH** | Java/Không có công cụ Maven. |
| `cargo audit` | **CHƯA XÁC MINH** | Rust/Không có công cụ Cargo. Bốn cảnh báo Rust vẫn được ghi nhận. |
| `govulncheck` | Không áp dụng | Không phát hiện manifest Go. |
| Gitleaks 8.30.1 | Ba phát hiện tiềm ẩn đã được biên tập ẩn danh trong cây làm việc | Quá trình phân loại riêng tư xác định một nội suy shell không chứa bí mật và hai JWT tài liệu đã hết hạn. Tính hợp lệ của chữ ký và việc các token đó hiện còn được chấp nhận hay không vẫn chưa được xác minh; không token nào được xác nhận là thông tin xác thực đang hoạt động. Đã loại trừ bản dịch được tạo, các phần phụ thuộc và bản build. Không quét lịch sử Git. |

Không xác định được cảnh báo ứng dụng mới nào đã được xác nhận ngoài sổ đăng ký đang hoạt động
qua các lượt quét bổ sung đã hoàn tất. Việc quét gốc chưa hoàn chỉnh đồng nghĩa đây không phải
là bằng chứng GitHub đã tìm thấy mọi vấn đề. Nếu một phát hiện tiềm ẩn là thông tin xác thực thật, hãy coi
nó là đã bị xâm phạm: chủ sở hữu phải xoay vòng ngay và quyết định có viết lại lịch sử
hay không. Không sao chép giá trị token vào issue, PR hoặc báo cáo này.

### Cài đặt bảo mật kho lưu trữ

Chỉ kiểm tra cài đặt; không thay đổi cài đặt nào.

| Cài đặt | Quan sát | Hành động đề xuất |
|---|---|---|
| Cảnh báo Dependabot | Có quyền đọc 185 cảnh báo đang hoạt động; endpoint cài đặt HTTP 404 | Quản trị viên nên xác nhận cài đặt và cho phép tính toán lại sau khi merge. |
| Cập nhật bảo mật | **CHƯA XÁC MINH: HTTP 404** | Cần quản trị viên xác minh; không có PR Dependabot đang mở không phải bằng chứng rằng tính năng cập nhật đã bị tắt. |
| Cập nhật phiên bản | Không tìm thấy tệp được theo dõi `.github/dependabot.yml` hoặc `.yaml` được phát hiện | Sau khi maintainer rà soát, hãy bổ sung phạm vi bao phủ cho mọi thư mục manifest và hệ sinh thái. |
| Thiết lập mặc định CodeQL/ngôn ngữ | **CHƯA XÁC MINH: HTTP 403**, cần quyền quản trị; không tìm thấy workflow CodeQL được theo dõi | Xác nhận cấu hình thực tế và phạm vi bao phủ các ngôn ngữ hiện có. |
| Quét bí mật/bảo vệ khi push | **CHƯA XÁC MINH**: endpoint cảnh báo trả về 404, phản hồi không có cài đặt bảo mật kho lưu trữ | Quản trị viên phải phân biệt tính năng bị tắt với quyền truy cập không đủ. |
| Báo cáo lỗ hổng riêng tư | API trả về rõ ràng `enabled: false` | Xác nhận chính sách với maintainer; MSRC là kênh báo cáo được tài liệu ghi nhận. Không bật kênh báo cáo cạnh tranh khi chưa được chấp thuận. |

## Vấn đề tài liệu

Trình kiểm tra liên kết đã phân tích **158 tệp Markdown tiếng Anh**, và phát hiện **599 vị trí liên kết nội bộ
cùng** và **601 đích bên ngoài duy nhất** trước báo cáo mới.
Công cụ tìm thấy 583 đường dẫn nội bộ hiện có và 16 vị trí đường dẫn bị thiếu. Kết quả bên ngoài
gồm 530 đích truy cập được, 34 trường hợp HTTP 404/410 ứng viên đã được xác nhận bằng GET,
27 phản hồi HTTP chưa xác minh, 9 lỗi mạng và 1 URL ví dụ cục bộ/đã bị bỏ qua.
Lỗi 404 khi cần xác thực hoặc phụ thuộc ngữ cảnh có thể không có nghĩa tài nguyên đã bị gỡ bỏ.

<!-- audit:links -->

| Nguồn | Đích | Phát hiện |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Đường dẫn bị thiếu (4 vị trí) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Đường dẫn bị thiếu (2 vị trí) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Đường dẫn bị thiếu (2 vị trí) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Đường dẫn bị thiếu (4 vị trí) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Đường dẫn bị thiếu (2 vị trí) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Đường dẫn bị thiếu (2 vị trí) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET trả về 404; thay thế CHƯA XÁC MINH |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET trả về 404; thay thế CHƯA XÁC MINH |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET trả về 404; thay thế CHƯA XÁC MINH |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET trả về 404; thay thế CHƯA XÁC MINH |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET trả về 404; thay thế CHƯA XÁC MINH |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET trả về 404; thay thế CHƯA XÁC MINH |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET trả về 404; thay thế CHƯA XÁC MINH |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; URL thay thế CHƯA ĐƯỢC XÁC MINH |

<!-- /audit:links -->

Các liên kết HTML thô, neo tiêu đề, URL được tạo động và URL bên trong
các ví dụ được đặt trong khối mã chưa được kiểm tra toàn diện. Bằng chứng hạn chế vẫn giữ lại
mọi URL/ánh xạ nguồn. Không đoán URL thay thế chỉ để bỏ qua một
lỗi kiểm tra.

README gốc và tài liệu hướng dẫn học tập hiện liên kết đến cuộc kiểm tra này và phân biệt các
mẫu cũ với khả năng cung cấp SDK hiện tại. Nhật ký thay đổi ghi lại các sửa đổi này.
README của hai máy tính tài liệu hóa giao thức cũ, yêu cầu kiểm thử và stderr thực tế của chúng.
Các đoạn mã khác và toàn bộ bảng chương trình học chưa được
đối chiếu toàn diện với mọi phần phụ thuộc đã thay đổi.

PR #1279 nâng mức yêu cầu phiên bản TypeScript trong README của máy chủ đầu tiên, ứng dụng khách và ứng dụng khách LLM
lên Node.js 20, phù hợp với bộ điều hợp Hono đã khóa thay vì cam kết tương thích với
Node.js 18. Tất cả các dải phiên bản Node được khóa trong những dự án đó
đều chấp nhận 20.0.0; đây là kiểm tra siêu dữ liệu, không phải chạy thử trên Node.js 20.

## Khắc phục theo mức độ ưu tiên

| Mức ưu tiên | Hành động | Mô-đun phụ trách/vai trò | Công sức |
|---|---|---|---|
| Nghiêm trọng | Rà soát và hợp nhất ba PR có phạm vi giới hạn, sau đó truy vấn lại cảnh báo; không mặc định chúng sẽ tự động đóng | Nhóm duy trì các Mô-đun 02, 03, 10 | M |
| Nghiêm trọng | Xử lý các nhóm khuyến cáo còn lại và xác thực mọi đường dẫn bị ảnh hưởng; các yếu tố cản trở nằm trong sổ đăng ký hạn chế | Nhóm duy trì các Mô-đun 03, 04, 10 và mẫu Rust | L |
| Cao | Phân loại riêng tư các ứng viên bí mật và cảnh báo quét bí mật không thể truy cập; chỉ luân chuyển thông tin xác thực khi xác định được thông tin xác thực thực sự | Chủ sở hữu bảo mật kho lưu trữ, chủ sở hữu thông tin xác thực | M |
| Cao | Hoàn tất đánh giá bảo mật mã nguồn cơ bản, quét hệ sinh thái gốc, kiểm tra HTTP, kiểm tra đám mây/và cơ sở dữ liệu, cùng các lượt cài đặt sạch chỉ theo README | Tất cả chủ sở hữu mẫu | L |
| Cao | Chuyển đổi các mẫu SDK cũ bằng kiểm thử hồi quy ở cấp giao thức; giữ nhãn cũ rõ ràng cho đến khi được xác minh | Các Mô-đun 03, 04, 09, 10 | L |
| Trung bình | Thay thế các bài kiểm thử chỗ giữ chỗ bị lỗi và bổ sung kiểm thử khói còn thiếu; hoàn thiện bằng chứng thực thi cho từng mẫu | Mô-đun 03 và các bài thực hành còn lại | L |
| Trung bình | Đối chiếu ba cảnh báo lỗi thời với biểu đồ phụ thuộc của nhánh mặc định trước khi bác bỏ có căn cứ | Quản trị viên bảo mật kho lưu trữ | S |
| Trung bình | Xác nhận các thiết lập bảo mật và bổ sung phạm vi kiểm tra cập nhật phiên bản dưới sự rà soát của nhóm duy trì | Quản trị viên kho lưu trữ | M |
| Thấp | Sửa các liên kết nội bộ đã xác nhận bị lỗi và xác minh URL thay thế cho các trường hợp URL bên ngoài trả về 404 | Các Mô-đun 02 đến 12 và điều hướng gốc | M |
| Thấp | Tạo lại bản dịch sau khi các thay đổi nguồn tiếng Anh được phê duyệt và hợp nhất | Nhóm phụ trách tự động hóa bản dịch | S |

## Các quyết định cần con người đưa ra

- Chỉ định người chịu trách nhiệm cho các nhóm cảnh báo chưa được giải quyết và các mẫu chưa hoàn tất
  việc thực thi; các vai trò phụ trách trong báo cáo này không phải là phân công cho cá nhân được nêu tên.
- Quyết định giữ lại các bài học cũ hay cấp kinh phí để chuyển đổi SDK được xác thực đầy đủ.
- Khôi phục quyền truy cập vào các tạo phẩm đã vá nhưng hiện không khả dụng, hoặc chọn
  các phương án thay thế được hỗ trợ sau khi rà soát tính tương thích. Không bỏ qua bước kiểm tra chứng chỉ.
- Chỉ quyết định bác bỏ cảnh báo sau khi kiểm tra bằng chứng về khả năng áp dụng bị hạn chế
  ở đây không có cảnh báo nào bị bác bỏ.
- Nếu bất kỳ ứng viên bí mật nào là thật, hãy luân chuyển thông tin đó và quyết định có cần
  viết lại lịch sử hay không. Không thực hiện luân chuyển thông tin xác thực hoặc thao tác phá hủy lịch sử nào.
- Yêu cầu quản trị viên xác minh các thiết lập trình quét không thể truy cập và quyết định liệu
  việc tắt báo cáo riêng tư có chủ đích theo chính sách MSRC hay không.
- Cung cấp môi trường kiểm thử đám mây/và cơ sở dữ liệu được phê duyệt, cùng thông tin xác thực thông qua
  các kênh bảo mật để hoàn tất những bước xác thực trực tiếp còn lại.

## Bằng chứng và kết luận

Phiên kiểm tra lưu giữ các bản xuất cảnh báo có dấu thời gian trước/và sau đó, lỗi API,
siêu dữ liệu phát hành chính thức, JSON kiểm kê và ghim phiên bản, nhật ký lệnh npm,
`pip-audit` kết quả, kết quả kiểm tra yêu cầu stdio chính xác, kết quả liên kết và một
báo cáo Gitleaks đã lược bỏ thông tin nhạy cảm. Tài liệu bổ trợ bị hạn chế tham chiếu đến các tạo phẩm này
mà không đưa thông tin xác thực hoặc hồ sơ bảo mật thô đã xác thực vào kho lưu trữ.

**Hiện hành theo đặc tả MCP mới nhất: một phần. Tất cả mẫu đều hoạt động:
chưa được xác định. An toàn: chưa được xác định.** Đường cơ sở đã được cập nhật và
các lỗi cụ thể trong tài liệu giảng dạy và máy tính đã được sửa, nhưng vẫn còn tám
máy chủ được quan sát đang dùng giao thức cũ và phần lớn phạm vi kiểm thử thực thi/và bảo mật
chưa được xác minh. Truy vấn trực tiếp gần nhất vẫn ghi nhận **185 cảnh báo Dependabot đang mở:
21 nghiêm trọng, 45 cao, 97 trung bình và 22 thấp**. Ba PR mới đưa 149 trường hợp cảnh báo ban đầu
ra ngoài các dải phiên bản được báo cáo trong môi trường cục bộ; ba cảnh báo trực tiếp khác
đã được xử lý trong main đã kiểm tra, còn 33 trường hợp vẫn bị ảnh hưởng hoặc chưa được khắc phục
trong môi trường cục bộ. Số lượng cảnh báo quét bí mật chưa rõ, không phải bằng không.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->