# Foundry Toolbox คืออะไร

**บทเรียนเสริม – ต้องใช้คลาวด์.** บทเรียนนี้อยู่นอกเส้นทางการเรียนฟรีสำหรับผู้เริ่มต้น

**ระดับ:** ระดับกลาง เป็นบทเรียนเสริม **เวลาที่คาดว่าจะใช้:** 15 นาทีสำหรับ
ขั้นตอนลงมือปฏิบัติหากคุณมี toolbox อยู่แล้ว หรือ 30–45 นาทีเมื่อรวม
การอ่าน **สิ่งที่ต้องเรียนมาก่อน:** [สร้างไคลเอ็นต์](../02-client/README.md),
[ตรวจสอบและแก้ไขข้อบกพร่องของเซิร์ฟเวอร์](../13-mcp-inspector/README.md)และ
[เปรียบเทียบ Toolkit, Toolbox และ bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**เส้นทางเสริม:** หลังจาก [ตรวจสอบและแก้ไขข้อบกพร่องของเซิร์ฟเวอร์](../13-mcp-inspector/README.md);
แล้วกลับไปที่ [เส้นทางการเรียนรู้](../README.md#your-learning-path).

> [!WARNING]
> **ต้องใช้ Azure (ทรัพยากรมีค่าใช้จ่าย).** คุณต้องมีการสมัครใช้งาน Azure, โปรเจกต์
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> ที่มี toolbox และโมเดลที่ปรับใช้แล้ว ทรัพยากรเหล่านี้อาจมีค่าใช้จ่าย
> ตราบเท่าที่ยังมีอยู่ ข้ามบทเรียนนี้ได้หากคุณกำลังเรียนตามเส้นทางฟรี
> สำหรับผู้เริ่มต้น เนื้อหาถัดไปในหลักสูตรไม่จำเป็นต้องอาศัยบทเรียนนี้

<!-- Separate callouts. -->

> บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ข้อควรระวังเกี่ยวกับ endpoint ที่โฮสต์:** ข้อกำหนดเป้าหมายดังกล่าวใช้กับโค้ดและ
เครื่องมือที่ทำงานภายในเครื่องของหลักสูตรนี้ ไม่ใช่บริการที่ Microsoft โฮสต์ บทเรียนนี้ไม่ได้ยืนยันว่า
endpoint ของ Foundry Toolbox ที่โฮสต์ใช้ MCP ฉบับแก้ไขใด และหลักสูตรนี้ยังไม่ได้
ทดสอบ endpoint ดังกล่าวกับ `2026-07-28`ก่อนที่คุณจะพึ่งพา `2026-07-28`
พฤติกรรมใด ๆ ให้ตรวจสอบ
[เอกสาร Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
และเวอร์ชันโปรโตคอลที่ไคลเอ็นต์ของคุณเจรจาใช้จริง โดย
[สคริปต์ในขั้นตอนที่ 3](#step-3-list-tools-with-python) จะแสดงเวอร์ชันนั้น ติดตามความคืบหน้าได้ใน
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ล้างทรัพยากรเมื่อเสร็จสิ้น

บทเรียนนี้อ่านข้อมูลจาก toolbox เท่านั้น จึงไม่ได้สร้างทรัพยากร หากคุณ
สร้าง toolbox หรือโปรเจกต์เพื่อบทเรียนนี้โดยเฉพาะ ให้ลบหลังจากเสร็จสิ้นเพื่อ
หยุดค่าใช้จ่าย:

1. ล้างโทเค็นการเข้าถึงออกจากเชลล์ (ดู [ขั้นตอนที่ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` ใน PowerShell หรือ `unset TOKEN` ใน bash
2. ลบ toolbox ด้วย
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` เวอร์ชัน 1.25 ขึ้นไปพร้อมส่วนขยาย `microsoft.foundry` ดังกล่าว)หรือจะลบ
   จากแท็บ Toolboxes ใน Foundry Toolkit ก็ได้:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   หลังจากลบ toolbox แล้ว endpoint ของ toolbox นั้นจะหยุดทำงาน
3. หากคุณสร้างกลุ่มทรัพยากรสำหรับบทเรียนนี้โดยเฉพาะ ให้ลบ
   กลุ่มทรัพยากรนั้นใน Azure portal หรือเรียกใช้ `azd down` จากโฟลเดอร์โปรเจกต์ที่
   สร้างกลุ่มนั้น `azd down` จะลบทุกอย่างในกลุ่มทรัพยากรนั้น
   อย่างถาวร ดังนั้นอย่าเรียกใช้กับโปรเจกต์ที่ใช้ร่วมกันหรือมีอยู่แล้ว ดู
   [ล้างทรัพยากร](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## สิ่งที่คุณจะได้เรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายได้ว่า Foundry toolbox คืออะไรและสามารถรวมเครื่องมือประเภทใดได้บ้าง
- อธิบายวิธีที่เอเจนต์เชื่อมต่อกับ toolbox
- ลงชื่อเข้าใช้ด้วย Microsoft Entra ID และแสดงรายการเครื่องมือของ toolbox ด้วย MCP Inspector
  และด้วยไคลเอ็นต์ Python MCP
- อธิบายเหตุผลที่ `require_approval=always` ไม่สามารถหยุดการเรียกใช้เครื่องมือได้ด้วยตัวเอง

## Toolkit, Toolbox และ bridge เป็นคนละสิ่งกัน

**Foundry Toolkit** เป็นส่วนขยายของ VS Code ส่วน **Foundry Toolbox** เป็น endpoint MCP แบบมีการจัดการ
ในโปรเจกต์ Foundry ซึ่งเป็นเนื้อหาของบทเรียนนี้ ส่วน
**MCP bridge** ใน [บทเรียน 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
เป็นรูปแบบของหลักสูตรที่โค้ดของคุณเองส่งเครื่องมือ MCP ให้เอเจนต์ ดู
ได้ที่ [ตารางเปรียบเทียบ](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) และ
ที่ [อภิธานศัพท์](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox คืออะไร

หนึ่ง [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
คือชุดเครื่องมือที่คัดเลือกไว้ ซึ่ง Foundry เปิดให้ใช้งานผ่าน **endpoint เดียว
ที่เข้ากันได้กับ MCP**. คุณสร้างเพียงครั้งเดียวในโปรเจกต์ Foundry แล้วเอเจนต์หรือไคลเอ็นต์ MCP ใด ๆ
ที่มีสิทธิ์เข้าถึงก็สามารถค้นพบและใช้เครื่องมือเหล่านั้นได้ ข้อมูลรับรองของแต่ละเครื่องมืออยู่
ในการเชื่อมต่อของโปรเจกต์ ไม่ได้อยู่ในโค้ดของเอเจนต์

การเปลี่ยนแปลง toolbox แต่ละครั้งจะสร้าง **เวอร์ชัน**. ที่แก้ไขไม่ได้ เวอร์ชันแรก
จะกลายเป็น `default_version`ส่วนเวอร์ชันถัดไปต้องได้รับการโปรโมตก่อนที่เอเจนต์
จะมองเห็น

### ประเภทเครื่องมือที่ toolbox สามารถรวมได้

ตาม [รายการเครื่องมือที่รองรับ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
toolbox หนึ่งชุดสามารถรวม:

- [เซิร์ฟเวอร์ MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  รวมถึง [เซิร์ฟเวอร์ MCP แบบมีการจัดการที่ทำงานด้วย connector namespace](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**ตัวอย่างก่อนเผยแพร่**)
- [เครื่องมือ OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [เครื่องมือ Agent-to-agent (A2A) ต่าง ๆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [การค้นหาเว็บ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)ตัวแปลโค้ด การค้นหาไฟล์ ระบบอัตโนมัติ
  ของเบราว์เซอร์, Fabric IQ, Work IQ และเครื่องมือเตือนความจำ
- [การค้นหาเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ซึ่งเพิ่มตัวช่วย `tool_search` และ `call_tool` สำหรับ toolbox ขนาดใหญ่
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**ตัวอย่างก่อนเผยแพร่**)

เครื่องมือเอเจนต์บางชนิดไม่สามารถใส่ใน toolbox ได้ รวมถึง
[การเรียกใช้ฟังก์ชัน](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
เครื่องมือบางประเภทอาจไม่พร้อมใช้งานในบางภูมิภาคหรือกับบางโมเดล

## toolbox เชื่อมต่อกับเอเจนต์อย่างไร

toolbox เป็นเซิร์ฟเวอร์ MCP ที่เข้าถึงผ่าน Streamable HTTP ผู้เรียกส่ง
bearer token ของ Microsoft Entra สำหรับ scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*คำอธิบายข้อความ:* เอเจนต์หรือไคลเอ็นต์ MCP ส่งคำขอ MCP พร้อม
โทเค็น Entra ไปยัง endpoint ของ toolbox หนึ่งรายการ จากนั้น toolbox จะส่งต่อแต่ละคำขอไปยัง
เซิร์ฟเวอร์ MCP, เครื่องมือ OpenAPI, เอเจนต์ A2A หรือเครื่องมือในตัวที่ตรงกัน โดยใช้ข้อมูลรับรอง
ที่เก็บไว้ในการเชื่อมต่อของโปรเจกต์

วิธีเชื่อมต่อที่ใช้กันทั่วไป:

- **เอเจนต์ที่โฮสต์** โดยใช้
  [การผสานรวม Python และ .NET ที่ Microsoft ดูแล](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (ดู [เอเจนต์ที่โฮสต์](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** โดยดู [ใช้ Foundry Toolbox กับ LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ไคลเอ็นต์ MCP ใดก็ได้**, เช่น MCP Inspector หรือไคลเอ็นต์ Python ใน
  บทเรียนนี้ เพื่อตรวจสอบว่า toolbox เปิดให้ใช้เครื่องมือใดบ้าง

toolbox มี [รูปแบบ endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| บทบาท | Endpoint | ใช้เพื่อ |
| --- | --- | --- |
| ผู้ใช้งาน | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | เชื่อมต่อเอเจนต์ โดยให้บริการ `default_version` |
| นักพัฒนา | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | ทดสอบเวอร์ชันที่ระบุก่อนโปรโมต |

`{project_endpoint}` มีลักษณะเหมือน
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### การอนุมัติเป็นหน้าที่ของเอเจนต์

toolbox สามารถทำเครื่องหมายเครื่องมือเป็น `require_approval=always`ได้ โดย endpoint **จะไม่
บล็อก** `tools/call` สำหรับเครื่องมือนั้น เอเจนต์ยังคงเรียกใช้ได้โดยไม่ต้อง
ขออนุมัติจากใคร โค้ดของเอเจนต์ต้องแสดงชื่อเครื่องมือและ
อาร์กิวเมนต์ต่อผู้ใช้ รอให้ผู้ใช้ตอบตกลง แล้วจึงเรียกใช้ system prompt เพียงอย่างเดียว
ไม่สามารถบังคับใช้เงื่อนไขนี้ได้ ดู
[บังคับใช้การอนุมัติเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
คำแนะนำเกี่ยวกับการอนุมัติใน [เพิ่ม LLM ลงในไคลเอ็นต์](../03-llm-client/README.md),
และการอนุมัติแบบพิมพ์`yes` ใน
[บทเรียน 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

การแสดงรายการเครื่องมือไม่ได้เรียกใช้เครื่องมือ ตัวอย่างในบทเรียนนี้แสดงรายการเครื่องมือเท่านั้น

## ก่อนเริ่มต้น

คุณต้องมี:

- โปรเจกต์ Foundry ที่มี toolbox อยู่แล้ว หากต้องการสร้าง ให้ทำตาม
  [สร้างและจัดการ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  หรือ [คู่มือเริ่มต้นใช้งาน toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- บทบาท **Foundry User** ในโปรเจกต์
  ([ข้อกำหนดเบื้องต้น](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ติดตั้ง [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  และลงชื่อเข้าใช้ด้วย `az login` ใน tenant ที่เป็นเจ้าของโปรเจกต์
- Node.js 26.14.0 LTS สำหรับ MCP Inspector และ Python 3.13 สำหรับไคลเอ็นต์ Python

### รับ endpoint ของ toolbox

ใช้ endpoint สำหรับ **ผู้ใช้งาน** โดยเลือกวิธีใดวิธีหนึ่ง:

- ใน VS Code เลือก **Foundry Toolkit** ใน Activity Bar ภายใต้
  **My Resources**, ให้ขยายโปรเจกต์ของคุณ แล้วขยาย **Tools**. ในแท็บ **Toolboxes**
  ให้คัดลอกค่าในคอลัมน์ **Endpoint URL** นั้น
- หรือเรียกใช้ `azd ai toolbox show <toolbox-name>` และสร้าง URL จาก
  รูปแบบสำหรับผู้ใช้งานข้างต้น

เก็บไว้ในตัวแปรสภาพแวดล้อม ใน PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

ใน bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ขั้นตอนที่ 1: ลงชื่อเข้าใช้และรับโทเค็น

Inspector ต้องใช้ bearer token ให้รับโทเค็น Entra อายุสั้นสำหรับ Foundry และ
เก็บไว้ในตัวแปรสภาพแวดล้อม ห้ามใส่โทเค็นใน URL

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ดูแลโทเค็นเหมือนรหัสผ่าน อย่าแสดง แชร์ หรือคอมมิตโทเค็น
> โทเค็นที่พิมพ์บนบรรทัดคำสั่งอาจปรากฏในประวัติเชลล์หรือ
> รายการโพรเซส ดังนั้นให้ล้างตัวแปรเมื่อเสร็จสิ้น (ดู
> [การล้างทรัพยากร](#clean-up-when-you-finish)).

## ขั้นตอนที่ 2: แสดงรายการเครื่องมือด้วย MCP Inspector

เรียกใช้ Inspector CLI เวอร์ชันที่กำหนดไว้กับ toolbox โดยจะส่ง `tools/list` และ
แสดงผลลัพธ์

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

เครื่องมือแต่ละรายการในผลลัพธ์มี `name`มี `description`มี `inputSchema`และ
สำหรับเครื่องมือใน toolbox จะมีค่า `_meta.tool_configuration.require_approval` ด้วย
Inspector จะปกปิดส่วนหัวที่ละเอียดอ่อนเมื่อแสดงผล หากต้องการดูตัวเลือกเพิ่มเติมของ Inspector
โปรดดู [ตรวจสอบและแก้ไขข้อบกพร่องของเซิร์ฟเวอร์](../13-mcp-inspector/README.md).

## ขั้นตอนที่ 3: แสดงรายการเครื่องมือด้วย Python

สคริปต์ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) ลงชื่อเข้าใช้ด้วย
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ซึ่งใช้เซสชัน `az login` ของคุณซ้ำ สคริปต์จะเชื่อมต่อกับ toolbox แสดงรายการ
เครื่องมือทั้งหมด และแสดงชื่อ การตั้งค่าการอนุมัติ และคำอธิบายของแต่ละเครื่องมือ โดยจะไม่
เรียกใช้เครื่องมือหรือแสดงโทเค็น

จากโฟลเดอร์ `16-foundry-toolbox/python` ดังกล่าว:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

สคริปต์อ่าน `TOOLBOX_ENDPOINT` จากสภาพแวดล้อม คุณอาจคัดลอก
`.env.example` ไปยัง `.env` แล้ววาง endpoint ไว้ที่นั่นแทนได้ โดย `.env` จะถูก
Git ละเว้น หากไม่มีตัวแปรนี้ สคริปต์จะหยุดก่อนลงชื่อเข้าใช้

ส่วนหลักของสคริปต์ส่งโทเค็นเป็นส่วนหัวและขอรายการเครื่องมือ:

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

`mode="auto"` ช่วยให้ไคลเอ็นต์กลับไปใช้ขั้นตอน handshake การเชื่อมต่อแบบเก่าเมื่อ
เซิร์ฟเวอร์จำเป็นต้องใช้ สคริปต์จะแสดงเวอร์ชันโปรโตคอลที่ไคลเอ็นต์
เจรจาใช้จริง เพื่อให้คุณเห็นว่า toolbox ใช้เวอร์ชันใด

ตัวอย่างผลลัพธ์ (เพื่อประกอบการอธิบายเท่านั้น ชื่อเครื่องมือ เวอร์ชัน และคำอธิบายของคุณ
จะแตกต่างกัน):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

หาก `send_email` ถูกใช้โดยเอเจนต์ โค้ดของเอเจนต์จะต้องขออนุมัติจาก
ผู้ใช้ก่อนเรียกใช้

## ภาษาอื่น

Microsoft ดูแลการผสานรวม toolbox สำหรับ **Python และ .NET** เท่านั้น ดังนั้น
บทเรียนนี้จึงไม่มีตัวอย่าง TypeScript, Java หรือ Rust หากต้องการเรียกใช้ toolbox จาก
ภาษาอื่น คุณต้องใช้ไคลเอ็นต์ MCP Streamable HTTP ทั่วไป รับ
โทเค็น Entra ของคุณเองสำหรับ `https://ai.azure.com/.default`และติดตั้งใช้งาน
ข้อกำหนดรันไทม์ของเอเจนต์ที่โฮสต์ด้วยตัวเอง
([ใช้ toolbox กับเอเจนต์ที่โฮสต์](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
มีแผนจะจัดทำตัวอย่างภาษาอื่นเมื่อสามารถแสดงวิธีการได้โดยไม่ต้อง
ใช้โค้ดลงชื่อเข้าใช้ที่เขียนขึ้นเอง

## การแก้ไขปัญหา

| อาการ | สิ่งที่ควรตรวจสอบ |
| --- | --- |
| HTTP 401 | โทเค็นหมดอายุหรือใช้ scope ผิด ให้รับโทเค็นใหม่สำหรับ `https://ai.azure.com/.default`. |
| HTTP 403 | มีการตรวจสอบสิทธิ์สองขั้น ได้แก่ ตัวตนของคุณที่เรียกใช้ toolbox และ toolbox ที่เรียกใช้เครื่องมือปลายทางแต่ละรายการ ให้ตรวจสอบโปรเจกต์ เวอร์ชัน และบทบาทของคุณก่อน ดู [การรับรองความถูกต้องของ Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ไม่มีเครื่องมือ หรือมีน้อยกว่าที่คาด | ตรวจสอบชื่อ toolbox และตรวจสอบว่าเวอร์ชันเริ่มต้นมีเครื่องมือเหล่านั้น สำหรับเครื่องมือ MCP, A2A หรือ OpenAPI ให้ตรวจสอบการเชื่อมต่อและสิทธิ์ เครื่องมือในตัวอาจยังอยู่ระหว่างการจัดเตรียม โปรดรอสักครู่แล้วลองอีกครั้ง |
| เครื่องมือของเวอร์ชันใหม่ไม่ปรากฏ | จุดเชื่อมต่อสำหรับผู้ใช้จะให้บริการเฉพาะเวอร์ชันเริ่มต้นเท่านั้น [โปรโมตเวอร์ชัน](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)หรือทดสอบด้วยจุดเชื่อมต่อสำหรับนักพัฒนา |
| มีอะไรอีกไหม | ทำตาม [แก้ไขปัญหา](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) และ [วินิจฉัยปัญหาการค้นหา](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)อย่าใส่โทเค็นในคำขอรับการสนับสนุนเด็ดขาด |

## ตรวจสอบความเข้าใจ

1. จุดเชื่อมต่อ MCP ที่มีการจัดการคือ Foundry Toolkit หรือ Foundry Toolbox
   *Foundry Toolbox ส่วน Foundry Toolkit เป็นส่วนขยายสำหรับ VS Code.*
2. เครื่องมือถูกทำเครื่องหมายว่า `require_approval=always`กล่องเครื่องมือจะปฏิเสธ
   `tools/call` ที่ไม่มีใครอนุมัติหรือไม่ *ไม่ โค้ดของเอเจนต์ต้องขอให้ผู้ใช้
   ก่อน.*
3. เหตุใดจึงใช้จุดเชื่อมต่อสำหรับผู้ใช้ในเอเจนต์ *เวอร์ชันเริ่มต้น
   เสมอ คุณจึงโปรโมตเวอร์ชันใหม่ได้โดยไม่ต้องเปลี่ยนโค้ดของเอเจนต์.*

## สรุปและขั้นตอนถัดไป

Foundry toolbox รวบรวมเครื่องมือหลากหลายประเภทไว้เบื้องหลังจุดเชื่อมต่อ MCP เดียว โดยลงชื่อเข้าใช้
ด้วย Microsoft Entra ID คุณแสดงรายการเครื่องมือด้วย Inspector และ Python
โดยไม่ได้เรียกใช้เครื่องมือเหล่านั้นแม้แต่รายการเดียว อย่าลืม [ล้างข้อมูล](#clean-up-when-you-finish),
จากนั้นกลับไปที่ [เส้นทางการเรียนรู้](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->