# Patvirtinimo įrodymai

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Patvirtinimo data: **2026-12-03 UTC**. Aplinka: Windows x64, izoliuota
**CPython 3.13.17** virtualioji aplinka, oficialus **mcp 2.3.0**.

## Pakartoti patikras

Iš `11-MCPServerHandsOnLabs/solution`, naudokite:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtualioji aplinka buvo sukurta naudojant pasirinktą CPython 3.13.17
interpretatorių. Priklausomybės sėkmingai įdiegtos naudojant įprastą pip ir
sertifikatų tikrinimą, nes nepavyko užmegzti TLS ryšio su uv atsisiuntimo serveriu.
Nenaudoti jokie visuotiniai paketai ar TLS tikrinimo apėjimo vėliavėlės.

## Gauti įrodymai

| Patikra | Rezultatas ir ribos |
| --- | --- |
| Priklausomybių atkūrimas | PAVYKO naujoje izoliuotoje aplinkoje, naudojant prisegtus reikalavimus |
| Numatytasis pytest testų rinkinys | PAVYKO: **39 išlaikyti, 1 praleistas**, įspėjimus traktuojant kaip klaidas (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK nebėra pasenusių API įspėjimų |
| Priklausomybių nuoseklumas | PAVYKO: `python -m pip check` nerasta netinkamų reikalavimų |
| Python kompiliavimas | PAVYKO: vykdymo aplinkos šaltinio failai ir testai sukompiliuoti |
| Markdown sintaksės tikrinimas | PAVYKO: markdownlint-cli2 0.24.2, 17 Markdown failų, klaidų nėra; ilgos lentelės/kodo eilutėms netaikomi modulio aprėpties konfigūracijos apribojimai |
| PowerShell pavyzdžiai | PAVYKO: visi PowerShell blokai išanalizuoti savuoju PowerShell analizatoriumi; išorinės komandos nebuvo vykdomos vien dėl to, kad jas pavyko išanalizuoti |
| Oficialus SDK įrankių maršrutizavimas | PAVYKO su visais penkiais įrankiais, abiem paieškos režimais, tikrinimu, uždraustomis saugyklomis, atšaukimo ir priklausomybių klaidų atvejais; aiškus protokolo aptikimas patikrina, ar/priimamas serverio atsakymas ir patvirtinama pasirinkta versija |
| Stdio JSON-RPC | PAVYKO: aptikimas, privalomi rezultatų tipai, nepalaikomos versijos klaida `-32022`, trūkstamo ištekliaus klaida `-32602`, MRTR, operatoriaus žurnalai stderr sraute ir jokio protokolo pranešimo apie žurnalą net tada, kai pateikiama `logLevel` reikšmė |
| Duomenų bazės riba | PAVYKO naudojant įterptą telkinį: konkrečiai transakcijai nustatomas nuomininko kontekstas, SQL reikšmės susiejamos parametrais, atliekamas atšaukimas/klaidų ir atšaukimo atveju ištekliai atlaisvinami |
| Teikėjo riba | PAVYKO naudojant tikrą HTTP klientą ir įterptą transportą: diegimas, aprėptis, užklausos turinys, vektorių tikrinimas ir užmaskuotos klaidos |
| Dokumentų pavyzdžiai | Python šaltinio kodo ištraukos ir SQL/konfigūracijos sintaksės/formos patikros vykdomos numatytajame pytest testų rinkinyje; tai nėra išorinių paslaugų vykdymas |
| Inspector 2.17.0 | PAVYKO: šiuolaikinis `tools/list` ir `tools/call` visiems penkiems įrankiams, naudojant tikrą stdio programos/maršrutizatorių su tik testams skirtomis išorinėmis priklausomybėmis |

Inspector buvo sukurtas iš oficialaus 2.17.0 leidimo šaltinio, esančio
`2069a1a4d8c777360621f4c90c04017012bd5fae`, naudojant Node.js **26.14.0**.
Tai yra **sąveikumo įrodymai, gauti sukūrus iš šaltinio**, o ne teiginys, kad buvo įdiegtas
paskelbtas npm artefaktas. CLI iškvietimui naudotas programos Python
interpretatorius ir
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, ir
`--connect-timeout 15000`. Tada buvo iškviestas kiekvienas įrankis su `--method tools/call`,
jo `--tool-name`ir aiškiu `--tool-args-json`.

SDK pažymi savo žurnalų pranešimų pagalbinę funkciją kaip pasenusią (SEP-2577). Programa
jos nebenaudoja: ataskaitų įrankis užregistruoja nuasmenintą eilučių skaičių
naudodamas Python `logging` modulį stderr sraute. Prieš šį pakeitimą testų rinkinys
išvesdavo keturis `MCPDeprecationWarning` pagalbinės funkcijos iškvietimo pranešimus; dabar,
įspėjimus traktuojant kaip klaidas, testai sėkmingai baigiami. Stdio protokolo testas patvirtina,
kad `notifications/message` neišsiunčiamas net tada, kai užklausoje pateikiama
`io.modelcontextprotocol/logLevel`, kad stderr eilutė rodoma ir kad nėra
nuolatinio žurnalų lygio pakeitimo.

### 2026-12-04 atliktas pakartotinis žurnalų pakeitimo patvirtinimas

Testų rinkinys pakartotinai paleistas 2026-12-04 UTC naudojant CPython 3.13.17, o prisegta versija
`mcp 2.3.0`. `httpx2` buvo išspręsta į **2.16.2** o ne į prisegtą
**2.17.0**: pasiekiamos paketų saugyklos versija buvo 2.16.2, o PyPI failo
serveryje iš šio kompiuterio nepavyko užmegzti TLS ryšio. `mcp 2.3.0` reikalauja tik
`httpx2>=2.10.0`tačiau tiksli versija **2.17.0 ČIA NEPATVIRTINTA** Nenaudotos
TLS tikrinimo apėjimo vėliavėlės ar visuotiniai diegimai. Inspector **nebuvo** paleistas pakartotinai dėl
šio žurnalų pakeitimo; Inspector įrodymai pateikti anksčiau.

## Fiksuoto režimo aptikimo regresija

SDK 2.3.0 iš anksto įkelia sintetinį aptikimą, skirtą `Client(mode="2026-07-28")`;
`session.discover()` gali jį grąžinti neišsiųsdamas užklausos. Pavyzdys ir
protokolo testai dabar iškviečia `send_discover("2026-07-28")`, patikrina neapdorotą atsakymą
kaip `DiscoverResult`priima jį ir patikrina `session.protocol_version`.

Naujasis pavyzdžio įvesties taško regresijos testas nepavyko naudojant pradinį klientą:
jis neužfiksavo jokios aptikimo užklausos. Su pataisytu klientu testas sėkmingai vykdomas per
tikrąjį SDK maršrutizavimą. Tiksliniai protokolo, stdio ir dokumentų patikrinimai parodė
**24 išlaikyti testai** (tuo metu dar buvo keturi SDK žurnalų pagalbinės funkcijos įspėjimai; jie vėliau pašalinti):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Visas testų rinkinys pakartotinai paleistas, gautas pirmiau nurodytas rezultatas. Ankstesni Inspector įrodymai
lieka nepriklausomi; Inspector nebuvo paleistas pakartotinai dėl šios Python kliento pataisos.

## Aiškiai nepatvirtinta

- **Veikianti PostgreSQL/pgvector/RLS:** nėra sukonfigūruotos paruoštos testinės duomenų bazės.
  `test_live_database.py` aiškiai praleidžiama, jei nėra `TEST_DATABASE_URL`.
  Maketas ir SQL analizatorius nelaikomi RLS įrodymu.
- **Foundry:** nėra veikiančio galinio punkto, diegimo ar Azure kredencialų; realus duomenų įkėlimas,
  teikėjo autorizavimas, panašumo kokybė, delsa ir kvotų veikimas nepatvirtinti.
- **VS Code:** netikrinta sąveika su darbalaukio programa ar tikslus suderinamumas su konkrečia pagrindinio kompiuterio versija.
- **Konteineriai:** nebuvo paleistas Docker/diegimo kūrimas ar bazinio atvaizdo/platformos patvirtinimas.
- **Debesis:** nebuvo Azure diegimo ar HTTP autorizavimo serverio/šliuzo bandymo,
  PostgreSQL HA/perjungimo į atsarginę kopiją, Application Insights įrašo gavimo ar debesijos išlaidų matavimo.
- **Apkrova/atsarginė kopija:** nebuvo gamybinio masto našumo bandymo ar veikiančios atsarginės kopijos/atkūrimo bandymo.

Tai išoriniai priėmimo bandymai, turintys aiškias išankstines sąlygas, o ne priežastis
palikti vykdomą MCP programą naudoti senesnį protokolą. Pamokos
[šaltinio/žemėlapyje](../README.md) atskiriamas įgyvendinimas nuo instrukcijomis pagrįsto
operatoriaus darbo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->