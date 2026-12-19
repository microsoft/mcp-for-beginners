# Giới thiệu về Model Context Protocol (MCP)

[![Video tùy chọn: giới thiệu về Model Context Protocol](../../../translated_images/vi/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video là tùy chọn; bài học bằng văn bản này có đầy đủ thông tin bạn cần.
Video có phụ đề tự động bằng tiếng Anh, nhưng độ chính xác của phụ đề chưa được
xác minh. Nội dung có thể mô tả một phiên bản giao thức cũ hơn.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Trước khi trả lời, trợ lý AI có thể cần tra cứu tài liệu hoặc tính toán kết quả.
Ứng dụng của nó kết nối với những chức năng này như thế nào mà không cần
xây dựng một tích hợp riêng cho từng chức năng? MCP cung cấp một cách thức chung để
ứng dụng giao tiếp với phần mềm cung cấp các chức năng đó.

**Thời lượng ước tính:** 20–40 phút để tìm hiểu các khái niệm, chưa tính thời gian thiết lập. Không cần
cài đặt, tài khoản, khóa API hay kinh nghiệm lập trình để đọc
bài học hoặc hoàn thành bài tập suy nghĩ. Biết sử dụng trợ lý AI
sẽ hữu ích nhưng không bắt buộc. Phần thực hành cục bộ tùy chọn ở cuối mất thêm
45–90 phút, chưa tính thời gian tải gói xuống.

## Mục tiêu học tập

Sau bài học này, bạn sẽ có thể:

- Giải thích MCP kết nối những gì và vì sao giao thức chung lại hữu ích.
- Xác định host, client, server và model trong một tương tác đơn giản.
- Phân biệt tools, resources và prompts.
- Mô tả vai trò của quyền và sự chấp thuận của người dùng trong một yêu cầu gọi tool.

## Model Context Protocol là gì?

Model Context Protocol **Model Context Protocol (MCP)** là một **giao thức mở** mà qua đó các ứng dụng AI
kết nối với dữ liệu và hoạt động. Một **giao thức** là tập hợp các quy tắc
để trao đổi thông điệp. Một **mô hình ngôn ngữ lớn (LLM)** là mô hình được huấn luyện
để hiểu và tạo ngôn ngữ. Một **tool** là một thao tác mà ứng dụng
có thể yêu cầu, chẳng hạn như tìm kiếm hoặc tính toán. MCP **server** là một chương trình
cung cấp tools hoặc dữ liệu. MCP **client** là một phần của ứng dụng
gửi yêu cầu đến server. Giao diện lập trình ứng dụng (API) là một
cách để phần mềm yêu cầu chức năng của một thành phần khác. LLM có thể
đề xuất một hành động, nhưng ứng dụng quyết định có thực hiện hành động đó hay không và sẽ chia sẻ những
kết quả nào với model.

---

## Vì sao giao thức chung lại quan trọng

Khi các ứng dụng AI phát triển, giao thức chung có thể giúp việc xây dựng,
thay đổi và tái sử dụng các tích hợp trở nên dễ dàng hơn. MCP hỗ trợ điều này bằng cách:

- Cung cấp giao diện chung giữa client của ứng dụng và server
- Giảm các giải pháp tùy chỉnh riêng lẻ, dễ hỏng
- Cho phép tái sử dụng các server tương thích trên nhiều ứng dụng host khác nhau

Theo dõi
[kho lưu trữ MCP chính thức](https://github.com/modelcontextprotocol/modelcontextprotocol)
để biết các thay đổi về giao thức và quản trị. Giao thức mở không đảm bảo
mọi bản triển khai đều hỗ trợ cùng một phiên bản hoặc các tính năng tùy chọn giống nhau.

## MCP giảm công việc tích hợp lặp lại như thế nào

Nếu không có giao thức chung, ứng dụng có thể cần một tích hợp riêng
cho từng tool hoặc nguồn dữ liệu. MCP thay thế một phần công việc lặp lại đó bằng
các thông điệp chung. Mỗi server vẫn cần tích hợp riêng với dịch vụ
mà nó cung cấp, và khả năng tương thích cũng như việc bảo trì vẫn rất quan trọng.

### Lợi ích của giao thức chung

| Lợi ích | Mô tả |
| --- | --- |
| Khả năng tương thích | Cách thức chung để các ứng dụng khác nhau giao tiếp |
| Tính nhất quán | Định dạng thông điệp chung |
| Khả năng tái sử dụng | Có thể chia sẻ server với các host được phép sử dụng chúng |
| Tốc độ phát triển | Thư viện dùng chung giúp giảm công việc tích hợp lặp lại |

---

## Kiến trúc MCP

MCP tuân theo **mô hình client-server**, trong đó:

- **MCP host** là các ứng dụng, chẳng hạn như trình chỉnh sửa mã hoặc trợ lý, điều phối
  quyền truy cập model, tương tác với người dùng và quyền hạn. Host có thể dùng model
  cục bộ hoặc model từ nhà cung cấp từ xa.
- **MCP client** là các thành phần giao thức bên trong host, gửi yêu cầu đến
  MCP server.
- **MCP server** cung cấp tools, resources, prompts và các tính năng giao thức khác.

### Server có thể cung cấp những gì

- **Resources** – Dữ liệu mà client có thể đọc, chẳng hạn như tài liệu.
- **Prompts** – Mẫu thông điệp có thể tái sử dụng, giúp người dùng hoặc ứng dụng
  định hướng cho model.
- **Tools** – Các thao tác mà client có thể yêu cầu, chẳng hạn như tìm kiếm hoặc tính toán.

Không cần biết các chi tiết giao thức tùy chọn sau đây để hoàn thành bài tập:

- **Thông tin đầu vào bổ sung** – Nếu server cần thêm thông tin để hoàn tất một
  thao tác, nó có thể yêu cầu host lấy thông tin đó. Host có thể hỏi
  người dùng, kiểm tra các quy tắc của mình và gửi yêu cầu mới kèm câu trả lời đã được chấp thuận.
- **Sampling** – Một tính năng cũ cho phép server yêu cầu host sử dụng
  model của nó. Sampling đã bị phản đối (không còn được khuyến nghị cho các bản triển khai mới
  trong MCP) MCP `2026-07-28`. Server mới không nên sử dụng Sampling.
  Server cần model có thể dùng một kết nối riêng đã được chấp thuận tới
  dịch vụ cung cấp model. MCP không chạy model.
- **Roots** – Một tính năng cũ để chia sẻ các vị trí trong hệ thống tệp với server.
  Roots đã bị phản đối (không còn được khuyến nghị cho các bản triển khai mới) trong MCP
  `2026-07-28`. Thay vào đó, hãy dùng dữ liệu đầu vào của tool, mã định danh resource hoặc cấu hình server
  đáng tin cậy.

### Thông điệp được truyền đi như thế nào

MCP quy định cả thông điệp lẫn cách thức truyền tải chúng:

- **Thông điệp**: MCP sử dụng JSON-RPC 2.0, một cách thức phổ biến để phần mềm gửi
  yêu cầu và phản hồi.
- **Phương thức truyền tải**: Đầu vào và đầu ra tiêu chuẩn (stdio) cho phép host giao tiếp
  với một chương trình cục bộ. Streamable HTTP kết nối với server qua HTTP;
  server có thể chạy trên cùng máy tính hoặc một máy khác. Nó có thể sử dụng
  server-sent events (SSE) để gửi phản hồi theo từng phần khi chúng sẵn sàng. Phương thức truyền tải HTTP+SSE cũ hơn
  đã bị phản đối (không còn được khuyến nghị cho các bản triển khai mới).

Bạn chưa cần ghi nhớ chi tiết thông điệp. Trong MCP `2026-07-28`, mỗi
yêu cầu có chứa thông tin về giao thức và client trong siêu dữ liệu (thông tin bổ sung
được đính kèm vào yêu cầu). Server có thể cho client biết những
tính năng mà nó hỗ trợ. Nếu phiên bản giao thức của chúng không tương thích, server
sẽ trả về lỗi. Ứng dụng vẫn chịu trách nhiệm theo dõi trạng thái của chính mình
và quyết định ai được phép thực hiện từng hành động.

---

## Cách một yêu cầu MCP hoạt động

Ví dụ, trợ lý có thể dùng server máy tính để trả lời câu hỏi:

1. Người dùng đặt câu hỏi cho host. Host kiểm tra các tính năng server
   cung cấp và liệt kê những tool hiện có thông qua MCP client của mình.
2. Model nhận ngữ cảnh được phép cùng mô tả các tool và có thể đề xuất
   một lệnh gọi tool.
3. Host kiểm tra các quy tắc về hành động được phép, lấy mọi phê duyệt cần thiết,
   rồi gửi lệnh gọi thông qua client. Server cũng tự kiểm tra
   xem yêu cầu có được phép hay không.
4. Server thực hiện thao tác và trả kết quả về cho host. Host
   có thể chia sẻ kết quả với model, sau đó hiển thị câu trả lời cho người dùng.

Sơ đồ sau cũng cho thấy một server thứ hai tùy chọn. Host
giao tiếp với model riêng biệt với các MCP client của mình.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Mô tả bằng văn bản:** Ứng dụng giao tiếp riêng với model AI. Ứng dụng
dùng một MCP client để giao tiếp với server máy tính cục bộ và một MCP client khác
để giao tiếp với server tìm kiếm từ xa. Người dùng gửi câu hỏi cho ứng dụng
và nhận câu trả lời từ ứng dụng.

## Sau này hãy xây dựng server

MCP server cho phép ứng dụng AI sử dụng thêm tools và dữ liệu.

Sau bài học về các khái niệm cốt lõi, các bài học bắt đầu sẽ hướng dẫn bạn
xây dựng server và client. Bộ công cụ phát triển phần mềm (SDK) cung cấp
thư viện và ví dụ để làm việc với MCP:

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Bài học [server đầu tiên](../03-GettingStarted/01-first-server/README.md) là
điểm bắt đầu thực hành sau khi học các khái niệm cốt lõi. Các
[bản triển khai thực tế](../04-PracticalImplementation/README.md) là
tài liệu tham khảo tùy chọn ở giai đoạn sau. Hãy làm theo hướng dẫn thiết lập và tương thích của từng bài; chỉ riêng phiên bản SDK không đảm bảo khả năng tương thích giao thức.
;

## Các trường hợp sử dụng MCP

MCP cho phép ứng dụng AI sử dụng nhiều tools và dữ liệu khác nhau:

| Ứng dụng | Mô tả |
| --- | --- |
| Thông tin doanh nghiệp | Tìm thông tin trong các hệ thống doanh nghiệp được phê duyệt |
| Tác vụ nhiều bước | Kết hợp các tool được cho phép để hoàn thành một tác vụ |
| Ứng dụng văn bản, hình ảnh và âm thanh | Làm việc với các loại nội dung được hỗ trợ |
| Dữ liệu hiện tại | Truy xuất thông tin mới từ nguồn dữ liệu |

### Giao diện chung, không phải API của model

Phép so sánh với USB-C hữu ích để hiểu về giao diện chung, nhưng có
giới hạn. MCP chuẩn hóa giao tiếp giữa client của ứng dụng và server,
chứ không quy định cách mô hình ngôn ngữ tạo câu trả lời hay cách mọi dịch vụ hoạt động. Server
vẫn cần mã để kết nối với nguồn dữ liệu của nó, còn host vẫn cần
kết nối với mô hình ngôn ngữ, kiểm tra quyền và hỗ trợ cùng phiên bản MCP
với các server của mình.

Một server có thể cung cấp nhiều tool. Mỗi tool có tên, mô tả và
lược đồ đầu vào (mô tả thông tin mà tool cần). Một
client tương thích có thể liệt kê các tool và yêu cầu server chạy một tool. Tool là một
thao tác do server cung cấp, không phải tên gọi khác của server.

### Truy cập thông tin

Server cũng có thể cung cấp thông tin cho ứng dụng. Ví dụ, một
server có thể cho phép ứng dụng tìm tài liệu trong thư viện của công ty. Một server khác
có thể cung cấp tools để gửi email hoặc cập nhật hồ sơ. Client có thể đọc
tài liệu dưới dạng resource hoặc yêu cầu server chạy tool tìm kiếm; resources và
tools là các tính năng khác nhau.

Sau khi server được thiết lập và phê duyệt để sử dụng, host có thể tìm hiểu những
tính năng mà server cung cấp, rồi liệt kê các tool hoặc resource được phép thông qua một
định dạng tiêu chuẩn. Có thể vẫn cần cấu hình, thông tin đăng nhập, sự chấp thuận của người dùng hoặc model được hỗ trợ.
Mô tả và nội dung được trả về là dữ liệu không đáng tin cậy, không phải
quyền ghi đè các quy tắc của host.

Sơ đồ sau cho thấy ứng dụng dùng hai server để xử lý các loại
thông tin và thao tác khác nhau.

### Ví dụ: ứng dụng với hai server

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Mô tả bằng văn bản:** Người dùng đặt câu hỏi cho ứng dụng. Ứng dụng
dùng một kết nối model để giao tiếp với model AI và các MCP client riêng biệt để kết nối với hai
server. Mỗi server có thể cung cấp thông tin và tools. Ứng dụng
kiểm soát những kết quả nào được chia sẻ với model.

Host kết hợp các tool và dữ liệu được phép từ nhiều server. MCP không
tự động kết nối các server với nhau. Một server cũng có thể dùng MCP
client để kết nối với server khác, nhưng việc đó cần thiết lập riêng,
thông tin đăng nhập, quyền và các bước kiểm tra bảo mật.

Kết hợp các server không có nghĩa là kết hợp quyền của chúng. Chỉ cấp cho mỗi kết nối quyền truy cập cần thiết.
Không bao giờ chuyển mã thông báo truy cập của một dịch vụ (một thông tin xác thực
chứng minh quyền truy cập) cho dịch vụ khác.

### Tùy chọn: yêu cầu thêm thông tin trong khi gọi tool

Ví dụ tùy chọn này mở rộng phần về tính năng cung cấp thêm thông tin ở trên. Nếu
server không thể hoàn tất thao tác khi thiếu thông tin, nó sẽ yêu cầu host
cung cấp thông tin đó. Host quyết định có hỏi người dùng hay không và câu trả lời
có được phép hay không. Sau đó, host gửi yêu cầu mới đến server. Server trả
kết quả về cho host, rồi host quyết định sẽ chia sẻ thông tin nào với model.

## Lợi ích và giới hạn trong thực tế

MCP có thể giúp ứng dụng:

- **Tìm thông tin mới nhất**: Model có thể dùng thông tin từ một nguồn nằm ngoài
  dữ liệu huấn luyện của chúng.
- **Sử dụng các thao tác chuyên biệt**: Model có thể yêu cầu tool thực hiện những tác vụ mà chúng không thể
  tự mình làm được.
- **Sử dụng ngữ cảnh bổ sung**: Thông tin truy xuất được có thể giúp trả lời câu hỏi,
  nhưng có thể không đầy đủ, không chính xác hoặc chứa nội dung độc hại nên cần được kiểm tra.
- **Kiểm soát dữ liệu được chia sẻ**: Host có thể hạn chế dữ liệu được gửi đến model.
  Chỉ riêng MCP không đảm bảo quyền riêng tư hoặc ngăn dữ liệu nhạy cảm lọt vào
  prompt, nhật ký hoặc kết quả của tool

## Thực hành tùy chọn: chạy server máy tính cục bộ

Bài tập suy nghĩ bên dưới không cần phần mềm. Nếu muốn xem MCP
client giao tiếp với server thực, hãy chạy bài kiểm thử máy tính Python trong kho lưu trữ.
Bài kiểm thử khởi chạy server dưới dạng một tiến trình cục bộ, kiểm tra khả năng
hỗ trợ giao thức và gọi các tool máy tính của server qua đầu vào và đầu ra tiêu chuẩn
(stdio). Bài kiểm thử không gọi dịch vụ đám mây và không cần khóa API. Mã nguồn
server và các bài kiểm thử nằm trong
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Yêu cầu:** Bản sao cục bộ của kho lưu trữ này, CPython 3.13.17 và kết nối
Internet để tải các gói xuống. Tải xuống và giải nén kho lưu trữ,
hoặc dùng bản sao đã có sẵn. Trong các lệnh này, thư mục gốc của kho lưu trữ là
thư mục chứa `03-GettingStarted`; hãy bắt đầu tại đó. Ví dụ này ghim phiên bản Python
MCP SDK ở mức 2.3.0. Các lệnh này tạo môi trường ảo bên trong
thư mục ví dụ, do đó các gói sẽ không được cài vào Python của hệ thống. Bạn
không cần kích hoạt môi trường hoặc tự khởi chạy server.

1. Chuyển đến thư mục ví dụ và kiểm tra Python đã được cài đặt chưa. Lệnh
   kiểm tra phiên bản sẽ cho kết quả `Python 3.13.17`.
2. Tạo môi trường biệt lập, cài đặt các phần phụ thuộc của ví dụ và bài kiểm thử,
   rồi chạy bài kiểm thử.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS và Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Kết quả mong đợi:** Pytest sẽ báo `1 passed`. Bài kiểm thử xác nhận rằng
client phát hiện server hỗ trợ MCP `2026-07-28`, sau đó gọi các
các công cụ máy tính để kiểm tra rằng phép cộng, phép trừ, phép nhân và
phép chia cho kết quả như mong đợi, còn phép chia cho số 0 trả về lỗi.

**Khắc phục sự cố:** Nếu Python báo phiên bản khác, hãy cài đặt CPython
3.13.17 và dùng trình thông dịch đó để tạo môi trường. Nếu bạn thấy
`ModuleNotFoundError` với `mcp` hoặc `pytest`, hãy chạy lại lệnh `pip install` lệnh
ở trên rồi chạy bài kiểm tra bằng tệp thực thi Python của cùng môi trường ảo
đó. Nếu không tìm thấy thư mục mẫu, hãy quay lại thư mục gốc của kho lưu trữ
và thử lại. Bài kiểm tra thất bại sẽ có phần xác nhận hoặc lỗi máy chủ cần
được xử lý; đừng xem đó là kết quả đạt.

## Bài tập: theo dấu một yêu cầu

Bài tập này không cần phần mềm hay tài khoản nào. Hãy tưởng tượng bạn yêu cầu một trợ lý
tính `12 + 8`. Máy chủ của trợ lý có quyền truy cập vào một máy chủ MCP cung cấp máy tính.

1. Xác định host, client, server và mô hình trong tình huống này.
2. Theo dấu yêu cầu từ câu hỏi của người dùng đến câu trả lời. Ai quyết định
   liệu phép tính được đề xuất có được thực hiện hay không?
3. Nếu server cũng cung cấp một công cụ xóa tệp, chỉ riêng đề xuất của mô hình
   có nên được xem là sự cho phép thực hiện hành động đó không?

### Kiểm tra mức độ hiểu bài

1. Ứng dụng trợ lý là **host**. Client MCP của ứng dụng này **client** gửi
   yêu cầu đến máy chủ tính toán **server**. Mô hình ngôn ngữ **model** diễn giải
   câu hỏi và có thể đề xuất phép tính.
2. Host cung cấp cho mô hình các mô tả về những công cụ được phép sử dụng. Nếu mô hình
   đề xuất một phép tính, host sẽ kiểm tra chính sách và mọi yêu cầu phê duyệt,
   sau đó client của host gửi yêu cầu đến server. Server trả về `20`;
   host có thể chuyển kết quả đó cho mô hình và hiển thị câu trả lời. Không có server nào
   thực sự được chạy trong bài tập giả định này.
3. Không. Host phải thực thi chính sách của mình và yêu cầu mọi phê duyệt cần thiết;
   server cũng thực thi quyền kiểm soát truy cập một cách độc lập. Hãy xem kết quả từ công cụ là
   dữ liệu không đáng tin cậy, không phải chỉ dẫn để bỏ qua các bước kiểm tra đó.

Nếu bạn nhầm lẫn client với server, hãy xem lại [kiến trúc MCP](#mcp-architecture)
và đọc phần mô tả bằng văn bản sau sơ đồ. Nếu bạn chưa chắc về việc
phê duyệt, hãy xem lại [Cách một yêu cầu MCP hoạt động](#how-an-mcp-request-works).

## Những điểm chính

Sau đây là những điểm chính khi sử dụng MCP:

- **MCP** chuẩn hóa cách các client ứng dụng giao tiếp với server
  cung cấp công cụ và dữ liệu; việc tích hợp mô hình là riêng biệt
- Giúp việc **thêm công cụ và dữ liệu** vào ứng dụng trở nên dễ dàng hơn
- Sử dụng **các thông điệp nhất quán** để giao tiếp
- Cho phép các ứng dụng **tái sử dụng các server tương thích** cho nhiều tác vụ hơn

## Tài nguyên bổ sung

- [Kho lưu trữ GitHub của MCP](https://github.com/modelcontextprotocol)

## Tiếp tục hành trình

Trước: [Tổng quan chương trình học](../README.md) · Tiếp theo:
[Các khái niệm cốt lõi](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->