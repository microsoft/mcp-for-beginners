# ใครเป็นผู้ออกโทเค็นนี้ และออกให้ใคร?

> บทเรียนนี้มุ่งเน้นที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

โทเค็นเพื่อการเข้าถึงทุกตัวตอบคำถามสองข้อ: ใครเป็นผู้ออก และออกให้ใคร ใน
แล็บนี้ คุณจะทดลองสามวิธีในการรับโทเค็นสำหรับเซิร์ฟเวอร์ MCP โดยเปรียบเทียบกัน
กับชุดทดสอบจำลองในเครื่อง จากนั้นอ่านค่าผู้ออก (`iss`)หัวเรื่อง
(`sub`)และกลุ่มผู้รับ (`aud`)ของโทเค็นแต่ละตัว และดูเซิร์ฟเวอร์ปฏิเสธโทเค็นที่
ตอบคำถามข้อใดข้อหนึ่งผิด

ลองนึกถึงอาคารสำนักงาน บัตร **ผู้มาติดต่อ** คือการมอบสิทธิ์ให้ผู้ใช้: พนักงานต้อนรับ
ออกให้แขกหนึ่งคน สำหรับชั้นหนึ่งชั้น หลังจากแขกลงชื่อเข้าใช้ ส่วน **รถ
ส่งของ** คือข้อมูลประจำตัวของไคลเอ็นต์: ใช้ให้รถเข้าได้ แต่ไม่มีบุคคลอยู่เบื้องหลัง
จึงไม่สามารถเปิดสำนักงานของใครได้ บัตร **พนักงาน** ที่สำนักงานใหญ่
เป็นการอนุญาตที่จัดการโดยองค์กร (EMA): สำนักงานใหญ่รับรอง
พนักงาน และพนักงานต้อนรับในพื้นที่นำจดหมายฉบับนั้นมาแลกเป็นบัตรผ่านชั้น ไม่มีใคร
ใช้จดหมายจากสำนักงานใหญ่เปิดประตูโดยตรง

แล็บนี้ครอบคลุมส่วนขยายการอนุญาตแบบ Stable สองรายการ การเปลี่ยนแปลงวิธีที่ไคลเอ็นต์
ค้นหาข้อมูลเมทาดาทา และการตรวจสอบเพื่อป้องกันการใช้โทเค็นในทางที่ผิด:

