# Các ví dụ về MCP client độc lập

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Những ví dụ độc lập này bổ sung cho [hướng dẫn về client](./README.md).
Chọn một ngôn ngữ để xem cách client khám phá máy chủ và gọi các công cụ của máy chủ đó.
Các ví dụ không phải đều cung cấp cùng một số thao tác.

## Bạn sẽ học được gì

Xác định phương thức truyền tải, khởi chạy client và kiểm tra kết quả công cụ.

## Điều kiện tiên quyết

Hoàn thành bài học về [máy chủ đầu tiên](../01-first-server/README.md) và
[client đầu tiên](./README.md) cài đặt môi trường thực thi ngôn ngữ và
các phần phụ thuộc được liệt kê cho ví dụ bạn chọn. Java kết nối với một máy chủ
đang chạy; các ví dụ khác khởi chạy máy chủ thông qua đầu vào và đầu ra
tiêu chuẩn (stdio).

## Các client hiện có

### 1. Java Client (`client_example_java.java`)

- **Phương thức truyền tải**: HTTP có thể truyền luồng
- **Máy chủ đích**: `http://127.0.0.1:8080/mcp`
- **Tính năng**:
  - Khám phá hiện đại và các khả năng của máy chủ
  - Liệt kê công cụ
  - Các phép tính trên máy tính (cộng, trừ, nhân, chia, trợ giúp)
  - In kết quả của các công cụ

**Cách chạy:**

Tệp khai báo `SDKClient` và sử dụng Java SDK hiện đại chính thức phiên bản 2.2.0.
Khởi chạy máy chủ Java đầu tiên, sau đó biên dịch bản sao độc lập này bằng Java 25
và Maven 3.9.16 từ thư mục này. Ví dụ PowerShell này dùng một thư mục đầu ra tạm thời
mà không thay thế mã nguồn của lời giải:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Xóa riêng thư mục tạm đó khi bạn hoàn tất.
Đầu ra bao gồm các công cụ hiện có và kết quả của các phép tính
cùng công cụ trợ giúp.

### 2. C# Client (`client_example_csharp.cs`)

- **Phương thức truyền tải**: Stdio (Đầu vào tiêu chuẩn/Đầu ra)
- **Máy chủ đích**: Máy chủ .NET đầu tiên đã biên dịch, được khởi chạy bằng `dotnet`
- **Tính năng**:
  - Tự động khởi chạy máy chủ thông qua phương thức truyền tải stdio
  - Liệt kê công cụ
  - Công cụ `add` công cụ (SDK C# công bố phương thức `Add` với tên `add`)
  - Trích xuất kết quả dạng văn bản từ `CallToolResult`

**Cách chạy:** sử dụng .NET SDK 10.0.404. Từ thư mục này, hãy tạo bản dựng máy chủ,
sau đó tạo một dự án console bên cạnh ví dụ:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Danh sách công cụ và `Add 5 + 3 = Sum 8` xuất hiện trong đầu ra.
Hãy chọn một `csharp-example` thư mục mới để không ghi đè các tệp hiện có.

### 3. TypeScript Client (`client_example_typescript.ts`)

- **Phương thức truyền tải**: Stdio (Đầu vào tiêu chuẩn/Đầu ra)
- **Máy chủ đích**: Máy chủ TypeScript từ `01-first-server/solution/typescript`
- **Tính năng**:
  - Liệt kê công cụ và `add` công cụ
  - Liệt kê và đọc mẫu tài nguyên `greeting://World`
  - Liệt kê lời nhắc và `review-code` lời nhắc
  - Đóng kết nối để tiến trình kết thúc

**Cách chạy:** với Node.js 26.14.0, client khởi chạy máy chủ bằng
`node build/index.js`, vì vậy hãy chạy client từ dự án TypeScript của máy chủ đầu tiên.
Kiểm tra để đảm bảo `src/client_example_typescript.ts` chưa tồn tại trước khi sao chép:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Đầu ra bao gồm `Add 5 + 3 = 8`, một tài nguyên lời chào và lời nhắc đánh giá.
Bản sao vẫn nằm trong thư mục `src` của dự án máy chủ đầu tiên.

### 4. Python Client (`client_example_python.py`)

- **Phương thức truyền tải**: Stdio (Đầu vào tiêu chuẩn/Đầu ra)  
- **Máy chủ đích**: Máy chủ Python từ `01-first-server/solution/python`
- **Tính năng**:
  - Bất đồng bộ/mẫu await cho các thao tác
  - Khám phá công cụ cùng các công cụ `add` và `subtract` công cụ
  - Liệt kê và đọc mẫu tài nguyên `greeting://World`

**Cách chạy:** từ thư mục này, hãy dùng CPython 3.13.17 và một môi trường ảo
đã cài MCP Python SDK. Xem
[hướng dẫn về máy chủ Python đầu tiên](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Đầu ra liệt kê các công cụ, kết quả của phép cộng và phép trừ, cùng lời chào.
Cách biểu diễn chính xác các kết quả có cấu trúc tùy thuộc vào SDK.

## Các điểm khác biệt chính giữa các cách triển khai

| Ngôn ngữ | Phương thức truyền tải | Khởi chạy máy chủ | Thực thi | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP có thể truyền luồng | Bên ngoài | Đồng bộ | Java MCP SDK |
| C# | Stdio | Tự động | Bất đồng bộ/await | .NET MCP SDK |
| TypeScript | Stdio | Tự động | Bất đồng bộ/await | Node MCP SDK |
| Python | Stdio | Tự động | AsyncIO | Python MCP SDK |

## Kiểm tra mức độ hiểu bài

Ví dụ nào cần khởi chạy máy chủ riêng? Client Java; các client dùng stdio
tự khởi chạy máy chủ của mình.

## Tóm tắt

Các client này minh họa cách khám phá và gọi công cụ bằng HTTP hoặc stdio.

## Tiếp theo là gì

Tiếp tục đến [bài học về LLM client](../03-llm-client/README.md).

## Khắc phục sự cố

### Các vấn đề thường gặp

1. **Kết nối bị từ chối**: Với Java, hãy kiểm tra máy chủ và điểm cuối.
2. **Không tìm thấy mô-đun**: Cài đặt MCP SDK cần thiết cho ngôn ngữ của bạn
3. **Không đủ quyền**: Kiểm tra quyền truy cập tệp khi dùng phương thức truyền tải stdio
4. **Không tìm thấy công cụ**: Xác minh máy chủ có triển khai các công cụ mong đợi

### Mẹo gỡ lỗi

1. **Bật ghi nhật ký chi tiết** trong MCP SDK của bạn
2. **Kiểm tra nhật ký máy chủ** để tìm thông báo lỗi
3. **Xác minh tên và chữ ký công cụ** khớp nhau giữa client và máy chủ
4. **Trước tiên, hãy thử nghiệm bằng MCP Inspector** để xác thực chức năng của máy chủ

## Tài liệu liên quan

- [Hướng dẫn chính về Client](./README.md)
- [Các ví dụ về MCP Server](../01-first-server/README.md)
- [MCP tích hợp với LLM](../03-llm-client/README.md)
- [Tài liệu MCP chính thức](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->