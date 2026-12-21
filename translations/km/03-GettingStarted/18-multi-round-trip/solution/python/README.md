# ការបញ្ចូលក្នុង Python ដែលឆ្លងកាត់ច្រើនជុំ

មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

សិក្សាពីរបៀបបញ្ជូនត្រឡប់ `input_required`, ការពារស្ថានភាព ទទួលបានការសម្រេចចិត្តពីអ្នកប្រើ និង
ព្យាយាមម្តងទៀតដោយបញ្ជូនស្ថានភាពត្រឡប់មកវិញឱ្យដូចគ្នាបេះបិទ។ សូមអាន
[អត្តសញ្ញាណ និងព្រំដែននៃការចាក់សារឡើងវិញរបស់មេរៀន](../../README.md#protect-continuation-state).

## តម្រូវការជាមុន និងការរៀបចំ

ប្រើ Python 3.13.17។ នៅក្នុងថតនេះ៖

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS/Linux សូមធ្វើឱ្យសកម្មដោយប្រើ `source .venv/bin/activate` ជំនួសវិញ។
កំណែដែលបានកំណត់គឺ MCP SDK 2.3.0, Uvicorn 0.54.0 និង httpx2 2.17.0។
កំណែអប្បបរមាដែល SDK គាំទ្រគឺ 2.0.0; គំរូនេះប្រើកំណែគោលដៅថ្មីជាងនេះរបស់ឃ្លាំង។

## ដំណើរការ

```powershell
python -W error client.py
```

រំពឹងថា `input_required: original request has ended`. វាយ `brief` នៅពេល
មានការស្នើសុំ បន្ទាប់មករំពឹងថា `complete: brief note about MCP`ធ្វើម្ដងទៀតដោយប្រើ `decline`
ឬ `cancel`; រំពឹងថានឹងគ្មានកំណត់ចំណាំ។ កម្មវិធីអតិថិជនមិនផ្តល់ការយល់ព្រមដោយស្វ័យប្រវត្តិឡើយ។

សម្រាប់ HTTP សូមទុកម៉ាស៊ីនមេនេះឱ្យដំណើរការ៖

```powershell
python -W error server.py --http
```

នៅក្នុងស្ថានីយមួយផ្សេងទៀតដែលប្រើបរិស្ថានដូចគ្នា៖

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

ការប្រាស្រ័យទាក់ទងគឺដូចគ្នា។ បញ្ឈប់ម៉ាស៊ីនមេដោយចុច Ctrl+C។

## អនុវត្តមន្ទីរពិសោធន៍របៀប URL

`url_server.py` បង្ហាញ `demo_forecast`, ដែលប្រមូលកូនសោ API សាកល្បងនៅលើ
ទំព័ររង្វិលក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួនរបស់វា។ `url_client.py` បង្ហាញ URL ពិតប្រាកដ សួរមុនពេលវា
បើកកម្មវិធីរុករក មិនទាញយក URL ដោយខ្លួនឯងឡើយ ហើយព្យាយាមការហៅដើមឡើងវិញ
ដើម្បីទទួលលទ្ធផល។ សូមអាន
[ការណែនាំជាជំហានៗរបស់មេរៀន](../../README.md#ask-in-the-browser-without-exposing-credentials)
ជាមុនសិន។

```powershell
python -W error url_client.py
```

វាយ `open`ចូលទំព័រដោយប្រើឈ្មោះ `local-process`បញ្ចូលកូនសោដូចជា
`demo-key-12345`បន្ទាប់មកចុច Enter នៅក្នុងស្ថានីយ។ រំពឹងថា
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
វាយ `decline` ជំនួសវិញ ដើម្បីមើល
`error: decline: the demo service isn't connected, so no forecast was fetched`.
បន្ថែម `--no-browser` ដើម្បីបោះពុម្ព URL ជំនួសឱ្យការបើកកម្មវិធីរុករក។

សម្រាប់ HTTP សូមទុក `python -W error url_server.py --http` ឱ្យដំណើរការ បន្ទាប់មកដំណើរការ៖

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

ចូលទំព័រដោយប្រើឈ្មោះ `local-alice`, ជាអត្តសញ្ញាណដែលកម្មវិធីអតិថិជននេះផ្ញើ។

កម្មវិធីអតិថិជនទាំងពីរបដិសេធ `resultType` ដែលពួកវាមិនស្គាល់ ជំនួសឱ្យការចាត់ទុកវា
ថាបានបញ្ចប់; សូមមើល
[ពិនិត្យ resultType មុនពេលធ្វើសកម្មភាព](../../README.md#check-resulttype-before-you-act).

## ផ្ទៀងផ្ទាត់

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

រំពឹងថានឹងមានតេស្តពិធីការចំនួនប្រាំដែលជោគជ័យ `Ran 27 tests` ជាមួយ `OK` សម្រាប់របៀប URL
និង `resultType` តេស្ត និង `preview_note` ឧបករណ៍។ តេស្តនឹងចាប់ផ្តើម និងបញ្ឈប់
ម៉ាស៊ីនមេផ្ទាល់ខ្លួនរបស់វា ហើយរង់ចាំឱ្យម៉ាស៊ីនមេ HTTP នីមួយៗឆ្លើយតប មុនពេលចាប់ផ្តើម។
Inspector ពិនិត្យមើលការស្វែងរកឃើញ; តេស្តកម្មវិធីអតិថិជន SDK សាកល្បងការប្រាស្រ័យទាក់ទងពេញមួយជុំ។
សូមមើល [ប្រភព API និងភស្តុតាង](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->