# Valideerimistõendid

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valideerimise kuupäev: **2026-12-03 UTC**. Keskkond: Windows x64, isoleeritud
**CPython 3.13.17** virtuaalkeskkond, ametlik **mcp 2.3.0**.

## Kontrollide kordamine

Käivita `11-MCPServerHandsOnLabs/solution`abil:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtuaalkeskkond loodi valitud CPython 3.13.17
interpretaatoriga. Sõltuvused paigaldati edukalt tavalise pip-i ja
sertifikaatide kontrollimisega pärast seda, kui uv-i pakettide allalaadimise TLS-käepigistus ebaõnnestus.
Ülemaailmselt paigaldatud pakette ega TLS-ist möödumise lippe ei kasutatud.

## Täheldatud tõendid

| Kontroll | Tulemus ja piirangud |
| --- | --- |
| Sõltuvuste taastamine | LÄBITUD uues isoleeritud keskkonnas, kasutades fikseeritud nõudeid |
| Vaikimisi pytest-testikomplekt | LÄBITUD: **39 läbitud, 1 vahele jäetud**, hoiatusi käsitledes vigadena (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK aegumismärguandeid enam pole |
| Sõltuvuste kooskõla | LÄBITUD: `python -m pip check` ei teata vigastest nõuetest |
| Pythoni kompileerimine | LÄBITUD: käitusaja lähtekood ja testid kompileeruvad |
| Markdowni lintimine | LÄBITUD: markdownlint-cli2 0.24.2, 17 Markdowni faili, null probleemi; pikkade tabelite/koodiread on mooduli piiratud konfiguratsioonis lintimisest vabastatud |
| PowerShelli näited | LÄBITUD: kõik PowerShelli koodiplokid parsiti PowerShelli natiivse parseriga; väliseid käske ei käivitatud pelgalt seetõttu, et need parsitakse |
| Ametliku SDK tööriistade suunamine | LÄBITUD kõigi viie tööriista, mõlema otsingurežiimi, valideerimise, keelatud poodide, tühistamise ja sõltuvusvigade juhtude puhul; selgesõnaline juhtmeprotokolli avastamine kontrollib, et/serveri vastus võetakse kasutusele ja valitud versioon kinnitatakse |
| Stdio JSON-RPC | LÄBITUD: avastamine, nõutud tulemuste tüübid, toetamata versiooni viga `-32022`, puuduva ressursi viga `-32602`, MRTR, operaatori logimine stderr-i ning protokolli logimisteavituse puudumine isegi siis, kui `logLevel` on antud |
| Andmebaasi piir | LÄBITUD sisestatud ühendusekogumiga: tehingupõhine tenant’i kontekst, seotud SQL-väärtused, tagasipööramine/vigade ja tühistamise korral ühenduse vabastamine |
| Teenusepakkuja piir | LÄBITUD päris HTTP-kliendi ja sisestatud transpordikihiga: juurutus, ulatus, päringu sisu, vektori valideerimine ja tundlikke andmeid varjavad veateated |
| Dokumendi näited | Pythoni lähtekoodi väljavõtted ja SQL-i/konfiguratsiooni süntaksi/struktuuri kontrollid käivitatakse vaikimisi pytest-testikomplektis; need ei tähenda väliste teenuste käivitamist |
| Inspector 2.17.0 | LÄBITUD: tänapäevane `tools/list` ja `tools/call` kõigi viie tööriista puhul päris stdio-rakenduse/ruuteriga, kasutades ainult testimiseks mõeldud väliseid sõltuvusi |

Inspector koostati ametliku 2.17.0 väljalaske lähtekoodist asukohas
`2069a1a4d8c777360621f4c90c04017012bd5fae`, kasutades Node.js-i **26.14.0**.
See on **lähtekoodist koostatud koostalitlusvõime tõend**, mitte väide, et
avaldatud npm-i artefakt paigaldati. CLI väljakutse kasutas rakenduse Pythoni
interpretaatorit ja
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, ning
`--connect-timeout 15000`. Seejärel kutsuti iga tööriista välja koos `--method tools/call`,
selle `--tool-name`ja selgesõnalise `--tool-args-json`.

SDK märgib logimisteavituse abifunktsiooni aegunuks (SEP-2577).
Rakendus seda enam ei kasuta: aruandetööriist logib puhastatud ridade arvu
Pythoni `logging` mooduli kaudu stderr-i. Enne seda muudatust
väljastas testikomplekt abifunktsiooni väljakutsest neli `MCPDeprecationWarning` teadet; nüüd läbib see hoiatuste vigadena käsitlemisel puhtalt. Stdio juhtmeprotokolli test kontrollib,
et ühtki
ei saadeta isegi siis, kui päring sisaldab `notifications/message` , et stderr-i rida ilmub ja et puudub
`io.modelcontextprotocol/logLevel`, ning et
püsivat logitaseme muutmist ei toimu.

### 2026-12-04 logimismuudatuse kordusvalideerimine

Testikomplekt käivitati uuesti 2026-12-04 UTC, kasutades CPython 3.13.17 ja fikseeritud
`mcp 2.3.0`. `httpx2` lahendati versioonile **2.16.2** fikseeritud versiooni asemel
**2.17.0**: kättesaadav paketiregister piirdus versiooniga 2.16.2 ja PyPI fail
ei suutnud sellest masinast TLS-käepigistust teha. `mcp 2.3.0` nõuab ainult
`httpx2>=2.10.0`, kuid täpne versioon **2.17.0 on siin KONTROLLIMATA** . Ei kasutatud
TLS-ist möödumise lippe ega ülemaailmseid paigaldusi. Inspectorit **ei** käivitatud uuesti
selle logimismuudatuse jaoks; ülaltoodud Inspectori tõendid pärinevad varasemast ajast.

## Fikseeritud režiimi avastamise regressioon

SDK 2.3.0 eellaadib sünteetilise avastamistulemuse päringu jaoks `Client(mode="2026-07-28")`;
`session.discover()` ja võib selle tagastada päringut saatmata. Näidis ja
protokollitestid kutsuvad nüüd `send_discover("2026-07-28")`, valideerivad toorvastuse
kui `DiscoverResult`, võtavad selle kasutusele ja kontrollivad `session.protocol_version`.

Uus näidise sisenemispunkti regressioonitest ebaõnnestus algse kliendi puhul:
see ei tuvastanud ühtki avastamispäringut. Parandatud kliendiga läbib see testi
päris SDK suunamise kaudu. Fokuseeritud protokolli-, stdio- ja dokumendikontrollid andsid tulemuseks
**24 läbitud** (tol hetkel, nelja SDK logimisabifunktsiooni hoiatusega, mis on nüüdseks eemaldatud):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Ülaltoodud tulemusega käivitati uuesti kogu testikomplekt. Varasemad Inspectori tõendid
jäävad sõltumatuks; Pythoni kliendi paranduse jaoks Inspectorit uuesti ei käivitatud.

## Selgesõnaliselt kontrollimata

- **Reaalajas PostgreSQL/pgvector/RLS:** konfigureeritud eeltäidetud testandmebaasi pole.
  `test_live_database.py` jäetakse selgesõnaliselt vahele, ilma et `TEST_DATABASE_URL`.
  mokkide ega SQL-parseri tulemusi ei käsitleta RLS-i tõendina.
- **Foundry:** reaalajas lõpp-punkti, juurutust ega Azure’i mandaati pole; päris andmete sisestamine,
  teenusepakkuja autoriseerimine, sarnasuse kvaliteet, latentsus ja kvoodi käitumine on kontrollimata.
- **VS Code:** töölauaga suhtlemist ega täpset hosti koostu koostalitlusvõime testi pole.
- **Konteinerid:** Docker-i järgu/käivitamist ega baaspildi/platvormi valideerimist pole.
- **Pilv:** Azure’i juurutust ega HTTP autoriseerimisserveri/lüüsi testi pole,
  PostgreSQL-i HA/tõrkesiiret, Application Insightsi kättesaamise kinnitust ega pilvekulude mõõtmist pole.
- **Koormus/varundus:** tootmismastaabis võrdlustesti ega reaalajas varunduse/taastamistesti pole.

Need on selgete eeltingimustega välised vastuvõtuharjutused, mitte põhjused
jätta käivitatav MCP-rakendus vanema protokolli peale. Tunni
[lähtekoodi/vastendus](../README.md) eristab teostust juhendatud
operaatoritööst.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->