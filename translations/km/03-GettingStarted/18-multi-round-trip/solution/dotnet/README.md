# ការបញ្ចូលច្រើនជុំទៅមកជាមួយ .NET

មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

សិក្សា `InputRequiredException`, ស្ថានភាពដែលបានការពារមានកំណត់ពេលវេលា និង SDK
កម្មវិធីដោះស្រាយការស្នើសុំបញ្ចូលដែលស្នើឱ្យអ្នកប្រើប្រាស់ធ្វើការសម្រេចចិត្តជាក់ស្តែង។ សូមអាន
[ព្រំដែនអត្តសញ្ញាណ និងការចាក់សារឡើងវិញ](../../README.md#protect-continuation-state).

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ .NET SDK 10.0.404 និង Python 3.13.17 សម្រាប់កម្មវិធីសាកល្បងដែលប្រើបណ្ណាល័យស្តង់ដារ។
នៅក្នុងថតនេះ៖

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` និង `ModelContextProtocol.AspNetCore` ត្រូវបានកំណត់ឱ្យប្រើកំណែ
2.4.1 ដោយកំណត់គោលដៅ `net10.0`. កំណែអប្បបរមាដែល SDK គាំទ្រគឺ 2.0.0; គំរូនេះប្រើ
គោលដៅថ្មីជាងរបស់ឃ្លាំងកូដ។ ការចងក្រងចាត់ទុកការព្រមានជាកំហុស។

## ដំណើរការ

```powershell
dotnet run --no-build -- --client
```

រំពឹងថា `input_required: original request has ended`។ វាយបញ្ចូល `brief` នៅពេលត្រូវបានសួរ
បន្ទាប់ពីត្រូវបានសួរ បន្ទាប់មករំពឹងថា `complete: brief note about MCP`។ ធ្វើម្តងទៀតដោយប្រើ `decline`
ឬ `cancel`; រំពឹងថានឹងមិនមានកំណត់ចំណាំទេ។ SDK បញ្ជូនស្ថានភាពត្រឡប់មកវិញ ហើយព្យាយាមម្តងទៀត លុះត្រាតែ
កម្មវិធីដោះស្រាយត្រឡប់ការសម្រេចចិត្តរបស់អ្នកប្រើប្រាស់មកវិញ។

សម្រាប់ HTTP សូមទុកម៉ាស៊ីនមេនេះឱ្យដំណើរការ៖

```powershell
dotnet run --no-build -- --http
```

នៅក្នុងបង្អួចស្ថានីយមួយទៀត៖

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

អន្តរកម្មគឺដូចគ្នា។ បញ្ឈប់ម៉ាស៊ីនមេដោយចុច Ctrl+C។

## ផ្ទៀងផ្ទាត់

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

រំពឹងថាការសាកល្បងទាំងប្រាំនឹងជោគជ័យ និង `preview_note` ឧបករណ៍។ ការសាកល្បងចាប់ផ្តើម និងបញ្ឈប់
ម៉ាស៊ីនមេរបស់វាផ្ទាល់។ Inspector ពិនិត្យមើលការរកឃើញ; ការសាកល្បងម៉ាស៊ីនភ្ញៀវ SDK សាកល្បង
ការធ្វើដំណើរទៅមកពេញលេញ។ សូមមើល [ប្រភព API និងភស្តុតាង](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->