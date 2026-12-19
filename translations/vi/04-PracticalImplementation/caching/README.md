# Lưu bộ nhớ đệm cho danh mục mà không chia sẻ dữ liệu của tenant

Bài học này nhắm đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian ước tính:** 45–60 phút, không tính thời gian thiết lập
và tải xuống. Dùng CPython `3.13.17` và `mcp` SDK chính thức `2.3.0`.

Trước khi bắt đầu, hãy hoàn thành [bài học về phân trang](../pagination/README.md).
Bài học này dùng cùng ý tưởng danh mục và cùng các lệnh.

Tìm hiểu cách máy chủ cho khách biết kết quả còn mới trong bao lâu và ai có thể
dùng lại kết quả. Sau đó xem ứng dụng khách SDK phục vụ các lần đọc lặp lại từ bộ nhớ đệm. Máy chủ
có thể chạy [máy chủ](../../../../04-PracticalImplementation/caching/server.py) và [ứng dụng khách](../../../../04-PracticalImplementation/caching/client.py) dùng SDK chính thức.
Bản chuyển thể [TypeScript](typescript/README.md) chạy cùng các tình huống với
TypeScript SDK.

## Mục tiêu học tập

- Đặt `ttlMs` và `cacheScope` cho kết quả, hoặc điền chúng từ gợi ý áp dụng toàn máy chủ.
- Dự đoán những lệnh gọi nào của ứng dụng khách sẽ đến máy chủ và lệnh gọi nào được phục vụ từ bộ nhớ đệm,
  rồi chứng minh bằng cách đếm số yêu cầu.
- Chọn giá trị `cache_mode` cho một lệnh gọi riêng lẻ: `use`, `refresh`, hoặc `bypass`.
- Giữ kết quả riêng tư trong cùng một ngữ cảnh ủy quyền khi kho bộ nhớ đệm được
  chia sẻ.
- Vô hiệu hóa mục còn mới khi nhận được thông báo thay đổi, và tuyệt đối không lưu vào bộ nhớ đệm
  một lần thử lại (MRTR) nhiều lượt khứ hồi.
- Đo riêng độ ổn định của tiền tố prompt và tỷ lệ bộ nhớ đệm danh mục được sử dụng.

## Tại sao cần bộ nhớ đệm?

Ứng dụng khách thường yêu cầu cùng một danh sách hoặc tài nguyên nhiều lần: trước mỗi
lượt của mô hình, sau khi kết nối lại hoặc khi người dùng mở một bảng. Nếu câu trả lời
không thay đổi, mỗi yêu cầu đều lãng phí thời gian và năng lực máy chủ. Đặc tả
[về bộ nhớ đệm](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) cho phép máy chủ gắn hai gợi ý vào một kết quả hoàn chỉnh:

| Trường | Ý nghĩa | Ví dụ trong bài học này |
| --- | --- | --- |
| `ttlMs` | Số mili giây mà ứng dụng khách có thể xem kết quả là còn mới. `0` có nghĩa là hết hạn mới ngay lập tức. | Danh sách danh mục: `60000`. Trạng thái trực tiếp: `0`. |
| `cacheScope` | `"public"` nếu kết quả không có dữ liệu riêng của người dùng, `"private"` nếu có. | Các mục danh mục: `public`. Hồ sơ: `private`. |

Máy chủ **phải** bao gồm các gợi ý này trong kết quả hoàn chỉnh từ
`server/discover`, bốn phương thức danh sách và `resources/read`. Một kết quả
`input_required` từ một
[trao đổi nhiều lượt khứ hồi](../../03-GettingStarted/18-multi-round-trip/README.md)
không thể được lưu vào bộ nhớ đệm.

### TTL không phải là khoảng thời gian thăm dò

Hãy xem `ttlMs` như ngày nên dùng trước, chứ không phải đồng hồ báo thức. Ứng dụng khách kiểm tra
độ mới khi cần dữ liệu và chỉ tải lại nếu bản sao đã cũ.
Đặc tả nói rằng ứng dụng khách **KHÔNG NÊN** xem TTL là khoảng thời gian thăm dò
kích hoạt việc tự động tải lại trong nền. Các triển khai chọn cách thăm dò
thì **BẮT BUỘC** áp dụng độ lệch ngẫu nhiên và thời gian chờ tăng dần.

