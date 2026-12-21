# Mooduli 07 valideerimistõendid

**Kontrollitud:** 2026-12-03. **Ulatus:** ingliskeelne lähtetekst ja uus kohalik Python
näidis asukohas `07-LessonsfromEarlyAdoption` ainult. See kirje ei tõenda
teiste moodulite, tõlgitud koopiate, väliste serverite ega tootmiskeskkonna juurutuste kohta midagi.

## Tulemus

Asendatud Pythoni server ja klient töötavad ametliku
`mcp==2.3.0` paketi põhjal. **Üheksa integratsioonitesti läbisid** pärast
fikseeritud otset sõltuvuste taastamist uues keskkonnas. Testid kasutavad tegelikke
stdio alamprotsesse ja tänapäevaseid päringuid toorvormingus, mitte SDK-d matkivat teeki.

Kolm äristsenaariumi on näitlikud. Varem väidetud klientide
tulemusi ja vastavuskinnitusi ei toetanud artiklites esitatud tõendid ning need
on eemaldatud. Tegelikud klienditulemused jäävad **KINNITAMATA**.

## Tõendid leidude ja asenduste kohta

Allpool olevad viited algallikatele on fikseeritud ülevaadatud lähteversiooni
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`juurde, mitte muutuva haru juurde.

| Leid | Algne tõendusmaterjal | Parandus ja tõendusmaterjal |
| --- | --- | --- |
| 07-01: allikata kasutajate ja arvuliste tulemuste väited | [Tugiteenuse tulemus](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) väidab, et kulud vähenevad 30% ja järjepidevus paraneb 45%; [finantstulemus](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) väidab, et juurutamine on 40% kiirem. Nende arvude juures pole uuringut, klientide omistust, andmestikku ega mõõtmismeetodit. | **KINNITAMATA**, tegemist pole mõõdetud tulemustega. [README.md](README.md) tähistab nüüd väljamõeldud stsenaariumid selgelt, säilitab nende valdkondlikud õppetunnid ning kirjeldab, kuidas tulemusi saaks mõõta. Asendusena ei esitata ühtegi tulemusnäitajat. |
| 07-02: Pythoni koodilõik pole käivitatav ametliku SDK näide | [Algsed impordid ja töötlejad](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) kasutavad `modelcontextprotocol.create_server`, `ServerConfig`ning määratlemata rakenduse töötlejaid. Ametliku SDK puhtas keskkonnas `find_spec("modelcontextprotocol")` imporditi edukalt. `None`; `mcp.server.mcpserver.MCPServer` imporditi edukalt. | Asendatud näidetega [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ja [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), mis põhinevad [ametlikul registreerimisnäitel](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), ning päris stdio-testidega. |
| 07-03: tervishoiu koodilõigul ja vastavuskinnitusel puudub käivitatav alus | [Algne C# koodilõik](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) kasutab `MCPHostClient`, `EncryptionLevel.Medical`ning `HIPAACompliantAuthProvider` ilma paketi/projekti teostuseta väidab see seejärel täielikku HIPAA nõuetele vastavust. | Asendatud käivitatud sünteetilise tervishoiu viitetööriistaga. Kliiniline kasulikkus ja nõuetele vastavus jäävad **KINNITAMATA**; kliinilist ega õiguslikku hinnangut ei tehtud. Eemaldatud koodilõigu kompileeritavuse kohta väidet ei esitata. |
| 07-04: finantskoodilõigul puudub käivitatav teostus | [Algne Java koodilõik](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) viitab `org.mcp`, `SOCCompliantAccessControl`ning rakenduspõhistele pakkujatele, mille kohta puuduvad lähtekood ja ehitusmanifest. | Asendatud MCP kaudu teostatava piiratud kümnendarvutusega. Testid hõlmavad tuntud tulemust, nulli/täieliku tõenäosuse ja taastumise korral, maksimaalset riskipositsiooni, poole sendi ümardamist ja vigast sisendit. Vana koodilõigu Java-kompileerimine on **KINNITAMATA**; selles moodulis polnud terviklikku Java projekti. |
| 07-05: rekonstrueeritud Playwrighti ja Azure'i näited pole väljaandja käivitatavad teostused | [Algne brauserikood](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) kasutab `createServer` pärit `modelcontextprotocol`; [Azure'i jaotis](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) kirjeldab hallatud majutust ja `mcp.microsoft.com/v1` kohandatud ressurssi ilma teostuseta. | Asendatud väljaandja lähtekoodi linkide ja konkreetsete katsepiiridega. The [Playwrighti lähtekood](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) tuvastab selle tegeliku paketi. The [Azure'i lähtekood](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) eristab teenusetööriistu kaugmajutusest. Kumbagi välist teostust ei käivitatud. |
| 07-06: häälestusjuhised sisaldavad sobimatuid pakette ja aegunud hostijuhiseid | [Algne tarnija juhend](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) suunab VS Code'i seadistuse aadressile `settings.json`; ridadel 278, 319 ja 338 on kasutusel vanad MarkItDowni, Playwrighti ja Dev Boxi paketinimed. | [Uuendatud juhend](microsoft-mcp-servers.md) viitab ajakohastele hostijuhistele ja fikseeritud väljaandja tõendusmaterjalile. Dokumenteeritud õiged identifikaatorid on Python `markitdown-mcp`, npm `@playwright/mcp`ja kataloogis loetletud `@microsoft/devbox-mcp`. Paigaldus jääb **KINNITAMATA**; fikseerimata üheklõpsukäsud eemaldati, mitte ei asendatud vaikselt teistega. |
| 07-07: vana Foundry käsk pole ajakohane teenusejuhis | [Algne Foundry häälestus](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) paigaldab eksperimentaalse Git-põhise teostuse. | The [väljaandja teade](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) märgib selle teabe selgesõnaliselt aegunuks ja suunab lugejad kaugvaatesse. Juhend säilitab nüüd selle eristuse. Eelvaate kättesaadavus ja protokolli tugi jäävad **KINNITAMATA**. |
| 07-08: väliste serverite kirjeldused liialdavad ühilduvuse ja tulemustega | [Algne ülevaade](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) väidab mõõtmisteta tegelikku mõju; [brauserianekdoot](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) väidab, et genereeritud test läbis esimesel käivitusel, kuid käivitatavat artefakti pole. | Iga välise integratsiooni puhul on nüüd selgesõnaliselt määratletud **KINNITAMATA** protokolli/käivitamise piir. Lähtekoodi kirjeldused pole avastamistulemused, turbesertifikaadid ega mõõdetud tootlikkust tõendav materjal. Kättesaamatu SQL-i ajaveebi omistus ja toetamata anekdoodid eemaldati. |

Need leiud puudutavad dokumentatsiooni ja näidiste korratavust. See kirje
ei avalda privaatset haavatavusteavet ega väida, et tegemist oleks ammendava
turbehindamisega.

## Allikad ja versioonikontrollid

The [spetsifikatsiooni uusima URL-i](https://modelcontextprotocol.io/specification/latest)
ümbersuunamine toimus aadressile `2026-07-28.md` selle ülevaatuse ajal. The
[versioonitud muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
määratleb olekuvabad päringud, avastamise, tulemuste metaandmed, vahemäluväljad ja
testides kasutatud veakoodide muudatused.

Ametliku Pythoni SDK silt `v2.3.0` lahendati GitHubi Git-viite API kaudu
järgmiseks sissekandeks `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Paigaldatud paketi versioon oli `2.3.0`. Registreerimise, viiba,
avastamise ja kasutuselevõtu lähtekoodi lingid on [näidise README-failis](samples/python/README.md).
Valdkonna näidisandmed ja valem on algupärane õppematerjalina loodud kood.

