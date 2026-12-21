# ស្នូលគ្មានស្ថានភាពជាមួយ .NET

មេរៀននេះផ្តោតលើ [ការបញ្ជាក់លក្ខណៈ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ស្វែងយល់អំពីការរកឃើញពិតប្រាកដ ទិន្នន័យមេតាតាមសំណើ ចំណុចទាញដែលបញ្ជាក់ច្បាស់លាស់ និង
ការអនុញ្ញាតឆ្លងកាត់ replica។ សូមអាន [មេរៀន និងការព្រមានអំពីអត្តសញ្ញាណដែលប្រើតែក្នុងមូលដ្ឋាន](../../README.md)
មុនពេលដំណើរការរបៀប HTTP។

## តម្រូវការជាមុន និងការដំឡើង

ប្រើ .NET SDK 10.0.404 និង Python 3.13.17 សម្រាប់កម្មវិធីរត់តេស្តបណ្ណាល័យស្តង់ដារ។
នៅក្នុងថតនេះ៖

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` និង `ModelContextProtocol.AspNetCore` ត្រូវបានកំណត់ឱ្យប្រើកំណែ
2.4.1 ដោយកំណត់គោលដៅលើ `net10.0`. កំណែអប្បបរមាដែល SDK គាំទ្រគឺ 2.0.0; គំរូនេះប្រើ
គោលដៅថ្មីជាងរបស់ឃ្លាំងកូដ។ ការចងក្រងចាត់ទុកការព្រមានជាកំហុស។

## ដំណើរការ

```powershell
dotnet run --no-build -- --client
```

រំពឹងថានឹងឃើញ `Discovered 2026-07-28`ដែលជាឈ្មោះឧបករណ៍ទាំងពីរ និងលទ្ធផលដែលមាន `guide`.
ម៉ាស៊ីនភ្ញៀវកំណត់ជំនាន់ឡើងវិញ ហើយអនុវត្តការរកឃើញពិតប្រាកដដោយមិនប្រើជម្រើសបម្រុងចាស់។

សម្រាប់ HTTP សូមទុកម៉ាស៊ីនមេនេះឱ្យដំណើរការ៖

```powershell
dotnet run --no-build -- --http
```

នៅក្នុងស្ថានីយមួយទៀត៖

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

រំពឹងថានឹងទទួលបានលទ្ធផល JSON ដែលមាន `guide`. ការធ្វើតេស្តផ្ទៀងផ្ទាត់ថា ការបង្កើត និង
ការបន្តប្រើ replica ផ្សេងគ្នា។ បញ្ឈប់ម៉ាស៊ីនមេដោយប្រើ Ctrl+C។

## ផ្ទៀងផ្ទាត់

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

រំពឹងថានឹងមានតេស្តជោគជ័យចំនួនប្រាំ និងឧបករណ៍ពីរដែលបានរាយបញ្ជី។ តេស្តទាំងនេះចាប់ផ្តើម និងបញ្ឈប់ម៉ាស៊ីនមេផ្ទាល់ខ្លួនរបស់វា។ ប្រភពដើម API និងដែនកំណត់នៃភស្តុតាងមាននៅក្នុង
ផ្ទាល់ខ្លួនរបស់វា។ ប្រភពដើម API និងដែនកំណត់នៃភស្តុតាងមាននៅក្នុង [មេរៀន](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->