Bài kiểm tra lúc chưa có dữ liệu, dữ liệu còn mới và dữ liệu hết hạn sẽ xác nhận điều này: khi một mục hết hạn,
số yêu cầu không thay đổi cho đến khi mã của bạn đọc lại mục đó.

## Chạy ví dụ hoàn chỉnh

Từ thư mục này, dùng Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Ứng dụng khách khởi chạy máy chủ dưới dạng tiến trình con, đọc một số tài nguyên nhiều
lần và in kết quả nhận được. Mỗi phản hồi của máy chủ mang một số
tăng lên sau mỗi lần đọc đến được máy chủ. Số lặp lại có nghĩa là ứng dụng khách đã phục vụ lần đọc đó từ bộ nhớ đệm:
một lần đọc được phục vụ từ bộ nhớ đệm:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Đầu ra thực tế được thụt lề trên nhiều dòng. Hãy đọc như sau:

- Lần đọc mục thứ hai là một lần truy cập bộ nhớ đệm, nên nó lặp lại phản hồi 1.
- Trạng thái trực tiếp có `ttlMs: 0`, nên cả hai lần đọc đều đến máy chủ.
- Lần đọc hồ sơ thứ ba dùng `cache_mode="refresh"`. Lệnh này tải phản hồi 5
  và lưu lại, nên lần đọc thứ tư dùng lại phản hồi 5.

Nếu PowerShell chặn việc kích hoạt, hãy chạy `.\.venv\Scripts\python.exe` thay cho
trong `python` mỗi lệnh.

## Tìm hiểu máy chủ

[server.py](../../../../04-PracticalImplementation/caching/server.py) dùng SDK cấp thấp `Server` và đặt các gợi ý theo hai
cách:

- **Gợi ý áp dụng toàn máy chủ.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  điền cả hai trường cho mọi `resources/list` trang. Đặc tả yêu cầu
  mọi trang của cùng một danh sách phải dùng cùng `cacheScope`, và gợi ý áp dụng toàn máy chủ
  đảm bảo điều đó.
- **Giá trị theo từng kết quả.** Trình `resources/read` xử lý trả về `ttl_ms` và
  `cache_scope` trên mỗi `ReadResourceResult`, vì mỗi URI cần các giá trị
  khác nhau. Trường do trình xử lý đặt luôn được ưu tiên hơn gợi ý
  áp dụng toàn máy chủ.

| Tài nguyên | `ttlMs` | `cacheScope` | Lý do |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Giống nhau với mọi người và hiếm khi thay đổi. |
| `account://profile` | `30000` | `private` | Nội dung phụ thuộc vào người yêu cầu. |
| `status://live` | `0` | `private` | Thay đổi sau mỗi lần đọc. |
| `report://export` | `30000` | `private` | Yêu cầu một định dạng thông qua trao đổi nhiều lượt khứ hồi trước. Ứng dụng khách không bao giờ lưu kết quả này vào bộ nhớ đệm, bất kể các gợi ý nói gì. |

`resources/list` trả về sáu tài nguyên này, mỗi lần ba tài nguyên, nên trang thứ hai
có con trỏ `catalog-v1:3`. Văn bản hồ sơ và báo cáo cho biết
người gọi `build_server(caller=...)` nhận kết quả. Đối số đó đại diện cho
danh tính mà phần mềm trung gian xác thực của bạn phân giải; mặc định là "người dùng
đã đăng nhập".

Chỉ chọn `public` khi kết quả không chứa thông tin cụ thể của người gọi.
Một cổng dùng chung hoặc proxy có thể phục vụ kết quả công khai cho bất kỳ người dùng nào, ngay cả khi
yêu cầu ban đầu đã được xác thực.

## Tìm hiểu ứng dụng khách

