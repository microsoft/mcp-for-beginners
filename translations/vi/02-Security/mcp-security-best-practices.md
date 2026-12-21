# Các biện pháp bảo mật tốt nhất cho MCP

Bài học này hướng đến [Đặc tả MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Cấp độ:** Tài liệu tham khảo từ trung cấp đến nâng cao. **Thời gian ước tính:** 30 phút,
không bao gồm thời gian thiết lập.

**Điều kiện tiên quyết:** Hoàn thành [bài học bảo mật](./README.md) trước tiên. Một
**JWT** là định dạng mã thông báo chứa các claim; đối tượng nhận của nó xác định
dịch vụ dự kiến và phạm vi của nó xác định các thao tác được phép. Các
[thuật ngữ nâng cao](./README.md#terms-for-the-advanced-references) giải thích MRTR,
PKCE và đăng ký ứng dụng khách.

## Mục tiêu học tập

Sau khi đọc tài liệu tham khảo này, bạn sẽ có thể:

- Phân biệt việc xác thực mã thông báo, quyền sở hữu trạng thái và kiểm tra nội dung công cụ.
- Chọn những phần trong danh sách kiểm tra bảo mật áp dụng cho việc đánh giá máy chủ.

## Chọn lộ trình đánh giá

Bắt đầu với bảo mật mã thông báo, handle trạng thái, các mối đe dọa đặc thù AI và quyền
(các mục 1–4). Các mục 5–12 đề cập đến các
biện pháp vận hành và doanh nghiệp tùy chọn. Với mỗi biện pháp kiểm soát, hãy xác định thành phần thực thi và
bằng chứng cần kiểm tra; chỉ riêng danh sách kiểm tra không thể bảo mật máy chủ.

**Kiểm tra:** Nếu bên gọi đưa ra một mã thông báo hợp lệ dành cho máy chủ khác, máy chủ này có nên
chấp nhận không? Không. Mã thông báo phải được cấp cho máy chủ này và đáp ứng các yêu cầu
ủy quyền, bao gồm mọi phạm vi bắt buộc.

> **Quan trọng:** Tài liệu này phản ánh
> [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> và tài liệu chính thức
> [Các biện pháp bảo mật tốt nhất cho MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Hãy tuân theo [đặc tả ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [danh sách kiểm tra mô hình yêu cầu hiện hành](./README.md#secure-the-current-request-model).
Dùng [mẫu ủy quyền có thể chạy](./samples/cimd-dcr-auth/README.md) để
thực hành xác thực JWT theo từng yêu cầu và phạm vi dành riêng cho từng thao tác.

## Ranh giới giao thức hiện hành

MCP `2026-07-28` là phi trạng thái: không có `initialize`header phiên giao thức hoặc
luồng GET độc lập. Khám phá các khả năng bằng `server/discover` và gửi
các trường dành riêng `_meta` trong mọi yêu cầu. Trên HTTP, sao chép phiên bản,
phương thức và thao tác có tên vào `MCP-Protocol-Version`, `Mcp-Method`, và
`Mcp-Name`. Xác thực `Host` và một giá trị `Origin`.

Kết quả chứa `resultType`; giữ kín các gợi ý bộ nhớ đệm phụ thuộc vào bên gọi và
ủy quyền lại cho các lần đọc từ bộ nhớ đệm. Đầu vào bổ sung sử dụng MRTR, không phải các yêu cầu độc lập do
máy chủ khởi tạo. Ràng buộc `requestState` được bảo vệ toàn vẹn với
bên gọi, thao tác ban đầu và thời hạn hết hạn; ủy quyền lại cho các lần thử lại và thực thi giới hạn
chỉ sử dụng một lần khi cần.

## 🏔️ Đào tạo bảo mật thực hành

Để có kinh nghiệm triển khai thực tế, chúng tôi đề xuất **[Hội thảo MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — hành trình có hướng dẫn toàn diện về bảo mật máy chủ MCP trên Azure. Hội thảo đề cập đến toàn bộ 10 rủi ro MCP hàng đầu của OWASP thông qua phương pháp "dễ bị tấn công → khai thác → khắc phục → xác thực".

Tất cả biện pháp trong tài liệu này phù hợp với **[Hướng dẫn bảo mật OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** để được hướng dẫn triển khai dành riêng cho Azure.

## Các biện pháp bảo mật thiết yếu cho việc triển khai MCP

Model Context Protocol tạo ra những thách thức bảo mật riêng, vượt
ra ngoài phạm vi bảo mật phần mềm truyền thống. Các biện pháp này giải quyết những
yêu cầu nền tảng và mối đe dọa đặc thù của MCP, bao gồm prompt injection, đầu độc
công cụ, chiếm quyền handle trạng thái, vấn đề deputy nhầm lẫn và các lỗ hổng
chuyển tiếp mã thông báo.

### **Yêu cầu bảo mật BẮT BUỘC** 

**Các yêu cầu quan trọng từ Đặc tả MCP:**

> **KHÔNG ĐƯỢC**: máy chủ MCP **ĐƯỢC** chấp nhận bất kỳ mã thông báo nào không được cấp rõ ràng cho máy chủ MCP
> 
> **PHẢI**: các máy chủ MCP triển khai ủy quyền **PHẢI** xác minh TẤT CẢ yêu cầu gửi đến
>  
> **KHÔNG ĐƯỢC**: máy chủ MCP **ĐƯỢC** coi việc nắm giữ handle trạng thái là xác thực
>
> **PHẢI**: máy chủ proxy MCP sử dụng ID ứng dụng khách bên thứ ba cố định **PHẢI**
> xin chấp thuận cho từng ứng dụng khách MCP trước khi chuyển tiếp ủy quyền

---

## 1. **Bảo mật mã thông báo và xác thực**

**Biện pháp kiểm soát xác thực và ủy quyền:**
   - **Rà soát ủy quyền nghiêm ngặt**: Kiểm tra toàn diện logic ủy quyền của máy chủ MCP để đảm bảo chỉ người dùng và ứng dụng khách dự kiến mới có thể truy cập tài nguyên
   - **Tích hợp nhà cung cấp danh tính bên ngoài**: Sử dụng các nhà cung cấp danh tính uy tín như Microsoft Entra ID thay vì tự xây dựng cơ chế xác thực
   - **Xác thực đối tượng nhận của mã thông báo**: Luôn xác thực rằng mã thông báo được cấp rõ ràng cho máy chủ MCP của bạn — không bao giờ chấp nhận mã thông báo từ hệ thống trung gian
   - **Vòng đời mã thông báo phù hợp**: Triển khai luân chuyển mã thông báo an toàn, chính sách hết hạn và ngăn chặn phát lại mã thông báo
   - **Khám phá tài nguyên**: Công bố siêu dữ liệu RFC 9728 và một `resource_metadata`
     thử thách; bao gồm RFC 8707 `resource` trong các yêu cầu ủy quyền và mã thông báo
   - **Ràng buộc nhà phát hành**: Lưu đăng ký và mã thông báo theo khóa nhà phát hành và
     đăng ký lại với máy chủ ủy quyền mới được chọn

**Lưu trữ mã thông báo an toàn:**
   - Dùng Azure Key Vault hoặc kho lưu trữ thông tin xác thực an toàn tương tự cho mọi bí mật
   - Mã hóa mã thông báo cả khi lưu trữ lẫn khi truyền
   - Thường xuyên luân chuyển thông tin xác thực và giám sát truy cập trái phép

## 2. **Bảo mật handle trạng thái và tầng truyền tải**

**Thực hành bảo mật trạng thái ứng dụng:**

- **Handle trạng thái không thể suy đoán**: Dùng handle an toàn, không mang tính xác định cho
   trạng thái ứng dụng tồn tại qua nhiều yêu cầu
- **Ràng buộc theo người dùng**: Ràng buộc handle ở phía máy chủ với
   chủ thể đã xác thực và từ chối việc tái sử dụng giữa những người dùng khác nhau
- **Quản lý vòng đời**: Làm hết hạn và thu hồi handle để giới hạn khoảng thời gian
   dễ bị tấn công
- **Ủy quyền theo từng yêu cầu**: Không bao giờ coi handle trạng thái là xác thực;
   ủy quyền cho mọi yêu cầu có chứa handle đó

**Bảo mật tầng truyền tải:**

- Yêu cầu HTTPS cho các phương thức truyền tải HTTP từ xa trong môi trường thực tế
- Dùng cách ly tiến trình và thông tin xác thực từ môi trường cho máy chủ stdio cục bộ
- Cấu hình TLS hiện đại với việc luân chuyển và xác thực chứng chỉ phù hợp

## 3. **Bảo vệ trước các mối đe dọa đặc thù AI** 🤖

**Phòng chống prompt injection:**
   - **Microsoft Prompt Shields**: Triển khai AI Prompt Shields để phát hiện nâng cao và lọc các chỉ dẫn độc hại
   - **Xác thực đầu vào**: Xác thực đối số và thực thi ủy quyền; chỉ xác thực đầu vào không thể ngăn chặn mọi cuộc tấn công prompt injection hoặc deputy nhầm lẫn
   - **Ranh giới nội dung**: Coi đầu ra công cụ, văn bản tài nguyên và siêu dữ liệu là
     dữ liệu không đáng tin cậy. Dấu phân cách và bộ phân loại không phải là biện pháp kiểm soát ủy quyền

**Ngăn chặn đầu độc công cụ:**
   - **Xác thực siêu dữ liệu công cụ**: Triển khai kiểm tra tính toàn vẹn cho định nghĩa công cụ và giám sát các thay đổi bất ngờ
   - **Giám sát công cụ động**: Giám sát hành vi khi chạy và thiết lập cảnh báo cho các mẫu thực thi bất thường
   - **Quy trình phê duyệt**: Yêu cầu người dùng chấp thuận rõ ràng đối với các thay đổi công cụ và khả năng

## 4. **Kiểm soát truy cập và quyền**

**Nguyên tắc đặc quyền tối thiểu:**
   - Chỉ cấp cho máy chủ MCP những quyền tối thiểu cần thiết để cung cấp chức năng dự kiến
   - Triển khai kiểm soát truy cập dựa trên vai trò (RBAC) với quyền hạn chi tiết
   - Thường xuyên rà soát quyền và liên tục giám sát việc leo thang đặc quyền

**Kiểm soát quyền khi chạy:**
   - Áp dụng giới hạn tài nguyên để ngăn chặn các cuộc tấn công làm cạn kiệt tài nguyên
   - Dùng cách ly container cho môi trường thực thi công cụ  
   - Giới hạn quyền truy cập hệ thống tệp sau khi chuẩn hóa đường dẫn và phân giải liên kết tượng trưng;
     đối số đường dẫn tường minh và URI tài nguyên không cấp quyền truy cập
   - Triển khai quyền truy cập đúng thời điểm cho các chức năng quản trị

## 5. **An toàn nội dung và giám sát**

**Triển khai an toàn nội dung:**
   - **Tích hợp Azure Content Safety**: Dùng Azure Content Safety để phát hiện nội dung có hại, các nỗ lực vượt rào và vi phạm chính sách
   - **Phân tích hành vi**: Triển khai giám sát hành vi khi chạy để phát hiện bất thường trong quá trình thực thi máy chủ MCP và công cụ
   - **Ghi nhật ký toàn diện**: Ghi nhật ký mọi lần thử xác thực, lần gọi công cụ và sự kiện bảo mật vào kho lưu trữ an toàn, chống giả mạo

**Giám sát liên tục:**
   - Cảnh báo theo thời gian thực về các mẫu đáng ngờ và nỗ lực truy cập trái phép  
   - Tích hợp với hệ thống SIEM để quản lý tập trung các sự kiện bảo mật
   - Thường xuyên kiểm toán bảo mật và kiểm thử xâm nhập các triển khai MCP

## 6. **Bảo mật chuỗi cung ứng**

**Xác minh thành phần:**
   - **Quét phần phụ thuộc**: Dùng công cụ tự động quét lỗ hổng cho mọi phần phụ thuộc phần mềm và thành phần AI
   - **Xác thực nguồn gốc**: Xác minh nguồn gốc, giấy phép và tính toàn vẹn của mô hình, nguồn dữ liệu và dịch vụ bên ngoài
   - **Gói đã ký**: Dùng các gói được ký bằng mật mã và xác minh chữ ký trước khi triển khai

**Quy trình phát triển an toàn:**
   - **GitHub Advanced Security**: Triển khai quét bí mật, phân tích phần phụ thuộc và phân tích tĩnh CodeQL
   - **CI/Bảo mật CD**: Tích hợp xác thực bảo mật xuyên suốt các quy trình triển khai tự động
   - **Tính toàn vẹn của cấu phần**: Triển khai xác minh mật mã cho các cấu phần và cấu hình đã triển khai

## 7. **Bảo mật OAuth và ngăn chặn deputy nhầm lẫn**

**Triển khai OAuth 2.1:**

- **PKCE**: Dùng luồng mã ủy quyền với **S256**
- **Đăng ký ứng dụng khách**: Ưu tiên Client ID Metadata Documents hoặc
  đăng ký trước; chỉ dùng Dynamic Client Registration đã lỗi thời như một phương án
  dự phòng tương thích
- **Sự chấp thuận rõ ràng**: Proxy MCP dùng ID ứng dụng khách bên thứ ba cố định phải
  xin chấp thuận cho từng ứng dụng khách MCP trước khi chuyển tiếp ủy quyền
- **Xác thực URI chuyển hướng**: Yêu cầu kiểm tra URI chuyển hướng và ID ứng dụng khách chính xác
- **Nhà phát hành trong phản hồi**: So sánh giá trị RFC 9207 `iss` nếu có với
  nhà phát hành đã xác thực và ghi nhận trước khi chuyển hướng, kể cả khi không được quảng bá.
  Từ chối nếu thiếu `iss` khi khả năng hỗ trợ đã được quảng bá, trước khi trao đổi mã
- **CIMD và SSRF trong quá trình khám phá**: Xác thực danh tính siêu dữ liệu và URI chuyển hướng.
  Hạn chế lưu lượng ra ngoài, IP đã phân giải, chuyển hướng, thay đổi DNS, kích thước phản hồi và
  thời gian chờ; đừng cho rằng URL HTTPS an toàn để truy xuất

### Ghi chú về nội dung cũ

[Roots, Sampling, Logging và DCR đã lỗi thời](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
nhưng chưa bị loại khỏi phiên bản này. Ưu tiên đối số đường dẫn tường minh cùng cơ chế giới hạn,
API trực tiếp của nhà cung cấp, stderr,/OpenTelemetry và CIMD hoặc đăng ký trước.
Nếu vẫn giữ ghi nhật ký giao thức, hãy đặt `io.modelcontextprotocol/logLevel` trong
mỗi yêu cầu tại `_meta`; không dùng thiết lập mức ghi nhật ký cố định.

**Bảo mật proxy:**

- Ngăn chặn việc vượt qua ủy quyền bằng cách khai thác ID ứng dụng khách cố định
- Triển khai quy trình chấp thuận phù hợp cho quyền truy cập API của bên thứ ba
- Giám sát hành vi đánh cắp mã ủy quyền và truy cập API trái phép

## 8. **Ứng phó sự cố và khôi phục**

**Khả năng ứng phó nhanh:**
   - **Ứng phó tự động**: Triển khai hệ thống tự động luân chuyển thông tin xác thực và ngăn chặn mối đe dọa
   - **Quy trình hoàn tác**: Có khả năng nhanh chóng khôi phục về cấu hình và thành phần tốt đã biết
   - **Khả năng điều tra pháp chứng**: Nhật ký kiểm tra và ghi nhật ký chi tiết để điều tra sự cố

**Trao đổi thông tin và phối hợp:**
   - Quy trình chuyển cấp rõ ràng cho các sự cố bảo mật
   - Tích hợp với các nhóm ứng phó sự cố của tổ chức
   - Thường xuyên diễn tập sự cố bảo mật và thực hành tình huống giả định

## 9. **Tuân thủ và quản trị**

**Tuân thủ quy định:**
   - Đảm bảo các triển khai MCP đáp ứng những yêu cầu đặc thù của ngành (GDPR, HIPAA, SOC 2)
   - Triển khai phân loại dữ liệu và kiểm soát quyền riêng tư cho hoạt động xử lý dữ liệu AI
   - Duy trì tài liệu toàn diện phục vụ kiểm toán tuân thủ

**Quản lý thay đổi:**
   - Quy trình rà soát bảo mật chính thức cho mọi sửa đổi hệ thống MCP
   - Kiểm soát phiên bản và quy trình phê duyệt cho các thay đổi cấu hình
   - Thường xuyên đánh giá tuân thủ và phân tích khoảng cách

## 10. **Biện pháp kiểm soát bảo mật nâng cao**

**Kiến trúc Zero Trust:**
   - **Không bao giờ tin tưởng, luôn xác minh**: Liên tục xác minh người dùng, thiết bị và kết nối
   - **Phân đoạn vi mô**: Kiểm soát mạng chi tiết, cô lập từng thành phần MCP
   - **Truy cập có điều kiện**: Kiểm soát truy cập dựa trên rủi ro, thích ứng với ngữ cảnh và hành vi hiện tại

**Bảo vệ ứng dụng khi chạy:**
   - **Tự bảo vệ ứng dụng khi chạy (RASP)**: Triển khai các kỹ thuật RASP để phát hiện mối đe dọa theo thời gian thực
   - **Giám sát hiệu năng ứng dụng**: Giám sát các bất thường về hiệu năng có thể cho thấy đang bị tấn công
   - **Chính sách bảo mật động**: Triển khai chính sách bảo mật thích ứng với bối cảnh mối đe dọa hiện tại

## 11. **Tích hợp hệ sinh thái bảo mật Microsoft**

**Bảo mật Microsoft toàn diện:**
   - **Microsoft Defender for Cloud**: Quản lý trạng thái bảo mật đám mây cho các khối lượng công việc MCP
   - **Azure Sentinel**: Các khả năng SIEM và SOAR gốc đám mây để phát hiện mối đe dọa nâng cao
   - **Microsoft Purview**: Quản trị dữ liệu và tuân thủ cho quy trình AI và nguồn dữ liệu

**Quản lý danh tính và quyền truy cập:**
   - **Microsoft Entra ID**: Quản lý danh tính doanh nghiệp với các chính sách truy cập có điều kiện
   - **Quản lý danh tính đặc quyền (PIM)**: Quy trình truy cập đúng thời điểm và phê duyệt cho các chức năng quản trị
   - **Bảo vệ danh tính**: Truy cập có điều kiện dựa trên rủi ro và ứng phó mối đe dọa tự động

## 12. **Không ngừng cải tiến bảo mật**

**Luôn cập nhật:**
   - **Theo dõi đặc tả**: Thường xuyên xem xét các bản cập nhật đặc tả MCP và thay đổi trong hướng dẫn bảo mật
   - **Thông tin tình báo về mối đe dọa**: Tích hợp nguồn cấp dữ liệu về mối đe dọa đặc thù AI và các dấu hiệu xâm phạm
   - **Tham gia cộng đồng bảo mật**: Chủ động tham gia cộng đồng bảo mật MCP và các chương trình công bố lỗ hổng

**Bảo mật thích ứng:**
   - **Bảo mật học máy**: Dùng tính năng phát hiện bất thường dựa trên ML để nhận diện các mẫu tấn công mới
   - **Phân tích bảo mật dự đoán**: Triển khai mô hình dự đoán để chủ động nhận diện mối đe dọa
   - **Tự động hóa bảo mật**: Tự động cập nhật chính sách bảo mật dựa trên thông tin tình báo về mối đe dọa và các thay đổi trong đặc tả

---

## **Tài nguyên bảo mật quan trọng**

### **Tài liệu MCP chính thức**
- [Đặc tả MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Các phương pháp hay nhất về bảo mật MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Đặc tả ủy quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Tài nguyên bảo mật MCP của OWASP**
- [Hướng dẫn bảo mật MCP trên Azure của OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 toàn diện kèm hướng dẫn triển khai trên Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Các rủi ro bảo mật MCP chính thức
- [Hội thảo Thượng đỉnh Bảo mật MCP (Sherpa) (Sherpa)](https://azure-samples.github.io/sherpa/) - Đào tạo thực hành về bảo mật MCP trên Azure

### **Giải pháp bảo mật của Microsoft**
- [Prompt Shields của Microsoft](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Bảo mật Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Tiêu chuẩn bảo mật**
- [Các phương pháp hay nhất về bảo mật OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 dành cho Mô hình Ngôn ngữ Lớn](https://genai.owasp.org/)
- [Khung Quản lý Rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Hướng dẫn triển khai**
- [Cổng xác thực MCP của Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID với máy chủ MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Thông báo bảo mật:** Các thực tiễn bảo mật MCP thay đổi nhanh chóng. Luôn xác minh
> dựa trên phiên bản hiện hành của [đặc tả MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> và [tài liệu bảo mật chính thức](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> trước khi triển khai.

## Điểm chính

Việc xác thực mã thông báo, quyết định quyền truy cập, kiểm tra quyền sở hữu trạng thái và kiểm tra nội dung
bảo vệ các ranh giới khác nhau. Không yếu tố nào thay thế được các yếu tố khác.

## Tiếp theo là gì

- Trước đó: [Tham chiếu nhanh về bảo mật](./mcp-best-practices.md)
- Tùy chọn tiếp theo: [Các biện pháp kiểm soát bảo mật MCP](./mcp-security-controls.md)
- Quay lại: [Tổng quan về mô-đun bảo mật](./README.md)
- Tiếp tục hành trình cốt lõi: [Xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->