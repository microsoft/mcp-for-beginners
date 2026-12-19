# Ứng dụng khách LLM Calculator

> [!NOTE]
> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ứng dụng sử dụng LangChain4j 1.24.1 và Spring Boot 4.1.2. Ứng dụng khách chủ động chọn
> `2026-07-28`, vì vậy sẽ không âm thầm chuyển về quy trình bắt tay cũ.
> Khởi động máy chủ ở chương 1 bằng `MODERN` transport của Spring AI 2.1.0.

Một ứng dụng Java minh họa cách dùng LangChain4j để kết nối với một (Giao thức Ngữ cảnh Mô hình) dịch vụ máy tính thông qua API tương thích OpenAI của MiniMax.
LLM là mô hình ngôn ngữ lớn. Định nghĩa công cụ cho mô hình biết những
thao tác nào có thể thực hiện và chúng chấp nhận những đối số nào.

## Bạn sẽ học được gì

Kết nối mô hình với máy chủ máy tính và xem xét các phản hồi của máy chủ.

## Điều kiện tiên quyết

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (hoặc dùng Maven wrapper đi kèm)
- Khóa API MiniMax
- Máy chủ [máy tính](../../../01-first-server/solution/java/README.md)
  đang chạy tại `http://127.0.0.1:8080/mcp`

Chạy các lệnh từ thư mục này. Các yêu cầu gửi đến nhà cung cấp có thể phát sinh phí.
Các câu lệnh mẫu và định nghĩa công cụ được gửi đến MiniMax; hãy dùng
các ví dụ không nhạy cảm nếu bạn chỉnh sửa chúng.

Với mỗi lệnh gọi công cụ do mô hình đề xuất, hãy xem lại tên và các đối số được hiển thị.
Nhập `y` để phê duyệt; câu trả lời khác hoặc chạy mà không có
bảng điều khiển tương tác sẽ từ chối lệnh gọi. Việc phê duyệt không có nghĩa là công cụ an toàn.

## Lấy khóa API

Ứng dụng này sử dụng API tương thích OpenAI của MiniMax. Hãy làm theo các bước sau để lấy khóa và điểm cuối:

### 1. Chọn điểm cuối
1. Dùng `https://api.minimax.io/v1` cho điểm cuối toàn cầu
2. Dùng `https://api.minimaxi.com/v1` cho điểm cuối Trung Quốc

### 2. Tạo khóa API
1. Tạo khóa API MiniMax từ tài khoản MiniMax của bạn
2. Cất khóa ở nơi an toàn

### 3. Thiết lập các biến môi trường

#### Trên Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Trên Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Trên macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Thiết lập và cài đặt

1. **Sao chép kho lưu trữ hoặc chuyển đến thư mục dự án**

2. **Cài đặt các phần phụ thuộc**:
   ```cmd
   mvnw clean install
   ```
   Trên macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Hoặc nếu bạn đã cài Maven trên toàn hệ thống:
   ```cmd
   mvn clean install
   ```

3. **Thiết lập các biến môi trường** (xem phần “Lấy khóa API” ở trên)

4. **Khởi động dịch vụ máy tính MCP**:
   Khởi động máy chủ máy tính được liên kết trước khi chạy ứng dụng khách. Điểm cuối
   Streamable HTTP của máy chủ là `http://127.0.0.1:8080/mcp`.

## Chạy ứng dụng

Trên Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Trên macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Ứng dụng làm gì

Ứng dụng minh họa ba tương tác chính với dịch vụ máy tính:

1. **Phép cộng**: Tính tổng của 24.5 và 17.3
2. **Căn bậc hai**: Tính căn bậc hai của 144
3. **Trợ giúp**: Hiển thị các hàm máy tính hiện có

## Kết quả dự kiến

Khi chạy thành công, bạn sẽ thấy kết quả tương tự như sau:
Cách diễn đạt và lựa chọn công cụ của mô hình có thể khác nhau.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Khắc phục sự cố

