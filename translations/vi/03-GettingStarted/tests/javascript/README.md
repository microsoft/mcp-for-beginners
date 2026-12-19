# kiểm tra giao thức JavaScript và TypeScript

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Bạn sẽ học được gì

Dùng tài liệu tham khảo tùy chọn, trình độ trung cấp này cùng với
[Kiểm thử và gỡ lỗi](../../08-testing/README.md).
Nội dung này nằm trong ước tính 45–90 phút của bài học đó, chưa tính thời gian thiết lập.
Bạn sẽ chạy các bài kiểm thử mẫu, sau đó kiểm tra xem các máy chủ có phản hồi chính xác
với một ứng dụng khách MCP thực hay không.

## Điều kiện tiên quyết

Hoàn thành [Máy chủ TypeScript đầu tiên](../../01-first-server/solution/typescript/README.md).
Để ôn lại về công cụ, tài nguyên và lời nhắc, hãy xem
[Các khái niệm cốt lõi](../../../01-CoreConcepts/README.md).
Sử dụng Node.js 26.14.0 LTS và npm. Các lệnh bên dưới dùng Bash ((Git Bash trên
Windows) ) từ thư mục gốc của kho lưu trữ. Đọc [Mô-đun 02](../../../02-Security/README.md)
trước khi làm việc với các mẫu xác thực. Các bài kiểm thử không cần thông tin xác thực thực.

## Cách các bước kiểm tra hoạt động

Mỗi mẫu có các phần phụ thuộc riêng. Trình chạy dùng chung nhập SDK 2.4.0
từ mẫu first-server thay vì cài đặt thêm một bản sao. Bộ điều hợp Node
là phiên bản 2.1.2; các mẫu sử dụng tiện ích mở rộng MCP Apps ghim phiên bản 2.0.4.

## Bước 1: Cài đặt và build

Cài đặt đúng các gói được liệt kê trong từng lockfile trước khi build. Thư mục cha
[MCP Apps](../../15-mcp-apps/README.md) cũng build `my-app` trình khởi chạy, vì vậy cả hai
cần được cài gói trước. Chạy khối lệnh này trong Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Bước 2: Kiểm thử từng mẫu riêng lẻ

Chạy các bài kiểm thử riêng của mẫu từ thư mục gốc của kho lưu trữ:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Bước 3: Kiểm thử các máy chủ cùng nhau

Chạy bộ kiểm thử giao thức dùng chung một lần từ thư mục gốc của kho lưu trữ:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Hãy tìm số lỗi bằng không trong phần tóm tắt kiểm thử cuối cùng của Node. Nếu trình chạy báo
thiếu gói SDK hoặc `build/index.js`, hãy kiểm tra lỗi nêu tên mẫu nào
. Hoàn tất cả hai vòng lặp ở bước 1 trước khi chạy lại bước 3.

Trình chạy khởi chạy chín máy chủ sử dụng đầu vào và đầu ra tiêu chuẩn (stdio),
ba đích HTTP và một máy chủ kiểm thử cho MCP Apps. Các ứng dụng khách dùng
`2026-07-28` bản sửa đổi này mà không quay lại phiên bản cũ hơn. Chúng khám phá
các tính năng, liệt kê và gọi công cụ, đồng thời đọc tài nguyên, mẫu và lời nhắc
nếu có. Các bước kiểm tra khác xem xét trực tiếp các thông điệp: ví dụ:
phiên bản không được hỗ trợ sẽ trả về `-32022` và tài nguyên không tồn tại sẽ trả về `-32602`.

Bộ kiểm thử này cũng chuyển mã và thực thi
`02-client/client_example_typescript.ts`thực tế, đồng thời chạy cả ứng dụng khách cơ bản đã được build
độc lập.

Các bước kiểm tra HTTP bao gồm tiêu đề định tuyến, kiểm tra Host và Origin cục bộ,
lỗi xác thực và các bước kiểm tra mã thông báo từ
[Xác thực đơn giản](../../11-simple-auth/README.md):
phạm vi, người dùng, đơn vị phát hành, đối tượng nhận và thời hạn hết hiệu lực. Chúng cũng kiểm tra
việc không có tiêu đề phiên giao thức và xác minh rằng không có
luồng GET độc lập.
Bài thực hành JWT sử dụng tên tệp được cung cấp rõ ràng, không dùng trạng thái kết nối.
Bài thực hành JWT độc lập là bài tập ký mã thông báo, không phải máy chủ MCP.

Các bài kiểm thử ứng dụng khách mô hình mô phỏng nhà cung cấp trong khi chạy máy chủ MCP thực.
Không cần thông tin xác thực đám mây, triển khai hay dịch vụ tính phí.
Việc hiển thị trên trình duyệt, gọi nhà cung cấp trực tiếp, tích hợp trình soạn thảo bên ngoài và
triển khai lên đám mây bằng/container cần được xác minh riêng.

## Inspector

Sử dụng Inspector 2.18.0 với `--protocol-era modern`Nếu registry trả về lỗi 404
cho phiên bản này, hãy build
[bản phát hành chính thức](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
thay vì dùng gói cũ hơn. Các bài kiểm thử SDK không phải là các lần chạy Inspector.

Inspector đơn giản hóa đầu ra được hiển thị. Các bài kiểm thử dùng chung cũng kiểm tra
các trường trong thông điệp giao thức gốc.

## Kiểm tra mức độ hiểu bài

Một bài kiểm thử ứng dụng khách mô hình đạt có nghĩa là nhà cung cấp đang hoạt động của bạn đã được cấu hình phải không?
Không. Phản hồi của mô hình được mô phỏng; ứng dụng khách vẫn gọi một máy chủ
MCP cục bộ thực.

## Tóm tắt và bước tiếp theo

Các bài kiểm thử chuyên biệt kiểm tra từng mẫu riêng lẻ. Bộ kiểm thử dùng chung kiểm tra
các thông điệp mà ứng dụng khách và máy chủ trao đổi. Quay lại phần
[Kiểm thử và gỡ lỗi](../../08-testing/README.md) để lập kế hoạch kiểm thử của riêng bạn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->