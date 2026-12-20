# 07 modulio patvirtinimo įrodymai

**Patikrinta:** 2026-12-03. **Apimtis:** anglų kalbos šaltinis ir naujas vietinis Python
pavyzdys pagal `07-LessonsfromEarlyAdoption` tik. Šis įrašas nepatvirtina
kitų modulių, išverstų kopijų, išorinių serverių ar gamybinių diegimų.

## Rezultatas

Pakaitinis Python serveris ir klientas veikia su oficialiu
`mcp==2.3.0` paketu. **Devyni integravimo testai sėkmingai atlikti** atkūrus
prisegtas tiesiogines priklausomybes naujoje aplinkoje. Jie tikrina tikrus
stdio posistemės procesus ir neapdorotas šiuolaikines užklausas, o ne imituotą SDK.

Trys verslo scenarijai yra iliustraciniai. Anksčiau teigti klientų
rezultatai ir atitikties patikinimai nebuvo pagrįsti įrodymais
straipsniuose, todėl pašalinti. Tikrieji klientų rezultatai lieka **NEPATIKRINTI**.

## Išvadų ir pakeitimų įrodymai

Toliau pateiktos nuorodos į pirminius šaltinius prisegtos prie peržiūrėtos bazinės versijos,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`o ne prie nuolat kintančios šakos.

| Išvada | Pirminiai įrodymai | Sprendimas ir įrodymai |
| --- | --- | --- |
| 07-01: Nepagrįsti naudotojų ir skaitinių rezultatų teiginiai | [Palaikymo rezultatas](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) teigiama, kad išlaidos sumažėjo 30 %, o nuoseklumas pagerėjo 45 %; [finansų rezultatas](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) teigiama, kad diegimas tapo 40 % greitesnis. Prie šių skaičių nepateikiama jokio tyrimo, klientų nurodymo, duomenų rinkinio ar matavimo metodo. | **NEPATIKRINTA**, tai nėra išmatuoti rezultatai. [README.md](README.md) dabar nurodo, kad scenarijai išgalvoti, išsaugo jų srities pamokas ir apibrėžia, kaip būtų galima išmatuoti rezultatus. Jokių pakaitinių našumo skaičių nepateikiama. |
| 07-02: Python fragmentas nėra veikiantis oficialaus SDK pavyzdys | [Pradiniuose importuose ir apdorojimo funkcijose](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) naudojama `modelcontextprotocol.create_server`, `ServerConfig`, taip pat neapibrėžtos programos apdorojimo funkcijos. Švarioje oficialaus SDK aplinkoje `find_spec("modelcontextprotocol")` buvo `None`; `mcp.server.mcpserver.MCPServer` sėkmingai importuotas. | Pakeista į [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ir [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), pagrįstus [oficialiu registravimo pavyzdžiu](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), ir tikrais stdio testais. |
| 07-03: Sveikatos priežiūros fragmentas ir atitikties patikinimas neturi veikiančio pagrindo | [Pradiniame C# fragmente](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) naudojama `MCPHostClient`, `EncryptionLevel.Medical`, o `HIPAACompliantAuthProvider` be paketo/programos įgyvendinimo teigiama, kad visiškai laikomasi HIPAA reikalavimų. | Pakeista į įvykdytą sintetinį sveikatos priežiūros nuorodų įrankį. Klinikinis naudingumas ir atitiktis lieka **NEPATIKRINTI**; klinikinis ar teisinis vertinimas neatliktas. Netvirtinama, kad pašalintas fragmentas buvo sukompiliuotas. |
| 07-04: Finansų fragmentas neturi veikiančio įgyvendinimo | [Pradiniame Java fragmente](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) nurodomi `org.mcp`, `SOCCompliantAccessControl`ir konkrečiai programai skirti teikėjai, tačiau nepateikiamas nei šaltinio kodas, nei komponavimo manifestas. | Pakeista į apribotą dešimtainių skaičių aritmetiką per MCP. Testai apima žinomą rezultatą, nulį/visas tikimybes ir nuostolių susigrąžinimą, didžiausią riziką, pusės cento apvalinimą ir netinkamą įvestį. Seno fragmento Java kompiliavimas yra **NEPATIKRINTAS**; šiame modulyje nebuvo užbaigto Java projekto. |
| 07-05: Atkurti Playwright ir Azure pavyzdžiai nėra vykdomi leidėjo įgyvendinimai | [Pradiniame naršyklės kode](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) naudojama `createServer` iš `modelcontextprotocol`; [Azure skiltyje](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) aprašomas valdomasis priegloba ir `mcp.microsoft.com/v1` pasirinktinis išteklius be įgyvendinimo. | Pakeista į nuorodas į leidėjų šaltinius ir konkrečias eksperimentų ribas. Šaltinis [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) nurodo tikrąjį savo paketą. Šaltinis [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) atskiria paslaugų įrankius nuo nuotolinės prieglobos. Nė vienas išorinis įgyvendinimas nebuvo vykdomas. |
| 07-06: Sąrankos instrukcijose nurodyti nesutampantys paketai ir pasenusios prieglobos gairės | [Pradiniame tiekėjo vadove](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code konfigūracija nukreipiama į `settings.json`; 278, 319 ir 338 eilutėse įrašyti seni MarkItDown, Playwright ir Dev Box paketų pavadinimai. | [Pataisytame vadove](microsoft-mcp-servers.md) pateikiamos nuorodos į dabartines prieglobos gaires ir prisegtus leidėjų įrodymus. Teisingi dokumentuoti pavadinimai yra Python `markitdown-mcp`, npm `@playwright/mcp`ir kataloge nurodytas `@microsoft/devbox-mcp`. Įdiegimas lieka **NEPATIKRINTAS**; neprisegtos vieno paspaudimo komandos pašalintos, o ne tyliai pakeistos kitomis. |
| 07-07: Senoji Foundry komanda neatitinka dabartinių paslaugos gairių | [Pradinė Foundry sąranka](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) įdiegia eksperimentinį, Git pagrindu veikiantį įgyvendinimą. | Leidėjo [pranešime](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) aiškiai nurodoma, kad ši informacija pasenusi, ir skaitytojai nukreipiami į nuotolinę peržiūros versiją. Vadove šis skirtumas išsaugotas. Peržiūros versijos prieinamumas ir protokolo palaikymas lieka **NEPATIKRINTI**. |
| 07-08: Išorinių serverių aprašymai perdėtai apibūdina suderinamumą ir rezultatus | [Pradinėje apžvalgoje](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) teigiama apie poveikį realiame pasaulyje, nors nėra matavimų; [naršyklės anekdotiniame pasakojime](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) teigiama, kad sugeneruotas testas praėjo iš pirmo karto, tačiau nepateikiamas vykdomas artefaktas. | Dabar kiekvienai išorinei integracijai aiškiai nurodoma **NEPATIKRINTA** protokolo/vykdymo riba. Šaltinių aprašymai nėra atradimo rezultatai, saugumo sertifikatai ar išmatuoti produktyvumo įrodymai. Nepasiekiama SQL tinklaraščio autorystės nuoroda ir nepagrįsti anekdotiniai teiginiai pašalinti. |

Tai dokumentacijos ir pavyzdžių atkuriamumo išvados. Šiame įraše
neskelbiama nevieša informacija apie pažeidžiamumus ir neteigiama, kad atliktas išsamus
saugumo vertinimas.

## Šaltiniai ir versijų patikros

Nuoroda į [naujausią specifikaciją](https://modelcontextprotocol.io/specification/latest)
peržiūros metu nukreipė į `2026-07-28.md` . Versijuotame
[pakeitimų žurnale](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
apibrėžtos testuose naudojamos būsenos neturinčios užklausos, aptikimas, rezultatų metaduomenys, talpyklos laukai ir
klaidų kodų pakeitimai.

Oficialaus Python SDK žyma `v2.3.0` pagal GitHub Git nuorodų API
nukreipė į įrašą `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Įdiegto paketo versija buvo `2.3.0`. Registravimo, raginimų,
aptikimo ir pritaikymo šaltinių nuorodos pateiktos [pavyzdžio README](samples/python/README.md).
. Domeno fiktyvieji duomenys ir formulė yra originalus mokomasis kodas.