- [การอนุญาตที่จัดการโดยองค์กร](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [ข้อมูลประจำตัวไคลเอ็นต์ OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [การค้นหาเซิร์ฟเวอร์การอนุญาต](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  สำหรับผู้ออกที่มีพาธ (SEP-2351)
- [โทเค็นรีเฟรช](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ที่เซิร์ฟเวอร์การอนุญาตอาจปฏิเสธการออกให้ (SEP-2207)
- การตรวจสอบผู้ออกในคำตอบการอนุญาต
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))และข้อมูลประจำตัวไคลเอ็นต์
  ที่จัดเก็บแยกตามผู้ออก

> [!IMPORTANT]
> ทุกอย่างในที่นี้เป็นชุดทดสอบจำลองเพื่อการเรียนรู้ ผู้ให้บริการข้อมูลระบุตัวตน เซิร์ฟเวอร์
> การอนุญาต และเซิร์ฟเวอร์ MCP เป็นออบเจ็กต์ Python ที่ลงนามโทเค็นด้วย
> คีย์ ES256 ชั่วคราวและนาฬิกาที่กำหนดไว้ คำขอจะไม่ออกจากโปรเซส อย่านำชุดทดสอบจำลอง
> ไปใช้ในระบบจริง ให้ใช้ผู้ให้บริการข้อมูลระบุตัวตนและ MCP SDK ของคุณแทน

## วัตถุประสงค์การเรียนรู้

- วาดโฟลว์ทั้งสามแบบ: การมอบสิทธิ์ให้ผู้ใช้ด้วย authorization code และ PKCE,
  การสื่อสารระหว่างเครื่อง (M2M) ด้วยส่วนขยายข้อมูลประจำตัวไคลเอ็นต์ และการ
  แลกเปลี่ยนการยืนยันตัวตนเพื่อรับโทเค็นเพื่อการเข้าถึง
- ระบุผู้ออก หัวเรื่อง และกลุ่มผู้รับของโทเค็นทุกตัวในแต่ละโฟลว์ และ
  อธิบายว่าทำไม ID token, ID-JAG และ access token จึงมี
  กลุ่มผู้รับแตกต่างกันสามกลุ่ม
- เปรียบเทียบข้อมูลประจำตัวของบริการกับผู้ใช้ที่ได้รับการมอบสิทธิ์ผ่านผู้ให้บริการข้อมูลระบุตัวตน
  ขององค์กร (IdP).
- ตรวจพบเมื่อเซิร์ฟเวอร์การอนุญาตไม่ได้ประกาศส่วนขยาย และเปลี่ยนกลับไปใช้
  โฟลว์หลัก หรือยุติการทำงานอย่างเหมาะสม
- สร้าง URL เมทาดาทาสำหรับผู้ออกที่มีพาธ ตามลำดับที่ MCP กำหนด
- จัดการกรณีที่เซิร์ฟเวอร์การอนุญาตปฏิเสธการออกโทเค็นรีเฟรช
  โดยไม่ร้องขอสิทธิ์การเข้าถึงเพิ่มเติม
- แยกแยะการตรวจสอบผู้ออกทั้งสามแบบ: ผู้ออกในเมทาดาทา ผู้ออกในคำตอบการอนุญาต
  และผู้ออกของโทเค็นเพื่อการเข้าถึง
- จัดเก็บข้อมูลประจำตัวไคลเอ็นต์โดยใช้ผู้ออกของเซิร์ฟเวอร์การอนุญาตเป็นคีย์ และลงทะเบียนตาม
  ลำดับที่แนะนำ

## ข้อกำหนดเบื้องต้น

อ่านหัวข้อ OAuth ใน [ความปลอดภัยของ MCP](../../02-Security/README.md)ส่วน
[บทเรียน Entra ID](../mcp-security-entra/README.md) และ
[เดโม OAuth 2.0](../mcp-oauth2-demo/README.md) แสดงเทนแนนต์จริงและเซิร์ฟเวอร์การอนุญาต Spring
แล็บนี้ไม่จำเป็นต้องใช้ทั้งสองอย่าง

| ภาษา | รันไทม์ | SDK ที่ตรึงเวอร์ชัน | คำแนะนำ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [โซลูชัน Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ไม่มี; ใช้ TypeScript `6.0.3` สำหรับการบิลด์ | [โซลูชัน TypeScript](solution/typescript/README.md) |
| HTTP | โปรแกรมดู Markdown ใดก็ได้ | ไม่มี | [บันทึกบทสนทนา](#run-the-lab) |

ไม่จำเป็นต้องใช้ทรัพยากรคลาวด์ บัญชี หรือการเข้าถึงเครือข่าย พอร์ต TypeScript
รันสัญญาหลักด้วยผู้ออกในเครื่องชุดเดียวกัน แต่ไม่ได้ทำซ้ำ
การทดสอบ Python ทุกข้อ โปรดดู README ของพอร์ตนี้

เผื่อเวลาไว้ 60 ถึง 90 นาที

## ทำความรู้จักผู้เกี่ยวข้อง

| ผู้เกี่ยวข้อง | ตัวระบุ | บทบาท |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | ลงชื่อเข้าใช้ให้ผู้ใช้ และออก ID token กับ ID-JAG |
| เซิร์ฟเวอร์การอนุญาต MCP เทนแนนต์ 1 | `https://auth.example.com/tenant1` | ออก access token สำหรับเซิร์ฟเวอร์ MCP ทั้งสองตัว โดยผู้ออกมีพาธ |
| เซิร์ฟเวอร์การอนุญาต MCP เทนแนนต์ 2 | `https://auth.example.com/tenant2` | ใช้เฉพาะเมื่อย้ายเซิร์ฟเวอร์โน้ต |
| เซิร์ฟเวอร์ MCP A | `https://mcp.example.com/notes` | เครื่องมือโน้ต: `list_my_notes`, `create_note`, `index_stats` |
| เซิร์ฟเวอร์ MCP B | `https://mcp.example.com/reports` | เครื่องมือรายงาน: `nightly_summary` |
| ผู้ใช้ | `00u-alice` (finance), `00u-bob` (sales) | นโยบายองค์กรให้ finance อ่านและเขียนได้ ส่วน sales อ่านได้อย่างเดียว |

ไคลเอ็นต์คือ `notes-desktop` (แอปเดสก์ท็อปที่ผู้ใช้ลงชื่อเข้าใช้),
`notes-agent` (เอเจนต์ AI ที่ Enterprise IdP รับรอง)และบริการสองรายการ
ที่ไม่มีผู้ใช้: `notes-indexer` และ `nightly-report-bot`.

## สามวิธีในการรับโทเค็นเพื่อการเข้าถึง

### การมอบสิทธิ์ให้ผู้ใช้ด้วย authorization code และ PKCE

นี่คือโฟลว์ MCP หลัก Alice ใช้แอปเดสก์ท็อป แอปจะส่งเบราว์เซอร์ของเธอ
ไปยังเซิร์ฟเวอร์การอนุญาต MCP พร้อม PKCE challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) และ `resource`
พารามิเตอร์ ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ที่ระบุชื่อ
เซิร์ฟเวอร์ MCP โทเค็นเพื่อการเข้าถึงที่ส่งกลับมาจะเกี่ยวข้องกับ Alice และสำหรับเซิร์ฟเวอร์นั้นเพียง
เซิร์ฟเวอร์เดียว

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

เมื่อ `create_note` ส่งกลับมา `403 insufficient_scope`แอปจะเรียกใช้โฟลว์
[เพิ่มระดับสิทธิ์](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
และร้องขอสิทธิ์ที่รวมทั้งสิ่งที่ร้องขอไว้ก่อนหน้านี้ กับสิ่งที่ challenge
ระบุชื่อ (SEP-2350)ดู [บันทึกบทสนทนา 01](transcripts/01-user-delegation.md).

### การสื่อสารระหว่างเครื่องด้วยส่วนขยายข้อมูลประจำตัวไคลเอ็นต์

งานที่ทำทุกคืนไม่มีผู้ใช้ งานนี้พิสูจน์ข้อมูลประจำตัวของตนเองด้วยการยืนยันตัวตนของไคลเอ็นต์ที่ลงนาม
แล้ว ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) และใช้
grant `client_credentials` ไม่มีเบราว์เซอร์และไม่มีหน้าจอขอความยินยอม

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

ดู [บันทึกบทสนทนา 02](transcripts/02-client-credentials.md)นอกจากนี้ยังแสดง
`notes-indexer`, บริการที่สองซึ่งยืนยันตัวตนด้วย client secret

### การอนุญาตที่จัดการโดยองค์กร

Alice ลงชื่อเข้าใช้เอเจนต์ AI ผ่าน IdP ของบริษัทแล้ว เอเจนต์จึง
มี ID token ของเธอ เอเจนต์ร้องขอให้ IdP แลกเปลี่ยน ID token นั้นเป็น
Identity Assertion JWT Authorization Grant (ID-JAG) โดยใช้การแลกเปลี่ยนโทเค็น
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))จากนั้นเอเจนต์จะแสดง
ID-JAG ต่อเซิร์ฟเวอร์การอนุญาต MCP ด้วย JWT bearer grant Alice จะไม่เห็น
หน้าจอขอความยินยอม และนโยบายของ IdP จะเป็นตัวกำหนดว่าเอเจนต์ทำอะไรได้บ้าง

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

ดู [บันทึกบทสนทนา 03](transcripts/03-enterprise-managed-authorization.md)คำขอ
สุดท้ายส่ง ID-JAG ตรงไปยังเซิร์ฟเวอร์ MCP ซึ่งปฏิเสธคำขอนั้น

## อ่านผู้ออกและกลุ่มผู้รับของโทเค็นแต่ละตัว

### ผู้ออกและกลุ่มผู้รับในการแลกเปลี่ยน ID-JAG

โทเค็นสามตัว ผู้ออกสองราย กลุ่มผู้รับสามกลุ่ม โทเค็นแต่ละตัวใช้ได้เฉพาะกับ
ฮอปถัดไป ป้ายกำกับคือค่าของเคลมจริงจากชุดทดสอบจำลอง และการทดสอบ
จะเปรียบเทียบค่าดังกล่าวกับโทเค็นที่ส่งผ่านเครือข่าย

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- กลุ่มผู้รับของ **ID token**'คือไคลเอ็นต์ SSO (`notes-agent-sso`)ใช้ยืนยันว่า
  Alice ลงชื่อเข้าใช้เอเจนต์แล้ว แต่ใช้ที่อื่นไม่ได้
- กลุ่มผู้รับของ **ID-JAG**'คือผู้ออกของเซิร์ฟเวอร์การอนุญาต MCP ข้อกำหนด EMA
  ระบุว่าการแลกเปลี่ยนโทเค็น `audience` "**MUST** เป็นตัวระบุ
  ของ Resource Authorization Server" และ `resource`หากกำหนดไว้
  "**MUST** เป็น Resource Identifier ของ MCP Server"
  ([EMA หัวข้อ 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- กลุ่มผู้รับของ **access token**'คือเซิร์ฟเวอร์ MCP เซิร์ฟเวอร์การอนุญาต
  "**MUST**" จำกัดโทเค็นนั้น "ไว้เฉพาะ MCP Server ที่ระบุด้วยเคลม `resource` aud
  ใน ID-JAG" (EMA หัวข้อ 5.1).

เซิร์ฟเวอร์ MCP ยอมรับเฉพาะ `at+jwt` โทเค็น
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) จากเซิร์ฟเวอร์
การอนุญาตของตนเอง โดยมีเซิร์ฟเวอร์นั้นเป็นกลุ่มผู้รับ นี่คือเหตุผลที่เซิร์ฟเวอร์ไม่ยอมรับ
ID-JAG แม้ว่า Alice จะเป็นหัวเรื่องของโทเค็นทั้งสองก็ตาม

### ผู้ออกและกลุ่มผู้รับตามสัญญาข้อมูลประจำตัวไคลเอ็นต์

ใน M2M ไคลเอ็นต์ออก assertion ของตนเอง และไม่มีผู้ใช้อยู่ในโฟลว์เลย

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

ส่วนขยายข้อมูลประจำตัวไคลเอ็นต์ระบุว่าเคลม `iss` และ `sub` เป็นค่า
client ID และเคลม `aud` เป็นตัวระบุผู้ออกของเซิร์ฟเวอร์การอนุญาต "ในฐานะ
ค่าเดียวเท่านั้น" ไม่ใช่ URL ของปลายทางโทเค็น
([ข้อมูลประจำตัวไคลเอ็นต์ OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ชุดทดสอบจำลองปฏิเสธ assertion ที่ระบุปลายทางโทเค็นเป็นผู้รับ และยัง
ปฏิเสธ assertion ที่ถูกนำมาเล่นซ้ำด้วย

### โทเค็นทุกตัวในแล็บ

| โทเค็น | ผู้ออก (`iss`) | หัวเรื่อง (`sub`) | กลุ่มผู้รับ (`aud`) | ดำเนินการแทน | ตรวจสอบโดย |
| --- | --- | --- | --- | --- | --- |
| โทเค็นเพื่อการเข้าถึงสำหรับการมอบสิทธิ์ให้ผู้ใช้ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice ผ่าน `notes-desktop` | เซิร์ฟเวอร์ MCP A |
| Client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ไม่มีใคร เป็นหลักฐานยืนยันข้อมูลประจำตัวของไคลเอ็นต์ | เซิร์ฟเวอร์การอนุญาต MCP |
| โทเค็นเพื่อการเข้าถึงสำหรับข้อมูลประจำตัวไคลเอ็นต์ | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | ตัวบริการเอง | เซิร์ฟเวอร์ MCP B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice ผู้ลงชื่อเข้าใช้เอเจนต์ | เอเจนต์ |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice ผ่าน `notes-agent` | เซิร์ฟเวอร์การอนุญาต MCP |
| โทเค็นเพื่อการเข้าถึง EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice ผ่าน `notes-agent` | เซิร์ฟเวอร์ MCP A |

โทเค็นสำหรับเซิร์ฟเวอร์ B จะถูกปฏิเสธที่เซิร์ฟเวอร์ A เช่นเดียวกับโทเค็นที่มีทั้ง
สองเซิร์ฟเวอร์อยู่ในกลุ่มผู้รับ โทเค็นจากเทนแนนต์ 2 โทเค็นที่ระบุชื่อผู้ออกระดับราก
`https://auth.example.com`และโทเค็นที่หมดอายุ แต่ละรายการจะได้รับ
`401 invalid_token`.

## ข้อมูลประจำตัวบริการเทียบกับการมอบสิทธิ์ให้ผู้ใช้

ส่วนขยายทั้งสองข้ามขั้นตอนเบราว์เซอร์ จึงสับสนกันได้ง่าย ความแตกต่างอยู่ที่
โทเค็นนั้นระบุถึงใคร ในตัวอย่างนี้ `notes-indexer` ใช้ข้อมูลประจำตัวไคลเอ็นต์ และ
`notes-agent` ใช้ EMA กับเซิร์ฟเวอร์โน้ตเดียวกัน

| คำถาม | ข้อมูลประจำตัวไคลเอ็นต์ (ข้อมูลประจำตัวบริการ) | การอนุญาตที่จัดการโดยองค์กร (การมอบสิทธิ์ให้ผู้ใช้) |
| --- | --- | --- |
| ส่วนขยาย | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| ใครเป็นผู้เริ่ม | งานตามกำหนดเวลา โดยไม่มีผู้ใช้อยู่ | Alice ผ่านเอเจนต์ AI ที่เธอลงชื่อเข้าใช้ |
| ใครรับรองผู้เรียก | ไคลเอ็นต์เอง ด้วย secret หรือ assertion ที่ลงนาม | Enterprise IdP ด้วย ID-JAG ที่ระบุถึง Alice |
| Grant ที่เซิร์ฟเวอร์การอนุญาต MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| การเปลี่ยนเส้นทางเบราว์เซอร์ | ไม่มี | ไม่มี เอเจนต์ไม่เคยไปยังปลายทางการอนุญาตของเซิร์ฟเวอร์การอนุญาต MCP |
| โทเค็นเพื่อการเข้าถึง `sub` | `notes-indexer`, ไคลเอ็นต์ | `00u-alice`, ผู้ใช้ |
| โทเค็นเพื่อการเข้าถึง `client_id` | `notes-indexer` | `notes-agent` |
| โทเค็นเพื่อการเข้าถึง `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| ใครเป็นผู้กำหนดขอบเขตสูงสุดของสิทธิ์ | สิทธิ์ที่เซิร์ฟเวอร์การอนุญาตอนุญาตให้ไคลเอ็นต์นั้น (`notes:read`) | นโยบาย IdP สำหรับกลุ่มของผู้ใช้ จากนั้นจึงเป็นเซิร์ฟเวอร์การอนุญาต |
| `list_my_notes` (ดำเนินการแทนผู้ใช้) | 403 `user_delegation_required` | 200, ดำเนินการแทน `00u-alice` |
| `index_stats` (เครื่องมือของบริการ) | 200 โดยไม่มีผู้ใช้: บริการทำงานในนามของตัวเอง | 200 โดยดำเนินการแทน `00u-alice` |
| โทเค็นรีเฟรช | ไม่มี ขอรับโทเค็นใหม่ด้วยข้อมูลรับรองเดิม | ไม่มี ขอรับ ID-JAG ใหม่จาก IdP |

โทเค็นข้อมูลรับรองไคลเอ็นต์มี `sub` เท่ากับ `client_id`เซิร์ฟเวอร์โน้ต
ถือว่านั่นคือ “ไม่มีผู้ใช้” และปฏิเสธเครื่องมือที่ดำเนินการแทนผู้ใช้ ซึ่งเป็น
นโยบายของเซิร์ฟเวอร์ในแล็บนี้ ไม่ใช่กฎจากส่วนขยาย เซิร์ฟเวอร์ของคุณเป็นผู้ตัดสินว่า
บริการจะเรียกใช้เครื่องมือใดได้บ้าง อย่าปล่อยให้ client ID ที่บังเอิญตรงกับ
subject ของผู้ใช้ทำงานในฐานะผู้ใช้นั้น โดย authorization server ในแล็บนี้ปฏิเสธการ
ลงทะเบียนไคลเอ็นต์ดังกล่าว

นโยบายยังทำงานในลักษณะเดียวกันผ่าน EMA เช่นกัน Bob อยู่ฝ่ายขาย ดังนั้น IdP จึงให้เขา
`notes:read` เท่านั้น เมื่อ `create_note` ร้องขอ `notes:write`, agent จะยกระดับสิทธิ์
แต่ IdP ยังคงระบุว่าให้อ่านอย่างเดียว และ agent ก็หยุดด้วยข้อผิดพลาด
`403 insufficient_scope` แทนที่จะลองใหม่

## เจรจาต่อรองส่วนขยาย และใช้ทางเลือกสำรองเมื่อไม่มีส่วนขยายนั้น

ส่วนขยายเป็นแบบเลือกใช้: “ส่วนขยายเป็นแบบเลือกใช้และไม่เปิดใช้งานตามค่าเริ่มต้น”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
แต่ละฝ่ายระบุสิ่งที่ตนรองรับ:

- ไคลเอ็นต์ระบุส่วนขยายไว้ใน
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`ของคำขอแต่ละครั้ง บันทึก
  แสดงส่วนขยายนี้ในทุก `tools/call`.
- สำหรับ EMA ไคลเอ็นต์ตรวจสอบข้อมูลเมตาของ MCP authorization server เพื่อหา
  `urn:ietf:params:oauth:grant-profile:id-jag` ในส่วน
  `authorization_grant_profiles_supported` (ข้อ 6 ของ EMA), และข้อมูลเมตาของ IdP เพื่อหา
  ใน `urn:ietf:params:oauth:token-type:id-jag` ส่วน
  `identity_chaining_requested_token_types_supported`.
- สำหรับข้อมูลรับรองไคลเอ็นต์ authorization server ระบุ `client_credentials`
  ใน `grant_types_supported`เซิร์ฟเวอร์ MCP ยังสามารถประกาศส่วนขยายใน
  ความสามารถของเซิร์ฟเวอร์ `server/discover` ซึ่งส่วนขยายระบุว่าเป็นทางเลือก แต่
  แนะนำให้ใช้

เมื่อฝ่ายใดฝ่ายหนึ่งไม่รองรับส่วนขยาย “ฝ่ายที่รองรับจำเป็นต้อง
ใช้พฤติกรรมของโปรโตคอลหลักแทน หรือปฏิเสธคำขอพร้อมส่งข้อผิดพลาดที่
เหมาะสม หากส่วนขยายนั้นเป็นข้อบังคับ”
([การลดระดับการทำงานอย่างราบรื่น](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
แล็บทดสอบผลลัพธ์ทั้งสองแบบ:

| สถานการณ์ | สิ่งที่ไคลเอ็นต์ทำ | สิทธิ์ที่ได้รับ |
| --- | --- | --- |
| authorization server ไม่ได้ประกาศโปรไฟล์ ID-JAG และ agent มีทางเลือกสำรอง | ใช้โฟลว์ authorization code หลัก โดยไม่เรียก IdP เลย | เหมือนเดิม `notes:read` ที่ไคลเอ็นต์จะร้องขอ |
| เหมือนเดิม แต่ agent ต้องใช้ EMA | แสดงข้อผิดพลาด `ExtensionUnavailable` ก่อนส่งคำขอโทเค็นใด ๆ | ไม่มีสิ่งใด |
| authorization server ไม่รองรับ `client_credentials` | แสดงข้อผิดพลาด `ExtensionUnavailable`. ไม่มีการส่งข้อมูลรับรอง | ไม่มีสิ่งใด |
| เซิร์ฟเวอร์ MCP ไม่ได้ประกาศส่วนขยายข้อมูลรับรองไคลเอ็นต์ | ยังทำงานได้: ข้อมูลเมตาของ authorization server เป็นตัวกำหนด | `reports:read` เท่านั้น |

การใช้ทางเลือกสำรองไม่ได้หมายถึงการขอสิทธิ์เพิ่ม ไคลเอ็นต์ที่ใช้ทางเลือกสำรองจะร้องขอ
scope ที่เซิร์ฟเวอร์ MCP ระบุ ไม่ใช่สิ่งที่ส่วนขยายอาจอนุญาต ดู
[บันทึกการสื่อสาร 04](transcripts/04-extension-not-advertised.md).

## ค้นหาข้อมูลเมตาของ issuer ที่มีพาธ

issuer ของ Tenant 1 มีพาธ: `https://auth.example.com/tenant1`. มีสอง
วิธีใส่ `/.well-known/` ชื่อเข้าไปใน URL แบบนี้:

- **การแทรกในพาธ** ใส่ชื่อที่รู้จักกันดีไว้ระหว่างโฮสต์กับพาธ
- **การต่อท้ายพาธ** เพิ่มชื่อที่รู้จักกันดีต่อท้ายพาธ

สำหรับ URL ของ issuer ที่มีองค์ประกอบพาธ “ไคลเอ็นต์ **ต้อง** ลองใช้ endpoint ตามลำดับความสำคัญต่อไปนี้”
ดังต่อไปนี้
([การค้นหา authorization server](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. ข้อมูลเมตา authorization server ของ OAuth 2.0 ที่ใช้การแทรกในพาธ:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. การค้นหา OpenID Connect ที่ใช้การแทรกในพาธ:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. การค้นหา OpenID Connect ที่ใช้การต่อท้ายพาธ:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

สำหรับ issuer ที่ไม่มีพาธ เช่น IdP ไคลเอ็นต์จะลอง
`/.well-known/oauth-authorization-server` แล้วจึงลอง
`/.well-known/openid-configuration` ที่รูท

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

ชุดทดสอบสามารถให้บริการข้อมูลเมตาของ Tenant 1 ได้จาก URL ทั้งสามแบบ และยัง
ให้บริการข้อมูลลวงที่รูทของโฮสต์ ซึ่งระบุ issuer เป็น `https://auth.example.com`
และเสนอ `notes:admin` scope ไคลเอ็นต์จะหยุดที่ `200`รายการแรก และไม่
ร้องขอ URL รูท อีกทั้งปฏิเสธเอกสารใด ๆ ที่มีค่า `issuer` ไม่ตรงกับ
issuer ที่กำลังค้นหาโดยตรง ข้อกำหนดระบุว่าหาก issuer แตกต่างกัน
“ไคลเอ็นต์ **ต้องไม่** ใช้ข้อมูลเมตานั้น” MCP Python SDK สร้าง
รายการเดียวกัน และมีการทดสอบเปรียบเทียบทั้งสองรายการ ดู
[บันทึกการสื่อสาร 05](transcripts/05-pathful-issuer-discovery.md), ซึ่ง URL สองรายการแรก
ส่งกลับ `404`.

## อย่าคาดหวังว่าจะได้รับโทเค็นรีเฟรช

กฎเรื่อง [โทเค็นรีเฟรช](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(ของ SEP-2207) ให้สิทธิ์แก่ไคลเอ็นต์ ไม่ใช่คำมั่นสัญญา ไคลเอ็นต์ "**อาจ** เพิ่ม
`offline_access` ลงใน `scope` พารามิเตอร์” เมื่อ authorization server ระบุ
ไว้ใน `scopes_supported`และไคลเอ็นต์ "**ต้องไม่** ถือว่าโทเค็นรีเฟรชจะได้รับการ
ออกให้ โดย AS ยังคงใช้ดุลยพินิจได้” เซิร์ฟเวอร์ MCP "**ไม่ควร**" ระบุ
`offline_access` ไว้ในข้อมูลเมตาของทรัพยากรที่มีการป้องกัน

Tenant 1 ระบุ `offline_access` และ `refresh_token` grant ไว้ แต่ใน
สถานการณ์นี้ ระบบปฏิเสธที่จะออกโทเค็นดังกล่าว โดยให้ `notes:read` และไม่ให้
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

ไคลเอ็นต์ลองใหม่ด้วย scope เพิ่มเติม และไม่ส่งคำขอรีเฟรชที่ไม่มีโทเค็นให้ใช้
เมื่อโทเค็นการเข้าถึงหมดอายุ ระบบจะทำการอนุญาตอีกครั้ง
ด้วย scope เท่ากับที่ร้องขอในครั้งแรกทุกประการ ดู
[บันทึกการสื่อสาร 06](transcripts/06-refresh-token-declined.md).

มีกฎที่เกี่ยวข้องกันสองข้อซึ่งใช้ได้ทั่วทั้งแล็บ:

- การรีเฟรชจะไม่ขยาย scope คำขอรีเฟรชที่ร้องขอ scope มากกว่า
  grant เดิมจะได้รับ `invalid_scope`
  ([ข้อ 6 ของ RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  โทเค็นรีเฟรชไม่สามารถย้ายไปใช้กับทรัพยากรอื่นได้ และโทเค็นรีเฟรชที่หมุนเวียนแต่ละรายการ
  ใช้ได้ครั้งเดียว การขอ scope เพิ่มเติมต้องให้ผู้ใช้อนุญาตอีกครั้งเสมอ
- โทเค็นการเข้าถึง EMA จะไม่มีโทเค็นรีเฟรช authorization server
  “ไม่ควรส่งคืน Refresh Token” สำหรับ ID-JAG และไคลเอ็นต์จะได้รับ ID-JAG ใหม่
  เมื่อโทเค็นการเข้าถึงหมดอายุ
  ([ข้อ 4.4.3 ของ ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## ตรวจสอบ issuer สามรายการที่แตกต่างกัน

มีการตรวจสอบ “issuer” แยกกันสามจุด และแต่ละจุดช่วยหยุดการโจมตีที่แตกต่างกัน:
การโจมตีแต่ละแบบ:

| การตรวจสอบ | เปรียบเทียบ | กับ | กฎ | เมื่อค่าไม่ตรงกัน |
| --- | --- | --- | --- | --- |
| issuer ของข้อมูลเมตา | `issuer` ในเอกสารข้อมูลเมตา | issuer ที่ใช้สร้าง URL | [ข้อ 3.3 ของ RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | ห้ามใช้ข้อมูลเมตา |
| issuer ของการตอบกลับ authorization | `iss` ในการเปลี่ยนเส้นทางกลับมายังแอปของคุณ | issuer ที่คุณส่งผู้ใช้ไปหา | [ข้อ 2.4 ของ RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | ห้ามแลกเปลี่ยน authorization code และห้ามแสดงข้อผิดพลาด |
| issuer ของโทเค็นการเข้าถึง | `iss` claim ในโทเค็น | authorization server ของเซิร์ฟเวอร์ MCP เอง | [ข้อ 4 ของ RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

การตรวจสอบข้อที่สองหยุดการโจมตีแบบสับสน ซึ่ง authorization server ที่เป็นอันตราย
หลอกให้แอปของคุณส่ง code ของเซิร์ฟเวอร์อื่นให้ตน ไคลเอ็นต์ MCP "**ต้อง**
ใช้การตรวจสอบตามข้อ 2.4 ของ RFC 9207 ก่อนส่ง
authorization code ไปยัง token endpoint ใด ๆ” และเปรียบเทียบด้วยการเทียบสตริง
แบบตรงตัว โดยไม่แปลงตัวพิมพ์เล็ก-ใหญ่หรือปรับเครื่องหมายทับท้าย
([การตรวจสอบการตอบกลับ authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` ในการตอบกลับ | การดำเนินการของไคลเอ็นต์ |
| --- | --- | --- |
| `true` | มีอยู่ | เปรียบเทียบกับ issuer ที่บันทึกไว้ |
| `true` | ไม่มี | ปฏิเสธการตอบกลับ |
| `false` หรือไม่มี | มีอยู่ | เปรียบเทียบกับ issuer ที่บันทึกไว้ |
| `false` หรือไม่มี | ไม่มี | ดำเนินการต่อ |

การทดสอบของแล็บตรวจสอบทุกแถวในตารางนั้นกับ
`validate_authorization_response_iss`MCP Python SDK และตรวจสอบว่าค่าที่ไม่ตรงกันจะทำให้
ไคลเอ็นต์หยุดก่อนส่งคำขอโทเค็นใด ๆ ตัวอย่าง TypeScript ใน
[ความปลอดภัยของ MCP](../../02-Security/samples/cimd-dcr-auth/README.md) มีการ
ตรวจสอบแบบเดียวกันใน
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer ที่ไม่ตรงกันต้องทำให้หยุดก่อนแลกเปลี่ยนโทเค็น”

> [!WARNING]
> subject ของโทเค็นไม่ได้บอกว่าใครเป็นผู้ออก ทั้ง ID-JAG และโทเค็นการเข้าถึง
> ต่างก็เกี่ยวข้องกับ `00u-alice`ผู้ใช้ ตรวจสอบ `iss`, `aud`ทั้งคู่ `typ`
> และเชื่อถือเฉพาะ issuer ที่คุณกำหนดค่าไว้เท่านั้น

## ลงทะเบียนเพียงครั้งเดียวต่อ authorization server

ไคลเอ็นต์ที่รองรับทุกตัวเลือก "**ควร**" ลงทะเบียนตามลำดับนี้
([การลงทะเบียนไคลเอ็นต์](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ข้อมูลไคลเอ็นต์ที่ลงทะเบียนไว้ล่วงหน้าสำหรับ authorization server นั้น
2. เอกสารข้อมูลเมตา Client ID (CIMD), เมื่อ authorization server ตั้งค่า
   `client_id_metadata_document_supported`.
3. การลงทะเบียนไคลเอ็นต์แบบไดนามิก (DCR), ซึ่งเลิกใช้แล้วและคงไว้เพื่อ
   ความเข้ากันได้กับระบบเดิม
4. สอบถามผู้ใช้

ข้อมูลรับรองเป็นของ authorization server ที่ออกข้อมูลเหล่านั้น ไคลเอ็นต์
"**ต้อง** ผูกข้อมูลรับรองเหล่านั้นกับ authorization server ที่เฉพาะเจาะจง
ซึ่งเป็นผู้ออก โดยใช้ `issuer` ตัวระบุของ authorization server เป็นกุญแจ” และ
"**ต้องไม่** นำข้อมูลรับรองไคลเอ็นต์จาก authorization server อื่นมาใช้ซ้ำ”
(หน้าเดียวกัน หัวข้อการผูกกับ Authorization Server).

ใน [บันทึกการสื่อสาร 07](transcripts/07-client-registration.md), เซิร์ฟเวอร์โน้ต
ย้ายจาก Tenant 1 ไปยัง Tenant 2 ไคลเอ็นต์เดสก์ท็อปสามตัวมี `notes-desktop`,
ข้อมูลที่ Tenant 1 ออกให้ ดังนั้นจึงไม่มีตัวใดส่งข้อมูลนั้นไปยัง Tenant 2:

- ไคลเอ็นต์ CIMD ใช้ client ID แบบ HTTPS ซึ่งใช้ได้กับ authorization server ใด ๆ
  ที่รองรับ CIMD และไม่เรียก endpoint สำหรับลงทะเบียนเลย
- ไคลเอ็นต์ DCR ที่ไม่ระบุ `application_type` จะถูกปฏิเสธ เพราะ OIDC
  ถือว่าสิ่งนี้เป็น `web` และแอป `web` ไม่สามารถใช้ URI เปลี่ยนเส้นทางแบบ loopback ได้ ไคลเอ็นต์ DCR
  ต้อง "**ระบุ** URI เปลี่ยนเส้นทางที่เหมาะสม `application_type`".
- ไคลเอ็นต์ DCR ที่ส่ง `application_type: "native"` จะลงทะเบียนสำเร็จ และบันทึก
  client ID ใหม่ไว้ภายใต้ issuer ของ Tenant 2

DCR ไม่สามารถสร้างตัวตนของบริการได้เช่นกัน authorization server ใน
แล็บนี้ลงทะเบียนเฉพาะไคลเอ็นต์สาธารณะที่มี `authorization_code` และ
`refresh_token` grant เท่านั้น และเอกสาร CIMD ไม่สามารถกำหนด
`client_credentials`.

## ส่งข้อมูลเมตาของคำขอที่เซิร์ฟเวอร์ตรวจสอบได้

คำขอ MCP ทุกคำในบันทึกการสื่อสารมี `Mcp-Method` และ `Mcp-Name`
ส่วนหัวควบคู่ไปกับเนื้อหา JSON-RPC
([HTTP แบบสตรีมได้](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
เซิร์ฟเวอร์ MCP ในชุดทดสอบตรวจสอบโทเค็น แล้วปฏิเสธคำขอที่ส่วนหัว
ไม่ตรงกับเนื้อหาคำขอ โดยส่ง HTTP `400` และข้อผิดพลาด JSON-RPC `-32020`ก่อนที่จะ
เรียกใช้เครื่องมือใด ๆ ส่วน
ไคลเอ็นต์ยังส่งเวอร์ชันโปรโตคอลและข้อมูลไคลเอ็นต์ใน `_meta` ทุก
คำขอ เพราะไม่มีเซสชันที่จดจำข้อมูลเหล่านี้ไว้

## เรียกใช้แล็บ

ทำตาม [โซลูชัน Python](solution/python/README.md) เพื่อตั้งค่า จากนั้นเรียกใช้
เดโมจาก `solution/python`:

```powershell
python -W error demo.py
```

เดโมจะเรียกใช้แปดสถานการณ์และพิมพ์รายงาน JSON หนึ่งชุด บันทึกการสื่อสาร HTTP ที่คอมมิตไว้
แสดงคำขอเดียวกันที่ส่งผ่านเครือข่าย:

| บันทึกการสื่อสาร | สิ่งที่ควรสังเกต |
| --- | --- |
| [01 การมอบสิทธิ์โดยผู้ใช้](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` ในการเปลี่ยนเส้นทาง การยกระดับสิทธิ์เป็น `notes:read notes:write` |
| [02 ข้อมูลรับรองไคลเอ็นต์](transcripts/02-client-credentials.md) | การยืนยันตัวตนของไคลเอ็นต์, `sub` เท่ากับ `client_id`, `403 user_delegation_required` |
| [03 การอนุญาตที่จัดการโดยองค์กร](transcripts/03-enterprise-managed-authorization.md) | การแลกเปลี่ยนโทเค็น `audience`, grant แบบ JWT bearer, ID-JAG ถูกเซิร์ฟเวอร์ MCP ปฏิเสธ |
| [04 ไม่มีการประกาศส่วนขยาย](transcripts/04-extension-not-advertised.md) | ไม่มีคำขอไปยัง IdP และใช้โฟลว์ authorization code เป็นทางเลือกสำรอง |
| [05 การค้นหา issuer ที่มีพาธ](transcripts/05-pathful-issuer-discovery.md) | คำตอบ `404` สองรายการ จากนั้นพบข้อมูลเมตาที่ URL รายการที่สาม |
| [06 ปฏิเสธโทเค็นรีเฟรช](transcripts/06-refresh-token-declined.md) | `offline_access` ที่ร้องขอ `notes:read` ที่ได้รับ อนุญาตอีกครั้ง |
| [07 การลงทะเบียนไคลเอ็นต์](transcripts/07-client-registration.md) | CIMD, คำขอ DCR ที่ถูกปฏิเสธ จากนั้น `application_type` `native` |

### ผลลัพธ์ที่คาดหวัง

รายงานย่อไว้ที่นี่: ละคีย์บางส่วนไว้ และค่าทุกค่าที่แสดง
ตรงกับเดโมทุกประการ มีการทดสอบบล็อกนี้เทียบกับ `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## ตรวจสอบพฤติกรรม

จาก `solution/python`ให้เรียกใช้:

```powershell
python -W error -m pytest -q
```

คาดว่าจะผ่านการทดสอบ 33 รายการ การทดสอบทุกครั้งจบด้วยการตรวจสอบ audit ซึ่งอ่านบันทึก
คำขอ ตรวจสอบโทเค็นแต่ละรายการที่ออกหรือยอมรับ และเทียบกับ
ขีดจำกัดจากการกำหนดค่า ได้แก่ scope ที่ MCP server แต่ละตัวกำหนด
โควตาของแต่ละบริการ และนโยบาย IdP ของแต่ละกลุ่ม นอกจากนี้ยังตรวจสอบการรีเฟรช
เทียบกับ grant ที่เป็นต้นทางด้วย ดังนั้นจึงไม่มีการทดสอบใดผ่านได้ในขณะที่โฟลว์บางส่วนแอบ
ขยายสิทธิ์การเข้าถึง และมี meta-test พิสูจน์ว่า audit ตรวจจับการขยายสิทธิ์แต่ละประเภทได้

| เกณฑ์ | การทดสอบ |
| --- | --- |
| ผู้ออกและกลุ่มเป้าหมายในแผนภาพการแลกเปลี่ยน ID-JAG ตรงกับโทเค็นจริง | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ผู้ออกและกลุ่มเป้าหมายในแผนภาพสัญญา client credentials ตรงกับโทเค็นจริง | `test_c1_client_credentials_contract_issuers_and_audiences` |
| ตารางอัตลักษณ์บริการเทียบกับการมอบสิทธิ์ของผู้ใช้ตรงกับ fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| ใช้เฉพาะเมทาดาทาในเครื่อง โดยปิด sockets | `test_c3_all_metadata_comes_from_local_fixtures` |
| issuer ที่มีพาธ: แทรกก่อน แล้วต่อท้าย ตามลำดับ SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| authorization server ปฏิเสธโทเค็นรีเฟรช แล้วไคลเอ็นต์อนุญาตอีกครั้งด้วย scope เดิม | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| การมอบสิทธิ์ของผู้ใช้ด้วย PKCE และ `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| มีกลุ่มเป้าหมายที่แตกต่างกันสามกลุ่ม และ MCP server ไม่ยอมรับ ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ปฏิเสธโทเค็นที่มีกลุ่มเป้าหมายไม่ถูกต้อง | `test_wrong_audience_token_rejected` |
| fallback เมื่อไม่มีการประกาศ EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ไม่รองรับ client credentials | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` การไม่ตรงกันถูกปฏิเสธก่อนส่งคำขอโทเค็น | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| การตรวจสอบ issuer ทั้งสามรายการแยกจากกัน | `test_three_issuer_checks_are_distinct` |
| การรีเฟรชไม่ขยาย scope | `test_refresh_never_broadens_scope` |
| EMA ต่ออายุด้วย ID-JAG ใหม่ ไม่ใช่โทเค็นรีเฟรช | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| authorization server ปฏิเสธ ID-JAG ที่ไม่ถูกต้อง: มี `aud`, `resource`, `client_id`, `typ`ผิด หรือใช้คีย์ลงนามผิด หมดอายุ ไม่มี subject หรือมี scope เกินกว่าที่ ID-JAG อนุญาต | `test_as_rejects_id_jag_claim_violations` |
| IdP ใช้นโยบายกลุ่มและกฎกลุ่มเป้าหมายเมื่อแลกเปลี่ยนโทเค็น | `test_idp_enforces_policy_on_token_exchange` |
| client credentials ต้องอยู่ภายในโควตาของแต่ละบริการ | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ปลายทางโทเค็นทั้งสองปฏิเสธวิธีการยืนยันตัวตนไคลเอ็นต์หลายวิธีด้วย HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` และ `Mcp-Name` ต้องตรงกับ body | `test_mcp_request_headers_must_match_body` |
| ข้อมูลรับรองที่ผูกกับ issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| ลำดับการลงทะเบียน, CIMD และ DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| ผู้ให้บริการของ MCP Python SDK ใช้งานกับ fixtures ได้ | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| audit ตรวจจับการขยายสิทธิ์ได้ | `test_audit_detects_each_kind_of_broadening` |
| transcripts และ README นี้ตรงกับ fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

พอร์ต [TypeScript](solution/typescript/README.md) ทดสอบด้วย
audit เดียวกัน จาก `solution/typescript`ให้เรียกใช้ `npm ci`, `npm run build`และ
`npm test`ซึ่งครอบคลุมกลุ่มเป้าหมายทั้งสาม การปฏิเสธกลุ่มเป้าหมายที่ไม่ถูกต้อง
fallback และความล้มเหลวอย่างถูกต้อง การไม่ตรงกันของ RFC 9207 `iss` โทเค็นรีเฟรชที่ถูกปฏิเสธ
การค้นหา issuer ที่มีพาธ และข้อมูลรับรองที่ผูกกับ issuer

## ทดลองใช้กับ tenant จริง

หากต้องการทำซ้ำแล็บกับผู้ให้บริการข้อมูลระบุตัวตนจริง ให้ตรวจสอบเมทาดาทาที่เผยแพร่
ก่อน มองหา `authorization_grant_profiles_supported` บน MCP
authorization server และ `identity_chaining_requested_token_types_supported`
บน IdP หากไม่มีรายการใดรายการหนึ่ง แสดงว่าผู้ให้บริการไม่รองรับ EMA และไคลเอ็นต์ของคุณ
ควรใช้ fallback ตามที่แสดงใน transcript 04 จากนั้นเปรียบเทียบโทเค็นที่ถอดรหัสแล้ว
กับตารางใน [โทเค็นทุกตัวในแล็บ](#every-token-in-the-lab).

> [!NOTE]
> ยังไม่ได้ทดลองแล็บนี้กับ Microsoft Entra ID, Okta หรือ
> IdP แบบโฮสต์รายอื่น ไม่สามารถยืนยันได้ว่าผู้ให้บริการรายใดออก ID-JAG และมี claim ใดบ้าง
> **ยังไม่ได้รับการยืนยัน** ในที่นี้ บทเรียน [Entra ID](../mcp-security-entra/README.md)
> แสดงการตั้งค่าการมอบสิทธิ์ผู้ใช้ที่ใช้งานได้กับ tenant จริง

## สิ่งที่แล็บนี้ไม่ได้ตรวจสอบ

รายการต่อไปนี้อยู่นอกขอบเขตการทดสอบ และแต่ละรายการระบุว่า **ยังไม่ได้รับการยืนยัน**:

- พฤติกรรมของผู้ให้บริการข้อมูลระบุตัวตนจริง รวมถึง Microsoft Entra ID และ Okta
- เครือข่ายจริงและ TLS คำขอทั้งหมดเป็นการเรียกฟังก์ชันภายในโปรเซส
- ส่วนต่าง ๆ ของแล็บ Python ที่พอร์ต TypeScript ไม่ได้ทำซ้ำ เช่น
  การทดสอบผู้ให้บริการ SDK และการลงทะเบียน CIMD กับ DCR โดย README ระบุรายการเหล่านี้ไว้
- การตรวจสอบไวยากรณ์ Markdown และการแสดงผล Mermaid ของ README นี้
- การทำงานตามข้อกำหนด MCP server อย่างครบถ้วน fixture server ตอบกลับ `tools/call` เท่านั้น
  ออบเจ็กต์ capabilities เป็นแบบที่ผลลัพธ์ `server/discover` จะมีได้
  แต่ไม่ได้ให้บริการเมธอด `server/discover` ดังกล่าว
- SAML assertion หรือโทเค็นรีเฟรชของ IdP ในฐานะ subject สำหรับแลกเปลี่ยนโทเค็น
- การจัดการคีย์สำหรับใช้งานจริง fixtures สร้างคีย์ชั่วคราวเมื่อเริ่มต้น

## ความเกี่ยวข้องกับบทเรียนอื่น

- [ความปลอดภัย MCP](../../02-Security/README.md) แนะนำ OAuth สำหรับ MCP และมีตัวอย่าง CIMD และ DCR ใน
  TypeScript
- [Entra ID](../mcp-security-entra/README.md) ออกโทเค็นการเข้าถึง Entra แบบทั่วไปสำหรับ
  การมอบสิทธิ์ผู้ใช้ แต่ไม่ได้แสดงการแลกเปลี่ยน ID-JAG
- [เดโม OAuth 2.0](../mcp-oauth2-demo/README.md) เรียกใช้ Spring authorization
  server พร้อม `client_credentials`ซึ่งมีมาก่อนสัญญาของส่วนขยาย
  client credentials เช่น audience ของ client assertion

## ที่มาของแหล่งข้อมูล

ตรวจสอบเมื่อ 2026-12-03 โดยเทียบกับหน้าที่เผยแพร่ด้านล่าง ส่วนขยายการอนุญาต
ทั้งสองรายการระบุสถานะเป็น **Stable** ใน
[ภาพรวมส่วนขยาย](https://modelcontextprotocol.io/extensions/overview).

### แหล่งข้อมูลเชิงบรรทัดฐาน

| หัวข้อ | แหล่งข้อมูล | สถานะ |
| --- | --- | --- |
| EMA: การแลกเปลี่ยนโทเค็น `audience` และ `resource` (MUST)audience ของ access token (MUST)การค้นหาผ่าน `authorization_grant_profiles_supported` | [ภาพรวม EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [ข้อกำหนด EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) หัวข้อ 4, 5.1, 6 | SEP-990, Stable |
| รูปแบบ ID-JAG `typ` `oauth-id-jag+jwt`ไม่ใช้โทเค็นรีเฟรช (SHOULD NOT)เมทาดาทา IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) หัวข้อ 4.4.1, 4.4.3, 7 | เอกสารร่าง Internet-Draft ของ IETF |
| client credentials: assertion `iss`, `sub`และ `aud` (เฉพาะ issuer)ความสามารถของไคลเอ็นต์ใน `_meta`การประกาศของเซิร์ฟเวอร์ซึ่งเป็นทางเลือก | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [ข้อกำหนด 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stable |
| เลือกใช้ส่วนขยายได้ หากไม่รองรับให้ใช้ fallback หรือปฏิเสธ | [ภาพรวมส่วนขยาย](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | ปัจจุบัน |
| ลำดับการค้นหา issuer ที่มีพาธ (MUST)issuer ของเมทาดาทาต้องตรงกันทุกประการ (MUST) | [การค้นหา authorization server](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY)ไม่สันนิษฐานว่าจะมีโทเค็นรีเฟรช (MUST NOT)ไม่อยู่ในเมทาดาทาทรัพยากร (SHOULD NOT) | [โทเค็นรีเฟรช](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| คำขอ step-up ใช้ผลรวมของ scope | [โฟลว์การอนุญาตแบบ step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| การตรวจสอบ `iss` คำตอบการอนุญาต (MUST)ไม่มีการปรับรูปแบบให้เป็นมาตรฐาน (MUST NOT) | [การตรวจสอบคำตอบการอนุญาต](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ลำดับการลงทะเบียน (SHOULD), `application_type` (MUST)ข้อมูลรับรองที่ผูกกับ issuer (MUST) | [การลงทะเบียนไคลเอ็นต์](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; เลิกใช้ DCR แล้ว |
| การรีเฟรชต้องไม่ขยาย scope | [RFC 6749 หัวข้อ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL ของเมทาดาทาและ issuer ต้องตรงกัน | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) หัวข้อ 3.1 และ 3.3 | RFC |
| โทเค็นการเข้าถึง `typ` `at+jwt` และ `iss` และ `aud` การตรวจสอบ | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) หัวข้อ 4 | RFC |
| การแลกเปลี่ยนโทเค็น, grant แบบ JWT bearer และ client assertion, PKCE, ตัวระบุทรัพยากร, เมทาดาทาทรัพยากรที่มีการป้องกัน | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### แนวปฏิบัติของแล็บ ไม่ใช่ข้อกำหนด

- ข้อผิดพลาด `user_delegation_required` และกฎที่ห้ามโทเค็นบริการ
  เรียกใช้เครื่องมือของผู้ใช้ เป็นนโยบายเซิร์ฟเวอร์ของแล็บนี้
- นโยบายกลุ่มของ IdP โควตา scope แยกตามบริการ และ
  การเลือกละ `offline_access` เป็นการตั้งค่าของ fixtures
- การอนุญาตอีกครั้งด้วย scope เดิมหลังโทเค็นรีเฟรชถูกปฏิเสธ เป็นแนวปฏิบัติที่ปลอดภัย
  ซึ่งเป็นไปตาม MUST NOT ข้างต้น ข้อกำหนดไม่ได้
  กำหนดว่าครั้งต่อไปไคลเอ็นต์ต้องทำอย่างไร
- การปฏิเสธ client ID ที่ตรงกับ subject ของผู้ใช้ และการปฏิเสธ assertion ที่ถูกเล่นซ้ำ
  รวมถึงการจำกัดอายุ assertion ไว้ที่ 300 วินาที เป็นทางเลือกเพื่อเพิ่มความปลอดภัย
  เหล่านี้
- `X-Fixture-User` ใช้แทนเซสชันเบราว์เซอร์ authorization server จริง
  ใช้คุกกี้และหน้าเข้าสู่ระบบ

กลับไปที่ [หัวข้อขั้นสูง](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->