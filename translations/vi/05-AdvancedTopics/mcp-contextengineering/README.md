# Kỹ thuật ngữ cảnh trong hệ sinh thái MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các ví dụ ngữ cảnh có thể thực thi sử dụng Python **3.13.17** và
`mcp` SDK **2.3.0**, được ghim phiên bản trong [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không bao gồm thiết lập, tải xuống
và cấp phát dịch vụ đám mây. Hãy hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và [bài học về ngữ cảnh tường minh](../mcp-root-contexts/README.md).
Việc mã hóa token chia văn bản thành các đơn vị mà mô hình xử lý; token không phải lúc nào cũng
tương ứng một-một với các từ.

MCP không tự động duy trì cuộc hội thoại hay khởi tạo phiên giao thức.
Truyền ngữ cảnh đã chọn trong đối số công cụ hoặc URI tài nguyên, đồng thời sử dụng các mã định danh
do máy chủ cấp và đã được cho phép để lưu trạng thái ứng dụng giữa các lần gọi. Bài học về
[ngữ cảnh tường minh](../mcp-root-contexts/README.md) trình bày các lựa chọn thay thế
cho Roots đã lỗi thời. Nhật ký vận hành được gửi đến stderr hoặc
OpenTelemetry thay vì dùng khả năng ghi nhật ký của giao thức đã lỗi thời.

## Tổng quan

Kỹ thuật ngữ cảnh là một khái niệm mới nổi trong lĩnh vực AI, nghiên cứu cách thông tin được cấu trúc, cung cấp và duy trì trong suốt quá trình tương tác giữa máy khách và dịch vụ AI. Khi hệ sinh thái Giao thức Ngữ cảnh Mô hình (MCP) phát triển, việc hiểu cách quản lý ngữ cảnh hiệu quả ngày càng trở nên quan trọng. Mô-đun này giới thiệu khái niệm kỹ thuật ngữ cảnh và khám phá các ứng dụng tiềm năng của nó trong những triển khai MCP.

## Mục tiêu học tập

Sau khi hoàn thành mô-đun này, bạn sẽ có thể:

- Hiểu khái niệm mới nổi về kỹ thuật ngữ cảnh và vai trò tiềm năng của nó trong các ứng dụng MCP
- Nhận diện những thách thức chính trong quản lý ngữ cảnh mà thiết kế giao thức MCP giải quyết
- Khám phá các kỹ thuật cải thiện hiệu suất mô hình thông qua xử lý ngữ cảnh tốt hơn
- Cân nhắc các phương pháp đo lường và đánh giá hiệu quả của ngữ cảnh
- Áp dụng những khái niệm mới nổi này để cải thiện trải nghiệm AI thông qua khuôn khổ MCP

## Giới thiệu về Kỹ thuật Ngữ cảnh

Kỹ thuật ngữ cảnh là một khái niệm mới nổi, tập trung vào việc thiết kế và quản lý có chủ đích luồng thông tin giữa người dùng, ứng dụng và mô hình AI. Khác với những lĩnh vực đã hình thành như kỹ thuật lời nhắc, kỹ thuật ngữ cảnh vẫn đang được các chuyên gia định hình khi họ tìm cách giải quyết những thách thức đặc thù trong việc cung cấp cho mô hình AI thông tin phù hợp vào đúng thời điểm.

Khi các mô hình ngôn ngữ lớn (LLM) phát triển, tầm quan trọng của ngữ cảnh ngày càng rõ rệt. Chất lượng, mức độ liên quan và cấu trúc của ngữ cảnh chúng ta cung cấp tác động trực tiếp đến đầu ra của mô hình. Kỹ thuật ngữ cảnh nghiên cứu mối quan hệ này và tìm cách xây dựng các nguyên tắc quản lý ngữ cảnh hiệu quả.

> “Vào năm 2025, các mô hình hiện nay cực kỳ thông minh. Nhưng ngay cả người thông minh nhất cũng không thể làm việc hiệu quả nếu thiếu ngữ cảnh về nhiệm vụ được giao... ‘Kỹ thuật ngữ cảnh’ là cấp độ tiếp theo của kỹ thuật lời nhắc. Đó là việc tự động hóa điều này trong một hệ thống linh hoạt.” — Walden Yan, Cognition AI

Kỹ thuật ngữ cảnh có thể bao gồm:

1. **Lựa chọn ngữ cảnh**: Xác định thông tin nào phù hợp với một nhiệm vụ nhất định
2. **Cấu trúc ngữ cảnh**: Sắp xếp thông tin để tối đa hóa khả năng hiểu của mô hình
3. **Cung cấp ngữ cảnh**: Tối ưu hóa cách thức và thời điểm gửi thông tin cho mô hình
4. **Duy trì ngữ cảnh**: Quản lý trạng thái và sự thay đổi của ngữ cảnh theo thời gian
5. **Đánh giá ngữ cảnh**: Đo lường và cải thiện hiệu quả của ngữ cảnh

Các lĩnh vực trọng tâm này đặc biệt phù hợp với hệ sinh thái MCP, vốn cung cấp một phương thức tiêu chuẩn hóa để ứng dụng cung cấp ngữ cảnh cho LLM.


## Góc nhìn theo hành trình ngữ cảnh

Một cách hình dung kỹ thuật ngữ cảnh là lần theo hành trình của thông tin qua một hệ thống MCP:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Các giai đoạn chính trong hành trình ngữ cảnh:

1. **Đầu vào của người dùng**: Thông tin thô từ người dùng (văn bản, hình ảnh, tài liệu)
2. **Tập hợp ngữ cảnh**: Kết hợp đầu vào của người dùng với ngữ cảnh hệ thống, lịch sử hội thoại và thông tin truy xuất khác
3. **Xử lý của mô hình**: Mô hình AI xử lý ngữ cảnh đã được tập hợp
4. **Tạo phản hồi**: Mô hình tạo ra đầu ra dựa trên ngữ cảnh được cung cấp
5. **Quản lý trạng thái**: Hệ thống cập nhật trạng thái nội bộ dựa trên tương tác

Góc nhìn này nhấn mạnh tính linh động của ngữ cảnh trong các hệ thống AI và đặt ra những câu hỏi quan trọng về cách quản lý thông tin tốt nhất ở từng giai đoạn.

## Các nguyên tắc mới nổi trong kỹ thuật ngữ cảnh

Khi lĩnh vực kỹ thuật ngữ cảnh dần định hình, một số nguyên tắc ban đầu đang được các chuyên gia đúc kết. Những nguyên tắc này có thể giúp định hướng lựa chọn triển khai MCP:

### Nguyên tắc 1: Chia sẻ ngữ cảnh phù hợp và được cho phép

Giữ nhất quán các bằng chứng cần thiết cho một quyết định giữa những thành phần
được phép đưa ra quyết định đó. Đừng chia sẻ toàn bộ lịch sử, thông tin xác thực
hoặc tài liệu riêng tư chỉ để tránh phân mảnh. Hãy chọn bằng chứng phù hợp,
giữ lại nguồn gốc của bằng chứng và thực thi quyền của từng bên nhận.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Trong các ứng dụng MCP, hãy truyền các gói bằng chứng tường minh qua những ranh giới
đã được cho phép. Tính nhất quán không thể thay thế nguyên tắc đặc quyền tối thiểu.

### Nguyên tắc 2: Nhận biết rằng hành động hàm chứa các quyết định

Mỗi hành động của mô hình đều hàm chứa những quyết định ngầm về cách diễn giải ngữ cảnh. Khi nhiều thành phần hành động dựa trên các ngữ cảnh khác nhau, những quyết định ngầm này có thể xung đột, dẫn đến kết quả không nhất quán.

Nguyên tắc này có những hệ quả quan trọng đối với các ứng dụng MCP:
- Ưu tiên xử lý tuần tự các tác vụ phức tạp thay vì thực thi song song với ngữ cảnh phân mảnh
- Cung cấp cho mỗi điểm ra quyết định thông tin liên quan mà điểm đó được phép đọc
- Giữ lại các quyết định trước đó và mã định danh nguồn mà không chuyển tiếp bí mật

### Nguyên tắc 3: Cân bằng độ sâu ngữ cảnh với giới hạn cửa sổ

Khi các cuộc hội thoại và quy trình kéo dài hơn, cửa sổ ngữ cảnh cuối cùng sẽ bị tràn. Kỹ thuật ngữ cảnh hiệu quả tìm cách giải quyết sự giằng co giữa ngữ cảnh toàn diện và giới hạn kỹ thuật.

Các phương pháp tiềm năng đang được nghiên cứu bao gồm:
- Nén ngữ cảnh để giữ thông tin thiết yếu đồng thời giảm mức sử dụng token
- Tải ngữ cảnh tăng dần dựa trên mức độ liên quan đến nhu cầu hiện tại
- Tóm tắt các tương tác trước đó trong khi vẫn giữ lại những quyết định và sự kiện chính

## Thách thức về ngữ cảnh và thiết kế giao thức MCP

Giao thức Ngữ cảnh Mô hình (MCP) được thiết kế với nhận thức về những thách thức đặc thù của việc quản lý ngữ cảnh. Hiểu những thách thức này giúp giải thích các khía cạnh then chốt trong thiết kế giao thức MCP:


### Thách thức 1: Giới hạn cửa sổ ngữ cảnh
Hầu hết mô hình AI có kích thước cửa sổ ngữ cảnh cố định, giới hạn lượng thông tin chúng có thể xử lý cùng lúc.

**Phản hồi trong thiết kế MCP:** 
- Giao thức hỗ trợ ngữ cảnh có cấu trúc, dựa trên tài nguyên để có thể tham chiếu hiệu quả
- Có thể phân trang tài nguyên và tải chúng dần dần

### Thách thức 2: Xác định mức độ liên quan
Rất khó xác định thông tin nào phù hợp nhất để đưa vào ngữ cảnh.

**Phản hồi trong thiết kế MCP:**
- Công cụ linh hoạt cho phép truy xuất thông tin động tùy theo nhu cầu
- Lời nhắc có cấu trúc giúp tổ chức ngữ cảnh nhất quán

### Thách thức 3: Duy trì ngữ cảnh
Quản lý trạng thái giữa các lần tương tác đòi hỏi phải theo dõi ngữ cảnh cẩn thận.

**Phản hồi trong thiết kế MCP:**
- Không có phiên giao thức hay lịch sử hội thoại ngầm định
- Trạng thái ứng dụng được truyền tường minh dưới dạng đối số hoặc mã định danh được cho phép
- Ủy quyền lại, hết hạn và thu hồi khi phân giải mã định danh đã lưu

### Thách thức 4: Ngữ cảnh đa phương thức
Các loại dữ liệu khác nhau (văn bản, hình ảnh, dữ liệu có cấu trúc) đòi hỏi cách xử lý khác nhau.

**Phản hồi trong thiết kế MCP:**
- Thiết kế giao thức hỗ trợ nhiều loại nội dung
- Biểu diễn thông tin đa phương thức theo cách tiêu chuẩn hóa

### Thách thức 5: Bảo mật và quyền riêng tư
Ngữ cảnh thường chứa thông tin nhạy cảm cần được bảo vệ.

**Phản hồi trong thiết kế MCP:**
- Ranh giới rõ ràng giữa trách nhiệm của máy khách và máy chủ
- Các tùy chọn xử lý cục bộ để giảm thiểu việc lộ dữ liệu

Hiểu những thách thức này và cách MCP giải quyết chúng là nền tảng để khám phá các kỹ thuật kỹ thuật ngữ cảnh nâng cao hơn.

## Các phương pháp kỹ thuật ngữ cảnh mới nổi

Khi lĩnh vực kỹ thuật ngữ cảnh phát triển, một số phương pháp đầy hứa hẹn đang dần xuất hiện. Đây là những hướng tư duy hiện tại chứ chưa phải thực tiễn tốt nhất đã được xác lập, và có thể sẽ thay đổi khi chúng ta có thêm kinh nghiệm triển khai MCP.

### 1. Xử lý tuần tự đơn luồng

Trái với kiến trúc đa tác tử phân phối ngữ cảnh, một số chuyên gia nhận thấy xử lý tuần tự đơn luồng tạo ra kết quả nhất quán hơn. Cách này phù hợp với nguyên tắc duy trì ngữ cảnh thống nhất.
Sơ đồ sau minh họa một tác vụ đi qua ba bước xử lý tuần tự
trước khi tạo ra kết quả.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Xử lý tuần tự cho phép mỗi bước nhận kết quả của bước trước. Việc này
có đáng tin cậy hoặc hiệu quả hơn xử lý song song hay không còn tùy tác vụ;
hãy so sánh cả hai phương pháp trên cùng một tập đánh giá.

### 2. Chia nhỏ và ưu tiên ngữ cảnh

Chia ngữ cảnh lớn thành các phần dễ quản lý và ưu tiên những gì quan trọng nhất.

Bắt đầu với [máy chủ ngữ cảnh](../../../../05-AdvancedTopics/samples/advanced_server.py) có thể chạy được
[máy khách](../../../../05-AdvancedTopics/samples/advanced_client.py). Máy chủ cung cấp một danh mục cho phép và mẫu URI tài nguyên tài liệu; máy khách chọn tài liệu và
truyền một mã định danh tường minh giữa các lần gọi công cụ. Bộ dữ liệu mẫu không triển khai việc chia nhỏ, xếp hạng hay tạo nội dung.
Với kho dữ liệu lớn hơn, hãy cho phép truy cập tài liệu trước khi xếp hạng, chia chúng thành

các đoạn có giới hạn, xếp hạng theo truy vấn và giữ lại mã định danh nguồn khi
tập hợp ngữ cảnh được chọn. Đo độ bao phủ và mức sử dụng token trên một
tập đánh giá cố định. Đây là logic truy xuất của ứng dụng, không phải một
khả năng của MCP. Chỉ chia sẻ ngữ cảnh phù hợp, được cho phép, chứ không phải mọi
tài liệu hiện có.
Từ

đó `05-AdvancedTopics`, chạy ví dụ:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Bộ dữ liệu mẫu sử dụng các tài liệu cục bộ công khai; nó không truy vấn chỉ mục truy xuất trực tiếp
hay đánh giá đầu ra của mô hình. Để đánh giá riêng các khía cạnh đó, hãy cấu hình
các nhà cung cấp và so sánh kết quả với một tập dữ liệu đánh giá.

Kiểm tra đầu ra để tìm các mục trong danh mục `security` và `weather`, tiếp
theo là tài liệu thời tiết được chọn và bản tóm tắt dành cho người mới bắt đầu. Mã định danh ngữ cảnh
tham chiếu đến trạng thái do máy chủ lưu giữ; đó không phải thông tin xác thực hay phiên giao thức.
Nếu máy khách không thể nhập `mcp`, hãy kích hoạt môi trường từ
[phần thiết lập mô-đun](../README.md#run-and-validate) rồi chạy lại.

Thử kiểm tra này: nếu câu hỏi liên quan đến thời tiết, bạn nên
chọn bộ dữ liệu mẫu nào, và có nên gửi toàn bộ danh mục làm ngữ cảnh riêng tư không? Hãy chọn
`weather` và chỉ gửi thông tin phù hợp, được cho phép. Danh mục này là
dữ liệu tổng hợp; việc chọn danh mục không chứng minh được chất lượng của hệ thống truy xuất trực tiếp.

### 3. Tải ngữ cảnh tăng dần

Tải ngữ cảnh dần theo nhu cầu thay vì tải tất cả cùng lúc.
Trong sơ đồ sau, một ứng dụng gửi yêu cầu ban đầu, máy chủ
gửi truy vấn đến mô hình với ngữ cảnh tối thiểu và, nếu cần, bổ sung ngữ cảnh trước khi
trả lời cuối cùng cho người dùng.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Tải ngữ cảnh tăng dần bắt đầu bằng ngữ cảnh tối thiểu và chỉ mở rộng khi cần thiết. Cách này có thể giảm đáng kể mức sử dụng token cho các truy vấn đơn giản, đồng thời vẫn xử lý được các câu hỏi phức tạp.

### 4. Nén và tóm tắt ngữ cảnh

Giảm kích thước ngữ cảnh trong khi vẫn giữ lại thông tin thiết yếu.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Việc nén ngữ cảnh tập trung vào:
- Loại bỏ thông tin dư thừa
- Tóm tắt nội dung dài
- Trích xuất các sự kiện và chi tiết chính
- Bảo toàn những yếu tố ngữ cảnh then chốt
- Tối ưu hóa hiệu quả sử dụng token

Phương pháp này đặc biệt hữu ích để duy trì các cuộc hội thoại dài trong giới hạn cửa sổ ngữ cảnh hoặc xử lý hiệu quả những tài liệu lớn. Một số chuyên gia đang sử dụng các mô hình chuyên biệt để nén ngữ cảnh và tóm tắt lịch sử hội thoại.


## Các cân nhắc khi khám phá kỹ thuật ngữ cảnh

Khi khám phá lĩnh vực kỹ thuật ngữ cảnh mới nổi, có một số điều đáng lưu ý khi làm việc với các triển khai MCP. Đây không phải là những thực tiễn tốt nhất mang tính bắt buộc, mà là các hướng khám phá có thể đem lại cải thiện cho trường hợp sử dụng cụ thể của bạn.

### Cân nhắc mục tiêu ngữ cảnh

Trước khi triển khai các giải pháp quản lý ngữ cảnh phức tạp, hãy xác định rõ điều bạn muốn đạt được:
- Mô hình cần thông tin cụ thể nào để hoạt động hiệu quả?
- Thông tin nào là thiết yếu và thông tin nào chỉ bổ sung?
- Các giới hạn hiệu suất của bạn là gì (độ trễ, giới hạn token, chi phí)?

### Khám phá phương pháp ngữ cảnh phân lớp

Một số chuyên gia nhận thấy việc sắp xếp ngữ cảnh thành các lớp khái niệm mang lại hiệu quả:
- **Lớp cốt lõi**: Thông tin thiết yếu mà mô hình luôn cần
- **Lớp tình huống**: Ngữ cảnh riêng cho tương tác hiện tại
- **Lớp hỗ trợ**: Thông tin bổ sung có thể hữu ích
- **Lớp dự phòng**: Thông tin chỉ được truy cập khi cần

### Nghiên cứu các chiến lược truy xuất

Hiệu quả của ngữ cảnh thường phụ thuộc vào cách bạn truy xuất thông tin:
Embedding là biểu diễn số được dùng để so sánh mức độ tương đồng ngữ nghĩa.

- Tìm kiếm ngữ nghĩa và embedding để tìm thông tin phù hợp về mặt khái niệm
- Tìm kiếm dựa trên từ khóa để tìm các chi tiết thực tế cụ thể
- Phương pháp kết hợp nhiều cách truy xuất
- Lọc siêu dữ liệu để thu hẹp phạm vi theo danh mục, ngày tháng hoặc nguồn

### Thử nghiệm tính mạch lạc của ngữ cảnh

Cấu trúc và luồng ngữ cảnh có thể ảnh hưởng đến khả năng hiểu của mô hình:
- Nhóm các thông tin liên quan lại với nhau
- Sử dụng định dạng và cách tổ chức nhất quán
- Duy trì trật tự logic hoặc trình tự thời gian khi phù hợp
- Tránh thông tin mâu thuẫn

### Cân nhắc sự đánh đổi của kiến trúc đa tác tử

Dù kiến trúc đa tác tử phổ biến trong nhiều khuôn khổ AI, chúng gây ra những thách thức đáng kể đối với việc quản lý ngữ cảnh:
- Ngữ cảnh phân mảnh có thể dẫn đến các tác tử đưa ra quyết định không nhất quán
- Xử lý song song có thể gây ra xung đột khó dung hòa
- Chi phí trao đổi giữa các tác tử có thể triệt tiêu lợi ích hiệu suất
- Cần quản lý trạng thái phức tạp để duy trì tính nhất quán

Trong nhiều trường hợp, phương pháp một tác tử với khả năng quản lý ngữ cảnh toàn diện có thể tạo ra kết quả đáng tin cậy hơn nhiều tác tử chuyên biệt nhưng có ngữ cảnh phân mảnh.

### Xây dựng phương pháp đánh giá

Để cải thiện kỹ thuật ngữ cảnh theo thời gian, hãy cân nhắc cách đo lường thành công:
- Thử nghiệm/A/B các cấu trúc ngữ cảnh khác nhau
- Theo dõi mức sử dụng token và thời gian phản hồi
- Theo dõi mức độ hài lòng của người dùng và tỷ lệ hoàn thành tác vụ
- Phân tích thời điểm và lý do các chiến lược ngữ cảnh thất bại

Những cân nhắc này là các hướng nghiên cứu đang được tích cực khám phá trong lĩnh vực kỹ thuật ngữ cảnh. Khi lĩnh vực này trưởng thành, nhiều khuôn mẫu và phương pháp rõ ràng hơn có thể sẽ xuất hiện.

## Đo lường hiệu quả ngữ cảnh: Khuôn khổ đang phát triển

Khi kỹ thuật ngữ cảnh dần trở thành một khái niệm, các chuyên gia bắt đầu tìm hiểu cách đo lường hiệu quả của nó. Hiện chưa có khuôn khổ nào được thiết lập, nhưng nhiều chỉ số đang được cân nhắc và có thể định hướng cho công việc trong tương lai.

### Các khía cạnh đo lường tiềm năng


#### 1. Cân nhắc hiệu quả đầu vào

- **Tỷ lệ ngữ cảnh trên phản hồi**: Cần bao nhiêu ngữ cảnh so với độ dài phản hồi?
- **Mức sử dụng token**: Tỷ lệ phần trăm token ngữ cảnh được cung cấp có ảnh hưởng đến phản hồi là bao nhiêu?
- **Giảm dung lượng ngữ cảnh**: Chúng ta có thể nén thông tin thô hiệu quả đến mức nào?

#### 2. Các cân nhắc về hiệu năng

- **Ảnh hưởng đến độ trễ**: Quản lý ngữ cảnh ảnh hưởng thế nào đến thời gian phản hồi?
- **Hiệu quả sử dụng token**: Chúng ta có đang tối ưu hóa việc sử dụng token hiệu quả không?
- **Độ chính xác truy xuất**: Thông tin được truy xuất liên quan đến mức nào?
- **Mức sử dụng tài nguyên**: Cần những tài nguyên tính toán nào?

#### 3. Các cân nhắc về chất lượng

- **Mức độ liên quan của phản hồi**: Phản hồi giải quyết truy vấn tốt đến mức nào?
- **Độ chính xác thực tế**: Quản lý ngữ cảnh có cải thiện độ chính xác thực tế không?
- **Tính nhất quán**: Các phản hồi có nhất quán giữa những truy vấn tương tự không?
- **Tỷ lệ ảo giác**: Ngữ cảnh tốt hơn có làm giảm hiện tượng ảo giác của mô hình không?

#### 4. Các cân nhắc về trải nghiệm người dùng

- **Tần suất hỏi tiếp**: Người dùng cần được giải thích thêm thường xuyên đến mức nào?
- **Hoàn thành tác vụ**: Người dùng có đạt được mục tiêu thành công không?
- **Chỉ số hài lòng**: Người dùng đánh giá trải nghiệm của họ như thế nào?

### Các phương pháp đo lường thăm dò

Khi thử nghiệm kỹ thuật thiết kế ngữ cảnh trong các triển khai MCP, hãy cân nhắc những phương pháp thăm dò sau:

1. **So sánh với đường cơ sở**: Thiết lập đường cơ sở bằng các phương pháp ngữ cảnh đơn giản trước khi thử nghiệm những phương pháp phức tạp hơn

2. **Thay đổi từng bước**: Mỗi lần chỉ thay đổi một khía cạnh của việc quản lý ngữ cảnh để xác định riêng tác động của khía cạnh đó

3. **Đánh giá lấy người dùng làm trung tâm**: Kết hợp các chỉ số định lượng với phản hồi định tính của người dùng

4. **Phân tích thất bại**: Xem xét các trường hợp chiến lược ngữ cảnh thất bại để tìm hiểu những cải tiến tiềm năng

5. **Đánh giá đa chiều**: Cân nhắc sự đánh đổi giữa hiệu quả, chất lượng và trải nghiệm người dùng

Phương pháp đo lường thử nghiệm, đa diện này phù hợp với tính chất mới hình thành của lĩnh vực thiết kế ngữ cảnh.

## Lời kết

Thiết kế ngữ cảnh là một lĩnh vực đang hình thành và có thể trở thành yếu tố cốt lõi đối với các ứng dụng MCP hiệu quả. Bằng cách cân nhắc kỹ lưỡng cách thông tin luân chuyển trong hệ thống, bạn có thể tạo ra những trải nghiệm AI hiệu quả hơn, chính xác hơn và hữu ích hơn cho người dùng.

Các kỹ thuật và phương pháp được trình bày trong mô-đun này là những ý tưởng ban đầu trong lĩnh vực này, chứ chưa phải các phương pháp đã được xác lập. Thiết kế ngữ cảnh có thể phát triển thành một lĩnh vực rõ nét hơn khi năng lực AI tiến bộ và hiểu biết của chúng ta sâu rộng hơn. Hiện tại, kết hợp thử nghiệm với đo lường cẩn trọng có vẻ là cách tiếp cận hiệu quả nhất.

## Những hướng phát triển tiềm năng trong tương lai

Lĩnh vực thiết kế ngữ cảnh vẫn đang ở giai đoạn đầu, nhưng một số hướng đi đầy hứa hẹn đang dần xuất hiện:

- Các nguyên tắc thiết kế ngữ cảnh có thể tác động đáng kể đến hiệu năng, hiệu quả, trải nghiệm người dùng và độ tin cậy của mô hình
- Với nhiều trường hợp sử dụng, cách tiếp cận đơn luồng có quản lý ngữ cảnh toàn diện có thể hiệu quả hơn kiến trúc đa tác tử
- Các mô hình nén ngữ cảnh chuyên biệt có thể trở thành thành phần tiêu chuẩn trong quy trình AI
- Sự đánh đổi giữa tính đầy đủ của ngữ cảnh và giới hạn token có thể sẽ thúc đẩy đổi mới trong cách xử lý ngữ cảnh
- Khi mô hình ngày càng có khả năng giao tiếp hiệu quả như con người, sự cộng tác thực sự giữa nhiều tác tử có thể trở nên khả thi hơn
- Các triển khai MCP có thể phát triển để chuẩn hóa những mẫu quản lý ngữ cảnh hình thành từ các thử nghiệm hiện nay

Sơ đồ sau minh họa một chu trình: thăm dò dẫn đến các mẫu
mới hình thành, kiểm chứng dẫn đến các phương pháp đã được xác lập, ứng dụng dẫn đến những thách thức mới,
và đổi mới đưa chu trình trở lại giai đoạn thăm dò.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Tài nguyên

### Tài nguyên MCP chính thức
- [Trang web Model Context Protocol](https://modelcontextprotocol.io/)
- [Đặc tả Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Tài liệu MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Công cụ kiểm thử trực quan dành cho máy chủ MCP

### Các bài viết về thiết kế ngữ cảnh
- [Đừng xây dựng hệ thống đa tác tử: Các nguyên tắc thiết kế ngữ cảnh](https://cognition.ai/blog/dont-build-multi-agents) - Những góc nhìn của Walden Yan về các nguyên tắc thiết kế ngữ cảnh
- [Hướng dẫn thực tiễn xây dựng tác tử](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Hướng dẫn của OpenAI về thiết kế tác tử hiệu quả
- [Xây dựng tác tử hiệu quả](https://www.anthropic.com/engineering/building-effective-agents) - Phương pháp phát triển tác tử của Anthropic

### Nghiên cứu liên quan
- [Tăng cường truy xuất động cho mô hình ngôn ngữ lớn](https://arxiv.org/abs/2310.01487) - Nghiên cứu về các phương pháp truy xuất động
- [Lạc giữa đoạn giữa: Cách mô hình ngôn ngữ sử dụng ngữ cảnh dài](https://arxiv.org/abs/2307.03172) - Nghiên cứu quan trọng về các mô hình xử lý ngữ cảnh
- [Tạo ảnh phân cấp dựa trên văn bản với CLIP Latents](https://arxiv.org/abs/2204.06125) - Bài báo về DALL-E 2 với những hiểu biết về cấu trúc ngữ cảnh
- [Khám phá vai trò của ngữ cảnh trong kiến trúc mô hình ngôn ngữ lớn](https://aclanthology.org/2023.findings-emnlp.124/) - Nghiên cứu gần đây về xử lý ngữ cảnh
- [Cộng tác đa tác tử: Khảo sát tổng quan](https://arxiv.org/abs/2304.03442) - Nghiên cứu về hệ thống đa tác tử và những thách thức của chúng

### Tài nguyên bổ sung
- [Quản lý lịch sử hội thoại và cửa sổ ngữ cảnh](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Lựa chọn cộng đồng động](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Tài liệu Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Bộ công cụ Microsoft Foundry dành cho Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Tiếp theo là gì 

**Trước:** [Tích hợp tác tử Foundry](../mcp-foundry-agent-integration/README.md) ·
**Tiếp:** [Vận chuyển tùy chỉnh MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->