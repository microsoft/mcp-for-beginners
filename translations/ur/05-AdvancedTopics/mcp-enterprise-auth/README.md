# یہ ٹوکن کس نے جاری کیا، اور کس کے لیے؟

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ہر رسائی ٹوکن دو سوالوں کے جواب دیتا ہے: اسے کس نے جاری کیا، اور یہ کس کے لیے ہے۔
اس لیب میں آپ ایک MCP سرور کے لیے ٹوکن حاصل کرنے کے تین طریقے ساتھ ساتھ چلاتے ہیں،
مقامی فکسچرز کے خلاف۔ پھر آپ ہر ٹوکن کے جاری کنندہ (`iss`)، موضوع
(`sub`)، اور سامعین (`aud`)کو دیکھتے ہیں، اور سرورز کو ایسے ٹوکن مسترد کرتے دیکھتے ہیں جو
ان میں سے کسی ایک سوال کا غلط جواب دیتے ہیں۔

دفتر کی عمارت کا تصور کریں۔ ایک **ملاقاتی بیج** صارف کی تفویض ہے: استقبالیہ
ایک مہمان کے لیے، ایک منزل کے لیے، مہمان کے سائن اِن کرنے کے بعد بیج جاری کرتا ہے۔ ایک **ترسیل
وین کا پاس** کلائنٹ اسناد ہے: یہ گاڑی کو اندر آنے دیتا ہے، لیکن اس کے پیچھے کوئی شخص نہیں ہوتا
، اس لیے یہ کسی کا دفتر نہیں کھول سکتا۔ ایک **ملازم کا بیج** مرکزی دفتر کی جانب سے جاری کیا گیا
Enterprise-Managed Authorization ہے (EMA): مرکزی دفتر
ملازم کی ضمانت دیتا ہے، اور مقامی استقبالیہ اس خط کے بدلے منزل کا بیج دیتا ہے۔ کوئی بھی
دروازہ براہِ راست کھولنے کے لیے مرکزی دفتر کا خط استعمال نہیں کرتا۔

یہ لیب دو Stable اجازت کی توسیعات، کلائنٹس کے میٹاڈیٹا تلاش کرنے کے طریقے میں ایک تبدیلی،
اور ٹوکن کے غلط استعمال کو روکنے والی جانچوں کا احاطہ کرتی ہے:

- [انٹرپرائز کے زیرِ انتظام اجازت](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990، Stable)
- [OAuth کلائنٹ اسناد](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046، Stable)
- [اجازت سرور کی دریافت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  پاتھ والے جاری کنندگان کے لیے (SEP-2351)
- [ریفریش ٹوکن](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  جسے اجازت سرور جاری کرنے سے انکار کر سکتا ہے (SEP-2207)
- اجازت کے جواب میں جاری کنندہ کی جانچ
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))، اور فی جاری کنندہ محفوظ
  کلائنٹ اسناد

> [!IMPORTANT]
> یہاں موجود ہر چیز تدریسی فکسچر ہے۔ شناخت فراہم کنندہ، اجازت
> سرورز، اور MCP سرورز Python آبجیکٹس ہیں جو عارضی
> ES256 کیز اور ایک مقررہ گھڑی سے ٹوکن پر دستخط کرتے ہیں۔ درخواستیں کبھی بھی عمل سے باہر نہیں جاتیں۔ ان
> فکسچرز کو پروڈکشن میں نقل نہ کریں۔ اس کے بجائے اپنا شناخت فراہم کنندہ اور MCP SDK استعمال کریں۔

## سیکھنے کے مقاصد

- تینوں طریقوں کا خاکہ بنائیں: authorization code اور PKCE کے ساتھ صارف کی تفویض،
  مشین سے مشین (M2M) کلائنٹ اسناد کی توسیع کے ساتھ، اور EMA کے ذریعے
  شناختی دعوے کا رسائی ٹوکن کے لیے تبادلہ۔
- ہر طریقے کے ہر ٹوکن کا جاری کنندہ، موضوع، اور سامعین بتائیں، اور
  وضاحت کریں کہ ID ٹوکن، ID-JAG، اور رسائی ٹوکن کے
  سامعین الگ الگ کیوں ہیں۔
- سروس کی شناخت کا انٹرپرائز شناخت فراہم کنندہ کے ذریعے تفویض کردہ صارف سے موازنہ کریں
  شناخت فراہم کنندہ (IdP).
- معلوم کریں کہ اجازت سرور کسی توسیع کی تشہیر نہ کرے، اور
  بنیادی طریقے پر واپس جائیں یا صاف طور پر ناکام ہوں۔
- پاتھ والے جاری کنندہ کے لیے میٹاڈیٹا URLs، MCP کے مطلوبہ ترتیب کے مطابق بنائیں۔
- ایسے اجازت سرور سے نمٹیں جو ریفریش ٹوکن جاری کرنے سے انکار کرے،
  مزید رسائی مانگے بغیر۔
- جاری کنندہ کی تین جانچوں میں فرق کریں: میٹاڈیٹا کا جاری کنندہ، اجازت کے جواب کا
  جاری کنندہ، اور رسائی ٹوکن کا جاری کنندہ۔
- کلائنٹ اسناد کو اجازت سرور کے جاری کنندہ کے مطابق محفوظ رکھیں، اور انہیں
  تجویز کردہ ترتیب سے رجسٹر کریں۔

## پیشگی تقاضے

OAuth کے حصے پڑھیں [MCP سیکیورٹی](../../02-Security/README.md)۔
[Entra ID کا سبق](../mcp-security-entra/README.md) اور
[OAuth 2.0 ڈیمو](../mcp-oauth2-demo/README.md) حقیقی ٹیننٹ اور Spring
اجازت سرور دکھاتے ہیں۔ اس لیب کے لیے ان میں سے کسی کی ضرورت نہیں۔

