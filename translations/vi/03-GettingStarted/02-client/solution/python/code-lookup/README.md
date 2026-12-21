# Bài tập tùy chọn: tra cứu mã cục bộ qua stdio

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng CPython **3.13.17** và **mcp==2.3.0**, như trong
[Thiết lập client Python](../README.md). Bạn cũng cần Git.

Tạo một repository Git dùng một lần, chọn rõ ràng repository đó và dùng một client
MCP để khám phá và gọi công cụ tra cứu cục bộ. Không cần tài khoản đám mây.
Sau khi cài đặt dependency đã ghim phiên bản, bài tập không cần truy cập mạng.

## Chuẩn bị một repository dùng một lần

Từ thư mục này, chọn một **mới, trống** thư mục. Các ví dụ này tạo một
thư mục có tên `lookup-fixture` bên trong thư mục tạm thời của hệ thống và sao chép
chỉ ví dụ đi kèm vào đó. Nếu đường dẫn đó đã tồn tại, hãy chọn đường dẫn khác.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS hoặc Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Client khởi chạy `server.py` với thư mục đã chọn, gửi một yêu cầu thực
`server/discover`, liệt kê `find_symbol`, rồi gọi công cụ đó với `parse_config`. Kết quả
xác định vị trí định nghĩa của nó ở dòng 1 và một lệnh gọi ở dòng 6 bên trong
`load_config`dùng một lần. Hãy thử chỉnh sửa `example.py` và chạy lại client.
Khi hoàn tất, chỉ xóa thư mục dùng một lần mà bạn đã tạo.

## Hiểu rõ các giới hạn

- Chọn một thư mục không có nghĩa là tạo hộp cát. Tiến trình máy chủ có các quyền hệ điều hành
  của người dùng đã khởi chạy tiến trình đó. Hãy dùng một thư mục dùng một lần,
  kiểm tra mọi máy chủ trước khi chạy và áp dụng cách ly ở cấp hệ điều hành nếu cần.
- Fixture này chỉ đọc `example.py` và không tạo chỉ mục hay bộ nhớ đệm.
  Các máy chủ tra cứu mã cục bộ khác có thể ghi chỉ mục hoặc bộ nhớ đệm. `git init`
  bản thân nó ghi một `.git` thư mục.
- Client này không kết nối với mô hình. Một client kết nối với mô hình có thể gửi
  các dòng mã nguồn được trả về cho nhà cung cấp. Hãy xem xét dữ liệu và quyền trước khi
  bật tích hợp như vậy; đừng gửi thông tin bí mật.
- Công cụ phân tích cú pháp Python mà không thực thi tệp. Công cụ báo cáo các lệnh gọi tên trực tiếp,
  chứ không phải đồ thị lời gọi đầy đủ hoặc đã được xác minh: bí danh, phương thức,
  lệnh gọi động, lệnh nhập và hành vi lúc chạy cần được phân tích riêng.
  Các lệnh gọi trong decorator và giá trị mặc định của hàm được quy cho hàm bao quanh,
  hoặc phạm vi mô-đun nếu không có hàm bao quanh. Công cụ đọc tối đa 64 KiB
  và từ chối một đường dẫn liên kết tượng trưng `example.py`.

Chạy [các bài kiểm thử Python dùng chung của Mô-đun 03](../../../../tests/python/README.md)
để kiểm thử việc khám phá, các lệnh gọi và xử lý lỗi. Là một ví dụ cộng đồng,
[Sem](https://github.com/Ataraxy-Labs/sem) là một máy chủ tra cứu mã nguồn mở
áp dụng các ý tưởng liên quan cho repository thực tế. Máy chủ này không bắt buộc và cũng không được
bài tập này xác nhận.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->