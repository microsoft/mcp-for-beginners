# Chạy cùng một lời gọi trên hai bản sao thực

> Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bài tự chọn này mở rộng [bài thực hành 10, các chiến lược triển khai](../README.md). Bạn sẽ khởi chạy
hai máy chủ MCP dưới dạng các tiến trình hệ điều hành riêng biệt, đặt một proxy round-robin
phía trước chúng và cho chúng dùng chung một kho lưu trữ. Sau đó, bạn cố ý làm hỏng một máy chủ
và kiểm tra để bảo đảm bên gọi không nhận ra.

Hãy hình dung một quầy gửi áo có hai nhân viên và một giá treo chung. Số trên vé của bạn nằm
trên giá, chứ không nằm trong trí nhớ của nhân viên, nên nhân viên nào cũng có thể lấy
áo cho bạn. Nhân viên vẫn kiểm tra vé có thuộc về bạn hay không. Nếu một người
nghỉ giải lao, người kia vẫn tiếp tục làm việc với cùng giá treo đó.

Phần thực hành trên máy cục bộ mất khoảng 45–60 phút. Phần Azure là tùy chọn.

## Bạn sẽ học được

- Vì sao máy chủ theo phiên bản 2026-07-28 không cần ghim phiên, và thứ gì thay thế nó.
- Cách một mã định danh do máy chủ cấp vẫn được ràng buộc với bên gọi đã tạo ra nó trên
  mọi bản sao.
- Cách thử lại an toàn khi một bản sao gặp sự cố sau khi đã ghi nhận thay đổi: một JSON-RPC
  `id`, cùng một khóa thao tác ứng dụng và không gây tác dụng phụ trùng lặp.
- Cách một `traceparent` W3C `_meta` cho phép bạn kết hợp các span từ những
  bản sao khác nhau.
- Cách đo độ trễ khởi động lạnh và khởi động ấm, số lượt gọi trên mỗi bản sao và các thao tác
  kho lưu trữ, rồi chuyển các số liệu đó thành ước tính *chi phí*.
- Vì sao một luồng `subscriptions/listen` dài và giới hạn thời gian của serverless kéo theo
  những hướng khác nhau.

## Điều kiện tiên quyết

- Hoàn thành bài [yêu cầu không trạng thái và mã định danh tường minh](../../../03-GettingStarted/17-stateless-core/README.md).
  Bài thực hành này chuyển các bản sao trong cùng tiến trình thành các tiến trình thực.
- Đọc bài [đăng ký và sự kiện thay đổi](../../../03-GettingStarted/19-subscriptions/README.md)
  để xem bảng đối chiếu ở phần sau của bài thực hành này.
- CPython 3.13.17 (phiên bản mục tiêu của khóa học) và `mcp==2.3.0`. Các lần chạy được ghi lại
  bên dưới sử dụng CPython 3.13.14 trên Windows.
- Không cần Docker, tài khoản đám mây, API mô hình hay thông tin xác thực cho phần chạy trên máy cục bộ.

## Cách các thành phần của bộ kiểm thử kết hợp với nhau

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Tệp | Vai trò |
| --- | --- |
| `server.py` | Một bản sao. HTTP có thể truyền luồng theo kiểu không trạng thái `MCPServer` với phản hồi JSON. Các công cụ `create_basket`, `add_item`, và `view_basket`. Ánh xạ token bearer thành một principal, thêm `x-replica` và `x-replica-pid` các tiêu đề phản hồi, đồng thời cung cấp `/healthz`. |
| `balancer.py` | Một reverse proxy round-robin nhỏ. Proxy không bao giờ ghim bên gọi vào một bản sao. Nếu không thể kết nối, nó thử bản sao tiếp theo. Nếu một bản sao gặp sự cố sau khi yêu cầu được gửi đi, proxy trả về `502` cùng với `x-upstream-error: after-send`, vì proxy không thể biết liệu công cụ đã ghi nhận thay đổi hay chưa. |
| `fleet.py` | Khởi chạy cả hai bản sao và bộ cân bằng tải trên các cổng loopback tạm thời, chờ `/healthz` với thời hạn chờ, rồi dừng hoặc khởi động lại một bản sao. |
| `client.py` | Chạy kịch bản, ghi nhận bản sao đã xử lý từng yêu cầu, thử lại an toàn và in các số liệu đo được. |
| `cost_estimate.py` | Chuyển các số liệu đo được thành ước tính chi phí có gắn nhãn. |
| `test_two_replicas.py` | Bảy bài kiểm thử chứng minh các bất biến. |
| `Dockerfile`, `../infra/` | Triển khai Azure Container Apps tùy chọn. Các tác giả khóa học chưa chạy phần này. |