| زبان | رن ٹائم | مقررہ SDK | ہدایات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python حل](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | کوئی نہیں؛ TypeScript `6.0.3` بلڈ کے لیے | [TypeScript حل](solution/typescript/README.md) |
| HTTP | کوئی بھی Markdown ویوئر | کوئی نہیں | [ٹرانسکرپٹس](#run-the-lab) |

کسی کلاؤڈ وسائل، اکاؤنٹ، یا نیٹ ورک رسائی کی ضرورت نہیں۔ TypeScript
پورٹ اسی مقامی جاری کنندگان کے ساتھ بنیادی معاہدہ چلاتا ہے۔ یہ
Python کے ہر ٹیسٹ کو نہیں دہراتا؛ اس کی README دیکھیں۔

60 سے 90 منٹ مختص کریں۔

## فریقین سے واقف ہوں

| فریق | شناخت کنندہ | کردار |
| --- | --- | --- |
| انٹرپرائز IdP | `https://idp.example.com` | صارفین کو سائن اِن کرتا ہے اور ID ٹوکن اور ID-JAG جاری کرتا ہے |
| MCP اجازت سرور، ٹیننٹ 1 | `https://auth.example.com/tenant1` | دونوں MCP سرورز کے لیے رسائی ٹوکن جاری کرتا ہے۔ اس کے جاری کنندہ میں ایک پاتھ ہے۔ |
| MCP اجازت سرور، ٹیننٹ 2 | `https://auth.example.com/tenant2` | صرف اس وقت استعمال ہوتا ہے جب نوٹس سرور منتقل ہو |
| MCP سرور A | `https://mcp.example.com/notes` | نوٹس ٹولز: `list_my_notes`, `create_note`, `index_stats` |
| MCP سرور B | `https://mcp.example.com/reports` | رپورٹس ٹول: `nightly_summary` |
| صارفین | `00u-alice` (فنانس), `00u-bob` (سیلز) | انٹرپرائز پالیسی فنانس کو پڑھنے اور لکھنے، اور سیلز کو صرف پڑھنے کی اجازت دیتی ہے |

کلائنٹس ہیں `notes-desktop` (ایک ڈیسک ٹاپ ایپ جس میں صارف سائن اِن کرتا ہے),
`notes-agent` (ایک AI ایجنٹ جس کی انٹرپرائز IdP ضمانت دیتا ہے)، اور دو ایسی سروسز
جن میں کوئی صارف نہیں: `notes-indexer` اور `nightly-report-bot`.

## رسائی ٹوکن حاصل کرنے کے تین طریقے

### authorization code اور PKCE کے ذریعے صارف کی تفویض

یہ بنیادی MCP طریقہ ہے۔ ایلس ایک ڈیسک ٹاپ ایپ استعمال کرتی ہے۔ ایپ اس کا براؤزر
PKCE چیلنج کے ساتھ MCP اجازت سرور پر بھیجتی ہے
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) اور ایک `resource`
پیرامیٹر ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) جو نام بتاتا ہے
MCP سرور کا۔ واپس آنے والا رسائی ٹوکن ایلس کے بارے میں اور صرف اسی ایک
سرور کے لیے ہوتا ہے۔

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

جب `create_note` واپس کرتا ہے `403 insufficient_scope`، تو ایپ
[اضافی اجازت کا طریقہ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
چلاتی ہے اور پہلے مانگی گئی اجازتوں اور چیلنج میں
درج کردہ اجازتوں کے اتحاد کی درخواست کرتی ہے (SEP-2350)۔ دیکھیں [ٹرانسکرپٹ 01](transcripts/01-user-delegation.md).

### کلائنٹ اسناد کی توسیع کے ساتھ مشین سے مشین

رات کو چلنے والے کام کا کوئی صارف نہیں ہوتا۔ یہ دستخط شدہ کلائنٹ
دعوے سے اپنی شناخت ثابت کرتا ہے ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) اور استعمال کرتا ہے
یہ `client_credentials` گرانٹ۔ کوئی براؤزر یا رضامندی کی اسکرین نہیں ہوتی۔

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

دیکھیں [ٹرانسکرپٹ 02](transcripts/02-client-credentials.md)۔ یہ یہ بھی دکھاتا ہے
`notes-indexer`، ایک دوسری سروس جو کلائنٹ سیکرٹ سے توثیق کرتی ہے۔

### انٹرپرائز کے زیرِ انتظام اجازت

ایلس اپنی کمپنی کے IdP کے ذریعے AI ایجنٹ میں پہلے ہی سائن اِن کر چکی ہے، اس لیے ایجنٹ
اس کا ID ٹوکن اپنے پاس رکھتا ہے۔ ایجنٹ IdP سے کہتا ہے کہ وہ اس ID ٹوکن کو ایک
شناختی دعوے کے JWT اجازت گرانٹ (ID-JAG) میں تبدیل کرے، ٹوکن کے تبادلے کے ذریعے
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))۔ پھر وہ
JWT bearer گرانٹ کے ساتھ ID-JAG کو MCP اجازت سرور کے سامنے پیش کرتا ہے۔ ایلس کو
رضامندی کی کوئی اسکرین نہیں دکھائی دیتی، اور IdP کی پالیسی طے کرتی ہے کہ ایجنٹ کیا کر سکتا ہے۔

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

دیکھیں [ٹرانسکرپٹ 03](transcripts/03-enterprise-managed-authorization.md)۔ اس کی
آخری درخواست ID-JAG براہِ راست MCP سرور کو بھیجتی ہے، جو اسے مسترد کر دیتا ہے۔

## ہر ٹوکن کے جاری کنندہ اور سامعین کو دیکھیں

### ID-JAG کے تبادلے میں جاری کنندگان اور سامعین

تین ٹوکن، دو جاری کنندگان، تین سامعین۔ ہر ٹوکن صرف اگلے مرحلے پر کام کرتا ہے۔
لیبل فکسچر میں موجود اصل دعووں کی قدریں ہیں، اور ایک ٹیسٹ
ان کا تار پر بھیجے گئے ٹوکنز سے موازنہ کرتا ہے۔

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

- یہ **ID ٹوکن**'کا سامعین SSO کلائنٹ (`notes-agent-sso`)ہے۔ یہ ثابت کرتا ہے کہ
  ایلس نے ایجنٹ میں سائن اِن کیا۔ یہ کہیں اور کام نہیں آتا۔
