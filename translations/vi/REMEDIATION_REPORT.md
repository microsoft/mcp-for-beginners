<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Báo cáo khắc phục chương trình giảng dạy MCP

## Kết luận và phạm vi

**Trạng thái được cập nhật ngày 3 tháng 12 năm 2026, dựa trên `main` tại
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Các PR di chuyển được mô tả bên dưới
(#1277 đến #1302) và các PR về hành trình dành cho người mới bắt đầu (#1318 đến #1332) đã
được hợp nhất vào `main`; không có PR nào khác đang mở khi kiểm tra trạng thái này. Các
ví dụ chính thức nhắm đến MCP `2026-07-28`, với bằng chứng thực thi ngoại tuyến gốc cho
các phạm vi bên dưới. Đây **không phải là xác nhận an ninh hay chứng nhận cho mọi
SDK, hoạt động triển khai, tích hợp bên ngoài hoặc đoạn trích tài liệu**.

Cuộc kiểm tra ban đầu bắt đầu tại `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Bản
sửa đổi xác thực nguồn kết hợp là
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Bằng chứng theo từng mô-đun bên dưới được
ghi nhận dựa trên các bản sửa đổi trước khi hợp nhất đó và mang tính **lịch sử**; bằng chứng được lưu trữ hiện tại
nằm tại [CI, mức độ bao phủ cập nhật và
tái hiện](#ci-update-coverage-and-reproduction). Báo cáo này thay thế các
tuyên bố về trạng thái di chuyển trong [bản kiểm tra lịch sử có ghi ngày](AUDIT_REPORT.md); báo cáo
không viết lại kết quả ban đầu của cuộc kiểm tra đó.

Các mô-đun **00 đến 12** được bao quát. Các nội dung được tạo tự động `translations/` và
`translated_images/` không được chỉnh sửa hay tính là chương trình chính thức.
Các bản xuất bảo mật đã xác thực dạng thô, sổ đăng ký cảnh báo đầy đủ, bằng chứng bảo mật nguồn
và nhật ký lệnh chi tiết vẫn nằm trong các tạo tác phiên bị hạn chế, không nằm trong
kho lưu trữ công khai này.

## Cơ sở chính thức

Bản phát hành chính thức/các nguồn đặc tả được kiểm tra vào ngày 2–3 tháng 12 năm 2026. Lịch sử phát hành đặc tả
đầy đủ không có bản sửa đổi ổn định mới hơn hay
RC mới hơn. Bản `2026-07-28-RC` cũ hơn không phải là bản sửa đổi cuối cùng.

| Thành phần                            | Mục tiêu được quan sát                                          | Bằng chứng chính thức                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, bản cuối cùng                                      | [Đặc tả][spec], [bản phát hành][spec-release], [nhật ký thay đổi][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Bản phát hành][python-release]                                                                  |
| TypeScript SDK                       | máy khách mô-đun/máy chủ/lõi `2.4.0`; bộ điều hợp Node `2.1.2` | [Bản phát hành][typescript-release]                                                              |
| Gói TypeScript đơn khối cũ | `@modelcontextprotocol/sdk` bản phát hành `1.32.2`             | [Bản phát hành][legacy-typescript-release]; không phải SDK đơn khối `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Bản phát hành][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Bản phát hành][rust-release]                                                                    |
| Go                                   | Không áp dụng                                           | Không có mã nguồn Go được theo dõi hoặc `go.mod` trong phạm vi                                                  |
| MCP Inspector                        | Bản phát hành nguồn chính thức `2.17.0`                         | [Bản phát hành][inspector-release]; thực thi từ mã nguồn, không phải cài đặt thành công tạo tác npm |
| Bảo mật / ủy quyền             | Bản sửa đổi `2026-07-28`                                    | [Hướng dẫn bảo mật][security-spec], [ủy quyền][authorization-spec]                    |

