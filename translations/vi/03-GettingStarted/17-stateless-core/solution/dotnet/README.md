# Lõi không trạng thái với .NET

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu về khám phá thực tế, siêu dữ liệu theo từng yêu cầu, handle tường minh và ủy quyền giữa các bản sao
Ủy quyền. Đọc [bài học và cảnh báo về danh tính chỉ dùng cục bộ](../../README.md)
trước khi chạy chế độ HTTP.

## Điều kiện tiên quyết và thiết lập

Sử dụng .NET SDK 10.0.404 và Python 3.13.17 cho trình chạy kiểm thử thư viện chuẩn.
Trong thư mục này:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` và `ModelContextProtocol.AspNetCore` được cố định ở
2.4.1, nhắm đến `net10.0`. Mức hỗ trợ tối thiểu của SDK là 2.0.0; mẫu này sử dụng
mục tiêu mới hơn của kho mã. Quá trình biên dịch coi cảnh báo là lỗi.

## Chạy

```powershell
dotnet run --no-build -- --client
```

Mong đợi `Discovered 2026-07-28`, tên của cả hai công cụ và một kết quả chứa `guide`.
Ứng dụng khách cố định phiên bản sửa đổi và thực hiện khám phá thực tế mà không dùng phương án dự phòng cũ.

Đối với HTTP, hãy để máy chủ này chạy:

```powershell
dotnet run --no-build -- --http
```

Trong một cửa sổ dòng lệnh khác:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Mong đợi một kết quả JSON có chứa `guide`. Các bài kiểm thử xác minh rằng việc tạo và
tiếp tục sử dụng các bản sao khác nhau. Dừng máy chủ bằng Ctrl+C.

## Xác minh

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Mong đợi năm bài kiểm thử vượt qua và hai công cụ được liệt kê. Các bài kiểm thử khởi chạy và dừng
máy chủ riêng. Thông tin nguồn gốc API và giới hạn bằng chứng có trong [bài học](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->