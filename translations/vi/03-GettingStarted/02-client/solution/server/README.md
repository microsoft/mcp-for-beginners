# Máy chủ máy tính cho client .NET

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với C# SDK 2.4.1.

Xây dựng máy chủ máy tính được client .NET sử dụng.

## Bạn sẽ học được gì

Khởi chạy máy chủ qua stdio và kết nối máy chủ với client đi kèm.

## Điều kiện tiên quyết

Sử dụng [SDK .NET 10 phiên bản 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (môi trường chạy phiên bản 10.0.15) và bản sao đầy đủ của kho lưu trữ.
Xem lại [bài học đầu tiên về client](../../README.md).

## Xây dựng và chạy

Từ thư mục này:

```shell
dotnet build
dotnet run --no-build
```

Máy chủ chờ các yêu cầu qua stdio và ghi nhật ký vào stderr. SDK xử lý việc khám phá, siêu dữ liệu giao thức theo từng yêu cầu và các gói kết quả. Công cụ `add` nhận các đối số số nguyên `a` và `b`; `a=2, b=4` trả về `Sum 6`.

Client [cơ bản](../dotnet/README.md) tự động khởi chạy máy chủ đã được xây dựng. Đừng để một tiến trình máy chủ riêng chạy khi sử dụng client này.

## Kiểm thử

Từ thư mục gốc của kho lưu trữ, hãy làm theo [hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md). Bộ kiểm thử sử dụng một client nghiêm ngặt để `2026-07-28` khám phá máy chủ, liệt kê và gọi `add`, đồng thời xác minh lỗi phiên bản không được hỗ trợ mà không cần bắt tay khởi tạo.

## Khắc phục sự cố

Nếu client không thể khởi chạy máy chủ, hãy chạy `dotnet build` trong thư mục này
và kiểm tra xem SDK .NET 10 đã được chọn chưa.

## Kiểm tra mức độ hiểu bài

Client .NET có cần một tiến trình máy chủ riêng không? Không. Client
tự động khởi chạy máy chủ đã biên dịch.

## Tóm tắt

Client đi kèm khởi chạy máy chủ đã biên dịch này dưới dạng tiến trình con.

## Tiếp theo

Chạy [client .NET cơ bản](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->