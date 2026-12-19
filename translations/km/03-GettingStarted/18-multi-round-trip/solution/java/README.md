# កម្មវិធីអតិថិជន elicitation របៀប URL ក្នុង Java

> មេរៀននេះផ្តោតលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

នេះគឺជាការផ្ទេរទៅ Java នៃ `url_client.py`, កម្មវិធីអតិថិជនពីមេរៀន
[មន្ទីរពិសោធន៍របៀប URL](../../README.md#run-the-url-mode-lab). វាប្រើតែ
API (`io.modelcontextprotocol.modern`) របស់
[MCP Java SDK 2.2.0 ផ្លូវការ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ហើយទាក់ទងជាមួយ `url_server.py`។ មិនមានម៉ាស៊ីនមេ Java សម្រាប់មន្ទីរពិសោធន៍នេះទេ។

កម្មវិធីអតិថិជនបង្ហាញឈ្មោះម៉ាស៊ីនមេ URL ពេញលេញ និងម៉ាស៊ីនគោលដៅ បន្ទាប់មក
សួរមុនពេលបើកអ្វីមួយ។ វាមិនដែលផ្ញើសំណើទៅ URL នោះដោយផ្ទាល់ទេ ហើយ
វារៀនពីលទ្ធផលតែតាមរយៈការសាកល្បងឡើងវិញនូវការហៅដើម `tools/call`.

## តម្រូវការជាមុន

- Temurin JDK 25 (បានពិនិត្យជាមួយ 25.0.5.1+2) និង Maven 3.9.x។
- បរិស្ថាន [ដំណោះស្រាយ Python](../python/README.md) ដែលដំណើរការ
  `url_server.py` និងការត្រួតពិនិត្យភាពស្របគ្នា។

## បង្កើត និងសាកល្បង

ក្នុង `solution/java`:

```powershell
mvn -B -ntp verify
```

រំពឹងថានឹងមាន `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` និង
`BUILD SUCCESS`. ការបង្កើតសរសេរ `target/url-client.jar`.

## ដំណើរការ

តាមរយៈ STDIO កម្មវិធីអតិថិជនចាប់ផ្តើម `../python/url_server.py` ជាមួយ `python` ពី
របស់អ្នក `PATH`. ធ្វើឱ្យបរិស្ថាន Python សកម្ម បន្ទាប់មកនៅក្នុង `solution/java`:

```powershell
java -jar target/url-client.jar
```

បន្ថែម `--python <path>` ដើម្បីប្រើ interpreter ផ្សេង `--no-browser` ដើម្បីបង្ហាញ
URL ជំនួសឱ្យការបើកកម្មវិធីរុករក ឬ `--city` ដើម្បីប្តូរទីក្រុង។

វាយ `open`. កម្មវិធីរុករកលំនាំដើមរបស់អ្នកនឹងបើកទំព័រ។ ចូលជាគណនី `local-process`,
បញ្ចូលសោដែលប្រឌិតឡើង ដូចជា `demo-key-12345`ហើយជ្រើសរើស **តភ្ជាប់**. ត្រឡប់ទៅ
ស្ថានីយ ហើយចុច Enter។

សម្រាប់ HTTP ចាប់ផ្តើមម៉ាស៊ីនមេក្នុង `solution/python` ដោយបើកបរិស្ថានរបស់វា៖

```powershell
python -W error url_server.py --http
```

បន្ទាប់មក នៅក្នុងស្ថានីយមួយទៀតនៅក្នុង `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

កម្មវិធីអតិថិជនផ្ញើ `Bearer local-alice`, ដូច្នេះចូលទៅកាន់ទំព័រជា `local-alice`.
ការដំណើរការនេះប្រើ `--no-browser`, ហើយបានចុច Enter ម្តង មុនពេល
ជំហានបញ្ចប់។ ច្រក និង link ID ខុសគ្នារាល់ពេលដំណើរការ៖

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

ចាប់ផ្តើមម៉ាស៊ីនមេឡើងវិញ ដំណើរការកម្មវិធីអតិថិជនម្តងទៀត ហើយវាយ `decline` ដើម្បីមើល
លទ្ធផលដែលមិនជោគជ័យយ៉ាងច្បាស់៖

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## ផ្ទៀងផ្ទាត់ភាពស្របគ្នាជាមួយកម្មវិធីអតិថិជន Python

ដោយបើកបរិស្ថាន Python នៅក្នុង `solution/java`, បន្ទាប់ពីការបង្កើតរួច៖

```powershell
python -W error parity_check.py
```

រំពឹងថានឹងមាន `Ran 6 tests` និង `OK`. សេណារីយ៉ូនីមួយៗចាប់ផ្តើម `url_server.py`,
ថ្មី ព្រោះម៉ាស៊ីនមេចងចាំសោដែលបានតភ្ជាប់។ ស្គ្រីបវាយចម្លើយរបស់អ្នកប្រើ
ហើយដើរតួជាកម្មវិធីរុករក៖ វាផ្ទុកទំព័រ បន្ទាប់មកបញ្ជូនទម្រង់ជាមួយ
របស់ទំព័រផ្ទាល់ `Origin`. មិនបើកកម្មវិធីរុករកពិតប្រាកដទេ។ ការសាកល្បងបញ្ជាក់ថា៖

- `test_http_open_connect_and_retry`: នៅពេលបិទបាំងច្រក និង link ID នោះ
  កំណត់ហេតុ Java និង Python ដូចគ្នាបេះបិទ។ ទាំងពីរបង្ហាញការយល់ព្រម ការសាកល្បងឡើងវិញ
  មុនកំណត់ ជំហានកម្មវិធីរុករក ហើយបន្ទាប់មក `complete:`.
- `test_http_decline`: កំណត់ហេតុដូចគ្នាបេះបិទ ដែលបញ្ចប់ដោយ `error: decline:`.
- `test_http_unrecognized_answer_cancels`: កំណត់ហេតុដូចគ្នាបេះបិទ; ចម្លើយ
  ដែលមិនស្គាល់នឹងបោះបង់ ហើយមិនបើកកម្មវិធីរុករកទេ។
- `test_stdio_open_connect_and_retry`: កំណត់ហេតុដូចគ្នាបេះបិទតាមរយៈ STDIO ដោយមាន
  ការ `local-process` ចូលគណនី។
- `test_unknown_result_type_is_invalid_not_complete`: ប្រូកស៊ីប្តូរ
  ចុងក្រោយ `resultType` ទៅជា `mystery`, ហើយកម្មវិធីអតិថិជន Java បរាជ័យ ជំនួសឱ្យការ
  បង្ហាញលទ្ធផល។
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ប្រូកស៊ីដកចេញ
  ចុងក្រោយ `resultType`, ហើយកម្មវិធីអតិថិជន Java ទទួលយកលទ្ធផលថាបានបញ្ចប់។
  មើល [អ្វីដែល Java SDK ធ្វើ និងមិនធ្វើនៅទីនេះ](#what-the-java-sdk-does-and-doesnt-do-here).

ការសាកល្បង JUnit នៅក្នុង `UrlClientTest` គ្របដណ្តប់លើការពិនិត្យ URL ការបំប្លែងតួអក្សរបញ្ជា
និងតួអក្សរដែលមើលទៅស្រដៀងគ្នា ការយល់ព្រម និងការមិនបើកតំណពីរដង។

## ជំហានអនុវត្ត និងភស្តុតាង

ទាំងនេះគឺជាជំហានទាំងប្រាំមួយនៃលំហាត់ភាពស្របគ្នា Java ក្នុងមេរៀន។

1. **ប្រកាស `elicitation.url` នៅលើសំណើនីមួយៗ.** កម្មវិធីអតិថិជនចុះឈ្មោះតែ
   កម្មវិធីដោះស្រាយ URL ជាមួយ `ToolSpec.urlElicitation`ហើយ SDK បង្កើតសមត្ថភាពកម្មវិធីអតិថិជននៃសំណើ
   នីមួយៗពីកម្មវិធីដោះស្រាយដែលបានចុះឈ្មោះ។ `url_server.py`
   បដិសេធសំណើដែលគ្មាន `elicitation.url` ជាមួយ `-32021` មុនពេលវាបង្កើត
   តំណ ដូច្នេះការហៅលើកដំបូង និងការសាកល្បងឡើងវិញមុនកំណត់ សុទ្ធតែបញ្ជាក់ចំណុចនេះ។
2. **បង្ហាញម៉ាស៊ីនមេ URL ពេញលេញ និងម៉ាស៊ីនគោលដៅ រួចសួរ.** មើល
   `UrlModeUser.consent`; កំណត់ហេតុត្រូវគ្នានឹងកំណត់ហេតុរបស់កម្មវិធីអតិថិជន Python។
3. **បើកតែក្រោយពី `open`.** មានតែ `open` ប៉ុណ្ណោះដែលហៅ `java.awt.Desktop.browse` (ឬ
   បង្ហាញ URL ជាមួយ `--no-browser`). កម្មវិធីអតិថិជនមិនមានផ្លូវកូដណាមួយដែលផ្ញើ
   សំណើទៅ URL នោះទេ។ `onlyOpenStartsTheBrowser` ពិនិត្យមើលច្បាប់នៃការយល់ព្រម។
4. **សាកល្បងការហៅដើមឡើងវិញ.** នីមួយៗ `callOnce()` ផ្ញើសំណើ JSON-RPC ថ្មី
   ដែលមាន ID ថ្មី។ ការសាកល្បងឡើងវិញរក្សាអាគុយម៉ង់ដដែល និង `requestState`,
   ដូចគ្នាបេះបិទ ព្រមទាំង `inputResponses.connect`។ ម៉ាស៊ីនមេទទួលយកស្ថានភាពដែលបានបិទត្រា ដែលវា
   ភ្ជាប់ទៅនឹងអ្នកហៅ និងអាគុយម៉ង់ រួចបញ្ចប់។
5. **បដិសេធ `resultType`.** ដែលមិនស្គាល់
   `test_unknown_result_type_is_invalid_not_complete` SDK ធ្វើដូចនេះ ដូចដែល
   `resultType` បង្ហាញ។ អវត្តមាននៃ
6. **គឺជាចន្លោះដែលគេដឹងរួច ហើយនឹងពិពណ៌នាបន្ទាប់។.** បង្ហាញបន្ទាត់ដូចគ្នានឹងកម្មវិធីអតិថិជន Python
   ការសាកល្បងកំណត់ហេតុទាំងបួន `complete:` ប្រៀបធៀបលទ្ធផលទាំងមូល រួមទាំងបន្ទាត់ `error: decline:` និង

## ។

- **អ្វីដែល Java SDK ធ្វើ និងមិនធ្វើនៅទីនេះ:** `ToolSpec.callOnce()` ធ្វើ `CallToolResult` ត្រឡប់មកវិញនូវ
  `InputRequiredResult`ឬ
  `input_required` , ដូច្នេះកម្មវិធីអតិថិជនដំណើរការជុំដោយខ្លួនឯង ហើយបង្ហាញបន្ទាត់នីមួយៗ `call()` ដូចកម្មវិធីអតិថិជន Python។
  អាចដំណើរការជុំឱ្យអ្នក
  [តាមរយៈកម្មវិធីដោះស្រាយដែលបានចុះឈ្មោះ; សូមមើល](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ដំណើរការជុំដោយខ្លួនឯង:** ធ្វើ
  សំណើនីមួយៗប្រកាសតែរបៀប elicitation ដែលមានកម្មវិធី
  ដោះស្រាយប៉ុណ្ណោះ។ កម្មវិធីអតិថិជននេះប្រកាសតែរបៀប URL។ កម្មវិធីអតិថិជន Python ប្រកាសទាំងរបៀប form
- **និង URL ជាមួយគ្នា ព្រោះ SDK របស់វាប្រកាសទាំងពីរសម្រាប់ callback តែមួយ។:** មិនធ្វើ `resultType`បដិសេធ
  ដែលបាត់។ ចាប់ពី 2026-07-28 លទ្ធផល `resultType`រួមបញ្ចូល `complete` , ហើយកម្មវិធីអតិថិជនចាត់ទុកតម្លៃដែលបាត់ថា
  សម្រាប់តែម៉ាស៊ីនមេដែលប្រើកំណែមុនប៉ុណ្ណោះ។ Java SDK 2.2.0 ឌិកូដតម្លៃដែលបាត់ថា
  `complete` សម្រាប់ម៉ាស៊ីនមេទាំងអស់ ហើយកំណត់ត្រាដែលបានឌិកូដមិនបញ្ជាក់ថាតើវា
  បានបាត់ឬអត់ទេ ដូច្នេះកម្មវិធីអតិថិជននេះមិនអាចបន្ថែមការត្រួតពិនិត្យបានទេ។ `url_client.py` បដិសេធវា។
- **ខុសគ្នាតាមការរចនា:** ការបញ្ចប់ការបញ្ចូលនៅស្ថានីយត្រូវបានចាត់ទុកថាជា `cancel`.
  កម្មវិធីអតិថិជន Python បញ្ឈប់ជាមួយនឹង `EOFError`.
- **ភាពខុសគ្នាតាមការរចនា:** កម្មវិធីអតិថិជនញែក URL ដោយប្រើ `java.net.URI`, ដែល
  តឹងរ៉ឹងជាងរបស់ Python គឺ `urlsplit`. វាបោះបង់ URL ដែល `URI` មិនអាចញែកបាន។
  វាអានម៉ាស៊ីនគោលដៅពី authority ដើម ដូច្នេះម៉ាស៊ីនគោលដៅដែលមានតួអក្សរមិនមែន ASCII នៅតែទទួលបានការព្រមាន
  Punycode។
- **មិនបានផ្ទៀងផ្ទាត់:** បើកកម្មវិធីរុករកពិតប្រាកដដោយប្រើ `Desktop.browse`. ការត្រួតពិនិត្យស្វ័យប្រវត្តិ
  ប្រើ `--no-browser`, ដូច្នេះមិនមានកម្មវិធីរុករកណាមួយចាប់ផ្តើមទេ។
- **មិនគ្របដណ្តប់:** ម៉ាស៊ីនមេ Java របៀប URL របៀប form Tasks និង
  ផ្នែកបន្ថែមផ្សេងទៀត។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->