### Các vấn đề thường gặp

1. **"OPENAI_API_KEY biến môi trường chưa được thiết lập"**
   - Thiết lập `OPENAI_API_KEY` trong cùng cửa sổ dòng lệnh mà bạn dùng để chạy ứng dụng.
   - Nếu mở một cửa sổ dòng lệnh mới, hãy thiết lập lại biến trước khi chạy ứng dụng.

2. **Kết nối đến bị từ chối `127.0.0.1:8080`**
   - Đảm bảo dịch vụ máy tính MCP đang chạy trên cổng 8080
   - Kiểm tra xem có dịch vụ nào khác đang sử dụng cổng 8080 không

3. **"Xác thực thất bại"**
   - Xác minh khóa API của bạn hợp lệ
   - Kiểm tra xem `OPENAI_BASE_URL` có khớp với điểm cuối bạn định sử dụng hay không

4. **Lỗi bản dựng Maven**
   - Đảm bảo bạn đang dùng Java 25 LTS: `java -version`
   - Thử dọn sạch bản dựng: `mvnw clean`

### Gỡ lỗi

Để bật ghi nhật ký gỡ lỗi, hãy thêm đối số JVM sau khi chạy:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Nhật ký có thể chứa dữ liệu yêu cầu; hãy dùng ví dụ không nhạy cảm và xem lại chúng
trước khi chia sẻ.

## Cấu hình

Ứng dụng được cấu hình để:

- Mặc định dùng `MiniMax-M3.1-Flash` ; đặt `MINIMAX_MODEL_ID=MiniMax-M3` để dùng mô hình hiện tại
  khác
- Giữ nguyên các giá trị cũ hoặc tùy chỉnh được cấu hình rõ ràng `MINIMAX_MODEL_ID` ;
  tính khả dụng phụ thuộc vào điểm cuối của bạn
- Kết nối đến `OPENAI_BASE_URL` nếu được thiết lập; nếu không thì dùng `https://api.minimaxi.com/v1` khi `MINIMAX_REGION=cn_zh`, hoặc `https://api.minimax.io/v1` theo mặc định
- Kết nối với dịch vụ MCP tại `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Dùng thời hạn chờ 60 giây cho các yêu cầu

## Phần phụ thuộc

Các phần phụ thuộc chính được dùng trong dự án này:
- **LangChain4j**: Tích hợp AI và quản lý công cụ
- **LangChain4j MCP**: Hỗ trợ Giao thức Ngữ cảnh Mô hình
- **LangChain4j OpenAI chính thức**: Tích hợp API tương thích OpenAI của MiniMax
- **Spring Boot**: Khung ứng dụng và tiêm phụ thuộc

## Kiểm thử mà không cần thông tin xác thực dịch vụ đám mây

Chạy `mvn clean verify` để thực hiện các bài kiểm thử yêu cầu mô hình với các mô phỏng cục bộ,
cùng với một bài kiểm thử fixture MCP theo giao thức hiện tại, kiểm tra
factory của ứng dụng khách dùng trong môi trường thực tế. Không gửi yêu cầu nào đến MiniMax hoặc Azure. Các lệnh gọi mô hình trực tiếp cần thông tin xác thực
riêng của bạn và không được xác minh bằng bộ kiểm thử ngoại tuyến.

## Giấy phép

Xem [giấy phép](../../../../../../LICENSE) của kho lưu trữ để biết chi tiết.

## Kiểm tra mức độ hiểu

Bài kiểm thử ngoại tuyến có chứng minh thông tin xác thực của nhà cung cấp hoạt động không? Không. Các lệnh gọi trực tiếp
cần thông tin xác thực của riêng bạn và một bản triển khai khả dụng.

## Tóm tắt

Ứng dụng khách kết nối mô hình với các công cụ máy tính do máy chủ MCP cung cấp.

## Tiếp theo

Tiếp tục tìm hiểu về [cách dùng máy chủ trong VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->