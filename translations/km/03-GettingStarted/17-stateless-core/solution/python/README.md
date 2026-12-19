# ស្នូលគ្មានស្ថានភាពនៅក្នុង Python

មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

សិក្សាអំពីការរកឃើញ ទិន្នន័យមេតាក្នុងការហៅនីមួយៗ ចំណុចទាញច្បាស់លាស់ និង
ការផ្ទៀងផ្ទាត់សិទ្ធិ។ សូមអាន [មេរៀន និងការព្រមានអំពីអត្តសញ្ញាណដែលប្រើតែក្នុងមូលដ្ឋាន](../../README.md)
មុនពេលដំណើរការរបៀប HTTP។

## តម្រូវការជាមុន និងការដំឡើង

ប្រើ Python 3.13.17។ នៅក្នុងថតនេះ បង្កើត និងបើកដំណើរការបរិស្ថាននិម្មិត
បន្ទាប់មកដំឡើងកំណែដែលបានកំណត់ជាក់លាក់៖

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS/Linux សូមបើកដំណើរការដោយប្រើ `source .venv/bin/activate` ជំនួសវិញ។
កំណែដែលបានកំណត់មាន MCP SDK 2.3.0, Uvicorn 0.54.0 និង httpx2 2.17.0។
កំណែទាបបំផុតដែល SDK គាំទ្រគឺ 2.0.0; កំណែគោលដៅរបស់ឃ្លាំងគឺ 2.3.0។

## ដំណើរការ

```powershell
python -W error client.py
```

រំពឹងថានឹងរកឃើញ `2026-07-28`ហើយបដិសេធ
កំណែ (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`និង
`Documents: guide`. ការហៅ STDIO ទាំងពីររាយការណ៍អំពី replica `stdio`.

សម្រាប់ HTTP សូមទុកម៉ាស៊ីនមេនេះឱ្យដំណើរការ៖

```powershell
python -W error server.py --http
```

នៅក្នុងស្ថានីយមួយទៀតដែលប្រើបរិស្ថានដូចគ្នា៖

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

រំពឹងថា replica សម្រាប់ការបង្កើត និងការបន្តនឹងខុសគ្នា ព្រមទាំង `Documents: guide`.
បញ្ឈប់ម៉ាស៊ីនមេដោយចុច Ctrl+C។

gateway បញ្ជូនផ្នែកៗនៃការឆ្លើយតបភ្លាមៗ រួមទាំងការទទួលស្គាល់
ការជាវ។ មានតែ `subscriptions/listen` ប៉ុណ្ណោះដែលមិនមានការកំណត់ពេលរង់ចាំអាន; ការហៅធម្មតា
នៅតែប្រើពេលរង់ចាំ upstream ប្រាំវិនាទី។ វាបិទការឆ្លើយតប upstream
នៅពេលស្ទ្រីម downstream បញ្ចប់។ សូមមើល [មេរៀន 3.19](../../../19-subscriptions/README.md)
សម្រាប់ព្រឹត្តិការណ៍ផ្លាស់ប្តូរ និងការរាយបញ្ជីឡើងវិញ; កាតាឡុកក្នុងកញ្ចប់មេរៀននេះមិនផ្លាស់ប្តូរទេ។
កំណែម៉ាស៊ីនមេដែលបានបញ្ជាក់ផ្តល់ទិន្នន័យមេតាអត្តសញ្ញាណការឆ្លើយតបដែលបានណែនាំ។
អត្តសញ្ញាណនោះមិនជំនួសព័ត៌មានសម្ងាត់សម្រាប់ការបង្រៀនឡើយ។

## ផ្ទៀងផ្ទាត់

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

រំពឹងថាការធ្វើតេស្តទាំងប្រាំនឹងជោគជ័យ និងមានឧបករណ៍ពីរត្រូវបានរាយបញ្ជី។ ការធ្វើតេស្តបើក និងបញ្ឈប់ម៉ាស៊ីនមេដោយខ្លួនឯង។ ប្រភពដើម API និងដែនកំណត់នៃភស្តុតាងមាននៅក្នុង
មេរៀន [មេរៀន](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->