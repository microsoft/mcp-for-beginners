# Máy chủ Rust đầu tiên

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mẫu này sử dụng SDK Rust chính thức `rmcp` 3.12.1.

Chạy một máy chủ Rust cục bộ cung cấp công cụ cộng.

## Bạn sẽ học được gì

Khởi chạy máy chủ qua stdio và kiểm tra công cụ của máy chủ.

## Điều kiện tiên quyết

Sử dụng Rust 1.100.1 (edition 2024); xem [rustup](https://rustup.rs/). Các lệnh của Inspector
cũng yêu cầu [Node.js](https://nodejs.org/).
Chạy các lệnh bên dưới từ thư mục này.
Tham khảo [bài học về máy chủ đầu tiên](../../README.md).

## -1- Cài đặt các phần phụ thuộc và xây dựng dự án

```bash
cargo build --locked
```

## -2- Chạy mẫu

```bash
cargo run --locked
```

Máy chủ sử dụng phương thức truyền tải stdio và chờ máy khách trên stdin. Cargo có thể
in thông tin quá trình xây dựng. Nhấn `Ctrl+C` để dừng máy chủ.

## -3- Kiểm tra mẫu

Chạy các bài kiểm tra số học, máy khách SDK chính thức và giao thức thô:

```bash
cargo test --locked
```

Máy khách sử dụng `server/discover`, sau đó gửi phiên bản và các khả năng trong mỗi
yêu cầu `_meta`. Không cần bắt tay khởi tạo. Các bài kiểm tra cũng xác minh
`resultType`, gợi ý bộ nhớ đệm của danh sách và việc từ chối phiên bản giao thức không được hỗ trợ.

### Chuẩn bị MCP Inspector 2.18.0

Các lệnh bên dưới sử dụng CLI được xây dựng từ
[mã nguồn Inspector 2.18.0 chính thức](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Nếu gói npm tương ứng không có trong registry của bạn, hãy xây dựng từ mã nguồn.
Trong một thư mục công cụ riêng, hãy chạy:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

Trong PowerShell, hãy dùng [hướng dẫn xây dựng từ mã nguồn](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
rồi đặt `$env:INSPECTOR_CLI = $inspector`. Hãy dùng `$env:INSPECTOR_CLI` thay cho
bên dưới, và thay mỗi dấu `"$INSPECTOR_CLI"` ở cuối `\` bằng dấu huyền ngược.
Quay lại thư mục mẫu Rust trước khi chạy các lệnh Inspector.
Inspector lọc môi trường của máy chủ. Đối với một bản cài đặt Rust chỉ dùng cho phiên làm việc
hãy chuyển tiếp `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`và
`CARGO_TARGET_DIR` một cách tường minh bằng cách lặp lại tùy chọn `-e KEY=VALUE` trước `--`.

Inspector tự khởi chạy bản sao máy chủ của mình, vì vậy bạn không cần giữ máy chủ
từ bước 2 chạy.

Để liệt kê các công cụ, hãy chạy:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Bạn sẽ thấy công cụ `add` cùng với các tham số `a` và `b` kiểu số.

Để gọi công cụ, hãy chạy:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Nội dung công cụ trả về phải bao gồm `3` và cho biết không có lỗi công cụ.

Inspector hiển thị nội dung công cụ, không phải toàn bộ gói tin trên đường truyền. Các bài kiểm tra giao thức thô riêng biệt
xác minh `resultType: "complete"`. Tùy chọn
`--protocol-era modern` chọn giao thức dựa trên cơ chế khám phá.

## Những gì bạn đã học

Cung cấp một công cụ máy tính có kiểu qua stdio và khám phá công cụ đó bằng một yêu cầu MCP
độc lập hoàn toàn.

## Khắc phục sự cố

Nếu Inspector không thể khởi chạy máy chủ, hãy kiểm tra xem Rust và Cargo đã được cài đặt chưa
và liệu `cargo build --locked` có chạy thành công trong thư mục này hay không.

## Kiểm tra mức độ hiểu bài

Inspector có cần máy chủ từ bước 2 tiếp tục chạy không? Không. Các lệnh Inspector được trình bày
sẽ tự khởi chạy máy chủ của chúng.

## Tóm tắt

Inspector khởi chạy máy chủ và gọi công cụ cộng của máy chủ qua stdio.

## Tiếp theo

Tiếp tục với [máy khách đầu tiên của bạn](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->