Bộ cân bằng tải là một tiến trình riêng thay vì cân bằng vòng tròn ở phía máy khách. Một
vòng lặp phía máy khách có thể tự chọn bản sao, nhưng khi đó máy khách sẽ biết
về các bản sao, trong khi bộ cân bằng tải thực tế phải che giấu điều đó. Với proxy,
máy khách chỉ thấy một URL, giống như khi sử dụng Azure.

## Chạy chương trình

Từ thư mục gốc của kho lưu trữ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Trên macOS hoặc Linux, hãy dùng `python3` nếu `python` không có trong PATH.

### Đầu ra dự kiến

ID tiến trình, cổng, ID dấu vết và thời gian đo được sẽ khác nhau trong mỗi lần chạy. Thứ tự bản sao
có thể bắt đầu bằng `B`. Đây là kết quả từ một lần chạy được ghi lại:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Mỗi `[A#9:502 -> B#10:200]` dấu vết liệt kê bản sao, `id`JSON-RPC và
mã trạng thái HTTP cho từng lần thử. Mã thoát trên Windows của tiến trình bị dừng là
`1`. Mã thoát `70` đến từ móc kiểm thử làm một bản sao gặp sự cố sau khi nó
ghi nhận thay đổi.

## Vì sao không cần ghim phiên

