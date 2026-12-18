# លំហាត់ peer ចាស់ក្នុង Java

> មេរៀននេះផ្តោតលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

នេះគឺជាកំណែ Java នៃលំហាត់ peer ចាស់ និង/peer ទំនើបរបស់មេរៀន។ អ្នក
ភ្ជាប់
[MCP Java SDK 2.2.0 ផ្លូវការ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ទៅនឹង peer ដែលបានបង្កកដដែលៗ ដែល [ដំណោះស្រាយ Python](../python/README.md) ប្រើ
បន្ទាប់មកបញ្ជាក់ពីទិន្នន័យដែលបានបញ្ជូនតាមខ្សែថា តើកំណែពិធីការណាមួយបានដំណើរការ។ វាគ្របដណ្តប់តែលក្ខណៈពិសេសស្នូលប៉ុណ្ណោះ
មិនមានលំហាត់បន្ថែមសម្រាប់ Java ទេ។

Java SDK 2.2.0 មិនមានការត្រឡប់ទៅប្រើជំនាន់ចាស់ដោយស្វ័យប្រវត្តិទេ។ client ទំនើបរបស់វា
(`io.modelcontextprotocol.modern.client`) ប្រើតែ 2026-07-28 ប៉ុណ្ណោះ ហើយមិនដែល
ផ្ញើ `initialize`ទេ។ client ជំនាន់ចាស់របស់វា (`io.modelcontextprotocol.client`)
ប្រើកំណែឆ្នាំ 2025 ហើយចាប់ផ្តើមជានិច្ចដោយ `initialize`។ ទាំងពីរមិន
ប្តូរទៅប្រើមួយទៀតទេ។ ដូច្នេះ ដំណោះស្រាយនេះធ្វើឱ្យការបន្ថយកំណែក្លាយជាជម្រើសដែលត្រូវ
ជ្រើសរើសដោយចេតនា ហើយតេស្តបង្ហាញថា client ដែលទាមទារ 2026-07-28
នឹងបរាជ័យយ៉ាងច្បាស់លាស់នៅពេលជួប peer ចាស់ ជំនួសឱ្យការដំណើរការកំណែ 2025-11-25 ដោយស្ងាត់ៗ។

សូមអាន [មេរៀន](../../README.md) និង
[កាតផ្លាស់ប្តូរ Java](../../cards/java.md) ជាមុនសិន។ ឯកសារទាំងនោះពន្យល់អំពីច្បាប់ដែល
suite នេះពិនិត្យ។

## តម្រូវការជាមុន

- Temurin JDK 25 (បានពិនិត្យជាមួយ 25.0.5.1+2) និង Maven 3.9.x (បានពិនិត្យជាមួយ
  3.9.11).
- Python 3.10 ឬថ្មីជាងនេះនៅលើម៉ាស៊ីនរបស់អ្នក `PATH` ដូចជា `python`។ peer ប្រើតែ
  បណ្ណាល័យស្តង់ដារ Python ប៉ុណ្ណោះ ដូច្នេះអ្នកមិនចាំបាច់ដំឡើងអ្វីសម្រាប់វាទេ។ ប្រសិនបើ
  កម្មវិធីបកប្រែរបស់អ្នកមានឈ្មោះផ្សេង សូមកំណត់អថេរ `PYTHON` បរិស្ថាន ជាឧទាហរណ៍
  ដូចជា `$env:PYTHON = "python3"`.

គម្រោងកំណត់ជាក់លាក់នូវ `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 សម្រាប់កំណត់ហេតុ និង JUnit 6.1.3។

## ដំណើរការតេស្ត

ពីថតនេះ៖

```powershell
mvn -B -ntp verify
```

រំពឹងថានឹងឃើញ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` និង
`BUILD SUCCESS` ក្នុងរយៈពេលប្រហែល 20 វិនាទី។ តេស្តនីមួយៗចាប់ផ្តើមដំណើរការ peer ដាច់ដោយឡែក
ហើយបញ្ឈប់វានៅពេលតេស្តបញ្ចប់។ ដើម្បីដំណើរការ class មួយ សូមបន្ថែម
`-Dtest=SilentDowngradeTest`.

ការដំណើរការនេះក៏បង្ហាញបន្ទាត់កំណត់ហេតុ SDK មួយចំនួនដោយចេតនាផងដែរ។ ទាំងនេះជាអ្វីដែលរំពឹងទុក៖

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`៖ peer ចាស់បានឆ្លើយតបទៅនឹងការស្ទង់ដោយ `{}`.
- `Ignoring a malformed message from the server` និង
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer ដែលផ្ញើទិន្នន័យចៃដន្យ ដូចដែលបានឃើញដោយ transport ទំនើប ហើយបន្ទាប់មក transport ជំនាន់ចាស់។
- `Tool call result validation failed`៖ client ជំនាន់ចាស់បដិសេធ
  `--bad-output`.
- `MCP server process failed with code 1`៖ Windows រាយការណ៍កូដចេញនេះ
  នៅពេល client ជំនាន់ចាស់បញ្ឈប់ peer។

## របៀបដំណើរការរបស់ suite

suite នេះមិនរួមបញ្ចូល MCP server ទេ។ តេស្តចាប់ផ្តើម peer របស់ Python
ពី `../python` ដោយប្រើ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | អ្វីដែលវាជា |
| --- | --- |
| `auth_error_peer.py` | ម៉ាស៊ីនមេ stdio ដ៏តឹងរ៉ឹងសម្រាប់ 2026-07-28។ `get_forecast` ត្រូវការ `WEATHER_TOKEN=let-me-in`ឬវានឹងត្រឡប់ `-32010`។ វាឆ្លើយតប `initialize` ដោយប្រើ `-32022`។ បើមាន token នោះ វាជា peer ទំនើប។ |
| `legacy_peer.py` | ម៉ាស៊ីនមេ stdio ដែលបានបង្កកសម្រាប់ 2025-11-25។ `--discover-error` ជ្រើសរើសរបៀបឆ្លើយតប `server/discover`: `-32601`, `-32602`, `-32000`, `{}`ឬមិនឆ្លើយតប។ |
| `broken_peer.py` | peer ដែលមិនដំណើរការ ហើយស្ងាត់ ឬសរសេរទិន្នន័យចៃដន្យ។ |
| `http_peer.py` | ម៉ាស៊ីនមេ Streamable HTTP ដែលបានបង្កកសម្រាប់ 2025-11-25 ហើយឆ្លើយតប `server/discover` ដោយប្រើ 400, 401 ឬ 403។ |
<!-- markdownlint-enable MD013 -->

class ក្នុង `src/main/java/com/microsoft/mcp/sample/migration` អនុវត្តការងាររបស់
មន្ទីរពិសោធន៍៖

- `Negotiator` គឺជាគោលការណ៍នៃការតភ្ជាប់។ វាស្ទង់ដោយប្រើ `server/discover`
  តាមរយៈ client ទំនើប ហើយសម្រេចសម័យកាលតាមចម្លើយ។ វាប្តូរ
  ទៅ client ជំនាន់ចាស់ តែនៅពេល `Options.allowLegacy()` មានតម្លៃ true ប៉ុណ្ណោះ។
  `Options.strict()` មិនដែលប្តូរទៅប្រើជំនាន់ចាស់ទេ។
- `RecordingTransport` និង `RecordingLegacyTransport` រុំ transport ផ្ទាល់របស់ SDK ហើយកត់ត្រារាល់សារ JSON-RPC ក្នុង
  តែមួយ `WireTrace`.
- `RevisionProof.prove()` សម្រេចតាម trace តែមួយគត់ថាកំណែណាបានដំណើរការ។
  `requireModern()` បោះកំហុស `SilentDowngrade` លុះត្រាតែ trace បង្ហាញថាមាន
  ជោគជ័យ `server/discover` ហើយរាល់សំណើបន្ទាប់មាន `2026-07-28`
  នៅក្នុង `_meta`។ ប្រើវាជាការត្រួតពិនិត្យ CI។
- `Exercise.tryTool()` និង `tryResources()` ត្រឡប់ `Outcome`:
  `unsupported` នៅពេល peer មិនប្រកាសសមត្ថភាព ឬមិនរាយបញ្ជីឧបករណ៍
  (មិនមានអ្វីត្រូវបានផ្ញើទេ), `failed` នៅពេលសំណើមួយត្រូវបានផ្ញើចេញ ហើយបរាជ័យ ឬ `ok`.
- `NegotiationException` មាន subclass មួយសម្រាប់លទ្ធផលនីមួយៗនៃគោលការណ៍៖
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`និង `SilentDowngrade`។ តេស្តផ្ទៀងផ្ទាត់ប្រភេទ មិនមែនគ្រាន់តែ
  ថាមានអ្វីមួយបរាជ័យនោះទេ។

### របៀបកត់ត្រាទិន្នន័យតាមខ្សែ

client ទាំងពីររបស់ SDK ទទួលយក transport ដែលអ្នកបង្កើត ហើយបញ្ជូនចូល។ client ទំនើប
`McpClientTransport` មាន method មួយគឺ `exchange()`ដូច្នេះ `RecordingTransport`
កត់ត្រាសំណើនីមួយៗ មុនពេលបញ្ជូនសំណើទៅ transport ពិត ហើយ
កត់ត្រារាល់សារដែលត្រឡប់មកវិញ។ `RecordingLegacyTransport` ធ្វើ
ដូចគ្នាសម្រាប់ client ជំនាន់ចាស់ `sendMessage()` និង `connect()` method ទាំងនោះ។

សារទាំងអស់ដែល client ផ្ញើ ឆ្លងកាត់ wrapper ដូច្នេះបញ្ជី method ដែលបានផ្ញើ
គឺពេញលេញ។ នៅពេលតេស្តផ្ទៀងផ្ទាត់ថា client បានផ្ញើតែ
`server/discover`, `tools/list`និង `tools/call`ប៉ុណ្ណោះ នោះបញ្ជាក់ថាគ្មាន
`initialize` ត្រូវបានផ្ញើចេញទេ។ មិនចាំបាច់ឱ្យ peer សហការឡើយ។

## អ្វីដែលតេស្តនីមួយៗបញ្ជាក់

ឈ្មោះតេស្តត្រូវបានបង្ហាញជា `Class.method`។ class នីមួយៗត្រូវគ្នានឹង class របស់ Python
ក្នុង [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ដែលឈ្មោះបញ្ចប់ដោយ
`Tests` ជំនួសឱ្យ `Test`។ ឧទាហរណ៍ `StdioCompatibilityTest` ត្រូវគ្នានឹង
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| តេស្ត | អ្វីដែលវាបញ្ជាក់ | ច្បាប់ |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ចំពោះ peer ទំនើប client ដ៏តឹងរ៉ឹងចរចាបាន `2026-07-28`។ client ផ្ញើតែ `server/discover`, `tools/list`, `tools/call`ប៉ុណ្ណោះ ដូច្នេះគ្មាន `initialize`. `structuredContent` ត្រូវគ្នានឹង `outputSchema`ហើយ `requireModern()` ឆ្លងកាត់។ | client ដែលគាំទ្រទាំងពីរសម័យកាល "**គួរតែ** ស្ទង់ដោយប្រើ `server/discover` មុនពេលផ្ញើសំណើផ្សេងទៀតណាមួយ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | កំណែ `-32022` ដែលរាយបញ្ជី `2026-07-28` ធ្វើឱ្យ SDK ព្យាយាមម្តងទៀត `server/discover` ម្តង។ លទ្ធផលគឺទំនើប ដោយមិនប្តូរទៅជំនាន់ចាស់ ទោះបីអនុញ្ញាតឱ្យប្រើជំនាន់ចាស់ក៏ដោយ។ ប្រើ stub transport។ | client **គួរតែ** ជ្រើសរើសកំណែដែលភាគីទាំងពីរគាំទ្រ ពីបញ្ជី `supported` ហើយព្យាយាមសំណើម្តងទៀត" ([ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | កំណែ `-32022` ដែលរាយតែ `2099-01-01` បោះកំហុស `NoMutualVersion`ទោះបីអនុញ្ញាតឱ្យប្រើជំនាន់ចាស់ក៏ដោយ។ ប្រើ stub។ | ការគ្រប់គ្រងកំណែ៖ "ឬបង្ហាញកំហុសដល់អ្នកប្រើ ប្រសិនបើគ្មានកំណែដែលត្រូវគ្នា"; stdio៖ "កុំ **ប្តូរ** ទៅប្រើ `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ហើយ `-32021` បោះកំហុស `ModernPeer`។ ប្រើ stub។ | "កំហុស JSON-RPC ទំនើបដែលត្រូវបានស្គាល់ ... កំណត់អត្តសញ្ញាណម៉ាស៊ីនមេទំនើប" ([ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`និង `{}` ទាំងអស់ប្តូរទៅប្រើ `initialize` នៅពេល `2025-11-25` អនុញ្ញាតឱ្យប្រើជំនាន់ចាស់។ trace គឺ `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ហើយ `requireModern()` បដិសេធវាថាជា `legacy`. | ការប្តូរទៅប្រើជំនាន់ចាស់ **មិនត្រូវ** ផ្អែកលើកូដកំហុសជាក់លាក់តែមួយទេ" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | បើគ្មានចម្លើយក្នុងរយៈពេលកំណត់សម្រាប់ការស្ទង់ 1 វិនាទី នោះនឹងប្តូរទៅប្រើជំនាន់ចាស់នៅពេលអនុញ្ញាត។ client ដ៏តឹងរ៉ឹងបោះកំហុស `DowngradeRefused` ("គ្មានចម្លើយចំពោះការស្វែងរក/ម៉ាស៊ីនមេក្នុងរយៈពេល 1 វិនាទី") ជំនួសវិញ។ | "មិនឆ្លើយតបក្នុងរយៈពេលសមស្រប៖ ម៉ាស៊ីនមេគឺជាជំនាន់ចាស់" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | peer ដែលស្ងាត់ ឬផ្ញើទិន្នន័យចៃដន្យ បោះកំហុស `PeerUnavailable` ក្នុងរយៈពេល 7 វិនាទី ទោះបីបានប្តូរទៅប្រើជំនាន់ចាស់រួចក៏ដោយ។ trace នៅតែ `unproven`. | ការអនុវត្តល្អ៖ កំណត់ព្រំដែនពេលរង់ចាំទាំងអស់ |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | client ដ៏តឹងរ៉ឹងនៅពេលប្រើជាមួយ `legacy_peer` (`-32601` និង `-32000`) បោះកំហុស `DowngradeRefused` ដោយមានសារថា "ការស្វែងរកម៉ាស៊ីនមេ/បានបរាជ័យដោយ -32601 (រកមិនឃើញ method)។ peer អាចជាម៉ាស៊ីនមេ 2025-11-25 ប៉ុន្តែ client នេះទាមទារ 2026-07-28 ហើយនឹងមិនប្តូរទៅប្រើជំនាន់ចាស់ដើម្បី initialize ទេ។ មានតែ `server/discover` ប៉ុណ្ណោះដែលត្រូវបានផ្ញើចេញ។ | client ទំនើបប្រើជាមួយម៉ាស៊ីនមេជំនាន់ចាស់៖ "នៅលើ stdio client **គួរតែ** ផ្ញើ `server/discover` ជាមុនសិន ដើម្បីឱ្យបរាជ័យបានច្បាស់លាស់។ បន្ទាប់មក client បង្ហាញកំហុសដែលអាចអនុវត្តតាមបានដល់អ្នកប្រើ" ([ការគ្រប់គ្រងកំណែ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | client ទំនើបធម្មតាដែលមិនមានការស្ទង់ ផ្ញើ `tools/call` ទៅកាន់ `legacy_peer`។ peer ដំណើរការវាក្រោមច្បាប់ឆ្នាំ 2025 ហើយ SDK ត្រឡប់ការព្យាករណ៍មកវិញដោយគ្មានកំហុស។ មានតែ `requireModern()` ប៉ុណ្ណោះដែលកត់សម្គាល់ថា៖ "trace បង្ហាញថាមិនទាន់បានបញ្ជាក់៖ សំណើត្រូវបានឆ្លើយតប ប៉ុន្តែគ្មានការចាប់ដៃ ឬការស្វែងរកណាមួយជោគជ័យទេ"។ | "ការស្ទង់នៅតែជា **ការណែនាំ**: ម៉ាស៊ីនមេចាស់មួយចំនួន ... នឹងដំណើរការ method ដែលមិនច្បាស់ថាជាកម្មសិទ្ធិនៃសម័យណាមួយ (ដូចជា `tools/call`) ក្រោមន័យនៃកំណែជំនាន់ចាស់" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | client ជំនាន់ចាស់របស់ SDK ផ្ញើ `initialize` និង `notifications/initialized` ហើយទទួលបាន `2025-11-25`។ អ្នកទទួលបានកំណែ 2025 តែពេលជ្រើសរើស package នោះប៉ុណ្ណោះ។ `requireModern()` នៅតែបដិសេធ trace ថាជា `legacy`. | ការអនុវត្តល្អ៖ ធ្វើឱ្យការបន្ថយកំណែជាជម្រើសដែលអាចមើលឃើញ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | trace ដែលទាំង `server/discover` និង `initialize` ជោគជ័យ បញ្ជាក់ថា `conflict`ហើយ `requireModern()` បដិសេធវា។ | ការអនុវត្តល្អ៖ ឧបករណ៍ពិនិត្យ trace របស់មន្ទីរពិសោធន៍ |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` លើការស្ទង់ (`--guard-discover`) បោះកំហុស `PermissionDenied`ទោះបីអនុញ្ញាតឱ្យប្រើជំនាន់ចាស់ក៏ដោយ។ | ការចាកចេញដោយចេតនារបស់មន្ទីរពិសោធន៍ពីអត្ថន័យតាមព្យញ្ជនៈនៃសេចក្តីបញ្ជាក់ សូមមើល [សម្រេចថាពេលណាត្រូវប្តូរទៅប្រើជំនាន់ចាស់](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | បើគ្មាន token នោះ សម័យកាលនៅតែជាកំណែទំនើប ហើយ `get_forecast` គឺ `failed` ជាមួយសារ "JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN". `requireModern()` នៅតែឆ្លងកាត់។ | ការអនុវត្តល្អ៖ កែសម្រួលព័ត៌មានសម្គាល់ខ្លួន កុំបន្ថយកំណែ |
| `PermissionTest.http401And403NeverTriggerDowngrade` | ការស្ទង់ដែលបានឆ្លើយតប HTTP 401 និង 403 បោះកំហុស `PermissionDenied`ហើយមានតែ `server/discover` ប៉ុណ្ណោះដែលត្រូវបានផ្ញើចេញ។ SDK រក្សាទុក `McpHttpStatusException` សំណើ `WWW-Authenticate` challenge (`resource_metadata=` ឬ `insufficient_scope`). | ការអនុវត្តល្អ៖ 401 និង 403 កើតចេញពី [ការផ្ទៀងផ្ទាត់សិទ្ធិ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)មិនមែនពីការគ្រប់គ្រងកំណែទេ |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ចម្លើយ 400 ទទេធ្វើឱ្យ strict client បោះកំហុស `DowngradeRefused`. នៅពេលអនុញ្ញាត legacy client HTTP ចាស់នឹងប្តូរទៅប្រើនៅ URL ដដែល ហើយ `get_forecast` ដំណើរការដោយគ្មានព័ត៌មានសម្គាល់អត្តសញ្ញាណទាំងស្រុង។ ហេតុនេះហើយបានជាការប្តូរទៅ fallback ត្រូវបើកដោយជម្រើស។ | "នៅលើ `400 Bad Request`, client **SHOULD** ពិនិត្យ body នៃ response មុនពេលប្តូរទៅ fallback"; "ប្រសិនបើ body ទទេ ឬមិនមែនជា modern JSON-RPC error ដែលទទួលស្គាល់ សូមប្តូរទៅប្រើ `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | ត្រឹមត្រូវ `structuredContent` គឺ `ok` ក្នុងសម័យទាំងពីរ។ | ម៉ាស៊ីនមេ **MUST** ផ្តល់លទ្ធផលដែលមានរចនាសម្ព័ន្ធ និងអនុលោមតាម schema នេះ" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ចំពោះ `--bad-output`, client ទំនើបនឹងត្រឡប់មាតិកាមិនត្រឹមត្រូវដោយមិនបានពិនិត្យ ដូច្នេះវា `Exercise` ផ្ទៀងផ្ទាត់វា ហើយរាយការណ៍ថា `failed` ("មាតិកាដែលមានរចនាសម្ព័ន្ធមិនត្រឹមត្រូវ៖ ..."). Legacy client បដិសេធវាដោយខ្លួនឯង ("ការផ្ទៀងផ្ទាត់លទ្ធផលនៃការហៅ tool បានបរាជ័យ"). មាតិកាមិនត្រឹមត្រូវមាននៅក្នុងទិន្នន័យដែលបានបញ្ជូន ដូច្នេះ tool ពិតជាបានដំណើរការ។ | "Clients **SHOULD** ផ្ទៀងផ្ទាត់លទ្ធផលដែលមានរចនាសម្ព័ន្ធធៀបនឹង schema នេះ" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | ក្នុងសម័យទាំងពីរ `resources` និង `get_alerts` tool `unsupported`។ បន្ទាប់ពីតភ្ជាប់ សំណើតែមួយគត់ដែលបានផ្ញើគឺ `tools/list`; ទាំង `resources/list` និង `tools/call` មិនត្រូវបានផ្ញើចេញទេ។ | ការអនុវត្ត៖ ករណីមិនគាំទ្រ និងបរាជ័យត្រូវការដំណោះស្រាយផ្សេងគ្នា; សូមមើល [មិនគាំទ្រ មិនមែនមានន័យថាបរាជ័យទេ](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | កម្មវិធីត្រួតពិនិត្យ trace របស់ Java យល់ស្របនឹងរបស់ Python លើ transcript ដែលមាននៅក្នុង `../python/traces`: `before` គឺ `legacy` នៅ `2025-11-25`, `after` ឆ្លងកាត់ `requireModern()` ដោយគ្មាន `initialize`ហើយ `fallback` គឺ `legacy` បន្ទាប់ពី `-32601` ការឆ្លើយតបចំពោះ probe។ | ការអនុវត្ត៖ ពិនិត្យភាសានីមួយៗដោយប្រើ transcript តែមួយ |
<!-- markdownlint-enable MD013 -->

## ឥរិយាបថ SDK ដែលបានសង្កេតឃើញ

លទ្ធផលទាំងនេះបានមកពីការដំណើរការតេស្តនៅថ្ងៃទី 2026-12-05 ដោយប្រើ Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 និង Python 3.13.14 នៅលើ Windows។

- **គ្មាន fallback ដោយស្វ័យប្រវត្តិ.** client ទំនើបមិនដែលផ្ញើ `initialize`ទេ ហើយ
  អ្នកមិនអាចប្តូរបញ្ជី version របស់វាបានទេ៖ method របស់ `protocolVersions()` builder
  មានសិទ្ធិប្រើតែក្នុង package ប៉ុណ្ណោះ (`McpClient.java` L165)ហើយបញ្ជីនេះកំណត់លំនាំដើមជា
  `[2026-07-28]` (L91). Legacy client តែងតែផ្ញើ `initialize`។ ដើម្បី
  គាំទ្រសម័យទាំងពីរ កូដរបស់អ្នកជាអ្នកជ្រើសរើស client ដូចដែល `Negotiator` ក៏ធ្វើដែរ។
- **គ្មាន probe ដោយស្វ័យប្រវត្តិ.** client ទំនើបហៅ `server/discover` តែពេល
  អ្នកហៅ `discover()`ប៉ុណ្ណោះ។ បើគ្មានវា ការហៅទៅ peer ចាស់អាចជោគជ័យ
  ដោយស្ងាត់ៗ ដូចដែល `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` បង្ហាញ។
- **អវត្តមាននៃ `resultType` ត្រូវរាប់ជា `complete`.** response ឆ្នាំ 2025 មិនមាន
  `resultType`ទេ ហើយ client ទំនើបទទួលយកវា។
  [README របស់មេរៀន Java 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  ពិពណ៌នាអំពីចន្លោះប្រហោងដូចគ្នា។
- **ចម្លើយ `{}` មួយត្រូវបានឌិកូដជា `DiscoverResult`.** SDK បំពេញតម្លៃលំនាំដើម
  ហើយកត់ត្រាការព្រមាន។ `Negotiator` ពិនិត្យ response ដើមរក
  `supportedVersions`ដូច្នេះ `{}` ត្រូវរាប់ថាជា legacy។
- **client ទំនើបមិនពិនិត្យ `outputSchema`.** `Exercise` ផ្ទៀងផ្ទាត់
  `structuredContent` ដោយប្រើ `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy client ពិនិត្យ `outputSchema`** នៅពេលអ្នកបើក
  `enableCallToolSchemaCaching(true)`។ បន្ទាប់មកវាបោះកំហុស
  `IllegalArgumentException` ("ការផ្ទៀងផ្ទាត់លទ្ធផលនៃការហៅ tool បានបរាជ័យ")។ នៅពេល
  បើក caching វាក៏ផ្ញើ `tools/list` នៅក្នុង `initialize()`ផងដែរ ដែលជាមូលហេតុដែល
  trace នៃ fallback បញ្ចប់ដោយ `tools/list`.
- **`-32022` ត្រូវបានសាកល្បងម្ដងទៀត** ដោយប្រើ version ដំបូងក្នុងចំណោម version របស់ client ដែល
  បញ្ជីរបស់ error `supported` មាន។ បើមិនដូច្នោះទេ client បោះកំហុស
  `McpException`. `-32021` មកដល់ជា `McpMissingClientCapabilityException`,
  subclass នៃ `McpException`.
- **កំហុស HTTP រក្សាព័ត៌មានលម្អិតរបស់វា.** `McpHttpStatusException` មាន
  `statusCode()`, `headers()`ហើយ `body()`ដូច្នេះអ្នកអាចអាន
  `WWW-Authenticate` challenge ហើយចាប់ផ្តើមលំហូរផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។
- **stdio transport ទំនើបបោះចោលបន្ទាត់ដែលមិនមែនជា JSON-RPC**, ដូច្នេះ peer ដែល
  បញ្ជូនទិន្នន័យឥតបានការ មើលទៅដូច peer ស្ងាត់មួយ៖ probe បញ្ចប់ដោយ
  `McpTimeoutException`.
- **stdio fallback ចាប់ផ្តើម peer ឡើងវិញ.** client ទាំងពីរមិនប្រើ
  transport ដូចគ្នាទេ ដូច្នេះ legacy client ចាប់ផ្តើម process ថ្មី។ តាមរយៈ HTTP វា
  ប្រើ URL ដដែលឡើងវិញ។

## អ្វីដែលរំពឹងថាមិនគាំទ្រ

ទាំងនេះជាអ្វីដែល Java SDK 2.2.0 មិនផ្តល់ជូន។ តេស្តចាត់ទុកវាជា
អ្វីដែលរំពឹងទុក មិនមែនជាការបរាជ័យទេ៖

- **របៀប dual-era ដោយស្វ័យប្រវត្តិ.** របស់ Python `mode="auto"` និងរបស់ TypeScript
  `versionNegotiation: { mode: 'auto' }` មិនមានសមមូលនៅក្នុង Java ទេ;
  ភស្តុតាងមាននៅក្នុង [ឥរិយាបថ SDK ដែលបានសង្កេតឃើញ](#observed-sdk-behavior)។ ដូច្នេះ
  របស់ Python `test_sdk_auto_mode_downgrades_on_a_bare_401` មិនមាននៅក្នុង Java ទេ
  វាមិនមានជម្រើសស្វ័យប្រវត្តិសម្រាប់បន្ថយកម្រិតទេ។
- **ការជ្រើសរើស protocol version នៅលើ client ទំនើប.**
- **ការផ្ទៀងផ្ទាត់ output schema នៅលើ client ទំនើប.** `Exercise` ធ្វើវា។
- **ការបដិសេធករណីអវត្តមាននៃ `resultType`.** លទ្ធផលដែលបានឌិកូដមិនបញ្ជាក់ថា
  តើ field នោះអវត្តមានឬអត់ទេ ដូច្នេះ trace guard គឺជាការត្រួតពិនិត្យតែមួយគត់។
- **ផ្នែកបន្ថែម រួមទាំង Tasks.** សូមមើល
  [កាត](../../cards/java.md#tier-and-extensions).

## SDK ផ្លូវការ មិនមែន LangChain4j ទេ

ឈុតតេស្តនេះប្រើ `io.modelcontextprotocol.sdk:mcp`ដែលជា Java SDK ផ្លូវការនៅលើ
បញ្ជី [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j មិនមែនជា
MCP SDK ផ្លូវការទេ ហើយឧទាហរណ៍ LangChain4j មិនបង្ហាញពីការអនុលោមតាមស្តង់ដារ 2026-07-28 ទេ
។ Spring AI 2.1.0 ត្រូវបានបង្កើតឡើងលើ SDK ផ្លូវការ ប៉ុន្តែវានៅតែប្រើ protocol
legacy លុះត្រាតែអ្នកកំណត់ `protocol: MODERN`; សូមមើល
[កាត](../../cards/java.md#choose-the-library).

## មិនទាន់បានផ្ទៀងផ្ទាត់

- **CI គំរូ.** ថតត្រូវបានចុះបញ្ជីនៅក្នុង `.github/samples.json`ហើយ
  `python .github/scripts/samples_ci.py --run` បានឆ្លងកាត់ក្នុងមូលដ្ឋាន (តេស្ត 19).
  វាមិនទាន់ត្រូវបានដំណើរការនៅក្នុង GitHub Actions ទេ។ ការងារ Maven ត្រូវការ Python នៅលើ
  runner ដើម្បីចាប់ផ្តើម peer។
- **macOS និង Linux.** បានដំណើរការតែ Windows ប៉ុណ្ណោះ។ peer និង timeout មិន
  អាស្រ័យលើប្រព័ន្ធប្រតិបត្តិការទេ ប៉ុន្តែបន្ទាត់ក្នុង log អាចខុសគ្នា។
- **Spring AI `protocol: MODERN`.** ឈុតតេស្តនេះប្រើ SDK ដោយផ្ទាល់។
- **`-32022`, `-32020`ហើយ `-32021` ពី peer ពិតប្រាកដ.** គ្មាន peer ដែលបានថតទុកជាមុនណាមួយផ្ញើ
  វាទេ ដូច្នេះតេស្តទាំងនេះប្រើ stub transport។
- **HTTP 5xx, 405, 3xx និង HTTP timeout.** `Negotiator` ចាត់ទុកវាជា
  ការដាច់សេវា (`PeerUnavailable`)ប៉ុន្តែគ្មាន peer ដែលបានថតទុកជាមុនណាមួយផ្ញើវាទេ ដូច្នេះគ្មានតេស្តណា
  គ្របដណ្តប់លើវាទេ។
- **បន្ទាត់ទិន្នន័យឥតបានការនៅក្នុង trace.** stdio transport ទំនើបបោះចោលវា
  មុនពេល `RecordingTransport` វាឃើញវា ដូច្នេះ trace មិនអាចបង្ហាញវាបានទេ។
- **`modern_peer.py`.** វាត្រូវការ Python SDK។ ឈុតតេស្តនេះប្រើ
  បណ្ណាល័យស្តង់ដារ `auth_error_peer.py` ដោយប្រើ token ជា peer ទំនើប ដូច្នេះ
  អ្នកមិនចាំបាច់ដំឡើងអ្វីសម្រាប់ Python ទេ។
- **ការត្រួតពិនិត្យផ្សេងទៀតរបស់ Python.** `RegistrationTests` ពិនិត្យ
  `x-mcp-header` ការចុះបញ្ជីរបស់ Python server និង
  `test_fresh_captures_match_the_committed_traces` ថត transcript ឡើងវិញ
  ដោយប្រើ Python SDK។ ឈុតតេស្តនេះសាកល្បងតែ client ប៉ុណ្ណោះ ហើយមិនមានទាំងពីរនោះទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->