Các bộ công cụ đã kiểm thử gồm Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`và Rust `1.100.1`.
Đây là các **phiên bản đã kiểm thử**, không phải bằng chứng rằng mọi runtime tối thiểu đã khai báo
đều hoạt động. Công cụ và môi trường được cô lập; không thay đổi runtime toàn cục, thông tin xác thực,
cài đặt bảo mật hay xác thực chứng chỉ.

## Ảnh chụp nhanh lịch sử về cảnh báo bảo mật và khả năng áp dụng tại máy cục bộ

> **Ảnh chụp nhanh lịch sử, không phản ánh trạng thái cảnh báo hiện tại.** Mọi thông tin trong phần này
> được thu thập ngày 3 tháng 12 năm 2026, khoảng từ 02:00 đến 02:32 UTC, trước khi
> các PR di chuyển được hợp nhất. Trạng thái cảnh báo hiện tại chưa được truy vấn lại cho
> báo cáo này và không được khẳng định ở đây. Những thay đổi đã hợp nhất không chứng minh rằng bất kỳ
> cảnh báo GitHub nào đã đóng. Người bảo trì được ủy quyền nên kiểm tra thẻ Security
> và chạy lại các truy vấn phân trang (xem [các việc còn lại của người vận hành
> cần thực hiện](#documentation-and-remaining-operator-work)).

Lần thu thập API phân trang cuối cùng vào **ngày 3 tháng 12 năm 2026, khoảng 02:00
UTC**, ban đầu trả về cùng **185 mã bản ghi** như lần thu thập ban đầu
Tất cả các trang đều được thu thập. Điều quan trọng là endpoint được truy vấn với
`state=open` đã bao gồm **một bản ghi được đánh dấu đã khắc phục từ ngày 23 tháng 10**. Một
truy vấn lặp lại độc lập xác nhận sai khác này. Đếm theo trạng thái thực tế của bản ghi cho kết quả
184 cảnh báo đang mở **chứ không phải 185. Bản xuất lịch sử được lưu giữ**, mà không âm thầm xóa bản ghi đã khắc phục. Truy vấn cuối cùng lúc
02:32 UTC **trả về**
182 bản ghi đang mở cùng bản ghi đã được khắc phục trước đó **Các**. lần đọc API riêng lẻ độc lập xác nhận hai bản ghi nghiêm trọng còn lại, vốn đã lỗi thời theo mốc cơ sở, được khắc phục
lúc 02:28 UTC. Không quy việc đóng cảnh báo nào cho các PR di chuyển, vì lúc đó chúng vẫn
chưa được hợp nhất.
Mức độ nghiêm trọng

| Số lượng từng mở trước đó  | Số lượng mở cuối cùng | Mới nằm ngoài dải ban đầu tại máy cục bộ | Đã khắc phục theo mốc cơ sở trong cuộc kiểm tra | Vẫn nằm trong dải ban đầu tại máy cục bộ | Nghiêm trọng |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Cao  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Trung bình      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Thấp    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Tổng cộng       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Đây là số lượng** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

phiên bản cảnh báo **không phải số khuyến cáo duy nhất hay đường dẫn khai thác đã được chứng minh**, Việc đối chiếu so sánh dải phiên bản do mỗi khuyến cáo cung cấp với các tệp khóa tích hợp ban đầu
và đã commit:
phiên bản có gói nằm ngoài dải ban đầu.

- **75** phiên bản có gói không còn trong cây phụ thuộc được tạo lại.
- **98** phiên bản liên quan đến các tệp kê khai phụ thuộc đóng gói lỗi thời đã bị xóa.
- **9** 2 bản ghi ban đầu đang mở
- **đã được xử lý trong mốc cơ sở và** được GitHub đánh dấu đã khắc phục trong thời gian chụp nhanh.
  1 bản ghi đã khắc phục khác
- **cũng đã được xử lý trong mốc cơ sở.** Không có không đồng nghĩa với kết quả kiểm thử: bằng chứng về chương trình thay thế được ghi lại

riêng. So sánh dải phiên bản tại máy cục bộ không phải là lần quét mới tất cả khuyến cáo, việc
bỏ qua cảnh báo hay trạng thái đóng trên GitHub. Số lượng trên biểu ngữ thông báo đẩy khớp với
trạng thái mở thực tế tương ứng, không phải số hàng được trả về chưa lọc.
Nguồn hoặc cài đặt

| Kết quả quan sát được                  | (ảnh chụp nhanh) (Hành động còn lại)                   | Dependabot đang mở                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| đã bỏ qua / ; có trả về thêm một bản ghi đã khắc phục        | `182` / `0`Chạy lại truy vấn phân trang và kiểm tra trạng thái hiện tại sau khi các PR đã được hợp nhất | Cảnh báo quét mã đang mở                  |
| Không suy ra cấu hình máy quét hoàn chỉnh từ danh sách trống          | `0`                                          | Khuyến cáo của kho lưu trữ                            |
| Không chứng minh rằng không có lỗi chưa được tiết lộ              | `0`                                          | Cảnh báo quét bí mật                                               |
| CHƯA ĐƯỢC XÁC MINH             | **HTTP**, Quản trị viên phải phân biệt quyền truy cập không khả dụng với tính năng quét bị tắt `404`                   | Các PR mở do Dependabot tạo                  |
| Các PR khắc phục được chuẩn bị thủ công, không phải PR của bot       | `0`                                          | Cấu hình thiết lập mặc định của CodeQL                                   |
| CHƯA ĐƯỢC XÁC MINH | **HTTP**, Quản trị viên phải kiểm tra cài đặt có hiệu lực `403`                   | Các bản cập nhật bảo mật                                             |
| cài đặt cảnh báo / CHƯA ĐƯỢC XÁC MINH | **HTTP**, Không thay đổi cài đặt nào `404`                   | Báo cáo riêng tư                                                                  |
| API trả về                  | Làm theo `enabled: false`                | SECURITY.md [và MSRC; không bật phương án thay thế nếu chưa được phê duyệt](SECURITY.md) Sổ đăng ký cảnh báo |

riêng tư gồm 185 hàng **lưu giữ toàn bộ 182 bản ghi đang mở tại thời điểm** chụp nhanh cùng ba bản ghi đã được xử lý theo mốc cơ sở. Sổ bao gồm nguồn
ID,/GHSA
CVE, CVSS, gói/hệ sinh thái, tệp kê khai và các dòng mốc cơ sở, mẫu, dải/bị ảnh hưởng, phiên bản đầu tiên đã vá, quan hệ phụ thuộc, trạng thái PR của bot, tuổi tính theo UTC,
phiên bản
mốc cơ sở và hiện tại, trạng thái GitHub, nhóm khắc phục và cách xử lý. Dữ liệu API/bị thiếu được ghi rõ là
CHƯA ĐƯỢC XÁC MINH **Ba mục đã lỗi thời theo mốc cơ sở không**. được ghi công cho các thay đổi này và cũng không bị bỏ qua. Không ghi nhận việc đóng cảnh báo trực tiếp nào cho
công việc này.
Các nhóm khắc phục phụ thuộc

### Cả tám PR dưới đây đã được hợp nhất vào

ngày 3 tháng 12 năm 2026. `main` Phạm vi

| Số phiên bản ban đầu mới được xử lý                     | PR bảo mật | Di chuyển hiện tại     | Mô-đun 02 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Mô-đun 03, bao gồm Rust                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Mô-đun 04 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Mô-đun 10                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Bản di chuyển hoàn chỉnh của Mô-đun 04                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

thay thế bản cập nhật phụ thuộc cũ tối giản (#1301) ; cả hai đều đã hợp nhất. Số lượng phiên bản là kết quả đối chiếu dải ban đầu
được ghi trong ảnh chụp nhanh phía trên và không phải số lượng cảnh báo hiện tại. (#1282)Bảng theo dõi di chuyển và thực thi gốc
Tất cả PR trong bảng này đã được hợp nhất vào

## ngày 3 tháng 12 năm 2026

. Bằng chứng tại máy cục bộ `main` (được ghi nhận trên mã nguồn trước khi hợp nhất của từng PR, không phải trên); lần chạy được lưu trữ sau đó
vào ngày `main`được mô tả trong phần
CI, mức độ bao phủ cập nhật và `main` tái hiện [ĐẠT
nghĩa là lần kiểm tra có tên đã đạt trên mã nguồn được ghi nhận. Mô phỏng nhà cung cấp kiểm tra tích hợp SDK](#ci-update-coverage-and-reproduction). **mà không chứng minh khả năng truy cập nhà cung cấp trực tiếp. Các bộ kiểm thử dùng chung và các lần kiểm tra Inspector gốc chồng lấn** không được cộng gộp như số lượng ứng dụng độc lập.
Mô-đun
Hành động và bằng chứng
PR đã hợp nhất/Giới hạn được nêu rõ
Máy chủ đã chỉnh sửa

| máy khách | vai trò mô hình, khám phá, MRTR, liên kết liên miền và các tuyên bố về quyền kiểm soát dữ liệu; bốn tham chiếu cục bộ và kiểm tra lint Markdown theo phạm vi đều đạt                                                                                                                                                                                                                   | Ba sơ đồ được rà soát mã nguồn, chưa kết xuất       | Thay các API bịa đặt                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | lỗi thời của bốn ngôn ngữ; C/biên dịch Java, Python/tải JS                                                                                           | [#1293][pr1293] | kiểm tra cú pháp đạt; 36 lượt trao đổi qua dây thực có giới hạn; kiểm tra lược đồ JSON cuối cùng                                                                                  |
| 01     | Các ví dụ nội tuyến được kiểm thử riêng; không chứng nhận tuân thủ đầy đủ bản upstream/Bài học bảo mật OAuth hiện hành và mẫu SDK chính thức được bảo vệ; cài đặt npm sạch#/bản dựng, 21 kiểm thử, danh sách Inspector được bảo vệ riêng/hai lời gọi/Trình duyệt                                                                                | [#1302][pr1302] | nhà cung cấp                                                    |
| 02     | CIMD/tích hợp đám mây và lần làm mới khuyến cáo cuối cùng vẫn chưa được xác minh/Cả 14 gốc npm đều khôi phục; 13 bản dựng cùng cú pháp JS, sáu bộ kiểm thử tập trung và 14 kiểm tra giao thức trung tâm; bảy bản dựng .NET/kiểm tra smoke dùng chung; sáu gốc Java                                                                                      | [#1284][pr1284] | 19 kiểm thử; sáu nhóm gốc Rust; 46 kiểm tra Python/Đã xảy ra một lần hết thời gian chờ khởi chạy tiến trình con Python; chạy lại toàn bộ không thay đổi đã đạt; các mô hình trực tiếp/danh tính/trình soạn thảo                                          |
| 03     | triển khai chưa được xác minh/JS/bốn kiểm thử giao thức thực của TS; Python                              | [#1289][pr1289] | năm kiểm thử phân trang và cả hai máy khách được tài liệu hóa; kiểm tra HTTP smoke của .NET độc lập và do Aspire quản lý; ba kiểm thử Java và lệnh verify sạch; tám thao tác Inspector/Dữ liệu hoàn tất được mô phỏng rõ ràng; triển khai đám mây và lần làm mới npm-audit cuối cùng chưa được xác minh/Thay các kênh giao tiếp phụ cũ bằng luồng hiện hành rõ ràng, các lời gọi do nhà cung cấp quản lý và ví dụ có thể thực thi; 31 kiểm tra Python, bốn kiểm thử Java, kiểm tra notebook ngoại tuyến và năm thao tác Inspector/Azure trực tiếp |
| 04     | Foundry/tìm kiếm/các bộ trung gian                                | [#1301][pr1301] | chất lượng và quét NVD chưa được xác minh                              |
| 05     | Thay các API đóng góp thư viện chuẩn bịa đặt                                      | [#1285][pr1285] | bằng máy chủ CSV thực có giới hạn; sáu kiểm thử, máy khách được tài liệu hóa và lời gọi danh sách/bộ lọc Inspector đạt/Không truy cập URL/hay tệp; xuất bản và các nền tảng khác chưa được xác minh/Không có quyền truy cập tệp; việc xuất bản và các nền tảng khác chưa được xác minh/Không có quyền truy cập URL                                                             |
| 06     | thư viện chuẩn/API đóng góp bằng máy chủ CSV thực có giới hạn; sáu kiểm thử, máy khách được tài liệu hóa và lời gọi danh sách/bộ lọc Inspector đạt/kiểm tra bộ lọc đạt                                                                                   | [#1296][pr1296] | Không truy cập URL/hay tệp; việc xuất bản và các nền tảng khác chưa được xác minh                                                                 |
| 07     | Đã thay thế các API không được hỗ trợ/thống kê/các tuyên bố về mức độ tuân thủ bằng ba kịch bản tổng hợp dựa trên mã nguồn; chín bài kiểm thử, danh sách client và Inspector/đạt kiểm thử gọi có mất phần thập phân                                                                  | [#1298][pr1298] | Không xác minh tính hợp lệ lâm sàng hoặc EHR thực tế/tài chính/tuyên bố của nhà cung cấp; chưa xác minh hỗ trợ sửa đổi máy chủ bên ngoài                          |
| 08     | Đã thay thế mã giả chưa hoàn chỉnh bằng tra cứu tài liệu hiện tại và quy trình làm việc của client; thêm bảy bài kiểm thử, giữ lại sáu bài kiểm thử sidecar SQLite và danh sách Inspector/đạt kiểm thử gọi tra cứu                                                               | [#1297][pr1297] | Sidecar là trình trợ giúp Python thông thường, không phải endpoint MCP                                                                     |
| 09     | Đã loại bỏ Chainlit/Semantic Kernel `mcp<2` trở ngại; mặc định hiện tại là stdio cục bộ/và CLI lập kế hoạch nghiên cứu có giới hạn; đạt 11 kiểm tra unittest, biên dịch và các lệnh được tài liệu hóa                                                           | [#1286][pr1286] | Endpoint Learn công khai từ chối cơ chế khám phá hiện đại; khả năng tương tác cũ tùy chọn được tách riêng                        |
| 10     | Đã hợp nhất các bài thực hành SDK hiện tại và loại bỏ các cây Inspector cũ được đóng gói kèm; 17 bài kiểm thử trong môi trường pip khóa bằng hash và uv đóng băng; chạy listener thực, Chromium, Git tạm thời và khởi chạy editor đã ghi nhận; đạt kiểm tra CLI và bằng chứng GUI Inspector thực tế | [#1290][pr1290] | Suy luận trực tiếp, Toolkit đã xác thực/giao diện Copilot, bản sao bên ngoài và GUI editor thực tế chưa được xác minh                             |
| 11     | Đã thêm một cơ sở dữ liệu chuẩn/ứng dụng RAG cho 13 bài học; đạt 39 bài kiểm thử, bỏ qua một bài do cơ sở dữ liệu trực tiếp; kiểm tra hồi quy khám phá thực tế và công cụ Inspector                                                                                 | [#1283][pr1283] | PostgreSQL trực tiếp/RLS, danh tính, embedding, triển khai và tải chưa được xác minh                                                     |
| 12     | Đã sửa thiết lập công cụ và khả năng tương thích/ranh giới bảo mật; đích cục bộ và bên ngoài đều đạt; các kiểm tra calculator hiện có và kiểm tra raw hiện đại đều đạt                                                                                   | [#1288][pr1288] | Giao diện người dùng ứng dụng hiện tại/OAuth/các bước trên đám mây chưa được thực hiện                                                                                 |

Danh mục hiện tại bị giới hạn bổ sung cho 77 thư mục gốc ứng viên ban đầu
các bộ kiểm thử dùng chung mới được đưa vào và ví dụ thay thế. Danh mục ghi lại
các phần phụ thuộc đã khai báo riêng với môi trường chạy đã kiểm thử và hành vi
trên giao thức được quan sát. Bài học dạng tài liệu, thư mục gốc tổng hợp, notebook, trình trợ giúp, client và
các gói khởi chạy đã loại bỏ không được báo cáo là máy chủ chạy độc lập.
Các khai báo SDK hiện tại và tệp khóa được giữ lại để có thể tái lập dựa trên
bằng chứng gốc đã ghi nhận, chứ không phải cam kết tương thích vĩnh viễn. Ràng buộc
cũ của mặc định Module 09 `mcp<2` đã được gỡ bỏ. Không có khai báo nào còn lại
ngăn cản việc khắc phục các dải cảnh báo ban đầu; kết luận đó không thay thế
cho các lần quét cảnh báo mới bị chặn. Danh mục quyết định ghim phiên bản riêng tư
phân biệt khai báo SDK thực tế với các kết quả tìm kiếm rộng theo tên dự án hoặc
thuộc tính.

## Các thay đổi về giao thức và hướng dẫn bảo mật

| Yêu cầu             | Đã triển khai hoặc kiểm tra                                                                                                             | Giới hạn                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Lõi không trạng thái          | Khám phá thực tế; yêu cầu `_meta`, danh tính máy chủ, kết quả đầy đủ; không có bắt tay cũ/header phiên trong các đường dẫn hiện đại đã kiểm thử        | Không phải bộ kiểm tra tuân thủ SDK thượng nguồn toàn diện                                                            |
| Truyền tải               | Client stdio gốc và Streamable HTTP/máy chủ; định tuyến HTTP hiện đại/kiểm tra kết quả                                                  | Proxy sản xuất, trình duyệt, triển khai và chính sách origin cần được xác thực theo từng môi trường              |
| MRTR                    | Phân giải đầu vào thực tế do client sở hữu/tích hợp nhà cung cấp, phản hồi có kiểu và trạng thái được bảo vệ trong các mẫu áp dụng                 | Tính toàn vẹn không đồng nghĩa với việc chỉ tiêu thụ một lần hoặc tính bất biến của hiệu ứng; phát lại chính xác đã được ủy quyền có thể lặp lại một hiệu ứng |
| Bằng chứng khám phá      | Client Python chủ động gửi yêu cầu khám phá, xác thực `DiscoverResult`, rồi tiếp nhận thông tin đó                                                   | Chỉ chế độ bắt buộc `discover()` có thể trả về dữ liệu tổng hợp đã lưu trong bộ nhớ đệm và không phải bằng chứng trên giao thức                       |
| Hành vi/của bộ nhớ đệm kết quả   | Các kiểm tra Raw bao quát `resultType`, trường bộ nhớ đệm, danh tính máy chủ, danh sách xác định và đầu vào không hợp lệ/bị thiếu trong các bộ kiểm thử được nêu tên       | Chuẩn hóa của Inspector không phải bằng chứng cho mọi trường raw                                                 |
| Phân trang              | Danh mục bất biến gồm 12 tài nguyên, mỗi trang bốn mục, xác thực cursor, mục dễ đọc và lỗi cursor/không hợp lệ hoặc đã cũ                  | Không tuyên bố có ngữ nghĩa snapshot nhiều bên ghi trong môi trường sản xuất                                                      |
| Tính năng không dùng nữa     | Sampling/Roots/Phân biệt logging, các chức năng thay thế hiện tại, đăng ký tùy chọn/gắn nhãn progress và phần mở rộng Tasks                | Không tuyên bố mọi phần mở rộng tùy chọn đều được triển khai hoặc kiểm tra                                            |
| OAuth và ủy quyền | Trách nhiệm của máy chủ tài nguyên so với client/nhà cung cấp, audience/issuer/kiểm tra scope, không chuyển tiếp token, CIMD/PKCE/hướng dẫn SSRF | Chưa xác minh tích hợp issuer tương tác và các biện pháp kiểm soát đa tenant trong môi trường sản xuất                              |
| Niềm tin và tác động phụ  | Ủy quyền ràng buộc với bên gọi, đầu vào có giới hạn, đặc quyền tối thiểu, nội dung công cụ không đáng tin cậy và hướng dẫn đối soát                      | Không đưa ra tuyên bố chung rằng handle, annotation hoặc bộ lọc nội dung thực thi việc ủy quyền                         |

Tìm kiếm mẫu cũ trong mã nguồn được theo dõi cho ra **19** kết quả khớp, được phân loại thay vì
xóa bỏ một cách máy móc: bốn lệnh gọi C stdio-builder hợp lệ,# sáu khẳng định rằng
không có header phiên, một khẳng định nhúng về phương thức lấy mẫu MRTR, một bước khởi tạo
bộ tạo khóa RSA và bảy chỗ sử dụng/lớp SDK trong các bài kiểm thử. Những điều này không xác lập hành vi trên giao thức cũ. Các so sánh lịch sử, `ClientSession`
chế độ tương thích bên ngoài tường minh, bí danh CLI và phần giải thích về tính năng
không còn dùng nữa vẫn được gắn nhãn có chủ đích.
Một đánh giá tĩnh độc lập có trọng điểm về các ranh giới tin cậy trong mã nguồn sản phẩm đã thay đổi

đã báo cáo
không phát hiện lỗ hổng mới có độ tin cậy cao trong mã nguồn thuộc phạm vi đã đánh giá **Phạm vi
đánh giá**. không phải là đánh giá bảo mật toàn diện trên baseline, khi chạy, phần phụ thuộc, triển khai hoặc theo phương pháp hình thức. Bằng chứng bị giới hạn vẫn ghi nhận các hạn chế ở trường hợp biên của SDK; không
phát hiện nhạy cảm nào được công bố thành khuyến cáo bảo mật công khai.
Bằng chứng và thiếu sót của công cụ quét

## Kiểm tra

| Bằng chứng hiện tại                           | Điều kiện kèm theo                                                                                                              | Các dải cảnh báo GitHub ban đầu                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Đã đối chiếu toàn bộ 185 ID ban đầu tại ảnh chụp ngày 3 tháng 12: 182 đang mở và ba mục đã được sửa từ trước theo baseline; 182 mục mới hết ảnh hưởng trong môi trường cục bộ    | Mang tính lịch sử, không phản ánh trạng thái cảnh báo hiện tại; không bao quát cảnh báo mới hoặc ghi nhận việc đóng cảnh báo trực tiếp nhờ công việc này       | Kiểm tra npm         |
| Một số lần kiểm tra theo phạm vi đã đạt; nhiều lần làm mới cuối cùng trả về HTTP                      | ; đã lưu lại các lỗi TLS của endpoint trực tiếp `429`CHƯA XÁC MINH            | **đối với nơi xảy ra lỗi; các đồ thị chỉ bảo mật trước đó không phải kết quả kiểm tra kiểm toán của quá trình chuyển đổi hiện đại** NuGet             |
| Mười hai lần quét dự án không báo cáo lỗ hổng đã biết trong các bước kiểm tra chủ sở hữu mã đã biên dịch                           | Không chứng minh được tính bảo mật của toàn bộ ứng dụng                                           | Cargo                                                                        |
| Sáu lần kiểm tra gốc đã đạt sau khi khắc phục; vẫn giữ lại các cảnh báo bảo trì mang tính thông tin                           | Số kết quả khớp khuyến cáo và số phiên bản cảnh báo GitHub là hai thước đo khác nhau                                       | Java dependency-check                                     |
| Cơ sở dữ liệu NVD           | Quyền truy cập API chưa đầy đủ/CHƯA XÁC MINH                                                                                            | **không phải là lần quét sạch**, Python                                                                             |
| Đã giữ lại bằng chứng kiểm tra gốc trước đó; các môi trường được ghim phiên bản mới khôi phục và vượt qua kiểm tra                          | Tính nhất quán của phần phụ thuộc không phải là quét lỗ hổng; kết quả trước đó không chứng nhận mọi môi trường cuối cùng `pip check`                                  | Bản dựng mã nguồn tùy chọn của Inspector |
| Các ghi đè tường minh của Module 10: kiểm tra root, web và launcher đều trả về 0; lần làm mới riêng của tiểu dự án CLI thất bại do | TLS `429`/Bản phát hành mã nguồn, phát hành npm, CLI, GUI và kiểm tra toàn cây là các khẳng định riêng biệt | CodeQL                           |
| Các bước kiểm tra PR của Module 03 đã vượt qua phân tích năm ngôn ngữ; lần                          | chạy tại [`main` đã vượt qua cả sáu `5fea3b7`][main-codeql] bổ sung Actions (Các lần chạy quan sát được không chứng minh cấu hình toàn kho lưu trữ; thiết lập mặc định của)   | UNVERIFIED **Secrets**       |
| Lần quét cây làm việc cuối cùng sau khi che thông tin nhạy cảm phát hiện một JWT dùng trong lab đã hết hạn, không thay đổi; không xác nhận thông tin xác thực còn hiệu lực; API không thể truy cập                         | Không phải là kiểm tra tính hợp lệ trực tiếp của thông tin xác thực hoặc quét toàn bộ lịch sử; không xoay vòng thông tin xác thực hay viết lại lịch sử         | Các kiểm tra CLI của Inspector sử dụng commit mã nguồn chính thức                      |

. Việc thực thi phiên bản
`2069a1a4d8c777360621f4c90c04017012bd5fae`được xác lập từ mã nguồn đó. Không thể xác minh sự tương đương với gói npm đã phát hành. `2.17.0` Module 10 ghi lại các ghi đè công cụ tùy chọn, có phạm vi hẹp và tái lập được, cùng bằng chứng
GUI riêng; các kết quả đó không chứng nhận cây CLI nguyên trạng được sử dụng ở nơi khác.
CI, phạm vi cập nhật và tái lập
PR

## đã bổ sung xác thực gốc lọc theo đường dẫn, khám phá manifest,

[các phụ thuộc giữa bộ kiểm thử dùng chung và phạm vi bao phủ của Dependabot. PR đã được hợp nhất vào #1281][pr1281] Bằng chứng được lưu trữ hiện tại tại
Tại
`main`.

### commit `main`

, bao gồm toàn bộ `main` PR chuyển đổi và hành trình cho người mới: `5fea3b7f8d0919dd089a52c916daa0c89d44602c`Bằng chứng được lưu trữ hiện tại tại
Mẫu

- lần chạy xác thực [sự kiện push;][main-ci] (định nghĩa quy trình [làm việc
  đã thành công: 29/29 công việc](.github/workflows/samples-ci.yml)) **đạt
  Các công việc này gồm công việc chọn lựa cộng với**. 28 đơn vị thực thi gốc **6 Cargo, 8 Maven, 3 npm, 2 NuGet và 9 pip**
  (. Không có công việc nào bị bỏ qua.)Lần chạy
- CodeQL [đã vượt qua cả][main-codeql] sáu **công việc phân tích: Rust,** Actions, Python, JavaScript
  TypeScript, Java/Kotlin và C/. GitHub báo cáo sự kiện của lần chạy là#; cấu hình thiết lập mặc định có hiệu lực vẫn
  CHƯA XÁC MINH `dynamic`xem
  **bảng cài đặt** (Một lần chạy lại cục bộ tại cùng commit đã vượt qua [các lỗi hồi quy hạ tầng](#historical-security-alert-snapshot-and-local-applicability)).
- ảnh chụp trước đó ghi nhận 49 **50** . Báo cáo chọn lựa đầy đủ một lần nữa
  (phát hiện các mục thư mục thuộc)hệ sinh thái
  bao phủ **71** manifest và tệp khóa được theo dõi/các đơn vị thực thi **99** được theo dõi
  và các thành viên **28** được bao phủ **43** bởi bộ kiểm thử dùng chung.
  Các PR hành trình cho người mới được thực hiện sau đó chủ yếu là tài liệu, nhưng bốn PR trong số đó

1329 và
(#1323, #1325, #cũng thay đổi notebook, mã hoặc bài kiểm thử, còn #1332) PR
1332 đã thay đổi registry mẫu. Những thay đổi đó diễn ra sau bằng chứng trước khi hợp nhất của #bộ theo dõi module; lần chạy lưu trữ thành công tại
bao quát chúng. `main` Lần chạy đó không xác lập quyền truy cập nhà cung cấp trực tiếp, hành vi của công cụ đồ họa hoặc
công nghệ hỗ trợ, tính riêng tư của tệp token trên Windows hay mọi ví dụ
tài liệu nội tuyến.
Các Module 00, 01 và 12 không có đơn vị thực thi lưu trữ; bằng chứng của chúng là
các kiểm tra cục bộ và nội tuyến trước đó được ghi ở trên, không phải ma trận lưu trữ.
Bằng chứng lịch sử trước khi hợp nhất

### Tại ảnh chụp mã nguồn tích hợp trước đó

các ứng viên kiểm toán ban đầu vẫn được phân loại rõ ràng. (`a76d99d1…`):

- **77** Các mục thư mục thuộc hệ sinh thái được phát hiện
- **71** bao gồm/manifest được theo dõi **99** và tệp khóa.
  Các đơn vị thực thi gốc bao gồm chính chúng và các
- **28** thành viên của bộ kiểm thử dùng chung; không mục nào trong số 71 mục bị âm thầm loại bỏ. **43** Các lỗi hồi quy hạ tầng đều vượt qua, bao gồm kiểm tra độ bao phủ YAML của Dependabot thực tế,
  định tuyến phân trang của client độc lập,
- **49** trình trợ giúp
  và các đường dẫn solution được theo dõi./Danh mục tĩnh được tạo lại tìm thấy/các khai báo phần phụ thuộc và
  các tệp Python đã phân tích cú pháp. Phân tích cú pháp không đồng nghĩa với thực thi chương trình.
- Các số liệu sử dụng mẫu số khác nhau, được nêu rõ. Không lặp lại một bộ kiểm thử dùng chung **72** cho từng dự án sản phẩm. Quy trình làm việc không thực thi tất cả ví dụ Markdown nội tuyến; bằng chứng riêng của Module 01 trên bốn ngôn ngữ không được
  mô tả thành phạm vi bao phủ của ma trận lưu trữ. **96** Các mảng đối số cài đặt

bản dựng
và kiểm thử chính xác cho từng đơn vị được lưu trong
registry mẫu
và giải thích trong

tài liệu về trình chạy/. Lệnh bị thiếu, mã thoát khác 0/và không tìm thấy bài kiểm thử đều khiến quy trình thất bại thay vì bị bỏ qua.
[Lệnh ở trên tạo báo cáo chọn lựa cục bộ; không commit nhật ký được tạo ra](../../.github/samples.json) hoặc bản xuất đã xác thực. Biên dịch cú pháp Python không phải là bản dựng gói,
[và bộ chọn thành công không đồng nghĩa với ma trận ứng dụng thành công.](.github/scripts/README.md)Lần chạy tích hợp
đầu tiên

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

đã thất bại do đường dẫn solution của Module 04 không chính xác
và thiếu các manifest 08
10 trước đó. Các manifest sau được bổ sung trong

quá trình chuyển đổi. Lần chạy thứ hai xác nhận lỗi đường dẫn solution. Lỗi đã được [sửa trong PR][initial-ci] 1281, kèm một kiểm tra hồi quy sẽ thất bại nếu chưa sửa. Lần chạy
thứ hai đã vượt qua 28 công việc còn lại, bao gồm các phần thay thế của Module 08/10.
Lần chạy
kết hợp mã nguồn đã sửa #đã xác thực phiên bản trước khi hợp nhất
THÀNH CÔNG, 29/29 công việc đã đạt/Các công việc này gồm công việc khám phá
và hạ tầng, cộng với toàn bộ [28 đơn vị thực thi gốc][final-ci] Không có công việc nào
`a76d99d1…`: **đang chờ, bị hủy, thất bại hoặc bị bỏ qua tại thời điểm đọc kết quả cuối cùng. Các trường hợp bỏ qua bài kiểm thử được ghi trong tài liệu,**. chẳng hạn bài kiểm thử cơ sở dữ liệu trực tiếp, vẫn áp dụng; các công việc thành công không
xác lập độ bao phủ tích hợp trực tiếp hoặc mọi ví dụ tài liệu nội tuyến. **Lịch sử tích hợp**. Các PR module được chuẩn bị dưới dạng chuỗi thay đổi gốc và PR độc lập, sau đó được hợp nhất
vào
ngày 3 tháng 12 năm 2026. Thứ tự đánh giá trước đây được giữ lại để
tham khảo:

### Chuỗi thay đổi gốc

rồi
Chuỗi thay đổi gốc `main` , rồi
Bộ kiểm thử .NET của Module 04 sử dụng trình trợ giúp của Module 03.

- Chuỗi thay đổi gốc **1287**: [#1278][pr1278] rồi [#1284][pr1284].
- Các PR module còn lại độc lập. Các cập nhật tài liệu lịch sử ở thư mục gốc **1299**: [#1279][pr1279], [#1289][pr1289]nằm trong [#1301][pr1301];
  ; báo cáo này và hạ tầng CI nằm trong
- Cơ sở chuỗi **1300**: [#1277][pr1277] thứ tự [#1290][pr1290].
- đầu
  Các điều kiện bảo vệ hàng đợi được kiểm tra trước khi đăng ký và các hậu điều kiện chính xác được xác minh sau đó. Việc đăng ký chuỗi thay đổi [#1280][pr1280]không
  [#1281][pr1281].

tự hợp nhất/các PR, bật tự động hợp nhất, gỡ bỏ cảnh báo, rebase nhánh của chủ sở hữu khác hoặc thay đổi chính sách tổ chức./Tập hợp/thứ tự
đầu **Các điều kiện bảo vệ hàng đợi được kiểm tra trước khi đăng ký và các hậu điều kiện chính xác được xác minh sau đó. Việc đăng ký chuỗi thay đổi** không
tự hợp nhất các PR, bật tự động hợp nhất, gỡ bỏ cảnh báo, rebase nhánh của chủ sở hữu khác hoặc thay đổi chính sách tổ chức.
các thiết lập. Những lần hợp nhất tiếp theo được ghi lại trong lịch sử PR.

## Tài liệu và công việc còn lại của người vận hành

Các tham chiếu cục bộ bị thiếu và đích đến đã ngừng hoạt động được xác nhận ban đầu đã được
sửa chữa hoặc gỡ bỏ thông qua các PR của mô-đun sở hữu chúng. Các liên kết thay thế đã được
kiểm tra, không phải phỏng đoán. Các đích đến bị hạn chế truy cập/có điều kiện vẫn
được ghi nhận rõ là chưa xác minh. Bằng chứng lint trong phạm vi giới hạn không phải là khẳng định rằng toàn bộ kho lưu trữ đã sạch:
các phát hiện về định dạng vẫn được giữ lại, đáng chú ý là những dòng dài trong các Mô-đun 01/02/04 và
một số nội dung nâng cao được công khai trong từng PR. Một lượt kiểm tra liên kết Markdown toàn diện trước khi hợp nhất đã xử lý
818 tham chiếu cục bộ **trong** tài liệu **174
. Trong số**. 449 đích bên ngoài **đã phản hồi thành công; tám đích vẫn**, **441** chưa được xác minh do bị từ chối
các phản hồi có điều kiện, hết thời gian chờ mạng hoặc hai/trang điều hướng mạng xã hội của GitHub trả về HTTP 404 cho người dùng ẩn danh. Neo, HTML thô,
URL thời gian chạy và hành vi giao diện người dùng khi đã đăng nhập chưa được chứng nhận. Một lượt kiểm tra riêng, chỉ trên các tài liệu tiếng Anh cục bộ trong lần làm mới này,
bên ngoài
và (đã tìm thấy `translations/` 1.520 tham chiếu tệp cục bộ
`translated_images/`) trong **175 tài liệu** và không có đích nào thực sự bị thiếu; mục duy nhất bị gắn cờ là một **dương tính giả do hàng rào mã**
trong
. Lượt kiểm tra này dùng một `03-GettingStarted/10-advanced/README.md`phương pháp đếm khác với các số liệu lịch sử ở trên, vì vậy hai tập số liệu không thể
so sánh với nhau; lượt kiểm tra cũng không kiểm tra lại các liên kết bên ngoài, vốn vẫn
CHƯA ĐƯỢC XÁC MINH **trong trạng thái sau khi hợp nhất.**
Mọi nguồn Markdown tiếng Anh đã thay đổi đều cần được dịch lại sau khi xem xét. Mỗi

PR của mô-đun và hành trình dành cho người mới bắt đầu liệt kê chính xác các đường dẫn nguồn; bản cuối bị giới hạn
cung cấp danh sách hợp nhất cho các PR di chuyển. Lần
làm mới này cũng thay đổi `retranslation-paths.json` và
Không chỉnh sửa thủ công các bản dịch được tạo tự động. Tại `README.md`, `changelog.md` bản sửa đổi `REMEDIATION_REPORT.md`.
, không có bản sửa đổi nào `main` tác động đến `5fea3b7`kể từ ngày 2 tháng 12 năm 2026, vì vậy các bản dịch bị tụt hậu so với
những thay đổi tiếng Anh đã hợp nhất. Chỉ `translations/` được theo dõi trong
; quy trình dịch tham chiếu đến `samples-ci.yml` không có trong bản checkout này. Người bảo trì phải xác nhận quy trình Co-op Translator đang được duy trì thay vì cho rằng việc tạo lại bản dịch đã diễn ra.
`.github/workflows/`Các việc còn lại cần người bảo trì được cấp quyền hoặc môi trường được phê duyệt: `AGENTS.md` Giờ đây các PR đã được hợp nhất, hãy chạy lại toàn bộ các lần xuất cảnh báo có phân trang và quét tư vấn bảo mật mới bằng công cụ gốc, rồi so sánh kết quả với ảnh chụp lịch sử ở trên.
Đừng xem các bản vá đã hợp nhất là những cảnh báo đã đóng. Đối chiếu ba
bản ghi cũ so với dữ liệu ban đầu trước khi loại bỏ bất kỳ cảnh báo nào.

Xác nhận tính năng quét bí mật, bảo vệ khi đẩy mã, các thiết lập cập nhật bảo mật và

1. phạm vi bao phủ CodeQL thực tế. Tuân theo MSRC khi báo cáo thông tin nhạy cảm.
   Hoàn tất các bước kiểm tra trực tiếp về nhà phát hành
   PKCE
   CIMD, cơ sở dữ liệu
2. RLS, mô hình, đám mây
   proxy, giao diện người dùng và
3. triển khai bằng tài nguyên và thông tin xác thực được phê duyệt. Đừng xem các bản mô phỏng/hoặc cấu hình kiểm thử loopback là những tích hợp đó./Kiểm tra các giới hạn của SDK phía thượng nguồn và bằng chứng quét bị chặn, đồng thời xác minh/toàn bộ bộ kiểm thử tuân thủ trước khi khẳng định đã tuân thủ đầy đủ./Tạo lại bản dịch theo quy trình đang được duy trì và xác nhận quy trình đã
   chạy, vì các thay đổi tiếng Anh đã hợp nhất vẫn chưa được phản ánh trong bản dịch.
   Tóm lại
4. các thay đổi về di chuyển và hành trình dành cho người mới bắt đầu đã được hợp nhất vào
   . Tại
5. , quá trình xác thực Sample trên máy chủ lưu trữ có
   29/29 tác vụ

**và:** sáu trong sáu lượt phân tích CodeQL
`main`đều chạy thành công; các ví dụ giảng dạy chính chủ hiện có những phương án thay thế ngoại tuyến hoạt động tốt, và các thiếu sót còn lại đã được ghi nhận. Trạng thái thẻ Security hiện tại chưa được truy vấn lại cho báo cáo này: `5fea3b7`182 cảnh báo đang mở (trong ảnh chụp lịch sử có trước các lần hợp nhất và không phải là số liệu hiện tại.) Chưa xác lập được chứng nhận hoàn chỉnh về triển khai, công cụ quét và giao thức
(đầy đủ.) Các PR của mô-đun và hành trình dành cho người mới bắt đầu
bản cuối
lần làm mới này cũng thay đổi
Không chỉnh sửa thủ công các bản dịch được tạo tự động. Tại
bản sửa đổi **không được xác lập**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->