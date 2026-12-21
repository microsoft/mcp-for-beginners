# Cộng đồng và đóng góp

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian ước tính:** 20–40 phút, không bao gồm thời gian thiết lập.
Tùy chọn [bài thực hành CSV](samples/python/README.md) có thời lượng ước tính
45–90 phút, không bao gồm thời gian thiết lập.

**Trước khi bắt đầu:** Hoàn thành [Chủ đề nâng cao của Mô-đun 05](../05-AdvancedTopics/README.md),
hoặc xem lại các bài học khi cần. Bạn nên biết cách một ứng dụng khách MCP gọi một
công cụ của máy chủ và cảm thấy thoải mái khi đọc các hàm Python và JSON. Đối với
bài tập tùy chọn, bạn cũng cần có thiết bị đầu cuối và Python; README mẫu
cung cấp hướng dẫn thiết lập.

[![Cách đóng góp cho MCP: công cụ, tài liệu, mã nguồn và hơn thế nữa](../../../translated_images/vi/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Chọn hình ảnh để xem bài học. Sử dụng mã nguồn có phiên bản bên dưới khi
video hiển thị cú pháp SDK cũ hơn hoặc quy trình đóng góp.

## Tổng quan

Đóng góp cho Giao thức Ngữ cảnh Mô hình (MCP) thông qua tài liệu, báo cáo về
sự cố, bộ công cụ phát triển phần mềm (SDK) bản sửa lỗi và các máy chủ được duy trì độc lập
máy chủ. Bài học này kết hợp hướng dẫn cộng đồng với một công cụ có thể chạy để xử lý
các giá trị được phân tách bằng dấu phẩy (CSV), một định dạng văn bản dành cho dữ liệu dạng bảng.

SDK là một thư viện giúp bạn triển khai giao thức. Ví dụ này sử dụng
SDK Python `mcp==2.3.0` và CPython `3.13.17`. Phiên bản gói của nó và
bản sửa đổi giao thức là các mã định danh khác nhau.

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Tìm cộng đồng MCP và kênh đóng góp phù hợp.
- Phân biệt các thay đổi về đặc tả với đóng góp cho SDK và máy chủ.
- Chạy và khám phá một công cụ MCP tùy chỉnh.
- Chuẩn bị một đóng góp có phạm vi tập trung cùng bằng chứng có thể tái hiện.
- Giải thích cách chia sẻ máy chủ mà không tự ý tạo ra API gói ở cấp giao thức.

## Hệ sinh thái cộng đồng MCP

Người duy trì giao thức, người duy trì SDK, tác giả máy chủ, nhà cung cấp tích hợp,
và người dùng đóng góp trong các kho lưu trữ khác nhau. Hãy bắt đầu với tài liệu hướng dẫn của dự án về
đóng góp thay vì cho rằng một quy trình duy nhất áp dụng ở mọi nơi.
Một **vấn đề** mô tả một vấn đề hoặc đề xuất; một **yêu cầu kéo (PR)** đề xuất
một thay đổi cụ thể để người khác xem xét. Máy chủ cung cấp các thao tác được gọi là
**công cụ**, và ứng dụng khách yêu cầu các thao tác đó thay mặt cho ứng dụng chủ của nó.

### Các kênh và tài nguyên chính thức

- [Tổ chức GitHub của MCP](https://github.com/modelcontextprotocol)
- [Tài liệu MCP](https://modelcontextprotocol.io/)
- [Đặc tả MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Các kênh giao tiếp của MCP](https://modelcontextprotocol.io/community/communication)
- [Các nhóm công tác và nhóm quan tâm](https://modelcontextprotocol.io/community/working-interest-groups)
- [Các máy chủ tham chiếu](https://github.com/modelcontextprotocol/servers)
- [Tổng quan về SDK chính thức](https://modelcontextprotocol.io/docs/sdk)
- [Danh mục MCP](https://modelcontextprotocol.io/registry/about)

### Nguồn lực cộng đồng

Các thư mục do cộng đồng duy trì như
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) và
[PulseMCP](https://www.pulsemcp.com/) giúp bạn khám phá các dự án. Chúng không phải là
bằng chứng cho thấy máy chủ an toàn, được duy trì hoặc tương thích với ứng dụng host của bạn.
Hãy xem xét mã nguồn, lịch sử phát hành, các quyền được yêu cầu và bằng chứng kiểm thử của máy chủ.
Hãy dùng trang liên lạc chính thức để tìm các kênh thảo luận hiện tại
thay vì dựa vào lời mời hoặc thẻ chưa được xác minh.

## Đóng góp cho MCP

### Chọn khoản đóng góp phù hợp

Một **lược đồ** mô tả cấu trúc dữ liệu. Một **kiểm thử hồi quy** phát hiện một
vấn đề từng được ghi nhận nếu nó tái diễn.

| Đóng góp | Bằng chứng cần kèm theo |
| --- | --- |
| Đặc tả hoặc lược đồ | Vấn đề, bản sửa đổi, thảo luận nhóm, nguyên mẫu |
| Bản sửa lỗi SDK | Bản phát hành chính xác, cách tái hiện, kiểm thử hồi quy thất bại |
| Tài liệu | Đính chính có nguồn tham chiếu, liên kết, ví dụ có thể chạy |
| Công cụ hoặc máy chủ mới | Phiên bản, lược đồ, giới hạn, kiểm thử, cài đặt |
| Hỗ trợ cộng đồng | Chi tiết tái hiện không chứa dữ liệu riêng tư |

Hãy dùng hướng dẫn đóng góp đặc tả cho các thay đổi giao thức, và với SDK bị ảnh hưởng,
hãy dùng trình theo dõi vấn đề để báo lỗi SDK, và hướng dẫn trong kho lưu trữ tài liệu
để sửa tài liệu. Máy chủ mới có thể được đặt trong kho lưu trữ riêng.

Tài liệu, phân loại và xử lý vấn đề, kiểm thử, hướng dẫn và cải thiện khả năng tiếp cận
cũng là những đóng góp có giá trị. Hãy tuân thủ quy tắc ứng xử của từng kho lưu trữ,
giấy phép, các yêu cầu đóng góp và chính sách công khai việc sử dụng hỗ trợ từ AI.

### Quy trình đóng góp đặc tả

Bản [hướng dẫn đóng góp chính thức](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
yêu cầu bằng chứng triển khai cụ thể và hướng các đề xuất theo
[quy trình Đề xuất cải tiến đặc tả (SEP) này](https://modelcontextprotocol.io/community/sep-guidelines).
Hãy thảo luận về đề xuất với nhóm làm việc liên quan trước khi soạn thảo, và
được bảo trợ trước khi đánh dấu pull request SEP là sẵn sàng để xem xét.

Tại ngày kiểm tra, chỉ thành viên của `modelcontextprotocol` GitHub
tổ chức mới có thể mở yêu cầu kéo đến kho lưu trữ đặc tả.
Người không phải thành viên nên dùng mẫu issue hoặc các nhóm làm việc của tổ chức để đề xuất thay đổi
được xem xét. Hạn chế này không phải là quy tắc chung áp dụng cho SDK hoặc các kho lưu trữ máy chủ độc lập; hãy đọc hướng dẫn riêng của chúng.
.

### Thiết lập kho lưu trữ đích

Đối với công việc đặc tả, hãy làm theo hướng dẫn hiện hành về
[thiết lập](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Hãy dùng `.nvmrc` (phiên bản Node) cùng tệp khóa (các phiên bản phụ thuộc), chứ không phải
các yêu cầu thời gian chạy của một SDK không liên quan. Tên tập lệnh bên dưới đã được đối chiếu với
[`package.json` tại `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tác vụ | Tập lệnh upstream |
| --- | --- |
| Kiểm tra tính hợp lệ của mã nguồn schema TypeScript | `npm run check:schema:ts` |
| Tạo lại các tạo phẩm schema | `npm run generate:schema` |
| Kiểm tra tài liệu | `npm run check:docs` |
| Định dạng mã nguồn và tài liệu | `npm run format` |
| Xem trước tài liệu | `npm run serve:docs` |

Bài tập CSV cục bộ không chạy các lệnh upstream này. Một số lệnh yêu cầu một
trình bao tương thích POSIX, chẳng hạn như Bash; hãy tham khảo hướng dẫn upstream cho
môi trường của bạn. Đừng chỉnh sửa thủ công các tạo tác schema được tạo tự động.

## Bài tập đóng góp: máy chủ CSV cục bộ

Một công cụ MCP là một thao tác do máy chủ cung cấp, chứ không phải lớp con của một
“thư viện chuẩn” được định nghĩa trong giao thức. Mẫu do chương trình học biên soạn này sử dụng
các API trong SDK Python chính thức, cụ thể là `MCPServer` và `@mcp.tool()` API.

Mở [mẫu có thể chạy và hướng dẫn thiết lập](samples/python/README.md).
Bài tập này không bắt buộc: bạn có thể đọc hướng dẫn đóng góp và tiếp tục
đến Mô-đun 07 mà không cần cài đặt gì. Nó giao tiếp qua đầu vào và đầu ra tiêu chuẩn
đầu vào và đầu ra (stdio), một kênh cục bộ giữa các tiến trình.
Mã nguồn đầy đủ ở đây:

- [Máy chủ](../../../06-CommunityContributions/samples/python/csv_server.py): tóm tắt CSV, lọc các hàng theo một
  chuỗi con khớp chính xác hoặc chuyển đổi các hàng thành bản ghi tương thích với JSON.
- [Máy khách](../../../06-CommunityContributions/samples/python/client.py): khởi chạy máy chủ qua stdio, gửi
  yêu cầu khám phá, liệt kê công cụ của máy chủ và thử nghiệm từng thao tác.
- [Kiểm thử](../../../06-CommunityContributions/samples/python/test_csv_server.py): xác minh hành vi với CSV, các đầu vào
  có giới hạn, các lỗi hiển thị và các yêu cầu giao thức thực tế.

Bài tập chỉ chấp nhận văn bản CSV. Bài tập không tải URL, đọc tệp cục bộ,
tải mô hình hoặc yêu cầu pandas. Đầu vào được giới hạn ở 16.384 byte UTF-8
(một bảng mã ký tự), 100 hàng dữ liệu và 32 cột. Bài tập từ chối
tiêu đề trùng lặp hoặc để trống và các hàng có độ rộng không nhất quán. Các giá trị CSV vẫn là
chuỗi: quá trình chuyển đổi không tự suy luận
kiểu số, thực thi công thức hoặc sửa đổi tệp.

### Đóng góp bản sửa lỗi

Giả sử bộ lọc CSV xử lý sai giá trị tìm kiếm của người dùng như một biểu thức
chính quy. Một ký tự nguyên văn `.` khi đó sẽ khớp với gần như mọi hàng thay vì một
dấu chấm. Mẫu này
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) thể hiện
hành vi mong muốn bằng một lời gọi công cụ thực tế. Đây là bài tập trong chương trình học, không phải khẳng định
rằng SDK chính thức có lỗi đó.

Đối với việc đóng góp cho một dự án hiện có:

1. Tái hiện hành vi được báo cáo trên đúng phiên bản phát hành.
2. Thêm một bài kiểm thử hồi quy có trọng tâm và thất bại trước khi sửa lỗi.
3. Thực hiện chỉnh sửa nhỏ nhất và chạy các bước kiểm tra được dự án quy định.
4. Mô tả nguyên nhân, hành vi mong đợi và kết quả quan sát được trong PR của bạn.

### Mở rộng công cụ

Chọn một cải tiến, chẳng hạn như chọn một tập hợp con các cột. Xác định
đầu vào/đầu ra theo hợp đồng, giữ nguyên các giới hạn hiện có, từ chối các cột không xác định,
và thêm một bài kiểm thử thực tế cho client trước khi thay đổi phần triển khai. Đừng trả về
thông báo thành công cho một thao tác chưa được triển khai.

Máy chủ đã triển khai chức năng tóm tắt, lọc và chuyển đổi. Một thao tác biến đổi
không được chủ ý quảng bá; việc bổ sung thao tác đó là một tác vụ mở rộng,
chứ không phải một luồng xử lý chưa hoàn thiện bị che giấu đằng sau phản hồi thành công.

### Hiểu hành vi hiện tại của giao thức

MCP `2026-07-28` mang theo phiên bản, danh tính và các khả năng trong mỗi yêu cầu;
nó không sử dụng quá trình bắt tay khởi tạo hoặc ID phiên MCP. Xem
[phiên bản hóa và khả năng tương thích](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Máy khách mẫu gửi yêu cầu `server/discover` để hỏi máy chủ hỗ trợ những phiên bản giao thức nào
và những khả năng nào. Nó xác thực phản hồi và chọn
bản sửa đổi mục tiêu. Nếu không, máy khách Python đã khóa phiên bản có thể sử dụng một kết quả khám phá được tạo cục bộ, vì vậy yêu cầu tường minh sẽ kiểm tra máy chủ thực tế. Sau đó
liệt kê công cụ và thực hiện các lệnh gọi stdio thực tế.
liệt kê công cụ và thực hiện các lệnh gọi stdio thực tế.

SDK tạo và xác thực lược đồ đầu vào của công cụ (mô tả về
các đối số được chấp nhận) từ chữ ký hàm có chú thích của nó. Ở cấp ứng dụng
việc xác thực vẫn áp dụng các giới hạn về byte UTF-8 và số hàng.
CSV không hợp lệ trả về kết quả công cụ báo lỗi, chứ không phải dữ liệu bịa đặt hay một phản hồi thành công
rỗng. Các bài kiểm thử cũng kiểm tra việc từ chối một phiên bản sửa đổi giao thức không được hỗ trợ.

## Tạo và chia sẻ máy chủ MCP

### Sử dụng SDK chính thức

Trang [tổng quan về SDK](https://modelcontextprotocol.io/docs/sdk) liên kết đến các bản triển khai ngôn ngữ
và cấp độ hỗ trợ của chúng. Với một ngôn ngữ khác, hãy bắt đầu với
các ví dụ mới nhất và tệp kê khai gói của ngôn ngữ đó thay vì dịch tên lớp Python
thành các API tự đoán.

Ví dụ có thể chạy của mô-đun này được viết bằng Python. Nếu dùng ngôn ngữ khác, hãy làm theo
hướng dẫn đóng góp SDK của ngôn ngữ đó và xác minh bản phát hành đã chọn trước khi xuất bản.

### Chia sẻ mã và hướng dẫn cài đặt

Chia sẻ một kho lưu trữ máy chủ có giấy phép, các phần phụ thuộc được cố định phiên bản và mã nguồn có thể thực thi
cùng các bài kiểm thử và tệp README. Ghi lại phương thức truyền tải, giao thức được hỗ trợ qua
các phiên bản, lược đồ đầu vào/đầu ra, các trường hợp lỗi, quyền và giới hạn tài nguyên.
Phân biệt một tiến trình stdio cục bộ với một dịch vụ từ xa.

Nếu phân phối một gói Python, hãy làm theo
[Hướng dẫn đóng gói Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Hãy sử dụng quy trình `pyproject.toml` hiện hành và kiểm tra việc cài đặt gói đã tạo
trong môi trường sạch. Đừng cho rằng việc nhập một gói giả tưởng
`mcp_tools` hoặc `mcp_server` có nghĩa là đã triển khai MCP SDK. SDK chính thức
là phần phụ thuộc được sử dụng ở đây `mcp`.

Bài tập này không phát hành gói phần mềm, gửi mục đăng ký lên registry hoặc triển khai
một dịch vụ từ xa. Việc phát hành cần có danh tính gói riêng, thông tin xác thực của bạn,
và bước xét duyệt bản phát hành. Không bao giờ đưa thông tin xác thực vào mã nguồn hoặc nhật ký.

### Sử dụng MCP Registry hiện có

Kho [đăng ký MCP chính thức](https://modelcontextprotocol.io/registry/about)
đã cung cấp khả năng khám phá siêu dữ liệu máy chủ. Nó trỏ đến các gói hoặc
máy chủ từ xa; đây không phải là nơi lưu trữ gói hay kho đăng ký các lệnh gọi công cụ riêng lẻ.
Hiện tài liệu mô tả đây là bản xem trước, vì vậy hãy kiểm tra lược đồ hiện tại và
[hướng dẫn xuất bản](https://modelcontextprotocol.io/registry/quickstart)
trước khi gửi siêu dữ liệu.

Đối với một dự án cộng đồng, hãy cân nhắc cải thiện tài liệu hoặc xây dựng một
thư mục chỉ đọc dựa trên API được tài liệu hóa của dự án. Đừng nhầm lẫn một bản demo trong bộ nhớ
CRUD với một sổ đăng ký dùng trong môi trường sản xuất. Việc xuất bản và xóa cần có xác minh danh tính
phân quyền, lưu trữ bền vững, biện pháp kiểm soát hành vi lạm dụng và một
người chịu trách nhiệm vận hành. Danh sách sổ đăng ký không thay thế việc đánh giá máy chủ.

### Bài thực hành: phát hiện không đồng nghĩa với tin tưởng

[Khám phá không đồng nghĩa với tin cậy](discover-vs-trust/README.md) (45–60 phút,
cộng thêm một bài tự chọn 15 phút) so sánh một mục trong Registry, một Server
Card, `server/discover`, và `tools/list`. Bạn xác thực một mục cục bộ `server.json`
đối chiếu với một lược đồ được ghim và siêu dữ liệu gói của nó, ghim các định nghĩa công cụ để một
mô tả đã thay đổi cần được phê duyệt lại, đồng thời giữ hoạt động khám phá tách biệt với
quyền. Bản [so sánh các tiện ích mở rộng](discover-vs-trust/extensions-comparison.md)
gắn nhãn Skills, Server Cards và Events bằng giai đoạn vòng đời đã công bố của chúng.
Không có gì được xuất bản lên một registry thực.

## Các phương pháp hay nhất về cộng tác và chia sẻ

Hãy giữ các pull request tập trung và phản hồi mang tính xây dựng khi được đánh giá. Một cách hữu ích
để đánh giá là kiểm tra:

- **Tính rõ ràng:** người đóng góp khác có thể cài đặt và hiểu mẫu này không?
- **Tính chính xác:** các bài kiểm thử có bao quát hành vi giao thức thực tế và những trường hợp lỗi không?
- **Tính tương thích:** SDK, môi trường chạy và phiên bản giao thức có được nêu rõ không?
- **Quyền hạn:** quyền truy cập dữ liệu, các lệnh gọi bên ngoài và tác động phụ có rõ ràng không?
- **Tính đầy đủ:** các phần phụ thuộc, hạn chế và lệnh có được ghi lại không?

Báo cáo riêng tư các mối lo ngại về bảo mật thông qua việc bảo mật
chính sách của dự án mục tiêu. Đừng đưa các chi tiết chưa công bố, token, dữ liệu CSV riêng tư hoặc thông tin nhạy cảm
vào nhật ký tái hiện trong issue hoặc PR công khai.

## Những điểm chính

- Chọn đúng kho lưu trữ và tuân theo quy trình đóng góp hiện tại của kho.
- Sử dụng các API SDK chính thức và xác định trung thực các ví dụ trong chương trình học.
- Kiểm thử các thao tác thành công và thất bại qua phương thức truyền tải thực tế.
- Chia sẻ bằng chứng có thể tái hiện, không khẳng định các ví dụ chưa chạy là hoạt động tốt.
- Phân biệt việc phân phối gói, khám phá máy chủ và gọi công cụ.

## Kiểm tra mức độ hiểu của bạn

1. Máy chủ trả về các hàng không đúng khi dùng bộ lọc giá trị nguyên văn. Bạn sẽ báo cáo
   sự cố ở đâu, và bằng chứng nào sẽ giúp người bảo trì tái hiện sự cố?
2. Tại sao việc máy chủ có tên trong danh mục không chứng minh rằng máy chủ đó an toàn để chạy?
3. Tại sao ví dụ lại yêu cầu rõ ràng `server/discover`?

<details>
<summary>Câu trả lời gợi ý</summary>

1. Hãy dùng trình theo dõi sự cố của máy chủ đó và nêu phiên bản của máy chủ, cùng một
   đầu vào nhỏ, không nhạy cảm, kết quả mong đợi, kết quả thực tế và các bước tái hiện.
2. Một mục liệt kê mô tả một máy chủ; bản thân mục đó không xác thực mã của máy chủ,
   quyền hạn, việc bảo trì hoặc khả năng tương thích.
3. Yêu cầu này kiểm tra các phiên bản và khả năng mà máy chủ thực tế công bố,
   thay vì dựa vào kết quả khám phá do máy khách tạo cục bộ.

</details>

Để luyện tập, hãy thực hiện bài [thực hành CSV tùy chọn](samples/python/README.md), sau đó
hãy thử cải tiến trong [Mở rộng công cụ](#extend-the-tool). Nếu bạn chia sẻ một
thay đổi, hãy tuân thủ chính sách đóng góp của dự án mục tiêu.

## Tài nguyên bổ sung

- [Python SDK `v2.3.0` mã nguồn](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Hướng dẫn đóng góp cho Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Các dự án cộng đồng MCP](https://github.com/topics/model-context-protocol)

## Tiếp theo là gì

Trước đó: [Chủ đề nâng cao](../05-AdvancedTopics/README.md) |
Bài thực hành tùy chọn: [Ví dụ CSV cục bộ](samples/python/README.md) |
Tiếp theo: [Bài học từ việc áp dụng sớm](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->