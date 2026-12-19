# ស្នូលគ្មានស្ថានភាពជាមួយ Java

> មេរៀននេះផ្តោតលើ [សេចក្តីបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ស្វែងយល់អំពីការរកឃើញ, metadata តាមសំណើ, handles ជាក់លាក់ និងការអនុញ្ញាត
ឆ្លងកាត់ replica ដោយប្រើ MCP Java SDK ផ្លូវការ។ សូមអាន
[មេរៀន និងការព្រមានអំពីអត្តសញ្ញាណដែលប្រើតែក្នុង local](../../README.md) មុនពេលដំណើរការ HTTP
mode។

ការប៉ូតនេះប្រើតែ API ទំនើបរបស់ SDK ប៉ុណ្ណោះ `io.modelcontextprotocol.modern`។ វា
មិនប្រើ `io.modelcontextprotocol.server` ចាស់ ឬ
`io.modelcontextprotocol.client` packages និង Spring ទេ។ វាដំណើរការដូចគ្នានឹងដំណោះស្រាយ Python,
TypeScript និង C# ហើយឆ្លងកាត់ការធ្វើតេស្តដូចគ្នាដែលមិនពឹងផ្អែកលើភាសា។

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x និង Python 3.13.17 សម្រាប់
កម្មវិធីរត់សាកល្បង standard-library។ នៅក្នុងថតនេះ៖

```powershell
mvn -B -ntp clean verify
```

វាអាចចងក្រងបានជាមួយ `--release 25`ដំណើរការតេស្ត JUnit ចំនួនបី និងបង្កើត jar ដែលអាចដំណើរការបានចំនួនពីរ៖
jar ដែលអាចដំណើរការបាន៖ `target\server.jar` និង `target\client.jar`។ ការចងក្រងចាត់ទុក
ការព្រមានជាកំហុស។

កំណែដែលបានកំណត់គឺ៖

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` បូកនឹង Jackson 3 JSON
  mapper).
- `tomcat-embed-core` 11.0.29 ដែលជា servlet container ដែលដំណើរការ
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20 ដែលកត់ត្រាទៅ stderr ដើម្បីឱ្យ STDIO នៅស្អាត។
- JUnit 6.1.3។

SDK ខ្លួនវានាំយក `reactor-core` 3.9.0-RC1 ដែលជាកំណែដែល
`mcp-core` 2.2.0 ប្រកាស។ គំរូនេះមិនប្តូរជំនួសវាទេ។

ឯកសារប្រភពស្ថិតនៅក្នុង `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` មាន tools ចំនួនពីរ និងឃ្លាំងកន្ត្រកដែលប្រើរួមគ្នា៖
  handles ដែលម៉ាស៊ីនបម្រើចេញឱ្យ និងចងភ្ជាប់នឹងអ្នកហៅ, ការផុតកំណត់ 300 វិនាទី និង
  កំណត់ចំនួនកន្ត្រកអតិបរមា 100។
- `StatelessServer.java` ដំណើរការ SDK មួយ `McpServer` នៅលើ STDIO ឬជាមួយ `--http`
  ដំណើរការ Tomcat replica ចំនួនពីរនៅពីក្រោយ gateway។
- `LocalBoundary.java` ជា servlet filter ដែលពិនិត្យ Origin, Host និង
  ថូខិនសម្រាប់ការបង្រៀន។ វាបញ្ជូនអ្នកហៅទៅកាន់ SDK តាមរយៈ transport
  context។
- `Gateway.java` ជា gateway HTTP ដែលចែកចាយតាមលំដាប់ជុំ ហើយបន្ថែម `X-Replica` header
  ទៅក្នុងចម្លើយនីមួយៗ។
- `StatelessClient.java` ជា SDK client៖ ការរកឃើញ, ការសាកល្បងកំណែដែលមិនគាំទ្រ
  ព័ត៌មានជំនួយឃ្លាំងសម្ងាត់ និង handle ដែលបន្តដំណើរការនៅលើ replica ផ្សេងទៀត។

## ដំណើរការ

```powershell
java -jar target\client.jar
```

client ចាប់ផ្តើម `target\server.jar` តាមរយៈ STDIO ហើយបង្ហាញ៖

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

client កំណត់ revision និងធ្វើការរកឃើញពិតប្រាកដ ដោយគ្មាន
ការបម្រុងទុកទៅប្រើ legacy។

សម្រាប់ HTTP សូមទុកម៉ាស៊ីនបម្រើនេះឱ្យដំណើរការ៖

```powershell
java -jar target\server.jar --http
```

វាបង្ហាញ `{"url":"http://127.0.0.1:8017/mcp"}`។ ប្រើ `--port 0` ដើម្បីជ្រើសរើស
ច្រកដែលមិនកំពុងប្រើ។ នៅក្នុង terminal ផ្សេងទៀត៖

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

រំពឹងថានឹងឃើញ `Created on A; continued on B` (ឬ `B` បន្ទាប់មក `A`) និង
`Documents: guide`។ បញ្ឈប់ម៉ាស៊ីនបម្រើដោយចុច Ctrl+C។

## ផ្ទៀងផ្ទាត់

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

រំពឹងថា៖

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **តេស្ត Protocol:** តេស្តប្រាំឆ្លងកាត់។
- **តេស្ត Transcript:** តេស្តមួយឆ្លងកាត់ ដែលចាក់ឡើងវិញនូវជំហានទាំងប្រាំបួននៃ
  wire transcript ដែលប្រើរួមគ្នា។
- **Inspector:** tools ចំនួនពីរដែលបានរាយតាមលំដាប់៖ `create_basket` បន្ទាប់មក
  `add_document`.

តេស្តចាប់ផ្តើម និងបញ្ឈប់ម៉ាស៊ីនបម្រើរបស់ខ្លួនឯង។ ប្រភពដើម API និងដែនកំណត់ភស្តុតាង
មាននៅក្នុង [មេរៀន](../../README.md#inspector-and-source-provenance).

## អ្វីដែល Java SDK ធ្វើ និងមិនធ្វើនៅទីនេះ

SDK គ្រប់គ្រងស្នូល protocol។ គំរូនេះពឹងផ្អែកលើវាសម្រាប់៖

- `server/discover` និង envelope តាមសំណើ។ សំណើដែលគ្មាន `_meta` នឹងទទួលបាន Invalid Params
  `_meta` ។ កំណែដែលមិនគាំទ្រនឹងទទួលបាន (`-32602`)ដោយរាយកំណែដែលគាំទ្រនៅក្នុង
  `-32022`។ `data.supported`.
- ព័ត៌មានជំនួយឃ្លាំងសម្ងាត់។ `ToolsFeature.ofSync` កំណត់លំនាំដើម `tools/list` ទៅជា `ttlMs=0` និង
  `cacheScope=private`។ ឃ្លាំងផ្ទុកកូដត្រឡប់ tools តាមលំដាប់ថេរ។
- ការត្រួតពិនិត្យថា `Mcp-Method` និង headers `Mcp-Name` ត្រូវគ្នានឹង body ដោយ
  `-32020` នៅពេលមិនត្រូវគ្នា។
- ការផ្ទៀងផ្ទាត់ arguments របស់ tool និងលទ្ធផលដែលមានរចនាសម្ព័ន្ធ ឱ្យត្រូវនឹង schema បញ្ចូល
  និង schema លទ្ធផលរបស់ tool នីមួយៗ។
- ការត្រួតពិនិត្យ Host header តាមរយៈ `DefaultServerTransportSecurityValidator`.
- តាម HTTP គ្មាន session header ទេ។ សំណើនីមួយៗត្រូវបានដោះស្រាយដោយឡែក ដូច្នេះ
  gateway អាចបញ្ជូនវាទៅ replica ណាមួយក្នុងចំណោមទាំងពីរ។

គំរូបន្ថែមមុខងារខ្លះដោយខ្លួនឯង ហើយផ្នែកខ្លះមិនត្រូវបានអនុវត្តទេ៖

- **ការផ្ទៀងផ្ទាត់ Origin.** មេរៀនទទួលយកតែ `http` Origin សម្រាប់
  `localhost` ឬ `127.0.0.1`ប៉ុណ្ណោះ; Origin ទទេ និង Origin ដែលមិនមែនជា loopback ទទួលបាន 403។
- **អត្តសញ្ញាណអ្នកហៅ.** ការផ្គូផ្គង bearer token ទៅអ្នកហៅជាកូដគំរូ ហើយ
  ទទួលយកតែថូខិនក្នុងស្រុកសម្រាប់ការបង្រៀនពីរដែលបានកត់ត្រាប៉ុណ្ណោះ។ SDK ផ្ដល់
  `contextExtractor` hook ដែលបញ្ជូនអ្នកហៅទៅកាន់ tools។ នៅលើ STDIO មិនមាន
  headers ទេ ដូច្នេះអ្នកហៅគឺ `local-process`.
- **ការសាកល្បងកំណែដែលមិនគាំទ្រ.** SDK client តែងតែផ្ញើ protocol
  version របស់វាផ្ទាល់។ client បង្កើត `1900-01-01` request envelope ដោយដៃ ហើយ
  ផ្ញើវាតាមរយៈ `exchange` method របស់ SDK transport។
- **Replica និង gateway.** replica ទាំងពីរដំណើរការក្នុង JVM តែមួយ ហើយចែករំលែកឃ្លាំងផ្ទុកកន្ត្រក
  និងកូនសោដែលប្រើបិទស្ថានភាពសំណើពហុជុំ។ ក្រុមម៉ាស៊ីនបម្រើដែលមាន
  process ដាច់ដោយឡែកពីគ្នានឹងត្រូវការមូលដ្ឋានទិន្នន័យ និងកូនសោចែករំលែកដែលបានកំណត់រចនាសម្ព័ន្ធ។
  gateway ជាកូដគំរូ មិនមែនជាផ្នែករបស់ SDK ទេ។
- **មិនបានសាកល្បង.** សំណើពហុជុំ (`input_required`),
  `subscriptions/listen`និងធនធានត្រូវបាន SDK គាំទ្រ ប៉ុន្តែមិនបានប្រើ
  នៅក្នុងមេរៀននេះទេ ដូច្នេះតេស្តមិនពិនិត្យវាឡើយ។
- **មិនគាំទ្រ.** ផ្នែកបន្ថែម Tasks មិនត្រូវបានគាំទ្រដោយ Java SDK 2.2.0 ទេ
  ([ម៉ាស៊ីនបម្រើ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  គំរូនេះមិនអះអាងថាគាំទ្រផ្នែកបន្ថែមទេ។
- **ស្ថិរភាព API.** API ទំនើបអាចផ្លាស់ប្តូរនៅក្នុងកំណែ minor រហូតដល់ 3.0។
- **ថតបណ្ដោះអាសន្ន.** Tomcat បង្កើតថតបណ្ដោះអាសន្នទទេនៅក្រោម
  `%TEMP%\mcp-for-beginners-17-java`។ អ្នកអាចលុបវាចោលបន្ទាប់ពីដំណើរការ។

## ភាពខុសគ្នាក្នុងការផ្ទេរ

នេះជាការផ្លាស់ប្តូរពីម៉ាស៊ីនបម្រើ Java ដែលសរសេរសម្រាប់ revision 2025-11-25។
ប្រភព៖
[កំណត់ចំណាំចេញផ្សាយ Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
និង [កំណត់ហេតុផ្លាស់ប្តូរ specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
សម្រាប់ការផ្លាស់ប្តូរ API នៅក្នុងខ្សែកំណែ 2.x សូមមើល
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **ការជ្រើសរើស API.** ម៉ាស៊ីនបម្រើក្នុងសម័យ 2025-11-25 ប្រើ
  `io.modelcontextprotocol.server.McpServer`។ ម៉ាស៊ីនបម្រើនេះប្រើ
  `io.modelcontextprotocol.modern.server.McpServer`។ អ្នកជ្រើសរើស protocol ដោយ
  ជ្រើសរើស package; គ្មានអ្វីប្តូរដោយស្វ័យប្រវត្តិទេ។
- **ការចាប់ដៃ.** ការ `initialize` និង `notifications/initialized` ផ្លាស់ប្តូរត្រូវបាន
  ដកចេញ។ ម៉ាស៊ីនបម្រើទំនើបបដិសេធ `initialize` ដោយមានកំហុសកំណែដែលមិនគាំទ្រ។ client ហៅ
  ឬផ្ញើសំណើដោយផ្ទាល់។ `server/discover`។
- **សមត្ថភាព និងកំណែ.** វត្ថុទាំងនេះត្រូវបានចរចាម្តងក្នុងមួយការតភ្ជាប់។ ឥឡូវនេះ
  សំណើនីមួយៗមានវត្ថុទាំងនេះក្នុង `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`និង
  `clientInfo`).
- **សម័យ.** មិនមាន `Mcp-Session-Id` header និងមិនមានស្ថានភាពតាមសម័យទេ។
  ម៉ាស៊ីនបម្រើមិនផ្ញើ session header ទេ។ ស្ថានភាពស្ថិតនៅក្នុង handles ដែលម៉ាស៊ីនបម្រើចេញឱ្យ
  ហើយចងភ្ជាប់នឹងអ្នកហៅ។
- **HTTP headers.** client ផ្ញើ `Mcp-Method` និង `Mcp-Name`ហើយម៉ាស៊ីនបម្រើ
  ផ្ទៀងផ្ទាត់វាជាមួយ body។
- **កាតាឡុក.** ការបញ្ជាក់ដែលបានចុះឈ្មោះលើម៉ាស៊ីនបម្រើ ត្រូវបានជំនួសដោយ
  repositories ដែលអ្នកអនុវត្ត ដូចជា `McpSyncToolRepository`ដែលមានព័ត៌មានជំនួយ
  ឃ្លាំងសម្ងាត់។
- **សំណើពីម៉ាស៊ីនបម្រើទៅ client.** Sampling, elicitation, roots និង ping ត្រូវបាន
  ជំនួសដោយ `input_required` លទ្ធផល។ Roots, sampling និង logging ត្រូវបាន
  លែងប្រើ។

ជម្រើសគ្មានស្ថានភាព legacy (`McpStatelessSyncServer` ជាមួយ
`HttpServletStatelessServerTransport`) មិនមែនជា protocol 2026-07-28 ទេ។ វានៅតែ
ប្រើ 2025-11-25 និង revision មុនៗ។ កំណត់ចំណាំចេញផ្សាយ 2.2.0 និយាយថា package ទំនើប
មានឡើង «ដើម្បីបែងចែក protocol 'ទំនើប គ្មានស្ថានភាព' នេះពីការអនុវត្ត
'legacy គ្មានស្ថានភាព'»។ ប្រសិនបើអ្នកប្រើ Spring AI 2.1.0 សូមជ្រើសរើស
`MODERN` mode ឱ្យច្បាស់លាស់; លំនាំដើម legacy មិនធ្វើឱ្យម៉ាស៊ីនបម្រើអនុលោមតាម
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->