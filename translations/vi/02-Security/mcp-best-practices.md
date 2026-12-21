# Tài liệu tham khảo nhanh về bảo mật MCP

Bài học này hướng đến [Đặc tả MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Trình độ:** Tài liệu tham khảo trung cấp. **Thời gian ước tính:** 30 phút, không bao gồm
việc thiết lập.

**Điều kiện tiên quyết:** Hãy hoàn thành bài học [bảo mật](./README.md) trước. Một
mã thông báo có **đối tượng người nhận** xác định dịch vụ mà mã thông báo dành cho; còn **phạm vi**
nêu một thao tác được phép. Xem [thuật ngữ nâng cao](./README.md#terms-for-the-advanced-references)
về OAuth và thuật ngữ yêu cầu.

## Mục tiêu học tập

Sau khi đọc tài liệu tham khảo này, bạn sẽ có thể:

- Xác định các bước kiểm tra xác thực, phân quyền và xử lý đầu vào cho một công cụ.
- Giải thích vì sao state handle hoặc bộ lọc nội dung không cấp quyền.

## Cách sử dụng tài liệu tham khảo này

Trong lần rà soát đầu tiên, hãy tập trung vào các biện pháp kiểm soát bắt buộc, việc xác thực đầu vào,
xác thực danh tính và trạng thái ứng dụng. Các phần còn lại là những ý tưởng tùy chọn
dành cho các triển khai phức tạp hơn, không phải danh sách sản phẩm bạn bắt buộc phải cài đặt.
Ví dụ, nếu một công cụ đọc tệp, hãy kiểm tra rằng bên gọi được phép đọc tệp đó
và đường dẫn sau khi phân giải vẫn nằm trong thư mục được phép của nó.

**Kiểm tra:** Một mã xử lý tệp khó đoán có đủ để cấp quyền đọc không?
Không. Hãy xác minh người gọi và quyền truy cập của họ vào chính tệp đó trong mỗi yêu cầu.
Hãy dùng [tài liệu tham khảo về các biện pháp kiểm soát](./mcp-security-controls.md) để xem xét chuyên sâu hơn.

Hướng dẫn toàn diện này trình bày các thực tiễn bảo mật thiết yếu cho
việc triển khai hệ thống Model Context Protocol (MCP) dựa trên
**Đặc Tả MCP 2026-07-28** và các tiêu chuẩn ngành hiện hành. Những
thực tiễn này giải quyết cả các mối quan ngại bảo mật truyền thống và các mối đe dọa 
đặc thù AI duy nhất cho các triển khai MCP.

Hãy sử dụng [MCP `2026-07-28` đặc tả](https://modelcontextprotocol.io/specification/2026-07-28/),
[các yêu cầu về ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
và [hướng dẫn bảo mật chính thức](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
làm nguồn tham chiếu cho các yêu cầu của giao thức.

## Mô hình yêu cầu hiện tại

Gửi phiên bản giao thức được dành riêng, danh tính máy khách và các khả năng trong
`_meta` trên mọi yêu cầu. HTTP cũng yêu cầu `MCP-Protocol-Version`,
`Mcp-Method`, và `Mcp-Name` cho các thao tác được đặt tên. Sử dụng `server/discover`;
không có bắt tay hay phiên giao thức. Xác thực Host và Origin trước khi
điều phối. Sử dụng `resultType` và các gợi ý bộ nhớ đệm riêng tư cho dữ liệu phụ thuộc vào người gọi.

Dùng MRTR cho đầu vào bổ sung, cấp quyền lại mỗi lần thử lại và liên kết nội dung được bảo vệ
`requestState` với chủ thể, thao tác và thời hạn hết hiệu lực. Coi đầu ra của công cụ và
văn bản tài nguyên là dữ liệu không đáng tin cậy. Dùng các đối số tường minh và đặt ràng buộc theo chủ thể cho
tay cầm, không phải một kết nối, để quản lý trạng thái ứng dụng. Xem
[danh sách kiểm tra đầy đủ về mô hình yêu cầu](./README.md#secure-the-current-request-model)
và [mẫu ủy quyền](./samples/cimd-dcr-auth/README.md).

## Yêu Cầu Bảo Mật Quan Trọng

### Các Kiểm Soát Bảo Mật Bắt Buộc (Yêu Cầu MUST)

1. **Xác thực mã thông báo**: các máy chủ MCP **KHÔNG ĐƯỢC** chấp nhận bất kỳ mã thông báo nào không được cấp rõ ràng cho chính máy chủ MCP
2. **Xác minh ủy quyền**: các máy chủ MCP triển khai chức năng ủy quyền **PHẢI** xác minh TẤT CẢ các yêu cầu gửi đến
3. **Sự đồng ý của người dùng**: Các máy chủ proxy MCP sử dụng ID ứng dụng khách bên thứ ba tĩnh **PHẢI** nhận được sự đồng ý rõ ràng cho từng ứng dụng khách MCP trước khi chuyển tiếp luồng ủy quyền
4. **Bảo mật mã xử lý trạng thái**: các máy chủ MCP **KHÔNG ĐƯỢC** xem việc nắm giữ một
	mã xử lý trạng thái ứng dụng là bằng chứng xác thực và **PHẢI** ủy quyền cho mọi
	yêu cầu sử dụng mã đó

## Thực Tiễn Bảo Mật Cốt Lõi

### 1. Xác Thực & Làm Sạch Đầu Vào
- **Xác thực đầu vào**: Xác thực các đối số của công cụ theo lược đồ và quy tắc nghiệp vụ. Coi nội dung được truy xuất là không đáng tin cậy; chỉ xác thực thôi không thể ngăn chặn mọi cuộc tấn công chèn prompt.
- **Thực thi lược đồ tham số**: Triển khai xác thực lược đồ JSON nghiêm ngặt cho tất cả tham số công cụ và đầu vào API
- **Lọc nội dung**: Sử dụng các công cụ phát hiện như Microsoft Prompt Shields và Azure Content Safety khi phù hợp; kết quả đạt yêu cầu không đảm bảo nội dung an toàn
- **Làm sạch đầu ra**: Xác thực và làm sạch tất cả đầu ra của mô hình trước khi trình bày cho người dùng hoặc chuyển đến các hệ thống khác

### 2. Xuất Sắc trong Xác Thực & Ủy Quyền  
- **Nhà cung cấp danh tính bên ngoài**: Ủy quyền xác thực cho các nhà cung cấp danh tính đã được xác lập (Microsoft Entra ID, các nhà cung cấp OAuth 2.1) thay vì tự triển khai cơ chế xác thực
- **Đăng ký ứng dụng khách**: Ưu tiên Tài liệu siêu dữ liệu ID ứng dụng khách hoặc đăng ký trước; chỉ sử dụng Đăng ký ứng dụng khách động đã lỗi thời để đảm bảo khả năng tương thích
- **Khám phá OAuth**: Công bố siêu dữ liệu tài nguyên RFC 9728 và một
  `resource_metadata` thử thách. Đưa RFC 8707 `resource` vào cả
  yêu cầu ủy quyền và yêu cầu cấp mã thông báo
- **PKCE và xác thực phản hồi**: Sử dụng S256. Xác thực giá trị RFC 9207 nếu có `iss`
  bằng cách so khớp chính xác trước khi trao đổi mã thông báo, ngay cả khi không có thông báo quảng bá;
  từ chối trường hợp thiếu `iss` khi đã quảng bá rằng tính năng này được hỗ trợ
- **Thông tin xác thực gắn với issuer**: Gắn các lượt đăng ký và mã thông báo với issuer;
  đăng ký lại khi chuyển sang máy chủ ủy quyền khác
- **Tải siêu dữ liệu**: Áp dụng các biện pháp kiểm soát danh tính CIMD/xác thực chuyển hướng và SSRF
  đối với địa chỉ đã phân giải, chuyển hướng, thay đổi DNS, kích thước và thời gian chờ
- **Quyền hạn chi tiết**: Triển khai quyền hạn chi tiết cho từng công cụ theo nguyên tắc đặc quyền tối thiểu
- **Quản lý vòng đời mã thông báo**: Sử dụng mã thông báo truy cập có thời hạn ngắn, luân chuyển an toàn và xác thực đối tượng nhận phù hợp
- **Xác thực đa yếu tố**: Yêu cầu MFA đối với quyền truy cập quản trị của con người; sử dụng thông tin xác thực không tương tác phù hợp cho khối lượng công việc dịch vụ

### 3. Giao Thức Truyền Thông An Toàn
- **Bảo Mật Lớp Vận Chuyển**: Sử dụng HTTPS với xác thực chứng chỉ đúng cách
	cho truyền thông HTTP MCP từ xa; sử dụng cô lập quy trình và
	đăng nhập môi trường cho các máy chủ stdio cục bộ
- **Mã Hóa Đầu Cuối**: Triển khai các lớp mã hóa bổ sung cho dữ liệu cực kỳ nhạy cảm khi truyền và lưu trữ
- **Quản Lý Chứng Chỉ**: Duy trì quản lý vòng đời chứng chỉ đúng cách với các quy trình tự động gia hạn
- **Thực Thi Phiên Bản Giao Thức**: Sử dụng phiên bản MCP `2026-07-28`, bao gồm siêu dữ liệu phiên bản bắt buộc trên mỗi yêu cầu và từ chối các phiên bản không hỗ trợ

### 4. Giới Hạn Tốc Độ và Bảo Vệ Tài Nguyên Nâng Cao
- **Giới Hạn Tốc Độ Đa Lớp**: Triển khai giới hạn tốc độ theo người dùng, thông tin đăng nhập,
  hoạt động, công cụ, và tài nguyên để ngăn chặn lạm dụng
- **Giới Hạn Tốc Độ Thích Ứng**: Sử dụng giới hạn tốc độ dựa trên máy học thích ứng theo mẫu sử dụng và chỉ báo mối đe dọa
- **Quản Lý Hạn Ngạch Tài Nguyên**: Đặt giới hạn phù hợp cho tài nguyên tính toán, sử dụng bộ nhớ, và thời gian thực thi
- **Bảo Vệ DDoS**: Triển khai hệ thống bảo vệ DDoS toàn diện và phân tích lưu lượng

### 5. Ghi Log và Giám Sát Toàn Diện
- **Ghi Log Kiểm Tra Có Cấu Trúc**: Triển khai các bản ghi chi tiết, có thể tìm kiếm cho tất cả các hoạt động MCP, thực thi công cụ, và sự kiện bảo mật

- **Giám sát An ninh Thời gian Thực**: Triển khai hệ thống SIEM với khả năng phát hiện bất thường dựa trên AI cho các workload MCP
- **Ghi nhật ký tuân thủ Quyền riêng tư**: Ghi lại các sự kiện an ninh đồng thời tuân thủ các yêu cầu và quy định về bảo mật dữ liệu
- **Tích hợp Phản ứng Sự cố**: Kết nối hệ thống ghi nhật ký với các quy trình phản ứng sự cố tự động

### 6. Thực tiễn Lưu trữ An toàn Nâng cao
- **Mô-đun Bảo mật Phần cứng**: Sử dụng lưu trữ khóa được hỗ trợ bởi HSM (Azure Key Vault, AWS CloudHSM) cho các hoạt động mật mã quan trọng
- **Quản lý Khóa Mã hóa**: Triển khai xoay vòng khóa đúng cách, phân tách và kiểm soát truy cập cho các khóa mã hóa
- **Quản lý Bí mật**: Lưu trữ tất cả các khóa API, token và thông tin xác thực trong các hệ thống quản lý bí mật chuyên dụng
- **Phân loại Dữ liệu**: Phân loại dữ liệu dựa trên mức độ nhạy cảm và áp dụng các biện pháp bảo vệ phù hợp

### 7. Quản lý Token Nâng cao
- **Ngăn ngừa Chuyển tiếp Token**: Rõ ràng cấm các mẫu chuyển tiếp token vượt qua các kiểm soát an ninh
- **Xác thực Đối tượng Token**: Luôn xác minh các yêu cầu đối tượng token khớp với danh tính MCP server dự kiến
- **Ủy quyền dựa trên Claims**: Triển khai ủy quyền chi tiết dựa trên các claim token và thuộc tính người dùng
- **Ràng buộc Token**: Xác thực rằng token nhắm tới tài nguyên MCP dự kiến và
	ràng buộc các handle trạng thái ứng dụng phía máy chủ với chủ thể đã xác thực

### 8. Trạng thái Ứng dụng An toàn

- **Handle Trạng thái Mật mã**: Tạo các handle mờ đục, không xác định trước
	cho trạng thái trải dài qua các yêu cầu
- **Ràng buộc theo Người dùng**: Ràng buộc mỗi handle phía máy chủ với chủ thể đã xác thực; không tin vào bất kỳ ID người dùng nào do client cung cấp
										
- **Kiểm soát Vòng đời**: Hết hạn và thu hồi các handle, và định nghĩa cách các caller phục hồi từ trạng thái lỗi thời
											
- **Ủy quyền theo Yêu cầu**: Kiểm tra lại ủy quyền mỗi khi handle được trình bày; handle là một tên gọi, không phải chứng chỉ

### 9. Kiểm soát An ninh Đặc thù cho AI
- **Phòng chống Tiêm chủng Prompt**: Triển khai Microsoft Prompt Shields với spotlighting, dấu phân cách và kỹ thuật đánh dấu dữ liệu
- **Ngăn ngừa Độc Tố Công cụ**: Xác minh metadata công cụ, giám sát các thay đổi động, và kiểm tra tính toàn vẹn của công cụ
- **Xác thực Đầu ra Mô hình**: Quét đầu ra mô hình để phát hiện rò rỉ dữ liệu tiềm ẩn, nội dung độc hại hoặc vi phạm chính sách an ninh
- **Bảo vệ Cửa sổ Ngữ cảnh**: Triển khai các kiểm soát để ngăn ngừa đầu độc cửa sổ ngữ cảnh và các tấn công thao túng

### 10. An ninh Thực thi Công cụ
- **Cách ly thực thi**: Chạy các lần thực thi công cụ trong môi trường biệt lập bằng container, có giới hạn tài nguyên
- **Cách ly hệ thống tệp**: Chuẩn hóa đường dẫn và phân giải liên kết tượng trưng trước khi áp dụng
  thư mục được phép; tham số đường dẫn hoặc URI tài nguyên không phải là sự cho phép
- **Tách biệt đặc quyền**: Thực thi công cụ với các đặc quyền tối thiểu cần thiết và tài khoản dịch vụ riêng biệt
- **Cách ly mạng**: Triển khai phân đoạn mạng cho các môi trường thực thi công cụ
- **Giám sát thực thi**: Giám sát việc thực thi công cụ để phát hiện hành vi bất thường, mức sử dụng tài nguyên và vi phạm bảo mật

### 11. Xác thực An ninh Liên tục
- **Kiểm thử An ninh Tự động**: Tích hợp kiểm thử an ninh vào pipeline CI/CD với các công cụ như GitHub Advanced Security
- **Quản lý Lỗ hổng**: Quét thường xuyên tất cả các phụ thuộc, bao gồm mô hình AI và dịch vụ bên ngoài
- **Kiểm thử Xâm nhập**: Thực hiện đánh giá an ninh định kỳ hướng trực tiếp vào triển khai MCP
- **Đánh giá Mã An ninh**: Thực hiện bắt buộc đánh giá an ninh cho tất cả các thay đổi mã liên quan MCP

### 12. An ninh Chuỗi Cung ứng cho AI
- **Xác minh Thành phần**: Xác minh nguồn gốc, tính toàn vẹn và an ninh của tất cả các thành phần AI (mô hình, embeddings, API)
- **Quản lý Phụ thuộc**: Duy trì danh mục cập nhật tất cả phần mềm và phụ thuộc AI với theo dõi lỗ hổng
- **Kho Lưu trữ Tin cậy**: Sử dụng nguồn tin cậy đã xác minh cho tất cả mô hình AI, thư viện và công cụ

- **Giám sát Chuỗi Cung ứng**: Liên tục giám sát các nhà cung cấp dịch vụ AI và kho lưu trữ mô hình để phát hiện các sự cố an ninh

## Mô Hình Bảo Mật Nâng Cao

### Ghi chú cũ

[Roots, Sampling, Logging và DCR đã lỗi thời, chứ không bị loại bỏ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Ưu tiên các đối số tường minh, API trực tiếp của nhà cung cấp LLM, stderr/OpenTelemetry,
và CIMD hoặc đăng ký trước. Ghi nhật ký giao thức được giữ lại sử dụng theo từng yêu cầu
`_meta["io.modelcontextprotocol/logLevel"]`, chứ không `logging/setLevel`.

### Kiến Trúc Zero Trust cho MCP
- **Không Bao Giờ Tin Tưởng, Luôn Kiểm Tra**: Triển khai xác minh liên tục cho tất cả người tham gia MCP
- **Phân đoạn vi mô**: Cô lập các thành phần MCP với kiểm soát mạng và nhận dạng chi tiết
- **Truy cập Có Điều Kiện**: Triển khai kiểm soát truy cập dựa trên rủi ro thích ứng theo ngữ cảnh và hành vi
- **Đánh giá Rủi ro Liên tục**: Đánh giá năng động trạng thái bảo mật dựa trên các chỉ báo mối đe dọa hiện tại

### Triển Khai AI Bảo Vệ Quyền Riêng Tư
- **Giảm Thiểu Dữ Liệu**: Chỉ tiết lộ dữ liệu tối thiểu cần thiết cho mỗi hoạt động MCP
- **Bảo Mật Quyền Riêng Tư Vi Phân**: Triển khai các kỹ thuật bảo vệ quyền riêng tư cho xử lý dữ liệu nhạy cảm
- **Mã Hóa Đồng Thuận**: Sử dụng kỹ thuật mã hóa nâng cao cho tính toán an toàn trên dữ liệu được mã hóa
- **Học Liên Kết**: Triển khai phương pháp học phân tán bảo vệ tính địa phương và quyền riêng tư của dữ liệu

### Ứng Phó Sự Cố cho Hệ Thống AI
- **Quy Trình Sự Cố Riêng cho AI**: Phát triển quy trình ứng phó sự cố phù hợp với các mối đe dọa AI và MCP cụ thể
- **Phản Hồi Tự Động**: Triển khai cách ly và khắc phục tự động cho các sự cố bảo mật AI phổ biến  
- **Khả Năng Pháp Y**: Duy trì sẵn sàng pháp y cho các sự cố xâm phạm hệ thống AI và rò rỉ dữ liệu
- **Quy Trình Phục Hồi**: Thiết lập quy trình phục hồi từ đầu độc mô hình AI, tấn công tiêm mã lệnh và xâm phạm dịch vụ

## Tài Nguyên & Tiêu Chuẩn Triển Khai

### 🏔️ Đào Tạo Bảo Mật Thực Hành
- **[Hội Thảo MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Hội thảo thực hành toàn diện để bảo vệ máy chủ MCP trên Azure
- **[Hướng Dẫn Bảo Mật MCP Azure OWASP](https://microsoft.github.io/mcp-azure-security-guide/)** - Kiến trúc tham khảo và hướng dẫn triển khai OWASP MCP Top 10

### Tài Liệu Chính Thức MCP
- [Đặc Tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Đặc tả giao thức MCP hiện tại
- [Thực Tiễn Bảo Mật MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Hướng dẫn bảo mật chính thức
- [Đặc Tả Ủy Quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Mô hình ủy quyền HTTP
- [Giao Thức Vận Chuyển MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Yêu cầu về giao thức vận chuyển

### Giải Pháp Bảo Mật Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Bảo vệ nâng cao chống tiêm prompt
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Lọc nội dung AI toàn diện
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Quản lý nhận dạng và truy cập doanh nghiệp
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Quản lý bí mật và chứng thực an toàn
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Quét bảo mật chuỗi cung ứng và mã nguồn

### Tiêu Chuẩn & Khung Bảo Mật
- [Thực Tiễn Bảo Mật OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Hướng dẫn bảo mật OAuth hiện tại
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Rủi ro bảo mật ứng dụng web
- [OWASP Top 10 cho LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Rủi ro bảo mật riêng cho AI
- [Khung Quản Lý Rủi Ro AI NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Quản lý rủi ro AI toàn diện
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Hệ thống quản lý an ninh thông tin

### Hướng Dẫn & Bài Học Triển Khai
- [Azure API Management làm Cổng xác thực MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Các mẫu xác thực doanh nghiệp
- [Microsoft Entra ID với máy chủ MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Tích hợp nhà cung cấp danh tính
- [Triển khai lưu trữ token an toàn](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Các phương pháp hay nhất về quản lý token
- [AI bảo mật bằng điện toán bí mật](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Bảo vệ dữ liệu và mô hình trong quá trình sử dụng bằng điện toán bí mật

### Tài Nguyên Bảo Mật Nâng Cao
- [Vòng đời phát triển bảo mật của Microsoft](https://www.microsoft.com/sdl) - Các thực tiễn phát triển an toàn
- [Hướng dẫn Red Team AI](https://learn.microsoft.com/security/ai-red-team/) - Kiểm thử bảo mật chuyên biệt cho AI
- [Mô hình hóa mối đe dọa cho hệ thống AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Phương pháp mô hình hóa mối đe dọa cho AI
- [Kỹ thuật quyền riêng tư cho AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Các kỹ thuật AI bảo vệ quyền riêng tư

### Tuân Thủ & Quản Trị
- [Tuân thủ GDPR cho AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Tuân thủ quyền riêng tư trong các hệ thống AI
- [Khung quản trị AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Triển khai AI có trách nhiệm
- [SOC 2 cho dịch vụ AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Các biện pháp kiểm soát bảo mật dành cho nhà cung cấp dịch vụ AI
- [Tuân thủ HIPAA cho AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Các yêu cầu tuân thủ đối với AI trong lĩnh vực chăm sóc sức khỏe

### DevSecOps & Tự Động Hóa
- [Quy trình DevSecOps cho AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Quy trình phát triển AI an toàn
- [Kiểm thử bảo mật tự động](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Xác thực bảo mật liên tục
- [Bảo mật cơ sở hạ tầng dưới dạng mã](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Triển khai cơ sở hạ tầng an toàn
- [Bảo mật container cho AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Bảo mật việc đóng gói khối lượng công việc AI trong container

### Giám sát & Ứng Phó Sự Cố  
- [Azure Monitor cho khối lượng công việc AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Giải pháp giám sát toàn diện
- [Ứng phó sự cố bảo mật AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Quy trình xử lý sự cố dành riêng cho AI
- [SIEM cho hệ thống AI](https://learn.microsoft.com/azure/sentinel/overview) - Quản lý thông tin và sự kiện bảo mật
- [Thông tin tình báo về mối đe dọa của Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Tích hợp các nguồn cấp dữ liệu tình báo về mối đe dọa vào hoạt động giám sát bảo mật

## 🔄 Cải tiến Liên tục

### Luôn Cập nhật Các Chuẩn Mực Mới
- **Cập nhật Đặc tả MCP**: Theo dõi các thay đổi chính thức về đặc tả MCP và các cảnh báo bảo mật
- **Tình báo Đe dọa**: Đăng ký các nguồn cấp dữ liệu đe dọa bảo mật AI và cơ sở dữ liệu lỗ hổng  
- **Tham gia Cộng đồng**: Tham gia thảo luận cộng đồng bảo mật MCP và các nhóm công tác
- **Đánh giá Định kỳ**: Thực hiện đánh giá tình trạng bảo mật hàng quý và cập nhật các thực hành phù hợp

### Góp phần vào Bảo mật MCP
- **Nghiên cứu Bảo mật**: Đóng góp cho nghiên cứu bảo mật MCP và các chương trình công bố lỗ hổng
- **Chia sẻ Thực hành Tốt nhất**: Chia sẻ các triển khai bảo mật và bài học rút ra với cộng đồng
- **Phát triển Chuẩn mực**: Tham gia phát triển đặc tả MCP và tạo lập các tiêu chuẩn bảo mật
- **Phát triển Công cụ**: Phát triển và chia sẻ các công cụ và thư viện bảo mật cho hệ sinh thái MCP

---

*Tài liệu này phản ánh các thực hành bảo mật tốt nhất MCP tính đến ngày 9 tháng 9 năm 2026,
dựa trên Đặc tả MCP `2026-07-28`. Các thực hành bảo mật nên được xem xét định kỳ
khi giao thức và bối cảnh đe dọa phát triển.*

## Điểm chính

Ủy quyền riêng biệt cho từng thao tác, coi nội dung bên ngoài là không đáng tin cậy,
và bảo vệ trạng thái mà không dựa vào việc nắm giữ một handle.

## Tiếp theo là gì

- Trước đó: [Bài học bảo mật](./README.md)
- Tiếp theo (không bắt buộc): [Các phương pháp bảo mật tốt nhất cho MCP](./mcp-security-best-practices.md)
- Quay lại: [Tổng quan mô-đun bảo mật](./README.md)
- Tiếp tục hành trình chính: [Xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->