# Bằng chứng xác thực Mô-đun 07

**Đã kiểm tra:** 2026-12-03. **Phạm vi:** mã nguồn tiếng Anh và mẫu Python cục bộ mới
chỉ trong `07-LessonsfromEarlyAdoption` . Hồ sơ này không chứng nhận
các mô-đun khác, bản dịch, máy chủ bên ngoài hoặc triển khai sản xuất.

## Kết quả

Máy chủ và ứng dụng khách Python thay thế chạy với
`mcp==2.3.0` package. **Chín bài kiểm thử tích hợp đã đạt** sau khi khôi phục
các phần phụ thuộc trực tiếp đã ghim vào môi trường mới. Chúng kiểm thử các
tiến trình con stdio thực tế và yêu cầu hiện đại thô, không phải SDK giả lập.

Ba tình huống nghiệp vụ chỉ mang tính minh họa. Các kết quả khách hàng
và bảo đảm tuân thủ từng được khẳng định trước đây không có bằng chứng hỗ trợ trong
các bài viết và đã bị loại bỏ. Kết quả thực tế của khách hàng vẫn **CHƯA ĐƯỢC XÁC MINH**.

## Bằng chứng cho các phát hiện và nội dung thay thế

Các liên kết nguồn gốc bên dưới được ghim vào mốc cơ sở đã xem xét,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, không phải một nhánh liên tục thay đổi.

