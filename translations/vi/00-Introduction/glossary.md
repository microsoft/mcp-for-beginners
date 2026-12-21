# Bảng thuật ngữ MCP

Hãy dùng bảng thuật ngữ này khi gặp một thuật ngữ chưa quen, sau đó quay lại
[hướng dẫn học tập](../study_guide.md) hoặc [phần giới thiệu](./README.md).
Các định nghĩa mô tả MCP, không phải giao diện của bất kỳ ứng dụng máy chủ nào.
Ba mục cuối cùng là tên các sản phẩm Microsoft Foundry và một mẫu khóa học.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các tham chiếu giao thức bên dưới đã được kiểm tra vào ngày 3 tháng 12 năm 2026.

## Tìm thuật ngữ

[MCP](#model-context-protocol-mcp), [Máy chủ lưu trữ](#host), [Máy khách](#client),
[Máy chủ](#server), [LLM](#large-language-model-llm), [Tác tử](#agent),
[Công cụ](#tool), [Tài nguyên](#resource), [Lời nhắc](#prompt),
[Ngữ cảnh](#context), [Truyền tải](#transport), [stdio](#stdio),
[HTTP có thể truyền luồng](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Lược đồ](#schema), [SDK](#software-development-kit-sdk),
[Khám phá](#discovery), [Khả năng](#capability),
[Siêu dữ liệu yêu cầu](#request-metadata), [Kiểu kết quả](#result-type),
[Không trạng thái](#stateless), [Yêu cầu cung cấp thông tin](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Phần mở rộng](#extension),
[Tác vụ](#task), [Xác thực](#authentication),
[Ủy quyền](#authorization), [OAuth](#oauth), [Mã thông báo](#access-token),
[Phạm vi](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Chèn lời nhắc](#prompt-injection), [Chú thích công cụ](#tool-annotation),
[Phân trang](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Phép nhúng](#embedding), [Roots](#roots), [Lấy mẫu](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Cầu nối MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Một giao thức mở để trao đổi ngữ cảnh và gọi các khả năng giữa
các ứng dụng và máy chủ. MCP chuẩn hóa ranh giới giữa máy khách/và máy chủ, chứ không chuẩn hóa
API dùng để gọi mô hình. Bắt đầu với [phần giới thiệu](./README.md).

## Máy chủ lưu trữ

Ứng dụng điều phối giao diện người dùng, quyền truy cập mô hình, quyền hạn
và các máy khách MCP. Ví dụ: một trình soạn thảo có thể là máy chủ lưu trữ. Máy chủ lưu trữ quyết định có
gửi lời gọi công cụ do mô hình đề xuất hay không; bản thân mô hình không phải là máy khách MCP.

## Máy khách

Thành phần giao thức do máy chủ lưu trữ tạo ra để giao tiếp với một máy chủ MCP.
Một máy chủ lưu trữ có thể quản lý nhiều máy khách, mỗi máy khách được liên kết với một máy chủ khác nhau.
Tìm hiểu sự khác biệt trong [các khái niệm cốt lõi](../01-CoreConcepts/README.md).

## Máy chủ

Một tiến trình cục bộ hoặc dịch vụ từ xa cung cấp các khả năng MCP, chẳng hạn như công cụ,
tài nguyên và lời nhắc. Máy chủ máy tính có thể cung cấp một `add` công cụ mà không cần
chạy LLM. Hãy thử [máy chủ đầu tiên](../03-GettingStarted/01-first-server/README.md).

## Mô hình ngôn ngữ lớn (LLM)

Mô hình xử lý và tạo ra ngôn ngữ. Một ứng dụng có thể cung cấp cho LLM
mô tả công cụ và yêu cầu mô hình đề xuất các lời gọi. Ứng dụng vẫn kiểm soát
việc thực thi và những kết quả được chia sẻ với mô hình.

## Tác tử

Quy trình làm việc của ứng dụng sử dụng mô hình để giúp lựa chọn hành động nhằm đạt mục tiêu.
Tác tử có thể sử dụng các công cụ MCP, nhưng MCP không định nghĩa vòng lặp lập kế hoạch của tác tử hoặc
tự động cấp quyền cho tác tử hành động.

## Công cụ

Thao tác có tên mà máy khách có thể gọi với các đối số có cấu trúc, chẳng hạn như
`add(a, b)` hoặc tìm kiếm tài liệu. Công cụ có thể gây ra tác dụng phụ. Lược đồ đầu vào
mô tả các đối số hợp lệ; lược đồ không cấp quyền thực thi chúng.

## Tài nguyên

Dữ liệu do máy chủ cung cấp thông qua URI, chẳng hạn như tài liệu hoặc lược đồ cơ sở dữ liệu.
Mẫu tài nguyên mô tả một nhóm URI có tham số. Biết URI của
tài nguyên không đồng nghĩa với việc được cấp quyền truy cập nội dung của tài nguyên đó.

## Lời nhắc

Trong cách dùng AI thông thường, nội dung đầu vào hoặc chỉ dẫn được cung cấp cho mô hình. Một **lời nhắc MCP**
là mẫu thông điệp có thể tái sử dụng do máy chủ cung cấp, để máy khách truy xuất,
có thể kèm theo các đối số. Việc truy xuất lời nhắc tự nó không gọi mô hình.
So sánh [công cụ, tài nguyên và lời nhắc](../04-PracticalImplementation/README.md).

## Ngữ cảnh

Thông tin được cung cấp để giúp mô hình hoặc ứng dụng thực hiện một tác vụ, chẳng hạn như
đoạn trích tài liệu hoặc kết quả công cụ. Ngữ cảnh không tự động đáng tin cậy và
không thay thế quyền hạn. Tìm hiểu về
[ngữ cảnh tường minh](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Truyền tải

Cơ chế truyền tải thông điệp giao thức. MCP định nghĩa các liên kết stdio và HTTP có thể truyền
luồng; cả hai đều mang cùng ngữ nghĩa thông điệp cốt lõi. Xem
[tổng quan về truyền tải](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Đầu vào tiêu chuẩn và đầu ra tiêu chuẩn, dùng để trao đổi thông điệp với một tiến trình con
do máy khách khởi chạy. Gửi nhật ký chẩn đoán đến đầu ra lỗi tiêu chuẩn (`stderr`),
chứ không phải đầu ra tiêu chuẩn của giao thức (`stdout`). Hãy thử
[bài học về stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP có thể truyền luồng

Phương thức truyền tải HTTP tiêu chuẩn cho MCP. Mỗi thông điệp là một yêu cầu POST HTTP đến một
điểm cuối MCP; phản hồi có thể là JSON hoặc luồng SSE trong phạm vi yêu cầu. Phương thức này không
yêu cầu phiên giao thức MCP. Hãy thử
[truyền luồng HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Sự kiện do máy chủ gửi (SSE)

Định dạng phản hồi HTTP để truyền các sự kiện từ máy chủ. HTTP có thể truyền luồng
có thể dùng cách đóng khung SSE; điều đó không giống với phương thức truyền tải HTTP+SSE đã lỗi thời.
Phản hồi SSE không chứng minh rằng mô hình đang truyền luồng văn bản được tạo ra.

## JSON-RPC

Định dạng thông điệp có cấu trúc cho các yêu cầu, phản hồi, lỗi và thông báo.
MCP sử dụng JSON-RPC 2.0. Yêu cầu có ID để đối chiếu với phản hồi;
thông báo không yêu cầu phản hồi.

## Lược đồ

Mô tả có thể đọc bằng máy về cấu trúc dữ liệu. Lược đồ đầu vào của công cụ dùng
JSON Schema để mô tả các đối số, chẳng hạn như thuộc tính bắt buộc và kiểu số.
Việc xác thực kiểm tra cấu trúc, chứ không kiểm tra thao tác có được cấp quyền hay không.

## Bộ công cụ phát triển phần mềm (SDK)

Thư viện và các công cụ hỗ trợ để triển khai máy khách hoặc máy chủ bằng một
ngôn ngữ lập trình. Phiên bản gói SDK và bản sửa đổi đặc tả MCP
là các mã định danh khác nhau. Hãy kiểm tra riêng các phần phụ thuộc của ví dụ và phiên bản
giao thức được hỗ trợ trong [Bắt đầu](../03-GettingStarted/README.md).

## Khám phá

Tìm các phiên bản và khả năng mà máy chủ công bố thông qua
`server/discover`. Khám phá không phải là xác thực, và việc công bố hỗ trợ không đồng nghĩa với
quyền gọi công cụ. Xem
[khám phá máy chủ](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Khả năng

Khai báo rằng máy khách hoặc máy chủ hỗ trợ một tính năng. Máy khách đưa các
khả năng của mình vào mỗi yêu cầu; máy chủ công bố khả năng thông qua quá trình khám phá.
Một tính năng tùy chọn yêu cầu cả hai phía đều hỗ trợ tính năng tương ứng.
Xem [kiến trúc](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Siêu dữ liệu yêu cầu

Thông tin giao thức được truyền trong các trường `_meta` của yêu cầu, bao gồm phiên bản
và các khả năng của máy khách. HTTP có thể truyền luồng cũng phản ánh một số trường được chọn
trong các tiêu đề. Siêu dữ liệu không phải bằng chứng về danh tính của bên gọi.

## Kiểu kết quả

Trường `resultType` xác định loại kết quả giao thức thành công,
chẳng hạn như `complete` hoặc `input_required`. Lỗi JSON-RPC là một phản hồi lỗi riêng biệt,
không phải kết quả thành công. Tìm hiểu thêm trong
[bài học về các tính năng giao thức](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Không trạng thái

Mỗi yêu cầu giao thức tự chứa đầy đủ, thay vì dựa vào bước bắt tay khởi tạo hoặc phiên giao thức
trước đó. Ứng dụng vẫn có thể quản lý trạng thái một cách tường minh,
ví dụ thông qua các tham chiếu được cấp quyền. Không trạng thái
không có nghĩa là mọi thao tác đều có thể lặp lại hoặc an toàn để thử lại.

## Yêu cầu cung cấp thông tin

Cách để máy chủ yêu cầu người dùng cung cấp thêm thông tin trong một phản hồi.
Máy chủ lưu trữ hiển thị yêu cầu và thu thập thông tin đầu vào đã được chấp thuận. Trong
giao thức hiện tại, việc này dùng mẫu MRTR, không phải lệnh gọi lại không được yêu cầu từ máy chủ.

## Yêu cầu nhiều lượt khứ hồi (MRTR)

Mẫu trong đó máy chủ trả về `input_required`, máy khách lấy thông tin đầu vào
được yêu cầu, rồi máy khách thử lại thao tác kèm theo phản hồi đầu vào
và trạng thái yêu cầu không công khai. Yêu cầu mới vẫn phải được cấp quyền.
Xem định nghĩa chính thức về [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Phần mở rộng

Bổ sung tùy chọn cho MCP, yêu cầu hỗ trợ khả năng một cách tường minh.
Các phần mở rộng không tự động khả dụng trong mọi máy chủ lưu trữ hoặc máy chủ.
Ví dụ bao gồm Tasks và MCP Apps; xem
[tổng quan về đặc tả](https://modelcontextprotocol.io/specification/2026-07-28).

## Tác vụ

Trong phần mở rộng Tasks tùy chọn, một thao tác chạy lâu được biểu diễn bằng một
tham chiếu mà máy khách có thể dùng để kiểm tra tiến độ và truy xuất kết quả.
Đây không giống một lời gọi công cụ thông thường hay một bài tập trong chương trình học.
Đọc [các khái niệm cốt lõi](../01-CoreConcepts/README.md) trước khi sử dụng phần mở rộng này.

## Xác thực

Xác định ai hoặc thứ gì đang gửi yêu cầu. Ví dụ: xác thực thông tin xác thực
có thể xác định danh tính của bên gọi. Điều này khác với việc quyết định
danh tính đó được phép thực hiện thao tác cụ thể nào.

## Ủy quyền

Quyết định bên gọi đã xác thực được phép truy cập hoặc thực hiện những gì. Áp dụng việc này cho từng
thao tác và tài nguyên được yêu cầu, chứ không chỉ tại thời điểm kết nối.
Bắt đầu với [bảo mật MCP](../02-Security/README.md).

## OAuth

Khung cho quyền truy cập được ủy quyền bằng mã thông báo truy cập. Trong luồng
ủy quyền HTTP của MCP, máy chủ MCP là máy chủ tài nguyên được bảo vệ và máy khách MCP
lấy mã thông báo từ máy chủ ủy quyền. Chỉ riêng OAuth không phải là giao thức
đăng nhập người dùng; OpenID Connect bổ sung lớp danh tính.
Xem [ủy quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [bài tập OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Mã thông báo truy cập

Thông tin xác thực được gửi đến một dịch vụ được bảo vệ. Máy chủ phải xác thực
mã thông báo, bao gồm bên phát hành, đối tượng nhận dự kiến, thời hạn hết hạn và các
quyền hạn áp dụng. Tuyệt đối không ghi nhật ký mã thông báo hoặc chuyển tiếp mã thông báo dành cho một dịch vụ đến
dịch vụ khác như một cách tắt.

## Phạm vi

Quyền có tên được yêu cầu hoặc cấp thông qua luồng ủy quyền.
Phạm vi giới hạn quyền truy cập; nó không thay thế việc kiểm tra dữ liệu hoặc
thao tác cụ thể. Chỉ yêu cầu những quyền cần thiết.

## Khóa chứng minh cho việc trao đổi mã (PKCE)

Biện pháp bảo vệ OAuth gắn quy trình trao đổi mã ủy quyền với một bí mật do
máy khách tạo ra, gọi là mã xác minh. Yêu cầu ủy quyền gửi một thử thách
được tạo ra từ mã này; yêu cầu mã thông báo chứng minh rằng bên gửi biết mã xác minh.
Ủy quyền MCP sử dụng phương thức thử thách S256.

## JSON Web Token (JWT)

Định dạng để biểu diễn các xác nhận, thường được dùng làm mã thông báo truy cập. JWT được ký
không đáng tin cậy chỉ vì có thể giải mã: hãy xác minh chữ ký, bên phát hành,
đối tượng nhận, thời hạn hết hạn và các quyền hạn áp dụng trước khi chấp nhận.
Xem [xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md).

## Tài liệu siêu dữ liệu mã máy khách (CIMD)

Tài liệu siêu dữ liệu OAuth của máy khách được truy xuất bằng URL HTTPS làm mã máy khách.
Máy chủ ủy quyền xác thực tài liệu và các vị trí chuyển hướng đã đăng ký
của tài liệu. Tài liệu mô tả máy khách; nó không cấp quyền truy cập dữ liệu.
Xem [ủy quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Đăng ký máy khách động (DCR)

Cơ chế OAuth để đăng ký máy khách theo cách lập trình. DCR đã lỗi thời
trong MCP 2026-07-28; các tích hợp mới nên dùng Tài liệu siêu dữ liệu mã máy khách
hoặc đăng ký trước tùy trường hợp. Ví dụ
[so sánh](../02-Security/samples/cimd-dcr-auth/README.md)
vẫn giữ lại một quy trình cũ để học tập, không phải lựa chọn mặc định cho công việc mới.

## Chèn lời nhắc

Nội dung không đáng tin cậy cố gắng hướng mô hình hoặc ứng dụng rời khỏi
các chỉ dẫn dự kiến. Trang được truy xuất hoặc kết quả công cụ có thể chứa nội dung
như vậy. Hãy coi văn bản bên ngoài là dữ liệu và thực thi quyền hạn bên ngoài mô hình.
Tìm hiểu về [các biện pháp kiểm soát bảo mật](../02-Security/mcp-security-controls.md).

## Chú thích công cụ

Siêu dữ liệu gợi ý về một công cụ, chẳng hạn như `readOnlyHint`, `destructiveHint`, hoặc
`idempotentHint`. Gợi ý giúp máy khách giải thích hoặc xử lý các lệnh gọi; chúng không phải là
biện pháp thực thi bảo mật hay bằng chứng cho thấy công cụ an toàn.

## Phân trang

Trả về một phần giới hạn của danh sách cùng với con trỏ để lấy trang tiếp theo.
Cách này giới hạn kích thước phản hồi và cho phép máy khách chủ động truy xuất phần còn lại.
Thử [phân trang](../04-PracticalImplementation/pagination/README.md).

## Tạo sinh tăng cường truy xuất (RAG)

Một mô hình ứng dụng truy xuất thông tin liên quan và cung cấp thông tin đó cho
mô hình trước khi tạo câu trả lời. MCP có thể cung cấp công cụ hoặc dữ liệu truy xuất,
nhưng không định nghĩa hay đảm bảo chất lượng của quy trình RAG.
Khám phá [các bài thực hành về cơ sở dữ liệu và RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Biểu diễn nội dung bằng số, được dùng cho các thao tác như tìm kiếm độ tương đồng.
Độ tương đồng không chứng minh kết quả chính xác hoặc bạn được phép truy cập kết quả đó.
Thử [tìm kiếm ngữ nghĩa](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Một tính năng MCP đã lỗi thời dùng để mô tả các vị trí hệ thống tệp có liên quan.
Roots chỉ cung cấp thông tin, không phải ranh giới kiểm soát truy cập. Với công việc mới, hãy truyền
các đường dẫn đã được phê duyệt qua đối số công cụ, URI tài nguyên hoặc cấu hình máy chủ,
và thực thi kiểm soát truy cập độc lập.

## Lấy mẫu

Một tính năng MCP đã lỗi thời, qua đó máy chủ có thể yêu cầu ứng dụng khách tạo nội dung bằng mô hình.
Điều này không có nghĩa là tính năng tạo nội dung thông thường bằng mô hình đã lỗi thời.
Đối với các tích hợp phía máy chủ mới, hãy sử dụng API của nhà cung cấp mô hình
được cấp quyền rõ ràng; xem [tạo nội dung trực tiếp từ nhà cung cấp](../05-AdvancedTopics/mcp-sampling/README.md).
Sổ đăng ký [các tính năng lỗi thời](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
chính thức phân biệt các tính năng lỗi thời với những tính năng đã bị gỡ bỏ.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code: một tiện ích mở rộng để xây dựng
và kiểm thử tác tử, mô hình và máy chủ MCP ngay trong trình soạn thảo. Đây là
công cụ phát triển, không phải điểm cuối MCP, dù có thể tạo khung mã khởi đầu
cho [Foundry Toolbox](#foundry-toolbox). Đây không phải là [cầu nối MCP](#mcp-bridge).
Thử [bài học về Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
hoặc đọc [tổng quan trên Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Một điểm cuối MCP được quản lý trong dự án Microsoft Foundry. Công cụ này cung cấp cho tác tử một
điểm cuối để truy cập nhiều công cụ, chẳng hạn như máy chủ MCP, OpenAPI, A2A và tìm kiếm web,
và cần Azure (các tài nguyên trả phí). Công cụ được đánh dấu `require_approval=always`
không chặn `tools/call`; mã của tác tử phải hỏi người dùng trước.
Khả năng tương thích với MCP 2026-07-28 chưa được kiểm thử
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
So sánh [Foundry Toolkit](#foundry-toolkit) và [cầu nối MCP](#mcp-bridge), hoặc
đọc [tổng quan về Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Cầu nối MCP

Trong khóa học này, mã máy chủ cung cấp các công cụ của máy chủ MCP cho tác tử Foundry
dưới dạng công cụ hàm. Máy chủ kiểm tra danh sách cho phép, yêu cầu bạn phê duyệt từng
lời gọi, thực thi lời gọi bằng ứng dụng khách MCP rồi trả về kết quả. Đây là một mô hình
trong khóa học, không phải sản phẩm của Microsoft, và khác với
[Foundry Toolbox](#foundry-toolbox) và [Foundry Toolkit](#foundry-toolkit).
Xem [bài học 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
và [gọi hàm trong Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Tiếp tục tìm hiểu

Quay lại [lộ trình học tập năm giai đoạn](../study_guide.md#five-stage-learning-path)
hoặc [các khái niệm cốt lõi](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->