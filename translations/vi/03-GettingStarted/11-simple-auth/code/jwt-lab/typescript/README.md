# Tìm hiểu về các claim JWT được ký trong TypeScript

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bài thực hành cục bộ này ký và xác minh một Mã thông báo web JSON (JWT) bằng một
bí mật dùng cho mục đích giảng dạy cố định. Bài này không khởi chạy máy chủ MCP hay triển khai OAuth. Đừng dùng
bí mật này hoặc các token được tạo ra để xác thực thực tế.

## Bạn sẽ học được gì

Ký một JWT và kiểm tra các claim được trả về sau khi xác minh.

## Điều kiện tiên quyết

Sử dụng Node.js 26.14.0 LTS và xem lại
[bài học về xác thực](../../../README.md) trước tiên. Trong thư mục này,
hãy cài đặt các phần phụ thuộc đã khóa phiên bản:

```sh
npm ci
```

## Chạy mã

```sh
npm run build
```

```sh
npm start
```

Kết quả bao gồm một token được tạo và các claim đã giải mã. Thời điểm phát hành và hết hạn
có thể thay đổi. Nếu xác minh thất bại, hãy xem lỗi mà chương trình in ra; đừng
chia sẻ thông tin xác thực hoặc token thật khi cần trợ giúp.

## Các khái niệm

JWT chứa các claim, chẳng hạn như chủ thể và thời điểm hết hạn. Chữ ký giúp phát hiện
các thay đổi đối với những claim đó; ký token không đồng nghĩa với triển khai đăng nhập OAuth.

## Kiểm tra mức độ hiểu bài

Bạn có nên dùng bí mật cố định trong bài thực hành này để xác thực thực tế không? Không. Nó
chỉ là một giá trị dùng để giảng dạy.

## Tóm tắt

Ví dụ này ký và xác minh một token dùng cho mục đích giảng dạy bằng bí mật dùng chung.

## Tiếp theo

Tìm hiểu [giải pháp ủy quyền JWT cục bộ](../../../solution/typescript/README.md),
giải pháp này dùng một bí mật được tạo tự động và kiểm tra phạm vi ủy quyền.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->