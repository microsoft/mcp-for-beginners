# កាតសម្រាប់ការផ្ទេរ Java

> មេរៀននេះផ្តោតលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ប្រើកាតនេះដើម្បីផ្ទេរ MCP peer របស់ Java ពីកំណែ
2025-11-25 ទៅ 2026-07-28។ វាគ្របដណ្តប់តែភាពស្មើគ្នានៃមុខងារស្នូលប៉ុណ្ណោះ ហើយមិនមានលំហាត់អំពីផ្នែកបន្ថែមទេ។

## ជ្រើសរើសបណ្ណាល័យ

- **SDK ផ្លូវការ.** ប្រើ MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API សម្រាប់ 2026-07-28 ស្ថិតនៅក្នុង `io.modelcontextprotocol.modern.server` (ចំណុច
  ចូល `McpServer`) និង `io.modelcontextprotocol.modern.client` (ចំណុចចូល
  `McpClient`)។ កញ្ចប់ចាស់ `io.modelcontextprotocol.server` និង
  `io.modelcontextprotocol.client` នៅដដែល ហើយនៅតែប្រើ
  កំណែមុនៗ។ អ្នកជ្រើសរើសពិធីការដោយជ្រើសរើសកញ្ចប់។ សូមមើល
  [កំណត់ចំណាំការចេញផ្សាយ 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  និង
  [មគ្គុទ្ទេសក៍ម៉ាស៊ីនមេទំនើប](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** ជ្រើសរើសពិធីការទំនើបដោយច្បាស់លាស់។ បើគ្មានការកំណត់
  ទេ ម៉ាស៊ីនមេ ឬការតភ្ជាប់នឹងនៅតែប្រើពិធីការចាស់៖
  - ម៉ាស៊ីនមេ៖ `spring.ai.mcp.server.protocol=MODERN`។ សូមមើល
    [MCP 2026-07-28 («ទំនើប») ម៉ាស៊ីនមេ](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - ម៉ាស៊ីនភ្ញៀវ៖ កំណត់ `protocol: MODERN` លើរាល់
    `spring.ai.mcp.client.streamable-http.connections.<name>` ចំណុចចូល។ សូមមើល
    [MCP 2026-07-28 («ទំនើប») ការតភ្ជាប់](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** មិនមែនជា MCP SDK ផ្លូវការទេ។ បញ្ជី
  [SDK](https://modelcontextprotocol.io/docs/sdk) រាយឈ្មោះ
  `modelcontextprotocol/java-sdk` សម្រាប់ Java។ គំរូ LangChain4j មិនបង្ហាញពីការអនុលោមតាម
  2026-07-28 ទេ។

## Stateless ចាស់ មិនមែនជា stateless ខែកក្កដាទេ

ម៉ាស៊ីនមេ stateless ចាស់របស់ SDK (`McpStatelessSyncServer` ជាមួយ
`HttpServletStatelessServerTransport`) ប្រើកំណែ 2025-11-25 និងកំណែមុនៗ
។ ការដំណើរការវាដោយគ្មាន sessions មិនធ្វើឱ្យវាក្លាយជាម៉ាស៊ីនមេ 2026-07-28 ទេ។
កំណត់ចំណាំការចេញផ្សាយ 2.2.0 បញ្ជាក់ថា ពិធីការថ្មីស្ថិតនៅក្នុងកញ្ចប់ដាច់ដោយឡែក «ដើម្បី
បែងចែកពិធីការ 'ទំនើប, stateless' នេះពីការអនុវត្ត 'ចាស់, stateless'»។
»។

## អ្វីដែលផ្លាស់ប្តូរ

- មិនមាន `initialize` ការចាប់ដៃគ្នាទេ។ ម៉ាស៊ីនមេទំនើបបដិសេធ `initialize`
  ដោយមានកំហុសកំណែដែលមិនគាំទ្រ។ ម៉ាស៊ីនភ្ញៀវហៅ `server/discover`ឬផ្ញើ
  សំណើដោយផ្ទាល់។
- រាល់សំណើមានកំណែពិធីការ សមត្ថភាពម៉ាស៊ីនភ្ញៀវ និងព័ត៌មាន
  របស់ម៉ាស៊ីនភ្ញៀវនៅក្នុង `_meta`។ បើបាត់ស្រោមសំបុត្រ នឹងទទួល Invalid Params (`-32602`)ហើយកំណែដែល
  មិនគាំទ្រ នឹងទទួល `-32022`.
- មិនមាន `Mcp-Session-Id` បឋមកថាទេ។ ស្ថានភាពស្ថិតក្នុង handles ដែលម៉ាស៊ីនមេចេញឱ្យ
  ហើយភ្ជាប់ជាមួយអ្នកហៅ។
- ម៉ាស៊ីនភ្ញៀវ HTTP ផ្ញើ `Mcp-Method` និង `Mcp-Name`ហើយម៉ាស៊ីនមេពិនិត្យវា
  ធៀបនឹងតួសារ (`-32020` នៅពេលមិនត្រូវគ្នា).
- សំណើដែលផ្តួចផ្តើមដោយម៉ាស៊ីនមេ ត្រូវបានជំនួសដោយសំណើដែលត្រូវធ្វើដំណើរទៅមកច្រើនជុំ៖ ម៉ាស៊ីនមេ
  ត្រឡប់លទ្ធផលមួយជាមួយ `resultType: "input_required"`Roots,
  sampling និង logging ត្រូវបាន
  [លែងគាំទ្រ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  សូមមើល
  [កំណត់ហេតុនៃការផ្លាស់ប្តូរ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## កម្រិត និងផ្នែកបន្ថែម

Java ស្ថិតនៅកម្រិតទី 2 ក្នុង [បញ្ជី SDK](https://modelcontextprotocol.io/docs/sdk).
ទំព័រ [កម្រិតរបស់ SDK](https://modelcontextprotocol.io/community/sdk-tiers) បញ្ជាក់ថា
SDK កម្រិតទី 2 «ត្រូវបានថែទាំយ៉ាងសកម្ម និងកំពុងឆ្ពោះទៅរកការគាំទ្រលក្ខណៈបច្ចេកទេសពេញលេញ»។
កម្រិតណាមួយក៏មិនធានាការគាំទ្រផ្នែកបន្ថែមដែរ៖ ទំព័រដដែលបញ្ជាក់ថា ផ្នែកបន្ថែមពិធីការ ដូចជា Tasks «មិនត្រូវបានទាមទារសម្រាប់កម្រិតណាមួយទេ»។ Java SDK
2.2.0 រាយ Tasks នៅក្រោម «មិនទាន់គាំទ្រ» សម្រាប់
ម៉ាស៊ីនមេ
[ម៉ាស៊ីនមេ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ហើយរាយ «ផ្នែកបន្ថែម រួមទាំង Tasks» សម្រាប់
[ម៉ាស៊ីនភ្ញៀវ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
កុំអះអាងថា Java គាំទ្រផ្នែកបន្ថែម ដោយផ្អែកលើកាតនេះ។

## ដំណើរការការត្រួតពិនិត្យភាពស្មើគ្នា

ការបម្លែងមេរៀនស្នូល stateless ទៅជា Java
[មេរៀនស្នូល stateless](../../17-stateless-core/solution/java/README.md) ដំណើរការ
តេស្តដែលមិនអាស្រ័យលើភាសាដូចគ្នានឹងដំណោះស្រាយ Python, TypeScript និង C# ។
ប្រើ Temurin JDK 25.0.5.1+2, Maven 3.9.x និង Python 3.13.17។ ចាប់ផ្តើមពី
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

រំពឹងថានឹងឃើញ៖

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **តេស្តពិធីការ:** `Ran 5 tests` និង `OK`.
- **តេស្ត Transcript:** `Ran 1 test` និង `OK`។ តេស្តនេះចាក់ឡើងវិញនូវជំហានទាំងប្រាំបួន
  នៃ transcript wire ដែលចែករំលែករួមគ្នា។

ការត្រួតពិនិត្យទាំងនេះគ្របដណ្តប់លើការរកឃើញ ស្រោមសំបុត្រក្នុងមួយសំណើ និងកំហុសកំណែ
ការណែនាំអំពីឃ្លាំងសម្ងាត់ដោយប្រើលំដាប់ឧបករណ៍ថេរ និង handle ដែលភ្ជាប់ទៅនឹងអ្នកហៅនៅទូទាំង
replicas ពីរ។ វាមិនគ្របដណ្តប់លើសំណើដែលត្រូវធ្វើដំណើរទៅមកច្រើនជុំ
`subscriptions/listen`ធនធាន ឬផ្នែកបន្ថែមណាមួយទេ។

## ដំណើរការលំហាត់ជាមួយ peer ចាស់

លំហាត់ [peer ចាស់របស់ Java](../solution/java/README.md) ភ្ជាប់ម៉ាស៊ីនភ្ញៀវទំនើប និងចាស់របស់ SDK 2.2.0 ទៅនឹង peer Python ដែលបានរក្សាទុកដដែល ដូចដំណោះស្រាយ Python
ហើយពិនិត្យ wire។ ប្រើ JDK និង Maven ដូចគ្នា ព្រមទាំង Python 3.10 ឬ
កំណែថ្មីជាងនេះ ជា
។ `python`ចាប់ផ្តើមពី
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

រំពឹងថានឹងឃើញ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`។ តេស្តទាំងនេះ
បានសង្កេតឃើញចំណុចខាងក្រោមអំពី SDK 2.2.0៖

- **មិនមានការត្រឡប់ទៅប្រើជម្រើសបម្រុងដោយស្វ័យប្រវត្តិទេ.** ម៉ាស៊ីនភ្ញៀវទំនើបមិនដែលផ្ញើ
  `initialize`ទេ ហើយម៉ាស៊ីនភ្ញៀវចាស់តែងតែផ្ញើវា។ ការជ្រើសរើសកញ្ចប់ គឺជា
  ការជ្រើសរើសជំនាន់ ដូច្នេះដំណោះស្រាយត្រឡប់ទៅប្រើជម្រើសចាស់ លុះត្រាតែអ្នកជ្រើសរើសបើកវាដោយខ្លួនឯង។
- **ម៉ាស៊ីនភ្ញៀវទំនើបមិនសាកស្ទង់ដោយខ្លួនឯងទេ.** ហៅ `discover()` ជាមុនសិន។
  បើគ្មានវាទេ ការ `tools/call` ទៅ peer 2025-11-25 នឹងជោគជ័យដោយគ្មានកំហុស
  ព្រោះម៉ាស៊ីនភ្ញៀវចាត់ទុកថា `resultType` ដែលអវត្តមាន គឺពេញលេញ។ មានតែ trace
  ប៉ុណ្ណោះដែលអាចចាប់វាបាន។
- **ម៉ាស៊ីនភ្ញៀវទំនើបមិនផ្ទៀងផ្ទាត់ `structuredContent`** ធៀបនឹង
  `outputSchema`ទេ។ ដំណោះស្រាយផ្ទៀងផ្ទាត់ដោយប្រើ
  `JsonSchemaValidator`របស់ SDK។ ម៉ាស៊ីនភ្ញៀវចាស់ផ្ទៀងផ្ទាត់តែនៅពេលអ្នកហៅ
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 និង 403 ត្រូវបានទទួលជា `McpHttpStatusException`** ជាមួយស្ថានភាព
  បឋមកថា និងតួសារ ដូច្នេះ `WWW-Authenticate` បញ្ហាប្រឈមនៅតែរក្សាទុក។
  ដំណោះស្រាយមិនដែលផ្ញើ `initialize` បន្ទាប់ពីនោះទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->