# សេវា MCP ម៉ាស៊ីនគិតលេខមូលដ្ឋាន

> [!NOTE]
> មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> វាប្រើ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 និង Java 25 LTS។
> ការ `MODERN` ដឹកជញ្ជូននេះផ្ដល់សេវាតាមសំណើ POST ដាច់ដោយឡែកនៅ `/mcp`.

សេវានេះផ្ដល់ប្រតិបត្តិការម៉ាស៊ីនគិតលេខមូលដ្ឋានតាមរយៈ Model Context Protocol (MCP) ដោយប្រើ Spring Boot ជាមួយការដឹកជញ្ជូន WebFlux Streamable HTTP។ វាត្រូវបានរៀបចំជាឧទាហរណ៍សាមញ្ញសម្រាប់អ្នកចាប់ផ្ដើមរៀនអំពីការអនុវត្ត MCP។

## អ្វីដែលអ្នកនឹងរៀន

បង្កើតម៉ាស៊ីនមេ HTTP ក្នុងមូលដ្ឋាន ហើយស្វែងរក ឬហៅឧបករណ៍ម៉ាស៊ីនគិតលេខរបស់វា។

សម្រាប់ព័ត៌មានបន្ថែម សូមមើលឯកសារយោង [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ។


## ប្រើសេវា

សេវានេះបង្ហាញឧបករណ៍ខាងក្រោមតាមរយៈពិធីការ MCP៖

- `add(a, b)`៖ បូកលេខពីរចូលគ្នា
- `subtract(a, b)`៖ ដកលេខទីពីរចេញពីលេខទីមួយ
- `multiply(a, b)`៖ គុណលេខពីរ
- `divide(a, b)`៖ ចែកលេខទីមួយនឹងលេខទីពីរ (ដោយពិនិត្យករណីចែកនឹងសូន្យ)
- `power(base, exponent)`៖ គណនាស្វ័យគុណនៃលេខមួយ
- `squareRoot(number)`៖ គណនាឫសការេ (ដោយពិនិត្យករណីលេខអវិជ្ជមាន)
- `modulus(a, b)`៖ គណនាសំណល់ពីការចែក
- `absolute(number)`៖ គណនាតម្លៃដាច់ខាត
- `help()`៖ រាយបញ្ជីប្រតិបត្តិការម៉ាស៊ីនគិតលេខដែលមាន

## តម្រូវការជាមុន

- Java 25 LTS (JDK)ដូចជា [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)។ Maven wrapper ដែលមានមកជាមួយនឹងទាញយក Maven 3.9.16។
- [Node.js 26.14.0 LTS](https://nodejs.org/) សម្រាប់ `npx`ដើម្បីសាកល្បងម៉ាស៊ីនមេ
  ជាមួយ MCP Inspector។

ដំណើរការពាក្យបញ្ជាខាងក្រោមពីថតនេះ។

## ភាពអាស្រ័យ

គម្រោងនេះត្រូវការភាពអាស្រ័យសំខាន់ៗដូចខាងក្រោម៖

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

ការដឹកជញ្ជូនត្រូវបានជ្រើសរើសនៅក្នុង `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

ម៉ាស៊ីនមេភ្ជាប់ទៅ `127.0.0.1`។ កម្មវិធីផ្ទៀងផ្ទាត់បឋមកថា SDK របស់វាអនុញ្ញាតតែតម្លៃ
Host និង Origin ក្នុង loopback ប៉ុណ្ណោះ។ វាមិនតម្រូវឱ្យមានសម័យ ឬការចាប់ដៃ
ផ្ដើមដំណើរការទេ៖ សំណើនីមួយៗមានកំណែ និងសមត្ថភាពរបស់វា។
ឧទាហរណ៍ក្នុងមូលដ្ឋាននេះមិនផ្ទៀងផ្ទាត់អត្តសញ្ញាណអ្នកហៅទេ ដូច្នេះកុំបង្ហាញវាជាសាធារណៈ។

## បង្កើតគម្រោង

បង្កើតគម្រោងដោយប្រើ Maven wrapper៖

```bash
./mvnw clean verify
```

នៅលើ Windows សូមប្រើ `.\mvnw.cmd clean verify`។ តេស្តនឹងចាប់ផ្ដើមច្រកក្នុងមូលដ្ឋានចៃដន្យ
ប្រើកម្មវិធីអតិថិជន SDK ផ្លូវការដើម្បីស្វែងរក និងហៅឧបករណ៍ទាំងប្រាំបួន ហើយពិនិត្យ
ប្រភេទលទ្ធផលកម្រិត wire គោលការណ៍ឃ្លាំងសម្ងាត់ ការមិនត្រូវគ្នានៃកំណែ និងការបដិសេធ Origin។

## ដំណើរការម៉ាស៊ីនមេ

### ប្រើ Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

ម៉ាស៊ីនមេស្ដាប់នៅ `127.0.0.1:8080`។ ទុកឱ្យវាដំណើរការខណៈពេលអ្នកសាកល្បង
ព្រោះ Inspector ភ្ជាប់ទៅវាតាម HTTP។ ពិនិត្យវាដោយប្រើ
`curl http://127.0.0.1:8080/health`; ចម្លើយរួមមាន `"status":"UP"`.

### ប្រើ MCP Inspector

MCP Inspector ជាឧបករណ៍មានប្រយោជន៍សម្រាប់ធ្វើអន្តរកម្មជាមួយសេវា MCP។ ដើម្បីប្រើវាជាមួយសេវាម៉ាស៊ីនគិតលេខនេះ៖

1. **ដំឡើង និងដំណើរការ MCP Inspector** នៅក្នុងបង្អួចស្ថានីយថ្មី៖
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ចូលប្រើចំណុចប្រទាក់បណ្ដាញ** ដោយចុច URL ដែលកម្មវិធីបង្ហាញ (ជាទូទៅគឺ http://localhost:6274)

3. **កំណត់រចនាសម្ព័ន្ធការតភ្ជាប់**:
   - កំណត់ប្រភេទការដឹកជញ្ជូនជា "Streamable HTTP"
   - កំណត់ URL ទៅកាន់ចំណុចបញ្ចប់ MCP របស់ម៉ាស៊ីនមេដែលកំពុងដំណើរការ៖
     `http://127.0.0.1:8080/mcp`
   - ចុច "Connect"

4. **ប្រើឧបករណ៍**:
   - ចុច "List Tools" ដើម្បីមើលប្រតិបត្តិការម៉ាស៊ីនគិតលេខដែលមាន
   - ជ្រើសរើសឧបករណ៍មួយ ហើយចុច "Run Tool" ដើម្បីប្រតិបត្តិប្រតិបត្តិការមួយ

រូបភាព Inspector 0.10.2 ពីមុននេះបង្ហាញឧទាហរណ៍ការហៅឧបករណ៍មួយ។ វាបង្ហាញការដឹកជញ្ជូន
HTTP+SSE ដែលលែងប្រើហើយ មិនមែនការកំណត់ការតភ្ជាប់បច្ចុប្បន្នខាងលើទេ។

![Inspector ជំនាន់មុន បង្ហាញធាតុបញ្ចូលសម្រាប់ចែក និងលទ្ធផលជោគជ័យ 0.50។](../../../../../../translated_images/km/tool.40e180a7b0d0fe20.webp)

### ប្រើ MCP Inspector ក្នុងរបៀប CLI

នៅពេលម៉ាស៊ីនមេកំពុងដំណើរការ អ្នកក៏អាចសាកល្បងវាពីបន្ទាត់ពាក្យបញ្ជាបានដែរ៖

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

អត្ថបទលទ្ធផល `add` គឺ `5.00 + 3.00 = 8.00`។ វាលផ្សេងទៀតក្នុង
លទ្ធផល Inspector អាចខុសគ្នា។

បញ្ជាក់ `--protocol-era modern` ដោយច្បាស់៖ បើមិនដូច្នោះទេ គោលដៅ Inspector បណ្ដោះអាសន្ន
នឹងប្រើសម័យពិធីការចាស់ជាងតាមលំនាំដើម។ Inspector ធ្វើឱ្យទម្រង់លទ្ធផល CLI របស់វាមានស្ដង់ដារ។
ចម្លើយដើមពីម៉ាស៊ីនមេក៏មាន `resultType: "complete"`ផងដែរ ដែលត្រូវបានគ្របដណ្ដប់ដោយតេស្ត wire
ស្វ័យប្រវត្តិ។

## ការដោះស្រាយបញ្ហា

ប្រសិនបើកម្មវិធីអតិថិជនមិនអាចភ្ជាប់បាន សូមពិនិត្យថាម៉ាស៊ីនមេកំពុងដំណើរការនៅច្រក 8080។
ប្រសិនបើកញ្ចប់ Inspector ដែលបានកំណត់ជាក់លាក់ មិនមាននៅក្នុងបញ្ជីឈ្មោះ npm របស់អ្នកទេ សូមប្រើ
[សេចក្ដីណែនាំសម្រាប់បង្កើតពីកូដប្រភព](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ជាជម្រើសដែលប្រើតែ CLI។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីត្រូវទុកម៉ាស៊ីនមេ Java ឱ្យដំណើរការនៅពេលប្រើ Inspector? Inspector ភ្ជាប់ទៅ
ចំណុចបញ្ចប់ HTTP ដែលមានស្រាប់របស់ម៉ាស៊ីនមេ ជំនួសឱ្យការចាប់ផ្ដើមម៉ាស៊ីនមេ។

## សេចក្ដីសង្ខេប

ម៉ាស៊ីនមេក្នុងមូលដ្ឋានបង្ហាញឧបករណ៍ម៉ាស៊ីនគិតលេខតាមរយៈ Streamable HTTP។

## បន្ទាប់

បន្តទៅ [កម្មវិធីអតិថិជនដំបូងរបស់អ្នក](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->