Đặc tả quy định MCP là một giao thức không trạng thái. Trong
[tính không trạng thái](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
các máy chủ **KHÔNG NÊN** yêu cầu máy khách sử dụng lại cùng một kết nối hoặc
tiến trình, và trạng thái trải dài qua nhiều yêu cầu **PHẢI** được tham chiếu bằng một
mã định danh tường minh mà máy khách gửi trong mỗi yêu cầu. Giao thức truyền tải
[HTTP truyền luồng](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
đã loại bỏ các phiên ở cấp giao thức, nên không có `Mcp-Session-Id` để định tuyến.

Vì vậy, mã của bạn cần đảm nhiệm hai việc:

1. **Lưu trạng thái bên ngoài tiến trình.** Cả hai bản sao đều mở cùng một tệp SQLite.
   Mỗi lần gọi công cụ mở một giao dịch ngắn riêng, và thao tác ghi dùng
   `BEGIN IMMEDIATE`, để hai tiến trình không bao giờ đan xen các phần ghi chưa hoàn tất.
2. **Ủy quyền cho mọi lần sử dụng mã định danh.** `create_basket` trả về một
   khó đoán `basket_id`, và kho lưu trữ ghi nhận principal sở hữu
   mã đó. `view_basket` và `add_item` tra cứu giỏ hàng *cùng* chủ sở hữu. bob
   nhận được cùng một `Basket unavailable` câu trả lời cho giỏ hàng của người khác như cho một giỏ hàng
   không tồn tại, vì vậy lỗi không xác nhận rằng mã định danh đó có
   thật hay không.

Vì cả hai việc đều được xử lý bằng mã và dữ liệu, thiết lập Azure Container Apps cho
[ghim phiên](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
vẫn giữ giá trị mặc định, `none`.

## Khởi động lại một bản sao mà vẫn giữ nguyên trạng thái

`fleet.kill("A")` kết thúc tiến trình của bản sao A. Nỗ lực kết nối của bộ cân bằng tải
thất bại, nên nó gửi yêu cầu đến B, nơi đọc giỏ hàng từ kho lưu trữ.
`fleet.restart("A")` khởi chạy một tiến trình mới với ID tiến trình và
cổng mới, rồi bộ cân bằng tải được thông báo địa chỉ mới. Sau đó, A đã khởi động lại xử lý một
giỏ hàng mà nó chưa từng thấy được tạo. Đó là đặc tính mở rộng ngang: không bản sao nào
sở hữu bất cứ thứ gì.

## Thử lại mà không gây tác dụng phụ trùng lặp

Tình huống lỗi nguy hiểm là khi một bản sao ghi nhận thay đổi rồi gặp sự cố trước khi
trả lời. Móc kiểm thử thực hiện chính xác việc đó với lời gọi `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Hai quy tắc giúp việc thử lại an toàn:

- **Một JSON-RPC `id` mới cho mỗi lần thử.** Trường `id` chỉ ghép một phản hồi
  với yêu cầu tương ứng. Đặc tả yêu cầu trường này phải khác mọi yêu cầu mà
  bên gửi vẫn đang chờ phản hồi, nhưng không nói gì về việc thao tác đã
  được thực hiện hay chưa. SDK cấp một `id` mới cho mỗi lần thử, vì vậy đừng
  dùng `id` trường này để phát hiện yêu cầu trùng lặp.
- **Cùng một khóa thao tác cho cùng một ý định.** `add_item` và
  `create_basket` yêu cầu một `operation_key`. Kho lưu trữ lưu từng khóa theo
  principal, cùng dấu vân tay của các đối số và kết quả, trong cùng một
  giao dịch với thay đổi. Lần gọi lặp lại với cùng đối số sẽ trả về
  kết quả đã lưu cùng với `replayed: true`. Lần gọi lặp lại với *các đối số khác* sẽ bị
  từ chối với `Operation key already used for a different request`.

`client.py` chỉ thử lại các công cụ chỉ đọc hoặc các lời gọi có kèm khóa thao tác.
Khóa và giỏ hàng sẽ hết hạn, nhờ đó kho lưu trữ luôn có giới hạn kích thước.

## Liên kết dấu vết qua các bản sao

Đặc tả dành riêng `traceparent`, `tracestate`và `baggage` các khóa
trong [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
cho W3C Trace Context. `client.py` gửi một ID dấu vết cho toàn bộ `cheese`
thao tác và một ID span mới cho mỗi lần thử:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Bộ cân bằng tải ghi nhật ký ID dấu vết mà nó chuyển tiếp, còn mỗi bản sao ghi một dòng nhật ký JSON
`tool_call` có `trace_id`, `parent_span_id`, `jsonrpc_id`và
`operation_key`. Trong đầu ra dự kiến, bản sao A ghi lại lần thử đã ghi nhận thay đổi,
còn bản sao B ghi lại lần phát lại, cả hai đều cùng ID dấu vết
`ba68082fee58d280957fa593d06a6a0d`. Tìm ID đó để thấy cả hai span.
Một `traceparent` không hợp lệ sẽ bị bỏ qua và bản sao bắt đầu một dấu vết mới.

Bài thực hành này ghi các dòng nhật ký thay vì xuất các span OpenTelemetry, vì vậy bạn
có thể đọc chúng mà không cần bộ thu thập. Tên trường cũng tương ứng với những gì
một bộ xuất sẽ gửi đi.

## Đo độ trễ, số lượt gọi và thao tác kho lưu trữ

Bảng độ trễ có một hàng cho mỗi tiến trình *bản sao*, vì vậy bản sao được khởi động lại
sẽ có một hàng mới:

- **Thời gian khởi động (ms)**: tính từ lúc khởi chạy tiến trình đến khi tiến trình hoạt động bình thường `/healthz`.
- **Độ trễ lạnh (ms)**: yêu cầu MCP đầu tiên mà tiến trình đó xử lý.
- **P50 độ trễ ấm (ms)**: trung vị của các yêu cầu còn lại.
- **Số yêu cầu** và **các thao tác kho lưu trữ**: được máy khách đếm, bởi từng
  tuyến `/stats` của bản sao và qua các dòng nhật ký. Các bài kiểm thử xác nhận rằng
  cả ba đều khớp nhau.

Đây là các số đo loopback trên một máy. Chúng cho thấy thời gian được dùng vào đâu,
chẳng hạn như lúc khởi động trình thông dịch, nhưng không phải độ trễ trên đám mây. Các bài kiểm thử xác nhận
các bất biến chứ không đặt ngưỡng thời gian: cả hai bản sao đều xử lý yêu cầu và trạng thái vẫn được giữ nguyên.

## Ước tính chi phí dựa trên số liệu đã đo

`cost_estimate.py` là một **ước tính**, được gắn nhãn là thông lệ kỹ thuật. Đây
không phải hóa đơn, bảng giá hay yêu cầu của giao thức:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Khóa học không cung cấp giá vì giá thay đổi và phụ thuộc vào khu vực cũng như
đơn vị tiền tệ. Sao chép `prices.example.json` thành `prices.json`, điền đơn giá
từ các trang định giá Azure được liên kết, rồi chạy:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Ước tính sử dụng kích thước vCPU và bộ nhớ tương ứng với `infra/main.bicep`. Ước tính
không trừ phần miễn phí hằng tháng, vì phần đó được dùng chung cho mọi
ứng dụng trong gói đăng ký của bạn. Tính tỷ lệ tuyến tính sẽ ước tính thừa tài nguyên tính toán cho ứng dụng bận rộn và
ước tính thiếu khi `minReplicas` giữ các bản sao nhàn rỗi luôn chạy; vì vậy hãy so sánh ước tính
với số liệu thực tế nếu bạn triển khai.

## Luồng kéo dài so với giới hạn dịch vụ lưu trữ

Các lời gọi công cụ ngắn phù hợp với hầu hết mọi máy chủ lưu trữ. Một `subscriptions/listen` luồng
thì khác: đó là một yêu cầu có phản hồi duy trì trạng thái mở.

| Câu hỏi | `subscriptions/listen` (giao thức) | Azure Container Apps | Azure Functions, trình kích hoạt HTTP |
| --- | --- | --- | --- |
| Một yêu cầu có thể kéo dài bao lâu? | Giao thức không quy định giới hạn tối đa. Luồng duy trì trạng thái mở cho đến khi máy khách hủy, máy chủ kết thúc hoặc kết nối truyền tải đóng. | Ingress [thời gian chờ yêu cầu là 240 giây](https://learn.microsoft.com/azure/container-apps/ingress-overview). Ingress Premium, chạy trên hồ sơ khối lượng công việc chuyên dụng có tính phí, bổ sung [thời gian chờ yêu cầu nhàn rỗi từ 4–30 phút](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (mặc định là 4). | Một hàm được kích hoạt bằng HTTP phải phản hồi trong vòng [230 giây](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) trên mọi gói. Sau đó, bên gọi nhận được `502` trong khi hàm vẫn tiếp tục chạy. |
| Giới hạn thời gian thực thi riêng | Không có. | Không có giới hạn cho mỗi yêu cầu ngoài ingress. Các bản sao chạy cho đến khi được thu hẹp quy mô. | Thời gian chờ của hàm: Consumption mặc định 5 phút, tối đa 10 phút. Flex Consumption, Premium và Dedicated: mặc định 30 phút. |
| Điều gì xảy ra khi luồng kết thúc bất ngờ? | Kết nối truyền tải [đóng mà không có kết quả hoàn tất](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Máy khách có thể kết nối lại, phải gửi lại `subscriptions/listen` và nên lấy trạng thái hiện tại, vì các thông báo đã bỏ lỡ sẽ không được phát lại. | Các quy tắc giao thức vẫn như cũ. Việc thu hẹp quy mô hoặc một phiên bản mới cũng có thể kết thúc các luồng đang mở. | Các quy tắc giao thức vẫn như cũ, nhưng tình huống này xảy ra thường xuyên hơn nhiều. |
| Mức độ phù hợp với bài thực hành này | Không sử dụng. Các công cụ trong bài thực hành này là những lời gọi ngắn. | Phù hợp với các lời gọi ngắn. Luồng dài cần máy khách có khả năng kết nối lại và tải lại dữ liệu. | Phù hợp với các lời gọi ngắn. Luồng lắng nghe kéo dài không phù hợp với giới hạn HTTP. |

Giới hạn dịch vụ lưu trữ là đặc điểm của nền tảng. Việc có chấp nhận kết nối lại thường xuyên hay không là
thông lệ kỹ thuật, không phải yêu cầu của giao thức. Chưa xác minh liệu giới hạn 240 giây của
Container Apps có cắt luồng vẫn đang gửi sự kiện hay không
trong trường hợp này. Hãy kiểm thử trên môi trường triển khai của bạn trước khi dựa vào hành vi đó.

## Tùy chọn: triển khai lên Azure Container Apps với ngân sách hạn chế

> [!IMPORTANT]
> **TRIỂN KHAI CHƯA ĐƯỢC XÁC MINH.** Các tác giả khóa học đã biên dịch và chạy lint
> `infra/main.bicep` bằng Bicep CLI 0.49.2, nhưng chưa xây dựng image hoặc
> triển khai nó. Các bước này tạo ra những tài nguyên có tính phí: một Basic
> container registry, một tài khoản lưu trữ, một không gian làm việc Log Analytics và một
> ứng dụng vùng chứa. Ngân sách gửi cảnh báo nhưng không ngăn chi tiêu, và dữ liệu chi phí
> có thể chậm từ 8–24 giờ. Hãy xóa toàn bộ tài nguyên khi hoàn tất.

`infra/main.bicep` giữ cho lần triển khai gọn nhẹ:

- `minReplicas: 0` theo mặc định, vì vậy ứng dụng [giảm quy mô về 0](https://learn.microsoft.com/azure/container-apps/scale-app)
  và không phát sinh phí sử dụng khi nhàn rỗi.
- `maxReplicas: 2`, mức tối đa mà mẫu cho phép.
- Gắn kết phiên `none`, chế độ bản sửa đổi đơn và 0.25 vCPU với 0.5 GiB cho mỗi
  bản sao.
- Giới hạn lượng dữ liệu nhập hằng ngày của Log Analytics và thời gian lưu giữ 30 ngày.
- Ngân sách hằng tháng với cảnh báo ở mức 50% và 90% chi phí thực tế, và 100% chi phí
  dự báo.
- Ảnh được tải bằng danh tính được quản lý, còn các token bearer ngẫu nhiên được truyền dưới dạng
  bí mật. Máy chủ từ chối khởi động ngoài loopback khi dùng các token
  mẫu công khai.

> [!WARNING]
> Mẫu gắn tệp SQLite từ một vùng chia sẻ Azure Files. Điều đó giúp
> bài thực hành này chỉ có một thành phần cần vận hành, nhưng SQLite trên hệ thống tệp mạng
> chỉ an toàn khi mức đồng thời thấp, theo
> [hướng dẫn riêng của SQLite](https://www.sqlite.org/useovernet.html). Với lưu lượng
> thực tế, hãy đặt cùng hợp đồng lưu trữ vào cơ sở dữ liệu được quản lý.

Triển khai bằng PowerShell 7 và Azure CLI. `az acr build` xây dựng ảnh trong
Azure, nên bạn không cần Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Tập lệnh in URL MCP và thiết lập `TWO_REPLICAS_TOKEN` và
`TWO_REPLICAS_BOB_TOKEN` trong phiên PowerShell mà không in chúng ra.

Để đo hai bản sao đang hoạt động, chỉ tăng mức tối thiểu trong lúc đo:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Để đo thời gian khởi động nguội, hãy đợi đến khi ứng dụng giảm quy mô về 0. Việc giảm quy mô
diễn ra sau một khoảng chờ, vì vậy hãy kiểm tra bằng
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Sau đó chạy lại ứng dụng khách. Yêu cầu đầu tiên của ứng dụng này bao gồm thời gian khởi động bản sao.

Tên bản sao lấy từ biến môi trường `CONTAINER_APP_REPLICA_NAME` .
Các thao tác lưu trữ và tương quan dấu vết lấy từ
[nhật ký bảng điều khiển trong Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Đo chi phí thực tế trong cổng Azure: mở **Cost Management** > **Cost
analysis**, đặt phạm vi thành nhóm tài nguyên của bạn, nhóm theo **Meter**, và dùng
độ chi tiết theo ngày. So sánh với kết quả `cost_estimate.py` và điều chỉnh
các giả định của bạn. Hãy chờ một ngày để dữ liệu xuất hiện.

Xóa toàn bộ tài nguyên:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Lệnh thứ hai sẽ in `false` khi quá trình xóa hoàn tất.

## Xác minh

Chạy các bài kiểm thử từ `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Kết quả mong đợi: `7 passed`. Mỗi bài kiểm thử khởi chạy một cặp bản sao riêng, vì vậy
toàn bộ bộ kiểm thử mất một hoặc hai phút. Thêm `-s` để xem bảng độ trễ.

| Tiêu chí | Kiểm thử |
| --- | --- |
| Các lệnh gọi luân phiên giữa hai tiến trình và một handle từ một bản sao vẫn hoạt động trên bản sao kia mà không cần tiêu đề phiên | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Một principal khác bị từ chối trên cả hai bản sao, và yêu cầu không có token sẽ nhận được `401` | `test_other_principal_is_denied_on_either_replica` |
| Dừng bản sao đã tạo handle, tiếp tục làm việc trên bản sao kia, khởi động lại bản sao đó và đọc cùng trạng thái trên cả hai; bob vẫn bị từ chối | `test_recycling_a_replica_preserves_authorized_state` |
| Sự cố sau khi commit được thử lại bằng một JSON-RPC mới `id` và cùng một khóa thao tác, không tạo mục trùng lặp; việc dùng lại khóa với đối số khác sẽ bị từ chối | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Một ID dấu vết liên kết bộ cân bằng và cả hai bản sao; một `traceparent` không hợp lệ sẽ bắt đầu dấu vết mới | `test_traceparent_correlates_spans_across_replicas` |
| Độ trễ khi khởi động nguội và ấm, số yêu cầu trên mỗi bản sao và thao tác lưu trữ được đo, đếm theo ba cách và đưa vào một ước tính có nhãn | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Một bản sao được liên kết ra ngoài loopback sẽ từ chối các token mẫu công khai | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Tự kiểm tra:

- Tại sao bộ cân bằng có thể chuyển đổi dự phòng khi xảy ra lỗi kết nối nhưng không thể sau khi nó đã
  gửi yêu cầu?
- Điều gì sẽ xảy ra nếu lần thử lại dùng cùng khóa thao tác nhưng thay đổi
  mục?
- Những con số nào trong bảng sẽ thay đổi trên Azure, và những con số nào sẽ giữ
  nguyên?

## Nguồn gốc tài liệu

Thông số kỹ thuật (2026-07-28):

- [Tính phi trạng thái](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  và [`_meta` ngữ cảnh dấu vết](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Truyền tải HTTP dạng luồng](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Đăng ký và hủy](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([bản phát hành](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, và `streamable_http_app()` với
  `stateless_http=True` và `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` chuyển tiếp `_meta`của ứng dụng khách, bao gồm
  `traceparent`: `src/mcp/server/mcpserver/context.py` và
  `src/mcp/server/context.py`.
- Một JSON-RPC mới `id` cho mỗi yêu cầu: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Một `502` từ bộ cân bằng được hiển thị dưới dạng `MCPError` với mã `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, trên Microsoft Learn:

- [Tổng quan về ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [gắn kết phiên](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  và [cài đặt ingress môi trường](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Quy tắc mở rộng quy mô và giới hạn bản sao](https://learn.microsoft.com/azure/container-apps/scale-app),
  [thăm dò tình trạng](https://learn.microsoft.com/azure/container-apps/health-probes),
  và [các điểm gắn lưu trữ Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Thanh toán và hạn mức miễn phí](https://learn.microsoft.com/azure/container-apps/billing)
  và [các biến môi trường tích hợp sẵn](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Thời gian chờ của Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  và [giới hạn trình kích hoạt HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Tạo ngân sách](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  và [giới hạn hằng ngày của Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Giá: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), và
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Các tác giả khóa học đã biên dịch và chạy lint cho `infra/main.bicep` (Bicep CLI 0.49.2,
không có cảnh báo) và phân tích cú pháp `infra/deploy.ps1` không có lỗi. Chưa xác minh:
việc triển khai mẫu, quá trình xây dựng ảnh, lần chạy tập lệnh triển khai,
khóa SQLite trên Azure Files, việc xóa ngân sách, các truy vấn KQL, chi phí thực tế,
và cách Container Apps hoặc Functions xử lý một luồng `subscriptions/listen`
kéo dài.

## Tiếp theo là gì

Quay lại [bài thực hành 10, chiến lược triển khai](../README.md), hoặc đọc
[mở rộng quy mô ứng dụng MCP phi trạng thái](../../../05-AdvancedTopics/mcp-scaling/README.md)
để tìm hiểu các mẫu triển khai trong môi trường production.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->