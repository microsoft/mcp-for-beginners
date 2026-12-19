# Bài học từ những người tiên phong áp dụng

[![Video giới thiệu bài học từ những người đầu tiên áp dụng MCP](../../../translated_images/vi/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Hãy dùng mã nguồn có phiên bản bên dưới nếu video hiển thị cú pháp SDK cũ hơn.

MCP chuẩn hóa quyền truy cập vào công cụ, tài nguyên và lời nhắc. MCP không chọn
mô hình, không thực thi việc tuân thủ tiêu chuẩn ngành và cũng không tự khiến hành động của công cụ trở nên an toàn.
Mô-đun này phân biệt **các tình huống minh họa phục vụ học tập** với **các dự án bên ngoài đã được ghi nhận
bên ngoài**, rồi biến các tình huống đó thành một ứng dụng cục bộ có thể chạy được.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Trình độ:** Trung cấp, có hướng dẫn thân thiện với người mới bắt đầu. **Thời lượng:** 20–40 phút
cho bài học chính và bài thực hành cục bộ, không tính thời gian thiết lập và tải xuống. Các
dự án tùy chọn sẽ mất nhiều thời gian hơn.

## Trước khi bắt đầu

Tiếp tục từ [Mô-đun 06: Cộng đồng và đóng góp](../06-CommunityContributions/README.md).
Ôn lại các khái niệm trong mô-đun đó và nắm được vai trò của host, client, server, công cụ, tài nguyên và
lời nhắc.
Nếu chưa quen với những khái niệm này, hãy xem lại [Các khái niệm cốt lõi](../01-CoreConcepts/README.md).
Bài thực hành cục bộ cần Python và một thiết bị đầu cuối; hướng dẫn
[thiết lập](samples/python/README.md) liệt kê các phiên bản cần dùng. Không cần tài khoản đám mây
hay dữ liệu khách hàng thực.

Trong bài học này, **dữ liệu cố định** là dữ liệu kiểm thử được xác định trước; **định tuyến mô hình** có nghĩa là
chọn nhà cung cấp mô hình nào sẽ xử lý một yêu cầu; còn **ủy quyền** có nghĩa là
kiểm tra xem một danh tính có được phép thực hiện hành động hay không.
Một **SDK** là bộ công cụ phát triển phần mềm; **lược đồ** mô tả cấu trúc của
dữ liệu; còn **giao vận** chuyển thông điệp giữa client và server.
**JSON-RPC** là định dạng thông điệp MCP dùng cho các yêu cầu, phản hồi và
thông báo; **siêu dữ liệu** là thông tin bổ sung được đính kèm vào thông điệp.
Bộ **nhớ đệm** lưu kết quả tạm thời để dùng lại; **tenant** là một
tổ chức hoặc khách hàng khác được cách ly.

Hãy theo lộ trình này: chạy client cục bộ, đọc ba tình huống, kiểm tra mức độ hiểu bài, rồi quyết định có muốn tìm hiểu
hay không
[hướng dẫn về server của Microsoft](microsoft-mcp-servers.md). Hướng dẫn này là một nhánh tùy chọn
trước khi tiếp tục đến [Mô-đun 10: Xây dựng quy trình MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Mục tiêu học tập

Sau khi hoàn thành mô-đun này, bạn sẽ có thể:

- Phân tích các yêu cầu tích hợp trong hỗ trợ khách hàng, chăm sóc sức khỏe và tài chính.
- Xây dựng và thực hành với một ứng dụng MCP có công cụ, tài nguyên và lời nhắc.
- Phân biệt các khả năng của giao thức với chính sách của host, nhà cung cấp và ủy quyền.
- Đánh giá một triển khai bên ngoài dựa trên nguồn thông tin và bằng chứng có thể thực thi.
- Thiết kế các thử nghiệm về định tuyến, quản lý lời nhắc và tạo nội dung có bước rà soát.

## Chạy ứng dụng học tập

Bắt đầu với [mẫu Python](samples/python/README.md). Mẫu này chỉ dùng
`mcp==2.3.0` SDK và dữ liệu tổng hợp. Không cần tài khoản, khóa API, tải mô hình,
hồ sơ bệnh nhân, cơ sở dữ liệu hay tài nguyên trả phí.

Server [máy chủ](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) cung cấp ba công cụ chỉ đọc, một tài nguyên,
và một lời nhắc. Client [máy khách](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) khởi chạy server thông qua
đầu vào và đầu ra tiêu chuẩn (stdio)rồi khám phá các khả năng của server và gọi từng
tính năng. Làm theo README của mẫu để chạy một lần, sau đó giữ kết quả JSON
mở trong khi đọc các tình huống bên dưới. Nếu quá thời gian chờ khi khám phá, hãy xem phần khắc phục sự cố của
mẫu và dùng các giá trị dự kiến được liệt kê để theo dõi các khái niệm trong lúc
tìm hiểu lỗi.

Dùng một ngôn ngữ có thể chạy được giúp các bài học theo lĩnh vực dễ so sánh. Với các ngôn ngữ khác,
hãy xem các bản triển khai hoạt động trong
[mẫu C# có phiên bản](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
và [mẫu Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Đó là các tạo tác riêng của Mô-đun 04, không phải bản triển khai C#/và Java của
các tình huống trong Mô-đun 07 này.

### Những thay đổi trong giao thức

Nhật ký thay đổi [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
mô tả những thay đổi liên quan đến các ví dụ này. SDK xử lý các thông điệp giao thức để mã ứng dụng có thể tập trung vào công cụ và dữ liệu.
mà ứng dụng cung cấp.

- Các yêu cầu hiện đại đều tự chứa; không cần
  `initialize`/`notifications/initialized` bắt tay hay phiên ở cấp giao thức.
- `server/discover` quảng bá các phiên bản và khả năng được hỗ trợ.
- Mỗi yêu cầu mang theo phiên bản giao thức và các khả năng của client trong `_meta`.
  Kết quả có `resultType` để xác định loại của chúng. Với kết quả có thể lưu đệm,
  `ttlMs` cho biết thời gian hiệu lực tính bằng mili giây và `cacheScope` nêu rõ
  phản hồi dành cho công khai hay riêng tư.
- Tài nguyên không tồn tại sẽ dùng mã JSON-RPC `-32602`; các phiên bản sửa đổi không được hỗ trợ sẽ dùng `-32022`.
- Các yêu cầu Streamable HTTP cần có `Mcp-Method` và, nếu áp dụng, `Mcp-Name`.
  Mẫu này dùng stdio và **không kiểm thử tiêu đề HTTP hay ủy quyền từ xa**.
- Các ứng dụng mới không nên dùng Roots, Sampling hoặc Logging đã lỗi thời.
  Hãy giữ các lệnh gọi nhà cung cấp mô hình trong ứng dụng và thông tin chẩn đoán stdio trên stderr.

SDK xử lý các lớp bao. Chỉ riêng Python `Client(mode="2026-07-28")` không phải là
bằng chứng về việc khám phá: chế độ đó khởi tạo một kết quả khám phá cục bộ. Mẫu này
gửi yêu cầu khám phá đến tiến trình con một cách tường minh và sử dụng phản hồi đã được xác thực.
SDK cũng có thể hỗ trợ các client cũ hơn; đây không phải ví dụ từ chối phiên bản cũ.

## Ba tình huống minh họa

Đây là **các tình huống hư cấu dùng để đào tạo**, chứ không phải báo cáo về bất kỳ
khách hàng nào, dù được nêu tên hay ẩn danh. Không có dữ liệu đo lường về giảm chi phí, cải thiện lâm sàng,
tăng tốc độ triển khai hay chứng nhận tuân thủ nào làm cơ sở cho những tình huống này.

### Tình huống 1: Hỗ trợ khách hàng doanh nghiệp

**Vấn đề:** Các nhóm hỗ trợ khác nhau muốn đưa ra câu trả lời nhất quán trong khi thử nghiệm
các nhà cung cấp mô hình khác nhau. Kiến thức dùng chung không nên phụ thuộc vào dữ liệu huấn luyện của mô hình
hoặc cấp cho mô hình quyền cập nhật tài khoản khách hàng.

**Thiết kế ứng dụng:** Đưa các bài viết hỗ trợ đã được phê duyệt vào một công cụ chỉ đọc,
hiển thị các bản sửa đổi và cung cấp một lời nhắc rà soát có thể tái sử dụng. Host
chọn mô hình và trình câu trả lời đề xuất cho người rà soát. Một công cụ ghi phiếu hỗ trợ riêng,
nếu được bổ sung sau này, cần có chính sách ủy quyền và xác nhận riêng;
lời nhắc yêu cầu phê duyệt không phải là cơ chế thực thi.

**Thử nghiệm:** Trong kết quả của client, tìm `support`. Client gọi
`lookup_support_article` với `topic="billing"`.
Kết quả chứa bài viết `KB-DEMO-001`, bản sửa đổi, hướng dẫn cố định và
`requires_human_review=true`. `account_access` Chủ đề này cảnh báo không yêu cầu
mật khẩu hoặc mã thông báo truy cập. Các chủ đề không xác định sẽ tạo lỗi công cụ rõ ràng.

Lời nhắc `review_support_response` bao gồm bài viết và bản sửa đổi đã chọn.
Truy xuất lời nhắc không chạy mô hình hay gửi phản hồi cho khách hàng. Tài nguyên
`training://scenarios` mô tả tập dữ liệu cố định và ranh giới dữ liệu.

**Bài học:** MCP chuẩn hóa giao diện để truy cập ngữ cảnh đã được phê duyệt. Định tuyến mô hình,
lưu trữ thông tin xác thực, cách ly bộ nhớ đệm, thực thi việc rà soát và quyền
truy cập hệ thống phiếu hỗ trợ vẫn là trách nhiệm của ứng dụng. Chú giải công cụ chỉ là gợi ý,
không phải biện pháp kiểm soát truy cập.

**Bài tập thiết kế:** Đề xuất một khóa bộ nhớ đệm có chứa tenant, bản sửa đổi bài viết,
ngữ cảnh ủy quyền và cấu hình mô hình. Giải thích cách việc thu hồi quyền truy cập
làm mất hiệu lực các câu trả lời đã lưu đệm. Đừng lưu đệm văn bản khách hàng chỉ vì hai
yêu cầu có vẻ giống nhau.

**Đo lường trước khi tuyên bố có cải thiện:** Dùng cùng các câu hỏi tổng hợp và
thang tiêu chí rà soát cho từng nhà cung cấp. Ghi riêng độ chính xác của câu trả lời, nguồn được trích dẫn,
độ trễ, số token và dữ liệu giá thực tế. Mẫu này không gọi mô hình,
nên không cung cấp bằng chứng về chi phí mô hình hay chất lượng phản hồi.

### Tình huống 2: Tài liệu tham khảo y tế và sự rà soát của con người

**Vấn đề:** Một nhóm lâm sàng muốn diễn tập việc rà soát các bản tóm tắt do AI tạo ra
mà không để lộ dữ liệu bệnh nhân hoặc nhầm lẫn việc truy xuất tài liệu tham khảo với chẩn đoán.

**Thiết kế ứng dụng:** Bắt đầu với một ca bệnh hư cấu cố định và nguồn gốc được nêu rõ.
Một triển khai thực tế cần xác minh danh tính, ủy quyền ở cấp hồ sơ,
quyền truy cập ở mức tối thiểu cần thiết, quy tắc lưu giữ và các sự kiện kiểm toán
được bảo vệ phù hợp. Tổ chức chăm sóc sức khỏe phải tự đánh giá các yêu cầu pháp lý,
lâm sàng và hợp đồng hiện hành; một thiết lập SDK không thể chứng nhận việc
tuân thủ HIPAA.

**Thử nghiệm:** Tìm `healthcare` trong kết quả của client. Client gọi
`get_training_case` với `case_id="DEMO-001"` và trả về một
quy trình hư cấu cùng ba bước rà soát: xác nhận dữ liệu cố định, đối chiếu với
nguồn đã được phê duyệt và tìm người có chuyên môn lâm sàng rà soát cách diễn giải.
Tính năng này không nhận triệu chứng, tiền sử, mã định danh bệnh nhân hay truy vấn tùy ý.
Các mã ca bệnh khác và đối số bắt buộc bị thiếu đều gây lỗi.

**Bài học:** Xác định ranh giới dữ liệu trước khi thêm một bộ kết nối đến hồ sơ sức khỏe điện tử
(EHR) . Ví dụ này truy xuất tài liệu tham khảo dùng trong đào tạo; nó không
chẩn đoán, đề xuất điều trị, tích hợp với EHR hay chứng minh hiệu quả lâm sàng.
trên thực tế.

**Bài tập thiết kế:** Vẽ ranh giới ủy quyền giữa host,
server MCP và kho dữ liệu EHR. Quyết định nơi xác minh
quyền truy cập trong **từng yêu cầu**. của chuyên gia gửi yêu cầu. Mô tả các sự kiện kiểm toán hữu ích mà không đưa
văn bản bệnh nhân vào nhật ký chẩn đoán.

**Đo lường trước khi tuyên bố có cải thiện:** Với các dữ liệu cố định tổng hợp được
bác sĩ lâm sàng phê duyệt, hãy đánh giá độ trung thực với nguồn và thông tin bị lược bỏ. Ví dụ này không
xác lập sự an toàn lâm sàng, hiệu quả trong thực tế hay tuân thủ pháp luật: chưa có
nghiên cứu lâm sàng, triển khai thực tế hay đánh giá tuân thủ nào được thực hiện.

### Tình huống 3: Tính toán rủi ro tài chính

**Vấn đề:** Nhiều phòng ban cần một phép tính có thể tái lập, với các đầu vào rõ ràng
và công thức có thể truy vết, thay vì các con số do mô hình tạo ra mà chưa được rà soát.

**Thiết kế ứng dụng:** Giữ các phép tính xác định trong mã ứng dụng.
Cung cấp đầu vào có giới hạn và đầu ra có cấu trúc thông qua MCP. Phiên bản công thức
độc lập với giao thức và lưu giữ đủ thông tin nguồn gốc để rà soát.

**Thử nghiệm:** Tìm `finance` trong kết quả của client. Client gọi
`estimate_demo_expected_loss` với các đối số dạng chuỗi sau:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Công thức minh họa là mức độ rủi ro nhân với xác suất vỡ nợ,
rồi nhân với một trừ đi tỷ lệ thu hồi. Tổn thất kỳ vọng là `"12.00"` USD.
Kết quả bao gồm các chuỗi đầu vào, `formula_version="demo-el-v1"`,
`synthetic=true`, và một giới hạn nêu rõ đây không phải mô hình rủi ro
được hiệu chỉnh hay lời khuyên tài chính.

Số tiền là chuỗi thập phân từ 0 đến `999999999.99`, với tối đa hai
chữ số thập phân. Xác suất và tỷ lệ thu hồi nằm trong khoảng từ 0 đến 1, với
tối đa bốn chữ số thập phân. Ký hiệu khoa học, giá trị không hữu hạn và
đầu vào ngoài phạm vi đều bị từ chối. `Decimal` Phép tính
tránh sai lệch dấu phẩy động nhị phân; số tiền cuối cùng được làm tròn đến xu theo quy tắc nửa lên.

**Bài học:** Một công thức có thể tái lập không chứng minh được việc hiệu chỉnh mô hình,
tính công bằng, sự phê duyệt của cơ quan quản lý hay tính phù hợp cho vay hoặc đầu tư.
Những điều đó cần có bằng chứng và cơ chế quản trị độc lập.

**Bài tập thiết kế:** Thêm phiên bản công thức thứ hai bằng dữ liệu cố định tổng hợp.
Yêu cầu chọn phiên bản rõ ràng và có các trường hợp hồi quy tại ranh giới làm tròn.
Giải thích cách kiểm toán viên phân biệt công thức thay đổi với đầu vào thay đổi.

**Đo lường trước khi tuyên bố có cải thiện:** Kiểm tra các kết quả đã biết, trường hợp biên
và hành vi từ chối. Các bài kiểm thử xác minh phép tính và hành vi giao vận,
không xác minh độ chính xác của dự báo rủi ro, khả năng phát hiện gian lận hay việc tuân thủ quy định.

## Tìm hiểu từ các dự án bên ngoài đã được ghi nhận

Đọc [hướng dẫn về server MCP của Microsoft](microsoft-mcp-servers.md) để xem các nguồn,
giới hạn thiết lập và trạng thái tương thích của từng server. Một kho lưu trữ công khai
hoặc trang web có thể truy cập không chứng minh được `2026-07-28` khả năng tương thích trên dây.

### Tự động hóa trình duyệt với Playwright MCP

Mã nguồn [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
mô tả các công cụ trình duyệt sử dụng ảnh chụp khả năng truy cập có cấu trúc.
Ảnh chụp khả năng truy cập biểu diễn các phần tử có thể truy cập trên trang
và mối quan hệ giữa chúng dưới dạng dữ liệu có cấu trúc.
Hãy dùng bản triển khai của nhà phát hành thay vì tự dựng lại bằng một
API `createServer` do mình tưởng tượng ra.

Để thử nghiệm học tập, hãy dùng hồ sơ trình duyệt cô lập và một trang cục bộ dùng một lần.
Trước tiên, yêu cầu điều hướng và kiểm tra, sau đó đối chiếu mọi
bài kiểm thử được tạo với các xác nhận rõ ràng. Coi nội dung trang là đầu vào không đáng tin cậy.
Quyền truy cập trình duyệt có thể để lộ thông tin xác thực và thực hiện thao tác ghi; bản thân MCP không
cách ly trình duyệt hay khiến mọi tương tác đều có thể kiểm toán.

Trước khi dựa vào Playwright MCP, hãy kiểm tra các phiên bản giao thức được hỗ trợ và
hành vi trình duyệt của phiên bản bạn dùng; đo lường riêng
tác động đến năng suất.

### Azure MCP và dịch vụ lưu trữ là hai mối quan tâm khác nhau

Tệp [README của Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
mô tả các công cụ dành cho dịch vụ Azure và các tùy chọn lưu trữ từ xa riêng biệt.
Azure MCP Server không đồng nghĩa với dịch vụ lưu trữ được quản lý cho các ứng dụng MCP tùy ý.
Nếu chọn triển khai, hãy dùng các mẫu triển khai đã được ghi nhận;
bài học này không có tài nguyên tùy chỉnh `mcp.microsoft.com/v1` có thể chạy được.

Khi thử nghiệm, hãy xác định một thao tác chỉ đọc và vai trò có ít đặc quyền nhất
mà thao tác đó cần trước khi kết nối tài khoản. Đừng bật các thao tác ghi
chỉ để khám phá danh mục.

Hãy kiểm tra quyền truy cập dịch vụ Azure, triển khai, cấu hình danh tính, ranh giới
quyền trên đám mây và các phiên bản giao thức phù hợp với môi trường của bạn.

### NLWeb và Foundry

Tệp [README của NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
mô tả các giao diện trang web dạng hội thoại sử dụng nội dung web có cấu trúc và
một khả năng hướng đến `ask` MCP. Tài liệu giới thiệu các bản triển khai bằng chứng khái niệm,
không phải sự bảo đảm chung cho mọi triển khai.

Kho lưu trữ [Foundry thử nghiệm cũ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
hiện hướng người dùng đến bản xem trước Foundry MCP Server từ xa. Đừng làm theo
hướng dẫn khởi chạy thử nghiệm cũ như thể đó là dịch vụ hiện tại.

Hãy kiểm tra hỗ trợ giao thức và mức độ sẵn sàng cho môi trường thực tế của từng triển khai;
đừng cho rằng một trong hai dự án đã đo lường kết quả khách hàng.

## Dự án thực hành

Đây là các bài tập mở rộng, không phải những mẫu bổ sung đã hoàn thành hoặc kiểm thử.
Bắt đầu cục bộ với dữ liệu cố định tổng hợp và nhà cung cấp được giả lập.

### Dự án 1: Xây dựng định tuyến đa nhà cung cấp

**Mục tiêu:** Duy trì một giao diện MCP duy nhất trong khi so sánh ba bộ điều hợp mô hình.

Triển khai chính sách định tuyến phía máy chủ với ID nhà cung cấp và ID mô hình tường minh.
Bắt đầu với ba mô hình giả lập cục bộ có tính xác định, sau đó kiểm thử các nhà cung cấp không khả dụng,
hết thời gian chờ và các định dạng phản hồi khác nhau. Không để thông tin xác thực của nhà cung cấp trong
lời nhắc hoặc hệ thống quản lý mã nguồn. Chỉ thêm bộ nhớ đệm có nhận biết bên thuê sau khi xác định các quy tắc
vô hiệu hóa bộ nhớ đệm. Báo cáo quyết định định tuyến, độ trễ và lỗi mà không
ghi nhật ký nội dung yêu cầu nhạy cảm.

**Bằng chứng nghiệm thu:** Chạy cùng một bộ dữ liệu kiểm thử qua mọi bộ điều hợp; cho biết
nhà cung cấp nào đã xử lý từng yêu cầu, kiểm thử việc truyền lỗi hết thời gian chờ và chứng minh
rằng mục bộ nhớ đệm không thể được dùng chéo giữa các bên thuê hoặc vượt qua ranh giới phân quyền. Bảng điều khiển
chỉ hữu ích nếu phản ánh các phép đo này thay vì những khoản tiết kiệm bịa đặt.

### Dự án 2: Quản lý các phiên bản lời nhắc đã được phê duyệt

**Mục tiêu:** Tạo phiên bản, xét duyệt và truy xuất lời nhắc thông qua một API nhất quán.

Mở rộng kịch bản hỗ trợ bằng kho lưu trữ lời nhắc có quản lý phiên bản. Tách biệt phiên bản nháp và
phiên bản đã được phê duyệt, thực thi việc phê duyệt trong mã ứng dụng, đồng thời phân quyền riêng
cho thao tác đọc và thay đổi. Đưa phiên bản lời nhắc vào hồ sơ đánh giá.
Với MCP hiện đại, đừng để danh mục công cụ phụ thuộc vào các yêu cầu trước đó
của một kết nối; hãy thực thi quyền truy cập dữ liệu được bảo vệ tại thời điểm thực thi.

**Bằng chứng nghiệm thu:** Cho thấy một thay đổi trái phép sẽ thất bại, một phiên bản chưa được phê duyệt
không thể được cung cấp dưới dạng đã phê duyệt và có thể tái tạo một lượt đánh giá
dựa trên phiên bản được chỉ định. Chỉ sử dụng kho lưu trữ kiểm thử cục bộ.

### Dự án 3: Tạo nội dung có xét duyệt

**Mục tiêu:** Xây dựng quy trình tạo nội dung có xét duyệt, phản hồi và thông tin xuất xứ.

Dùng công cụ hỗ trợ và lời nhắc để chuẩn bị ngữ cảnh cho mô hình giả lập cục bộ.
Giữ nội dung truy xuất tách biệt với các chỉ dẫn đáng tin cậy. Lưu bản sửa đổi nguồn,
cấu hình mô hình và quyết định của người xét duyệt cùng với từng bản nháp.
Tách riêng việc xuất bản thành một thao tác được ủy quyền rõ ràng; đừng thêm thao tác ghi thực tế vào
email, phiếu hỗ trợ hoặc mạng xã hội trong bài tập này.

**Bằng chứng nghiệm thu:** Minh họa việc tạo bản nháp, các luồng xét duyệt bị từ chối và được phê duyệt,
cùng một đầu vào chứa các chỉ dẫn nhúng gây hiểu lầm.
Đo mức độ phù hợp với sự thật dựa trên các bài viết cố định, không chỉ dựa vào độ trôi chảy của đầu ra.

## Định hướng tương lai và nghiên cứu

Hãy xem đây là các câu hỏi cần tìm hiểu, không phải những đảm bảo đã được triển khai trong giao thức:

- Quyền truy cập và độ mới của bộ nhớ đệm nên tương tác với nhau như thế nào giữa các tổ chức?
- Những quy trình đa phương thức nào có lợi khi dùng tài nguyên MCP thay vì đầu vào công cụ?
- Máy chủ lưu trữ có thể so sánh những thay đổi về lược đồ, quyền và phiên bản như thế nào trước khi bật
  máy chủ đã nâng cấp?
- Ngoài mô tả của nhà phát hành, kho đăng ký nên yêu cầu những bằng chứng nào?
- Triển khai tại biên nên cân bằng giới hạn tài nguyên với độ trễ phản hồi như thế nào?

So sánh các đề xuất với
[đặc tả hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/)
và [các phần mở rộng](https://modelcontextprotocol.io/extensions/overview).
Đừng mô tả một phần mở rộng tuân thủ hoặc quy trình chứng nhận được đề xuất như thể đó là
tính năng đã tồn tại.

## Kiểm tra mức độ hiểu

1. Trong đầu ra của máy khách, trường nào cho thấy trường hợp chăm sóc sức khỏe là
   mô phỏng? Vì sao kết quả đó không chứng minh được hiệu quả lâm sàng?
2. Xác minh rằng `finance.expected_loss_usd` là `"12.00"`. Tính
   1,000 × 0.02 × (1 − 0.40) và so sánh với kết quả.
3. Nếu lời nhắc yêu cầu con người phê duyệt, ứng dụng còn phải làm gì
   trước khi xuất bản phản hồi?

**Kiểm tra:** Trường `synthetic` của đối tượng chăm sóc sức khỏe `true`là; một dữ liệu kiểm thử
hư cấu không phải là nghiên cứu lâm sàng. Phép tính cho kết quả 12 USD. Ứng dụng
phải tự thực thi việc xét duyệt và phân quyền: chỉ riêng văn bản lời nhắc không
ngăn được thao tác ghi.

## Bài tập bổ sung

1. Thay thế chính sách ứng dụng của một kịch bản nhưng giữ nguyên giao diện MCP.
   Xác định những kiểm thử nào cần thay đổi và những kiểm thử nào nên giữ nguyên.
2. Viết đặc tả kỹ thuật cho một dự án thực hành, bao gồm ranh giới dữ liệu,
   hành vi khi xảy ra lỗi và tiêu chí nghiệm thu có thể thực thi.
3. Chọn một máy chủ bên ngoài từ hướng dẫn đi kèm. Ghi lại chính xác bản phát hành,
   phiên bản máy chủ lưu trữ, giao thức truyền tải, phản hồi khám phá và kết quả của một công cụ chỉ đọc.
   Ghi lại mọi bước bạn không thể chạy và giải thích lý do.
4. Đề xuất một thử nghiệm trong ngành khác. Phân biệt mục tiêu minh họa với
   kết quả đo được và nêu rõ điều gì sẽ bác bỏ giả thuyết của bạn.

## Tài nguyên bổ sung

- [SDK Python chính thức v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Vòng đời 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Phân quyền 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Thư mục dự án MCP của Microsoft](https://github.com/microsoft/mcp)

## Tóm tắt và các bước tiếp theo

Mẫu này dùng MCP để cung cấp các tài liệu tham khảo mô phỏng và phép tính
có tính xác định. Ứng dụng vẫn chịu trách nhiệm về quyền, việc xét duyệt và mọi lời gọi
mô hình. Mô tả nguồn về các máy chủ bên ngoài không chứng minh được tính tương thích
hoặc độ an toàn.

Tùy chọn, hãy tìm hiểu [hướng dẫn về máy chủ của Microsoft](microsoft-mcp-servers.md), hoặc
tiếp tục hành trình có hướng dẫn đến [Mô-đun 10: Xây dựng quy trình MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->