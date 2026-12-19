# Nhật ký thay đổi: Giáo trình MCP cho người mới bắt đầu

Tài liệu này ghi lại tất cả những thay đổi quan trọng đối với Giao thức Ngữ cảnh Mô hình (MCP) dành cho giáo trình Người mới bắt đầu. Các thay đổi được ghi theo thứ tự thời gian đảo ngược (thay đổi mới nhất trước).

## Ngày 10 tháng 12 năm 2026

### Làm mới công cụ, ví dụ mô hình và phần phụ thuộc

- Đã thêm một bài tập tùy chọn về [tra cứu mã cục bộ](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  sử dụng kho lưu trữ dùng một lần cùng máy khách và máy chủ stdio Python. Bài tập
  giải thích quyền của tiến trình, bộ nhớ đệm cục bộ và việc dữ liệu mô hình bị lộ.
- Cập nhật hướng dẫn Inspector hiện hành và các lệnh có thể chạy lên phiên bản đã vá
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Bản phát hành 2.17.0 trước đó bị ảnh hưởng bởi
  [khuyến cáo bảo mật từ upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Các bản ghi xác thực lịch sử vẫn giữ nguyên những phiên bản đã được kiểm thử.
- Thay các ví dụ dùng mô hình đã lỗi thời trong cấu hình Foundry Toolbox
  và [bài học tạo sinh trực tiếp](./05-AdvancedTopics/mcp-sampling/README.md)
  bằng `gpt-5.6-sol`. Mẫu tạo sinh sử dụng mức độ suy luận của Responses API
  thay cho temperature và giải thích giới hạn số token đầu ra.
- Cập nhật các phần phụ thuộc OpenAI, httpx2 và Azure Identity trong những mẫu bị ảnh hưởng.
  Mô-đun 10 hiện kiểm tra tính nhất quán của tệp khóa và xác thực các bản cài đặt `uv` và
  được kiểm tra hash `pip` ở chế độ CI.
- Ghim phiên bản `httpx2` của Mô-đun 11 vào `2.17.1`, tương thích với môi trường chạy Python 3.13 được tài liệu hóa
  và thêm `aiohttp`, cần thiết cho Azure Identity bất đồng bộ.
- Đã sửa các [C# liên kết trong bài học về máy khách](./03-GettingStarted/02-client/README.md)
  đến các ví dụ chính thức về prompt và tài nguyên.

## Ngày 5 tháng 12 năm 2026

### Khắc phục các vấn đề về mức độ sẵn sàng công khai

- Cập nhật `cross-spawn` bản ghi đè bất biến lên bản phát hành 7.1.1 từ upstream
  và làm mới các tệp khóa npm bị ảnh hưởng theo
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Điều này thay thế biện pháp giảm thiểu 7.1.0 trước đó để xử lý khuyến cáo mới được công bố;
  bản ghi di trú có ngày tháng vẫn được giữ nguyên.
- Loại bỏ các thuộc tính hành lý chưa được phê duyệt trước khi chuyển tiếp yêu cầu đến nhà cung cấp,
  và từ chối nhiều phương thức xác thực máy khách tại cả hai điểm cuối
  token cục bộ. Các trường hợp hồi quy Python và TypeScript bao quát các bản sửa lỗi.
- Làm mới mẫu báo cáo bảo mật của Microsoft và bỏ qua các biến thể
  môi trường cục bộ, đầu ra bản dựng lồng nhau và bộ nhớ đệm pytest, đồng thời giữ lại
  các mẫu môi trường.
- Xóa ba tệp MCP Apps được tạo tự động khỏi hệ thống quản lý mã nguồn. Hướng dẫn
  hiện yêu cầu dựng gói giao diện người dùng trước khi khởi động; bản dựng sạch và
  bài kiểm thử tài nguyên dùng SDK sẽ tạo lại đầu ra cần thiết.
- Sửa các bản tóm tắt mức độ tuân thủ hiện hành, cập nhật bằng chứng CI mẫu trong README
  thành lần chạy 37/37 trên nhánh chính mới nhất và thay đích đến của hai huy hiệu Watch
  và Star bị hỏng. Các kết quả kiểm tra có ngày tháng trước đó vẫn được giữ nguyên.

### Hoàn tất cổng tuân thủ/máy khách-máy chủ

- Thêm trình điều khiển SDK Python chỉ dùng loopback cho toàn bộ 32 kịch bản máy khách bắt buộc từ upstream,
  không có đường cơ sở lỗi và vẫn giữ bản ghi giao thức cho từng kịch bản.
- Thêm máy khách âm tính phải thất bại đúng ở bước kiểm tra thiếu siêu dữ liệu.
  Các bài kiểm thử runner từ chối bằng chứng bị thiếu, trường hợp bất ngờ vượt qua và lỗi không liên quan.
- Sửa lỗi cổng Python chuẩn làm đệm các phản hồi đăng ký theo dõi và thêm
  siêu dữ liệu nhận dạng bản sao. Bốn bước kiểm tra hiện vượt qua, giảm đường cơ sở từ
  34 xuống 30; các khoảng trống còn lại được nêu rõ, không tuyên bố tuân thủ hoàn toàn.
- Bản sửa Origin qua loopback tiếp theo giảm đường cơ sở xuống còn 29 bước kiểm tra,
  mỗi bước đều được gắn nhãn `not implemented in lesson scope`. Bộ kiểm thử tham chiếu riêng
  vượt qua 37/trong số 37 kịch bản máy chủ bắt buộc mà không có đường cơ sở; kết quả này
  không chứng nhận mẫu bài học basket.
- Cập nhật [tài liệu về cổng kiểm tra](./.github/conformance/README.md), bài kiểm thử
  bài học, ma trận năng lực và báo cáo triển khai. Điều này thay thế tuyên bố trước đó về
  cổng chỉ dành cho máy chủ; kết quả lịch sử vẫn còn trong lịch sử Git.

### Lưu giữ bằng chứng tương tác từ xa có ghi ngày tháng

- Đã thêm [các quan sát giao thức trên Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  một lần thăm dò khám phá vào tháng 7 bị từ chối và một kết nối legacy riêng biệt, rõ ràng
  đã thương lượng phiên bản 2025-06-18 và liệt kê công cụ. Không gọi công cụ hay dùng thông tin xác thực.
- Thêm trình quan sát không bắt buộc và năm bài kiểm thử ngoại tuyến để từ chối việc âm thầm hạ cấp,
  phân biệt các lỗi ủy quyền và ngăn danh mục legacy bị
  mô tả nhầm là bằng chứng tháng 7. CI mẫu cũng chạy lại chúng khi bản ghi thu thập thay đổi.
- Cập nhật ma trận năng lực và báo cáo triển khai, đồng thời giữ lại các
  lưu ý về điểm cuối lưu trữ trên Foundry và quan sát ngày 3 tháng 12.

## Ngày 4 tháng 12 năm 2026

### Khắc phục các thiếu sót trong bản tóm tắt quyết định liên quan đến môi trường sản xuất

- Đã thêm các bài thực hành, mỗi bài có bộ dữ liệu cục bộ và kiểm thử âm tính:
  - [Tác vụ bền vững](./05-AdvancedTopics/mcp-tasks/README.md): tham gia không bắt buộc,
    handle được lưu trữ bền vững, `tasks/update` đầu vào, ý định hủy và một
    người gọi khác bị từ chối.
  - [Chính sách cổng kết nối](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    định tuyến và `Mcp-Param-*` đối chiếu tiêu đề với phần thân, nâng cấp phạm vi quyền,
    và ngữ cảnh truy vết W3C.
  - [Phần tự chọn về xác thực doanh nghiệp](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    ủy quyền người dùng, thông tin xác thực máy khách và trao đổi EMA ID-JAG, với
    ba đối tượng nhận khác nhau.
  - [Khám phá không đồng nghĩa với tin cậy](./06-CommunityContributions/discover-vs-trust/README.md):
    xác thực `server.json` cục bộ, các phần mở rộng Beta được gắn nhãn theo giai đoạn và một
    phần tự chọn về Skills so sánh kỹ năng đáng tin cậy với kỹ năng đã bị thay đổi.
  - [Di trú một đối tác tháng 11](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    trace cũ và mới, lỗi khi âm thầm hạ cấp và thẻ di trú
    cho từng ngôn ngữ. Các giải pháp Python, TypeScript, C#, Rust và Java điều khiển cùng một nhóm đối tác cố định bằng SDK riêng, và mỗi giải pháp chứng minh rằng lỗi
    quyền không bao giờ khiến hệ thống chọn bản sửa đổi cũ hơn.
    Hai bản sao thực tế
  - [và](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    thiết kế công cụ [Đã mở rộng các bài học hiện có:](./08-BestPractices/tool-design/README.md).
- 3.18 bổ sung quy trình đồng ý ở chế độ URL.
  - 3.19 bổ sung khử trùng lặp ở cấp ứng dụng và trình ghi giao thức.
  - 5.4 hiện tập trung trước hết vào đối số tường minh, URI tài nguyên và ủy quyền.
  - 5.6 được đổi tên thành “Gọi trực tiếp một mô hình”.
  - Các câu về vòng đời trong 3.2 và 3.13 không còn khẳng định rằng yêu cầu đầu tiên luôn
  - có cùng một đặc điểm.
    Chuyển bài học cốt lõi không trạng thái sang Java và Rust, và bài học nhiều lượt trao đổi
- sang Java. Cả năm ngôn ngữ hiện phát lại cùng một bản ghi giao thức trong
  CI mẫu.
  Phát hiện rằng
- của TypeScript SDK 2.4.0 ngừng kiểm tra giao thức `serveStdio` phiên bản sau yêu cầu hiện đại đầu tiên. Mẫu cốt lõi không trạng thái TypeScript
  bổ sung bước kiểm tra được gắn nhãn cho từng yêu cầu, trả về
  , và `-32022`thẻ di trú TypeScript
  [giải thích lý do.](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Cập nhật các mẫu và bài kiểm thử C
- từ phiên bản# 2.4.0 lên 2.4.1. `ModelContextProtocol` Thêm quy trình tuân thủ từ upstream được ghim vào
- . Quy trình chạy máy chủ bài học 3.17
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`theo đường cơ sở đã ghi nhận các lỗi đã biết, yêu cầu máy chủ bộ dữ liệu kiểm thử
  vượt qua mọi kịch bản bắt buộc và yêu cầu máy chủ bị cố ý làm hỏng
  thất bại ở các bước kiểm tra phiên bản.
  Cập nhật
- : phạm vi 00–12, ma trận SDK có ngày tháng và `AGENTS.md`sự phân biệt giữa Inspector, khôi phục gói và kết quả tuân thủ.
  Đã thêm các bản chuyển thể TypeScript của
- bài thực hành bộ nhớ đệm
  [bài thực hành chính sách cổng kết nối](./04-PracticalImplementation/caching/typescript/README.md),
  và phần cốt lõi của [phần tự chọn về xác thực doanh nghiệp](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  Mỗi bài đều chạy trong CI mẫu.
  [Đã thêm trace được ghi lại vào](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  truyền phát thời gian thực
- và [các mô-đun phụ về độ tin cậy](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  “hỏi lại sau”, “báo cho tôi khi danh mục thay đổi” và “cho tôi biết yêu cầu này [đang tiến triển thế nào”, đặt cạnh nhau, mỗi loại có một trace lỗi.](./08-BestPractices/reliability-sidecars/README.md):
  Đã thêm
  ma trận năng lực
- ghi rõ bằng chứng hoặc lý do CHƯA XÁC MINH cho từng ô ngôn ngữ. [Thêm bài thực hành đăng ký theo dõi và bộ nhớ đệm](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Đã thêm

### bài học 3.19

- trong [Python: một luồng](./03-GettingStarted/19-subscriptions/README.md) có bộ lọc tài nguyên,
  bộ lọc đã được xác nhận và ID đăng ký theo dõi, xóa mục khỏi bộ nhớ đệm khi `subscriptions/listen` máy chủ đóng bình thường và tiếp tục lắng nghe với thao tác tải lại vì các sự kiện bị bỏ lỡ
  không được phát lại. Tám bài kiểm thử SDK chạy trong CI, bao gồm EOF truyền tải đột ngột, `ResourceUpdated`,
  kết nối mới, đối soát bộ nhớ đệm cũ và cập nhật sau phục hồi.
  Đã thêm
  bài thực hành bộ nhớ đệm
- vào [mô-đun 4:](./04-PracticalImplementation/caching/README.md) và
  gợi ý, `ttlMs` chế độ bộ nhớ đệm `cacheScope` xóa mục theo con trỏ cũ và kho dùng chung được phân vùng. Các phân vùng bộ nhớ đệm riêng tư `use`/`refresh`/`bypass` bao gồm thông tin xác thực đã được xác thực và ngữ cảnh ủy quyền hiệu lực,
  không chỉ có ID người dùng. Các kiểm thử hồi quy bao quát phạm vi quyền bị thu hẹp, việc xoay vòng token,
  thay đổi chính sách và thay đổi bên thuê đối với cùng một chủ thể.
  Sửa nhật ký thông báo của Inspector
  ví dụ ưu tiên khám phá, không phải một bước bắt tay
- bắt buộc (, các ghi chú về
  máy khách và khám phá trong bài học)các yêu cầu và mục tăng cường OAuth trong bài học bảo mật, cùng `ping` cách diễn đạt về phục hồi đăng ký theo dõi và các giai đoạn mở rộng trong hướng dẫn 2026-07-28.
  Các phương pháp hay nhất hiện liệt kê `_meta` kiểu kết quả từ phần mở rộng Tasks.
  Chuyển tiếp yêu cầu chia khúc qua cổng kết nối mới
  Sửa lỗi cổng kết nối TypeScript trong bài học 3.17 trả về HTTP 500 cho các yêu cầu chia khúc hợp lệ `task` bằng cách xóa tiêu đề transfer-encoding của yêu cầu đầu vào trước khi chuyển tiếp

### phần thân đã được đệm. Các bài kiểm thử giữa nhiều bản sao hiện gửi trực tiếp yêu cầu chia khúc

- qua cổng kết nối của từng ngôn ngữ, không dùng trình ghi kiểm thử.
  Vá phần phụ thuộc tạo tiến trình của các mẫu mới
  Ghim phần phụ thuộc bắc cầu
  của cả hai mẫu TypeScript mới vào

### bản ghi phát hành 7.1.0 đã xác minh từ upstream, giống các mẫu hiện có.

- Điều này khắc phục `cross-spawn` lỗi chèn lệnh vào tệp lệnh batch trên Windows
  và
  lỗi chèn đối số trên Windows [mà không thay đổi các phiên bản MCP SDK được ghim.](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Thêm mẫu yêu cầu người dùng nhiều lượt trao đổi [Đã thêm](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  bài học 3.18

### trong

- Python, TypeScript và C [: chọn kiểu không nhạy cảm với quyết định rõ ràng của người dùng,](./03-GettingStarted/18-multi-round-trip/README.md) trạng thái được bảo vệ, ID thử lại mới và phản hồi chính xác trạng thái.
  Đã thêm các bước kiểm tra năng lực, chấp nhận#từ chối
  hủy, đầu vào sai định dạng, giả mạo, hết hạn,
- liên kết đối số/với người gọi và phát lại trên máy chủ cùng máy khách SDK thực tế. Bản xem trước chỉ đọc; bảo vệ trạng thái không thực thi việc chỉ dùng một lần./Liên kết các bài học mới về yêu cầu người dùng và ngữ cảnh tường minh từ
  ghi chú thay thế Sampling/Các ví dụ dùng trực tiếp nhà cung cấp vẫn là phương án thay thế được khuyến nghị cho việc tạo sinh.
  Thêm mẫu không trạng thái hiện đại
- Đã thêm
  [bài học 3.17](./03-GettingStarted/14-sampling/README.md).
  bằng Python,

### TypeScript và C

- : khám phá thực tế, siêu dữ liệu yêu cầu độc lập, handle basket gắn rõ với [người gọi, tài liệu nằm trong danh sách cho phép và hai trình lắng nghe SDK](./03-GettingStarted/17-stateless-core/README.md) phía sau cổng kết nối phân phối luân phiên.
  Đã thêm bài kiểm thử giao thức và máy khách SDK cho việc tiếp tục giữa các bản sao, quyền sở hữu,#tính nhất quán của tiêu đề, lỗi phiên bản và gợi ý bộ nhớ đệm riêng tư. Ví dụ sử dụng
  danh tính giảng dạy loopback và bộ lưu trữ dùng chung trong tiến trình, không phải
  xác thực môi trường sản xuất hay lưu trữ phân tán.
- Vá các phần phụ thuộc dotenv dễ bị tấn công
  Cập nhật các giải pháp máy khách mô hình Python và xác thực theo phạm vi từ
  lên
  , phiên bản đầu tiên đã vá lỗi

### CVE-2026-28684

- Khuyến cáo liên quan đến việc đi theo liên kết tượng trưng khi
  `python-dotenv==1.2.1` ghi lại; các `1.2.2`mẫu này tải tệp môi trường thay vì gọi những API ghi bị ảnh hưởng.
  [Hai cảnh báo dotenv còn lại tham chiếu đến các tệp kê khai bài học 3.14 đã bị xóa trong](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  lớp gỡ bỏ. GitHub hiện báo các cảnh báo 1602 `.env` và 1603 đã được khắc phục sau khi các nội dung bị xóa
  xuất hiện trên nhánh mặc định; chúng không bị đóng thủ công.
- Xóa các mẫu MCP độc lập không hợp lệ
  Đã xóa danh sách máy khách Rust mồ côi: vòng đời legacy và đường dẫn anh em không tồn tại/được thay bằng
  máy khách Rust hiện đại

### Đã xóa mã Sampling độc lập, bài tập sản phẩm và phần so sánh trực tiếp với nhà cung cấp trùng lặp của bài học 3.14.

- Sampling vẫn bị khuyến cáo không dùng, kể cả
  trong MRTR;
  [nội dung thay thế](./03-GettingStarted/02-client/solution/rust/README.md).
- liên kết đến máy khách dùng trực tiếp nhà cung cấp, tạo sinh trực tiếp và tính năng yêu cầu người dùng hiện hành.
  Đã xóa danh sách máy khách Rust mồ côi: vòng đời legacy và đường dẫn anh em không tồn tại được thay bằng máy khách Rust hiện đại.
  Đã xóa mã Sampling độc lập, bài tập sản phẩm và phần so sánh trực tiếp với nhà cung cấp trùng lặp của bài học 3.14. [nội dung thay thế](./03-GettingStarted/14-sampling/README.md)
  liên kết đến máy khách dùng trực tiếp nhà cung cấp, tạo sinh trực tiếp và tính năng yêu cầu người dùng hiện hành.
- Đã cập nhật điều hướng và danh sách các mẫu trong bộ kiểm thử. Tính toàn vẹn của dữ liệu tiếp tục,
  thời hạn, yêu cầu/liên kết với bên gọi và các bước kiểm tra phát lại vẫn nằm trong một
  fixture kiểm thử chỉ dành cho elicitation; không cần payload Sampling đã bị ngừng hỗ trợ.
- Đã giữ lại [bài học về những thay đổi](./01-CoreConcepts/mcp-2026-07-28.md),
  các bài học về ngữ cảnh tường minh và tạo trực tiếp của Module 05, cùng các
  mục lịch sử bên dưới. Không có phiên bản SDK nào thay đổi và không thêm mẫu mới vào chương trình học.
- Các tệp bản dịch không được chỉnh sửa. Những nội dung bị xóa cụ thể, liên kết thay thế,
  giới hạn xác thực và nguồn tái tạo được ghi lại trong
  [sổ theo dõi migration](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Kiểm toán migration mẫu sang MCP 2026-07-28

Việc kiểm toán mọi mẫu theo [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
cho thấy kho lưu trữ đã sử dụng các SDK mục tiêu, nên migration có quy mô nhỏ. Danh mục
đầy đủ và kết quả nằm trong
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Máy chủ bài thực hành cơ sở dữ liệu (`11-MCPServerHandsOnLabs/solution`)** không còn gọi
  hàm hỗ trợ ghi log giao thức đã bị ngừng hỗ trợ của SDK. Công cụ báo cáo ghi số
  hàng đã được làm sạch vào stderr thông qua mô-đun `logging` của Python, vì khả năng Logging
  đã bị ngừng hỗ trợ trong 2026-07-28. Các bài kiểm thử giao thức và nội dung
  bài thực hành tiếng Anh đã được cập nhật tương ứng, và bộ kiểm thử hiện vượt qua khi các cảnh báo
  ngừng hỗ trợ được coi là lỗi.
- **Máy chủ stdio TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  hiện ghi đặc tả 2026-07-28 thay cho 2025-11-25 trong phần mô tả gói.
  Mã đã sử dụng điểm vào `serveStdio` hiện đại.
- Không có phiên bản SDK nào thay đổi; các phiên bản được ghim hiện tại đã khớp với mục tiêu hiện hành.

## Ngày 3 tháng 12 năm 2026

Các mục của ngày này được liệt kê theo thứ tự mới nhất trước.

### Phạm vi bao phủ Microsoft Foundry Toolbox (giai đoạn 1–3)

Được hợp nhất vào ngày 3 tháng 12 năm 2026 qua ba PR xếp chồng:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (giai đoạn 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (giai đoạn 2) và
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (giai đoạn 3),
mỗi PR đều dựa trên PR trước đó.

- **Giải thích sự khác biệt giữa Foundry Toolkit, Toolbox và MCP bridge** trong bài học 3.7 và
  bài học 5.13. Đã thêm các mục thuật ngữ có liên kết chéo cho Foundry Toolkit, Foundry
  Toolbox và MCP bridge, nâng
  [bảng thuật ngữ](./00-Introduction/glossary.md) lên 45 thuật ngữ (#1335).
- **Đã thêm bài học tùy chọn 3.16,
  [Foundry Toolbox là gì?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  được gắn nhãn *Tùy chọn – cần đám mây*. Bài học liệt kê các công cụ của một toolbox bằng MCP
  Inspector và một client Python, giải thích rằng `require_approval=always`
  không chặn lệnh gọi tại endpoint, và bao gồm các bước dọn dẹp. Các bài kiểm thử
  ngoại tuyến nằm trong `03-GettingStarted/tests/python/test_toolbox.py`; chưa thực hiện
  các lượt chạy trực tiếp với toolbox thực (#1336).
- **Đã thêm bài học tùy chọn 5.18,
  [Agent được lưu trữ với Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  được gắn nhãn *Tùy chọn – cần đám mây*, chỉ có mẫu Python và .NET. Một
  bên gọi hỏi người dùng trước khi sử dụng bất kỳ công cụ nào cần phê duyệt và từ chối khi không
  ai có thể trả lời. Bài học cũng đề cập đến việc ghim phiên bản, tìm kiếm công cụ và
  đăng nhập thay mặt người dùng, gắn nhãn các tính năng Preview và bao gồm
  các bước dọn dẹp. Các bài kiểm thử phê duyệt ngoại tuyến chạy trong CI (pytest cho Python và một
  trình chạy smoke test .NET); chưa thực hiện các lượt chạy trực tiếp với toolbox thực
  (#1337).
- **Liệt kê cả hai bài học là *Tùy chọn – cần đám mây*** trong README gốc,
  hướng dẫn học tập và danh sách bài học của Module 03 và Module 05. Mỗi mục
  đều nêu rằng bài học cần Azure (tài nguyên trả phí). Danh mục xác thực mẫu
  (`.github/samples.json`) hiện bao gồm mẫu Python của bài học 3.16 và các
  dự án .NET của bài học 5.18, còn Dependabot kiểm tra các gói NuGet trong
  `05-AdvancedTopics`.
- **Xác thực nhánh chính:** Tại `main` commit `8c13e61`,
  [lượt chạy xác thực mẫu](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  đã vượt qua cả 31 job (một job lựa chọn và 30 job dự án mẫu). Các job này
  bao gồm các bài kiểm thử Python của Module 03, bao phủ bài học 3.16, cùng các job
  Python và .NET của 5.18.
  [Lượt chạy CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  đã vượt qua cả sáu phân tích ngôn ngữ. Các lượt chạy xác thực mẫu cho hai
  commit hợp nhất trước đó đã bị hủy vì workflow hủy lượt chạy đang diễn ra
  khi có lần push mới hơn. Các bài kiểm thử mẫu chạy ngoại tuyến; không bài nào sử dụng
  toolbox trực tiếp, tài nguyên Azure hoặc mô hình đã triển khai.
- Khả năng tương thích của Toolbox với MCP `2026-07-28` chưa được kiểm thử trong
  khóa học này. Issue theo dõi,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), đã
  được đóng kèm ghi chú rằng việc xác thực đang được tiếp tục phối hợp với nhóm Toolbox.
  Không có kết quả kiểm thử tương thích nào được ghi lại ở đây.
- Các thay đổi trong nguồn tiếng Anh cần được dịch lại tự động, bao gồm các
  README của bài học và mẫu mới. Các bản dịch được tạo và hình ảnh đã dịch
  không được chỉnh sửa.

### Lộ trình học cho người mới và trạng thái hiện tại

Được hợp nhất trong các PR từ [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
đến [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), mỗi
lĩnh vực một PR. Đây chủ yếu là thay đổi tài liệu, nhưng bốn PR cũng
thay đổi mã, notebook hoặc bài kiểm thử (liệt kê bên dưới).

- **Đã định hướng lại README gốc** tập trung vào phần bắt đầu nhanh, mục tiêu học tập,
  lộ trình học năm giai đoạn, ước tính trình độ và thời gian, cùng kiến thức nền thiết yếu.
  Nội dung về trạng thái dành cho người bảo trì đã được chuyển khỏi phần dành cho người học sang
  nhật ký thay đổi này và [báo cáo khắc phục](./REMEDIATION_REPORT.md).
- **Đã thêm bảng thuật ngữ** gồm 42 thuật ngữ cốt lõi trong
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) và cập nhật
  phần [hướng dẫn học tập](./study_guide.md) với các lộ trình học, bao gồm một
  lộ trình rút gọn (00, 01, 03.01, 03.02, 03.13, sau đó là 02) kèm thời gian ước tính.
- **Đã chỉnh sửa cả 13 module (00-12)** cho người mới bắt đầu, với mục tiêu,
  điều kiện tiên quyết và các bước tiếp theo rõ ràng hơn. PR của mỗi module liệt kê các nguồn
  tiếng Anh đã thay đổi.
- **Đã thay đổi mã và bài kiểm thử cùng với các bài học:**
  - Các lệnh gọi công cụ do mô hình đề xuất hiện cần được phê duyệt trong các giải pháp LLM-client
    cho cả năm ngôn ngữ, và bài học MCP Apps gắn nhãn các thành phần điều khiển
    (#1332).
  - Giải pháp simple-auth TypeScript xử lý các tệp token trong một
    mô-đun riêng và có các bài kiểm thử token (#1332).
  - Đã thêm bài kiểm thử máy tính Python
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) và một
    bài kiểm thử tài liệu bài thực hành cơ sở dữ liệu
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Đã chỉnh sửa hai notebook của Module 05 (#1323) và cập nhật danh mục
    xác thực mẫu (`.github/samples.json`) cùng các bài kiểm thử của danh mục (#1332).
- **Xác thực nhánh chính:** Tại `main` commit `5fea3b7`,
  [lượt chạy xác thực mẫu](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  đã vượt qua cả 29 job (một job lựa chọn và 28 job dự án mẫu), và
  [lượt chạy CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  đã vượt qua cả sáu phân tích ngôn ngữ. Các con số này chỉ bao gồm những workflow đó.
  Chúng không chứng minh rằng mọi đoạn mã trong bài học đều chạy, và không bao phủ các
  nhà cung cấp trực tiếp, công cụ đồ họa hay công nghệ hỗ trợ, quyền riêng tư của tệp token
  trên Windows hoặc việc đóng bất kỳ cảnh báo bảo mật nào.
- Các thay đổi trong nguồn tiếng Anh cần được dịch lại tự động. Không có thay đổi bản dịch
  nào được hợp nhất kể từ ngày 2 tháng 12, vì vậy các bản dịch có thể chưa theo kịp
  những cập nhật này. Các bản dịch được tạo và hình ảnh đã dịch không được chỉnh sửa.

### Migration sang MCP 2026-07-28, phạm vi bao phủ CI và cập nhật phụ thuộc

Được hợp nhất vào ngày 3 tháng 12 năm 2026 trong các PR từ
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) đến
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Đã chuyển các bài học và mẫu do dự án cung cấp trong module 00-12** sang MCP
  `2026-07-28`: yêu cầu phi trạng thái, `server/discover`, siêu dữ liệu yêu cầu,
  `resultType`, và hướng dẫn cấp quyền và bảo mật đã được chỉnh sửa. Các PR
  của module: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), và
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Đã thay thế các ví dụ lỗi thời hoặc không được hỗ trợ** (API tự tạo,
  kênh phụ cũ và các tuyên bố về thống kê và tuân thủ không được hỗ trợ) bằng
  các ví dụ hiện hành có thể thực thi.
- **Đã hợp nhất các cập nhật phụ thuộc theo phạm vi module** cho các module 02, 03, 04 và
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), và
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Bản migration
  đầy đủ của Module 04 trong #1301 thay thế bản cập nhật tối thiểu #1282.
- **Đã thêm phạm vi xác thực và cập nhật mẫu** trong
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): một
  danh mục mẫu, xác thực native được lọc theo đường dẫn, khám phá manifest và
  phạm vi bao phủ Dependabot. PR cũng thêm [báo cáo khắc phục](./REMEDIATION_REPORT.md).
  Lệnh bị thiếu, mã thoát khác không và việc khám phá không tìm thấy bài kiểm thử sẽ gây lỗi thay vì
  bị bỏ qua.
- **Đã hợp nhất các cập nhật tài liệu lịch sử** trong
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Đã hợp nhất các cập nhật phụ thuộc thường lệ:** `@modelcontextprotocol/node` 2.1.0 trong
  mẫu xác thực CIMD/DCR (#1304), Spring Boot starter parent 4.2.0 (#1313),
  và pydantic, httpx và python-dotenv (#1314 đến #1317).
- Các bản vá đã hợp nhất không chứng minh rằng các cảnh báo bảo mật GitHub đã được đóng.
  Người bảo trì nên xác nhận trạng thái cảnh báo, việc quét bí mật và các
  thiết lập CodeQL thực tế bằng quyền truy cập được cấp vào tab Security. Chi tiết không được đưa vào
  tệp công khai này.

### Điều hướng đường cơ sở lịch sử và nội dung khắc phục

- Đã đánh dấu [báo cáo kiểm toán](./AUDIT_REPORT.md) là đường cơ sở lịch sử ngày 2 tháng 12
  mà không viết lại các số liệu hoặc kết quả mẫu ban đầu.
- Đã liên kết [báo cáo khắc phục](./REMEDIATION_REPORT.md) để xem các
  thay đổi tiếp theo, phạm vi xác minh hiện tại và các trở ngại còn lại. Tài liệu
  bổ trợ này đã được hợp nhất trong
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Đã làm rõ trách nhiệm của host, client, server và model trong
  README gốc và hướng dẫn học tập. Chỉ dựa vào phiên bản SDK không đủ để xác định sự phù hợp.
- Đã ghi lại ảnh chụp nhanh cảnh báo Dependabot được phân trang vào đầu ngày 3 tháng 12 (185
  bản ghi được trả về, một trong số đó đã được khắc phục) như dữ liệu lịch sử, không phải trạng thái
  cảnh báo hiện tại. Các bản vá đang mở không đồng nghĩa với việc cảnh báo đã được đóng; các thiết lập quét bí mật
  và bảo mật không thể truy cập vẫn chưa được xác minh.

## Ngày 2 tháng 12 năm 2026

### Kiểm toán xác thực và làm rõ giao thức

- Đã thêm [báo cáo kiểm toán](./AUDIT_REPORT.md) có ghi ngày, với đường cơ sở
  từ nguồn chính thức, danh mục mẫu, kết quả lệnh quan sát được, khoảng trống về phạm vi bao phủ và
  công việc tiếp theo được sắp xếp theo mức ưu tiên. Đây là kiểm toán một phần, không phải chứng nhận an toàn bảo mật
  hay tuyên bố rằng mọi mẫu đều hoạt động.
- Đã sửa ví dụ `2026-07-28` MRTR, các trường kết quả và bộ nhớ đệm bắt buộc,
  các phương thức truyền tải bị loại bỏ, yêu cầu khám phá và các bước kiểm tra bên phát hành
  phản hồi cấp quyền. Đã làm rõ việc bảo vệ tính toàn vẹn và liên kết với bên gọi đối với trạng thái được trả lại.
- Đã phân biệt các ví dụ SDK cũ được cố ý giữ lại với khả năng sử dụng
  SDK hiện tại và sửa các nhãn Tasks và SSE trong hướng dẫn học tập.
- Đã chuẩn bị các bản sửa lỗi phụ thuộc và calculator riêng theo từng mô-đun; trạng thái
  xác minh và hợp nhất được ghi lại trong báo cáo kiểm tra và, đối với
  quá trình di chuyển sau đó, trong [báo cáo khắc phục](./REMEDIATION_REPORT.md).
- Cũng được hợp nhất vào ngày 2 tháng 12: client Python hiện xử lý phân trang
  danh mục công cụ ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  đã sửa các liên kết tài nguyên advanced-security bị hỏng
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), các ví dụ Python
  được căn chỉnh theo những phiên bản MCP SDK được hỗ trợ
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), và
  các bản cập nhật phụ thuộc thường lệ đã được đưa vào (#1257 đến #1269 và #1273 đến
  #1276).
- Các thay đổi trong nguồn tiếng Anh cần được dịch lại tự động. Các bản dịch được tạo
  và hình ảnh đã dịch không bị chỉnh sửa.

## Ngày 9 tháng 9 năm 2026

### Căn chỉnh cuối cùng với đặc tả MCP 2026-07-28

Đã cập nhật chương trình học tiếng Anh từ hướng dẫn bản phát hành ứng viên và `2025-11-25`
hướng dẫn cơ sở sang đặc tả MCP `2026-07-28` cuối cùng.

- **Đã cập nhật**: các tham chiếu phiên bản hiện tại, liên kết đặc tả, hướng dẫn yêu cầu phi trạng thái,
  các tiêu đề Streamable HTTP, `server/discover`và vòng đời phần mở rộng Tasks trong 38 tệp tài liệu tiếng Anh.
  trên 38 tệp tài liệu tiếng Anh.
- **Đã sửa**: Elicitation hiện sử dụng `elicitation/create`, Sampling sử dụng
  `sampling/createMessage`, còn `InputRequiredResult.resultType` sử dụng
  `"input_required"`.
- **Đã thay thế**: bài học không chính xác về trạng thái hội thoại Root Context bằng
  bài học Roots chính xác theo giao thức, trình bày các gợi ý hệ thống tệp mang tính thông tin,
  luồng nhiều lượt trao đổi hiện tại, ranh giới bảo mật và các lựa chọn di chuyển.
- **Đã làm rõ**: Roots, Sampling, Logging và Dynamic Client Registration
  đã bị ngừng hỗ trợ trong `2026-07-28`, đồng thời ghi lại các phương án thay thế được đề xuất và ngày sớm nhất
  có thể loại bỏ chúng.
- **Đã đánh dấu**: các mẫu vẫn phụ thuộc vào MCP `2025-11-25`, HTTP+SSE,
  bắt tay khởi tạo hoặc phiên giao thức được giữ lại dưới dạng ví dụ
  tương thích cũ thay vì được trình bày như các cách triển khai hiện hành.
- **Hướng dẫn bảo mật**: Đã cập nhật các hướng dẫn bảo mật độc lập để sử dụng
  ủy quyền theo từng yêu cầu và các handle trạng thái ứng dụng tường minh thay vì
  ID phiên giao thức đã bị loại bỏ. Client ID Metadata Documents hiện là
  phương thức đăng ký ưu tiên; DCR chỉ được ghi nhận để tương thích.
- **Tài liệu hỗ trợ**: Đã cập nhật hướng dẫn học tập, danh sách kiểm tra dành cho người đóng góp,
  nghiên cứu tình huống Publora và nghiên cứu tình huống APIM. Hướng dẫn APIM hiện đề xuất
  endpoint Streamable HTTP hiện hành của nó `/mcp` thay vì endpoint đã ngừng hỗ trợ `/sse`.
- **Liên kết chuẩn**: Đã thay thế các URL đặc tả đã ngừng hoạt động và bản nháp trong
  tệp Markdown nguồn tiếng Anh bằng các liên kết `2026-07-28` có phiên bản, đồng thời giữ lại các
  liên kết rõ ràng đến phiên bản cũ khi mẫu vẫn cố định theo công cụ cũ hơn.
- **Tên tệp ổn định**: Đã đổi tên hướng dẫn đặc tả cuối cùng và hai hướng dẫn bảo mật
  để bỏ hậu tố bản phát hành ứng viên và năm, sau đó cập nhật tất cả
  siêu liên kết tiếng Anh sang các đường dẫn ổn định.
- **Mẫu ủy quyền mới**: Đã thêm một máy chủ tài nguyên MCP
  [TypeScript `2026-07-28` đã được kiểm thử](./02-Security/samples/cimd-dcr-auth/README.md)
  so sánh Client ID Metadata Documents được ưu tiên với phương án dự phòng Dynamic
  Client Registration đã ngừng hỗ trợ. Mẫu bao gồm khám phá RFC 9728, xác thực JWKS,
  phạm vi theo từng công cụ, mười hai bài kiểm thử và hướng dẫn thiết lập Auth0.
- **Phạm vi dịch**: Chỉ các tệp nguồn tiếng Anh được chỉnh sửa; các bản dịch được tạo
  và hình ảnh đã dịch vẫn giữ nguyên vì chúng được dịch tự động.

## Ngày 29 tháng 7 năm 2026

### Bài học đồng hành mới cho Mô-đun 08: Sidecar độ tin cậy và thử lại an toàn

Đã thêm bài học đồng hành không phụ thuộc nhà cung cấp cho các công cụ MCP tạo ra
tác động trong thế giới thực, phù hợp với đặc tả `2026-07-28` cuối cùng.

- **Mới**: Bài học đồng hành về [sidecar độ tin cậy][reliability-sidecar]
  sử dụng một câu chuyện về phiếu hỗ trợ, hai sơ đồ Mermaid và luồng
  quyết định thử lại để giải thích khóa thao tác ổn định, tiếp nhận trùng lặp nguyên tử,
  đối soát, bằng chứng và ranh giới của phần mở rộng Tasks.
- **Mới**: Bài tập tiêm lỗi sử dụng thư viện chuẩn Python và SQLite
  dùng các kho thao tác và phiếu riêng biệt để minh họa trường hợp phản hồi bị mất
  sau khi tác động bên ngoài được ghi nhận. Sáu bài kiểm thử xác định bao gồm
  nhân đôi ngây thơ, khôi phục khởi động lại có bảo vệ, xung đột payload, kết quả lưu đệm,
  các yêu cầu đang hoạt động và tiếp nhận trùng lặp đồng thời.
- **Đã cập nhật**: Mô-đun 08 hiện liên kết đến bài học đồng hành, xác định
  mô hình yêu cầu `2026-07-28` phi trạng thái cuối cùng, phân biệt khả năng quan sát OpenTelemetry
  với tính năng ghi nhật ký MCP đã ngừng hỗ trợ, đồng thời giới hạn ví dụ
  thử lại chung chỉ ở các thao tác chỉ đọc.
- **Tùy chọn**: Bài học liên hệ các khái niệm có thể áp dụng rộng rãi với một bản triển khai cộng đồng
  được gắn thẻ, nhưng không đưa dịch vụ lưu trữ hay lệnh gọi mạng vào
  bài tập.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## Ngày 2 tháng 7 năm 2026

### Bài học mới: Bản phát hành ứng viên của đặc tả MCP 2026-07-28

Đã bổ sung nội dung về bản phát hành ứng viên sắp tới của đặc tả `2026-07-28` MCP (được công bố ngày 21 tháng 5 năm 2026; dự kiến phát hành bản cuối vào ngày 28 tháng 7 năm 2026), tóm tắt từ [bài đăng thông báo chính thức](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Chương trình học vẫn lấy **Đặc tả MCP 2025-11-25** làm nền tảng cho đến khi phiên bản mới được phát hành, vì vậy nội dung này được trình bày như hướng dẫn cho tương lai chứ không phải bản viết lại các bài học hiện có.

- **Mới**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — bài học đầy đủ trình bày lõi giao thức phi trạng thái (việc loại bỏ `initialize` bắt tay và `Mcp-Session-Id`), các `Mcp-Method`/`Mcp-Name` tiêu đề định tuyến, `ttlMs`/`cacheScope` siêu dữ liệu lưu đệm, W3C Trace Context trong `_meta`, khuôn khổ Extensions chính thức (MCP Apps và phần mở rộng Tasks mới), sáu SEP tăng cường bảo mật ủy quyền, việc ngừng hỗ trợ Roots/Sampling/Logging và chuyển sang JSON Schema 2020-12 đầy đủ cho các schema công cụ.
- **Đã cập nhật** bằng các ghi chú hướng tới tương lai liên kết đến bài học mới:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): ghi chú phiên bản giao thức, các mục Sampling/Roots/Logging/Tasks và “Tiếp theo là gì”
  - [02-Security/README.md](./02-Security/README.md): ghi chú tăng cường bảo mật ủy quyền
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): ghi chú về truyền tải phi trạng thái
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): ghi chú về việc ngừng hỗ trợ Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): ghi chú về việc ngừng hỗ trợ Logging và phần mở rộng Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): ghi chú về định tuyến phiên/phi trạng thái
  - [README.md](./README.md): ghi chú “Nhìn về phía trước” trong phần đặc tả và mục mới `1.1` trong bảng mô-đun chương trình học
  - [study_guide.md](./study_guide.md): gạch đầu dòng hướng tới tương lai trong phần tổng quan Core Concepts và ghi chú bổ sung có ngày
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): ghi chú trên sơ đồ `mcp-session-id` truyền tải, trước phần mô hình yêu cầu phi trạng thái
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): ghi chú tổng quan mô-đun về Root Contexts/việc ngừng hỗ trợ Sampling và phần mở rộng Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): ghi chú tăng cường bảo mật ủy quyền

## Ngày 24 tháng 6 năm 2026

### Bài học mới: Sử dụng MCP trong ứng dụng Copilot

- [phần Công cụ](./12-tooling/README.md) Đã thêm phần công cụ.
- [MCP trong ứng dụng Copilot](./12-tooling/01-copilot-app/README.md)

## Ngày 16 tháng 6 năm 2026

### Căn chỉnh đặc tả MCP và xác thực mẫu

Đã xác thực chương trình học dựa trên **Đặc tả MCP 2025-11-25** hiện hành và các SDK chính thức mới nhất, sau đó sửa những tham chiếu đặc tả cũ còn lại và xác nhận các mẫu cốt lõi vẫn có thể xây dựng và chạy.

#### Các chỉnh sửa phiên bản đặc tả (2025-06-18 / 2025-03-26 → 2025-11-25)

Đã cập nhật nội dung tiếng Anh ở những chỗ vẫn ghi phiên bản đặc tả cũ hơn là *tiêu chuẩn/hiện hành* và chuyển hướng liên kết đến các đường dẫn đặc tả `modelcontextprotocol.io` chuẩn:
- **05-AdvancedTopics/mcp-security/README.md**: Đã cập nhật biểu ngữ “Tiêu chuẩn hiện hành”, phần giới thiệu, tiêu đề nguyên tắc bảo mật cốt lõi, tiêu đề yêu cầu bắt buộc, phần Microsoft Entra ID, các liên kết Tài liệu tham khảo và tài nguyên, cùng thông báo bảo mật cuối trang (8 tham chiếu) sang 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Đã cập nhật liên kết đặc tả trong Tài nguyên bổ sung và biểu ngữ “Tiêu chuẩn hiện hành” thành 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Đã thay thế liên kết `2025-03-26` security-and-trust lỗi thời bằng trang thực hành bảo mật 2025-11-25 hiện hành
- **03-GettingStarted/14-sampling/README.md**: Đã cập nhật liên kết tài liệu Sampling chính thức thành 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Đã cập nhật tham chiếu ở thì hiện tại “đặc tả MCP hiện hành” và liên kết đặc tả trong Tài nguyên bổ sung thành 2025-11-25 (giữ nguyên các ghi chú lịch sử về việc ngừng hỗ trợ SSE để đảm bảo chính xác)

#### Xác thực mẫu với SDK hiện hành

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` đã giải quyết phụ thuộc `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` đã vượt qua mà không có lỗi kiểu — các `McpServer`/`StdioServerTransport` API hiện có vẫn hợp lệ
- **Python (03-GettingStarted/01-first-server/solution/python)**: Đã xác thực trong môi trường `.venv` cô lập với `mcp[cli]` (1.27.2); `py_compile` đã vượt qua và `FastMCP.list_tools()` trả về chính xác `add` cùng các `subtract` công cụ
- Đã xác nhận mọi mẫu `@modelcontextprotocol/sdk` có dải phiên bản (`>=1.26.0` / `^1.26.0` / `^1.27.0`) được phân giải đúng thành phiên bản hiện hành `1.29.0` mà không có thay đổi API gây lỗi tương thích

#### Căn chỉnh phiên bản phụ thuộc (thu hẹp các khoảng trống phiên bản còn lại)

Đã nâng cấp các phiên bản SDK được ghim đã lỗi thời để mọi mẫu theo kịp bản phát hành MCP hiện hành, phù hợp với quy ước chung của kho lưu trữ:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Đã nâng cấp `@modelcontextprotocol/sdk` từ `^1.8.0` → `>=1.26.0` và cập nhật phần mô tả gói đã lỗi thời thành `"updated for MCP 2025-06-18"` mô tả gói `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** và **lab4/code/github_mcp_server/pyproject.toml**: Đã nâng cấp phiên bản ghim chính xác `mcp==1.23.0` → `mcp>=1.26.0`; tạo lại cả hai `uv.lock` tệp (`uv lock`) để các tệp khóa phân giải về phiên bản hiện hành `mcp 1.27.2` và luôn đồng bộ với các tệp khai báo

#### Phân tích khoảng trống chương trình học — Mức độ bao phủ tính năng đặc tả mới nhất

Đã xác minh chương trình học đã bao quát mọi nguyên hàm được giới thiệu/và mở rộng trong MCP 2025-11-25, vì vậy không còn thiếu nội dung:
- **Sampling**: Bài học 03-GettingStarted/14-sampling cùng 05-AdvancedTopics/mcp-sampling
- **Elicitation (bao gồm cả chế độ URL)**: Được trình bày trong 01-CoreConcepts và 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Được trình bày trong 00-Introduction, 01-CoreConcepts và 05-AdvancedTopics/mcp-root-contexts
- **Tasks (các thao tác thử nghiệm chạy dài)**: Được trình bày trong 01-CoreConcepts và 05-AdvancedTopics/mcp-protocol-features
- **Chú thích công cụ** (`readOnlyHint` / `destructiveHint`): Được trình bày trong 01-CoreConcepts và 05-AdvancedTopics/mcp-protocol-features

### Tăng cường bảo mật và khắc phục lỗ hổng trong các phần phụ thuộc

Đã tiến hành rà soát bảo mật toàn diện trên mọi tệp khai báo phụ thuộc và mã nguồn mẫu, sau đó khắc phục tất cả cảnh báo npm và một phát hiện ở cấp mã. Sau khi khắc phục, `npm audit` các báo cáo **không còn lỗ hổng** trong mọi thư mục được kiểm tra.

#### Lỗ hổng trong phần phụ thuộc npm (bắc cầu) — Đã khắc phục

Đã kiểm tra toàn bộ 15 tệp `package-lock.json` đã được commit. Các lỗ hổng chỉ nằm trong những phần phụ thuộc bắc cầu do công cụ MCP Inspector dành cho phát triển, client OpenAI và MCP SDK kéo vào; tất cả hiện đã được khắc phục mà không làm hỏng các mẫu:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** và **lab3/code/weather_mcp/inspector**: Đã nâng cấp `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), qua đó xử lý các `ajv`, `brace-expansion`, `diff`, `path-to-regexp` và `ws` mục advisory. Thêm mục `overrides` để buộc sử dụng bản đã vá `shell-quote@1.8.4` nhằm loại bỏ advisory nghiêm trọng còn lại do `concurrently`; tạo lại cả hai tệp lock (hiện không còn lỗ hổng nào)
- **03-GettingStarted/samples/typescript**: `npm audit fix` đã cập nhật phần phụ thuộc bắc cầu `qs` (mức độ trung bình) lên bản đã vá
- **03-GettingStarted/samples/javascript**: `npm audit fix` đã cập nhật phần phụ thuộc bắc cầu `hono` (mức độ trung bình) lên bản đã vá
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` đã cập nhật phần phụ thuộc bắc cầu `form-data` (mức độ cao) lên bản đã vá
- **03-GettingStarted/11-simple-auth/solution/typescript**: Đã tạo các tệp `package-lock.json` còn thiếu để dự án có thể tái tạo và kiểm tra (không có lỗ hổng nào)

#### Bản sửa lỗi bảo mật ở cấp mã (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Đã loại bỏ `shell=True` khỏi `open_in_vscode` công cụ. Trước đây, `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` cho phép các ký tự đặc biệt của shell trong đường dẫn thư mục được `cmd.exe` (diễn giải, tạo ra nguy cơ chèn lệnh). Giờ đây, chương trình chạy trực tiếp `Code.exe` đã phân giải cùng thư mục dưới dạng đối số — không dùng shell — tương đương về chức năng và an toàn

#### Kiểm tra phụ thuộc Python

- Đã kiểm tra mọi tập hợp requirements của Python bằng `pip-audit`. `05-AdvancedTopics` và `03-GettingStarted/samples/python` báo cáo **không có lỗ hổng đã biết** (các `mcp` / `httpx` / `pydantic` / `python-dotenv` phiên bản được chọn nằm trong phạm vi của những bản vá hiện hành)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` đánh dấu phần phụ thuộc bắc cầu **`werkzeug` 3.1.1** có ba advisory về DoS do tên thiết bị Windows — `safe_join` — `CVE-2025-66221`, `CVE-2026-21860`, và `CVE-2026-27199` (đều được khắc phục trong phiên bản 3.1.6). Đã thêm một phiên bản bảo mật được ghim rõ ràng `werkzeug>=3.1.6` để chọn được bản đã vá; xác minh ràng buộc được giải quyết chính xác bằng `chainlit` / `mcp` / `semantic-kernel` các phần phụ thuộc

### Đổi thương hiệu sản phẩm

Đã cập nhật toàn bộ nội dung chương trình học để phản ánh việc Microsoft đổi thương hiệu sản phẩm:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Đã cập nhật liên kết cộng đồng Discord
- **AGENTS.md**: Đã cập nhật thông tin máy chủ Discord
- **README.md**: Đã cập nhật thông tin về hệ sinh thái công nghệ
- **study_guide.md**: Đã cập nhật thông tin tham chiếu trong nghiên cứu tình huống
- **05-AdvancedTopics/README.md**: Đã cập nhật tiêu đề và mô tả của Mô-đun 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Đã cập nhật tiêu đề mục và mô tả
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Đã cập nhật toàn bộ tiêu đề và nội dung mô-đun
- **05-AdvancedTopics/mcp-security-entra/README.md**: Đã cập nhật liên kết tham chiếu chéo
- **07-LessonsfromEarlyAdoption/README.md**: Đã cập nhật thông tin tham chiếu trong nghiên cứu tình huống
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Đã cập nhật tiêu đề Mục 9, huy hiệu và các chức năng
- **08-BestPractices/README.md**: Đã cập nhật liên kết cộng đồng Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Đã cập nhật thông tin tham chiếu kênh Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Đã cập nhật thông tin tham chiếu về triển khai mô hình
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Đã cập nhật bảng AI Services
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Đã cập nhật thông tin tham chiếu tài nguyên

#### AI Toolkit / AITK → Tiện ích mở rộng Microsoft Foundry Toolkit cho VS Code
- **README.md**: Đã cập nhật các nội dung tham chiếu chính trong chương trình học
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Đã cập nhật tiêu đề mô-đun, phần tổng quan và toàn bộ tiêu đề trong mô-đun
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Đã cập nhật tiêu đề, mục tiêu học tập, hướng dẫn thiết lập và tài nguyên
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Đã cập nhật tiêu đề, mục tiêu học tập, bảng máy chủ MCP và các tham chiếu chéo
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Đã cập nhật tiêu đề, huy hiệu, điều kiện tiên quyết và tài nguyên
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Đã cập nhật nội dung tham chiếu Agent Builder và liên kết phản hồi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Đã cập nhật điều kiện tiên quyết và nội dung tham chiếu tiện ích mở rộng

---

## Ngày 11 tháng 4 năm 2026

### Bài học mới, sửa tài liệu và cập nhật phần phụ thuộc

#### Đã thêm nội dung mới vào chương trình học

**Mô-đun 05 - Chủ đề nâng cao**
- **Bài học 5.17: Lập luận đối kháng đa tác nhân với MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Hướng dẫn toàn diện mới về mô hình tranh luận đối kháng cho các hệ thống đa tác nhân
  - Sơ đồ kiến trúc Mermaid: hai tác nhân → máy chủ MCP dùng chung → bản ghi tranh luận → giám khảo → phán quyết
  - Máy chủ công cụ MCP dùng chung (`web_search` + `run_python`) được triển khai bằng Python và TypeScript
  - Các system prompt đối lập (ỦNG HỘ / PHẢN ĐỐI / Giám khảo) cùng các yêu cầu sử dụng công cụ rõ ràng
  - Bộ điều phối tranh luận bằng Python, TypeScript và C# quản lý các lượt và định tuyến lập luận
  - Kết nối `ClientSession` để bộ điều phối thực hiện các lệnh gọi công cụ thực tế
  - Bảng các trường hợp sử dụng (phát hiện ảo giác, mô hình hóa mối đe dọa, đánh giá thiết kế API, xác minh dữ kiện, lựa chọn công nghệ)
  - Các cân nhắc về bảo mật: thực thi trong môi trường cô lập, xác thực lệnh gọi công cụ, giới hạn tốc độ, ghi nhật ký kiểm tra
  - Bài tập có cấu trúc với ba tình huống thực tế (đánh giá mã, quyết định kiến trúc, kiểm duyệt nội dung)

#### Sửa tài liệu

**Mô-đun 03 - Bắt đầu**
- **05-stdio-server/README.md**: Đã sửa ví dụ máy chủ stdio TypeScript chưa hoàn chỉnh — bổ sung phần khởi tạo transport còn thiếu (`new StdioServerTransport()`) và `server.connect(transport)` lệnh gọi để khớp với các ví dụ Python và .NET trong cùng mục
- **14-sampling/README.md**: Đã sửa lỗi đánh máy — sửa lại `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Cập nhật chương trình học

**README.md chính**
- Đã thêm mục 5.17 (Lập luận đối kháng đa tác nhân với MCP) vào bảng chương trình học kèm liên kết trực tiếp đến bài học mới

**05-AdvancedTopics/README.md**
- Đã thêm hàng Bài học 5.17 vào bảng bài học

**study_guide.md**
- Đã thêm chủ đề Lập luận đối kháng đa tác nhân vào sơ đồ tư duy và phần mô tả bằng văn bản của Chủ đề nâng cao

#### Sửa mã và bảo mật

**Mô-đun 05 - Tác nhân đối kháng (`mcp-adversarial-agents`)**
- **Sửa lỗi bảo mật — chèn lệnh**: Đã thay thế `execSync` phép nội suy shell bằng `execFile` + `promisify` trong công cụ TypeScript `run_python` , loại bỏ nguy cơ chèn lệnh (Mã do LLM kiểm soát giờ được truyền dưới dạng một phần tử argv nguyên văn, không sử dụng shell)
- **Kết nối vòng lặp công cụ MCP**: Đã cập nhật bộ điều phối tranh luận Python để sử dụng `AsyncAnthropic` client (thay cho lệnh gọi đồng bộ gây chặn `Anthropic`), truyền một `ClientSession` trực tiếp cho mỗi lượt của tác nhân, lấy định nghĩa công cụ qua `session.list_tools()` ở mỗi lượt và điều phối các `tool_use` khối thông qua `session.call_tool()` trong một vòng lặp cho đến khi mô hình tạo ra phản hồi văn bản cuối cùng

#### Cập nhật phần phụ thuộc

- Đã nâng cấp `hono` lên phiên bản 4.12.12 trong nhiều gói (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Đã nâng cấp `@hono/node-server` từ 1.19.11 lên 1.19.13 trong các gói TypeScript
- Đã nâng cấp `cryptography` từ 46.0.5 lên 46.0.7 trong các gói Python (lab 3 và 4 của 10-StreamliningAIWorkflows)
- Đã nâng cấp `lodash` từ 4.17.23 lên 4.18.1 trong inspector của 10-StreamliningAIWorkflows

#### Bản dịch

- Đã đồng bộ bản dịch cho hơn 48 ngôn ngữ theo các thay đổi mới nhất của mã nguồn (cập nhật i18n)

---

## Ngày 5 tháng 2 năm 2026

### Cải thiện điều hướng và xác thực trên toàn kho lưu trữ

#### Đã thêm nội dung mới vào chương trình học

**Mô-đun 03 - Bắt đầu**
- **12-mcp-hosts/README.md**: Hướng dẫn toàn diện mới về cách thiết lập các MCP host
  - Ví dụ cấu hình Claude Desktop, VS Code, Cursor, Cline, Windsurf
  - Mẫu cấu hình JSON cho tất cả host phổ biến
  - Bảng so sánh các loại transport (stdio, SSE/HTTP, WebSocket)
  - Khắc phục các sự cố kết nối thường gặp
  - Các phương pháp bảo mật tốt nhất khi cấu hình host

- **13-mcp-inspector/README.md**: Hướng dẫn gỡ lỗi mới cho MCP Inspector
  - Các phương thức cài đặt (npx, npm toàn cục, từ mã nguồn)
  - Kết nối với máy chủ qua stdio và HTTP/SSE
  - Kiểm thử quy trình làm việc với công cụ, tài nguyên và prompt
  - Tích hợp VS Code với MCP Inspector
  - Các tình huống gỡ lỗi thường gặp và cách giải quyết

**Mô-đun 04 - Triển khai thực tế**
- **pagination/README.md**: Hướng dẫn triển khai phân trang mới
  - Các mẫu phân trang dựa trên cursor bằng Python, TypeScript, Java
  - Xử lý phân trang phía máy khách
  - Chiến lược thiết kế cursor (không rõ nghĩa hay có cấu trúc)
  - Khuyến nghị tối ưu hiệu năng

**Mô-đun 05 - Chủ đề nâng cao**
- **mcp-protocol-features/README.md**: Hướng dẫn chuyên sâu mới về các tính năng giao thức
  - Triển khai thông báo tiến độ
  - Các mẫu hủy yêu cầu
  - Mẫu tài nguyên với các mẫu URI
  - Quản lý vòng đời máy chủ
  - Kiểm soát cấp độ ghi nhật ký
  - Các mẫu xử lý lỗi với mã JSON-RPC

#### Sửa điều hướng (Đã cập nhật hơn 24 tệp)

**README chính của các mô-đun**
 Giờ đây có liên kết đến cả bài học đầu tiên VÀ mô-đun tiếp theo

**Các tệp con trong 02-Security**
- Cả 5 tài liệu bảo mật bổ sung hiện đều có điều hướng "Tiếp theo là gì":

**Các tệp trong 09-CaseStudy**
- Tất cả tệp nghiên cứu tình huống hiện đều có điều hướng tuần tự:

**Các lab trong 10-StreamliningAI**
Đã thêm mục Tiếp theo là gì vào phần tổng quan Mô-đun 10 và Mô-đun 11

#### Sửa mã và nội dung

**Cập nhật SDK và phần phụ thuộc**
Đã sửa phiên bản openai bị để trống thành `^4.95.0`
Đã cập nhật SDK từ `^1.8.0` lên `>=1.26.0`
Đã cập nhật các phiên bản ghim của mcp thành `>=1.26.0`

**Sửa mã**
Đã sửa model không hợp lệ `gpt-4o-mini` thành `gpt-4.1-mini`

**Sửa nội dung**
Đã sửa liên kết bị hỏng `READMEmd` → `README.md`, sửa tiêu đề chương trình học `Module 1-3` → `Module 0-3`, sửa đường dẫn phân biệt chữ hoa chữ thường
Đã xóa nội dung Nghiên cứu tình huống 5 trùng lặp bị lỗi

**Cải thiện hướng dẫn cho người mới bắt đầu**
Đã bổ sung phần giới thiệu, mục tiêu học tập và điều kiện tiên quyết phù hợp cho người mới bắt đầu

#### Cập nhật chương trình học

**README.md chính**
- Đã thêm các mục 3.12 (MCP Hosts), 3.13 (MCP Inspector), 4.1 (Pagination), 5.16 (Protocol Features) vào bảng chương trình học

**README của các mô-đun**
Đã thêm bài học 12 và 13 vào danh sách bài học
Đã thêm mục Hướng dẫn thực hành kèm liên kết phân trang
Đã thêm bài học 5.15 (Custom Transport) và 5.16 (Protocol Features)

**study_guide.md**
- Đã cập nhật sơ đồ tư duy với tất cả chủ đề mới: Thiết lập MCP Hosts, MCP Inspector, Chiến lược phân trang, Chuyên sâu về tính năng giao thức

## Ngày 28 tháng 1 năm 2026

### Đánh giá mức độ tuân thủ Đặc tả MCP 2025-11-25

#### Nâng cao các khái niệm cốt lõi (01-CoreConcepts/)
- **Primitive mới của Client - Roots**: Đã bổ sung tài liệu toàn diện về primitive Roots của client, giúp máy chủ hiểu được ranh giới hệ thống tệp và quyền truy cập
- **Chú thích công cụ**: Đã bổ sung tài liệu về chú thích hành vi của công cụ (`readOnlyHint`, `destructiveHint`) để đưa ra quyết định thực thi công cụ tốt hơn
- **Gọi công cụ trong Sampling**: Đã cập nhật tài liệu Sampling để bổ sung `tools` và `toolChoice` các tham số dùng để gọi công cụ theo định hướng của mô hình trong các yêu cầu sampling
- **Elicitation ở chế độ URL**: Đã bổ sung tài liệu về elicitation dựa trên URL cho các tương tác web bên ngoài do máy chủ khởi tạo
- **Tác vụ (Thử nghiệm)**: Đã thêm phần mới ghi lại tính năng Tác vụ thử nghiệm dành cho các trình bao bọc thực thi bền vững và truy xuất kết quả trì hoãn
- **Hỗ trợ biểu tượng**: Đã lưu ý rằng công cụ, tài nguyên, mẫu tài nguyên và lời nhắc giờ đây có thể bao gồm biểu tượng làm siêu dữ liệu bổ sung

#### Cập nhật tài liệu
- **README.md**: Đã thêm tham chiếu phiên bản MCP Specification 2025-11-25 và giải thích cách đánh số phiên bản theo ngày
- **study_guide.md**: Đã cập nhật bản đồ chương trình học để bao gồm Tác vụ và Chú thích công cụ trong phần Khái niệm cốt lõi; cập nhật dấu thời gian tài liệu

#### Xác minh mức độ tuân thủ đặc tả
- **Phiên bản giao thức**: Đã xác minh mọi tham chiếu trong tài liệu đều trỏ đến MCP Specification 2025-11-25 hiện hành
- **Phù hợp với kiến trúc**: Đã xác nhận kiến trúc hai lớp (Lớp dữ liệu + Lớp truyền tải) độ chính xác của tài liệu
- **Tài liệu về các thành phần nguyên thủy**: Đã xác thực các thành phần nguyên thủy phía máy chủ (Tài nguyên, Lời nhắc, Công cụ) và các thành phần nguyên thủy phía máy khách (Lấy mẫu, Gợi ý nhập liệu, Ghi nhật ký, Roots)
- **Cơ chế truyền tải**: Đã xác minh độ chính xác của tài liệu về phương thức truyền tải STDIO và Streamable HTTP
- **Hướng dẫn bảo mật**: Đã xác nhận sự phù hợp với tài liệu Thực hành tốt nhất về bảo mật MCP hiện hành

#### Các tính năng chính của MCP 2025-11-25 được ghi lại
- **Khám phá OpenID Connect**: Khám phá máy chủ xác thực thông qua OIDC
- **Tài liệu siêu dữ liệu ID máy khách OAuth**: Cơ chế đăng ký máy khách được khuyến nghị
- **JSON Schema 2020-12**: Phương ngữ mặc định cho các định nghĩa lược đồ MCP
- **Hệ thống phân cấp SDK**: Đã chính thức hóa các yêu cầu về hỗ trợ và bảo trì tính năng SDK
- **Cơ cấu quản trị**: Đã chính thức hóa các Nhóm công tác và Nhóm lợi ích trong cơ cấu quản trị MCP

### Cập nhật lớn tài liệu bảo mật (02-Security/)

#### Hội thảo Thượng đỉnh Bảo mật MCP (Sherpa) Tích hợp
- **Tài liệu đào tạo thực hành mới**: Đã bổ sung nội dung tích hợp toàn diện với [Hội thảo Thượng đỉnh Bảo mật MCP (Sherpa)](https://azure-samples.github.io/sherpa/) trong toàn bộ tài liệu bảo mật
- **Phạm vi tuyến thám hiểm**: Đã ghi lại đầy đủ lộ trình từ trại này đến trại khác, từ Base Camp đến Summit
- **Phù hợp với OWASP**: Toàn bộ hướng dẫn bảo mật hiện ánh xạ tới các rủi ro trong OWASP MCP Azure Security Guide

#### Tích hợp OWASP MCP Top 10
- **Phần mới**: Đã thêm bảng Rủi ro bảo mật OWASP MCP Top 10 cùng các biện pháp giảm thiểu trên Azure vào README bảo mật chính
- **Tài liệu dựa trên rủi ro**: Đã cập nhật mcp-security-controls-2025.md với các tham chiếu rủi ro OWASP MCP cho từng miền bảo mật
- **Kiến trúc tham chiếu**: Đã liên kết đến kiến trúc tham chiếu và các mẫu triển khai trong OWASP MCP Azure Security Guide

#### Các tệp bảo mật đã cập nhật
- **README.md**: Đã thêm phần tổng quan về Hội thảo Sherpa, bảng tuyến thám hiểm, tóm tắt rủi ro OWASP MCP Top 10 và phần đào tạo thực hành
- **mcp-security-controls-2025.md**: Đã cập nhật tiêu đề thành tháng 2 năm 2026, thêm tham chiếu rủi ro OWASP (MCP01-MCP08), sửa điểm không nhất quán về phiên bản đặc tả
- **mcp-security-best-practices-2025.md**: Đã thêm phần tài nguyên Sherpa và OWASP, cập nhật dấu thời gian
- **mcp-best-practices.md**: Đã thêm phần đào tạo thực hành cùng các liên kết Sherpa và OWASP
- **azure-content-safety-implementation.md**: Đã thêm tham chiếu OWASP MCP06, sự phù hợp với Sherpa Camp 3 và phần tài nguyên bổ sung

#### Đã thêm các liên kết tài nguyên mới
- [Hội thảo Thượng đỉnh Bảo mật MCP (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Các trang riêng về rủi ro OWASP MCP (MCP01-MCP10)

### Điều chỉnh toàn bộ chương trình học theo MCP Specification 2025-11-25

#### Mô-đun 03 - Bắt đầu
- **Tài liệu SDK**: Đã thêm Go SDK vào danh sách SDK chính thức; cập nhật mọi tham chiếu SDK để phù hợp với MCP Specification 2025-11-25
- **Làm rõ phương thức truyền tải**: Đã cập nhật mô tả phương thức truyền tải STDIO và HTTP Streaming với các tham chiếu đặc tả rõ ràng

#### Mô-đun 04 - Triển khai thực tiễn
- **Cập nhật SDK**: Đã thêm Go SDK; cập nhật danh sách SDK kèm tham chiếu phiên bản đặc tả
- **Đặc tả ủy quyền**: Đã cập nhật liên kết đến đặc tả ủy quyền MCP sang phiên bản 2025-11-25 hiện hành

#### Mô-đun 05 - Chủ đề nâng cao
- **Tính năng mới**: Đã thêm ghi chú về các tính năng mới trong MCP Specification 2025-11-25 (Tác vụ, Chú thích công cụ, Gợi ý nhập liệu chế độ URL, Roots)
- **Tài nguyên bảo mật**: Đã thêm liên kết OWASP MCP Top 10 và hội thảo Sherpa vào tài liệu tham khảo bổ sung

#### Mô-đun 06 - Đóng góp cho cộng đồng
- **Danh sách SDK**: Đã thêm Swift và Rust SDK; cập nhật liên kết đặc tả sang phiên bản 2025-11-25
- **Tham chiếu đặc tả**: Đã cập nhật liên kết MCP Specification thành URL đặc tả trực tiếp

#### Mô-đun 07 - Bài học từ giai đoạn áp dụng ban đầu
- **Cập nhật tài nguyên**: Đã thêm liên kết MCP Specification 2025-11-25 và OWASP MCP Top 10 vào tài nguyên bổ sung

#### Mô-đun 08 - Thực hành tốt nhất
- **Phiên bản đặc tả**: Đã cập nhật tham chiếu MCP Specification sang phiên bản 2025-11-25
- **Tài nguyên bảo mật**: Đã thêm OWASP MCP Top 10 và hội thảo Sherpa vào tài liệu tham khảo bổ sung

#### Mô-đun 10 - Tối ưu hóa quy trình làm việc AI
- **Cập nhật huy hiệu**: Đã đổi huy hiệu phiên bản MCP từ phiên bản SDK (1.9.3) sang phiên bản đặc tả (2025-11-25)
- **Liên kết tài nguyên**: Đã cập nhật liên kết MCP Specification; thêm OWASP MCP Top 10

#### Mô-đun 11 - Bài thực hành máy chủ MCP
- **Tham chiếu đặc tả**: Đã cập nhật liên kết MCP Specification sang phiên bản 2025-11-25
- **Tài nguyên bảo mật**: Đã thêm OWASP MCP Top 10 vào tài nguyên chính thức

## Ngày 18 tháng 12 năm 2025

### Cập nhật tài liệu bảo mật - MCP Specification 2025-11-25

#### Thực hành tốt nhất về bảo mật MCP (02-Security/mcp-best-practices.md) - Cập nhật phiên bản đặc tả
- **Cập nhật phiên bản giao thức**: Đã cập nhật để tham chiếu MCP Specification 2025-11-25 mới nhất (phát hành ngày 25 tháng 11 năm 2025)
  - Đã cập nhật mọi tham chiếu phiên bản đặc tả từ 2025-06-18 thành 2025-11-25
  - Đã cập nhật ngày tháng trong tài liệu từ ngày 18 tháng 8 năm 2025 thành ngày 18 tháng 12 năm 2025
  - Đã xác minh mọi URL đặc tả đều trỏ đến tài liệu hiện hành
- **Xác thực nội dung**: Xác thực toàn diện các thực hành tốt nhất về bảo mật theo những tiêu chuẩn mới nhất
  - **Giải pháp bảo mật của Microsoft**: Đã xác minh thuật ngữ và liên kết hiện hành cho Prompt Shields (trước đây là "Phát hiện rủi ro bẻ khóa"), Azure Content Safety, Microsoft Entra ID và Azure Key Vault
  - **Bảo mật OAuth 2.1**: Đã xác nhận sự phù hợp với các thực hành tốt nhất mới nhất về bảo mật OAuth
  - **Tiêu chuẩn OWASP**: Đã xác thực các tham chiếu OWASP Top 10 for LLMs vẫn còn hiện hành
  - **Dịch vụ Azure**: Đã xác minh mọi liên kết tài liệu và thực hành tốt nhất của Microsoft Azure
- **Phù hợp với tiêu chuẩn**: Đã xác nhận tất cả tiêu chuẩn bảo mật được tham chiếu đều còn hiện hành
  - Khung quản lý rủi ro AI của NIST
  - ISO 27001:2022
  - Thực hành tốt nhất về bảo mật OAuth 2.1
  - Các khung bảo mật và tuân thủ Azure
- **Tài nguyên triển khai**: Đã xác thực mọi liên kết và tài nguyên trong hướng dẫn triển khai
  - Các mẫu xác thực Azure API Management
  - Hướng dẫn tích hợp Microsoft Entra ID
  - Quản lý bí mật bằng Azure Key Vault
  - Quy trình DevSecOps và giải pháp giám sát

### Đảm bảo chất lượng tài liệu
- **Tuân thủ đặc tả**: Đảm bảo mọi yêu cầu bảo mật MCP bắt buộc (BẮT BUỘC/TUYỆT ĐỐI KHÔNG ĐƯỢC) phù hợp với đặc tả mới nhất
- **Tính cập nhật của tài nguyên**: Đã xác minh mọi liên kết ngoài đến tài liệu Microsoft, tiêu chuẩn bảo mật và hướng dẫn triển khai
- **Phạm vi thực hành tốt nhất**: Đã xác nhận phạm vi bao quát toàn diện về xác thực, ủy quyền, các mối đe dọa đặc thù AI, bảo mật chuỗi cung ứng và các mẫu doanh nghiệp

## Ngày 6 tháng 10 năm 2025

### Mở rộng phần Bắt đầu – Sử dụng máy chủ nâng cao và xác thực đơn giản

#### Sử dụng máy chủ nâng cao (03-GettingStarted/10-advanced)
- **Đã thêm chương mới**: Giới thiệu hướng dẫn toàn diện về cách sử dụng máy chủ MCP nâng cao, bao gồm cả kiến trúc máy chủ thông thường và cấp thấp.
  - **Máy chủ thông thường và máy chủ cấp thấp**: So sánh chi tiết và ví dụ mã bằng Python và TypeScript cho cả hai phương pháp.
  - **Thiết kế dựa trên trình xử lý**: Giải thích về công cụ dựa trên trình xử lý/tài nguyên/và quản lý lời nhắc để triển khai máy chủ linh hoạt, có khả năng mở rộng.
  - **Mẫu thực tiễn**: Các tình huống thực tế trong đó mẫu máy chủ cấp thấp hữu ích cho tính năng và kiến trúc nâng cao.

#### Xác thực đơn giản (03-GettingStarted/11-simple-auth)
- **Đã thêm chương mới**: Hướng dẫn từng bước triển khai xác thực đơn giản trong máy chủ MCP.
  - **Khái niệm xác thực**: Giải thích rõ sự khác biệt giữa xác thực và ủy quyền, cũng như cách xử lý thông tin xác thực.
  - **Triển khai xác thực cơ bản**: Các mẫu xác thực dựa trên middleware bằng Python (Starlette) và TypeScript (Express), kèm ví dụ mã.
  - **Tiến tới bảo mật nâng cao**: Hướng dẫn bắt đầu với xác thực đơn giản rồi nâng cấp lên OAuth 2.1 và RBAC, kèm tham chiếu đến các mô-đun bảo mật nâng cao.

Những nội dung bổ sung này cung cấp hướng dẫn thực tiễn, dễ áp dụng để xây dựng các cách triển khai máy chủ MCP mạnh mẽ, an toàn và linh hoạt hơn, kết nối các khái niệm nền tảng với những mẫu triển khai nâng cao trong môi trường sản xuất.

## Ngày 29 tháng 9 năm 2025

### Bài thực hành tích hợp cơ sở dữ liệu cho máy chủ MCP - Lộ trình học tập thực hành toàn diện

#### 11-MCPServerHandsOnLabs - Chương trình học tích hợp cơ sở dữ liệu hoàn chỉnh mới
- **Lộ trình học gồm 13 bài thực hành**: Đã thêm chương trình học thực hành toàn diện để xây dựng máy chủ MCP sẵn sàng cho môi trường sản xuất với tích hợp cơ sở dữ liệu PostgreSQL
  - **Triển khai thực tế**: Trường hợp sử dụng phân tích bán lẻ Zava minh họa các mẫu cấp doanh nghiệp
  - **Lộ trình học tập có cấu trúc**:
    - **Bài thực hành 00-03: Nền tảng** - Giới thiệu, Kiến trúc cốt lõi, Bảo mật và đa đối tượng thuê, Thiết lập môi trường
    - **Bài thực hành 04-06: Xây dựng máy chủ MCP** - Thiết kế cơ sở dữ liệu và lược đồ, Triển khai máy chủ MCP, Phát triển công cụ  
    - **Bài thực hành 07-09: Tính năng nâng cao** - Tích hợp tìm kiếm ngữ nghĩa, Kiểm thử và gỡ lỗi, Tích hợp VS Code
    - **Bài thực hành 10-12: Sản xuất và thực hành tốt nhất** - Chiến lược triển khai, Giám sát và khả năng quan sát, Thực hành tốt nhất và tối ưu hóa
  - **Công nghệ doanh nghiệp**: Khung FastMCP, PostgreSQL với pgvector, Azure OpenAI embeddings, Azure Container Apps, Application Insights
  - **Tính năng nâng cao**: Bảo mật ở cấp hàng (RLS), tìm kiếm ngữ nghĩa, truy cập dữ liệu đa đối tượng thuê, vector embedding, giám sát thời gian thực

#### Chuẩn hóa thuật ngữ - Chuyển đổi mô-đun thành bài thực hành
- **Cập nhật tài liệu toàn diện**: Đã cập nhật có hệ thống mọi tệp README trong 11-MCPServerHandsOnLabs để dùng thuật ngữ "Bài thực hành" thay cho "Mô-đun"
  - **Tiêu đề phần**: Đã đổi "Nội dung của Mô-đun này" thành "Nội dung của Bài thực hành này" trong cả 13 bài thực hành
  - **Mô tả nội dung**: Đã đổi "Mô-đun này cung cấp..." thành "Bài thực hành này cung cấp..." trong toàn bộ tài liệu
  - **Mục tiêu học tập**: Đã đổi "Kết thúc mô-đun này..." thành "Kết thúc bài thực hành này..." 
  - **Liên kết điều hướng**: Đã chuyển mọi tham chiếu "Mô-đun XX:" thành "Bài thực hành XX:" trong các tham chiếu chéo và phần điều hướng
  - **Theo dõi tiến độ hoàn thành**: Đã đổi "Sau khi hoàn thành mô-đun này..." thành "Sau khi hoàn thành bài thực hành này..."
  - **Giữ nguyên các tham chiếu kỹ thuật**: Giữ nguyên tham chiếu đến mô-đun Python trong các tệp cấu hình (ví dụ: `"module": "mcp_server.main"`)

#### Cải tiến cẩm nang học tập (study_guide.md)
- **Bản đồ chương trình học trực quan**: Đã thêm phần "11. Bài thực hành tích hợp cơ sở dữ liệu" mới với hình ảnh hóa toàn diện cấu trúc bài thực hành
- **Cấu trúc kho lưu trữ**: Đã mở rộng từ mười lên mười một phần chính, kèm mô tả chi tiết về 11-MCPServerHandsOnLabs
- **Hướng dẫn lộ trình học tập**: Đã cải thiện hướng dẫn điều hướng để bao quát các phần 00-11
- **Phạm vi công nghệ**: Đã bổ sung chi tiết về FastMCP, PostgreSQL và tích hợp dịch vụ Azure
- **Kết quả học tập**: Nhấn mạnh việc phát triển máy chủ sẵn sàng cho môi trường sản xuất, các mẫu tích hợp cơ sở dữ liệu và bảo mật cấp doanh nghiệp

#### Cải tiến cấu trúc README chính
- **Thuật ngữ dựa trên bài thực hành**: Đã cập nhật README.md chính trong 11-MCPServerHandsOnLabs để sử dụng nhất quán cấu trúc "Bài thực hành"
- **Tổ chức lộ trình học tập**: Lộ trình rõ ràng từ các khái niệm nền tảng qua triển khai nâng cao đến triển khai vào môi trường sản xuất
- **Tập trung vào thực tế**: Nhấn mạnh việc học thực tiễn, dễ áp dụng với các mẫu và công nghệ cấp doanh nghiệp

### Cải thiện chất lượng và tính nhất quán của tài liệu
- **Nhấn mạnh học tập thực hành**: Củng cố phương pháp thực tiễn dựa trên bài thực hành trong toàn bộ tài liệu
- **Tập trung vào các mẫu doanh nghiệp**: Làm nổi bật các cách triển khai sẵn sàng cho môi trường sản xuất và những cân nhắc về bảo mật doanh nghiệp
- **Tích hợp công nghệ**: Bao quát toàn diện các dịch vụ Azure hiện đại và mẫu tích hợp AI
- **Lộ trình học tập**: Lộ trình rõ ràng, có cấu trúc từ khái niệm cơ bản đến triển khai vào môi trường sản xuất

## Ngày 26 tháng 9 năm 2025

### Cải tiến nghiên cứu tình huống - Tích hợp GitHub MCP Registry

#### Nghiên cứu tình huống (09-CaseStudy/) - Tập trung phát triển hệ sinh thái
- **README.md**: Mở rộng đáng kể với nghiên cứu tình huống toàn diện về GitHub MCP Registry
  - **Nghiên cứu tình huống GitHub MCP Registry**: Nghiên cứu tình huống toàn diện mới xem xét việc GitHub ra mắt MCP Registry vào tháng 9 năm 2025
    - **Phân tích vấn đề**: Xem xét chi tiết những thách thức trong việc khám phá và triển khai máy chủ MCP bị phân mảnh
    - **Kiến trúc giải pháp**: Phương pháp registry tập trung của GitHub với khả năng cài đặt VS Code chỉ bằng một cú nhấp
    - **Tác động kinh doanh**: Những cải thiện có thể đo lường được về quy trình tiếp nhận nhà phát triển và năng suất
    - **Giá trị chiến lược**: Tập trung vào triển khai tác tử theo mô-đun và khả năng tương tác giữa các công cụ
    - **Phát triển hệ sinh thái**: Định vị như nền tảng cơ sở cho tích hợp tác tử
  - **Cấu trúc nghiên cứu tình huống được cải thiện**: Đã cập nhật cả bảy nghiên cứu tình huống với định dạng nhất quán và mô tả toàn diện
    - Azure AI Travel Agents: Nhấn mạnh điều phối đa tác tử
    - Tích hợp Azure DevOps: Tập trung vào tự động hóa quy trình làm việc
    - Truy xuất tài liệu thời gian thực: Triển khai ứng dụng khách bảng điều khiển Python
    - Trình tạo kế hoạch học tập tương tác: Ứng dụng web hội thoại Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Kết luận toàn diện**: Viết lại phần kết luận, nêu bật bảy nghiên cứu tình huống trải rộng trên nhiều khía cạnh triển khai MCP
    - Tích hợp doanh nghiệp, điều phối đa tác tử, năng suất nhà phát triển
    - Phát triển hệ sinh thái, phân loại các ứng dụng giáo dục
    - Thông tin chuyên sâu hơn về các mẫu kiến trúc, chiến lược triển khai và phương pháp hay nhất
    - Nhấn mạnh MCP là giao thức trưởng thành, sẵn sàng đưa vào môi trường sản xuất

#### Cập nhật hướng dẫn học tập (study_guide.md)
- **Bản đồ chương trình học trực quan**: Cập nhật sơ đồ tư duy để bổ sung GitHub MCP Registry vào phần Nghiên cứu tình huống
- **Mô tả nghiên cứu tình huống**: Nâng cấp từ các mô tả chung chung thành bản phân tích chi tiết bảy nghiên cứu tình huống toàn diện
- **Cấu trúc kho lưu trữ**: Cập nhật mục 10 để phản ánh phạm vi nghiên cứu tình huống toàn diện, kèm chi tiết triển khai cụ thể
- **Tích hợp nhật ký thay đổi**: Thêm mục ngày 26 tháng 9 năm 2025 ghi lại việc bổ sung GitHub MCP Registry và cải tiến nghiên cứu tình huống
- **Cập nhật ngày tháng**: Cập nhật dấu thời gian ở chân trang để phản ánh lần chỉnh sửa mới nhất (Ngày 26 tháng 9 năm 2025)

### Cải thiện chất lượng tài liệu
- **Tăng cường tính nhất quán**: Chuẩn hóa định dạng và cấu trúc nghiên cứu tình huống trong cả bảy ví dụ
- **Phạm vi bao quát toàn diện**: Các nghiên cứu tình huống hiện bao quát những kịch bản doanh nghiệp, năng suất nhà phát triển và phát triển hệ sinh thái
- **Định vị chiến lược**: Tăng cường tập trung vào MCP như một nền tảng nền tảng để triển khai hệ thống tác tử
- **Tích hợp tài nguyên**: Cập nhật tài nguyên bổ sung để thêm liên kết GitHub MCP Registry

## Ngày 15 tháng 9 năm 2025

### Mở rộng chủ đề nâng cao - Vận chuyển tùy chỉnh và kỹ thuật ngữ cảnh

#### Các phương thức vận chuyển tùy chỉnh của MCP (05-AdvancedTopics/mcp-transport/) - Hướng dẫn triển khai nâng cao mới
- **README.md**: Hướng dẫn triển khai hoàn chỉnh cho các cơ chế vận chuyển MCP tùy chỉnh
  - **Phương thức vận chuyển Azure Event Grid**: Triển khai phương thức vận chuyển hướng sự kiện phi máy chủ toàn diện
    - C#, ví dụ bằng TypeScript và Python tích hợp Azure Functions
    - Các mẫu kiến trúc hướng sự kiện cho giải pháp MCP có khả năng mở rộng
    - Bộ nhận webhook và xử lý thông điệp theo cơ chế đẩy
  - **Phương thức vận chuyển Azure Event Hubs**: Triển khai phương thức vận chuyển truyền trực tuyến thông lượng cao
    - Khả năng truyền trực tuyến theo thời gian thực cho các kịch bản có độ trễ thấp
    - Chiến lược phân vùng và quản lý điểm kiểm tra
    - Xử lý theo lô thông điệp và tối ưu hóa hiệu suất
  - **Các mẫu tích hợp doanh nghiệp**: Ví dụ kiến trúc sẵn sàng cho môi trường sản xuất
    - Xử lý MCP phân tán trên nhiều Azure Functions
    - Kiến trúc vận chuyển kết hợp nhiều loại phương thức vận chuyển
    - Các chiến lược đảm bảo độ bền, độ tin cậy và xử lý lỗi của thông điệp
  - **Bảo mật và giám sát**: Tích hợp Azure Key Vault và các mẫu khả năng quan sát
    - Xác thực bằng danh tính được quản lý và quyền truy cập tối thiểu cần thiết
    - Đo từ xa bằng Application Insights và giám sát hiệu suất
    - Bộ ngắt mạch và các mẫu chịu lỗi
  - **Khung kiểm thử**: Các chiến lược kiểm thử toàn diện cho phương thức vận chuyển tùy chỉnh
    - Kiểm thử đơn vị bằng đối tượng giả lập và khung mô phỏng
    - Kiểm thử tích hợp bằng Azure Test Containers
    - Các lưu ý về kiểm thử hiệu suất và tải

#### Kỹ thuật ngữ cảnh (05-AdvancedTopics/mcp-contextengineering/) - Lĩnh vực AI mới nổi
- **README.md**: Khảo sát toàn diện kỹ thuật ngữ cảnh với tư cách là một lĩnh vực mới nổi
  - **Nguyên tắc cốt lõi**: Chia sẻ ngữ cảnh đầy đủ, nhận biết quyết định hành động và quản lý cửa sổ ngữ cảnh
  - **Sự tương thích với giao thức MCP**: Cách thiết kế MCP giải quyết các thách thức của kỹ thuật ngữ cảnh
    - Giới hạn cửa sổ ngữ cảnh và chiến lược tải tăng dần
    - Xác định mức độ liên quan và truy xuất ngữ cảnh linh hoạt
    - Xử lý ngữ cảnh đa phương thức và các cân nhắc về bảo mật
  - **Phương pháp triển khai**: Kiến trúc đơn luồng so với đa tác tử
    - Kỹ thuật chia đoạn và ưu tiên ngữ cảnh
    - Chiến lược tải ngữ cảnh tăng dần và nén ngữ cảnh
    - Phương pháp ngữ cảnh phân lớp và tối ưu hóa truy xuất
  - **Khung đo lường**: Các chỉ số mới nổi để đánh giá hiệu quả ngữ cảnh
    - Các cân nhắc về hiệu quả đầu vào, hiệu suất, chất lượng và trải nghiệm người dùng
    - Các phương pháp thử nghiệm để tối ưu hóa ngữ cảnh
    - Phương pháp phân tích lỗi và cải tiến

#### Cập nhật điều hướng chương trình học (README.md)
- **Cấu trúc mô-đun được cải tiến**: Cập nhật bảng chương trình học để bổ sung các chủ đề nâng cao mới
  - Đã thêm Kỹ thuật ngữ cảnh (5.14) và Vận chuyển tùy chỉnh (5.15) vào các mục
  - Định dạng nhất quán và liên kết điều hướng trong tất cả mô-đun
  - Cập nhật mô tả để phản ánh phạm vi nội dung hiện tại

### Cải tiến cấu trúc thư mục
- **Chuẩn hóa cách đặt tên**: Đổi tên "mcp transport" thành "mcp-transport" để nhất quán với các thư mục chủ đề nâng cao khác
- **Tổ chức nội dung**: Tất cả thư mục 05-AdvancedTopics hiện tuân theo cùng một quy tắc đặt tên (mcp-[topic])

### Cải thiện chất lượng tài liệu
- **Tương thích với đặc tả MCP**: Tất cả nội dung mới đều tham chiếu MCP Specification 2025-06-18 hiện hành
- **Ví dụ đa ngôn ngữ**: Ví dụ mã toàn diện bằng C#, TypeScript và Python
- **Tập trung vào doanh nghiệp**: Các mẫu sẵn sàng cho môi trường sản xuất và tích hợp đám mây Azure xuyên suốt
- **Tài liệu trực quan**: Sơ đồ Mermaid để trực quan hóa kiến trúc và luồng

## Ngày 18 tháng 8 năm 2025

### Cập nhật toàn diện tài liệu - Tiêu chuẩn MCP 2025-06-18

#### Các phương pháp bảo mật tốt nhất cho MCP (02-Security/) - Hiện đại hóa toàn diện
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Viết lại hoàn toàn để phù hợp với MCP Specification 2025-06-18
  - **Yêu cầu bắt buộc**: Bổ sung các yêu cầu MUST/MUST NOT rõ ràng từ đặc tả chính thức, kèm chỉ báo trực quan dễ nhận biết
  - **12 thực tiễn bảo mật cốt lõi**: Tái cấu trúc từ danh sách 15 mục thành các miền bảo mật toàn diện
    - Bảo mật mã thông báo và xác thực có tích hợp nhà cung cấp danh tính bên ngoài
    - Quản lý phiên và bảo mật phương thức vận chuyển với các yêu cầu mật mã
    - Bảo vệ trước mối đe dọa đặc thù AI có tích hợp Microsoft Prompt Shields
    - Kiểm soát truy cập và quyền với nguyên tắc đặc quyền tối thiểu
    - An toàn và giám sát nội dung có tích hợp Azure Content Safety
    - Bảo mật chuỗi cung ứng với quy trình xác minh thành phần toàn diện
    - Bảo mật OAuth và ngăn chặn vấn đề đại diện nhầm có triển khai PKCE
    - Ứng phó sự cố và khôi phục với các khả năng tự động hóa
    - Tuân thủ và quản trị phù hợp với quy định
    - Kiểm soát bảo mật nâng cao với kiến trúc zero trust
    - Tích hợp hệ sinh thái bảo mật Microsoft với các giải pháp toàn diện
    - Liên tục phát triển bảo mật bằng các biện pháp thích ứng
  - **Các giải pháp bảo mật của Microsoft**: Hướng dẫn tích hợp được cải tiến cho Prompt Shields, Azure Content Safety, Entra ID và GitHub Advanced Security
  - **Tài nguyên triển khai**: Các liên kết tài nguyên toàn diện được phân loại theo Tài liệu MCP chính thức, Giải pháp bảo mật Microsoft, Tiêu chuẩn bảo mật và Hướng dẫn triển khai

#### Kiểm soát bảo mật nâng cao (02-Security/) - Triển khai doanh nghiệp
- **MCP-SECURITY-CONTROLS-2025.md**: Cải tổ toàn diện với khung bảo mật cấp doanh nghiệp
  - **9 miền bảo mật toàn diện**: Mở rộng từ các biện pháp kiểm soát cơ bản thành khung chi tiết cấp doanh nghiệp
    - Xác thực và phân quyền nâng cao có tích hợp Microsoft Entra ID
    - Kiểm soát bảo mật mã thông báo và chống chuyển tiếp với quy trình xác thực toàn diện
    - Kiểm soát bảo mật phiên có khả năng ngăn chặn chiếm quyền
    - Kiểm soát bảo mật đặc thù AI để ngăn chặn chèn lời nhắc và đầu độc công cụ
    - Ngăn chặn tấn công đại diện nhầm bằng bảo mật proxy OAuth
    - Bảo mật thực thi công cụ với cơ chế hộp cát và cách ly
    - Kiểm soát bảo mật chuỗi cung ứng với xác minh phần phụ thuộc
    - Kiểm soát giám sát và phát hiện có tích hợp SIEM
    - Ứng phó sự cố và khôi phục với các khả năng tự động hóa
  - **Ví dụ triển khai**: Bổ sung các khối cấu hình YAML chi tiết và ví dụ mã
  - **Tích hợp giải pháp Microsoft**: Bao quát toàn diện các dịch vụ bảo mật Azure, GitHub Advanced Security và quản lý danh tính doanh nghiệp

#### Bảo mật chủ đề nâng cao (05-AdvancedTopics/mcp-security/) - Triển khai sẵn sàng cho môi trường sản xuất
- **README.md**: Viết lại hoàn toàn để triển khai bảo mật doanh nghiệp
  - **Phù hợp với đặc tả hiện hành**: Cập nhật theo MCP Specification 2025-06-18 với các yêu cầu bảo mật bắt buộc
  - **Xác thực nâng cao**: Tích hợp Microsoft Entra ID với các ví dụ toàn diện về .NET và Java Spring Security
  - **Tích hợp bảo mật AI**: Triển khai Microsoft Prompt Shields và Azure Content Safety với các ví dụ Python chi tiết
  - **Giảm thiểu mối đe dọa nâng cao**: Ví dụ triển khai toàn diện về
    - Ngăn chặn tấn công đại diện nhầm bằng PKCE và xác thực sự đồng ý của người dùng
    - Ngăn chặn chuyển tiếp mã thông báo bằng xác thực đối tượng nhận và quản lý mã thông báo an toàn
    - Ngăn chặn chiếm quyền phiên bằng liên kết mật mã và phân tích hành vi
  - **Tích hợp bảo mật doanh nghiệp**: Giám sát bằng Azure Application Insights, quy trình phát hiện mối đe dọa và bảo mật chuỗi cung ứng
  - **Danh sách kiểm tra triển khai**: Phân biệt rõ các biện pháp kiểm soát bảo mật bắt buộc và được khuyến nghị, cùng lợi ích từ hệ sinh thái bảo mật Microsoft

### Chất lượng tài liệu và sự phù hợp với tiêu chuẩn
- **Tham chiếu đặc tả**: Cập nhật tất cả tham chiếu theo MCP Specification 2025-06-18 hiện hành
- **Hệ sinh thái bảo mật Microsoft**: Tăng cường hướng dẫn tích hợp xuyên suốt toàn bộ tài liệu bảo mật
- **Triển khai thực tế**: Bổ sung ví dụ mã chi tiết bằng .NET, Java và Python cùng các mẫu dành cho doanh nghiệp
- **Tổ chức tài nguyên**: Phân loại toàn diện tài liệu chính thức, tiêu chuẩn bảo mật và hướng dẫn triển khai
- **Chỉ báo trực quan**: Đánh dấu rõ các yêu cầu bắt buộc và phương pháp được khuyến nghị


#### Các khái niệm cốt lõi (01-CoreConcepts/) - Hiện đại hóa toàn diện
- **Cập nhật phiên bản giao thức**: Cập nhật tham chiếu theo MCP Specification 2025-06-18 hiện hành với quy tắc đánh phiên bản theo ngày (định dạng YYYY-MM-DD)
- **Tinh chỉnh kiến trúc**: Cải thiện mô tả về Hosts, Clients và Servers để phản ánh các mẫu kiến trúc MCP hiện hành
  - Định nghĩa rõ Hosts là các ứng dụng AI điều phối nhiều kết nối MCP client
  - Mô tả Clients là các bộ kết nối giao thức duy trì quan hệ một-một với server
  - Bổ sung các kịch bản triển khai cục bộ và từ xa cho Servers
- **Tái cấu trúc các phần tử nguyên thủy**: Cải tổ toàn diện các phần tử nguyên thủy của server và client
  - Phần tử nguyên thủy của Server: Resources (nguồn dữ liệu), Prompts (mẫu), Tools (hàm có thể thực thi) với giải thích và ví dụ chi tiết
  - Phần tử nguyên thủy của Client: Sampling (các lần hoàn tất của LLM), Elicitation (đầu vào của người dùng), Logging (gỡ lỗi/giám sát)
  - Cập nhật theo cơ chế khám phá hiện hành (`*/list`), truy xuất (`*/get`), và thực thi (`*/call`) các mẫu phương thức
- **Kiến trúc giao thức**: Giới thiệu mô hình kiến trúc hai lớp
  - Lớp dữ liệu: Nền tảng JSON-RPC 2.0 với quản lý vòng đời và các phần tử nguyên thủy
  - Lớp vận chuyển: STDIO (cục bộ) và Streamable HTTP với SSE (từ xa) các cơ chế vận chuyển
- **Khung bảo mật**: Các nguyên tắc bảo mật toàn diện, bao gồm sự đồng ý rõ ràng của người dùng, bảo vệ quyền riêng tư dữ liệu, an toàn khi thực thi công cụ và bảo mật lớp vận chuyển
- **Mẫu giao tiếp**: Cập nhật thông điệp giao thức để thể hiện các luồng khởi tạo, khám phá, thực thi và thông báo
- **Ví dụ mã**: Làm mới các ví dụ đa ngôn ngữ (.NET, Java, Python, JavaScript) để phản ánh các mẫu MCP SDK hiện hành

#### Bảo mật (02-Security/) - Cải tổ bảo mật toàn diện  
- **Phù hợp với tiêu chuẩn**: Hoàn toàn phù hợp với các yêu cầu bảo mật của MCP Specification 2025-06-18
- **Sự phát triển của xác thực**: Tài liệu hóa quá trình chuyển từ máy chủ OAuth tùy chỉnh sang ủy quyền cho nhà cung cấp danh tính bên ngoài (Microsoft Entra ID)
- **Phân tích mối đe dọa đặc thù AI**: Mở rộng phạm vi bao quát các vectơ tấn công AI hiện đại
  - Kịch bản tấn công chèn lời nhắc chi tiết với ví dụ thực tế
  - Cơ chế đầu độc công cụ và các kiểu tấn công "rug pull"
  - Tấn công đầu độc cửa sổ ngữ cảnh và gây nhầm lẫn cho mô hình
- **Giải pháp bảo mật AI của Microsoft**: Bao quát toàn diện hệ sinh thái bảo mật Microsoft
  - AI Prompt Shields với kỹ thuật phát hiện nâng cao, làm nổi bật và dấu phân cách
  - Các mẫu tích hợp Azure Content Safety
  - GitHub Advanced Security để bảo vệ chuỗi cung ứng
- **Giảm thiểu mối đe dọa nâng cao**: Các biện pháp kiểm soát bảo mật chi tiết cho
  - Chiếm quyền phiên với các kịch bản tấn công đặc thù MCP và yêu cầu về ID phiên mật mã
  - Vấn đề đại diện nhầm trong các kịch bản proxy MCP với yêu cầu đồng ý rõ ràng
  - Lỗ hổng chuyển tiếp mã thông báo với các biện pháp kiểm soát xác thực bắt buộc
- **Bảo mật chuỗi cung ứng**: Mở rộng phạm vi bảo mật chuỗi cung ứng AI, bao gồm mô hình nền tảng, dịch vụ nhúng, nhà cung cấp ngữ cảnh và API bên thứ ba
- **Bảo mật nền tảng**: Tăng cường tích hợp với các mẫu bảo mật doanh nghiệp, bao gồm kiến trúc zero trust và hệ sinh thái bảo mật Microsoft
- **Tổ chức tài nguyên**: Phân loại toàn diện các liên kết tài nguyên theo loại (Tài liệu chính thức, tiêu chuẩn, nghiên cứu, giải pháp Microsoft, hướng dẫn triển khai)

### Cải thiện chất lượng tài liệu
- **Mục tiêu học tập có cấu trúc**: Cải thiện mục tiêu học tập bằng các kết quả cụ thể, có thể hành động 
- **Tham chiếu chéo**: Thêm liên kết giữa các chủ đề liên quan về bảo mật và khái niệm cốt lõi
- **Thông tin hiện hành**: Cập nhật mọi tham chiếu ngày tháng và liên kết đặc tả theo tiêu chuẩn hiện hành
- **Hướng dẫn triển khai**: Bổ sung hướng dẫn triển khai cụ thể, có thể hành động xuyên suốt cả hai phần

## Ngày 16 tháng 7 năm 2025

### Cải tiến README và điều hướng
- Thiết kế lại hoàn toàn phần điều hướng chương trình học trong README.md
- Đã thay thế `<details>` thẻ bằng định dạng dựa trên bảng dễ tiếp cận hơn
- Tạo các tùy chọn bố cục thay thế trong thư mục mới có tên "alternative_layouts"
- Bổ sung các ví dụ điều hướng dạng thẻ, dạng tab và dạng đàn xếp
- Cập nhật phần cấu trúc kho lưu trữ để bao gồm tất cả tệp mới nhất
- Cải thiện phần "Cách sử dụng chương trình học này" với các đề xuất rõ ràng
- Cập nhật liên kết đặc tả MCP để trỏ đến đúng URL
- Thêm phần Kỹ thuật ngữ cảnh (5.14) vào cấu trúc chương trình học

### Cập nhật hướng dẫn học tập
- Chỉnh sửa toàn diện hướng dẫn học tập để phù hợp với cấu trúc kho lưu trữ hiện tại
- Thêm các phần mới về MCP Clients và Tools, cùng các MCP Server phổ biến
- Cập nhật Bản đồ chương trình học trực quan để phản ánh chính xác mọi chủ đề
- Cải thiện mô tả Chủ đề nâng cao để bao quát tất cả lĩnh vực chuyên biệt
- Cập nhật phần Nghiên cứu tình huống để phản ánh các ví dụ thực tế
- Thêm nhật ký thay đổi toàn diện này

### Đóng góp cộng đồng (06-CommunityContributions/)
- Thêm thông tin chi tiết về các MCP server tạo hình ảnh
- Thêm phần toàn diện về cách sử dụng Claude trong VSCode
- Thêm hướng dẫn thiết lập và sử dụng ứng dụng terminal Cline
- Cập nhật phần MCP client để bao gồm mọi lựa chọn client phổ biến
- Cải thiện các ví dụ đóng góp với mẫu mã chính xác hơn

### Chủ đề nâng cao (05-AdvancedTopics/)
- Sắp xếp tất cả thư mục chủ đề chuyên biệt theo quy tắc đặt tên nhất quán
- Thêm tài liệu và ví dụ về kỹ thuật ngữ cảnh
- Thêm tài liệu tích hợp tác tử Foundry
- Cải thiện tài liệu tích hợp bảo mật Entra ID

## Ngày 11 tháng 6 năm 2025

### Khởi tạo
- Phát hành phiên bản đầu tiên của chương trình học MCP cho người mới bắt đầu
- Tạo cấu trúc cơ bản cho cả 10 phần chính
- Tạo Bản đồ chương trình học trực quan để điều hướng
- Thêm các dự án mẫu ban đầu bằng nhiều ngôn ngữ lập trình

### Bắt đầu (03-GettingStarted/)
- Tạo các ví dụ triển khai máy chủ đầu tiên
- Bổ sung hướng dẫn phát triển ứng dụng khách
- Đưa vào hướng dẫn tích hợp ứng dụng khách LLM
- Thêm tài liệu về tích hợp VS Code
- Triển khai (SSE) ví dụ máy chủ

### Các khái niệm cốt lõi (01-CoreConcepts/)
- Bổ sung phần giải thích chi tiết về kiến trúc máy khách-máy chủ
- Tạo tài liệu về các thành phần chính của giao thức
- Ghi lại các mẫu nhắn tin trong MCP

## 23 tháng 5, 2025

### Cấu trúc kho lưu trữ
- Khởi tạo kho lưu trữ với cấu trúc thư mục cơ bản
- Tạo tệp README cho từng phần chính
- Thiết lập hạ tầng dịch thuật
- Thêm hình ảnh và sơ đồ

### Tài liệu
- Tạo README.md ban đầu với phần tổng quan chương trình học
- Đã thêm CODE_OF_CONDUCT.md và SECURITY.md
- Thiết lập SUPPORT.md với hướng dẫn nhận trợ giúp
- Tạo cấu trúc sơ bộ cho tài liệu hướng dẫn học tập

## 15 tháng 4, 2025

### Lập kế hoạch và xây dựng khung
- Lập kế hoạch ban đầu cho chương trình học MCP cho người mới bắt đầu
- Xác định mục tiêu học tập và đối tượng hướng đến
- Phác thảo cấu trúc 10 phần của chương trình học
- Xây dựng khung khái niệm cho các ví dụ và nghiên cứu tình huống
- Tạo các ví dụ nguyên mẫu ban đầu cho những khái niệm chính

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->