- یہ **ID-JAG**'کا سامعین MCP اجازت سرور کا جاری کنندہ ہے۔ EMA
  تفصیلات کہتی ہیں کہ ٹوکن کا تبادلہ `audience` "**لازماً** وسائل کے اجازت سرور کا جاری کنندہ
  شناخت کنندہ ہونا چاہیے»، اور `resource`، اگر مقرر ہو،
  "**لازماً** MCP سرور کا وسائل شناخت کنندہ ہونا چاہیے»
  ([EMA سیکشن 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- یہ **رسائی ٹوکن**'کا سامعین MCP سرور ہے۔ اجازت سرور
  "**لازماً**" اسے «اس `resource` دعوے میں شناخت کردہ MCP سرور تک
  محدود رکھے» (EMA سیکشن 5.1).

MCP سرور صرف `at+jwt` ایسے ٹوکنز قبول کرتا ہے
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) جو اس کے اپنے
اجازت سرور سے آئے ہوں اور جن کے سامعین خود وہ سرور ہو۔ اسی لیے وہ
ID-JAG کبھی قبول نہیں کرتا، حالانکہ دونوں ٹوکنز کا موضوع ایلس ہے۔

### کلائنٹ اسناد کے معاہدے میں جاری کنندگان اور سامعین

M2M میں، کلائنٹ اپنا دعویٰ خود جاری کرتا ہے، اور کہیں بھی کوئی صارف نہیں ہوتا۔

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

کلائنٹ اسناد کی توسیع کہتی ہے کہ دعوے کا `iss` اور `sub` یہ ہونے چاہئیں:
کلائنٹ ID، اور اس کا `aud` اجازت سرور کا جاری کنندہ شناخت کنندہ ہونا چاہیے، «
واحد قدر کے طور پر»، نہ کہ ٹوکن اینڈ پوائنٹ URL
([OAuth کلائنٹ اسناد](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
فکسچر ٹوکن اینڈ پوائنٹ سے مخاطب دعوے کو مسترد کرتا ہے، اور
دوبارہ چلائے گئے دعوے کو بھی مسترد کرتا ہے۔

### لیب میں ہر ٹوکن

| ٹوکن | جاری کنندہ (`iss`) | موضوع (`sub`) | سامعین (`aud`) | کس کی طرف سے عمل کرتا ہے | کس کے ذریعے جانچا جاتا ہے |
| --- | --- | --- | --- | --- | --- |
| صارف کی تفویض کا رسائی ٹوکن | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ایلس، بذریعہ `notes-desktop` | MCP سرور A |
| کلائنٹ دعویٰ | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | کوئی نہیں۔ یہ کلائنٹ کی شناخت ثابت کرتا ہے۔ | MCP اجازت سرور |
| کلائنٹ اسناد کا رسائی ٹوکن | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | خود سروس | MCP سرور B |
| ID ٹوکن | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | ایلس، ایجنٹ میں سائن اِن کرتے ہوئے | ایجنٹ |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ایلس، بذریعہ `notes-agent` | MCP اجازت سرور |
| EMA رسائی ٹوکن | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ایلس، بذریعہ `notes-agent` | MCP سرور A |

سرور B کے لیے ٹوکن سرور A پر مسترد ہو جاتا ہے، اور اسی طرح ایسا ٹوکن بھی مسترد ہوتا ہے جس کے
سامعین میں دونوں سرور ہوں، ٹیننٹ 2 کا ٹوکن ہو، جڑ کے جاری کنندہ کا نام درج ہو
`https://auth.example.com`، یا جس کی میعاد ختم ہو چکی ہو۔ ہر ایک کو
`401 invalid_token`.

## سروس کی شناخت بمقابلہ صارف کی تفویض

دونوں توسیعات براؤزر کو چھوڑ دیتی ہیں، اس لیے انہیں خلط ملط کرنا آسان ہے۔ فرق یہ ہے کہ
ٹوکن کس کے بارے میں ہے۔ یہاں، `notes-indexer` نوٹس سرور کے لیے کلائنٹ اسناد استعمال کرتا ہے اور
`notes-agent` اسی نوٹس سرور کے لیے EMA استعمال کرتا ہے۔

| سوال | کلائنٹ اسناد (سروس کی شناخت) | انٹرپرائز کے زیرِ انتظام اجازت (صارف کی تفویض) |
| --- | --- | --- |
| توسیع | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| اسے کون شروع کرتا ہے | ایک طے شدہ کام، جس وقت کوئی صارف موجود نہیں ہوتا | ایلس، اس AI ایجنٹ کے ذریعے جس میں اس نے سائن اِن کیا ہے |
| درخواست گزار کی ضمانت کون دیتا ہے | کلائنٹ خود، سیکرٹ یا دستخط شدہ دعوے کے ذریعے | انٹرپرائز IdP، ایلس کے بارے میں ID-JAG کے ذریعے |
| MCP اجازت سرور پر گرانٹ | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| براؤزر ری ڈائریکٹ | کوئی نہیں | کوئی نہیں۔ ایجنٹ کبھی بھی MCP اجازت سرور کے اجازت اینڈ پوائنٹ پر نہیں جاتا۔ |
| رسائی ٹوکن `sub` | `notes-indexer`، کلائنٹ | `00u-alice`، صارف |
| رسائی ٹوکن `client_id` | `notes-indexer` | `notes-agent` |
| رسائی ٹوکن `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| اسکوپس کی حد کون مقرر کرتا ہے | اس کلائنٹ کے لیے اجازت سرور کی مقرر کردہ حد (`notes:read`) | صارف کے گروپ کے لیے IdP پالیسی، پھر اجازت سرور |
| `list_my_notes` (کسی صارف کی طرف سے عمل کرتا ہے) | 403 `user_delegation_required` | 200، کی طرف سے عمل کرتے ہوئے `00u-alice` |
| `index_stats` (سروس ٹول) | 200، کوئی صارف نہیں: سروس خود اپنی حیثیت سے کام کرتی ہے | 200، کی طرف سے کام کرتے ہوئے `00u-alice` |
| ریفریش ٹوکن | کچھ نہیں۔ انہی اسناد کے ساتھ نیا ٹوکن مانگیں۔ | کچھ نہیں۔ IdP سے نیا ID-JAG حاصل کریں۔ |

کلائنٹ کریڈینشلز ٹوکن کا `sub` کے برابر `client_id`ہے۔ نوٹس سرور
اسے "کوئی صارف نہیں" سمجھتا ہے اور ایسے ٹولز سے انکار کرتا ہے جو کسی صارف کی طرف سے کام کرتے ہیں۔ یہ سرور کی
اس لیب میں پالیسی ہے، ایکسٹینشن کا اصول نہیں۔ آپ کا سرور طے کرتا ہے کہ ایک سروس کون سے
ٹولز استعمال کر سکتی ہے۔ کبھی بھی ایسے کلائنٹ ID کو، جو اتفاقاً کسی صارف کے
subject سے میل کھاتا ہو، اس صارف کے طور پر کام کرنے نہ دیں؛ اس لیب میں اجازت دینے والا سرور ایسے کلائنٹ کو
رجسٹر کرنے سے انکار کرتا ہے۔

EMA کے ذریعے بھی پالیسی اسی طرح کام کرتی ہے۔ باب سیلز میں ہے، اس لیے IdP اسے
`notes:read` صرف `create_note` مانگتا ہے `notes:write`، تو ایجنٹ
آگے بڑھاتا ہے، لیکن IdP پھر بھی صرف پڑھنے کی اجازت دیتا ہے، اور ایجنٹ رک جاتا ہے،
`403 insufficient_scope` دوبارہ کوشش کرنے کے بجائے۔

## ایکسٹینشن پر گفت و شنید کریں، اور نہ ہونے پر متبادل طریقہ اپنائیں

ایکسٹینشنز اختیاری ہیں: "ایکسٹینشنز اختیاری ہیں اور بطورِ ڈیفالٹ کبھی فعال نہیں ہوتیں"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ہر فریق بتاتا ہے کہ وہ کن چیزوں کو سپورٹ کرتا ہے:

- کلائنٹ ہر درخواست کے
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`میں ایکسٹینشن درج کرتا ہے۔
  ٹرانسکرپٹس میں یہ ہر `tools/call`.
- EMA کے لیے، کلائنٹ MCP اجازت سرور کے میٹاڈیٹا میں
  `urn:ietf:params:oauth:grant-profile:id-jag` کو
  `authorization_grant_profiles_supported` (EMA سیکشن 6)میں، اور IdP کے
  میٹاڈیٹا میں `urn:ietf:params:oauth:token-type:id-jag` کو
  `identity_chaining_requested_token_types_supported`.
- کلائنٹ کریڈینشلز کے لیے، اجازت سرور `client_credentials`
  کو `grant_types_supported`میں درج کرتا ہے۔ MCP سرور ایکسٹینشن کو اپنے
  کی `server/discover` صلاحیتوں میں بھی مشتہر کر سکتا ہے، جسے ایکسٹینشن اختیاری مگر
  تجویز کردہ قرار دیتی ہے۔

جب کوئی ایک فریق کسی ایکسٹینشن کو سپورٹ نہیں کرتا، تو "سپورٹ کرنے والے فریق کو
یا تو بنیادی پروٹوکول کے رویے پر واپس جانا چاہیے یا اگر ایکسٹینشن لازمی ہو تو درخواست کو
مناسب خرابی کے ساتھ مسترد کرنا چاہیے"
([خوب صورتی سے ناکامی برداشت کرنا](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
لیب دونوں نتائج کی جانچ کرتی ہے:

| صورتِ حال | کلائنٹ کیا کرتا ہے | رسائی دی گئی |
| --- | --- | --- |
| اجازت سرور ID-JAG پروفائل مشتہر نہیں کرتا، اور ایجنٹ کے پاس متبادل طریقہ موجود ہے | بنیادی authorization code flow استعمال کرتا ہے۔ یہ کبھی IdP کو کال نہیں کرتا۔ | وہی `notes:read` جس کی یہ درخواست کرتا |
| وہی، مگر ایجنٹ کو EMA درکار ہے | اٹھاتا ہے `ExtensionUnavailable` کوئی ٹوکن درخواست بھیجنے سے پہلے | کچھ نہیں |
| اجازت سرور سپورٹ نہیں کرتا `client_credentials` | اٹھاتا ہے `ExtensionUnavailable`۔ کوئی اسناد نہیں بھیجی جاتیں۔ | کچھ نہیں |
| MCP سرور client credentials ایکسٹینشن مشتہر نہیں کرتا | پھر بھی کام کرتا ہے: اجازت سرور کا میٹاڈیٹا فیصلہ کرتا ہے | `reports:read` صرف |

متبادل طریقہ اختیار کرنے کا مطلب کبھی بھی زیادہ مانگنا نہیں ہوتا۔ متبادل طریقہ اختیار کرنے والا کلائنٹ وہ
scopes مانگتا ہے جنہیں MCP سرور نے نامزد کیا ہے، نہ کہ وہ کچھ جس کی ایکسٹینشن نے اجازت دی ہو۔ دیکھیں
[ٹرانسکرپٹ 04](transcripts/04-extension-not-advertised.md).

## پاتھ والے issuer کا میٹاڈیٹا تلاش کریں

ٹیننٹ 1 کے issuer میں ایک path ہے: `https://auth.example.com/tenant1`۔ اسے URL میں رکھنے کے دو
طریقے ہیں کہ `/.well-known/` نام وہاں شامل کیا جائے:

- **پاتھ میں اندراج** well-known نام کو host اور path کے درمیان رکھتا ہے۔
- **پاتھ کے آخر میں اضافہ** well-known نام کو path کے بعد شامل کرتا ہے۔

path اجزا والے issuer URLs کے لیے، "کلائنٹس **لازماً** اینڈپوائنٹس کو درج ذیل
ترجیحی ترتیب میں آزمانے
([اجازت سرور کی دریافت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. path insertion کے ساتھ OAuth 2.0 اجازت سرور کا میٹاڈیٹا:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. path insertion کے ساتھ OpenID Connect کی دریافت:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. path appending کے ساتھ OpenID Connect کی دریافت:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

بغیر path والے issuer کے لیے، مثلاً IdP، کلائنٹ پہلے
`/.well-known/oauth-authorization-server` اور پھر
`/.well-known/openid-configuration` روٹ پر آزماتا ہے۔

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

فکسچر تینوں URLs میں سے کسی پر بھی ٹیننٹ 1 کا میٹاڈیٹا فراہم کر سکتا ہے۔ یہ
host root پر ایک فریبی میٹاڈیٹا بھی فراہم کرتا ہے، جس میں issuer `https://auth.example.com`
نامزد ہے اور ایک `notes:admin` scope پیش کیا جاتا ہے۔ کلائنٹ پہلے `200`پر رک جاتا ہے، کبھی
root URL کی درخواست نہیں کرتا، اور ایسی کسی دستاویز سے انکار کرتا ہے جس کا `issuer` بالکل
اس issuer سے میل نہ کھاتا ہو جسے اس نے تلاش کیا تھا۔ specification کہتی ہے کہ اگر issuers مختلف ہوں تو،
"کلائنٹ **ہرگز** میٹاڈیٹا استعمال نہ کرے"۔ MCP Python SDK بھی یہی
فہرست بناتا ہے، اور ایک ٹیسٹ دونوں کا موازنہ کرتا ہے۔ دیکھیں
[ٹرانسکرپٹ 05](transcripts/05-pathful-issuer-discovery.md)، جہاں پہلے دو
URLs سے جواب ملتا ہے `404`.

## ریفریش ٹوکن پر بھروسا نہ کریں

یہ [ریفریش ٹوکن کے قواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) کلائنٹس کو اجازت دیتے ہیں، وعدہ نہیں۔ کلائنٹ "**کر سکتا ہے** شامل
`offline_access` کو `scope` پیرامیٹر میں" جب اجازت سرور
اسے `scopes_supported`میں درج کرتا ہو، اور اسے "**ہرگز نہیں** یہ فرض کرنا چاہیے کہ ریفریش ٹوکن
جاری ہوں گے؛ AS کے پاس صوابدید برقرار رہتی ہے"۔ MCP سرورز "**کو نہیں**" درج کرنا چاہیے
`offline_access` اپنے protected resource metadata میں۔

ٹیننٹ 1 درج کرتا ہے `offline_access` اور `refresh_token` grant، لیکن اس
منظرنامے میں یہ ٹوکن جاری کرنے سے انکار کرتا ہے۔ یہ `notes:read` منظور کرتا ہے اور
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

کلائنٹ اضافی scopes کے ساتھ دوبارہ کوشش نہیں کرتا، اور نہ ہی ایسا ریفریش
درخواست بھیجتا ہے جس کے لیے اس کے پاس کوئی ٹوکن نہ ہو۔ جب access token کی میعاد ختم ہو جاتی ہے، تو یہ دوبارہ اجازت لیتا ہے
بالکل انہی scopes کے ساتھ جن کی اس نے پہلی بار درخواست کی تھی۔ دیکھیں
[ٹرانسکرپٹ 06](transcripts/06-refresh-token-declined.md).

پوری لیب میں دو متعلقہ اصول لاگو ہوتے ہیں:

- ریفریش کبھی scope کو وسیع نہیں کرتا۔ ایسا ریفریش درخواست نامنظور ہو جاتا ہے جو
  اصل اجازت سے زیادہ مانگتی ہو۔ `invalid_scope`
  ([RFC 6749 سیکشن 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ریفریش ٹوکن کسی دوسرے resource پر منتقل نہیں ہو سکتا، اور گھمایا گیا ہر ریفریش ٹوکن صرف ایک بار کام کرتا ہے۔ مزید scope کا مطلب ہمیشہ صارف سے دوبارہ پوچھنا ہے۔
  مزید scope کا مطلب ہمیشہ صارف سے دوبارہ پوچھنا ہے۔
- EMA کے access tokens کے ساتھ ریفریش ٹوکن نہیں ہوتا۔ اجازت سرور
  ID-JAG کے لیے "Refresh Token واپس نہیں کرنا چاہیے"، اور access token کی میعاد ختم ہونے پر کلائنٹ کو نیا
  ID-JAG ملتا ہے
  ([ID-JAG سیکشن 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## تین مختلف issuers کی جانچ کریں

"Issuer" کا ذکر تین الگ جانچوں میں آتا ہے، اور ہر جانچ ایک مختلف
حملے کو روکتی ہے:

| جانچ | موازنہ | کس کے ساتھ | قاعدہ | عدم مطابقت پر کارروائی |
| --- | --- | --- | --- | --- |
| میٹاڈیٹا issuer | `issuer` میٹاڈیٹا دستاویز میں | وہ issuer جس سے آپ نے URL بنایا | [RFC 8414 سیکشن 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | میٹاڈیٹا استعمال نہ کریں |
| اجازت کے جواب کا issuer | `iss` آپ کی ایپ کو واپس بھیجے گئے redirect پر | وہ issuer جس کی طرف آپ نے صارف کو بھیجا | [RFC 9207 سیکشن 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | کوڈ redeem نہ کریں اور خرابی نہ دکھائیں |
| access token issuer | `iss` ٹوکن میں claim | MCP سرور کا اپنا اجازت سرور | [RFC 9068 سیکشن 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

دوسری جانچ mix-up حملہ روکتی ہے، جس میں ایک بدنیت اجازت سرور
آپ کی ایپ کو دھوکے سے کسی دوسرے سرور کا کوڈ اسی کے پاس بھیجنے پر آمادہ کرتا ہے۔ MCP کلائنٹس کو "**لازماً**
RFC9207 سیکشن 2.4 میں دی گئی توثیق کا اطلاق کرنا چاہیے، اس سے پہلے کہ
اجازت کوڈ کسی بھی token endpoint کو بھیجا جائے"، اور وہ سادہ string
موازنے سے موازنہ کرتے ہیں، case folding یا آخری slash کی normalization کے بغیر
([اجازت کے جواب کی توثیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` جواب میں | کلائنٹ کی کارروائی |
| --- | --- | --- |
| `true` | موجود | ریکارڈ شدہ issuer سے موازنہ کریں |
| `true` | غائب | جواب مسترد کریں |
| `false` یا غائب | موجود | ریکارڈ شدہ issuer سے موازنہ کریں |
| `false` یا غائب | غائب | آگے بڑھیں |

لیب کے ٹیسٹ اس جدول کی ہر قطار MCP Python SDK کے
`validate_authorization_response_iss`کے خلاف چلاتے ہیں، اور یہ جانچتے ہیں کہ عدم مطابقت پر
کسی بھی ٹوکن درخواست سے پہلے کلائنٹ رک جائے۔ اس میں TypeScript نمونہ
[MCP سیکیورٹی](../../02-Security/samples/cimd-dcr-auth/README.md) میں بھی یہی
جانچیں موجود ہیں
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"issuer کی عدم مطابقت پر token exchange سے پہلے رکنا لازم ہے"۔

> [!WARNING]
> ٹوکن کا subject یہ نہیں بتاتا کہ اسے کس نے جاری کیا۔ ID-JAG اور access
> token دونوں کا تعلق `00u-alice`سے ہے۔ ہمیشہ `iss`, `aud`اور `typ`
> کو جانچیں، اور صرف ان issuers پر بھروسا کریں جنہیں آپ نے ترتیب دیا ہے۔

## ہر اجازت سرور کے لیے صرف ایک بار رجسٹر کریں

ہر اختیار کو سپورٹ کرنے والے کلائنٹس کو "**چاہیے**" کہ اس ترتیب میں رجسٹر کریں
([کلائنٹ کی رجسٹریشن](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. اس اجازت سرور کے لیے پہلے سے رجسٹر شدہ کلائنٹ کی معلومات۔
2. Client ID Metadata Document (CIMD)، جب اجازت سرور
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)مقرر کرتا ہو؛ یہ متروک ہے اور
   پسماندہ مطابقت کے لیے برقرار رکھی گئی ہے۔
4. صارف سے پوچھیں۔

اسناد اسی اجازت سرور سے وابستہ ہوتی ہیں جس نے انہیں جاری کیا ہو۔ کلائنٹس کو
"**لازماً** ان اسناد کو مخصوص اجازت سرور سے وابستہ کرنا چاہیے
جس نے انہیں جاری کیا ہو، اور اس کی شناخت کو کلید بنانا چاہیے، اور `issuer` اجازت سرور کے identifier سے، اور
"**ہرگز نہیں** کسی دوسرے اجازت سرور کی کلائنٹ اسناد دوبارہ استعمال کرنی چاہئیں"
(اسی صفحے پر، Authorization Server Binding).

میں [ٹرانسکرپٹ 07](transcripts/07-client-registration.md)، نوٹس سرور
ٹیننٹ 1 سے ٹیننٹ 2 پر منتقل ہوتا ہے۔ تین ڈیسک ٹاپ کلائنٹس کے پاس `notes-desktop`,
ٹیننٹ 1 کی جاری کردہ اسناد ہیں، اس لیے کوئی بھی انہیں ٹیننٹ 2 کو نہیں بھیجتا:

- CIMD کلائنٹ اپنا HTTPS client ID استعمال کرتا ہے، جو ہر ایسے اجازت
  سرور پر کام کرتا ہے جو CIMD سپورٹ کرتا ہو۔ یہ کبھی رجسٹریشن اینڈپوائنٹ کو کال نہیں کرتا۔
- ایک DCR کلائنٹ جو `application_type` چھوڑ دیتا ہے، مسترد ہو جاتا ہے، کیونکہ OIDC
  اسے `web` سمجھتا ہے، اور ایک `web` ایپ loopback redirect URI استعمال نہیں کر سکتی۔ DCR
  کلائنٹس کو "**لازماً** مناسب `application_type`".
- متعین کرنا چاہیے۔ جو DCR کلائنٹ `application_type: "native"` بھیجتا ہے، وہ کامیاب ہوتا ہے اور
  نئی client ID کو ٹیننٹ 2 کے issuer کے تحت محفوظ کرتا ہے۔

DCR سروس شناخت بھی تخلیق نہیں کر سکتا۔ اس
لیب میں اجازت سرور صرف عوامی کلائنٹس کو `authorization_code` اور
`refresh_token` grants کے ساتھ رجسٹر کرتا ہے، اور CIMD دستاویز خود کو
`client_credentials`.

## اس طرح درخواست کا میٹاڈیٹا بھیجیں جس کی سرور جانچ کر سکے

ٹرانسکرپٹس میں ہر MCP درخواست کے ساتھ `Mcp-Method` اور `Mcp-Name`
JSON-RPC body کے ساتھ headers بھی ہوتے ہیں
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
فکسچر MCP سرور ٹوکن کی جانچ کرتا ہے، پھر ایسی درخواست مسترد کرتا ہے جس کے headers
اس کی body سے متفق نہ ہوں۔ یہ HTTP `400` اور JSON-RPC خرابی واپس کرتا ہے، `-32020`کسی بھی
ٹول کو چلانے سے پہلے۔
کلائنٹ ہر `_meta` درخواست میں اپنا protocol version اور client info بھی بھیجتا ہے
، کیونکہ کوئی session انہیں یاد نہیں رکھتا۔

## لیب چلائیں

تنصیب کے لیے [Python حل](solution/python/README.md) کی ہدایات پر عمل کریں، پھر
سے ڈیمو چلائیں `solution/python`:

```powershell
python -W error demo.py
```

ڈیمو آٹھ منظرنامے چلاتا ہے اور ایک JSON رپورٹ دکھاتا ہے۔ جمع شدہ HTTP
ٹرانسکرپٹس میں وہی درخواستیں wire پر دکھائی گئی ہیں:

| ٹرانسکرپٹ | کس چیز پر نظر رکھیں |
| --- | --- |
| [01 صارف کی طرف سے تفویض](transcripts/01-user-delegation.md) | PKCE، `resource`, `iss` redirect پر، پھر `notes:read notes:write` |
| [02 کلائنٹ کریڈینشلز](transcripts/02-client-credentials.md) | Client assertion، `sub` کے برابر ہے `client_id`, `403 user_delegation_required` |
| [03 ادارے کے زیرِ انتظام اجازت](transcripts/03-enterprise-managed-authorization.md) | Token exchange `audience`، JWT bearer grant، MCP سرور نے ID-JAG مسترد کیا |
| [04 ایکسٹینشن مشتہر نہیں](transcripts/04-extension-not-advertised.md) | IdP کو کوئی درخواست نہیں، authorization code flow پر واپسی |
| [05 پاتھ والے issuer کی دریافت](transcripts/05-pathful-issuer-discovery.md) | دو `404` جوابات، پھر تیسرے URL پر میٹاڈیٹا |
| [06 ریفریش ٹوکن مسترد](transcripts/06-refresh-token-declined.md) | `offline_access` درخواست کی گئی، `notes:read` منظور کی گئی، دوبارہ اجازت |
| [07 کلائنٹ رجسٹریشن](transcripts/07-client-registration.md) | CIMD، ایک مسترد شدہ DCR درخواست، پھر `application_type` `native` |

### متوقع نتیجہ

رپورٹ کو یہاں مختصر کیا گیا ہے: کچھ کلیدیں حذف ہیں، اور دکھائی گئی ہر قدر
بالکل ڈیمو سے مطابقت رکھتی ہے۔ ایک ٹیسٹ اس بلاک کو `demo.py`.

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

## رویے کی تصدیق کریں

سے `solution/python`، چلائیں:

```powershell
python -W error -m pytest -q
```

33 ٹیسٹ کامیاب ہونے کی توقع ہے۔ ہر ٹیسٹ کا اختتام آڈٹ سے ہوتا ہے، جو درخواست
لاگ پڑھتا ہے، جاری یا قبول کیے گئے ہر ٹوکن کی تصدیق کرتا ہے، اور اسے ان
حدود کے مطابق جانچتا ہے جو کنفیگریشن سے لی گئی ہیں: ہر MCP سرور کے متعین کردہ اسکوپس، ہر
سروس کی اجازت، اور ہر گروپ کی IdP پالیسی۔ ریفریش کو بھی اس گرانٹ کے مقابل جانچا جاتا ہے
جس سے وہ آیا تھا۔ اس لیے کوئی ٹیسٹ اس وقت کامیاب نہیں ہو سکتا جب کوئی فلو خاموشی سے
رسائی بڑھا دے، اور ایک میٹا ٹیسٹ ثابت کرتا ہے کہ آڈٹ ہر قسم کی توسیع پکڑ لیتا ہے۔

| معیار | ٹیسٹ |
| --- | --- |
| ID-JAG تبادلے کے خاکے میں جاری کنندگان اور سامعین حقیقی ٹوکنز سے مطابقت رکھتے ہیں | `test_c1_id_jag_exchange_issuers_and_audiences` |
| کلائنٹ کریڈنشلز کے معاہدے کے خاکے میں جاری کنندگان اور سامعین حقیقی ٹوکنز سے مطابقت رکھتے ہیں | `test_c1_client_credentials_contract_issuers_and_audiences` |
| سروس کی شناخت بمقابلہ صارف کی تفویض کا جدول فکسچرز سے مطابقت رکھتا ہے | `test_c2_service_identity_versus_user_delegation_table` |
| صرف مقامی میٹاڈیٹا، ساکٹس غیر فعال | `test_c3_all_metadata_comes_from_local_fixtures` |
| پاتھ والے جاری کنندہ کی دریافت: پہلے داخل کرنا، پھر شامل کرنا، SEP-2351 کی ترتیب کے مطابق | `test_c4_pathful_issuer_insertion_then_appending_order` |
| اختیار کاری سرور ریفریش ٹوکن مسترد کرتا ہے، اور کلائنٹ انہی اسکوپس کے ساتھ دوبارہ اجازت لیتا ہے | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE کے ساتھ صارف کی تفویض اور `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| تین الگ الگ سامعین، اور MCP سرور کبھی بھی ID-JAG قبول نہیں کرتا | `test_c1_id_jag_exchange_issuers_and_audiences` |
| غلط سامعین والا ٹوکن مسترد کیا جاتا ہے | `test_wrong_audience_token_rejected` |
| EMA مشتہر نہ ہونے کی صورت میں متبادل طریقۂ کار | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| کلائنٹ کریڈنشلز معاونت یافتہ نہیں | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ٹوکن کی درخواست سے پہلے عدم مطابقت مسترد کی جاتی ہے | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| جاری کنندہ کی تین جانچیں الگ الگ ہیں | `test_three_issuer_checks_are_distinct` |
| ریفریش کبھی اسکوپ کو وسیع نہیں کرتا | `test_refresh_never_broadens_scope` |
| EMA ریفریش ٹوکن کے بجائے نئے ID-JAG سے تجدید کرتا ہے | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| اختیار کاری سرور خراب ID-JAG مسترد کرتا ہے: غلط `aud`, `resource`, `client_id`, `typ`، یا دستخطی کلید، میعاد ختم، سبجیکٹ نہیں، یا ID-JAG سے وسیع اسکوپ | `test_as_rejects_id_jag_claim_violations` |
| IdP ٹوکن کے تبادلے کے دوران گروپ پالیسی اور سامعین کے قواعد نافذ کرتا ہے | `test_idp_enforces_policy_on_token_exchange` |
| کلائنٹ کریڈنشلز ہر سروس کی اجازت کے اندر رہتے ہیں | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| دونوں ٹوکن اینڈپوائنٹس متعدد کلائنٹ تصدیقی طریقوں کو HTTP 400 کے ساتھ مسترد کرتے ہیں `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` اور `Mcp-Name` کا باڈی سے مطابقت رکھنا ضروری ہے | `test_mcp_request_headers_must_match_body` |
| جاری کنندہ کے لحاظ سے ترتیب شدہ کریڈنشلز | `test_credentials_keyed_by_issuer_after_server_moves` |
| رجسٹریشن کی ترتیب، CIMD، اور DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK فراہم کنندگان فکسچرز کے ساتھ کام کرتے ہیں | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| آڈٹ توسیع پکڑ لیتا ہے | `test_audit_detects_each_kind_of_broadening` |
| ٹرانسکرپٹس اور یہ README فکسچرز سے مطابقت رکھتے ہیں | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

یہ [TypeScript پورٹ](solution/typescript/README.md) ٹیسٹ اسی
آڈٹ کے ساتھ چلاتا ہے۔ `solution/typescript`سے، چلائیں `npm ci`, `npm run build`، اور
`npm test`۔ ان میں تینوں سامعین، غلط سامعین کی تردید،
متبادل طریقۂ کار اور اس کی صاف ناکامی، RFC 9207 کی `iss` عدم مطابقت، مسترد شدہ
ریفریش ٹوکن، پاتھ والی دریافت، اور جاری کنندہ کے لحاظ سے ترتیب شدہ کریڈنشلز شامل ہیں۔

## حقیقی ٹیننٹ کے ساتھ آزمائیں

اس لیب کو کسی حقیقی شناخت فراہم کنندہ کے ساتھ دہرانے کے لیے، پہلے اس کا شائع شدہ
میٹاڈیٹا دیکھیں۔ تلاش کریں `authorization_grant_profiles_supported` MCP پر
اختیار کاری سرور پر اور `identity_chaining_requested_token_types_supported`
IdP پر۔ اگر ان میں سے کوئی غائب ہو تو فراہم کنندہ EMA کی معاونت نہیں کرتا، اور آپ کے
کلائنٹ کو ٹرانسکرپٹ 04 کے مطابق متبادل طریقۂ کار اختیار کرنا چاہیے۔ پھر ڈی کوڈ کیے گئے ٹوکنز کا
جدول میں موجود معلومات سے موازنہ کریں [لیب کا ہر ٹوکن](#every-token-in-the-lab).

> [!NOTE]
> یہ لیب Microsoft Entra ID، Okta، یا کسی دوسرے
> میزبان IdP کے ساتھ نہیں چلائی گئی۔ آیا کوئی مخصوص فراہم کنندہ ID-JAG جاری کرتا ہے، اور کن کلیمز کے ساتھ، یہ
> **غیر مصدقہ** ہے۔ [Entra ID کا سبق](../mcp-security-entra/README.md)
> حقیقی ٹیننٹ کے ساتھ کام کرنے والی صارف تفویض کی ترتیب دکھاتا ہے۔

## اس لیب میں کس چیز کی تصدیق نہیں ہوتی

یہ ان چیزوں سے باہر ہیں جنہیں ٹیسٹوں میں چلایا گیا، اور ہر ایک کو **غیر مصدقہ**:

- حقیقی شناخت فراہم کنندگان کا رویہ، بشمول Microsoft Entra ID اور Okta۔
- حقیقی نیٹ ورکنگ اور TLS۔ تمام درخواستیں عمل کے اندر فنکشن کالز ہیں۔
- Python لیب کے کچھ حصے جنہیں TypeScript پورٹ میں دہرایا نہیں گیا، مثلاً
  SDK فراہم کنندہ کے ٹیسٹ اور CIMD اور DCR رجسٹریشن۔ README میں ان کی فہرست ہے۔
- اس README کی Markdown لنٹنگ اور Mermaid رینڈرنگ۔
- MCP سرور کی مکمل مطابقت۔ فکسچر سرور صرف `tools/call` جواب دیتا ہے۔
  اس کا capabilities آبجیکٹ وہی ہے جو ایک `server/discover` نتیجے میں آتا،
  لیکن یہ `server/discover` طریقہ فراہم نہیں کرتا۔
- SAML assertions یا ٹوکن کے تبادلے کے سبجیکٹ کے طور پر IdP ریفریش ٹوکنز۔
- پروڈکشن کلیدوں کا انتظام۔ فکسچرز آغاز کے وقت عارضی کلیدیں بناتے ہیں۔

## اس کا دیگر اسباق سے تعلق

- [MCP سیکیورٹی](../../02-Security/README.md) MCP کے لیے OAuth متعارف کراتا ہے اور اس میں
  TypeScript CIMD اور DCR کا نمونہ ہے۔
- [Entra ID](../mcp-security-entra/README.md) صارف کی تفویض کے لیے عمومی Entra رسائی
  ٹوکن جاری کرتا ہے۔ یہ ID-JAG تبادلہ نہیں دکھاتا۔
- [OAuth 2.0 ڈیمو](../mcp-oauth2-demo/README.md) Spring اختیار کاری
  سرور چلاتا ہے، جس میں `client_credentials`شامل ہے۔ یہ کلائنٹ کریڈنشلز
  ایکسٹینشن کے معاہدے، مثلاً کلائنٹ assertion سامعین، سے پہلے کا ہے۔

## ماخذ کی اصل

2026-12-03 کو ذیل کے شائع شدہ صفحات کے مطابق جانچا گیا۔ دونوں اختیار کاری
ایکسٹینشنز کو **مستحکم** کے طور پر
[ایکسٹینشنز کے جائزے](https://modelcontextprotocol.io/extensions/overview).

### میں درج کیا گیا ہے۔

| موضوع | ماخذ | حیثیت |
| --- | --- | --- |
| EMA: ٹوکن کا تبادلہ `audience` اور `resource` (لازمی)، رسائی ٹوکن کا سامعین (لازمی)، دریافت بذریعہ `authorization_grant_profiles_supported` | [EMA کا جائزہ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA specification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) سیکشن 4، 5.1، 6 | SEP-990، مستحکم |
| ID-JAG کی ساخت، `typ` `oauth-id-jag+jwt`، کوئی ریفریش ٹوکن نہیں (نہیں ہونا چاہیے)، IdP میٹاڈیٹا | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) سیکشن 4.4.1، 4.4.3، 7 | IETF انٹرنیٹ ڈرافٹ |
| کلائنٹ کریڈنشلز: assertion `iss`, `sub`، اور `aud` (صرف جاری کنندہ)، کلائنٹ کی صلاحیت بذریعہ `_meta`، سرور کا اختیاری اعلان | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046، مستحکم |
| ایکسٹینشنز اختیاری ہیں؛ معاونت نہ ہونے پر متبادل طریقۂ کار اختیار کریں یا مسترد کریں | [ایکسٹینشنز کا جائزہ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | موجودہ |
| پاتھ والے جاری کنندہ کی دریافت کی ترتیب (لازمی)، میٹاڈیٹا میں عین جاری کنندہ (لازمی) | [اختیار کاری سرور کی دریافت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351، 2026-07-28 |
| `offline_access` (ہو سکتا ہے)، ریفریش ٹوکن فرض نہیں کیا جاتا (ہرگز نہیں ہونا چاہیے)، ریسورس میٹاڈیٹا میں نہیں (نہیں ہونا چاہیے) | [ریفریش ٹوکنز](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207، 2026-07-28 |
| اسٹیپ اَپ میں اسکوپس کا مجموعہ طلب کیا جاتا ہے | [اسٹیپ اَپ اختیار کاری کا فلو](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350، 2026-07-28 |
| اختیار کاری کے جواب کی `iss` توثیق (لازمی)، کوئی نارملائزیشن نہیں (ہرگز نہیں ہونا چاہیے) | [اختیار کاری کے جواب کی توثیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| رجسٹریشن کی ترتیب (چاہیے), `application_type` (لازمی)، جاری کنندہ کے لحاظ سے ترتیب شدہ کریڈنشلز (لازمی) | [کلائنٹ رجسٹریشن](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28؛ DCR فرسودہ |
| ریفریش اسکوپ کو وسیع نہیں کر سکتا | [RFC 6749 سیکشن 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| میٹاڈیٹا کے URLs اور جاری کنندہ کا میل کھانا | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) سیکشن 3.1 اور 3.3 | RFC |
| رسائی ٹوکن `typ` `at+jwt` اور `iss` اور `aud` جانچیں | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) سیکشن 4 | RFC |
| ٹوکن کا تبادلہ، JWT bearer گرانٹ اور کلائنٹ assertions، PKCE، ریسورس اشارے، محفوظ ریسورس میٹاڈیٹا | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### لیب کا طریقۂ کار، specification نہیں

- یہ `user_delegation_required` خرابی اور یہ قاعدہ کہ سروس ٹوکنز صارف کے ٹولز کو کال نہیں کر سکتے،
  اس لیب کی سرور پالیسی ہیں۔
- IdP کی گروپ پالیسی، فی سروس اسکوپ کی اجازتیں، اور
  اختیار کاری سرور کا `offline_access` کو حذف کرنے کا فیصلہ، فکسچر کی ترتیبات ہیں۔
- ریفریش ٹوکن مسترد ہونے کے بعد انہی اسکوپس کے ساتھ دوبارہ اجازت لینا ایک محفوظ
  طریقۂ کار ہے جو اوپر دیے گئے MUST NOT سے اخذ کیا گیا ہے۔ specification یہ
  متعین نہیں کرتی کہ کلائنٹ اس کے بعد کیا کرے۔
- ایسے کلائنٹ ID کو مسترد کرنا جو صارف کے سبجیکٹ سے میل کھاتا ہو، دوبارہ چلائے گئے
  assertions مسترد کرنا، اور assertion کی مدت کو 300 سیکنڈ تک محدود رکھنا سختی کے
  اقدامات ہیں۔
- `X-Fixture-User` براؤزر سیشن کی جگہ استعمال ہوتا ہے۔ حقیقی اختیار کاری سرورز
  کوکیز اور سائن اِن صفحہ استعمال کرتے ہیں۔

واپس جائیں: [اعلیٰ موضوعات](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->