SDK `Client` lưu vào bộ nhớ đệm theo mặc định. `Client(server, mode="2026-07-28")` dùng một kho
bộ nhớ trong riêng tư cho ứng dụng khách đó và tuân theo các gợi ý của máy chủ. Giữ cố định
ngữ cảnh ủy quyền trong suốt thời gian tồn tại của ứng dụng khách, kể cả khi không có
kho dùng chung. Truyền `cache=None` để tắt bộ nhớ đệm.

Ứng dụng khách chỉ lưu vào bộ nhớ đệm:

- Trang **đầu tiên** của `tools/list`, `prompts/list`, `resources/list`, và
  `resources/templates/list`. Các trang tiếp theo có con trỏ luôn đến
  máy chủ. Con trỏ là chuỗi rỗng vẫn được tính là con trỏ, không phải
  trang đầu tiên.
- `resources/read` các kết quả, được khóa theo URI.

Lệnh gọi truyền `meta` luôn đến máy chủ rồi thay thế mục đã
lưu trong bộ nhớ đệm.

### Không bao giờ lưu lần thử lại MRTR vào bộ nhớ đệm

Một [trao đổi nhiều lượt khứ hồi](../../03-GettingStarted/18-multi-round-trip/README.md)
trả lời yêu cầu bằng `resultType: "input_required"`, sau đó ứng dụng khách thử lại
với `inputResponses` và `requestState`. Đặc tả nói rằng các kết quả tạm thời
có `resultType: "input_required"` không thể lưu vào bộ nhớ đệm và không mang theo gợi ý
bộ nhớ đệm. Đặc tả cũng nói rằng các kết quả được tạo ra khi thử lại yêu cầu bằng
cơ chế yêu cầu nhiều lượt khứ hồi—tức là các yêu cầu có chứa
`inputResponses` hoặc `requestState`—**TUYỆT ĐỐI KHÔNG ĐƯỢC** lưu vào bộ nhớ đệm, vì chúng phụ thuộc vào
đầu vào không thuộc khóa bộ nhớ đệm.

`report://export` cho thấy lý do. Kết quả cuối cùng có `ttlMs: 30000` và
`cacheScope: "private"`, nhưng văn bản phụ thuộc vào định dạng người dùng chọn.
Nếu ứng dụng khách lưu kết quả đó chỉ theo URI, lần đọc tiếp theo sẽ dùng lại
câu trả lời trước mà không yêu cầu lại.

Ứng dụng khách Python SDK tuân thủ quy tắc này thay bạn. Nó không bao giờ lưu kết quả đã
được trả về thông qua `input_required`vào bộ nhớ đệm, và lệnh gọi được khởi tạo bằng
`input_responses` hoặc `request_state` luôn đến máy chủ mà không
đọc hay ghi bộ nhớ đệm. Mỗi lượt đều được tính là một yêu cầu thực: hai
lần đọc `report://export` đến máy chủ bốn lần.

### Chọn chế độ bộ nhớ đệm

Mỗi lệnh gọi có thể lưu vào bộ nhớ đệm chấp nhận một giá trị `cache_mode`:

| `cache_mode` | Đọc bộ nhớ đệm? | Ghi vào bộ nhớ đệm? | Dùng khi |
| --- | --- | --- | --- |
| `"use"` (mặc định) | Có | Có | Đọc thông thường. |
| `"refresh"` | Không | Có | Bạn biết dữ liệu đã thay đổi, chẳng hạn sau khi tự mình ghi dữ liệu. |
| `"bypass"` | Không | Không | Bạn cần câu trả lời mới một lần mà không làm ảnh hưởng đến bộ nhớ đệm. |

### Khi mục bị loại bỏ

TTL không phải là cách duy nhất khiến một mục trở nên cũ. Ứng dụng khách cũng loại bỏ:

- Trang đầu tiên của danh sách khi con trỏ tiếp theo trả về `-32602`
  (`Invalid Params`). Đặc tả nói rằng nếu con trỏ trở nên
  không hợp lệ, ứng dụng khách **NÊN** loại bỏ mọi trang đã lưu trong bộ nhớ đệm và tải lại từ
  đầu danh sách.
- Danh sách hoặc tài nguyên khi có sự kiện thay đổi phù hợp trên
  `subscriptions/listen` luồng. Bài học về
  [đăng ký](../../03-GettingStarted/19-subscriptions/README.md)
  giới thiệu chính luồng đó.

