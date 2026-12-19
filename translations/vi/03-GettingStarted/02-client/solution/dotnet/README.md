# Ứng dụng khách máy tính .NET

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với bộ C chính thức# SDK 2.4.1.

Chạy ứng dụng khách khởi chạy máy chủ máy tính .NET cục bộ.

## Bạn sẽ học được gì

Khám phá máy chủ và gọi công cụ cộng của máy chủ qua stdio.

## Điều kiện tiên quyết

Sử dụng [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (môi trường chạy 10.0.15).
Sử dụng bản sao đầy đủ của kho lưu trữ và chạy các lệnh từ thư mục này.
Xem lại [bài học đầu tiên về ứng dụng khách](../../README.md).

Ứng dụng khách cố định `McpClientOptions.ProtocolVersion` thành `2026-07-28`, nhờ đó tránh việc chuyển về quy trình bắt tay cũ. SDK khám phá máy chủ và gửi siêu dữ liệu phiên bản cùng khả năng trong mỗi yêu cầu.

## -1- Xây dựng máy chủ

Ứng dụng khách khởi chạy máy chủ đã biên dịch từ
[máy chủ](../server/README.md) dự án nằm cạnh, vì vậy hãy xây dựng dự án đó trước:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Cài đặt các phần phụ thuộc

```bash
dotnet restore
```

## -3- Chạy ví dụ

```bash
dotnet run
```

Ứng dụng khách liệt kê `add` công cụ và báo cáo `Result: Sum 4`. Thông báo nhật ký máy chủ
cũng có thể xuất hiện trên stderr.

## Kiểm thử tự động

Từ bản sao đầy đủ của kho lưu trữ, hãy làm theo [hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md). Bộ kiểm thử chạy ứng dụng khách này và kiểm tra `Result: Sum 4` ngoài các phản hồi giao thức của máy chủ.

## Khắc phục sự cố

Nếu ứng dụng khách không thể khởi chạy máy chủ, hãy xây dựng `server` dự án nằm cạnh như
đã trình bày ở trên và kiểm tra phiên bản SDK. Sau đó chạy ứng dụng khách từ thư mục này.

## Kiểm tra mức độ hiểu bài

Tại sao phải xây dựng máy chủ trước? Ứng dụng khách này khởi chạy assembly máy chủ đã biên dịch.

## Tóm tắt

Ứng dụng khách khởi chạy máy chủ, khám phá công cụ của máy chủ và gọi công cụ đó.

## Tiếp theo

Tiếp tục với [bài học về ứng dụng khách LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->