# Đầu vào nhiều vòng với .NET

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu `InputRequiredException`, trạng thái được bảo vệ có giới hạn thời gian, và một SDK
trình xử lý elicitation yêu cầu người dùng đưa ra quyết định thực tế. Đọc các
[ranh giới danh tính và phát lại](../../README.md#protect-continuation-state).

## Điều kiện tiên quyết và thiết lập

Sử dụng .NET SDK 10.0.404 và Python 3.13.17 cho trình chạy kiểm thử thư viện chuẩn.
Trong thư mục này:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` và `ModelContextProtocol.AspNetCore` được ghim ở
2.4.1, nhắm mục tiêu `net10.0`. Mức phiên bản tối thiểu được SDK hỗ trợ là 2.0.0; mẫu này sử dụng
mục tiêu mới hơn của kho lưu trữ. Quá trình biên dịch coi cảnh báo là lỗi.

## Chạy

```powershell
dotnet run --no-build -- --client
```

Mong đợi `input_required: original request has ended`. Nhập `brief` khi
được nhắc, sau đó mong đợi `complete: brief note about MCP`. Lặp lại với `decline`
hoặc `cancel`; không mong đợi ghi chú nào. SDK phản hồi lại trạng thái và chỉ thử lại sau khi
trình xử lý trả về quyết định của người dùng.

Đối với HTTP, hãy giữ máy chủ này chạy:

```powershell
dotnet run --no-build -- --http
```

Trong một cửa sổ dòng lệnh khác:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Tương tác vẫn giống như vậy. Dừng máy chủ bằng Ctrl+C.

## Xác minh

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Mong đợi năm bài kiểm tra đạt và `preview_note` công cụ. Các bài kiểm tra tự khởi chạy và dừng
các máy chủ riêng của chúng. Inspector kiểm tra khả năng khám phá; các bài kiểm tra máy khách SDK thực hiện
toàn bộ lượt khứ hồi. Xem [mã nguồn API và bằng chứng](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->