### Vô hiệu hóa khi có thông báo thay đổi

Đặc tả nói rằng khi nhận được thông báo liên quan trong lúc phản hồi đã lưu trong
bộ nhớ đệm vẫn còn mới, thông báo sẽ **vô hiệu hóa** phản hồi đã lưu trong bộ nhớ đệm
và phản hồi đó cần được xem là hết hạn mới ngay lập tức. Trong `2026-07-28`, các thông báo thay đổi đến qua một
luồng, nên bạn chỉ nhận được chúng `subscriptions/listen` khi một khối
đang mở. `client.listen(...)` Trong

SDK Python, việc vô hiệu hóa này diễn ra **tự động**. Bạn không cần viết mã
loại bỏ nào. Khi luồng lắng nghe đang mở, ứng dụng khách loại bỏ các mục phù hợp
trước khi vòng lặp của bạn nhận được sự kiện:

| Sự kiện | Các mục SDK loại bỏ |
| --- | --- |
| Danh sách công cụ đã thay đổi | Trang đầu tiên `tools/list` đã lưu trong bộ nhớ đệm. |
| Danh sách prompt đã thay đổi | Trang đầu tiên `prompts/list` đã lưu trong bộ nhớ đệm. |
| Danh sách tài nguyên đã thay đổi | Các trang đầu tiên `resources/list` đã lưu trong bộ nhớ đệm `resources/templates/list` của danh sách. Thay đổi danh sách không loại bỏ các mục `resources/read` . |
| Tài nguyên đã cập nhật | Mục đã lưu trong bộ nhớ đệm `resources/read` chỉ cho URI đó. |

Vì vậy, lần đọc tiếp theo sau sự kiện đến máy chủ đúng một lần, còn lần
đọc sau đó lại được phục vụ từ bộ nhớ đệm. Nếu bạn biết có thay đổi bằng cách khác,
chẳng hạn qua webhook, hãy truyền `cache_mode="refresh"` trong lần đọc tiếp theo.

`build_server(bus=...)` kết nối một trình xử lý `subscriptions/listen` với một bus sự kiện
trong bộ nhớ, để các bài kiểm tra có thể phát thông báo thay đổi khi một mục
vẫn còn mới.

## Chia sẻ kho bộ nhớ đệm an toàn

Một cổng hoặc máy chủ nhiều người dùng chia sẻ kho lưu trữ phải tách biệt các **ngữ cảnh
ủy quyền,**, chứ không chỉ người dùng. Cùng một chủ thể có thể có phạm vi quyền,
tenant, thông tin xác thực hoặc quyền hiệu lực khác nhau. Đặc tả nói rằng bộ nhớ đệm riêng tư
không **được** chia sẻ giữa các ngữ cảnh ủy quyền, bao gồm cả
các access token khác nhau.

Trình trợ giúp `AuthorizationContext` trong [client.py](../../../../04-PracticalImplementation/caching/client.py) tạo một phân vùng
từ bên phát hành, chủ thể, tenant, đối tượng nhận, các phạm vi quyền hiệu lực, danh tính thông tin xác thực
và phiên bản chính sách ủy quyền. Nó sắp xếp các phạm vi quyền trước khi băm
các trường, nên thứ tự phạm vi quyền không làm thay đổi phân vùng.

