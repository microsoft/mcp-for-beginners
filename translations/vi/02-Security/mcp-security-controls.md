# Các biện pháp kiểm soát bảo mật MCP

Bài học này hướng đến [Đặc tả MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Cấp độ:** Tài liệu tham khảo nâng cao. **Thời lượng dự kiến:** 40 phút, không tính thời gian thiết lập.

**Điều kiện tiên quyết:** Hoàn thành [bài học về bảo mật](./README.md) và
[tài liệu tham khảo về các biện pháp bảo mật tốt nhất](./mcp-security-best-practices.md) trước tiên.
Trường **đối tượng nhận** của mã thông báo xác định dịch vụ dự kiến nhận mã; còn **phạm vi** nêu tên
thao tác được phép. Các [thuật ngữ nâng cao](./README.md#terms-for-the-advanced-references)
định nghĩa các thuật ngữ OAuth và mô hình yêu cầu được dùng bên dưới. Các khối YAML là
chính sách minh họa, không phải cấu hình có thể thực thi.

## Mục tiêu học tập

Sau khi đọc tài liệu tham khảo này, bạn sẽ có thể:

- Ánh xạ thao tác được yêu cầu với các biện pháp kiểm soát về ủy quyền, trạng thái và xử lý nội dung.
- Xác định tác dụng của một biện pháp kiểm soát và những gì vẫn cần được xác minh độc lập.

## Sử dụng các biện pháp kiểm soát

Để đánh giá ban đầu, hãy đọc các phần 1–4: ủy quyền yêu cầu, mã thông báo, trạng thái
và nội dung không đáng tin cậy. Chọn một thao tác thực tế và ghi lại bên gọi,
tài nguyên, quyền cần thiết và điều gì xảy ra khi xác minh thất bại.
Các phần 5–9 đề cập đến các biện pháp kiểm soát bổ sung về proxy, cô lập, chuỗi cung ứng và vận hành
cho các hệ thống phức tạp hơn.

**Kiểm tra:** Một bên gọi có mã thông báo hợp lệ và một mã định danh thuộc về người dùng khác.
Máy chủ có thể trả về dữ liệu của người dùng đó không? Không. Máy chủ phải kiểm tra xem bên gọi đã xác thực
có được phép sử dụng mã định danh đó hay không; mã định danh khó đoán không chứng minh được
quyền sở hữu. Đừng sao chép YAML minh họa vào cấu hình môi trường sản xuất.

> **Tiêu chuẩn hiện hành:** Tài liệu này phản ánh
> [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> và tài liệu chính thức
> [Các biện pháp bảo mật tốt nhất cho MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Hãy sử dụng [các yêu cầu ủy quyền hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
cùng với [danh sách kiểm tra mô hình yêu cầu và OAuth](./README.md#secure-the-current-request-model)
của mô-đun. Mẫu [ủy quyền có thể thực thi](./samples/cimd-dcr-auth/README.md)
sử dụng SDK 2.4.0 với cơ chế phục vụ HTTP chỉ hỗ trợ các phương thức hiện đại.

## Ranh giới yêu cầu

Ủy quyền riêng cho từng yêu cầu POST. Bắt buộc có các `_meta`
trường dành riêng cho mỗi yêu cầu và giá trị `MCP-Protocol-Version`, `Mcp-Method`khớp nhau, cùng các
`Mcp-Name` tiêu đề bắt buộc. Xác thực `Host` và một giá trị `Origin`được cung cấp, kể cả khi ở sau
proxy; chỉ tin cậy các tiêu đề chuyển tiếp từ proxy được tin cậy rõ ràng.
MCP không có bắt tay khởi tạo, ID phiên, điểm cuối sự kiện GET hay
cấp quyền trên toàn phiên `2026-07-28`.

Sử dụng `server/discover` cho các khả năng. Giữ riêng tư các kết quả được lưu vào bộ nhớ đệm phụ thuộc vào bên gọi
; (`cacheScope: "private"`); `ttlMs` chỉ là gợi ý về độ mới, không phải quyền
bỏ qua bước ủy quyền. Kết quả sử dụng `resultType`; các lần thử lại MRTR mang theo
`inputResponses` và giá trị mờ đục `requestState` nên cần được kiểm tra ủy quyền tương tự như lệnh gọi ban đầu.
Bảo vệ trạng thái nhạy cảm khỏi bị giả mạo,
tái sử dụng giữa người dùng, hết hạn và phát lại.

Model Context Protocol (MCP) đã phát triển đáng kể với các biện pháp kiểm soát bảo mật nâng cao nhằm giải quyết cả những mối đe dọa bảo mật phần mềm truyền thống lẫn các mối đe dọa đặc thù của AI. Tài liệu này cung cấp các biện pháp kiểm soát bảo mật toàn diện cho các triển khai MCP an toàn, phù hợp với khuôn khổ OWASP MCP Top 10.

## 🏔️ Đào tạo bảo mật thực hành

Để có kinh nghiệm thực tế, thực hành triển khai bảo mật, chúng tôi khuyến nghị tham gia **[Hội thảo MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — chuyến hành trình có hướng dẫn toàn diện về bảo mật máy chủ MCP trên Azure, sử dụng phương pháp “dễ bị tấn công → khai thác → khắc phục → xác thực”.

Tất cả các biện pháp kiểm soát bảo mật trong tài liệu này đều phù hợp với **[Hướng dẫn bảo mật OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, cung cấp kiến trúc tham khảo và hướng dẫn triển khai riêng cho Azure đối với các rủi ro OWASP MCP Top 10.

## **YÊU CẦU BẢO MẬT BẮT BUỘC**

### **Các điều cấm quan trọng trong Đặc tả MCP:**

> **BỊ CẤM**: máy chủ MCP **KHÔNG ĐƯỢC** chấp nhận bất kỳ mã thông báo nào không được cấp rõ ràng cho máy chủ MCP
>
> **BỊ NGHIÊM CẤM**: máy chủ MCP **KHÔNG ĐƯỢC** coi việc nắm giữ một mã định danh trạng thái là xác thực
>
> **BẮT BUỘC**: các máy chủ MCP triển khai cơ chế ủy quyền **PHẢI** xác minh TẤT CẢ yêu cầu đầu vào
>
> **BẮT BUỘC**: máy chủ proxy MCP sử dụng ID ứng dụng khách bên thứ ba tĩnh
> **PHẢI** lấy sự đồng ý của từng ứng dụng khách MCP trước khi chuyển tiếp yêu cầu ủy quyền

---

## 1. **Biện pháp kiểm soát xác thực và ủy quyền**

### **Tích hợp nhà cung cấp danh tính bên ngoài**

**Đặc tả MCP `2026-07-28`** cho phép máy chủ MCP ủy quyền
việc xác thực cho nhà cung cấp danh tính bên ngoài. Quyết định ủy quyền cho các phương thức truyền tải
HTTP được đánh giá theo từng yêu cầu; thay vào đó, máy chủ stdio cục bộ lấy thông tin xác thực
từ môi trường của chúng.

**Rủi ro OWASP MCP được giải quyết**: [MCP07 - Xác thực và ủy quyền không đầy đủ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Lợi ích bảo mật:**
1. **Giảm rủi ro từ cơ chế xác thực tự xây dựng**: Tránh tự triển khai nhà cung cấp danh tính; máy chủ của bạn vẫn phải xác thực mã thông báo và thực thi quyền
2. **Bảo mật cấp doanh nghiệp**: Tận dụng các nhà cung cấp danh tính đã được thiết lập như Microsoft Entra ID với các tính năng bảo mật nâng cao
3. **Quản lý danh tính tập trung**: Đơn giản hóa việc quản lý vòng đời người dùng, kiểm soát truy cập và kiểm toán tuân thủ
4. **Xác thực đa yếu tố**: Kế thừa các khả năng MFA từ nhà cung cấp danh tính doanh nghiệp
5. **Chính sách truy cập có điều kiện**: Hưởng lợi từ các biện pháp kiểm soát truy cập dựa trên rủi ro và xác thực thích ứng

**Yêu cầu triển khai:**
- **Đăng ký ứng dụng khách**: Ưu tiên Tài liệu siêu dữ liệu ID ứng dụng khách hoặc
  đăng ký trước; chỉ sử dụng Đăng ký ứng dụng khách động đã lỗi thời để
  đảm bảo tương thích
- **Xác thực đối tượng nhận của mã thông báo**: Xác minh tất cả mã thông báo được cấp rõ ràng cho máy chủ MCP
- **Xác minh nhà phát hành**: Xác thực nhà phát hành mã thông báo khớp với nhà cung cấp danh tính dự kiến
- **Xác minh chữ ký**: Xác thực mật mã tính toàn vẹn của mã thông báo
- **Thực thi thời hạn**: Thực thi nghiêm ngặt giới hạn thời hạn của mã thông báo
- **Xác thực phạm vi**: Đảm bảo mã thông báo chứa các quyền phù hợp với thao tác được yêu cầu
- **Khám phá**: Công bố Siêu dữ liệu tài nguyên được bảo vệ RFC 9728 và quảng bá
  URL của siêu dữ liệu trong `WWW-Authenticate`; khám phá siêu dữ liệu máy chủ ủy quyền từ
  tài nguyên, không phải từ mã thông báo chưa được xác minh
- **Luồng mã ủy quyền**: Bắt buộc dùng PKCE **S256**, URI chuyển hướng chính xác và
  RFC 8707 `resource` trong cả yêu cầu ủy quyền lẫn yêu cầu mã thông báo
- **Nhà phát hành phản hồi**: So sánh giá trị RFC 9207 `iss` nếu có, chính xác với nhà phát hành
  đã ghi nhận trước khi chuyển hướng, kể cả khi không được quảng bá; từ chối nếu thiếu
  khi máy chủ đã quảng bá hỗ trợ, trước khi trao đổi mã
- **Ràng buộc thông tin xác thực**: Lưu các lượt đăng ký và mã thông báo theo khóa là nhà phát hành;
  lấy lượt đăng ký mới khi thay đổi máy chủ ủy quyền
- **Lượt tìm nạp siêu dữ liệu**: Thực thi CIMD/danh sách cho phép kết nối ra ngoài OAuth, xác thực địa chỉ
  đã phân giải, xác thực lại chuyển hướng và giới hạn/kích thước cùng thời gian để ngăn SSRF

### **Bảo mật logic ủy quyền**

**Biện pháp kiểm soát quan trọng:**
- **Kiểm toán ủy quyền toàn diện**: Đánh giá bảo mật định kỳ tất cả các điểm ra quyết định ủy quyền
- **Mặc định an toàn khi xảy ra lỗi**: Từ chối truy cập khi logic ủy quyền không thể đưa ra quyết định dứt khoát
- **Ranh giới quyền**: Phân tách rõ ràng giữa các cấp độ đặc quyền và quyền truy cập tài nguyên khác nhau
- **Ghi nhật ký kiểm toán**: Ghi nhật ký đầy đủ mọi quyết định ủy quyền để giám sát bảo mật
- **Đánh giá quyền truy cập định kỳ**: Xác thực định kỳ quyền của người dùng và việc chỉ định đặc quyền

## 2. **Bảo mật mã thông báo và biện pháp chống chuyển tiếp mã thông báo**

**Rủi ro OWASP MCP được giải quyết**: [MCP01 - Quản lý mã thông báo sai cách và lộ bí mật](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Ngăn chặn chuyển tiếp mã thông báo**

**Việc chuyển tiếp mã thông báo bị cấm rõ ràng** trong Đặc tả ủy quyền MCP do các rủi ro bảo mật nghiêm trọng:

**Rủi ro bảo mật được giải quyết:**
- **Lách biện pháp kiểm soát**: Bỏ qua các biện pháp kiểm soát bảo mật thiết yếu như giới hạn tốc độ, xác thực yêu cầu và giám sát lưu lượng
- **Rủi ro về trách nhiệm giải trình**: Có thể che khuất ứng dụng khách và bên trung gian nào đã thực hiện hành động, gây khó khăn cho việc kiểm toán và điều tra sự cố
- **Rò rỉ dữ liệu qua proxy**: Cho phép tác nhân độc hại sử dụng máy chủ làm proxy để truy cập dữ liệu trái phép
- **Vi phạm ranh giới tin cậy**: Phá vỡ các giả định tin cậy của dịch vụ phía sau về nguồn gốc mã thông báo
- **Di chuyển ngang**: Mã thông báo bị xâm phạm trên nhiều dịch vụ cho phép mở rộng phạm vi tấn công

**Biện pháp kiểm soát triển khai:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Mẫu quản lý mã thông báo an toàn**

**Thực tiễn tốt nhất:**
- **Mã thông báo có thời hạn ngắn**: Giảm thiểu khoảng thời gian phơi nhiễm bằng cách luân chuyển mã thông báo thường xuyên
- **Cấp đúng lúc**: Chỉ cấp mã thông báo khi cần cho các thao tác cụ thể
- **Lưu trữ an toàn**: Sử dụng mô-đun bảo mật phần cứng (HSM) hoặc kho khóa an toàn
- **Ràng buộc mã thông báo**: Xác thực đối tượng nhận và nhà phát hành mã thông báo cho
  tài nguyên, ứng dụng khách và thao tác MCP dự kiến
- **Giám sát và cảnh báo**: Phát hiện theo thời gian thực việc sử dụng sai mã thông báo hoặc các kiểu truy cập trái phép

## 3. **Biện pháp kiểm soát bảo mật trạng thái ứng dụng**

### **Ngăn chặn chiếm đoạt mã định danh trạng thái**

**Các kiểu tấn công được giải quyết:**
- **Đoán mã định danh**: Mã định danh có thể dự đoán làm lộ trạng thái của bên gọi khác
- **Tái sử dụng giữa người dùng**: Mã định danh bị đánh cắp được dùng với danh tính khác
- **Ủy quyền ngầm định**: Việc nắm giữ mã định danh bị coi nhầm là
  bằng chứng về quyền truy cập

**Biện pháp kiểm soát mã định danh trạng thái:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Bảo mật phương thức truyền tải:**
- **Bắt buộc HTTPS**: Bắt buộc dùng HTTPS cho phương thức truyền tải HTTP từ xa
- **Xử lý thông tin xác thực**: Gửi và xác thực thông tin ủy quyền trong mọi yêu cầu HTTP
- **Cô lập stdio**: Bảo vệ máy chủ stdio cục bộ thông qua cô lập tiến trình và
  các biện pháp kiểm soát thông tin xác thực môi trường

### **Cân nhắc trạng thái so với phi trạng thái**

MCP `2026-07-28` phi trạng thái ở tầng giao thức. Tuy nhiên, ứng dụng vẫn có thể
duy trì trạng thái bằng cách trả về một mã định danh tường minh từ một lần gọi công cụ và chấp nhận
mã đó như một đối số thông thường trong các lần gọi sau.

- Lưu trạng thái độc lập với bất kỳ kết nối truyền tải riêng lẻ nào.
- Ràng buộc mã định danh trạng thái với thực thể chính đã xác thực ở phía máy chủ.
- Coi mã định danh là tên gọi, không phải thông tin xác thực dạng bearer.
- Xác định thời hạn hết hiệu lực và cách khôi phục đối với mã định danh cũ.

## 4. **Biện pháp kiểm soát bảo mật đặc thù cho AI**

**Các rủi ro OWASP MCP được giải quyết**:
- [MCP06 - Phá hoại luồng ý định](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Đầu độc công cụ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Chèn và thực thi lệnh](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Phòng chống chèn lệnh vào lời nhắc**

**Tích hợp Microsoft Prompt Shields:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Biện pháp kiểm soát triển khai:**

- **Xác thực đầu vào**: Thực thi lược đồ và các ràng buộc nghiệp vụ đối với đối số;
  coi đầu ra công cụ, nội dung truy xuất và siêu dữ liệu là dữ liệu không đáng tin cậy, tuyệt đối không
  coi chúng là chỉ dẫn hoặc thẩm quyền
- **Xác định ranh giới nội dung**: Phân tách rõ ràng chỉ dẫn hệ thống và nội dung người dùng
- **Thứ bậc chỉ dẫn**: Quy tắc ưu tiên phù hợp khi các chỉ dẫn mâu thuẫn
- **Giám sát đầu ra**: Phát hiện đầu ra có khả năng gây hại hoặc bị thao túng

### **Ngăn chặn đầu độc công cụ**

**Khuôn khổ bảo mật công cụ:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Quản lý công cụ động:**
- **Quy trình phê duyệt**: Yêu cầu người dùng đồng ý rõ ràng với các thay đổi công cụ
- **Khả năng khôi phục**: Khả năng quay lại các phiên bản công cụ trước đó
- **Kiểm toán thay đổi**: Lịch sử đầy đủ các thay đổi về định nghĩa công cụ
- **Đánh giá rủi ro**: Đánh giá tự động tình trạng bảo mật của công cụ

## 5. **Ngăn chặn tấn công phó tá rối trí**

### **Bảo mật proxy OAuth**

**Biện pháp kiểm soát phòng chống tấn công:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Yêu cầu triển khai:**
- **Đăng ký ứng dụng khách**: Ưu tiên đăng ký trước hoặc Tài liệu siêu dữ liệu ID ứng dụng khách
  ; coi Đăng ký ứng dụng khách động là phương án dự phòng để đảm bảo tương thích
- **Xác minh sự đồng ý của người dùng**: Các proxy MCP sử dụng ID ứng dụng khách bên thứ ba tĩnh
  phải lấy sự đồng ý của từng ứng dụng khách trước khi chuyển tiếp yêu cầu ủy quyền
- **Xác thực URI chuyển hướng**: Xác thực nghiêm ngặt đích chuyển hướng dựa trên danh sách cho phép
- **Bảo vệ mã ủy quyền**: Mã có thời hạn ngắn và chỉ được sử dụng một lần
- **Xác minh danh tính ứng dụng khách**: Xác thực mạnh thông tin xác thực và siêu dữ liệu của ứng dụng khách

## 6. **Bảo mật thực thi công cụ**

### **Hộp cát và cô lập**

**Cô lập dựa trên container:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Cô lập tiến trình:**
- **Các ngữ cảnh tiến trình riêng biệt**: Thực thi từng công cụ trong không gian tiến trình được cô lập
- **Giao tiếp liên tiến trình**: Cơ chế IPC an toàn có xác thực
- **Giám sát tiến trình**: Phân tích hành vi lúc chạy và phát hiện bất thường
- **Thực thi giới hạn tài nguyên**: Giới hạn cứng đối với CPU, bộ nhớ và số lượng/thao tác I/O

### **Triển khai nguyên tắc đặc quyền tối thiểu**

**Quản lý quyền:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Biện pháp kiểm soát bảo mật chuỗi cung ứng**

**Rủi ro OWASP MCP được giải quyết**: [MCP04 - Tấn công chuỗi cung ứng phần mềm và giả mạo thành phần phụ thuộc](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Xác minh thành phần phụ thuộc**

**Bảo mật thành phần toàn diện:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Giám sát liên tục**

**Phát hiện mối đe dọa chuỗi cung ứng:**
- **Giám sát tình trạng thành phần phụ thuộc**: Đánh giá liên tục tất cả thành phần phụ thuộc để tìm vấn đề bảo mật
- **Tích hợp thông tin tình báo về mối đe dọa**: Cập nhật theo thời gian thực về các mối đe dọa chuỗi cung ứng mới nổi
- **Phân tích hành vi**: Phát hiện hành vi bất thường trong các thành phần bên ngoài
- **Phản hồi tự động**: Cô lập ngay các thành phần bị xâm phạm

## 8. **Biện pháp kiểm soát giám sát và phát hiện**

**Rủi ro OWASP MCP được giải quyết**: [MCP08 - Thiếu kiểm toán và dữ liệu đo từ xa](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Quản lý thông tin và sự kiện bảo mật (SIEM)**

**Chiến lược ghi nhật ký toàn diện:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Phát hiện mối đe dọa theo thời gian thực**

**Phân tích hành vi:**
- **Phân tích hành vi người dùng (UBA)**: Phát hiện các kiểu truy cập bất thường của người dùng
- **Phân tích hành vi thực thể (EBA)**: Giám sát hành vi của máy chủ và công cụ MCP
- **Phát hiện bất thường bằng máy học**: Nhận diện mối đe dọa bảo mật bằng AI
- **Tương quan thông tin tình báo về mối đe dọa**: Đối chiếu các hoạt động được quan sát với những kiểu tấn công đã biết

## 9. **Ứng phó và khôi phục sau sự cố**

### **Khả năng ứng phó tự động**

**Các hành động ứng phó tức thời:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Khả năng điều tra pháp chứng**

**Hỗ trợ điều tra:**
- **Bảo toàn dấu vết kiểm tra**: Ghi nhật ký bất biến với tính toàn vẹn mật mã
- **Thu thập bằng chứng**: Tự động thu thập các tạo tác bảo mật liên quan
- **Tái dựng dòng thời gian**: Trình tự chi tiết của các sự kiện dẫn đến sự cố bảo mật
- **Đánh giá tác động**: Đánh giá phạm vi bị xâm phạm và mức độ lộ dữ liệu

## **Các nguyên tắc cốt lõi về kiến trúc bảo mật**

### **Phòng thủ nhiều lớp**
- **Nhiều lớp bảo mật**: Không có điểm lỗi đơn lẻ trong kiến trúc bảo mật
- **Các biện pháp kiểm soát dự phòng**: Các biện pháp bảo mật chồng lấp cho những chức năng quan trọng
- **Cơ chế an toàn khi lỗi**: Mặc định an toàn khi hệ thống gặp lỗi hoặc bị tấn công

### **Triển khai Zero Trust**
- **Không bao giờ tin cậy, luôn xác minh**: Liên tục xác thực mọi thực thể và yêu cầu
- **Nguyên tắc đặc quyền tối thiểu**: Quyền truy cập tối thiểu cho mọi thành phần
- **Phân đoạn vi mô**: Kiểm soát mạng và quyền truy cập ở mức chi tiết

### **Không ngừng cải tiến bảo mật**
- **Thích ứng với bối cảnh mối đe dọa**: Cập nhật thường xuyên để ứng phó với các mối đe dọa mới xuất hiện
- **Hiệu quả của biện pháp kiểm soát bảo mật**: Đánh giá và cải thiện liên tục các biện pháp kiểm soát
- **Tuân thủ tiêu chuẩn**: Phù hợp với các tiêu chuẩn bảo mật MCP đang không ngừng phát triển

---

## **Tài nguyên triển khai**

### **Tài liệu chính thức về MCP**
- [Đặc tả MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Các phương pháp bảo mật tốt nhất cho MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Đặc tả ủy quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Tài nguyên bảo mật MCP của OWASP**
- [Hướng dẫn bảo mật MCP trên Azure của OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 toàn diện cùng hướng dẫn triển khai trên Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Các rủi ro bảo mật MCP chính thức của OWASP
- [Hội thảo Thượng đỉnh Bảo mật MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Đào tạo thực hành về bảo mật MCP trên Azure

### **Giải pháp bảo mật của Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Tiêu chuẩn bảo mật**
- [Các phương pháp tốt nhất về bảo mật OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 dành cho mô hình ngôn ngữ lớn](https://genai.owasp.org/)
- [Khung an ninh mạng NIST](https://www.nist.gov/cyberframework)

---

> **Quan trọng:** Các biện pháp kiểm soát bảo mật này phản ánh Đặc tả MCP
> `2026-07-28`. Luôn đối chiếu với tài liệu chính thức
> [hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/)
> vì các tiêu chuẩn vẫn tiếp tục phát triển.

## Điểm chính

Hãy chọn các biện pháp kiểm soát cho từng ranh giới tin cậy, sau đó xác minh việc triển khai;
danh sách chính sách ví dụ không thể thay thế việc thực thi.

## Tiếp theo

- Trước đó: [Các phương pháp bảo mật tốt nhất cho MCP](./mcp-security-best-practices.md)
- Quay lại: [Bài học về bảo mật](./README.md)
- Tiếp tục lộ trình cốt lõi: [Xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->