| Phát hiện | Bằng chứng ban đầu | Nội dung thay thế và bằng chứng |
| --- | --- | --- |
| 07-01: Người dùng áp dụng và kết quả định lượng không có nguồn dẫn | [Kết quả hỗ trợ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) khẳng định giảm 30% chi phí và cải thiện 45% tính nhất quán; [kết quả tài chính](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) khẳng định triển khai nhanh hơn 40%. Không có nghiên cứu, thông tin khách hàng, tập dữ liệu hoặc phương pháp đo lường nào đi kèm các con số đó. | **CHƯA ĐƯỢC XÁC MINH**, không phải kết quả đã đo lường. [README.md](README.md) hiện nêu rõ các tình huống được dựng lên, giữ lại bài học chuyên môn và mô tả cách đo lường kết quả. Không đưa ra số liệu hiệu suất thay thế nào. |
| 07-02: Đoạn mã Python không phải ví dụ SDK chính thức có thể chạy | [Các lệnh nhập và bộ xử lý ban đầu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) sử dụng `modelcontextprotocol.create_server`, `ServerConfig`, cùng các bộ xử lý ứng dụng chưa được định nghĩa. Trong môi trường SDK chính thức sạch, `find_spec("modelcontextprotocol")` đã `None`; `mcp.server.mcpserver.MCPServer` được nhập thành công. | Đã thay bằng [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) và [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), dựa trên [ví dụ đăng ký chính thức](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), cùng các bài kiểm thử stdio thực tế. |
| 07-03: Đoạn mã y tế và cam kết tuân thủ không có cơ sở chạy được | [Đoạn mã C# ban đầu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) sử dụng `MCPHostClient`, `EncryptionLevel.Medical`, và `HIPAACompliantAuthProvider` mà không có triển khai dự án package, rồi khẳng định tuân thủ HIPAA đầy đủ./Đã thay bằng công cụ tham chiếu y tế tổng hợp đã được chạy. Tính hữu ích lâm sàng và việc tuân thủ vẫn | CHƯA ĐƯỢC XÁC MINH **không có đánh giá lâm sàng hoặc pháp lý nào được thực hiện. Không khẳng định rằng đoạn mã đã bị loại bỏ từng được biên dịch.**; 07-04: Đoạn mã tài chính không có triển khai có thể chạy |
| Đoạn mã Java ban đầu | [tham chiếu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) , và các nhà cung cấp dành riêng cho ứng dụng mà không có mã nguồn hoặc tệp kê khai bản dựng. `org.mcp`, `SOCCompliantAccessControl`Đã thay bằng phép tính số thập phân có giới hạn qua MCP. Các bài kiểm thử bao gồm kết quả đã biết, xác suất bằng không | xác suất đầy đủ và khả năng khôi phục, mức phơi nhiễm tối đa, làm tròn nửa xu và đầu vào không hợp lệ. Việc biên dịch Java cho đoạn mã cũ/CHƯA ĐƯỢC XÁC MINH **không có dự án Java hoàn chỉnh trong mô-đun này.**; 07-05: Các ví dụ Playwright và Azure được tái dựng không phải triển khai thực thi của nhà phát hành |
| Mã trình duyệt ban đầu | [sử dụng](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) từ `createServer` phần Azure `modelcontextprotocol`; [mô tả dịch vụ lưu trữ được quản lý và một](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) tài nguyên tùy chỉnh mà không có triển khai. `mcp.microsoft.com/v1` Đã thay bằng liên kết đến mã nguồn của nhà phát hành và các giới hạn thử nghiệm cụ thể. Mã nguồn | Playwright [xác định package thực tế của nó. Mã nguồn](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) Azure [phân biệt công cụ dịch vụ với dịch vụ lưu trữ từ xa. Không triển khai bên ngoài nào được chạy.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: Hướng dẫn thiết lập có package không khớp và hướng dẫn máy chủ đã lỗi thời |
| Hướng dẫn ban đầu của nhà cung cấp | [chuyển cấu hình VS Code đến](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ; các dòng 278, 319 và 338 nhúng tên package cũ của MarkItDown, Playwright và Dev Box. `settings.json`Hướng dẫn đã sửa đổi | [liên kết đến hướng dẫn máy chủ hiện hành và bằng chứng đã ghim của nhà phát hành. Các định danh chính xác theo tài liệu là Python](microsoft-mcp-servers.md) , npm `markitdown-mcp`, và tên được liệt kê trong thư mục `@playwright/mcp`. Việc cài đặt vẫn `@microsoft/devbox-mcp`CHƯA ĐƯỢC XÁC MINH **đã loại bỏ các lệnh một cú nhấp chưa được ghim thay vì âm thầm thay thế chúng.**; 07-07: Lệnh Foundry cũ không phải hướng dẫn về dịch vụ hiện hành |
| Thiết lập Foundry ban đầu | [cài đặt triển khai thử nghiệm dựa trên Git.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) Thông báo của | nhà phát hành [nêu rõ thông tin đó đã lỗi thời và hướng người đọc đến bản xem trước từ xa. Hướng dẫn hiện giữ nguyên sự phân biệt này. Khả năng truy cập bản xem trước và hỗ trợ giao thức vẫn](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) CHƯA ĐƯỢC XÁC MINH **07-08: Mô tả máy chủ bên ngoài phóng đại khả năng tương thích và kết quả**. |
| Tổng quan ban đầu | [khẳng định tác động thực tế mà không có số liệu đo;](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) giai thoại về trình duyệt [khẳng định một bài kiểm thử được tạo đã vượt qua ngay lần chạy đầu tiên mà không có sản phẩm có thể thực thi.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) Mỗi tích hợp bên ngoài hiện đều có ranh giới thực thi giao thức được nêu rõ là | CHƯA ĐƯỢC XÁC MINH **Giao thức** Mô tả mã nguồn không phải kết quả khám phá, chứng nhận bảo mật hay bằng chứng năng suất được đo lường. Thông tin quy nguồn blog SQL không khả dụng và các giai thoại không có căn cứ đã bị loại bỏ./Đây là các phát hiện về tài liệu và khả năng tái tạo mẫu. Hồ sơ này |

không công bố thông tin riêng tư về lỗ hổng và không khẳng định đã thực hiện đánh giá
bảo mật toàn diện.
Nguồn và kiểm tra phiên bản

## URL thông số kỹ thuật

mới nhất [đã chuyển hướng đến](https://modelcontextprotocol.io/specification/latest)
trong quá trình xem xét này. Bản ghi thay đổi `2026-07-28.md` theo phiên bản
[định nghĩa các yêu cầu không trạng thái, khám phá, siêu dữ liệu kết quả, trường bộ nhớ đệm và](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
các thay đổi mã lỗi được dùng trong kiểm thử.
Thẻ SDK Python chính thức

được phân giải qua API tham chiếu Git của GitHub `v2.3.0` thành commit
Package đã cài đặt báo phiên bản `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
. Các liên kết nguồn về đăng ký, prompt, `2.3.0`khám phá và cách áp dụng nằm trong
README của mẫu [. Các dữ liệu mẫu lĩnh vực và công thức là mã hướng dẫn nguyên gốc.](samples/python/README.md).
Mô tả về khả năng bên ngoài được đối chiếu với các nguồn của nhà phát hành sau đây:

Kho lưu trữ của nhà phát hành

| Bản sửa đổi đã xem xét | Nguồn | README.md |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [Thư mục](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [và](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README của Azure [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README của MCP](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README.md](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [Thông báo ngừng hỗ trợ](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [README.md](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Mô tả về Dev Box, SQL và Microsoft 365 Agents Toolkit được quy cho](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

thư mục Microsoft, không phải kết quả kiểm tra các cách triển khai của chúng.
Không khẳng định đã chạy bất kỳ tích hợp nào trong số mười tích hợp bên ngoài.
Tái tạo các bước kiểm tra cục bộ

## Từ thư mục gốc của kho lưu trữ trong PowerShell:

Trong lần chạy được ghi nhận, môi trường ảo được đặt trong vùng lưu trữ hiện vật của phiên

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

thay vì đưa vào kho lưu trữ. Các lệnh sử dụng đường dẫn Python tuyệt đối của
môi trường đó; phiên bản dùng đường dẫn tương đối ở trên là
quy trình tương đương dành cho người đóng góp.
Kiểm tra

| Kết quả quan sát được | Môi trường chạy |
| --- | --- |
| Windows x64, CPython | Khôi phục phần phụ thuộc trong môi trường mới `3.13.17` |
| Thoát 0; | Thoát 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Biên dịch Python `No broken requirements found.` |
| Thoát 0 | Pytest |
| Thoát 0; | Ứng dụng khách được ghi trong tài liệu `9 passed` |
| Thoát 0; các trường quan sát được bên dưới | Kiểm tra cú pháp Markdown |
| Thoát 0; CLI | , engine `0.24.2`Các trường ứng dụng khách quan sát được `0.42.2` |

trích đoạn, không phải toàn bộ kết quả (Các):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

bài kiểm thử tích hợp [xác lập rằng:](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) Khám phá thực tế từ máy chủ khi tắt bộ nhớ đệm, sau đó kiểm tra kiểu

- năng lực, công cụ, tài nguyên và prompt.
  Cả hai chủ đề hỗ trợ và dấu hiệu yêu cầu con người xem xét, dữ liệu mẫu y tế cố định,
- và kết quả tổn thất kỳ vọng.
  Năm trường hợp biên tài chính, bao gồm xác suất bằng không `"12.00"` giới hạn tổn thất đầy đủ, mức phơi nhiễm tối đa,
- và hành vi làm tròn nửa lên ở mức nửa xu./Lỗi tường minh cho
  tài nguyên không xác định
- thiếu tham số dữ liệu mẫu và mười bốn giá trị tài chính không hợp lệ,/bao gồm giá trị không hữu hạn, âm, ngoài phạm vi,
  quá độ chính xác, sai kiểu, ký pháp khoa học và ký tự xuống dòng ở cuối.
  Mã JSON-RPC báo thiếu tài nguyên
- Ứng dụng khách được ghi đầy đủ trong tài liệu chạy như một tiến trình riêng. `-32602`.
- Khám phá và liệt kê stdio thô
- mà không cần khởi tạo **trường kết quả bắt buộc**, và các trường bộ nhớ đệm, siêu dữ liệu định danh máy chủ và
  lỗi phiên bản không được hỗ trợ. `-32022`.

Các yêu cầu thô độc lập với cách tuần tự hóa của ứng dụng khách cấp cao.
Đây không phải kiểm thử tuân thủ giao thức toàn diện.

## Kiểm tra độc lập bằng CLI Inspector

Vào ngày 2026-12-03, CLI Inspector chính thức báo phiên bản `2.17.0` và
đã liệt kê và gọi thành công các công cụ của máy chủ mới ở **chế độ** hiện đại.
Mã nguồn đã kiểm tra ở chế độ chỉ đọc được xác minh tại
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js báo phiên bản `v26.14.0`. Đây là bằng chứng cho CLI **được dựng từ mã nguồn đó,**,
không phải package npm đã phát hành, giao diện người dùng trình duyệt hoặc cuộc kiểm tra cây mã nguồn Inspector.

Cả hai lệnh đều thoát với mã 0. `tools/list` trả về ba công cụ:
`lookup_support_article`, `get_training_case`, và `estimate_demo_expected_loss`.
Khi gọi `estimate_demo_expected_loss` trả về `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, và `formula_version="demo-el-v1"`.

Các lệnh bên dưới sử dụng cùng môi trường Python như trên. Đặt `$node` thành
tệp thực thi Node, `$inspector` thành
`clients\cli\build\index.js`của bản dựng từ mã nguồn, và `$artifacts` thành thư mục tạm riêng tư hiện có
chứa `inspector-client.json` với `{}`. Cấu hình và trạng thái được giữ
trong thư mục tạm đó, không phải trong cấu hình Inspector của người dùng khác.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` giữ nguyên đầu vào thập phân dưới dạng chuỗi thay vì dựa vào việc ép kiểu giá trị
khóa/. Mỗi lệnh khởi chạy một tiến trình máy chủ stdio riêng.
Lần chạy được ghi nhận đã lưu các tệp JSON kết quả đầy đủ cùng các tệp tương ứng
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, và
`module07-inspector-loss.stderr.log` trong vùng lưu trữ hiện vật của phiên. Các kết quả đã phân tích
được kiểm tra để bảo đảm có chính xác ba công cụ và kết quả tổn thất kỳ vọng tổng hợp thành công
là `"12.00"`.

Điều này bổ sung bằng chứng từ ứng dụng khách khác cho riêng máy chủ cục bộ. Nó không xác minh
các tích hợp bên ngoài, HTTP, quy trình giao diện người dùng hoặc việc tuân thủ giao thức đầy đủ.

## Giới hạn và xác thực liên tục

**CHƯA ĐƯỢC XÁC MINH:** Truyền tải và tiêu đề HTTP, xác thực OAuth từ xa/trên đám mây,
triển khai, quy trình trình duyệt, tích hợp/cơ sở dữ liệu EHR, lời gọi nhà cung cấp,
hiệu quả lâm sàng, tính hợp lệ của mô hình rủi ro, tuân thủ, các bản sửa đổi máy chủ bên ngoài,
thực thi ngoài Windows và các phiên bản thời gian chạy khác CPython
`3.13.17`. Không mục nào được yêu cầu hoặc kiểm thử trong các bài kiểm thử dữ liệu mẫu cục bộ.

Các phần phụ thuộc được ghim theo phiên bản trực tiếp, không phải tệp khóa bắc cầu đầy đủ.
Tính khả dụng của package trong tương lai và các lần khôi phục mới trong môi trường sạch cần có bằng chứng mới.
Việc vượt qua các bước kiểm tra này không chứng minh tính cập nhật hoặc an toàn trong tương lai.

Hợp đồng xác thực bao gồm `requirements-test.txt`, lệnh pytest
ở trên và lệnh ứng dụng khách được ghi trong tài liệu. Nội dung này đã được cung cấp cho
chủ sở hữu CI gốc điều phối; thay đổi chỉ trong mô-đun này không chỉnh sửa quy trình gốc
và không khẳng định các quy trình đó đã chạy.

Các thay đổi tiếng Anh cần được dịch lại bằng quy trình tự động thông thường:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, và
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Không có tệp nào trong `translations/` hoặc `translated_images/` bị thay đổi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->