Išorinių galimybių aprašymai buvo patikrinti pagal šiuos leidėjų šaltinius:

| Leidėjo saugykla | Peržiūrėta versija | Šaltinis |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Katalogas](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ir [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Pranešimas apie nebenaudojimą](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL ir Microsoft 365 Agents Toolkit aprašymai priskiriami
Microsoft katalogui, o ne jų įgyvendinimų nagrinėjimui.
Netvirtinama, kad buvo paleista kuri nors iš dešimties išorinių integracijų.

## Vietinių patikrų atkūrimas

Iš saugyklos šakninio katalogo, naudojant PowerShell:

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

Užfiksuoto vykdymo metu virtualioji aplinka buvo patalpinta sesijos artefaktų
saugykloje, o ne įrašyta į saugyklą. Komandose naudotas absoliutus tos
aplinkos Python vykdomojo failo kelias; pirmiau pateikta santykinių kelių versija yra
lygiavertė bendraautoriams skirta darbo eiga.

| Patikra | Gautas rezultatas |
| --- | --- |
| Vykdymo aplinka | Windows x64, CPython `3.13.17` |
| Priklausomybių atkūrimas naujoje aplinkoje | Išeities kodas 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Išeities kodas 0; `No broken requirements found.` |
| Python kompiliavimas | Išeities kodas 0 |
| Pytest | Išeities kodas 0; `9 passed` |
| Dokumentuotas klientas | Išeities kodas 0; toliau pateikti stebėti laukai |
| Markdown analizė | Išeities kodas 0; CLI `0.24.2`, variklis `0.42.2` |

Stebėti kliento laukai (ištrauka, ne visa išvestis):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Šie [integravimo testai](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) patvirtina:

- Tikras serverio aptikimas išjungus talpyklą, po to – tipizuotos
  galimybių patikros, įrankiai, ištekliai ir raginimai.
- Abi palaikymo temos ir žmogaus peržiūros žymos, nekintamas sveikatos priežiūros fiktyviųjų duomenų įrašas
  ir `"12.00"` tikėtino nuostolio rezultatas.
- Penki finansinių ribinių atvejų testai, įskaitant nulį/ir viso nuostolio ribas, didžiausią
  riziką bei apvalinimą „pusė į viršų“, kai suma siekia pusę cento.
- Aiškios klaidos dėl nežinomo/ištekliaus, trūkstamų fiktyviųjų duomenų argumentų ir keturiolikos netinkamų
  finansinių reikšmių, įskaitant nebaigtines, neigiamas, už diapazono ribų esančias,
  per tikslias, netinkamo tipo, mokslinio užrašo ir reikšmes su galiniu naujos eilutės simboliu.
- Trūkstamo ištekliaus JSON-RPC `-32602`.
- Visas dokumentuotas klientas kaip atskiras procesas.
- Neapdorotas stdio aptikimas ir sąrašai **be inicijavimo**, privalomi rezultato
  ir talpyklos laukai, serverio tapatybės metaduomenys bei nepalaikomos versijos klaida. `-32022`.

Neapdorotos užklausos nepriklauso nuo aukšto lygio kliento serializavimo.
Tai nėra išsamus protokolo atitikties testavimas.

## Nepriklausoma Inspector CLI patikra

2026-12-03 oficialus Inspector CLI nurodė versiją `2.17.0` ir
sėkmingai išvardijo bei iškvietė naujo serverio įrankius **šiuolaikiniu** režimu.
Patikrinta tik skaitoma šaltinio kodo ištrauka, esanti
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js nurodė `v26.14.0`. Tai yra šio **iš šaltinio sukurto CLI**,
įrodymai, o ne paskelbto npm paketo, naršyklės sąsajos ar Inspector medžio auditas.

Abiejų iškvietimų išeities kodas buvo nulis. `tools/list` grąžino tris įrankius:
`lookup_support_article`, `get_training_case`, ir `estimate_demo_expected_loss`.
Iškvietus `estimate_demo_expected_loss` grąžinta `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ir `formula_version="demo-el-v1"`.

Toliau pateiktose komandose naudojama ta pati Python aplinka kaip anksčiau. Nustatykite `$node` į
Node vykdomojo failo kelią, `$inspector` į šaltinio versijos komponavimo
`clients\cli\build\index.js`kelią, o `$artifacts` – į esamą privačią laikinąją
direktoriją, kurioje yra `inspector-client.json` su `{}`. Konfigūracija ir būsena saugoma
toje laikinojoje direktorijoje, o ne kito naudotojo Inspector konfigūracijoje.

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

`--tool-args-json` dešimtaines įvestis išsaugo kaip eilutes, o ne pasikliauja
rakto/ir reikšmės tipų konvertavimu. Kiekviena komanda paleidžia atskirą stdio serverio procesą.
Užfiksuoto vykdymo metu išsaugoti visi JSON rezultatų failai ir atitinkami
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ir
`module07-inspector-loss.stderr.log` sesijos artefaktų saugykloje. Išanalizuoti
rezultatai patikrinti: juose yra tiksliai trys įrankiai ir sėkmingas sintetinis
tikėtino nuostolio rezultatas, lygus `"12.00"`.

Tai suteikia papildomų įrodymų apie vietinį serverį, naudojant kitą klientą. Tai nepatvirtina
išorinių integracijų, HTTP, sąsajos darbo eigų ar visiškos protokolo atitikties.

## Ribos ir tęstinis tikrinimas

**NEPATIKRINTA:** HTTP transportas ir antraštės, nuotolinis OAuth/autorizavimas, debesijos
diegimas, naršyklės darbo eigos, EHR/duomenų bazių integracijos, teikėjų iškvietimai,
klinikinis veiksmingumas, rizikos modelio tinkamumas, atitiktis, išorinių serverių
versijos, vykdymas ne Windows aplinkoje ir kitos nei CPython vykdymo aplinkos versijos
`3.13.17`. Nė vienas iš šių dalykų nebuvo būtinas vietinių fiktyviųjų duomenų testams ir nė vienas nebuvo juose tikrinamas.

Priklausomybės prisegtos tiesioginių versijų, bet tai nėra visas tranzityvinių priklausomybių užrakinimo failas.
Dėl būsimo paketų prieinamumo ir būsimų atkūrimų švarioje aplinkoje reikės naujų įrodymų.
Sėkmingos šios patikros negarantuoja, kad ateityje viskas bus naujausia ar saugu.

Patvirtinimo sutartį sudaro `requirements-test.txt`, pirmiau pateikta pytest
komanda ir dokumentuota kliento komanda. Ji pateikta
koordinuojančiam pagrindinio CI savininkui; šis tik modulio pakeitimas nekeičia pagrindinių darbo eigų
ir neteigiama, kad jos buvo vykdomos.

Anglų kalbos pakeitimams reikia įprasto automatinio vertimo iš naujo:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ir
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Kataloge `translations/` arba `translated_images/` esančių failų pakeitimų nebuvo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->