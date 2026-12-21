# របាយការណ៍អនុវត្ត៖ សេចក្តីសង្ខេបអំពីគម្លាតក្នុងការផលិតកម្ម

មេរៀននេះកំណត់គោលដៅ [ការបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កាលបរិច្ឆេទរបាយការណ៍:** 2026-12-05.
**សេចក្តីសង្ខេប:** «MCP សម្រាប់អ្នកចាប់ផ្តើម៖ ចំណុចដែលវគ្គសិក្សាបច្ចុប្បន្នមិនទាន់គ្របដណ្តប់សម្រាប់ការផលិតកម្ម»,
បានធ្វើសវនកម្មដោយយោង `063e064` ទៅកំណែថេរ 2026-07-28។
**មូលដ្ឋានសាខា:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**វិសាលភាព:** ប្រភពជាភាសាអង់គ្លេសក្នុងម៉ូឌុល 00–12 ឯកសារនៅឫស និង CI។ មិនបានកែឯកសារណាមួយនៅក្រោម
`translations/` ឬ `translated_images/` ទេ។

> [!NOTE]
> របាយការណ៍នេះជំនួសសេចក្តីថ្លែងអំពីគម្លាតដែលនៅបើកចំហក្នុង
> [បញ្ជីសារពើភណ្ឌការផ្លាស់ប្តូរ 2026-07-28](mcp-2026-07-28-migration.md) នៅកន្លែងដែលទាំងពីរ
> មានភាពមិនស្របគ្នា។ បញ្ជីសារពើភណ្ឌនោះត្រូវបានរក្សាទុកដដែលជាកំណត់ត្រាសវនកម្មតាមកាលបរិច្ឆេទ។

## របៀបអានលទ្ធផល

**ច្រកត្រួតពិនិត្យម៉ាស៊ីនភ្ញៀវ/ម៉ាស៊ីនបម្រើឥឡូវនេះត្រូវបានអនុវត្តរួចហើយ.** ការផ្ទៀងផ្ទាត់ផែនការ
នៅថ្ងៃទី 5 ខែធ្នូ បានរកឃើញថា ច្រកត្រួតពិនិត្យដើមសាកល្បងតែម៉ាស៊ីនបម្រើប៉ុណ្ណោះ។ ការតាមដានបន្ថែម
បានបន្ថែមសេណារីយ៉ូខាងលើចាំបាច់ទាំង 32 របស់ម៉ាស៊ីនភ្ញៀវ និងម៉ាស៊ីនភ្ញៀវអវិជ្ជមាន ដោយមាន
រក្សាទុកភស្តុតាង។ ជួរទាំង 36 ក្នុងម៉ាទ្រីសមានស្ថានភាព OK ក្រោមលក្ខណៈវិនិច្ឆ័យ/fixture
ដែលបង្ហាញខាងក្រោម មិនមែនជាការបញ្ជាក់ថាត្រៀមរួចសម្រាប់ផលិតកម្មទេ។ កំហុសម៉ាស៊ីនបម្រើស្តង់ដារចំនួនប្រាំត្រូវបានជួសជុល;
នៅសល់ 29 ត្រូវបានកំណត់ស្ថានភាពមូលដ្ឋានយ៉ាងច្បាស់ថាមិន **បានអនុវត្ត
ក្នុងវិសាលភាពមេរៀន**.

- **បានសាកល្បង** មានន័យថា តេស្តដែលបានដាក់បញ្ចូលក្នុងឃ្លាំងកូដសាកល្បងឥរិយាបថនោះ ហើយបានជោគជ័យក្នុង
  បរិស្ថានខាងក្រោម។
- **បានបង្រៀន** មានន័យថា មេរៀនពន្យល់ពីក្បួន ប៉ុន្តែគំរូក្នុងវគ្គសិក្សាមិនមានផ្ទៃប្រតិបត្តិ
  សម្រាប់វាទេ។ មូលហេតុត្រូវបានបញ្ជាក់។
- **មិនទាន់ផ្ទៀងផ្ទាត់** មានន័យថា ការត្រួតពិនិត្យដែលមិនបានដំណើរការ ដោយមានបញ្ជាក់មូលហេតុ។
- ស្ថានភាព OK ក្នុងម៉ាទ្រីសគម្លាតមានន័យថា សកម្មភាពដែលសេចក្តីសង្ខេបបានណែនាំត្រូវបាន
  អនុវត្ត ហើយ fixture ឬតេស្តរបស់វាបានជោគជ័យ។ វាមិនបញ្ជាក់គុណភាពនៃរាល់
  ការអនុវត្តក្នុងវគ្គសិក្សានោះទេ។

## បរិស្ថាន

| ឧបករណ៍ | កំណែដែលបានប្រើ | គោលដៅឃ្លាំងកូដ |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (មិនមាននៅលើម៉ាស៊ីនបង្កើតទេ; មិនទាន់ផ្ទៀងផ្ទាត់លើ patch ពិតប្រាកដ) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| ការអនុលោមតាមលក្ខខណ្ឌខាងលើ | `@modelcontextprotocol/conformance@0.2.0-alpha.12` នៅ `c37eec8` | មើល [កំណត់កំណែការអនុលោម](#open-decisions-and-defaults) |

ការដំណើរការក្នុងមូលដ្ឋានទាំងអស់ធ្វើឡើងលើ Windows 11។ ការទាញយកកញ្ចប់ប្រើ mirror ខាងក្នុង ដូច្នេះការទាញយកពី
npm ឬ PyPI សាធារណៈមិនទាន់ផ្ទៀងផ្ទាត់ទេ។

បរិស្ថានក្នុងមូលដ្ឋានខាងលើ ខុសពី
[ការដំណើរការ GitHub Actions ដែលបានសង្កេត](#observed-github-actions)។ ការសង្កេតពីចម្ងាយដែល
[បានកត់ត្រាតាមកាលបរិច្ឆេទ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ប្រើម៉ាស៊ីនភ្ញៀវ Python ដូចគ្នា ដោយគ្មានព័ត៌មានសម្គាល់ ឬការហៅឧបករណ៍។

## ការផលិតឡើងវិញផ្នែកទី 10

| ពាក្យបញ្ជា | លទ្ធផល |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | តេស្ត 5 បានជោគជ័យ រួមទាំងការទទួលយក Origin localhost/127.0.0.1 និងការបដិសេធ External-Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | តេស្ត 5 បានជោគជ័យ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | ជោគជ័យ 8 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | ជោគជ័យ 18 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | ជោគជ័យ 6 |

ពាក្យបញ្ជាទាំងប្រាំត្រូវបានដំណើរការឡើងវិញនៅថ្ងៃទី 5 ខែធ្នូ បន្ទាប់ពីការផ្លាស់ប្តូរការសង្កេតពីចម្ងាយ។
បន្ទាប់ពីការផ្លាស់ប្តូរ loopback-Origin តេស្ត protocol 3.17 និងការដំណើរការ
ម៉ាស៊ីនបម្រើខាងលើទាំងពីរត្រូវបានដំណើរការឡើងវិញ៖ ម៉ាស៊ីនបម្រើមេរៀនមានការត្រួតពិនិត្យមូលដ្ឋាន 29 ដែលដឹងរួច មិនមានការត្រួតពិនិត្យមិនរំពឹងទុក និងមិនមានការត្រួតពិនិត្យចាស់
ហើយ fixture យោងបានឆ្លងកាត់សេណារីយ៉ូចាំបាច់ទាំង 37 ដោយ
គ្មានមូលដ្ឋានកំណត់ជាមុន។ ឈុតសាកល្បងការផ្លាស់ប្តូរបន្ថែមបានជោគជ័យដោយឡែក **តេស្ត 25,
ការធ្វើតេស្តរង 21**; តេស្តសង្កេតទាំងប្រាំរបស់វាប្រើតែ loopback ឬស៊ុមដែលបានបង្កកប៉ុណ្ណោះ។

ការសាកល្បងភាពរួចរាល់ HTTP 3.18 លែងអស់ពេលនៅពេលដំណើរការលើកដំបូងដែលមិនទាន់មាន cache ទៀតហើយ។ ការជួសជុល
ស្ថិតនៅក្នុង [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
គ្មានការបន្ថយលក្ខខណ្ឌអះអាងទេ។

### ឈុត CI និងភាសាគំរូ

កម្មវិធីរត់គំរូគឺ [`samples_ci.py`](../../../.github/scripts/samples_ci.py), ដំណើរការដោយ
ដោយ [`samples.json`](../../../.github/samples.json)។ តេស្ត unit របស់វាផ្ទាល់បានជោគជ័យ (OK 55,
រួមទាំងការជ្រើសរើសឈុតសាកល្បងការផ្លាស់ប្តូរក្រៅបណ្តាញ នៅពេលការចាប់យកពីចម្ងាយផ្លាស់ប្តូរ).
ទាំងនេះជាលទ្ធផលតាមឈុតសាកល្បង មិនមែនជាអត្រាជោគជ័យទូទាំងវគ្គសិក្សាទេ។

| បរិស្ថានកម្មវិធី | លទ្ធផល | មិនបានដំណើរការ និងមូលហេតុ |
| --- | --- | --- |
| npm (TypeScript) | ជោគជ័យ | គ្មាន |
| pip (Python) | ជោគជ័យ | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` មិនទាន់ផ្ទៀងផ្ទាត់ (ត្រូវការម៉ាស៊ីន host AI Toolkit)។ ពាក្យបញ្ជាឈុតសាកល្បងរបស់ម៉ូឌុល 05 បានជោគជ័យ (ជោគជ័យ 33), ប៉ុន្តែការដំឡើងនៅ CI មិនទាន់ផ្ទៀងផ្ទាត់ទេ ព្រោះ mirror នៅយឺតជាង `openai==3.61.0`, ជាកំណែ pin របស់ Dependabot ខាងលើ |
| NuGet (.NET) | ជោគជ័យ | គ្មាន |
| Maven (Java) | ជោគជ័យ | គ្មាន |
| Cargo (Rust) | ជោគជ័យ | `03-llm-client` និង `06-http-streaming` ម៉ាស៊ីនបម្រើ HTTP ត្រូវការ compiler C សម្រាប់ `ring`/`aws-lc-sys`; មិនទាន់ផ្ទៀងផ្ទាត់លើម៉ាស៊ីននេះ |
| ការអនុលោមតាមលក្ខខណ្ឌខាងលើ | ការដំណើរការក្នុងមូលដ្ឋានបន្តបន្ទាប់៖ សេណារីយ៉ូម៉ាស៊ីនភ្ញៀវចាំបាច់ទាំង 32 បានជោគជ័យ (ការត្រួតពិនិត្យ 402); សេណារីយ៉ូម៉ាស៊ីនបម្រើ fixture ចាំបាច់ទាំង 37 បានជោគជ័យ; ការត្រួតពិនិត្យអវិជ្ជមានទាំងពីរបរាជ័យតាមការរំពឹងទុកយ៉ាងពិតប្រាកដ; ម៉ាស៊ីនបម្រើស្តង់ដារមានកំហុសមូលដ្ឋានដែលដឹងរួច 29 មិនមានកំហុសមិនរំពឹងទុក និងមិនមានកំហុសចាស់ | GitHub Actions មុននៅ `def2bac38` គ្របដណ្តប់តែម៉ាស៊ីនបម្រើ និងកំហុសស្តង់ដារ 34 ប៉ុណ្ណោះ; វាមិនបញ្ជាក់ពីការតាមដានបន្ថែមនេះទេ |

ពាក្យបញ្ជា `pytest` ទទេ `05-AdvancedTopics` ធ្លាប់ប្រមូលថតមន្ទីរពិសោធន៍
ដោយស្វ័យប្រវត្តិ និងស្វែងរកឡើងវិញគ្រប់ជាន់ ដែល `client.py` និង `server.py` ឈ្មោះប៉ះទង្គិចគ្នា។
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ឥឡូវនេះកំណត់វា
ត្រឹមតែឈុតសាកល្បងម៉ូឌុលប៉ុណ្ណោះ ដោយត្រូវគ្នានឹងពាក្យបញ្ជា CI។ មន្ទីរពិសោធន៍រក្សាទុក
`unittest` ពាក្យបញ្ជាផ្ទាល់ខ្លួន។

### GitHub Actions ដែលបានសង្កេត

ការដំណើរការ [អនុលោមតាមលក្ខខណ្ឌ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
បានបញ្ចប់ដោយជោគជ័យនៅ **2026-12-05 ម៉ោង 01:58:02 UTC** សម្រាប់
`def2bac38bfe60a1c4e59e6d28f708eaef134846`។ កំណត់ហេតុរបស់វាបង្ហាញថា៖

- ម៉ាស៊ីនបម្រើស្តង់ដារ៖ កំហុសដែលដឹងរួច និងកំណត់ជាមូលដ្ឋាន 34 មិនមានកំហុសមិនរំពឹងទុក និងមិនមានកំហុសចាស់។
- ម៉ាស៊ីនបម្រើ Fixture៖ គ្មានការត្រួតពិនិត្យចាំបាច់ណាមួយបរាជ័យទេ។
- Fixture អវិជ្ជមាន៖ ចេញដោយកូដ 1 លើការត្រួតពិនិត្យកំណែដែលរំពឹងទុកទាំងបីយ៉ាងពិតប្រាកដ។

ការដំណើរការ CI [គំរូ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
សម្រាប់កំណែដូចគ្នានោះ បានបញ្ចប់ដោយជោគជ័យនៅ **2026-12-05 ម៉ោង 02:08:12 UTC**:
ទាំងអស់ **ការងារ 58** បានជោគជ័យ (ការជ្រើសរើស បូកនឹងការងារគំរូ 57)។ នេះរួមមាន
តេស្តផ្ទៀងផ្ទាត់អត្តសញ្ញាណ TypeScript, wire drivers, Python/កិច្ចសន្យា .NET និងឈុតសាកល្បង Java/Rust។
workflow បានដំណើរការលើ `ubuntu-24.04`; ការងារភាសាទាំងប្រាំនៃមេរៀន 3.20 រួមទាំង
តេស្តថ្មីសម្រាប់ការសង្កេតពីចម្ងាយក្រៅបណ្តាញ បានជោគជ័យ។ ទាំងនេះជាលទ្ធផលការងារ
របស់ workflow មិនមែនជាអត្រាជោគជ័យនៃករណីតេស្តទូទាំងវគ្គសិក្សាទេ។

ការដំណើរការទាំងនេះជំនួសភស្តុតាងមុននៅ `da9ffd081`, រួមទាំងចំណាំប្រុងប្រយ័ត្នរបស់របាយការណ៍អំពី
ការផ្ទៀងផ្ទាត់ Linux ដែលពីមុននៅរង់ចាំ។ វាបញ្ជាក់តែចំពោះកំណែដែលបានបញ្ជាក់ប៉ុណ្ណោះ;
ទាំងការងារដែលកំពុងរង់ចាំក្នុងជួរ និងការជោគជ័យលើកំណែមុន មិនអាចបញ្ជាក់ការប្តេជ្ញាចិត្តកំណែថ្មីជាងនេះបានទេ។

### ការតាមដានការអនុលោមតាមលក្ខខណ្ឌ ថ្ងៃទី 5 ខែធ្នូ

ច្រកត្រួតពិនិត្យ [ម៉ាស៊ីនភ្ញៀវថ្មី](../.github/conformance/README.md#sdk-client-and-negative-client)
មិនមានមូលដ្ឋានកំណត់កំហុសទេ។ សេណារីយ៉ូចាំបាច់ទាំង 32 បានជោគជ័យ រួមទាំង
ករណីអវិជ្ជមានរបស់ issuer, ការបង្កើន scope, metadata, ការចម្លង header និង MRTR។
សេណារីយ៉ូបន្ថែមចំនួនប្រាំពីរដែលមានលក្ខណៈព័ត៌មាន ត្រូវបានបញ្ជាក់យ៉ាងច្បាស់ថា driver នេះមិនគាំទ្រ
ដោយរក្សាទុកកំហុសពីប្រភពខាងលើដាច់ដោយឡែក។

ម៉ាស៊ីនភ្ញៀវដែលខ្វះ metadata បរាជ័យតែ
`request-metadata:sep-2575-client-populates-meta`ប៉ុណ្ណោះ។ តេស្ត runner ចំនួនប្រាំពីរគ្របដណ្តប់
លទ្ធផលដែលបាត់ ការជោគជ័យដែលមិនបានរំពឹងទុក និងការបរាជ័យខុស។ តេស្ត gateway ពិតពីរគ្របដណ្តប់
stream subscription ដែលបានជួសជុល និង metadata អត្តសញ្ញាណ។ ពាក្យបញ្ជាទាំងប្រាំនៃ §10
នៅតែរក្សាចំនួនជោគជ័យដែលបានកត់ត្រាទុក បន្ទាប់ពីការផ្លាស់ប្តូរ។

មូលដ្ឋានកំហុសស្តង់ដារបានថយពី 34 មក 29 បន្ទាប់ពីជួសជុលការឆ្លើយតប listen ដែលមាន buffer
បន្ថែម metadata កំណែ replica និងអនុញ្ញាត Origin ប្រភេទ loopback ប៉ុណ្ណោះ
ក្នុង port ភាសា HTTP 3.17។
ធាតុនីមួយៗដែលនៅសល់ត្រូវបានដាក់ស្លាកថា `not implemented in lesson scope`;
ឧទាហរណ៍កន្ត្រកឧបករណ៍ពីរមិនបង្ហាញសមត្ថភាព fixture ខាងលើទាំងនោះទេ។
ដោយឡែកពីនេះ fixture យោងពេញលេញបានឆ្លងកាត់សេណារីយ៉ូម៉ាស៊ីនបម្រើចាំបាច់ទាំង 37
ដោយគ្មានមូលដ្ឋានកំណត់ជាមុន។ លទ្ធផល fixture នោះមិនបញ្ជាក់គំរូមេរៀនទេ។

ដែលបាន pin `json-schema-ref-no-deref` mock របស់ម៉ាស៊ីនភ្ញៀវត្រូវការ lifecycle ចាស់ជាងនេះដែលត្រូវបាន
ជ្រើសរើសយ៉ាងច្បាស់។ ការជោគជ័យរបស់វាបញ្ជាក់ពីការគ្រប់គ្រង `$ref` បានត្រឹមត្រូវ មិនមែនការគាំទ្រ wire ខែកក្កដាទេ។
driver កត់ត្រាករណីលើកលែងនេះរួមជាមួយភស្តុតាង wire ផ្សេងទៀត។

## ម៉ាទ្រីសគម្លាតដែលបានធ្វើបច្ចុប្បន្នភាព

ជួរនីមួយៗរក្សាពាក្យពេចន៍របស់សេចក្តីសង្ខេបសម្រាប់ផ្នែកនោះ។ លេខបន្ទាត់ក្នុងសេចក្តីសង្ខេបសំដៅ
លើ commit ដែលបានធ្វើសវនកម្ម។

| ផ្នែកលក្ខណៈបច្ចេកទេស | មុន | ឥឡូវ | ភស្តុតាង | អ្វីដែលនៅសល់ ឬឧបសគ្គ |
| --- | --- | --- | --- | --- |
| ស្រោមសំណើទំនើប និងកំហុសកំណែ | OK | OK | ស្រោមសំណើមានចំណារពន្យល់ក្នុង [ម៉ាស៊ីនបម្រើទីមួយ](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ការត្រួតពិនិត្យ `-32022` ជាមួយ `supported`/`requested` | គ្មាន |
| តើម៉ាស៊ីនភ្ញៀវត្រូវស្វែងរកជាមុនឬ? | មិនត្រឹមត្រូវ | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ឥឡូវនេះនិយាយថា «ម៉ាស៊ីនភ្ញៀវនេះស្វែងរកជាមុន» និងបង្ហាញសំណើដំបូងត្រឹមត្រូវពីរ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ផ្ញើ `tools/list` ជាសំណើទំនើបដំបូងក្នុងភាសាប្រាំ | គ្មាន |
| វាលអត្តសញ្ញាណ និងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ | មិនស៊ីសង្វាក់គ្នា | OK | [សុវត្ថិភាព](../02-Security/README.md) និង [គោលគំនិតស្នូល](../01-CoreConcepts/README.md) យល់ស្រប៖ អត្តសញ្ញាណគឺជា SHOULD និងជាអនុសញ្ញារបស់គំរូ។ [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | គ្មាន |
| ភាពឆបគ្នា Stdio និងការប្តូរទៅប្រើជម្រើសបម្រុង | រាក់ | OK | peer ដែលបានបង្កកក្នុង [មេរៀន 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (តេស្ត 25 រួមទាំងការការពារការសង្កេតពីចម្ងាយ) បូកនឹង port សម្រាប់ TypeScript, C#, Rust និង Java។ កំហុសសិទ្ធិត្រូវបានបែងចែកដាច់ពីការប្តូរទៅជម្រើសបម្រុង | ការសង្កេតពីចម្ងាយមិនបញ្ជាក់ការគាំទ្រ July លើសេវា hosted ទេ |
| គ្មាន session; handle ដែលម៉ាស៊ីនបម្រើចេញឱ្យ | OK | OK | ការប្រើពាក្យ «សំបុត្រទាមទារ» ក្នុង [3.17](../03-GettingStarted/17-stateless-core/README.md); handle របស់អ្នកហៅ A ត្រូវបានបដិសេធចំពោះអ្នកហៅ B ក្នុង [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | គ្មាន |
| HTTP header ដែលត្រូវការ និង GET ដែលលែងប្រើ | OK | OK | ករណី header អវិជ្ជមានដែលបានប្រើឡើងវិញក្នុង [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), រួមទាំង `test_tools_list_without_mcp_name_passes` | គ្មាន |
| ការចម្លង parameter ផ្ទាល់ខ្លួន និងគោលការណ៍ gateway | រាក់ | OK | [មន្ទីរពិសោធន៍ Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): ចំណារពន្យល់ដែលមិនមែនជាសម្ងាត់ `region`, ត្រឹមត្រូវ/ចំណារពន្យល់មិនត្រឹមត្រូវ ការមិនត្រូវគ្នានៃ body; Python (តេស្ត 44) និង [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | គោលការណ៍ APIM ជាជម្រើសមិនត្រូវបានអនុវត្តលើ gateway ពិតទេ (មិនទាន់ផ្ទៀងផ្ទាត់; គ្មានធនធានដែលត្រូវបង់ប្រាក់) |
| ការឆ្លើយតប SSE ដែលបាត់ និងការព្យាយាមឡើងវិញ | រាក់ | OK | តេស្ត gateway សម្រាប់ការបាត់ការឆ្លើយតប (request ID ថ្មីមិនធ្វើឱ្យការសរសេរដដែលកើតឡើងម្ដងទៀតទេ); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ដាន realtime](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ដាន Realtime ប្រើ transport ក្នុងអង្គចងចាំ |
| Subscription និងការជូនដំណឹងសំណើ | រាក់ | OK | [មេរៀន 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, បិទ server ហើយភ្ជាប់ស្តាប់ឡើងវិញ, `test_graceful_close_then_relisten_and_refetch`; [ឧបករណ៍កត់ត្រា wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python ប៉ុណ្ណោះ |
| វាល cache និងលំដាប់ tools ដែលមានស្ថិរភាព | OK | OK | ការត្រួតពិនិត្យ 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | គ្មាន |
| Cache ឯកជន ការបែងចែកទំព័រ និងសេដ្ឋកិច្ច prompt-cache | រាក់ | OK | [មន្ទីរពិសោធន៍ Caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13៖ មិនក្តៅ/ក្តៅ/ចំនួនដែលផុតកំណត់ cursor ដាច់ដោយឡែក ការប្តូរអ្នកហៅ មួយ `listChanged` ការធ្វើឱ្យ cache ចាស់; MRTR មិនដែលត្រូវបាន cache ទេ; ស្ថិរភាពបុព្វបទ prompt ត្រូវបានវាស់ដោយឡែក); [port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | ស្ថិរភាពបុព្វបទ prompt ត្រូវបានវាស់ជាបៃ មិនមែនចំនួន cache hit របស់ provider ទេ |
| កំហុស Resource និង reserved | OK | OK | ឯកសារយោងរហ័សអំពីកំហុសនៅក្នុង [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) គ្របដណ្តប់ `-32021`ម៉ាស៊ីនមេជំនាន់ចាស់ `-32002` និងជួរ reserved | គ្មាន |
| វិធីសាស្ត្រដែលបានដកចេញ និង Logging ដែលលែងប្រើ | OK | OK | កំណត់ចំណាំអំពីកម្រិត Log នៅលើកាតឯកសារយោង; `ping` និង `logging/setLevel` ត្រឡប់ `404` ជាមួយ `-32601` នៅក្នុង [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | គ្មាន |
| ការបន្ត trace នៅលើចំណុចតភ្ជាប់ MCP | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` ការអះអាងក្នុងតេស្ត gateway; trace ដែលមានទំនាក់ទំនងគ្នាឆ្លងកាត់ដំណើរការពីរ ក្នុង [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | មិនដំណើរការ backend សម្រាប់ exporter ទេ |
| MRTR និង `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) បដិសេធតម្លៃដែលមិនស្គាល់ ហើយកំណត់វិសាលភាពនៃ «អវត្តមានមានន័យថាពេញលេញ» ចំពោះ peer ជំនាន់មុន | គ្មាន |
| ការស្នើសុំឱ្យបញ្ជាក់តាម URL | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): គោលដៅជាក់លាក់ ការយល់ព្រម គ្មានការទាញយកទុកមុន គ្មានអាថ៌កំបាំងក្នុងស៊ុម សាកល្បងឡើងវិញដើម្បីទទួលលទ្ធផល គ្មាន `elicitation/complete`; ភាពស្មើគ្នារបស់ Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | មិនបើកកម្មវិធីរុករកទេ; គោលដៅគឺជា fixture loopback |
| Roots/Sampling ជាគំនិតសម្រាប់ភាពឆបគ្នា | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) រក្សា URL និងការបញ្ជូនបន្តរបស់វា; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) ផ្តល់អាទិភាពដល់អាគុយម៉ង់ដែលបានបញ្ជាក់ច្បាស់; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) គឺ «ហៅម៉ូដែលដោយផ្ទាល់» | គ្មាន |
| ការចរចាផ្នែកបន្ថែមទូទៅ | SHALLOW | OK | សំណើដូចគ្នា ដោយមាន និងគ្មានផ្នែកបន្ថែមនៅក្នុង [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) និង [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); ជម្រើសបម្រុង EMA ពេលមិនគាំទ្រ | គ្មាន |
| គោលការណ៍ចេញផ្សាយផ្នែកបន្ថែម | OUTDATED | OK | Experimental, Beta និង Stable ព្រមទាំងការគាំទ្ររបស់ package ទល់នឹង wire ទល់នឹង host នៅក្នុង [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | គ្មាន |
| Async Tasks | SHALLOW | OK | [មន្ទីរពិសោធន៍ Tasks](../05-AdvancedTopics/mcp-tasks/README.md): ជ្រើសចូលប្រើ ប្រៀបធៀបរវាង task ភ្លាមៗ និង task ធម្មតា ចាប់ផ្ដើមឡើងវិញ ស្ទង់មើលដោយមាន jitter, `tasks/update`, លទ្ធផលចុងក្រោយ ចេតនាបោះបង់ អ្នកហៅខុស; Python (តេស្ត 21) និង C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | បានកំណត់ជាក់លាក់ spec របស់ Tasks នៅ `ext-tasks@cc9aaac`; គ្មានមន្ទីរពិសោធន៍ Tasks សម្រាប់ TypeScript ឬ Rust ទេ |
| MCP Apps | OK | OK | ការប្រៀបធៀប Host-without-UI នៅក្នុង [3.15](../03-GettingStarted/15-mcp-apps/README.md) | គ្មាន |
| ផ្នែកបន្ថែម auth ដែលគ្រប់គ្រងដោយសហគ្រាស និង M2M | MISSING | OK | [ជម្រើសបន្ថែមសម្រាប់សហគ្រាស](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ប្រតិចារឹក HTTP ចំនួនប្រាំពីរ, Python (តេស្ត 33) និង TypeScript (13); អ្នកទទួលខុសៗគ្នាបីក្រុម ការបដិសេធអ្នកទទួលខុស និងជម្រើសបម្រុងពេលមិនគាំទ្រ | ប្រើតែ issuer ក្នុងតំបន់ប៉ុណ្ណោះ៖ Entra និង Okta ពិតប្រាកដ ការអះអាង SAML និង `server/discover` របស់ fixture មិនទាន់បានផ្ទៀងផ្ទាត់ទេ |
| Skills, Server Cards, Events | MISSING | OK | [ទំព័រប្រៀបធៀប](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) ជាមួយដំណាក់កាល និងកាលបរិច្ឆេទ; ជម្រើសបន្ថែមដែលមានវិសាលភាពកំណត់មួយ នៅក្នុង [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (តេស្ត 17); ការត្រួតពិនិត្យ card និង skill នៅក្នុង [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | តេស្ត Skills តែខាង host ប៉ុណ្ណោះ |
| OAuth, resource metadata, CIMD/DCR | OK | OK | បានបញ្ជាក់លំដាប់នៃការចុះឈ្មោះនៅក្នុង [សុវត្ថិភាព](../02-Security/README.md); បានរក្សាទុកតេស្តជម្រើសបម្រុងរបស់ DCR | គ្មាន |
| ការត្រួតពិនិត្យការច្រឡំគ្នា RFC 9207 | OK | OK | មេរៀនភ្ជាប់ទៅកាន់ករណី `flow.test.ts` ហើយដាក់ឈ្មោះ issuer ទាំងបី | គ្មាន |
| Scopes និងការផ្ទៀងផ្ទាត់កម្រិតបន្ថែម | SHALLOW | OK | សំណុំរួមនៃ scopes ការសាកល្បងឡើងវិញដែលមានព្រំដែន ការបដិសេធនៅតែរក្សាសិទ្ធិចូលប្រើដែលមានស្រាប់៖ តេស្ត gateway step-up | គ្មានលំហូរ PKCE តាម browser ទេ (UNVERIFIED) |
| Refresh tokens និងការស្វែងរក issuer តាម path | SHALLOW | OK | លំដាប់ស្វែងរក issuer ដែលមាន path និង refresh token ដែលត្រូវបានបដិសេធក្នុងតេស្តសហគ្រាស; ទាំងពីរមិនពង្រីកសិទ្ធិចូលប្រើទេ | គ្មាន |
| ការបញ្ជូន token តាមត្រង់ deputy SSRF ការលួច handle | OK | OK | «ការលួចបន្លំ state-handle» សម្រាប់ endpoint ទំនើបនៅក្នុង [សុវត្ថិភាព](../02-Security/README.md) | គ្មាន |
| ការបំពុល tool លទ្ធផល tool ដែលត្រូវបានបញ្ចូលបញ្ឆោត ខ្សែសង្វាក់ផ្គត់ផ្គង់ | SHALLOW | OK | ការត្រួតពិនិត្យក្រៅបណ្ដាញនៅក្នុង [ស្វែងរកទល់នឹងជឿទុកចិត្ត](../06-CommunityContributions/discover-vs-trust/README.md): ការពិពណ៌នាដែលបានផ្លាស់ប្ដូរត្រូវការការអនុម័តថ្មី លទ្ធផលនៅតែជាទិន្នន័យ; ការត្រួតពិនិត្យការរចនា tool | គ្មាន |
| Registry/ការស្វែងរក/ការបោះពុម្ពផ្សាយ | SHALLOW | OK | ក្នុងតំបន់ `server.json` បានផ្ទៀងផ្ទាត់តាម schema ដែលបានកំណត់ជាក់លាក់; អត្តសញ្ញាណ package និង namespace ត្រូវបានផ្គូផ្គង; គ្មានការដាក់ស្នើជាសាធារណៈ | គ្មាន |
| Inspector កិច្ចសន្យា និងតេស្តត្រឡប់ក្រោយ | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) ឥឡូវនេះរួមបញ្ចូលសេណារីយ៉ូ client SDK ចាំបាច់ចំនួន 32 និងសេណារីយ៉ូ fixture-server ចាំបាច់ចំនួន 37 កំណត់ត្រា wire ដែលបានរក្សាទុក និងការត្រួតពិនិត្យអវិជ្ជមានសម្រាប់បរាជ័យជាក់លាក់នៃតួនាទីទាំងពីរ; [លទ្ធផលតាមដានបន្ត](#conformance-follow-up-december-5) | ម៉ាស៊ីនមេ Canonical រក្សាការត្រួតពិនិត្យចំនួន 29 ដែលដាក់ស្លាក `not implemented in lesson scope`; លទ្ធផលស្អាតរបស់ fixture មិនមែនជាការបញ្ជាក់សុពលភាពឱ្យវាទេ។ mock client មួយនៅ upstream ត្រូវបានសម្គាល់ច្បាស់ថាជាកេរដំណែល; សេណារីយ៉ូផ្ដល់ព័ត៌មានចំនួនប្រាំពីរមិនត្រូវបាន driver នេះគាំទ្រទេ។ Inspector 2.17.0 នៅតែមិនទាន់បានផ្ទៀងផ្ទាត់ |
| ការពង្រីកទំហំ ប្រព័ន្ធ serverless និងថ្លៃចំណាយ/ភាពយឺតយ៉ាវ | SHALLOW | OK | [មន្ទីរពិសោធន៍ពី replica](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ដំណើរការដាច់ដោយឡែក ឃ្លាំងផ្ទុករួម replica ដែលបានបង្កើតឡើងវិញ ភាពយឺតយ៉ាវ និង trace ដែលមានទំនាក់ទំនងគ្នា (តេស្ត 7) | ការដាក់ឱ្យដំណើរការ ACA ជាជម្រើសបន្ថែម មិនបានដំណើរការទេ (មិនទាន់បានផ្ទៀងផ្ទាត់; មានថ្លៃសេវា) |
| ការរចនា tool និងលទ្ធផលមានរចនាសម្ព័ន្ធ | SHALLOW | OK | [ការរចនា tool](../08-BestPractices/tool-design/README.md) (តេស្ត 37): លទ្ធផល array និង scalar កំហុស schema ការផ្សំដែលមានព្រំដែន ប្រើតែក្នុងតំបន់ `$ref` | ការជ្រើសរើស tool របស់ម៉ូដែលប្រើ stub ដែលមានលទ្ធផលកំណត់ មិនមែនម៉ូដែលផ្ទាល់ទេ |
| ទស្សន៍ទ្រនិច pagination ទទេ | OK | OK | បានតេស្តទស្សន៍ទ្រនិចទទេ និងទស្សន៍ទ្រនិចដែលមិនបានបញ្ជាក់ដាច់ដោយឡែកពីគ្នា នៅក្នុង [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | គ្មាន |
| ការផ្ទេររវាងភាសា | INCONSISTENT | OK | មួយ [ប្រតិចារឹក wire ដែលបានចែករំលែក](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [កាត](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ក្នុងមួយភាសា; [តារាងម៉ាទ្រីសសមត្ថភាព](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) ជាមួយ [រូបភាពចាប់យក Learn ដែលមានកាលបរិច្ឆេទ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) និងការស្ទង់សមត្ថភាពទំនើបដែលរំពឹងថាមិនគាំទ្រ | Go និង Ruby មានតែកំណត់ចំណាំយោងប៉ុណ្ណោះ; កំណែដែលបង្ហោះលើ Foundry នៅតែមិនទាន់បានផ្ទៀងផ្ទាត់ |
| សេចក្ដីណែនាំសម្រាប់អ្នករួមចំណែក និងភាពថ្មីនៃភស្តុតាង | OUTDATED | OK | [AGENTS.md](../AGENTS.md) ប្រើ 00–12 ជួរ C# 2.4.1 និងវិធានការជំនួសដែលបានបញ្ជាក់ច្បាស់ | គ្មាន |

## ការគ្របដណ្ដប់លើបញ្ជីត្រួតពិនិត្យតាមបទដ្ឋាន

| ធាតុក្នុងបញ្ជីត្រួតពិនិត្យ | មេរៀន | តេស្ត | លទ្ធផល |
| --- | --- | --- | --- |
| M1 គ្មាន session; handle មិនមែនជាការអនុញ្ញាតទេ | [3.17](../03-GettingStarted/17-stateless-core/README.md), [សុវត្ថិភាព](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (បានបដិសេធ handle របស់អ្នកហៅ A ចំពោះអ្នកហៅ B); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | បានតេស្ត |
| M2 គ្មាន initialize; ក្នុងមួយសំណើ `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ម៉ាស៊ីនមេដំបូង](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | បានតេស្ត |
| M3 `server/discover`; វិធានការស្ទង់ stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) និង ports | បានតេស្ត |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | បានតេស្ត (Python) |
| M5 គ្មាន `ping`/`logging/setLevel`; ក្នុងមួយសំណើ `logLevel` | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | បានតេស្ត |
| M6 ជ្រើសចូលប្រើ Tasks; get/ធ្វើបច្ចុប្បន្នភាព/បោះបង់ | [មន្ទីរពិសោធន៍ Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | បានតេស្ត |
| M7 MRTR `input_required`, ID ថ្មី ស្ថានភាពចងភ្ជាប់ដែលមិនបង្ហាញអត្ថន័យ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | បានតេស្ត |
| M8 `resultType`; មិនស្គាល់ត្រូវបានបដិសេធ; អវត្តមានអនុញ្ញាតតែចំពោះ peer ជំនាន់ចាស់ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | បានតេស្ត |
| M9 គ្មានការបន្ត SSE; ID ថ្មី; សុវត្ថិភាពក្នុងការចាក់ឡើងវិញកម្រិតកម្មវិធី | [មន្ទីរពិសោធន៍ Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | បានតេស្ត |
| m1 ការចរចាផ្នែកបន្ថែម | [មន្ទីរពិសោធន៍ Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [ជម្រើសបន្ថែម Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | បានតេស្ត |
| m2 គ្រាប់ចុច trace W3C នៅក្នុង `_meta` | [មន្ទីរពិសោធន៍ Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [replica ពីរ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | បានតេស្ត |
| m3 មានលទ្ធផលកំណត់ `tools/list` លំដាប់ | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | បានតេស្ត |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; មិនមែនព័ត៌មានសម្ងាត់ទេ | [មន្ទីរពិសោធន៍ Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | បានតេស្ត |
| m5 `ttlMs`/`cacheScope`; cache ឯកជន; TTL មិនមែនជាការស្ទង់មើលទេ | [មន្ទីរពិសោធន៍ Caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | បានតេស្ត |
| m6 ខ្វះ resource `-32602`; ទទួលយករបស់ចាស់ `-32002` | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` បានតេស្ត; ការទទួលយក `-32002` ត្រូវបានបង្រៀន (គ្មាន fixture ម៉ាស៊ីនមេ resource ចាស់ទេ) |
| m7 RFC 9207 `iss` | [សុវត្ថិភាព](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; តេស្តសហគ្រាស | បានតេស្ត |
| m8 DCR `application_type` | [សុវត្ថិភាព](../02-Security/README.md), [ប្រតិចារឹកសហគ្រាស 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` តេស្ត DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | បានតេស្ត |
| m9 ព័ត៌មានសម្ងាត់ដែលកំណត់តាម issuer | [សុវត្ថិភាព](../02-Security/README.md) | `flow.test.ts`; តេស្ត Python និង TypeScript សម្រាប់សហគ្រាស | បានតេស្ត |
| m10 JSON Schema 2020-12; តម្លៃ JSON ណាមួយ; គ្មានបណ្តាញ `$ref`; ការផ្សំដែលមានដែនកំណត់ | [ការរចនាឧបករណ៍](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); ការធ្វើតេស្ត output-schema 3.20 | បានសាកល្បង |
| m11 ទេ `elicitation/complete`; របៀប URL សម្រាប់ធាតុបញ្ចូលរសើប | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | បានសាកល្បង |
| m12 ការបែងចែកកំហុស | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | បានសាកល្បង; បានបង្រៀនថា «កុំបញ្ចេញ `-32002` ឬ `-32042`» |
| D1 Roots, Sampling, ការកត់ត្រា protocol | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | បានសាកល្បងការជំនួស៖ ការបដិសេធ handle ដោយច្បាស់នៅក្នុង `test_advanced.py`; ក្នុងមួយសំណើ `logLevel` នៅក្នុង [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | បានសាកល្បងការជំនួស; កាលបរិច្ឆេទសិទ្ធិ 2027-07-28 ត្រូវបានបង្រៀន មិនមែនជាការសន្យាថានឹងដកចេញទេ |
| D2 HTTP+SSE ចាស់ | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy bare `404` នៅក្នុង `05-AdvancedTopics/tests/conftest.py` | បានសាកល្បង |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | គ្មាន | បានបង្រៀន៖ បច្ចុប្បន្នគ្មាន sample ណាមួយផ្ញើ Sampling ទេ |
| D4 ភាពឆបគ្នា DCR តែប៉ុណ្ណោះ | [សុវត្ថិភាព](../02-Security/README.md) | បានរក្សាការធ្វើតេស្ត fallback DCR | បានសាកល្បង |
| PR 2710 ដែនកំណត់ជាលេខ | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | គ្មាន | បានបង្រៀន៖ ការកែសម្រួល schema generator ដោយគ្មានផ្ទៃ runtime |
| វដ្តជីវិត SEP-2596, ដំណើរការ SEP-1850 | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | គ្មាន | បានបង្រៀនជាដំណើរការ មិនមែនជា RPC ទេ |
| ថូខឹន refresh SEP-2207 | [ជម្រើសសម្រាប់សហគ្រាស](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | បានបដិសេធការធ្វើតេស្ត refresh token | បានសាកល្បង |
| ការប្រមូលផ្តុំ scope SEP-2350 | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ការធ្វើតេស្ត step-up | បានសាកល្បង |
| លំដាប់ទិន្នន័យមេតា AS SEP-2351 | [ជម្រើសសម្រាប់សហគ្រាស](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ការធ្វើតេស្ត issuer ដែលមាន path | បានសាកល្បង |
| PR 2463 បញ្ជី = សំណុំដែលបានអនុញ្ញាត អាចទទេបាន | [មគ្គុទ្ទេសក៍ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [មន្ទីរពិសោធន៍ caching](../04-PracticalImplementation/caching/README.md) | ការប្តូរ Caller នៅក្នុង `test_caching.py` | បានបង្រៀន; បានអនុវត្តបញ្ជីសម្រាប់ caller នីមួយៗ ប៉ុន្តែមិនបានអនុវត្តបញ្ជីដែលបានអនុញ្ញាតទទេឡើយ |
| Pagination៖ cursor ទទេ, scope មួយ, ការរង់ចាំដោយ jitter/backoff | [Pagination](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | បានសាកល្បង |
| ការលុបចោល និងការរៀបចំស៊ុម HTTP | [មុខងារ Protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ទទេ) | បានសាកល្បង |
| SSE keep-alives, `X-Accel-Buffering: no` | [មុខងារ Protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | បានសាកល្បង |
| អាយុកាល stdio, ការបិទ, ភាពឯកតានៃ request-ID | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | ការធ្វើតេស្តបិទ stdin; ការធ្វើតេស្ត request-ID នៅក្នុង [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | បានសាកល្បង |
| គ្មានសម្ងាត់ក្នុង forms; Roots មិនបង្ខំការអនុវត្ត; completions កំណត់ត្រឹម 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ការធ្វើតេស្ត Secret-in-frame នៅក្នុង `test_url_mode.py` | បានសាកល្បង forms; បានបង្រៀនអំពីដែនកំណត់ 100 (គ្មាន sample នៃវគ្គសិក្សាណាអនុវត្ត completion ទេ) |
| SEP-2484 ជាច្រកត្រួតពិនិត្យ SEP | [README ស្តីពី Conformance](../.github/conformance/README.md) | គ្មាន | បានបង្រៀន |
| ផ្នែកបន្ថែម៖ Apps (មានស្ថិរភាព) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | គម្រោង host Apps ដែលមានស្រាប់ | បានបង្រៀនដោយប្រៀបធៀបជាមួយ host ដែលគ្មាន UI |
| ផ្នែកបន្ថែម៖ EMA, Client Credentials (មានស្ថិរភាព) | [ជម្រើសសម្រាប់សហគ្រាស](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | បានសាកល្បង (issuers មូលដ្ឋាន) |
| ផ្នែកបន្ថែម៖ Tasks (បេតា) | [មន្ទីរពិសោធន៍ Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` គឺជា task ID; ការលុបចោលមិនមែនជាការបញ្ចប់ទេ | បានសាកល្បង |
| ផ្នែកបន្ថែម៖ Skills, Server Cards, Events (បេតា) | [ទំព័រប្រៀបធៀប](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | បានសាកល្បង (ជម្រើស) |
| ផ្នែកបន្ថែម៖ Experimental | [ទំព័រប្រៀបធៀប](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | គ្មាន | បានបង្រៀន៖ កំណែដែលបានកំណត់ថេរ ប្រើតែជម្រើសប៉ុណ្ណោះ |

## សេចក្ដីសង្ខេបនៃការផ្លាស់ប្តូរ

| ផ្នែកសង្ខេប | ធាតុ | អ្វីដែលបានផ្លាស់ប្តូរ | ឯកសារ | ការធ្វើតេស្ត | លទ្ធផល |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ចន្លោះខ្វះខាត 1៖ private caching | ម៉ាស៊ីនភ្ញៀវ cache ដែលមាន principal ពីរ; មួយ `listChanged` ការលុបសុពលភាព; MRTR មិនដែលត្រូវបាន cache ទេ | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ជោគជ័យ |
| §1, §6.2 | ចន្លោះខ្វះខាត 2៖ listen និងស្ដារឡើងវិញ | មេរៀន 3.19 ដែលមាន streams ដែលបានចាប់យកពីរ, ការស្តាប់ឡើងវិញ និង operation key | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ជោគជ័យ |
| §1, §6.3 | ចន្លោះខ្វះខាត 3៖ Tasks ដែលមានភាពធន់ | មន្ទីរពិសោធន៍ Tasks ជា Python និង C# (កញ្ចប់ Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ជោគជ័យ |
| §1, §6.5 | ចន្លោះខ្វះខាត 4៖ gateway | `x-mcp-header` ការឆ្លុះបញ្ចាំង, គោលការណ៍ដែលបានផ្ទៀងផ្ទាត់អត្តសញ្ញាណ, step-up និង W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ជោគជ័យ |
| §1, §6.7 | ចន្លោះខ្វះខាត 5៖ ច្រកត្រួតពិនិត្យការផ្លាស់ប្តូរ | មេរៀន 3.20 ជាមួយ peers ដែលបានបង្កកជាភាសាប្រាំ | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ជោគជ័យ |
| §2 | ប័ណ្ណណែនាំការផ្លាស់ប្តូរ SDK | ប័ណ្ណ TypeScript, Python, C#, Rust និង Java; Go/កំណត់ចំណាំយោង Ruby; កំណត់ចំណាំអំពីកម្រិត និងឧបករណ៍ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | ឈុតតេស្តមេរៀន 3.20 | ជោគជ័យ |
| §2, §4 | C# 2.4.1 | បានប្តូរ Pins ចេញពី 2.4.0 បន្ទាប់ពីដំណើរការតេស្ត regression; បានបន្ថែមកញ្ចប់ Tasks | `.csproj` ឯកសារនៅក្រោមម៉ូឌុល 03–05 | ឈុតតេស្ត NuGet | ជោគជ័យ |
| §3 | ជួរដេកម៉ាទ្រីសចន្លោះខ្វះខាត | ជួរដេកទាំង 36 ឥឡូវនេះ OK ដោយមានកំណត់ចំណាំអំពីចំណុចនៅសល់ | មើល [ម៉ាទ្រីសចន្លោះខ្វះខាត](#updated-gap-matrix) | ដូចដែលបានរាយបញ្ជី | ជោគជ័យ |
| §4 | ការស្ទង់មើលភាពរួចរាល់ 3.18 | ការស្ទង់មើលរង់ចាំការឆ្លើយតបពិតប្រាកដ; មិនបានបន្ធូរការអះអាងណាមួយទេ | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | ដំណើរការ §10 | ជោគជ័យ |
| §4 | ភាពស្មើគ្នារវាង Java និង Rust | Java 3.17 ដែលមានតែ Core/fixtures 3.18 និងការបញ្ជូនច្រក old-peer របស់ Java 3.20; Rust 3.17 ជាមួយជម្រើស Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | ឈុតតេស្ត Maven និង Cargo | ជោគជ័យ |
| §4 | ការកត់សម្គាល់អំពី hosted | ទំព័រ Foundry បញ្ជាក់ថា revision របស់ hosted endpoint មិនត្រូវបានបញ្ជាក់ឡើយ | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | គ្មាន (អត្ថបទ) | រួចរាល់ |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | បានដកស្លាក navigation ចាស់ចេញ ដោយរក្សា URLs; បានសរសេរឡើងវិញនូវប្រយោគអំពីវដ្តជីវិត | README មេរៀន | គ្មាន (អត្ថបទ) | រួចរាល់ |
| §5 | Realtime និង sidecars | «សួរម្ដងទៀតពេលក្រោយ», «ប្រាប់ខ្ញុំពេលវាផ្លាស់ប្តូរ», «ប្រាប់ខ្ញុំថាវាដំណើរការយ៉ាងណា» ដាក់ជាប់គ្នា ដោយមាន trace កំហុសមួយសម្រាប់មួយៗ | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ជោគជ័យ |
| §6.4 | ការយល់ព្រមលើរបៀប URL | របៀប Form ទល់នឹង URL, គោលដៅជាក់លាក់, ការយល់ព្រម, គ្មានការទាញយកជាមុន, ការសាកល្បងឡើងវិញសម្រាប់លទ្ធផល | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ជោគជ័យ |
| §6.6 | Discover មិនមែនជាការជឿទុកចិត្តទេ | Registry, Server Cards, `server/discover` និង `tools/list` បានប្រៀបធៀប; មូលដ្ឋាន `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ជោគជ័យ |
| §6.8 | ជម្រើសសម្រាប់សហគ្រាស | ការផ្ទេរសិទ្ធិពីអ្នកប្រើ, M2M, EMA ID-JAG, អ្នកទទួលបី, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ជោគជ័យ |
| §6.9 | replicas ពីរ | ដំណើរការដាច់ដោយឡែក, shared store, replica ដែលបានប្រើឡើងវិញ, latency និង traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ជោគជ័យ; ACA UNVERIFIED |
| §3 | ការរចនាឧបករណ៍ | លទ្ធផលមានរចនាសម្ព័ន្ធ និងសុវត្ថិភាព schema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ជោគជ័យ |
| §3 | ផ្នែកបន្ថែមបេតា | ការប្រៀបធៀបដែលដាក់ស្លាកតាមដំណាក់កាល និងជម្រើស Events មួយ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ជោគជ័យ |
| §3, §7 | ច្រកត្រួតពិនិត្យ Conformance | ឈុតតេស្ត client និង server ដែលបានកំណត់ថេរ; ការត្រួតពិនិត្យអវិជ្ជមាន; streaming/អត្តសញ្ញាណ/ការជួសជុល origin នៅក្នុង canonical server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | សេណារីយ៉ូ client 32, សេណារីយ៉ូ fixture-server 37, ការត្រួតពិនិត្យអវិជ្ជមានទាំងពីរ និងការធ្វើតេស្ត regression របស់ gateway | Fixture ឆ្លងកាត់ដោយគ្មានបញ្ហា; sample មេរៀននៅតែរក្សាការត្រួតពិនិត្យមូលដ្ឋានចំនួន 29 ដែលមាន scope ច្បាស់លាស់ |
| §7 បន្ទាប់ | ការសង្កេតពីចម្ងាយដែលមានកាលបរិច្ឆេទ | បានចាប់យកការស្ទង់មើល discovery ក្នុងខែកក្កដាដែលត្រូវបានបដិសេធ និងការតភ្ជាប់ legacy ដែលបានជ្រើសរើសដោយឯករាជ្យ ហើយបានចរចា 2025-06-18; គ្មាន credentials ឬការហៅឧបករណ៍ទេ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ប្រាំ `RemoteObservationTests` នៅក្នុងឈុតតេស្តការផ្លាស់ប្តូរ 25; មានតែ peers មូលដ្ឋាន និង frames ដែលបានរក្សាទុកប៉ុណ្ណោះ | ជោគជ័យ; មិនអះអាងថាមានការគាំទ្រពីចម្ងាយក្នុងខែកក្កដាទេ |
| §8 | ការគ្របដណ្តប់ | បានផ្គូផ្គងធាតុក្នុងបញ្ជីត្រួតពិនិត្យទាំងអស់ | មើល [ការគ្របដណ្តប់](#coverage-of-the-normative-checklist) | ដូចដែលបានរាយបញ្ជី | រួចរាល់ |
| §0.7 | ការណែនាំសម្រាប់អ្នករួមចំណែក | វិសាលភាព 00–12, តារាង SDK ដែលមានកាលបរិច្ឆេទ, ច្បាប់ supersession | [AGENTS.md](../AGENTS.md), [កំណត់ហេតុការផ្លាស់ប្តូរ](../changelog.md) | គ្មាន (អត្ថបទ) | រួចរាល់ |
| §10 | ការកែបញ្ហា Collection | Bare `pytest` នៅក្នុងម៉ូឌុល 05 ដំណើរការតែឈុតតេស្តរបស់ម៉ូឌុលប៉ុណ្ណោះ | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | បានឆ្លង 33 | ជោគជ័យ |

## និយមន័យ Roadmap នៃការបញ្ចប់

| ដំណាក់កាល | និយមន័យនៃការបញ្ចប់ | ស្ថានភាព |
| --- | --- | --- |
| ឥឡូវនេះ | មិនមានការអះអាងអំពី handshake ទូទៅ ឬការហៅលើកដំបូងនៅក្នុងផ្លូវរបស់អ្នកសិក្សាទេ | បានបំពេញ៖ បានសរសេរឡើងវិញនូវមេរៀន Inspector និង client; transcript រួមផ្ញើ `tools/list` លើកដំបូង |
| ឥឡូវនេះ | ការធ្វើតេស្ត cache បរាជ័យ ប្រសិនបើ keys ឆ្លងកាត់រវាង principals | បានបំពេញ៖ `test_caching.py` ការធ្វើតេស្ត partition និងការប្តូរ caller |
| ឥឡូវនេះ | CI បញ្ជាក់ច្បាស់ពីកំណែ upstream, revision និងសេណារីយ៉ូ; fixture អវិជ្ជមានធ្វើឱ្យ job បរាជ័យ | បានបំពេញ៖ `conformance.yml` កំណត់កំណែ, revision និងសំណុំតម្រូវការ; `broken_server.py` បរាជ័យ `sep-2575`. [ភស្តុតាង GitHub Actions](#observed-github-actions) នៅ revision ដែលបានបញ្ជាក់ |
| ឥឡូវនេះ | បានវាយតម្លៃ patch របស់ .NET | បានសម្រេច៖ បានពិនិត្យ 2.4.1 និងបានធ្វើបច្ចុប្បន្នភាព pins |
| បន្ទាប់ | បានចាប់យកស្ទ្រីមពីរដាច់ដោយឡែកពីគ្នា | បានសម្រេច៖ ឧបករណ៍កត់ត្រា wire 3.19 |
| បន្ទាប់ | Task មួយនៅតែមានបន្ទាប់ពី client ចាប់ផ្ដើមឡើងវិញ; Tasks មិនត្រូវបានប្រើទេ លុះត្រាតែបានជ្រើសរើសបើក | បានសម្រេច៖ `test_tasks.py` |
| បន្ទាប់ | បឋមកថា/បានផ្ទៀងផ្ទាត់ភាពស៊ីសង្វាក់គ្នានៃតួ និងអត្តសញ្ញាណ | បានសម្រេច៖ តេស្ត gateway |
| បន្ទាប់ | គ្មានតេស្តណាមួយត្រូវការព័ត៌មានសម្ងាត់សម្រាប់ production ទេ | ប្រើតែ issuers មូលដ្ឋាន peers តាម loopback និងទិន្នន័យដែលបានបង្កកប៉ុណ្ណោះ |
| ពេលក្រោយ | តារាងសមត្ថភាពដែលមានភស្តុតាង ឬមូលហេតុ UNVERIFIED សម្រាប់គ្រប់ក្រឡា | បានសម្រេច៖ [តារាងសមត្ថភាព](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| ពេលក្រោយ | ការសង្កេតពីចម្ងាយដែលមានកាលបរិច្ឆេទ | បានសម្រេចសម្រាប់ endpoint សាធារណៈរបស់ Learn៖ [កំណត់ត្រាដែលមានកាលបរិច្ឆេទ UTC និងការបង្កើតឡើងវិញ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) បែងចែកការសាកល្បងខែកក្កដាដែលមិនគាំទ្រតាមការរំពឹងទុកចេញពីកាតាឡុក 2025-06-18។ Foundry និង interactive hosts នៅតែជា UNVERIFIED |
| ពេលក្រោយ | ពិនិត្យឡើងវិញនូវផ្នែកបន្ថែម Beta និងគោលដៅខែមីនា ឆ្នាំ 2027 បន្ទាប់ពីការបោះពុម្ពផ្សាយ | ពន្យារពេលរហូតដល់មានកំណែ stable ដែលបានដាក់ tag ដូចតម្រូវការក្នុង brief |

### ការផ្ទៀងផ្ទាត់ឡើងវិញនូវលក្ខខណ្ឌទទួលយកការអនុវត្ត

ច្រកត្រួតពិនិត្យ smoke របស់ server ក្នុងដំណាក់កាល Now មិនមែនជាអនុសាសន៍ទាំងមូលនៃ §3 ទេ។ ការតាមដានបន្ថែម
ផ្ដល់ client SDK ដែលគិតគូរតាមសេណារីយ៉ូ សេណារីយ៉ូ client ទាំង 32 ដែលត្រូវការ
ការងារ CI ដាច់ដោយឡែកសម្រាប់ client និងលទ្ធផលដែលរក្សាទុក។ កម្រិតកំណត់នៃ
[ការអនុលោមតាមស្តង់ដារ](../.github/conformance/README.md#read-the-results-with-care)
នៅតែបែងចែកការគ្របដណ្ដប់ fixture ពេញលេញពី server canonical basket និង
សេណារីយ៉ូព័ត៌មានដែលមិនគាំទ្រពីករណីបរាជ័យដែលត្រូវការ។

ធាតុអនុវត្តដែលបើកចំហពីមុន ត្រូវបានផ្ទៀងផ្ទាត់ឡើងវិញធៀបនឹង commit របស់វា
និងភស្តុតាងនៃការប្រតិបត្តិ។ ការតាមដានការបកប្រែត្រូវបានដកចេញតាមសំណើរបស់អ្នកប្រើ
ព្រោះការបកប្រែត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ។

## សេចក្តីសម្រេច និងតម្លៃលំនាំដើមដែលនៅបើកចំហ

អ្នកថែទាំគួរតែបញ្ជាក់តម្លៃលំនាំដើមទាំងនេះ។

1. **ច្រកត្រួតពិនិត្យអន្តរប្រតិបត្តិការដែលត្រូវការ:** Python បូកនឹង TypeScript។ គោលដៅអនុលោមតាម canonical គឺ
   server Python របស់ lesson 3.17។
2. **ផ្នែកបន្ថែមដែលធានាថាមាន:** Apps (មានស្ថិរភាព) និង Tasks (Beta)។ អ្វីៗផ្សេងទៀតគឺ
   ជាជម្រើសបន្ថែម។
3. **ការដាក់ឱ្យប្រើប្រាស់លើ cloud ដែលមានការគិតថ្លៃ:** ជាជម្រើសបន្ថែមស្រេចចិត្ត មិនមែនជាលទ្ធផលដែលត្រូវវាយតម្លៃទេ។
4. **មិនមានការសន្យាសម្រាប់គ្រប់ក្រឡាទេ:** ដែនកំណត់ផ្នែកបន្ថែមរបស់ Java ចំណុចប្រុងប្រយ័ត្នទាំងពីរសម្រាប់ hosted
   និងម៉ូឌុល Go ដែលបាត់ ត្រូវបានរៀបរាប់ក្នុងតារាងសមត្ថភាព។
5. **កំណែ pin សម្រាប់អនុលោមតាមស្តង់ដារ:** brief បានកំណត់ v0.1.16 ដែលចេញមុនសំណុំតម្រូវការខែកក្កដា។ ច្រកត្រួតពិនិត្យកំណត់ pin
   សំណុំតម្រូវការ។ ច្រកត្រួតពិនិត្យកំណត់ pin `0.2.0-alpha.12` នៅ `c37eec8` ជាមួយ
   `--requirements 2026-07-28`។ ជំនួសវាដោយកំណែ stable ដំបូងដែល
   មានសំណុំតម្រូវការខែកក្កដា។

### កំណត់សម្គាល់សម្រាប់អ្នកថែទាំ

- TypeScript, C# និង Rust `Auto` ត្រឡប់ទៅប្រើ `initialize` បន្ទាប់ពី stdio
  `-32010`។ Labs ការពារការបន្ថយកម្រិតនេះ; ការការពារនេះជាការអនុវត្ត មិនមែនជា
  ច្បាប់ក្នុង spec ទេ។ មិនទាន់មានការដាក់សំណើបញ្ហាទៅគម្រោង upstream នៅឡើយទេ។
- ប្រូកស៊ី npm ខាងក្នុងបង្ហាញក្នុង URL របស់ `resolved` ឯកសារ lock មួយចំនួន។
- គំរូ Aspire និង Foundry នៅតែទាញកញ្ចប់ MCP ចាស់ជាងមកដោយប្រយោល។
- `openai==3.61.0` (pin Dependabot ពី upstream) មិនមាននៅលើម៉ាស៊ីន build ក្នុង
  mirror ទេ; មិនអាចបង្កើតការដំឡើង CI របស់ module 05 ឡើងវិញក្នុងមូលដ្ឋានបានទេ។
- markdownlint (ច្បាប់លំនាំដើម) មិនបង្ហាញការបំពានច្បាប់ថ្មីទេ បើធៀបនឹង commit មូលដ្ឋាន
  លើកលែងប្រវែងបន្ទាត់ (MD013 ដែលជាមូលដ្ឋានមានស្រាប់) និង MD034 មួយនៅក្នុង
  `08-BestPractices/tool-design/README.md`។ អ៊ីមែលដែលគ្មានអ្វីបន្ថែមនោះត្រូវបានរក្សាទុកដោយចេតនា៖
  `test_lesson_readme_lists_every_fixture_request` ពិនិត្យថា README
  មានសំណើ fixture នីមួយៗតាមពាក្យដើម។

## ធាតុ UNVERIFIED

| ធាតុ | មូលហេតុ |
| --- | --- |
| ការដំណើរការក្នុងមូលដ្ឋានលើ Windows ជាមួយ Python 3.13.17 | មានតែ 3.13.14 ប៉ុណ្ណោះដែលអាចប្រើបានក្នុងមូលដ្ឋាន; workflow លើ Linux ដែលបានសង្កេត ត្រូវបានកំណត់រចនាសម្ព័ន្ធសម្រាប់ 3.13.17 |
| ការស្ដារកញ្ចប់ពី npm និង PyPI សាធារណៈ | ការស្ដារកញ្ចប់ប្រើ mirror ខាងក្នុង |
| សេណារីយ៉ូព័ត៌មានក្នុងច្រកត្រួតពិនិត្យ client | ផ្នែកបន្ថែមចំនួនប្រាំពីរដែលមិនទាន់អនុវត្ត/ករណីក្រោយការចេញផ្សាយ ត្រូវបានរក្សាទុកជាករណីមិនគាំទ្រ មិនមែនដាក់ពិន្ទុសម្រាប់ខែកក្កដាទេ។ សេណារីយ៉ូដែលត្រូវការត្រូវបានសាកល្បង |
| Inspector 2.17.0 | ទាមទារវគ្គប្រើកម្មវិធីរុករកដែលមានអន្តរកម្ម |
| គោលការណ៍ APIM | មិនបានអនុវត្តទេ; ត្រូវការ gateway ដែលមានការគិតថ្លៃ |
| ការដាក់ឱ្យប្រើ ACA ពីរ replica | ជម្រើសបន្ថែមដែលមានការគិតថ្លៃ ស្រេចចិត្ត |
| Entra ឬ Okta ពិតប្រាកដ, SAML, browser flow PKCE | ប្រើតែ issuers មូលដ្ឋានប៉ុណ្ណោះ តាមការរចនា |
| គំរូ Rust ក្នុងមូលដ្ឋានលើ Windows ដែលត្រូវការ compiler C | គ្មាន compiler នៅលើម៉ាស៊ីនមូលដ្ឋានទេ; ការងារ CI គំរូរបស់វាបានជោគជ័យលើ Linux នៅកំណែដែលបានបញ្ជាក់ |
| ការរួមបញ្ចូល host របស់ AI Toolkit ក្នុង Module 10 | ការងារ CI គំរូ offline របស់វាបានជោគជ័យ; ប៉ុន្តែមិនបានសាកល្បង host AI Toolkit ពិតប្រាកដទេ |
| កំណែ hosted របស់ Foundry និងអន្តរប្រតិបត្តិការជាមួយ interactive host | ការសង្កេតពីចម្ងាយដែលមានកាលបរិច្ឆេទ គ្របដណ្ដប់តែ endpoint សាធារណៈរបស់ Learn និង client SDK របស់ Python ប៉ុណ្ណោះ; មិនបានប្រើ endpoint របស់ tenant, ព័ត៌មានសម្ងាត់ពិតប្រាកដ, Inspector ឬ VS Code ទេ |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` ពី peer ពិតប្រាកដ | ឈុតតេស្តប្រើ SDK ដោយផ្ទាល់; គ្មាន peer ដែលបានបង្កកណាមួយផ្ញើកំហុសទាំងនោះទេ ដូច្នេះ transport ក្លែងត្រូវបានប្រើសម្រាប់វា |
| លើសពី spec របស់ Tasks `ext-tasks@cc9aaac` | ផ្នែកបន្ថែម Beta អាចមានការផ្លាស់ប្ដូរ |
| Tasks របស់ TypeScript ឬ Rust; Rust 3.18; subscriptions ដែលមិនមែនជា Python | នៅក្រៅភាសាដែល brief តម្រូវ |

## ការតាមដានបន្ថែមសម្រាប់ការបកប្រែ

ដកចេញតាមសំណើរបស់អ្នកប្រើ៖ ការបកប្រែត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ។
មិនបានកែប្រែឯកសារដែលបានបកប្រែ ឬការកំណត់រចនាសម្ព័ន្ធការបកប្រែទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->