Ví dụ cấu hình có thể chạy này dùng **dữ liệu kiểm thử**, chứ
không phải xác thực thật. Trong ứng dụng, hãy điền mọi trường từ phần mềm trung gian
xác thực và ủy quyền đáng tin cậy sau khi xác thực thông tin xác thực
và phân giải các quyền hiệu lực:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` là bắt buộc khi dùng kho tùy chỉnh. Đừng bao giờ chỉ dùng
  ID `clientInfo`của chủ thể, hoặc tin cậy
  , một đối số công cụ hay các xác nhận token chưa được xác thực để
- `credential_id` chọn giá trị này. Băm các trường không xác thực thông tin xác thực hay cấp quyền.
  là mã định danh không thể suy đoán, do phần mềm trung gian đáng tin cậy gán cho
  một thông tin xác thực đã được xác thực. Hãy thay đổi mã này khi xoay vòng token, ngay cả khi chủ thể
- `policy_revision` và phạm vi quyền không đổi. Không đưa bearer token vào khóa bộ nhớ đệm hoặc nhật ký.
  thay đổi khi quyền ủy quyền hiệu lực thay đổi, chẳng hạn như khi
  thu hồi quyền mà không cấp token mới. Ví dụ này dùng chính sách dựa trên phạm vi quyền;
  hãy thêm mọi vai trò hoặc xác nhận khác mà chính sách của bạn dựa vào, hoặc
- tắt việc dùng lại bộ nhớ đệm nếu bạn không thể xác định đáng tin cậy các ngữ cảnh tương đương. `Client` Tạo một **mới** với phân vùng mới bất cứ khi nào
  bất kỳ
  trường ngữ cảnh nào trong số này thay đổi, kể cả khi phạm vi quyền bị giảm đối với cùng một chủ thể. Đừng dùng lại ứng dụng khách cũ sau khi thay đổi ủy quyền.
- `target_id` xác định máy chủ. Đây là thông tin bắt buộc khi dùng kho tùy chỉnh và
  máy chủ không phải URL, chẳng hạn như tiến trình con stdio.

Hãy xác thực và phân quyền trước khi tra cứu dữ liệu riêng tư đã lưu vào bộ nhớ đệm. TTL
không kéo dài thời hạn hiệu lực của thông tin xác thực, và `cacheScope` không thay thế
các biện pháp kiểm soát quyền truy cập cho từng tài nguyên. Văn bản hồ sơ và các giá trị ngữ cảnh trong bài thực hành này là
dữ liệu mẫu; bài thực hành không triển khai trình xác thực token hay dịch vụ phân quyền.

> [!WARNING]
> `share_public=True` phân phát các mục mà máy chủ đánh dấu là `"public"` cho mọi
> phân vùng cũng bật tùy chọn này. Chỉ bật tùy chọn này cho những máy chủ mà bạn tin tưởng sẽ
> gắn nhãn kết quả chính xác. Kết quả riêng tư bị gắn nhãn sai sẽ rò rỉ
> giữa những người dùng. Các mục riêng tư không bao giờ được chia sẻ, bất kể tùy chọn này được đặt thế nào.

## Đếm số yêu cầu đến máy chủ

Một bài kiểm tra bộ nhớ đệm chỉ kiểm tra trạng thái phía máy khách vẫn có thể thành công trong khi máy khách
vẫn gọi máy chủ, hoặc phân phát dữ liệu của người gọi này cho người gọi khác. Máy chủ trong bài thực hành
ghi lại mọi yêu cầu mà các trình xử lý nhận được dưới dạng `(method, cursor or
URI)` cặp trong `Counters.requests`. Bản chuyển thể TypeScript giữ nguyên bản ghi
trong `RequestLog`. Mỗi bài kiểm tra đều kiểm tra bản ghi đó và dùng đồng hồ kiểm thử
thay vì chờ TTL hết hạn.

| Tình huống | Số yêu cầu đến máy chủ | Bài kiểm tra Python | Bài kiểm tra TypeScript |
| --- | --- | --- | --- |
| Đọc khi bộ nhớ đệm còn lạnh | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Đọc lại khi TTL chưa hết hạn | thêm 0 | Cùng một bài kiểm tra | Cùng một bài kiểm tra |
| Đọc sau khi hết hạn | thêm 1 ở lần đọc tiếp theo. Bản thân việc hết hạn không gửi yêu cầu nào. | Cùng một bài kiểm tra | Cùng một bài kiểm tra |
| Các con trỏ khác nhau | 1 cho trang đầu tiên, sau đó thêm 1 cho mỗi lần gọi tiếp trang, kể cả khi lặp lại một con trỏ | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Con trỏ rỗng `""` | 1, được gửi dưới dạng con trỏ. Trang đầu tiên đã lưu vào bộ nhớ đệm không được phân phát. | Cùng bài kiểm tra Python, và [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Chuyển đổi người gọi trên kho dùng chung | 1 cho mỗi ngữ cảnh ủy quyền đối với hồ sơ riêng tư, tức là 2 cho hai người gọi. Không người gọi nào thấy mục của người kia. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Danh sách tài nguyên thay đổi khi danh sách vẫn còn mới | thêm 1, chỉ một lần. Những lần đọc sau lại dùng dữ liệu mới trong bộ nhớ đệm, và các mục đã đọc vẫn được lưu. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Tài nguyên được cập nhật | thêm 1 chỉ cho URI đó | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Trao đổi MRTR hoặc thử lại đã thiết lập sẵn | Mỗi vòng, mỗi lần: 2 cho mỗi lần đọc hoàn tất, 1 cho mỗi lần thử lại đã thiết lập sẵn | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Bản [chuyển thể TypeScript](typescript/README.md) có một vài điểm khác biệt mà bạn có thể
thấy qua số lượng. Máy khách duyệt qua mọi trang khi gọi không có con trỏ
`listResources()` và lưu danh sách kết hợp vào bộ nhớ đệm, vì vậy lần đọc danh sách đầu tiên gửi hai
yêu cầu ở đây. Máy khách không loại bỏ các trang đã lưu khi `-32602`nên bài thực hành tự làm mới
chúng. Máy khách `readResource()` cũng lưu vào bộ nhớ đệm kết quả nhận được thông qua
`input_required`, vì vậy bài thực hành TypeScript thực hiện các vòng MRTR bên ngoài bộ nhớ đệm.

### Đo riêng độ ổn định của tiền tố prompt

Lượt truy cập bộ nhớ đệm danh mục giúp tiết kiệm một yêu cầu MCP. Bộ nhớ đệm prompt của nhà cung cấp mô hình
giúp tiết kiệm một thứ khác: nó chỉ tái sử dụng phần xử lý khi phần đầu prompt
giống từng byte như lần trước. Đây là hai chỉ số khác nhau, vì vậy
hãy đo riêng từng chỉ số.

[client.py](../../../../04-PracticalImplementation/caching/client.py) hiển thị danh mục trong prompt gửi đến mô hình bằng
`catalog_prompt_prefix()`. Cách này giữ nguyên thứ tự của máy chủ và loại bỏ
mọi thứ thay đổi theo từng lần lấy dữ liệu. Qua năm lượt tương tác với mô hình (lạnh, ấm, hết hạn,
sau khi danh sách thay đổi, rồi lại ấm),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
ghi lại cả hai chỉ số:

| Chỉ số | Kết quả qua năm lượt | Lý do |
| --- | --- | --- |
| Tỷ lệ truy cập bộ nhớ đệm danh mục | 2 trong 5 lần đọc trang đầu tiên | Việc hết hạn và danh sách thay đổi đều buộc phải lấy lại dữ liệu. |
| Tiền tố prompt ổn định | 1 tiền tố khác biệt | Nội dung danh mục không thay đổi, nên lần lấy lại dữ liệu sẽ hiển thị cùng một chuỗi byte. |
| Tiền tố có dấu thời gian lấy dữ liệu | 5 tiền tố khác biệt | Chỉ một giá trị biến động cũng phá vỡ khả năng tái sử dụng bộ nhớ đệm prompt, ngay cả khi có lượt truy cập bộ nhớ đệm. |

Tỷ lệ truy cập bộ nhớ đệm danh mục thấp không nhất thiết làm mất khả năng tái sử dụng bộ nhớ đệm prompt, còn
tỷ lệ cao cũng không đảm bảo điều đó. Thực hành: chỉ hiển thị văn bản dành cho mô hình từ
nội dung danh mục, theo thứ tự ổn định, đồng thời loại dấu thời gian và mã
yêu cầu khỏi tiền tố prompt. Bộ nhớ đệm prompt thuộc về nhà cung cấp mô hình,
không phải MCP, và bài thực hành này không gọi mô hình hay đo bộ nhớ đệm của nhà cung cấp.

### Chứng minh bài kiểm tra cách ly có thể thất bại

Thực hành: sau khi viết bài kiểm tra cách ly, hãy phá vỡ đoạn mã mà bài kiểm tra bảo vệ và
xác nhận bài kiểm tra thất bại đúng như dự kiến. Trong
[client.py](../../../../04-PracticalImplementation/caching/client.py), hãy sửa `cache_partition()` để trả về cùng một chuỗi cho
mọi ngữ cảnh, rồi chạy:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Giờ đây Bob nhận được hồ sơ đã lưu trong bộ nhớ đệm của Alice, và bài kiểm tra thất bại. Kết quả
bao gồm:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Hoàn tác thay đổi rồi chạy lại bài kiểm tra trước khi tiếp tục. Một bài kiểm tra vẫn
thành công với phân vùng cố định không chứng minh được rằng những người gọi được tách biệt.

## Xác thực hành vi

Các bài kiểm tra [bộ nhớ đệm](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) chạy các máy khách SDK thực sự
kết nối với máy chủ này. Chúng dùng đồng hồ kiểm thử thay vì chờ đợi. Chúng
xác minh rằng:

- Gợi ý danh sách được tuân theo cho đến đúng khi `ttlMs` đã trôi qua, sau đó dữ liệu được lấy lại.
- Các trang tiếp theo luôn được gửi đến máy chủ, và con trỏ cũ làm mất hiệu lực trang đầu tiên đã
  lưu vào bộ nhớ đệm.
- `ttlMs: 0`, `refresh`, và `bypass` hoạt động như mô tả trong bảng trên.
- Trong kho dùng chung, một chủ thể khác sẽ lấy lại kết quả riêng tư. Khi
  `share_public` được bật trên cả hai máy khách, kết quả công khai được tái sử dụng nhưng
  kết quả riêng tư thì không.
- Cùng một chủ thể chỉ tái sử dụng mục riêng tư khi cùng ngữ cảnh ủy quyền.
  Phạm vi quyền bị thu hẹp, thông tin xác thực được xoay vòng, bản sửa đổi chính sách
  hoặc đối tượng thuê khác đều buộc phải đọc mới, ngay cả khi `share_public=True`.
- Các lần đọc lạnh, ấm và hết hạn, những con trỏ khác nhau, chuyển đổi người gọi, thay đổi danh sách, cập nhật tài nguyên và các vòng MRTR gửi chính xác số yêu cầu như
  được nêu trong
  [bảng số lượng yêu cầu](#count-the-requests-that-reach-the-server).
- Độ ổn định của tiền tố prompt được đo riêng với tỷ lệ truy cập bộ nhớ đệm danh mục:
  một tiền tố qua năm lượt, trong khi chỉ hai lượt truy cập bộ nhớ đệm.
- Máy khách được mô tả sẽ in ra kết quả đã trình bày ở trên.

Các bài kiểm tra [phân trang](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) xác nhận rằng
con trỏ rỗng và con trỏ bị lược bỏ được xử lý riêng biệt.

Chạy bộ kiểm thử Python từ thư mục này:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Để chạy các tình huống tương tự bằng TypeScript, hãy làm theo
[bản chuyển thể TypeScript](typescript/README.md).

## Tiếp tục tìm hiểu

**Kiểm tra:** Máy chủ trả về `ttlMs: 300000` trong `tools/list`. Máy khách của bạn có nên
gọi `tools/list` mỗi năm phút không? Không. TTL cho máy khách biết
bản sao còn mới trong bao lâu. Hãy lấy lại danh sách khi bạn cần dùng tiếp và
bản sao đã cũ.

Tiếp theo, tìm hiểu cách sự kiện thay đổi thay thế việc thăm dò trong bài học về
[đăng ký nhận sự kiện](../../03-GettingStarted/19-subscriptions/README.md), hoặc
quay lại [phần triển khai thực tế](../README.md).

## Nguồn tham chiếu

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, và `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` và `@modelcontextprotocol/server@2.4.0`
  cho [bản chuyển thể TypeScript](typescript/README.md).
- [Đặc tả bộ nhớ đệm](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  và [nhật ký thay đổi ngày 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Đặc tả phân trang](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->