# AGENTS.md

## Tổng quan dự án

**MCP for Beginners** là chương trình học mã nguồn mở giúp tìm hiểu Model Context Protocol (MCP) - một khuôn khổ tiêu chuẩn hóa cho các tương tác giữa mô hình AI và ứng dụng khách. Kho lưu trữ này cung cấp tài liệu học tập toàn diện cùng các ví dụ mã thực hành bằng nhiều ngôn ngữ lập trình.

### Công nghệ chính

- **Ngôn ngữ lập trình**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Khung và SDK**: 
  - SDK MCP dạng mô-đun (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, trước đây là FastMCP) cho Python
  - LangChain4j (Java)
- **Cơ sở dữ liệu**: PostgreSQL với tiện ích mở rộng pgvector
- **Nền tảng đám mây**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Công cụ xây dựng**: npm, Maven, pip, Cargo
- **Tài liệu**: Markdown với quy trình dịch tự động sang nhiều ngôn ngữ (hơn 48 ngôn ngữ)

### Kiến trúc

- **13 mô-đun chương trình học (00-12)**: Lộ trình học tuần tự từ kiến thức cơ bản đến chủ đề nâng cao
- **Bài thực hành**: Bài tập thực tế với mã lời giải hoàn chỉnh bằng nhiều ngôn ngữ
- **Dự án mẫu**: Các bản triển khai máy chủ và ứng dụng khách MCP hoạt động được
- **Hệ thống dịch**: Quy trình GitHub Actions tự động hỗ trợ nhiều ngôn ngữ
- **Tài nguyên hình ảnh**: Thư mục hình ảnh tập trung với các phiên bản đã dịch

## Các phiên bản MCP hiện tại

Đã kiểm tra ngày **2026-12-04 (UTC)** theo các nguồn chính thức bên dưới. Đây là
các phiên bản đích để di chuyển, không có nghĩa là mọi ví dụ đã được di chuyển.
Trang giới thiệu thông số kỹ thuật và toàn bộ lịch sử phát hành đã công bố
đều xác định **2026-07-28** là bản sửa đổi ổn định mới nhất. Không nhắm đến
bản nháp hoặc bản ứng viên phát hành.