Väliste võimaluste kirjeldusi kontrolliti järgmiste väljaandjate allikate põhjal:

| Väljaandja hoidla | Ülevaadatud versioon | Allikas |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Kataloog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ja [Azure'i README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [aegumise teade](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Boxi, SQL-i ja Microsoft 365 Agents Toolkiti kirjeldused on omistatud
Microsofti kataloogile, mitte nende teostuste uurimisele.
Väidet, et mõni kümnest välisest integratsioonist oleks käivitatud, ei esitata.

## Kohalike kontrollide kordamine

Hoidla juurkaustast PowerShellis:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Salvestatud käivituse ajal asus virtuaalkeskkond seansi artefaktide
salvestusruumis, mitte hoidlas. Käskudes kasutati selle keskkonna Pythoni
käivitatava faili absoluutset teed; ülaltoodud suhtelise teega versioon on
samaväärne kaastöötaja töövoog.

| Kontroll | Täheldatud tulemus |
| --- | --- |
| Käivituskeskkond | Windows x64, CPython `3.13.17` |
| Sõltuvuste värske taastamine | Väljumiskood 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Väljumiskood 0; `No broken requirements found.` |
| Pythoni kompileerimine | Väljumiskood 0 |
| Pytest | Väljumiskood 0; `9 passed` |
| Dokumenteeritud klient | Väljumiskood 0; allpool toodud väljad tuvastati |
| Markdowni lintimine | Väljumiskood 0; CLI `0.24.2`, mootor `0.42.2` |

Kliendi tuvastatud väljad (katkend, mitte kogu väljund):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

The [integratsioonitestid](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) näitavad järgmist:

- Serverist avastati tegelikud võimalused, vahemällu salvestamine oli keelatud, seejärel kontrolliti tüübiga
  võimalusi, tööriistu, ressursse ja viipasid.
- Mõlemad tugiteemad ja inimese ülevaatuse markerid, fikseeritud tervishoiu näidisandmed
  ning `"12.00"` oodatud kahju tulemus.
- Viis finantsilist piirjuhtu, sealhulgas null/täieliku kahjupiiri korral, maksimaalne
  riskipositsioon ja poole sendi korral ülespoole ümardamine.
- Selgesõnalised vead tundmatu/puuduvate näidisargumentide ja neljateistkümne vigase
  finantsväärtuse korral, sealhulgas lõpmatud, negatiivsed, lubatud vahemikust väljas olevad,
  liigse täpsusega, valet tüüpi, teaduslikus tähistuses ja lõputühimärgiga sisendid.
- Puuduva ressursi JSON-RPC `-32602`.
- Täielik dokumenteeritud klient eraldi protsessina.
- Toor-stdio avastamine ja loendid **ilma lähtestamiseta**, nõutud tulemus
  ja vahemäluväljad, serveri identiteedi metaandmed ning toetamata versiooni `-32022`.

Toorpäringud ei sõltu kõrgtaseme kliendi serialiseerimisest.
See pole ammendav protokollile vastavuse testimine.

## Sõltumatu Inspector CLI kontroll

2026-12-03 teatas ametlik Inspector CLI versiooniks `2.17.0` ning
loetles edukalt uue serveri tööriistad ja kutsus neid režiimis **modern** .
Kirjutuskaitsega lähtekoodi väljavõtte kontrollitud versioon oli
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js-i versioon oli `v26.14.0`. See tõendab selle **lähtekoodist ehitatud CLI**,
kohta, mitte avaldatud npm-paketi, brauseriliidese ega Inspector-puu auditi kohta.

Mõlemad käivitused lõppesid veakoodita. `tools/list` tagastas kolm tööriista:
`lookup_support_article`, `get_training_case`, ja `estimate_demo_expected_loss`.
Kutse `estimate_demo_expected_loss` tagastas `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ja `formula_version="demo-el-v1"`.

Alltoodud käsud kasutavad sama Pythoni keskkonda mis eespool. Määra `$node` väärtuseks
Node'i käivitatava faili tee, `$inspector` lähtekoodist ehitatud versiooni
`clients\cli\build\index.js`väärtuseks ning `$artifacts` olemasoleva privaatse ajutise
kataloogi tee, mis sisaldab `inspector-client.json` koos `{}`-ga. Seadistus ja olek jäävad
sellesse ajutisse kataloogi, mitte teise kasutaja Inspectori seadistusse.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` säilitab kümnendsisendid stringidena, selle asemel et tugineda
võtme/väärtuse teisendamisele. Iga käsk käivitab oma stdio-serveri protsessi.
Salvestatud käivitus salvestas täielikud tulemuste JSON-failid koos vastavate
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ja
`module07-inspector-loss.stderr.log` seansi artefaktide salvestusruumi. Parsitud
tulemusi kontrolliti, et neid oleks täpselt kolme tööriista kohta ning et sünteetiline
oodatud kahju tulemus oleks `"12.00"`.

See lisab ainult kohaliku serveri kohta eri klientide tõendusmaterjali. See ei kontrolli
väliseid integratsioone, HTTP-d, kasutajaliidese töövooge ega protokolli täielikku vastavust.

## Piirangud ja jätkuv valideerimine

**KINNITAMATA:** HTTP-transport ja päised, OAuthi kaug/autentimine, pilve
juurutus, brauseri töövood, EHR-i/andmebaasiintegratsioonid, teenusepakkujate päringud,
kliiniline tõhusus, riskimudeli paikapidavus, nõuetele vastavus, väliste serverite
versioonid, mitte-Windowsi käivitamine ja muud käitusversioonid peale CPythoni
`3.13.17`. Kohalike näidisandmete testid ei nõudnud ega kasutanud neist ühtegi.

Sõltuvused on fikseeritud otseversioonidega, kuid täielik transitiivsete sõltuvuste lukufail puudub.
Pakettide tulevane kättesaadavus ja tulevased puhtad taastamised vajavad uut tõendusmaterjali.
Nende kontrollide läbimine ei tõenda tulevast ajakohasust ega ohutust.

Valideerimisleping koosneb `requirements-test.txt`-ist, eespool toodud pytesti
käsust ja dokumenteeritud kliendikäsust. See edastati
koordineerivale juur-CI omanikule; see ainult seda moodulit puudutav muudatus ei muuda juurtöövooge
ega väida, et need töövood oleks käitatud.

Ingliskeelsed muudatused, mis vajavad tavalist automaatset uuesti tõlkimist:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ja
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Ühtegi faili kataloogis `translations/` ega kataloogis `translated_images/` ei muudetud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->