# Các khái niệm cốt lõi của MCP: host, client và server

**Trước:** [Giới thiệu về MCP](../00-Introduction/README.md) ·
**Tiếp theo:** [Bản sửa đổi ngày 2026-07-28](./mcp-2026-07-28.md)

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Các Khái Niệm Cốt Lõi MCP](../../../translated_images/vi/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Chọn hình ảnh phía trên để xem video bài học tùy chọn. Video có thể trình bày một
bản sửa đổi giao thức trước đây; hãy sử dụng bài học này cho mô hình yêu cầu hiện tại.

Giao thức [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
cung cấp một cách thức tiêu chuẩn để các ứng dụng kết nối với các công cụ bên ngoài và
dữ liệu. Một mô hình ngôn ngữ lớn (LLM) có thể đề xuất sử dụng một công cụ, nhưng
ứng dụng quyết định có gửi yêu cầu hay không và chia sẻ những gì.

**Điều kiện tiên quyết:** Đọc phần [giới thiệu](../00-Introduction/README.md). Không
cần môi trường lập trình, tài khoản hoặc kinh nghiệm MCP trước đó để thực hiện
bài tập khái niệm.

**Thời gian ước tính:** 20–40 phút, không bao gồm thời gian thiết lập và tải xuống. Đọc
kiến trúc, các thành phần cơ bản của máy chủ, luồng thông tin và những điểm chính, rồi
hoàn thành bài tập. Chi tiết về giao thức và mã dành riêng cho từng ngôn ngữ là
tài liệu tham khảo tùy chọn; hãy quay lại xem sau bài học đầu tiên về máy chủ.

## Các thuật ngữ cần biết

- **Giao thức:** các quy tắc đã thống nhất để trao đổi thông điệp.
- **Ứng dụng chủ:** ứng dụng bạn sử dụng. Nó có **máy khách** gửi thông điệp MCP đến một
  **máy chủ**, chương trình cung cấp các khả năng.
- **Truyền tải:** cách thông điệp được truyền. Đầu vào/đầu ra (stdio) kết nối
  các tiến trình cục bộ; Streamable HTTP gửi thông điệp qua HTTP.
- **JSON-RPC:** định dạng cho các yêu cầu và phản hồi được viết bằng JSON. Một
  **lược đồ** mô tả cấu trúc và các ràng buộc của dữ liệu, chẳng hạn như dữ liệu đầu vào của công cụ.
- **Khả năng:** một tính năng được hỗ trợ. **Khám phá** cho phép máy khách tìm hiểu những gì một
  máy chủ hỗ trợ; một **URI** là mã định danh cho một tài nguyên.
- **Yêu cầu nhiều lượt trao đổi (MRTR):** yêu cầu mà máy chủ trả về kết quả cho biết cần đầu vào
  và máy khách có thể thử lại với dữ liệu đầu vào được yêu cầu.

## Các mục tiêu học tập chính

Đến cuối bài học, bạn sẽ:

- Hiểu kiến trúc máy khách-máy chủ MCP.
- Xác định vai trò và trách nhiệm của Host, Client và Server.
- Phân tích các tính năng cốt lõi giúp MCP trở thành một lớp tích hợp linh hoạt.
- Tìm hiểu cách thông tin luân chuyển trong hệ sinh thái MCP.
- Mô tả một yêu cầu công cụ an toàn và kiểm tra mức độ hiểu của bạn bằng một ví dụ.

## Kiến trúc MCP: tìm hiểu sâu hơn

Hệ sinh thái MCP được xây dựng trên mô hình khách - máy chủ. Cấu trúc mô-đun này cho phép các ứng dụng AI tương tác hiệu quả với công cụ, cơ sở dữ liệu, API, và tài nguyên theo ngữ cảnh. Hãy cùng phân tích kiến trúc này thành các thành phần cốt lõi.

Về cơ bản, MCP tuân theo kiến trúc khách - máy chủ nơi một ứng dụng chủ có thể kết nối với nhiều máy chủ:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Chủ MCP**: Các chương trình như VSCode, Claude Desktop, IDEs, hoặc công cụ AI muốn truy cập dữ liệu qua MCP
- **Khách MCP**: Các thành phần giao thức duy trì một quan hệ logic với một máy chủ; các yêu cầu MCP `2026-07-28` không dựa vào kết nối hoặc phiên duy trì liên tục



- **Máy chủ MCP**: Các chương trình nhẹ mỗi cái cung cấp các khả năng cụ thể thông qua Giao thức Ngữ cảnh Mô hình tiêu chuẩn hóa
- **Nguồn Dữ liệu Cục bộ**: Các tệp, cơ sở dữ liệu và dịch vụ trên máy tính của bạn mà máy chủ MCP có thể truy cập một cách an toàn
- **Dịch vụ Từ xa**: Các hệ thống bên ngoài có thể truy cập qua internet mà máy chủ MCP có thể kết nối thông qua API.

Đặc tả MCP là một tiêu chuẩn đang phát triển sử dụng cách đánh số phiên bản dựa trên ngày
(định dạng YYYY-MM-DD). Phiên bản giao thức ổn định hiện tại là **2026-07-28**
(đã kiểm tra vào ngày 3 tháng 12 năm 2026). Xem
[đặc tả giao thức 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Bản phát hành hiện tại:** MCP `2026-07-28` khiến giao thức không còn trạng thái ở
> tầng truyền tải bằng cách loại bỏ `initialize` quá trình bắt tay và cả ở cấp giao thức
> các ID phiên. Đồng thời, bản phát hành này chính thức hóa khuôn khổ Extensions và ngừng khuyến nghị
> Roots, Sampling và Logging để chuyển sang các mô hình mới hơn. Xem
> [Những thay đổi trong MCP: Đặc tả ngày 2026-07-28](./mcp-2026-07-28.md)
> để biết lời giải thích và hướng dẫn di chuyển. Các ví dụ mã tùy chọn bên dưới
> nhắm đến `2026-07-28`; bài học về bản phát hành gọi đây là phần so sánh lịch sử.

### 1. Máy chủ

Trong Model Context Protocol (MCP), **Ứng dụng chủ** là các ứng dụng AI đóng vai trò giao diện chính để người dùng tương tác với giao thức. Các ứng dụng chủ điều phối nhiều máy chủ MCP thông qua các client chuyên dụng, với một mối quan hệ client logic cho mỗi máy chủ. Ví dụ về ứng dụng chủ bao gồm:

- **Ứng dụng AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Môi trường Phát triển**: IDE và các trình soạn thảo mã với tích hợp MCP  
- **Ứng dụng Tùy chỉnh**: Các tác nhân và công cụ AI được xây dựng theo mục đích riêng

**Máy chủ** là các ứng dụng điều phối tương tác mô hình AI. Chúng:

- **Điều phối Mô hình AI**: Thực thi hoặc tương tác với LLM để tạo phản hồi và điều phối quy trình AI
- **Quản lý Quan hệ Khách hàng**: Tạo và quản lý một khách hàng MCP cho mỗi máy chủ MCP
  mà máy chủ sử dụng
- **Kiểm soát Giao diện Người dùng**: Xử lý luồng trò chuyện, tương tác người dùng và trình bày phản hồi  
- **Thực thi An ninh**: Kiểm soát quyền, ràng buộc bảo mật và xác thực
- **Xử lý Sự đồng ý của Người dùng**: Quản lý sự phê duyệt của người dùng đối với việc chia sẻ dữ liệu và thực thi công cụ

### 2. Khách hàng

**Khách hàng** là các thành phần giao thức được tạo bởi một máy chủ cho các
máy chủ MCP cụ thể. Đây là mối quan hệ một-một hợp lý, không phải là yêu cầu cho một
kết nối mạng liên tục. Trong MCP `2026-07-28`, mỗi yêu cầu là
tự chứa và có thể được xử lý bởi bất kỳ thể hiện máy chủ nào.

**Khách hàng** là các thành phần kết nối bên trong ứng dụng máy chủ. Chúng:

- **Giao tiếp giao thức**: Gửi các yêu cầu JSON-RPC 2.0, chẳng hạn như `tools/call`, `resources/read`, và `prompts/get`; bản thân tin nhắn trò chuyện của người dùng không phải là một yêu cầu MCP
- **Khám phá khả năng**: Sử dụng `server/discover` để tìm hiểu các phiên bản giao thức, khả năng và phần mở rộng mà máy chủ hỗ trợ
  phiên bản giao thức, khả năng và phần mở rộng
- **Thực thi công cụ**: Gửi các lệnh gọi công cụ được máy chủ lưu trữ cho phép và trả kết quả về cho máy chủ lưu trữ
- **Cập nhật theo thời gian thực**: Chọn nhận các thông báo thay đổi được hỗ trợ bằng `subscriptions/listen`
- **Xử lý phản hồi**: Giải mã kết quả giao thức; máy chủ lưu trữ quyết định nội dung nào được gửi đến mô hình và giao diện người dùng

### 3. Máy chủ

**Máy chủ** là các chương trình cung cấp ngữ cảnh, công cụ và khả năng cho các khách hàng MCP. Chúng có thể thực thi cục bộ (trên cùng máy với Máy chủ) hoặc từ xa (trên các nền tảng bên ngoài), và chịu trách nhiệm xử lý các yêu cầu của khách hàng và cung cấp các phản hồi có cấu trúc. Máy chủ cung cấp chức năng cụ thể thông qua Giao thức Ngữ cảnh Mô hình tiêu chuẩn.

**Máy chủ** là các dịch vụ cung cấp ngữ cảnh và khả năng. Chúng:

- **Đăng ký tính năng**: Đăng ký và cung cấp các thành phần nguyên thủy hiện có (tài nguyên, lời nhắc, công cụ) cho máy khách
- **Xử lý yêu cầu**: Nhận và thực thi các lệnh gọi công cụ, yêu cầu tài nguyên và yêu cầu lời nhắc từ máy khách
- **Cung cấp ngữ cảnh**: Cung cấp thông tin và dữ liệu theo ngữ cảnh để cải thiện phản hồi của mô hình
- **Quản lý trạng thái**: Duy trì trạng thái ứng dụng bằng các tham chiếu tường minh được truyền
  trong các yêu cầu khi cần; MCP `2026-07-28` không có phiên ở cấp giao thức
- **Thông báo theo thời gian thực**: Gửi thông báo thay đổi chỉ cho những máy khách đã chọn nhận thông báo thông qua `subscriptions/listen`; tiến độ liên quan đến yêu cầu vẫn nằm trên luồng phản hồi của yêu cầu gốc

Các máy chủ có thể được phát triển bởi bất kỳ ai để mở rộng khả năng mô hình với các chức năng chuyên biệt, và chúng hỗ trợ cả các kịch bản triển khai cục bộ và từ xa.

### 4. Các nguyên thủy máy chủ

Các máy chủ trong Giao thức Ngữ cảnh Mô hình (MCP) cung cấp ba **nguyên thủy** cốt lõi định nghĩa các khối xây dựng cơ bản cho các tương tác phong phú giữa khách hàng, máy chủ, và các mô hình ngôn ngữ. Các nguyên thủy này chỉ định các loại thông tin ngữ cảnh và hành động có sẵn thông qua giao thức.

Các máy chủ MCP có thể công khai bất kỳ sự kết hợp nào của ba nguyên thủy cốt lõi sau:

#### Tài nguyên 

**Tài nguyên** là các nguồn dữ liệu cung cấp thông tin ngữ cảnh cho các ứng dụng AI. Chúng đại diện cho nội dung tĩnh hoặc động có thể nâng cao sự hiểu biết và ra quyết định của mô hình:

- **Dữ liệu Ngữ cảnh**: Thông tin cấu trúc và ngữ cảnh để mô hình AI tiêu thụ
- **Cơ sở Tri thức**: Kho tài liệu, bài viết, hướng dẫn, và bài nghiên cứu
- **Nguồn Dữ liệu Cục bộ**: Tệp, cơ sở dữ liệu, và thông tin hệ thống cục bộ  
- **Dữ liệu Bên ngoài**: Phản hồi API, dịch vụ web, và dữ liệu hệ thống từ xa
- **Nội dung Động**: Dữ liệu thời gian thực cập nhật dựa trên điều kiện bên ngoài

Tài nguyên được xác định bằng URI và hỗ trợ khám phá qua phương thức `resources/list` và truy xuất qua `resources/read`:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Các URI này là những mã định danh mang tính minh họa, không phải yêu cầu truy cập các hệ thống đó.
Các tài nguyên có tham số được công bố thông qua `resources/templates/list`.
Máy chủ chọn nội dung tài nguyên nào sẽ được đưa vào ngữ cảnh của mô hình.

#### Lời nhắc

**Lời nhắc** là các mẫu có thể tái sử dụng giúp cấu trúc các tương tác với mô hình ngôn ngữ. Chúng cung cấp các mẫu tương tác chuẩn hóa và quy trình làm việc theo mẫu:

- **Tương tác dựa trên mẫu**: Tin nhắn được cấu trúc sẵn và câu mở đầu cuộc trò chuyện
- **Mẫu quy trình làm việc**: Các chuỗi được chuẩn hóa cho những tác vụ và tương tác phổ biến
- **Ví dụ few-shot**: Mẫu dựa trên ví dụ để hướng dẫn mô hình
- **Hướng dẫn do máy chủ chọn**: Các mẫu mà máy chủ có thể đưa vào ngữ cảnh của mô hình, không phải là cách để máy chủ ghi đè hướng dẫn hệ thống của máy chủ
- **Mẫu động**: Lời nhắc có tham số, thích ứng với các ngữ cảnh cụ thể

Lời nhắc hỗ trợ thay thế biến và có thể được khám phá qua `prompts/list` và truy xuất bằng `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Đây là văn bản mẫu minh họa, không phải thông điệp MCP trên dây hay cú pháp nội suy bắt buộc
Máy chủ thực hiện việc thay thế đối số; người dùng
thường chọn một prompt thông qua ứng dụng host.

#### Công cụ

**Công cụ** là các hàm có thể thực thi mà mô hình có thể đề xuất sử dụng. Ứng dụng chủ áp dụng các bước kiểm tra chính sách và sự đồng thuận, sau đó ứng dụng khách MCP của ứng dụng đó gửi lệnh gọi đến máy chủ. Công cụ đại diện cho các “động từ” của hệ sinh thái MCP:

- **Hàm Có thể Thực thi**: Các thao tác riêng biệt mà mô hình có thể gọi với các tham số cụ thể
- **Tích hợp Hệ thống Bên ngoài**: Các cuộc gọi API, truy vấn cơ sở dữ liệu, thao tác tệp, tính toán
- **Định danh Riêng biệt**: Mỗi công cụ có tên, mô tả, và sơ đồ tham số riêng biệt
- **Nhập/Xuất Có cấu trúc**: Công cụ chấp nhận tham số được xác thực và trả về phản hồi có cấu trúc, kiểu dữ liệu rõ ràng
- **Khả năng Hành động**: Cho phép mô hình thực hiện các hành động thực tế và truy xuất dữ liệu trực tiếp

Công cụ được định nghĩa với JSON Schema để xác thực tham số và được khám phá qua `tools/list` và thực thi qua `tools/call`. Công cụ cũng có thể bao gồm **biểu tượng** như siêu dữ liệu bổ sung để trình bày giao diện người dùng tốt hơn.

**Chú thích công cụ**: Công cụ hỗ trợ các chú thích về hành vi (ví dụ: `readOnlyHint`, `destructiveHint`) mô tả hành vi dự kiến. Đây là những gợi ý không đáng tin cậy, không phải quyền được cấp hay bằng chứng về tính an toàn.

Định nghĩa công cụ mang tính khái niệm này là dữ liệu giao thức, không phải lệnh gọi đăng ký SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Máy chủ xác thực các đối số và áp dụng mọi giá trị mặc định cho đối số bị bỏ qua theo cách
triển khai của nó; một chú thích JSON Schema `default` không điền giá trị.
Khi điều chỉnh các công cụ MCP cho nhà cung cấp mô hình, hãy giữ nguyên toàn bộ
`inputSchema`, bao gồm `$defs`, các tham chiếu và từ khóa kết hợp. Đừng
tái tạo nó chỉ từ `properties` và `required`.
hỗ trợ một tính năng của lược đồ, hãy báo cáo hạn chế đó thay vì âm thầm loại bỏ
các ràng buộc. Hãy giữ nguyên bước xác thực ở phía máy chủ ngay cả khi máy chủ lưu trữ cũng xác thực.
Xem phần cuối về [quy tắc lược đồ công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Các thành phần nguyên thủy của máy khách

Trong Giao thức Ngữ cảnh Mô hình (MCP), **khách hàng** có thể công khai nguyên thủy cho phép máy chủ yêu cầu các khả năng bổ sung từ ứng dụng máy chủ. Các nguyên thủy phía khách hàng này cho phép triển khai máy chủ giàu tính tương tác hơn, có thể truy cập các khả năng mô hình AI và tương tác người dùng.

### Lấy mẫu

> **Không còn sử dụng trong MCP `2026-07-28`:** Lấy mẫu vẫn còn dùng được để
> tương thích, nhưng các triển khai mới nên tích hợp trực tiếp với API nhà cung cấp LLM.
> Nó đủ điều kiện bị loại bỏ trong phiên bản đặc tả đầu tiên
> phát hành vào hoặc sau ngày 28 tháng 7 năm 2027. Xem
> [Có gì thay đổi trong MCP: Đặc tả 2026-07-28](./mcp-2026-07-28.md).

**Lấy mẫu** cho phép máy chủ yêu cầu hoàn chỉnh mô hình ngôn ngữ từ ứng dụng AI của khách hàng. Nguyên thủy này cho phép máy chủ truy cập khả năng LLM mà không cần nhúng phụ thuộc mô hình của riêng họ:

- **Truy cập không phụ thuộc mô hình**: Máy chủ có thể yêu cầu tạo nội dung hoàn chỉnh mà không cần tích hợp SDK LLM hoặc quản lý quyền truy cập mô hình
- **AI theo phạm vi yêu cầu**: Máy chủ có thể yêu cầu tạo nội dung hoàn chỉnh khi xử lý yêu cầu được hỗ trợ từ máy khách, tùy theo chính sách của máy chủ chủ quản
- **Tương tác LLM đệ quy**: Hỗ trợ các tình huống phức tạp trong đó máy chủ cần AI hỗ trợ xử lý
- **Tạo nội dung động**: Cho phép máy chủ tạo phản hồi theo ngữ cảnh bằng mô hình của máy chủ chủ quản
- **Hỗ trợ gọi công cụ**: Máy chủ có thể bao gồm `tools` và `toolChoice` tham số để cho phép mô hình của máy khách gọi các công cụ trong quá trình lấy mẫu

Trong bản sửa đổi này, việc lấy mẫu tương thích nhúng `sampling/createMessage` trong
một `InputRequiredResult`; đây không phải là một RPC độc lập từ máy chủ đến máy khách.

### Gốc

> **Không còn sử dụng trong MCP `2026-07-28`:** Gốc vẫn còn dùng để
> tương thích, nhưng các triển khai mới nên truyền thư mục hoặc tệp qua
> tham số công cụ, URI tài nguyên, hoặc cấu hình máy chủ. Gốc đủ điều kiện
> bị loại bỏ trong phiên bản đặc tả đầu tiên phát hành vào hoặc sau ngày
> 28 tháng 7 năm 2027. Xem
> [Có gì thay đổi trong MCP: Đặc tả 2026-07-28](./mcp-2026-07-28.md).

**Gốc** cung cấp một cách tiêu chuẩn để khách hàng xác định vị trí hệ thống tệp
có liên quan đến máy chủ:

- **Gợi ý Hệ thống tệp**: Xác định thư mục và tệp có liên quan đến yêu cầu
- **Phân quyền riêng biệt**: Không cấp quyền truy cập hay thực thi ranh giới bảo mật
- **Khả năng theo yêu cầu**: Khách hàng quảng cáo hỗ trợ Gốc trong siêu dữ liệu yêu cầu
- **Xác định dựa trên URI**: Gốc sử dụng URI `file://` để xác định thư mục và tệp có thể truy cập

Trong MCP `2026-07-28`, máy chủ yêu cầu `roots/list` qua một
`InputRequiredResult` trong khi xử lý yêu cầu khách hàng được hỗ trợ. Khách hàng
trả về các gốc khi nó thử lại yêu cầu gốc đó.

### Thu thập

**Thu thập** cho phép máy chủ yêu cầu thêm thông tin hoặc xác nhận từ người dùng thông qua giao diện khách hàng:

- **Yêu cầu Nhập liệu Người dùng**: Máy chủ có thể hỏi thông tin bổ sung khi cần cho việc thực thi công cụ
- **Hộp thoại Xác nhận**: Yêu cầu người dùng phê duyệt các thao tác nhạy cảm hoặc có ảnh hưởng
- **Quy trình Tương tác**: Cho phép máy chủ tạo tương tác người dùng theo từng bước
- **Thu thập Tham số Động**: Thu thập các tham số thiếu hoặc tùy chọn trong quá trình thực thi công cụ

Elicitation sử dụng `elicitation/create` phương thức bên trong một
`InputRequiredResult` để thu thập dữ liệu đầu vào của người dùng thông qua giao diện của ứng dụng khách.
Ứng dụng host phải công bố khả năng elicitation liên quan. Ứng dụng có thể từ chối
hoặc hủy, và máy chủ không được giả định rằng sẽ có lần thử lại. Elicitation dạng biểu mẫu
không được thu thập mật khẩu, mã thông báo hoặc thông tin xác thực nhạy cảm khác.

**Gợi ý thông tin ở chế độ URL**: Máy chủ có thể yêu cầu tương tác web ngoài luồng.
Máy chủ hiển thị đích đến để người dùng xem xét; việc hoàn tất tương tác đó
tự nó không phải là sự ủy quyền để thực hiện một hành động công cụ không liên quan. Trong phiên bản
này, máy khách biết kết quả bằng cách thử lại yêu cầu ban đầu, chứ không
thông qua `notifications/elicitation/complete`.

### Ghi nhật ký

> **Không khuyến khích trong MCP `2026-07-28`:** Ghi nhật ký vẫn còn sẵn dùng để
> tương thích, nhưng các triển khai mới nên sử dụng `stderr` với stdio và
> OpenTelemetry cho khả năng quan sát có cấu trúc. Ghi nhật ký đủ điều kiện để loại bỏ
> trong lần sửa đổi đặc tả đầu tiên phát hành vào hoặc sau ngày 28 tháng 7 năm 2027. Xem
> [Có gì thay đổi trong MCP: Đặc tả 2026-07-28](./mcp-2026-07-28.md).

**Ghi nhật ký** cho phép máy chủ gửi các thông báo nhật ký có cấu trúc đến khách hàng để gỡ lỗi, giám sát và quan sát hoạt động:

- **Hỗ trợ Gỡ lỗi**: Cho phép máy chủ cung cấp nhật ký thực thi chi tiết để khắc phục sự cố
- **Giám sát Hoạt động**: Gửi các cập nhật trạng thái và chỉ số hiệu suất đến khách hàng
- **Báo cáo Lỗi**: Cung cấp ngữ cảnh lỗi chi tiết và thông tin chẩn đoán
- **Theo dõi Kiểm toán**: Tạo các bản ghi tổng thể về hoạt động và quyết định của máy chủ

Ghi nhật ký tương thích yêu cầu `io.modelcontextprotocol/logLevel` trong
của yêu cầu ban đầu `_meta`; nếu thiếu nó, máy chủ không được phát ra
`notifications/message`. `logging/setLevel` đã bị loại bỏ. Không bao giờ ghi nhật ký chẩn đoán
vào stdout của máy chủ stdio, vốn dành riêng cho các thông điệp giao thức.

## Luồng thông tin trong MCP

Giao thức Mô hình Ngữ cảnh (MCP) định nghĩa một luồng thông tin có cấu trúc giữa các chủ sở hữu, khách hàng, máy chủ và mô hình. Hiểu được luồng này giúp làm rõ cách các yêu cầu của người dùng được xử lý và cách công cụ bên ngoài và dữ liệu được tích hợp vào phản hồi của mô hình.

- **Ứng dụng chủ tạo một client**
  Ứng dụng chủ tạo một client giao thức cho máy chủ bằng stdio hoặc Streamable HTTP, hai phương thức truyền tải tiêu chuẩn. Các phương thức truyền tải tùy chỉnh cần có thỏa thuận rõ ràng; WebSocket không phải là phương thức truyền tải MCP tiêu chuẩn.

- **Khám phá phiên bản và khả năng**
  Client có thể gọi `server/discover` để tìm hiểu các phiên bản và khả năng mà máy chủ hỗ trợ. Mỗi yêu cầu mang theo phiên bản và các khả năng của client trong `_meta`; không có bước bắt tay khởi tạo nào thiết lập một phiên.

- **Yêu cầu của người dùng**  
  Người dùng tương tác với ứng dụng chủ ((ví dụ: nhập lời nhắc hoặc lệnh)). Ứng dụng chủ điều phối cuộc trò chuyện với mô hình; client MCP không thay thế ứng dụng chủ hoặc gọi mô hình thay cho ứng dụng chủ.

- **Sử dụng tài nguyên hoặc công cụ**  
  - Client có thể yêu cầu máy chủ cung cấp thêm ngữ cảnh hoặc tài nguyên (chẳng hạn như tệp, mục cơ sở dữ liệu hoặc bài viết trong cơ sở tri thức) để làm phong phú thêm hiểu biết của mô hình.
  - Nếu mô hình đề xuất một công cụ ((ví dụ: để tìm nạp dữ liệu hoặc thực hiện phép tính)), ứng dụng chủ kiểm tra quyền và mọi phê duyệt bắt buộc trước khi client của ứng dụng gửi tên và đối số đến máy chủ.

- **Thực thi trên máy chủ**  
  Máy chủ nhận yêu cầu về tài nguyên hoặc công cụ, thực hiện các thao tác cần thiết (chẳng hạn như chạy một hàm, truy vấn cơ sở dữ liệu hoặc truy xuất tệp), rồi trả kết quả cho client theo định dạng có cấu trúc.

- **Tạo phản hồi**  
  Client trả kết quả giao thức về ứng dụng chủ. Ứng dụng chủ xem nội dung từ máy chủ là dữ liệu không đáng tin cậy và quyết định nội dung nào sẽ đưa vào tương tác với mô hình.

- **Trình bày kết quả**  
  Ứng dụng chủ trình bày phản hồi của mô hình cùng các kết quả liên quan từ công cụ hoặc tài nguyên cho người dùng. MCP không tiêu chuẩn hóa API của nhà cung cấp mô hình hoặc giao diện người dùng của ứng dụng chủ.

Luồng này cho phép MCP hỗ trợ các ứng dụng AI nâng cao, tương tác và nhận biết ngữ cảnh bằng cách kết nối suôn sẻ các mô hình với công cụ và nguồn dữ liệu bên ngoài.

## Kiến trúc và các lớp giao thức

MCP bao gồm hai lớp kiến trúc riêng biệt hoạt động cùng nhau để cung cấp một khung giao tiếp hoàn chỉnh:

### Lớp dữ liệu

**Lớp Dữ liệu** triển khai giao thức MCP cốt lõi sử dụng **JSON-RPC 2.0** làm nền tảng. Lớp này định nghĩa cấu trúc thông điệp, ngữ nghĩa, và mẫu tương tác:

#### Các thành phần cốt lõi

- **Giao thức JSON-RPC 2.0**: Mọi giao tiếp đều sử dụng định dạng thông điệp JSON-RPC 2.0 được chuẩn hóa cho các lệnh gọi phương thức, phản hồi và thông báo
- **Phiên bản hóa và Khám phá**: Khai báo phiên bản giao thức và các khả năng của máy khách trong mỗi yêu cầu; `server/discover` công bố khả năng hỗ trợ của máy chủ
- **Các thành phần nguyên thủy của máy chủ**: Cho phép máy chủ cung cấp chức năng cốt lõi thông qua công cụ, tài nguyên và lời nhắc
- **Đầu vào từ máy khách**: Sử dụng MRTR để yêu cầu người dùng cung cấp thông tin (yêu cầu thêm thông tin); Sampling và Roots vẫn là các tính năng tương thích đã lỗi thời
- **Thông báo**: Tách riêng các đăng ký nhận thay đổi tự nguyện khỏi tiến độ liên quan đến yêu cầu

#### Các tính năng chính

- **Thương lượng phiên bản giao thức**: Sử dụng phiên bản hóa dựa trên ngày (YYYY-MM-DD) để đảm bảo tính tương thích
- **Khám phá khả năng**: Máy khách có thể khám phá các khả năng của máy chủ và khai báo khả năng của riêng mình trong mỗi yêu cầu
- **Trạng thái ứng dụng tường minh**: Trạng thái được định địa chỉ thông qua các đối số thông thường như mã tham chiếu giỏ hàng do máy chủ cấp, chứ không phải các phiên giao thức ẩn; mã tham chiếu không bao giờ thay thế việc phân quyền

### Lớp truyền tải

**Lớp Vận chuyển** quản lý các kênh giao tiếp, khung thông điệp, và xác thực giữa các thành phần MCP:

#### Các cơ chế truyền tải được hỗ trợ

1. **Truyền tải STDIO**:
   - Sử dụng JSON-RPC phân tách bằng dòng trên đầu vào tiêu chuẩn/đầu ra để giao tiếp trực tiếp giữa các tiến trình
   - Phù hợp với các tiến trình cục bộ trên cùng máy không có trình lắng nghe HTTP
   - Thường được dùng để triển khai máy chủ MCP cục bộ

2. **Truyền tải HTTP có thể truyền theo luồng**:
   - Sử dụng HTTP POST cho các thông điệp từ máy khách đến máy chủ  
   - Trả về JSON hoặc luồng Server-Sent Events gắn với một yêu cầu (SSE) phản hồi, một luồng sự kiện qua HTTP; các máy khách HTTP phải hỗ trợ cả hai
   - Cho phép giao tiếp với máy chủ từ xa qua mạng
   - Sử dụng đặc tả ủy quyền OAuth của MCP cho các máy chủ từ xa được bảo vệ
   - Không có luồng sự kiện GET độc lập; các thay đổi được bật tùy chọn sử dụng một POST `subscriptions/listen` luồng phản hồi

#### Lớp trừu tượng hóa truyền tải

Lớp vận chuyển trừu tượng hoá chi tiết giao tiếp khỏi lớp dữ liệu, cho phép sử dụng cùng định dạng thông điệp JSON-RPC 2.0 trên tất cả cơ chế vận chuyển. Sự trừu tượng này cho phép ứng dụng chuyển đổi mượt mà giữa server cục bộ và từ xa.

### Các cân nhắc về bảo mật

Các triển khai MCP phải tuân thủ một số nguyên tắc bảo mật quan trọng để đảm bảo tương tác an toàn, đáng tin cậy và bảo mật trong tất cả các hoạt động giao thức:

- **Sự đồng ý và quyền kiểm soát của người dùng**: Người dùng phải đưa ra sự đồng ý rõ ràng trước khi bất kỳ dữ liệu nào được truy cập hoặc thao tác nào được thực hiện. Họ cần có quyền kiểm soát rõ ràng đối với dữ liệu được chia sẻ và những hành động được cho phép, với sự hỗ trợ của giao diện người dùng trực quan để xem xét và phê duyệt các hoạt động.

- **Quyền riêng tư dữ liệu**: Chỉ được phép truy cập dữ liệu người dùng khi có sự đồng ý rõ ràng và phải bảo vệ dữ liệu bằng các biện pháp kiểm soát truy cập phù hợp. Các triển khai MCP phải ngăn chặn việc truyền dữ liệu trái phép và đảm bảo quyền riêng tư được duy trì trong suốt mọi tương tác.

- **An toàn công cụ**: Hiển thị các công cụ hiện có và những lần gọi chúng, cho phép người dùng từ chối và yêu cầu xác nhận đối với các thao tác nhạy cảm hoặc có hệ quả đáng kể. MCP không yêu cầu phải có hộp thoại xác nhận riêng cho mỗi lần gọi. Vẫn cần có cơ chế ủy quyền ở phía máy chủ ngay cả khi host đã phê duyệt lệnh gọi.

Đây là các trách nhiệm triển khai, không phải những bảo đảm được cung cấp chỉ đơn thuần bởi
việc sử dụng MCP. Đối với HTTP, hãy xác thực `Origin`, gắn các trình lắng nghe phát triển cục bộ vào
giao diện loopback và xác thực các yêu cầu được bảo vệ. Xem các
[yêu cầu bảo mật truyền tải](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Ví dụ mã: các thành phần chính

Các máy chủ stdio hoàn chỉnh này cung cấp một `add` công cụ. Phép tính giúp ví dụ
có tính xác định: không cần API thời tiết, thông tin xác thực hay tài khoản nhà cung cấp mô hình.
Mỗi SDK xử lý việc định khung, khám phá, siêu dữ liệu theo từng yêu cầu và các gói kết quả.
Dùng client được cấu hình cho MCP `2026-07-28`, chứ không phải client chỉ hỗ trợ `initialize`mà thôi.
Đây là các bản triển khai tham khảo, không phải điều kiện tiên quyết cho bài
thực hành khái niệm. Để thiết lập có hướng dẫn, hãy chạy
[bài học máy chủ đầu tiên](../03-GettingStarted/01-first-server/README.md) thay vào đó;
bài học này cung cấp môi trường và quy trình kiểm thử.

### .NET: thuộc tính và tiêm phụ thuộc

Với .NET SDK 10, hãy tạo một dự án console và thêm các gói được ghim phiên bản:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Thay thế `Program.cs` bằng:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Biên dịch bằng `dotnet build`. Cấu hình ứng dụng khách MCP của bạn để khởi chạy `dotnet` với
tệp đã biên dịch `ConceptsServer.dll` làm đối số. Sử dụng DLL đã biên dịch
thay vì `dotnet run` để đầu ra bản dựng không làm hỏng stdout.
Các thuộc tính mô tả công cụ; generic host của .NET đăng ký công cụ và quản lý
việc tắt tiến trình máy chủ. Lớp trừu tượng lưu trữ .NET này không phải là máy chủ AI
được mô tả trước đó trong bài học.
Phiên bản giao thức được chỉ định rõ ràng sẽ từ chối quá trình khởi tạo kiểu cũ.

Nguồn: [C# Hướng dẫn bắt đầu nhanh với C# SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
và [tùy chọn phiên bản giao thức](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: các tính năng máy chủ hiện đại

SDK Java tách giao thức hiện đại thành
`io.modelcontextprotocol.modern`. Một tính năng công cụ cung cấp cả thao tác liệt kê
và tra cứu tên; tầng truyền tải phục vụ giao thức mà không cần bước khởi tạo
bắt tay.

Với JDK 25 và Maven, hãy tạo một thư mục dự án trống và đặt nội dung này
`pom.xml` vào đó:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Tạo các `src/main/java` thư mục bên trong dự án, sau đó lưu nội dung này thành
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Tạo lớp và sao chép các phần phụ thuộc thời gian chạy của nó:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Cấu hình ứng dụng khách của bạn để khởi chạy `java` với các đối số `-cp`,
`target/classes;target/dependency/*`, và `AddServer`, bằng cách sử dụng thư mục của dự án
làm thư mục làm việc của nó. Trên Linux và macOS, hãy dùng `:` thay vì
`;` làm dấu phân cách classpath. Tính năng này xác thực các đối số trước khi
bộ xử lý chạy. Giữ tiến trình hoạt động bằng `start().block()` cho đến khi stdin đóng.

Đối với dự án Java dựa trên framework và hướng dẫn xây dựng, hãy sử dụng
[giải pháp Java máy chủ đầu tiên](../03-GettingStarted/01-first-server/solution/java/README.md).
Nguồn: [fixture máy chủ stdio hiện đại](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
và [tính năng công cụ đã được xác thực](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: Gợi ý kiểu và decorator

Sử dụng Python 3.13.17 và gói chính thức `mcp` gói, không phải gói riêng biệt
của bên thứ ba `fastmcp` gói:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Chạy lệnh cài đặt bằng phiên bản pip mới hỗ trợ `--python`, hoặc
kích hoạt `.venv` và chạy `python -m pip install "mcp==2.3.0"`.
Lưu nội dung này dưới tên `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Định cấu hình ứng dụng khách để khởi chạy trình thông dịch Python của môi trường ảo
bằng đường dẫn tuyệt đối `server.py` này. Gợi ý kiểu tạo lược đồ đối số;
trình trang trí đăng ký hàm. Máy chủ này hỗ trợ các yêu cầu hiện đại;
SDK cũng hỗ trợ các ứng dụng khách cũ, vì vậy hãy định cấu hình ứng dụng khách của bạn rõ ràng cho
`2026-07-28` khi kiểm tra bài học này.

Nguồn: [máy chủ tối giản Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
và [phần triển khai máy chủ](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: lược đồ và hàm khởi tạo máy chủ

Sử dụng Node.js 26.14.0. Trong một thư mục trống, cài đặt gói máy chủ mô-đun
và Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Lưu nội dung này với tên `server.mjs` (đuôi `.mjs` cho phép ES modules):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Cấu hình ứng dụng khách của bạn để khởi chạy `node` với đường dẫn tuyệt đối `server.mjs` đường dẫn.
`registerTool` liên kết một lược đồ đã được xác thực với phần triển khai tương ứng.
`serveStdio` chọn hành vi phục vụ hiện đại; kết nối trực tiếp máy chủ với
`StdioServerTransport` là cách thức cũ trong SDK này, ngay cả khi một phiên bản được
cấu hình. `legacy: "reject"` ngăn việc vô tình quay về phương án dự phòng.

Nguồn: [các ví dụ đăng ký TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
và [điểm vào stdio hiện đại](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Thử cùng một thao tác trên nhiều ngôn ngữ

Nếu bạn đã cấu hình một ứng dụng khách hiện đại, hãy gửi `server/discover`, sau đó `tools/list`, và gọi `add`
với `{"a": 2, "b": 3}`. Kết quả phải biểu diễn `5`. SDK có thể bao bọc
một kết quả nguyên thủy theo cách khác, vì vậy hãy kiểm tra `content` và nếu có,
`structuredContent` thay vì cho rằng mọi SDK đều trả về văn bản giống hệt nhau.
Ngoài ra, hãy gửi một đối số không phải số và xác nhận rằng thao tác thất bại thay vì tạo ra một
phép cộng thành công. Kiểm tra các phiên bản được discovery hỗ trợ và siêu dữ liệu yêu cầu thực tế:
chỉ riêng một tiến trình đang chạy không chứng minh được giao thức mà nó cung cấp.

Cả bốn máy chủ nội tuyến đều sử dụng stdio và chờ dữ liệu đầu vào từ client; chạy một máy chủ trong
một terminal thông thường sẽ không in phản hồi trò chuyện. Chỉ dùng stdout
cho các thông điệp MCP và dùng stderr để ghi thông tin chẩn đoán. Nếu client không thể khởi chạy
máy chủ, hãy kiểm tra tệp thực thi, đường dẫn tuyệt đối đến tập lệnh hoặc DLL, thư mục làm việc
và phiên bản SDK đã cài đặt. Nếu không thể phát hiện, hãy kiểm tra xem
client có sử dụng `2026-07-28` thay vì quy trình bắt tay khởi tạo cũ hơn hay không.
Hãy kiểm tra stderr của máy chủ thay vì cho rằng một tiến trình đang chạy là đang
phản hồi. Để xem hướng dẫn về client, hãy xem
[bài học về client](../03-GettingStarted/02-client/README.md).

## Bảo mật và ủy quyền

MCP bao gồm một số khái niệm và cơ chế tích hợp để quản lý bảo mật và ủy quyền trong toàn bộ giao thức:

1. **Kiểm soát quyền sử dụng công cụ**:  
  Ứng dụng khách có thể chỉ định những công cụ mà một mô hình được phép sử dụng cho từng yêu cầu hoặc quy trình làm việc.
  Điều này giảm nguy cơ vô tình để lộ thông tin cho mô hình, nhưng không phải là biện pháp kiểm soát quyền truy cập
  phía máy chủ. Máy chủ phải tự xác thực quyền của bên gọi trên mỗi yêu cầu.

2. **Xác thực**:  
  Các máy chủ từ xa được bảo vệ tuân theo thông số kỹ thuật ủy quyền OAuth của MCP.
  Xác minh mã thông báo bearer cho đúng tài nguyên, đồng thời phân biệt
  xác thực (ai đang gọi) với phân quyền (họ được phép làm gì).

3. **Kiểm tra tính hợp lệ**:  
  Mỗi công cụ quy định các kiểu dữ liệu và ràng buộc dự kiến, và máy chủ phải kiểm tra tính hợp lệ của
  các đối số trước khi thực thi. Chỉ kiểm tra lược đồ không ngăn được việc chèn mã độc:
  hãy dùng truy vấn cơ sở dữ liệu có tham số, API an toàn để chạy tiến trình con và xác định rõ
  các giới hạn đường dẫn trong phần triển khai.

4. **Giới hạn tốc độ**:  
  Để ngăn chặn hành vi lạm dụng và bảo đảm sử dụng tài nguyên máy chủ công bằng, các máy chủ MCP có thể
  áp dụng giới hạn tốc độ cho các lệnh gọi công cụ và quyền truy cập tài nguyên. Có thể áp dụng giới hạn
  theo từng người dùng, thông tin xác thực, thao tác hoặc trên toàn hệ thống.

Bằng cách kết hợp các cơ chế này, MCP cung cấp nền tảng an toàn để tích hợp mô hình ngôn ngữ với các công cụ bên ngoài và nguồn dữ liệu, đồng thời trao cho người dùng và nhà phát triển quyền kiểm soát chi tiết đối với truy cập và sử dụng.

## Thông điệp giao thức và luồng giao tiếp

Giao tiếp MCP sử dụng các tin nhắn **JSON-RPC 2.0** có cấu trúc để tạo điều kiện cho các tương tác rõ ràng và đáng tin cậy giữa máy chủ, khách hàng và máy chủ. Giao thức xác định các mẫu tin nhắn cụ thể cho các loại hoạt động khác nhau:

### Các kiểu thông điệp cốt lõi

#### Siêu dữ liệu yêu cầu và khám phá

- **Siêu dữ liệu theo từng yêu cầu**: Mỗi `2026-07-28` yêu cầu đều độc lập và đầy đủ.
  Phiên bản giao thức và khả năng của ứng dụng khách trong `_meta` là bắt buộc. Ứng dụng khách tự nhận
  dạng (`clientInfo`) là SHOULD: các ví dụ trong khóa học này gửi nó dưới dạng
  theo quy ước và chấp nhận các yêu cầu không có nó. Cả ba đều là những khai báo tự thân của
  ứng dụng khách, không phải xác thực; không bao giờ cấp quyền cho một yêu cầu dựa trên
  chúng. Bước `identity-is-optional` trong
  [bản ghi trao đổi trên wire 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  kiểm thử điều này.
- **`server/discover` Yêu cầu**: Truy xuất các phiên bản giao thức được hỗ trợ, danh tính máy chủ,
  khả năng và phần mở rộng khi ứng dụng khách cần chúng.
- **Tiêu đề Streamable HTTP**: Các yêu cầu HTTP bao gồm `MCP-Protocol-Version` và
  `Mcp-Method`; `tools/call`, `resources/read`, đồng thời `prompts/get` cũng bao gồm
  `Mcp-Name`, khớp với phần thân `name` hoặc tài nguyên `uri`. Tiêu đề giao thức
  phải khớp với siêu dữ liệu phiên bản trong phần thân.

Quy trình `initialize`/`notifications/initialized` bắt tay và các ID phiên ở cấp giao thức thuộc về
các phiên bản giao thức trước đây và không thuộc MCP `2026-07-28`.

#### Thông báo khám phá

- **Yêu cầu `tools/list`**: Khám phá các công cụ có sẵn từ máy chủ
- **Yêu cầu `resources/list`**: Liệt kê các tài nguyên có sẵn (nguồn dữ liệu)
- **Yêu cầu `prompts/list`**: Lấy các mẫu lời nhắc có sẵn

#### Thông báo thực thi

- **Yêu cầu `tools/call`**: Thực thi một công cụ cụ thể với các tham số được cung cấp
- **Yêu cầu `resources/read`**: Lấy nội dung từ một tài nguyên cụ thể
- **Yêu cầu `prompts/get`**: Lấy mẫu lời nhắc với các tham số tùy chọn

#### Yêu cầu đầu vào phía máy khách

- **`elicitation/create`**: Máy chủ yêu cầu nhập liệu từ người dùng qua giao diện khách hàng
  trong khi xử lý yêu cầu của khách hàng.
- **`sampling/createMessage`**: Yêu cầu máy chủ đã lỗi thời cho việc hoàn thành LLM.
- **`roots/list`**: Yêu cầu máy chủ đã lỗi thời cho đường gốc hệ thống tập tin khách hàng.

Trong `2026-07-28`, các yêu cầu nhập liệu từ máy chủ đến khách hàng sử dụng mẫu
`InputRequiredResult` nhiều vòng thay vì dựa vào phiên làm việc liên tục.

#### Thông báo

Để nhận thông báo thay đổi, cần có một `subscriptions/listen` yêu cầu được hỗ trợ với
bộ lọc đăng ký nhận tương ứng và phản hồi xác nhận. Chúng không được phát đến
mọi máy khách đang kết nối:

- **`notifications/tools/list_changed`**: Máy chủ thông báo cho khách hàng về thay đổi công cụ
- **`notifications/resources/list_changed`**: Máy chủ thông báo cho khách hàng về thay đổi tài nguyên  
- **`notifications/prompts/list_changed`**: Máy chủ thông báo cho khách hàng về thay đổi mẫu lời nhắc

Gắn với yêu cầu `notifications/progress` yêu cầu một mã thông báo tiến độ từ
máy khách và vẫn gắn với yêu cầu khởi tạo tương ứng, chứ không phải
luồng đăng ký nhận thay đổi. Các kết quả khám phá, liệt kê và đọc tài nguyên đã hoàn tất, có thể lưu vào bộ nhớ đệm,
cần `ttlMs` và `cacheScope`; hãy dùng độ mới được công bố và cô lập bộ nhớ đệm riêng tư theo ngữ cảnh ủy quyền, chứ không chỉ theo
người dùng. Đừng lưu vào bộ nhớ đệm các kết quả tạm thời MRTR hoặc kết quả của các lần thử lại mang theo
hoặc
`inputResponses` hoặc `requestState`. Xem
[đăng ký](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
và [bộ nhớ đệm](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Cấu trúc thông điệp

Tất cả tin nhắn MCP tuân theo định dạng JSON-RPC 2.0 với:

- **Thông điệp yêu cầu**: Bao gồm `id` và `method`; các yêu cầu MCP hiện đại cũng yêu cầu `params._meta`, mặc dù JSON-RPC cơ bản quy định rằng `params` không bắt buộc
- **Thông điệp phản hồi**: Bao gồm `id` và một trong hai `result` hoặc `error`  
- **Thông điệp thông báo**: Bao gồm `method` và tùy chọn `params` (không có `id` hoặc không mong đợi phản hồi)

Các đối tượng kết quả thành công cũng yêu cầu `resultType`: `"complete"` cho một kết quả cuối cùng
kết quả, hoặc `"input_required"` cho một kết quả tạm thời MRTR. Xem trường hợp thiếu
`resultType` là `"complete"` chỉ từ máy chủ trên phiên bản giao thức cũ hơn
phiên bản; máy chủ 2026-07-28 PHẢI gửi nó. Máy khách PHẢI coi một
`resultType` giá trị mà nó không nhận diện là không hợp lệ. Lỗi giao thức
sử dụng JSON-RPC `error`; lỗi thực thi công cụ thay vào đó có thể là một kết quả
công cụ đã hoàn tất với `isError: true`. Đừng coi trường hợp nào trong hai trường hợp này là đầu ra thành công.

Giao tiếp có cấu trúc này đảm bảo các tương tác đáng tin cậy, có thể truy vết và mở rộng hỗ trợ các kịch bản nâng cao như cập nhật thời gian thực, xâu chuỗi công cụ, và xử lý lỗi vững chắc.

### Phần mở rộng Tác vụ

Trong MCP `2026-07-28`, Nhiệm vụ là một phần mở rộng chính thức thay vì một
tính năng cốt lõi thử nghiệm. Nó sử dụng vòng đời được thiết kế lại với `tasks/get`, `tasks/update`, và
`tasks/cancel`; `tasks/list` đã bị loại bỏ. API Nhiệm vụ thử nghiệm
`2025-11-25` không tương thích ngược với phần mở rộng này. Xem
[Điều gì đã thay đổi trong MCP: Đặc tả 2026-07-28](./mcp-2026-07-28.md).

**Nhiệm vụ** cung cấp các bọc thực thi bền vững để lấy kết quả trì hoãn và
theo dõi trạng thái:

- **Các Hoạt động Chạy dài**: Theo dõi các phép tính tốn thời gian, tự động hóa quy trình làm việc, và xử lý hàng loạt
- **Kết quả Trì hoãn**: Thăm dò trạng thái nhiệm vụ và lấy kết quả khi các hoạt động hoàn tất
- **Theo dõi Trạng thái**: Giám sát tiến trình nhiệm vụ qua các trạng thái vòng đời định nghĩa
- **Hoạt động Nhiều Bước**: Hỗ trợ các quy trình phức tạp kéo dài qua nhiều tương tác

Nhiệm vụ bọc các yêu cầu MCP tiêu chuẩn để cho phép các mẫu thực thi không đồng bộ cho các hoạt động không thể hoàn thành ngay lập tức.

## Những điểm chính

- **Kiến trúc**: MCP sử dụng kiến trúc máy khách-máy chủ, trong đó các máy chủ nền tảng quản lý nhiều kết nối máy khách tới các máy chủ
- **Các bên tham gia**: Hệ sinh thái bao gồm các máy chủ nền tảng (ứng dụng AI), máy khách (bộ kết nối giao thức), và máy chủ (nhà cung cấp năng lực)
- **Cơ chế truyền tải**: Giao tiếp hỗ trợ stdio (cục bộ) và Streamable
  HTTP (từ xa); `2026-07-28` loại bỏ luồng sự kiện GET độc lập
- **Các thành phần cốt lõi**: Máy chủ cung cấp công cụ (hàm có thể thực thi), tài nguyên (nguồn dữ liệu), và lời nhắc (mẫu)
- **Các thành phần phía máy khách**: Elicitation hỗ trợ đầu vào của người dùng, còn Sampling và
  Roots chỉ được giữ lại như các tính năng tương thích đã lỗi thời
- **Phần mở rộng**: Phần mở rộng Tasks chính thức cung cấp khả năng thực thi bền vững
  lớp bao bọc cho các thao tác chạy lâu
- **Nền tảng giao thức**: Được xây dựng trên JSON-RPC 2.0 với cơ chế phiên bản hóa dựa trên ngày tháng
  (hiện tại: `2026-07-28`)
- **Khả năng thời gian thực**: Hỗ trợ đăng ký nhận thay đổi theo lựa chọn và thông báo tiến độ trong phạm vi từng yêu cầu
- **Ưu tiên bảo mật**: Sự đồng thuận rõ ràng của người dùng, bảo vệ quyền riêng tư dữ liệu và truyền tải an toàn là các yêu cầu cốt lõi

## Bài tập

Thực hành mà không cần cài đặt gì:

1. Một người dùng yêu cầu trợ lý cộng 2 và 3. Hãy xác định host, client, server,
   công cụ, đầu vào và kết quả trong tình huống này.
2. Nêu một hành động mà host nên thực hiện trước khi gọi một công cụ có hệ quả đáng kể.
3. Thiết kế một công cụ hữu ích trong lĩnh vực của bạn. Viết tên, các tham số đầu vào,
   đầu ra dự kiến và tình huống mà mô hình có thể đề xuất công cụ đó.

**Kiểm tra bài làm của bạn:** Ứng dụng trợ lý là máy chủ lưu trữ, thành phần MCP của nó
là máy khách, còn chương trình máy tính là máy chủ. Nó có `add` công cụ
nhận `2` và `3` đồng thời trả về `5`. Máy chủ lưu trữ nên hiển thị hành động và yêu cầu
xác nhận khi thao tác đó nhạy cảm hoặc có hậu quả đáng kể; máy chủ phải
vẫn ủy quyền cho yêu cầu. Câu trả lời từ công cụ của bạn sẽ khác nhau.

---

## Tiếp theo

Tiếp tục đến [bản sửa đổi ngày 2026-07-28](./mcp-2026-07-28.md) để hiểu
mô hình yêu cầu hiện tại và nhận biết các ví dụ cũ. Sau đó xây dựng một
[máy chủ đầu tiên](../03-GettingStarted/01-first-server/README.md). Bài
[học bảo mật](../02-Security/README.md) theo sau phần thực hành nhập môn
theo trình tự.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->