| Thành phần | Phiên bản đích | Hỗ trợ giao thức hoặc chính sách môi trường chạy | Nguồn chính thức |
|---|---|---|---|
| Thông số kỹ thuật MCP | `2026-07-28` | Bản sửa đổi ổn định hiện tại | [Thông số kỹ thuật](https://modelcontextprotocol.io/specification/2026-07-28), [các bản phát hành](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Sử dụng `MCPServer` API hiện tại và xác minh giao thức đích | [Bản phát hành](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Sử dụng các gói client, server và core dạng mô-đun; không dùng adapter cũ cho ví dụ mới | [Bản phát hành](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node adapter | `2.1.2` | Các bản phát hành adapter có chuỗi phiên bản riêng | [Phiên bản gói SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Xác minh cơ chế khám phá hiện đại và thương lượng theo từng yêu cầu, không chỉ dựa vào phiên bản gói; 2.4.1 (2026-12-04) sửa lỗi tuần tự hóa nội dung có chú thích, ghi các thuộc tính do người dùng xác định có giá trị null và sửa lỗi mã hóa base64 hai lần trong sampling; phần mở rộng Tasks là gói riêng `ModelContextProtocol.Extensions.Tasks` gói 2.4.1 (phụ thuộc phiên bản chính xác) | [Bản phát hành](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Sử dụng `io.modelcontextprotocol.modern`; API cũ không phải mục tiêu | [Bản phát hành](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Chọn `MODERN` một cách tường minh; mặc định cũ không chứng minh sự tuân thủ | [Bản phát hành](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Xác minh hành vi với giao thức đích sau khi di chuyển API | [Bản phát hành](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, nếu cần một giải pháp thay thế bằng Go | `1.9.0` | Hỗ trợ bản sửa đổi đích; không thêm ngôn ngữ khác nếu không có lý do cụ thể cho bài học | [Bản phát hành](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Sử dụng bản phát hành ổn định này, không dùng phiên bản mặc định cũ hơn từ bản sao gói | [Bản phát hành](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Bộ kiểm thử tuân thủ của upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Được ghim trong [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); các lỗi dự kiến được ghi nhận làm mốc trong [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Phiên bản được ghim là bản tiền phát hành: npm `latest` tag (`0.1.16`) có trước `2026-07-28` và không có tập yêu cầu cho phiên bản đó. Hãy ghim lại vào một bản phát hành ổn định khi có bản đáp ứng `2026-07-28` | [Kho lưu trữ kiểm thử tuân thủ](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Đã kiểm tra bản LTS mới nhất; dùng cùng phiên bản mục tiêu trong hướng dẫn mẫu và CI | [Danh mục bản phát hành](https://nodejs.org/dist/index.json) |
| SDK .NET / môi trường chạy | `10.0.404` / `10.0.15` | Kênh LTS đang hoạt động hiện tại; nhắm đến `net10.0` | [Siêu dữ liệu bản phát hành](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Dòng Java LTS mới nhất là 25 | [Các dòng LTS](https://api.adoptium.net/v3/info/available_releases), [bản phát hành](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Bản phát hành CPython được hỗ trợ, chọn để xác thực mẫu có thể tái lập; không khẳng định 3.13 là bản phát hành phụ mới nhất | [Các bản phát hành Windows](https://www.python.org/downloads/windows/), [bản phát hành](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Đã kiểm tra trình biên dịch ổn định hiện tại | [Tệp kê khai kênh ổn định](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Mỗi bài học hiện tại và README mẫu phải nêu rõ:

> Bài học này nhắm đến [Thông số kỹ thuật MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng [nhật ký thay đổi của bản sửa đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
làm danh sách kiểm tra di chuyển. Chỉ nâng cấp SDK là chưa đủ: hãy kiểm thử
`server/discover`, siêu dữ liệu yêu cầu, `resultType`, lỗi phiên bản và từng
tính năng mà mẫu cung cấp. Hãy nâng cấp hoặc thay thế các mẫu thay vì trình bày
hành vi giao thức cũ như hiện hành. Công khai các trở ngại không thể tránh khỏi và
đánh dấu các kiểm tra chưa thực hiện là **CHƯA XÁC MINH** kèm lý do.

Một lệnh gọi thành công trong MCP Inspector, khôi phục gói thành công và một
tình huống kiểm thử upstream thành công là câu trả lời cho ba câu hỏi khác nhau: “đối tác này có phản hồi lệnh gọi này không?”, “các gói này có phân giải được không?” và “bản triển khai này có đáp ứng các bước kiểm tra của tình huống này không?”. Đừng xem cái này là bằng chứng cho cái kia.
các gói này có phân giải được không?” và “bản triển khai này có đáp ứng các bước kiểm tra của tình huống này không?”. Đừng xem cái này là bằng chứng cho cái kia.
cho cái kia.
cho cái kia.

**Lịch sử kiểm tra:** Các lần kiểm tra và phân tích khoảng trống trước đây, có ghi ngày tháng, vẫn được lưu lại
để tiện truy xuất nguồn gốc. Khi một cuộc kiểm tra mới hơn hoặc bảng này không đồng nhất với tài liệu cũ, nguồn có ngày mới hơn sẽ thay thế nguồn cũ. Hãy nói rõ điều này khi cập nhật trang trích dẫn cuộc kiểm tra cũ, thay vì xóa bản ghi trước đó.
Hãy nói rõ điều này khi cập nhật trang trích dẫn cuộc kiểm tra cũ, thay vì xóa bản ghi trước đó.
thay vì xóa bản ghi trước đó.

## Lệnh thiết lập

Đây là kho lưu trữ tập trung vào tài liệu. Phần lớn thao tác thiết lập được thực hiện trong từng dự án mẫu và bài thực hành.

### Thiết lập kho lưu trữ

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Làm việc với các dự án mẫu

Các dự án mẫu nằm trong:
- `03-GettingStarted/samples/` Ví dụ theo từng ngôn ngữ
- `03-GettingStarted/01-first-server/solution/` Các bản triển khai máy chủ đầu tiên
- `03-GettingStarted/02-client/solution/` Các bản triển khai ứng dụng khách
- `11-MCPServerHandsOnLabs/` Các bài thực hành tích hợp cơ sở dữ liệu toàn diện

Mỗi dự án mẫu có hướng dẫn thiết lập riêng:

#### TypeScript/Các dự án JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Các dự án Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Các dự án Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Quy trình phát triển

### Mức độ sẵn sàng cho MCP 7-28

#### Danh sách kiểm tra mức độ sẵn sàng của kho lưu trữ

- [x] **Thông tin rõ ràng cho cộng tác viên mới**: Tệp này xác định mục đích của kho lưu trữ,
  cấu trúc, quy tắc đóng góp và các đường dẫn thiết lập mẫu.
- [x] **Các lệnh build/test/lint với các cờ chính xác**:
  - Kiểm tra lint tài liệu kho lưu trữ:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Kiểm tra mẫu liên kết trong tài liệu kho lưu trữ:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Xác thực mẫu TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Xác thực mẫu Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Xác thực mẫu Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Một quy trình thực tế có thể trở thành công cụ MCP**:
  `validate_curriculum_change`
- [x] **Đầu vào/và đầu ra được nêu rõ** (xem thông số bên dưới).
- [x] **Quyền và các trường hợp lỗi được ghi lại** (xem thông số bên dưới).
- [x] **Khả năng kiểm thử trong CI được nêu rõ** (các lệnh có tính xác định,
  mã thoát và đầu ra có thể đọc bằng máy).

#### Quy trình công cụ MCP đề xuất: `validate_curriculum_change`

##### Mục tiêu

Xác thực các thay đổi trong tài liệu chương trình học và tình trạng
hoạt động của mã mẫu đại diện trước khi hợp nhất.

##### Đầu vào

- `changed_paths: string[]` (bắt buộc) - đường dẫn tương đối đã thay đổi trong PR.
- `run_docs_lint: boolean` (mặc định `true`)
- `run_links_audit: boolean` (mặc định `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (mặc định là tất cả `false`)

##### Đầu ra

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Quyền

- Đọc tệp trong không gian làm việc và ghi các tạo phẩm do công cụ tạo ra (ví dụ như báo cáo
  nhật ký kiểm thử) chỉ; không ghi vào `translations/` hoặc
  `translated_images/`.
- Thực thi các lệnh shell cục bộ.
- Chỉ cho phép truy cập mạng khi cần khôi phục gói (`npm ci`,
  `python -m pip install`, `mvn` phân giải phần phụ thuộc).
- Không được phép đẩy lên, hợp nhất hoặc sửa đổi `translations/` hoặc
  `translated_images/`.

##### Các trường hợp lỗi

- `E_NO_INPUT_PATHS`: `changed_paths` rỗng.
- `E_INVALID_PATH`: đường dẫn đầu vào nằm ngoài thư mục gốc của kho lưu trữ.
- `E_LINT_FAILED`: lệnh lint Markdown trả về mã khác 0.
- `E_LINK_AUDIT_FAILED`: lệnh kiểm tra liên kết trả về mã khác 0.
- `E_SAMPLE_TEST_FAILED`: kiểm thử mẫu/build trả về mã khác 0.
- `E_TIMEOUT`: lệnh vượt quá thời gian chờ đã cấu hình.

##### Hợp đồng CI đề xuất

Để tự động hóa việc xác thực, hãy cấu hình một công việc CI để:

- Kích hoạt trên các pull request có thay đổi `*.md`, mã mẫu hoặc tệp này.
- Chạy chính xác các lệnh được liệt kê ở trên.
- Lưu nhật ký làm tạo phẩm.
- Đánh dấu công việc thất bại nếu có bất kỳ mã thoát nào khác 0.

#### Nếu bạn phát hành máy chủ MCP từ kho lưu trữ này

- [ ] Đọc MCP cuối cùng `2026-07-28` nhật ký thay đổi:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Xác minh rằng bản phát hành SDK đã chọn hỗ trợ MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Loại bỏ các giả định về phiên và bắt tay; xem mỗi yêu cầu là
  độc lập:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Gửi `Mcp-Method` và `Mcp-Name` các header cho yêu cầu HTTP thô:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Trả về Invalid Params (`-32602`) khi thiếu tài nguyên.
- [ ] Di chuyển Roots, Sampling, Logging và Dynamic Client Registration đã lỗi thời
  sang phiên bản mới:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Dùng phần mở rộng Tasks thay cho API lõi thử nghiệm trước đây:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Rà soát việc cấp quyền để tăng cường OAuth và OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Cấu trúc tài liệu

- **Các mô-đun 00-12**: Nội dung chương trình học cốt lõi theo thứ tự tuần tự (mô-đun 12 là `12-tooling`)
- **bản dịch/**: Các phiên bản theo từng ngôn ngữ (được tạo tự động, không chỉnh sửa trực tiếp)
- **translated_images/**: Các phiên bản hình ảnh đã bản địa hóa (được tạo tự động)
- **hình ảnh/**: Hình ảnh và sơ đồ nguồn

### Chỉnh sửa tài liệu

1. Chỉ chỉnh sửa các tệp Markdown tiếng Anh trong thư mục mô-đun gốc (00-12)
2. Cập nhật hình ảnh trong thư mục `images/` nếu cần
3. GitHub Action co-op-translator sẽ tự động tạo bản dịch
4. Bản dịch được tạo lại khi đẩy lên nhánh main

### Làm việc với bản dịch

- **Dịch tự động**: Quy trình GitHub Actions xử lý toàn bộ bản dịch
- **KHÔNG chỉnh sửa thủ công** các tệp trong thư mục `translations/` directory
- Siêu dữ liệu bản dịch được nhúng trong mỗi tệp đã dịch
- Các ngôn ngữ được hỗ trợ: hơn 48 ngôn ngữ, bao gồm tiếng Ả Rập, tiếng Trung, tiếng Pháp, tiếng Đức, tiếng Hindi, tiếng Nhật, tiếng Hàn, tiếng Bồ Đào Nha, tiếng Nga, tiếng Tây Ban Nha và nhiều ngôn ngữ khác

## Hướng dẫn kiểm thử

### Xác thực tài liệu

Vì đây chủ yếu là kho lưu trữ tài liệu, việc kiểm thử tập trung vào:

1. **Kiểm tra mẫu liên kết**: Liệt kê liên kết Markdown để xem xét

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Xác thực mẫu mã**: Kiểm tra để bảo đảm các ví dụ mã biên dịch được/chạy

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Kiểm tra cú pháp Markdown**: Kiểm tra tính nhất quán về định dạng

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Kiểm thử dự án mẫu

Mỗi mẫu theo từng ngôn ngữ đều có phương pháp kiểm thử riêng:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Hướng dẫn về phong cách viết mã

### Phong cách tài liệu

- Sử dụng ngôn ngữ rõ ràng, thân thiện với người mới bắt đầu
- Đưa vào ví dụ mã bằng nhiều ngôn ngữ khi phù hợp
- Tuân thủ các phương pháp hay nhất về Markdown:
  - Sử dụng tiêu đề kiểu ATX (`#` cú pháp)
  - Sử dụng khối mã có hàng rào và chỉ định ngôn ngữ
  - Thêm văn bản thay thế mô tả cho hình ảnh
  - Giữ độ dài dòng ở mức hợp lý (không có giới hạn cứng, nhưng hãy cân nhắc cho phù hợp)

### Phong cách mẫu mã

#### TypeScript/JavaScript
- Sử dụng ES modules (`import`/`export`)
- Tuân theo các quy ước strict mode của TypeScript
- Thêm chú thích kiểu
- Nhắm đến ES2022

#### Python
- Tuân theo hướng dẫn phong cách PEP 8
- Sử dụng gợi ý kiểu khi phù hợp
- Thêm docstring cho hàm và lớp
- Sử dụng các tính năng Python hiện đại (3.10 trở lên, phiên bản tối thiểu được `mcp` SDK hỗ trợ)

#### Java
- Tuân theo các quy ước của Spring Boot
- Sử dụng các tính năng của Java 21
- Tuân theo cấu trúc dự án Maven tiêu chuẩn
- Thêm chú thích Javadoc

### Tổ chức tệp

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Xây dựng và triển khai

### Triển khai tài liệu

Kho lưu trữ sử dụng GitHub Pages hoặc dịch vụ tương tự để lưu trữ tài liệu (nếu phù hợp). Các thay đổi trên nhánh chính sẽ kích hoạt:

1. Quy trình dịch (`.github/workflows/co-op-translator.yml`)
2. Dịch tự động tất cả tệp Markdown tiếng Anh
3. Bản địa hóa hình ảnh khi cần

### Không cần quy trình xây dựng

Kho lưu trữ này chủ yếu chứa tài liệu Markdown. Không cần biên dịch hay xây dựng đối với nội dung chương trình học cốt lõi.

### Triển khai dự án mẫu

Các dự án mẫu riêng lẻ có thể có hướng dẫn triển khai:
- Xem `03-GettingStarted/09-deployment/` để biết hướng dẫn triển khai máy chủ MCP
- Ví dụ triển khai Azure Container Apps trong `11-MCPServerHandsOnLabs/`

## Hướng dẫn đóng góp

### Quy trình gửi yêu cầu kéo

1. **Fork và sao chép**: Fork kho lưu trữ và sao chép bản fork về máy của bạn
2. **Tạo nhánh**: Sử dụng tên nhánh mang tính mô tả (ví dụ: `fix/typo-module-3`, `add/python-example`)
3. **Thực hiện thay đổi**: Chỉ chỉnh sửa các tệp Markdown tiếng Anh (không chỉnh sửa bản dịch)
4. **Kiểm tra cục bộ**: Xác minh Markdown hiển thị chính xác
5. **Gửi PR**: Dùng tiêu đề và phần mô tả PR rõ ràng
6. **CLA**: Ký Thỏa thuận Cấp phép Đóng góp viên của Microsoft khi được nhắc

### Định dạng tiêu đề PR

Sử dụng tiêu đề rõ ràng, mang tính mô tả:
- `[Module XX] Brief description` cho các thay đổi dành riêng cho mô-đun
- `[Samples] Description` cho các thay đổi về mã mẫu
- `[Docs] Description` cho các cập nhật tài liệu nói chung

### Nội dung nên đóng góp

- Sửa lỗi trong tài liệu hoặc mẫu mã
- Thêm ví dụ mã bằng các ngôn ngữ khác
- Làm rõ và cải thiện nội dung hiện có
- Thêm nghiên cứu tình huống hoặc ví dụ thực tế
- Báo cáo vấn đề về nội dung chưa rõ ràng hoặc không chính xác

### Những điều KHÔNG nên làm

- Không chỉnh sửa trực tiếp các tệp trong `translations/` thư mục
- Không chỉnh sửa `translated_images/` thư mục
- Không thêm tệp nhị phân lớn nếu chưa thảo luận
- Không thay đổi các tệp quy trình dịch nếu chưa phối hợp

## Ghi chú bổ sung

### Bảo trì kho lưu trữ

- **Nhật ký thay đổi**: Tất cả thay đổi đáng kể đều được ghi lại trong `changelog.md`
- **Hướng dẫn học tập**: Sử dụng `study_guide.md` để xem tổng quan điều hướng chương trình học
- **Mẫu issue**: Sử dụng mẫu issue của GitHub để báo lỗi và yêu cầu tính năng
- **Quy tắc ứng xử**: Tất cả người đóng góp phải tuân thủ Quy tắc ứng xử về nguồn mở của Microsoft

### Lộ trình học tập

Thực hiện các mô-đun theo thứ tự (00-12) để học tập hiệu quả nhất:
1. **00-02**: Kiến thức nền tảng (Giới thiệu, Khái niệm cốt lõi, Bảo mật)
2. **03**: Bắt đầu với phần triển khai thực hành
3. **04-05**: Triển khai thực tế và các chủ đề nâng cao
4. **06-10**: Cộng đồng, phương pháp hay nhất và ứng dụng thực tế
5. **11**: Các bài thực hành tích hợp cơ sở dữ liệu toàn diện (13 bài thực hành theo trình tự)
6. **12**: Công cụ phát triển MCP

### Tài nguyên hỗ trợ

- **Tài liệu**: https://modelcontextprotocol.io/
- **Đặc tả**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Cộng đồng và thảo luận**: [Discord của Microsoft Foundry](https://aka.ms/foundry/discord)
- **Các khóa học liên quan**: Xem README.md để biết các lộ trình học tập khác của Microsoft

### Khắc phục sự cố thường gặp

**H: PR của tôi không vượt qua bước kiểm tra bản dịch**
Đ: Đảm bảo bạn chỉ chỉnh sửa các tệp Markdown tiếng Anh trong thư mục mô-đun gốc, không chỉnh sửa các phiên bản đã dịch.

**H: Làm cách nào để thêm ngôn ngữ mới??**
Đ: Hỗ trợ ngôn ngữ được quản lý thông qua quy trình co-op-translator. Hãy mở issue để thảo luận về việc thêm ngôn ngữ mới.

**H: Các mẫu mã không hoạt động**
Đ: Đảm bảo bạn đã làm theo hướng dẫn thiết lập trong README của mẫu tương ứng. Kiểm tra để chắc chắn bạn đã cài đặt đúng phiên bản các phần phụ thuộc.

**H: Hình ảnh không hiển thị**
Đ: Xác minh đường dẫn hình ảnh là đường dẫn tương đối và sử dụng dấu gạch chéo xuôi. Hình ảnh phải nằm trong thư mục `images/` hoặc `translated_images/` đối với các phiên bản đã bản địa hóa.

### Lưu ý về hiệu năng

- Quy trình dịch có thể mất vài phút để hoàn tất
- Nên tối ưu hóa hình ảnh lớn trước khi commit
- Giữ cho từng tệp Markdown tập trung vào chủ đề và có kích thước hợp lý
- Sử dụng liên kết tương đối để tăng khả năng di chuyển

### Quản trị dự án

Dự án này tuân theo các thông lệ nguồn mở của Microsoft:
- Giấy phép MIT áp dụng cho mã và tài liệu
- Quy tắc ứng xử về nguồn mở của Microsoft
- Yêu cầu CLA đối với các đóng góp
- Vấn đề bảo mật: Làm theo hướng dẫn trong SECURITY.md
- Hỗ trợ: Xem SUPPORT.md để biết các tài nguyên trợ giúp

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->