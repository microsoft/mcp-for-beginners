# Foundry Toolbox là gì?

**Tùy chọn – cần dùng dịch vụ đám mây.** Bài học này nằm ngoài lộ trình miễn phí dành cho người mới bắt đầu.

**Cấp độ:** Trung cấp; tùy chọn. **Thời lượng ước tính:** 15 phút cho
các bước thực hành nếu bạn đã có toolbox, 30–45 phút nếu tính cả
phần đọc. **Điều kiện tiên quyết:** [Tạo một ứng dụng khách](../02-client/README.md),
[Kiểm tra và gỡ lỗi máy chủ](../13-mcp-inspector/README.md), và
[Toolkit, Toolbox và bridge khác nhau thế nào](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Lộ trình tùy chọn:** Sau khi [kiểm tra và gỡ lỗi máy chủ](../13-mcp-inspector/README.md);
hãy quay lại [lộ trình học](../README.md#your-learning-path).

> [!WARNING]
> **Cần Azure (và tài nguyên tính phí).** Bạn cần đăng ký Azure, một
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project có toolbox và một mô hình đã triển khai. Những tài nguyên này có thể phát sinh chi phí
> trong thời gian tồn tại. Hãy bỏ qua bài học này nếu bạn đang theo học lộ trình miễn phí dành cho người mới bắt đầu;
> không có nội dung nào về sau trong khóa học phụ thuộc vào bài học này.

<!-- Separate callouts. -->

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lưu ý về endpoint được lưu trữ:** Mục tiêu đó áp dụng cho mã cục bộ và
công cụ của khóa học này, không áp dụng cho dịch vụ được lưu trữ của Microsoft. Bài học này không xác nhận bản sửa đổi MCP mà endpoint Foundry Toolbox được lưu trữ sử dụng, và khóa học chưa
kiểm thử endpoint đó với
phiên bản này. Trước khi dựa vào bất kỳ `2026-07-28`hành vi nào, hãy kiểm tra `2026-07-28`
tài liệu Foundry Toolbox
[và phiên bản giao thức mà ứng dụng khách của bạn thực sự đàm phán;](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
tập lệnh ở Bước 3
[sẽ in phiên bản đó. Theo dõi tiến độ tại](#step-3-list-tools-with-python) theo dõi tiến độ.
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Dọn dẹp sau khi hoàn tất

Bài học này chỉ đọc dữ liệu từ toolbox nên không tạo tài nguyên. Nếu bạn
đã tạo toolbox hoặc project chỉ để học bài này, hãy xóa chúng sau đó để
ngừng bị tính phí:

1. Xóa mã thông báo truy cập khỏi shell (xem [Bước 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` trong PowerShell hoặc `unset TOKEN` trong bash.
2. Xóa toolbox bằng
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` phiên bản 1.25 trở lên cùng với `microsoft.foundry` tiện ích mở rộng), hoặc xóa nó
   trong thẻ Toolboxes của Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Sau khi xóa toolbox, endpoint của nó sẽ ngừng hoạt động.
3. Nếu bạn chỉ tạo một nhóm tài nguyên cho bài học này, hãy xóa nhóm tài nguyên
   trong cổng Azure, hoặc chạy lệnh `azd down` từ thư mục project đã
   tạo nhóm đó. `azd down` lệnh này sẽ xóa vĩnh viễn mọi thứ trong nhóm tài nguyên đó,
   vì vậy đừng chạy lệnh này trên một project dùng chung hoặc đã có sẵn. Xem
   [Dọn dẹp tài nguyên](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Bạn sẽ học được gì

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích Foundry toolbox là gì và nó có thể nhóm những loại công cụ nào.
- Mô tả cách các agent kết nối với toolbox.
- Đăng nhập bằng Microsoft Entra ID và liệt kê các công cụ của toolbox bằng MCP Inspector
  và ứng dụng khách MCP bằng Python.
- Giải thích vì sao `require_approval=always` không thể tự nó ngăn một lệnh gọi công cụ.

## Toolkit, Toolbox và bridge là những thứ khác nhau

**Foundry Toolkit** là một tiện ích mở rộng của VS Code. **Foundry Toolbox** là một endpoint MCP được quản lý
trong một Foundry project; đây là nội dung của bài học này. Còn
**MCP bridge** trong [bài học 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
là một mô hình trong khóa học, trong đó mã của bạn chuyển các công cụ MCP cho một agent. Xem
bảng [so sánh](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) và
bảng [thuật ngữ](../../00-Introduction/glossary.md#foundry-toolbox).

## Toolbox là gì?

Một [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
là một tập hợp công cụ được tuyển chọn mà Foundry cung cấp thông qua **một endpoint tương thích với
MCP**. Bạn tạo toolbox một lần trong Foundry project; mọi agent hoặc ứng dụng khách MCP
có quyền truy cập đều có thể khám phá và sử dụng các công cụ trong đó. Thông tin xác thực cho từng công cụ được lưu
trong các kết nối của project, không phải trong mã của agent.

Mỗi lần thay đổi toolbox sẽ tạo một **phiên bản bất biến**. Phiên bản đầu tiên
trở thành phiên bản `default_version`; các phiên bản sau phải được đưa vào sử dụng trước khi agent
nhìn thấy chúng.

### Các loại công cụ mà toolbox có thể nhóm

Theo [danh sách công cụ được hỗ trợ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
một toolbox có thể kết hợp:

- [Máy chủ MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  bao gồm cả [máy chủ MCP được quản lý, vận hành bằng các không gian tên connector](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Bản xem trước**)
- [Công cụ OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Công cụ giao tiếp giữa các agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Tìm kiếm trên web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), trình thông dịch mã, tìm kiếm tệp, trình duyệt
  tự động hóa, Fabric IQ, Work IQ và công cụ nhắc nhở
- [Tìm kiếm công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  bổ sung `tool_search` và `call_tool` các tiện ích hỗ trợ cho toolbox lớn
- [Kỹ năng](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Bản xem trước**)

Một số công cụ agent không thể đưa vào toolbox, bao gồm
[gọi hàm](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Không phải loại công cụ nào cũng khả dụng ở mọi khu vực hoặc với mọi mô hình.

## Cách toolbox kết nối với các agent

Toolbox là một máy chủ MCP được truy cập qua Streamable HTTP. Bên gọi gửi một
mã thông báo bearer Microsoft Entra cho phạm vi `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Mô tả bằng văn bản:* một agent hoặc ứng dụng khách MCP gửi yêu cầu MCP kèm mã thông báo Entra
đến một endpoint toolbox. Toolbox chuyển tiếp từng lệnh gọi đến máy chủ MCP, công cụ OpenAPI, agent A2A hoặc công cụ tích hợp tương ứng, bằng thông tin xác thực
được lưu trong các kết nối của project.
Các cách kết nối thường dùng:

Agent được lưu trữ:

- **với các tích hợp Python và .NET** do Microsoft duy trì
  [với agent được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (xem [agent được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** với [Sử dụng Foundry Toolbox với LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Bất kỳ ứng dụng khách MCP nào**, chẳng hạn như MCP Inspector hoặc ứng dụng khách Python trong
  bài học này, để kiểm tra những công cụ mà toolbox cung cấp.

Toolbox có hai kiểu [endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Vai trò | Endpoint | Dùng để |
| --- | --- | --- |
| Người dùng | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Kết nối agent; luôn cung cấp `default_version` |
| Nhà phát triển | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Kiểm thử một phiên bản cụ thể trước khi đưa vào sử dụng |

`{project_endpoint}` có dạng
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Việc phê duyệt là trách nhiệm của agent

Toolbox có thể đánh dấu một công cụ `require_approval=always`. Endpoint **không
chặn** `tools/call` việc gọi công cụ đó: agent vẫn có thể gọi mà không cần hỏi ai.
Mã của agent phải hiển thị tên công cụ và các đối số cho người dùng,
chờ họ đồng ý rồi mới thực hiện lệnh gọi. Chỉ dùng lời nhắc hệ thống
thì không thể đảm bảo điều này. Xem
[Bắt buộc phê duyệt công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
hướng dẫn phê duyệt trong [Thêm LLM vào ứng dụng khách](../03-llm-client/README.md),
và quy trình phê duyệt có kiểu dữ liệu trong`yes` bài học 5.13
[Liệt kê công cụ không thực thi chúng. Các ví dụ trong bài học này chỉ liệt kê công cụ.](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Trước khi bắt đầu

## Bạn cần:

Một Foundry project hiện có, trong đó đã có toolbox. Để tạo toolbox, hãy làm theo hướng dẫn

- Tạo và quản lý toolbox
  [hoặc](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  hướng dẫn bắt đầu nhanh về toolbox [Vai trò](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Foundry User **trên project** các điều kiện tiên quyết
  ([Azure CLI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- đã đăng nhập bằng [vào tenant sở hữu project.](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  Node.js 26.14.0 LTS cho MCP Inspector và Python 3.13 cho ứng dụng khách Python. `az login` Lấy endpoint của toolbox
- Dùng endpoint

### dành cho người dùng

. Chọn một trong hai cách: **Trong VS Code, chọn** Foundry Toolkit

- trên Thanh Hoạt động. Trong **My Resources** mở rộng project của bạn, rồi chọn
  **Tools**, Trên thẻ **Toolboxes**. hãy sao chép giá trị trong cột **Endpoint URL**
  . **Hoặc chạy** rồi tạo URL theo mẫu endpoint dành cho người dùng ở trên.
- Lưu URL vào biến môi trường. Trong PowerShell: `azd ai toolbox show <toolbox-name>` Trong bash:
  Bước 1: Đăng nhập và lấy mã thông báo

Inspector cần mã thông báo bearer. Lấy mã thông báo Entra có thời hạn ngắn cho Foundry và

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

lưu vào biến môi trường. Tuyệt đối không đặt mã thông báo trong URL.

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## PowerShell:

bash:
Hãy xem mã thông báo như mật khẩu. Đừng in, chia sẻ hoặc commit nó.

Mã thông báo được nhập trên dòng lệnh có thể xuất hiện trong lịch sử shell hoặc danh sách tiến trình,

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

vì vậy hãy xóa biến khi hoàn tất

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> xem
> Dọn dẹp
> Bước 2: Liệt kê công cụ bằng MCP Inspector (Chạy CLI Inspector đã ghim phiên bản để kết nối toolbox. Lệnh này gửi
> [và](#clean-up-when-you-finish)).

## in kết quả.

PowerShell: `tools/list` bash:
Mỗi công cụ trong kết quả có

, một

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

, một

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, và, `name`đối với công cụ toolbox, một giá trị `description`. `inputSchema`Inspector che các header nhạy cảm khi in chúng. Để biết thêm tùy chọn Inspector,
xem `_meta.tool_configuration.require_approval` Kiểm tra và gỡ lỗi máy chủ
Bước 3: Liệt kê công cụ bằng Python
Tập lệnh [đăng nhập bằng](../13-mcp-inspector/README.md).

## tập lệnh này dùng lại phiên

. Nó kết nối với toolbox, liệt kê mọi công cụ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) và in tên, cài đặt phê duyệt cùng phần mô tả của từng công cụ. Tập lệnh không bao giờ
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
gọi công cụ và không bao giờ in mã thông báo. `az login` Từ thư mục
:
Tập lệnh đọc

từ môi trường. Thay vào đó, bạn có thể sao chép `16-foundry-toolbox/python` vào

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

và dán endpoint vào đó; `TOOLBOX_ENDPOINT` bị
`.env.example` Git `.env` bỏ qua. Nếu thiếu biến, tập lệnh sẽ dừng trước khi đăng nhập. `.env` Phần cốt lõi của tập lệnh gửi mã thông báo dưới dạng header và yêu cầu danh sách công cụ:
cho phép ứng dụng khách chuyển về cách bắt tay kết nối cũ hơn khi

máy chủ cần. Tập lệnh in phiên bản giao thức mà ứng dụng khách thực sự

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` đàm phán, để bạn biết toolbox đã sử dụng phiên bản nào.
Kết quả mẫu
chỉ mang tính minh họa; tên công cụ, phiên bản và nội dung mô tả của bạn

sẽ khác (Nếu
được agent sử dụng, mã của agent sẽ cần hỏi):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

người dùng trước khi gọi công cụ. `send_email` Các ngôn ngữ khác
Microsoft chỉ duy trì tích hợp toolbox cho

## Python và .NET

nên bài học này không có ví dụ TypeScript, Java hay Rust. Để gọi toolbox từ **ngôn ngữ khác, bạn sẽ cần dùng một ứng dụng khách MCP Streamable HTTP thông thường, tự lấy** mã thông báo Entra cho
và tự triển khai hợp đồng runtime của agent được lưu trữ
Sử dụng toolbox với agent được lưu trữ
Các ví dụ cho ngôn ngữ khác sẽ được lên kế hoạch khi có thể trình bày cách thực hiện mà không cần `https://ai.azure.com/.default`mã đăng nhập tùy chỉnh.
Khắc phục sự cố
([Triệu chứng](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Cần kiểm tra gì
HTTP 401

## Mã thông báo đã hết hạn hoặc dùng sai phạm vi. Hãy lấy mã thông báo mới cho

| HTTP 403 | Có hai bước kiểm tra quyền truy cập: danh tính của bạn khi gọi toolbox và toolbox khi gọi từng công cụ phía sau. Trước tiên, hãy kiểm tra project, phiên bản và vai trò của bạn; xem |
| --- | --- |
| Xác thực Toolbox | Không có công cụ hoặc ít hơn dự kiến `https://ai.azure.com/.default`. |
| Kiểm tra tên toolbox và xác nhận phiên bản mặc định có các công cụ cần thiết. Với công cụ MCP, A2A hoặc OpenAPI, hãy kiểm tra kết nối và quyền của chúng. Các công cụ tích hợp có thể vẫn đang được cấp phát; hãy đợi vài giây rồi thử lại. | Xem [xác thực Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Không có công cụ hoặc ít hơn dự kiến | Kiểm tra tên toolbox và xác nhận phiên bản mặc định có các công cụ cần thiết. Với công cụ MCP, A2A hoặc OpenAPI, hãy kiểm tra kết nối và quyền của chúng. Các công cụ tích hợp có thể vẫn đang được cấp phát; hãy đợi vài giây rồi thử lại. |
| Các công cụ của phiên bản mới không xuất hiện | Điểm cuối dành cho người dùng chỉ cung cấp phiên bản mặc định. [Nâng cấp phiên bản](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), hoặc kiểm thử phiên bản đó bằng điểm cuối dành cho nhà phát triển. |
| Còn điều gì khác | Làm theo [Khắc phục sự cố](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) và [Chẩn đoán lỗi khám phá](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Không bao giờ đưa token vào yêu cầu hỗ trợ. |

## Kiểm tra mức độ hiểu bài

1. Đâu là điểm cuối MCP được quản lý: Foundry Toolkit hay Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit là tiện ích mở rộng VS Code.*
2. Một công cụ được đánh dấu `require_approval=always`. Hộp công cụ có từ chối một
   `tools/call` mà không ai phê duyệt không? *Không. Mã của tác nhân phải hỏi người dùng
   trước tiên.*
3. Tại sao nên dùng điểm cuối dành cho người dùng trong các tác nhân? *Nó luôn cung cấp phiên bản mặc định
   nên bạn có thể đưa phiên bản mới lên mà không cần thay đổi mã của tác nhân.*

## Tóm tắt và bước tiếp theo

Hộp công cụ Foundry đưa nhiều loại công cụ vào sau một điểm cuối MCP sau khi đăng nhập
bằng Microsoft Entra ID. Bạn đã liệt kê các công cụ của nó bằng Inspector và Python
mà không chạy bất kỳ công cụ nào. Hãy nhớ [dọn dẹp](#clean-up-when-you-finish),
sau đó quay lại [lộ trình học tập](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->