# Dokumentatsiooniotsing ja MCP-ga õppeplaanid

Kasutage ametlikku MCP Pythoni SDK-d dokumentatsiooni otsimiseks ja
nädalate kaupa õppeplaani koostamiseks. Mõlemad käsurea stsenaariumid töötavad vaikimisi päris kohaliku
MCP-serveriga, ilma et pärast installimist oleks vaja mandaate või võrguühendust.
Samad kliendid toetavad kaugühenduse Streamable HTTP lõpp-punkte.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See lahendus toetab [dokumentatsiooni kasutusjuhtu](../../README.md), mis on
kesktaseme harjutus, mille eeldatav kestus on 45–90 minutit, seadistusaega arvestamata. Esmalt läbige
kliendi [sissejuhatus](../../../../03-GettingStarted/02-client/README.md)
. Klient esitab otsingupäringu; kohalik server edastab väikese
hoolikalt valitud viidete kogumi. Allolevas juhendis luuakse ühendus kohaliku serveriga
Streamable HTTP kaudu, kasutades `--server`. Ilma `--server` (või kasutades
`--server demo`), käivitab klient kohaliku serveri ja suhtleb selle kaudu
standardsisendi ja -väljundiga (stdio) .

## Eeltingimused ja paigaldamine

Kasutage Pythoni versiooni 3.10 või uuemat. Seda näidet katsetati Python 3.13.17-ga ja
`mcp==2.3.0`. Käivitage selles kataloogis:

```shell
python -m venv .venv
```

Aktiveerige keskkond:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Azure OpenAI mudelit, Azure'i mandaate ega tasulist juurutust pole vaja.

## Käivitage võrguühenduseta server

Käivitage selles kataloogis aktiveeritud terminalis demo loopback-aadressil:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Jätke see harjutuste ajaks tööle ja käivitage allolevad kliendikäsud
samas kataloogis teises aktiveeritud terminalis. Kui olete lõpetanud, peatage server klahvikombinatsiooniga Ctrl+C.
Loopback lubab ühendusi ainult teie arvutist; sellel demol
puudub autentimine ja see pole mõeldud tootmiskeskkonda juurutamiseks.

## Stsenaarium 1: dokumentatsiooni otsimine

Käivitage interaktiivne otsing:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Sisestage `Azure Functions`, `Key Vault`või `MCP`; lõpetamiseks sisestage `exit` või `quit` .
Korratava üksikpäringu jaoks:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Server `demo_server.py` pakub tööriista `microsoft_docs_search` kasutades
`MCPServer`. See otsib väikesest hoolikalt valitud viidete kogumist ja märgistab
iga vastuse `OFFLINE DEMO`; see ei väida, et hangib reaalajas Learn'i sisu.
Sobimatu teema korral kuvatakse selgesõnaline teade „Ükski kohalik viide ei vasta otsingule“.
Üksikpäringu käsu puhul oodake `MCP 2026-07-28: server discovery verified.`
ja `OFFLINE DEMO` tulemust, mis sisaldab Azure Functions'i ülevaate URL-i.

## Stsenaarium 2: õppeplaani koostamine

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Teema ja kestuse interaktiivseks sisestamiseks jätke argumendid ära. Kestus
on kaugpäringute piiramiseks vahemikus 1–12 nädalat. Klient otsib
esimesel nädalal põhiteadmisi, vahepealsetel nädalatel õpetusi ja/projekti ülevaatust
viimasel nädalal. Ühenädalane plaan algab põhiteadmistest.

Väljund sisaldab iga nädala kohta eraldi jaotist ja tööriista dokumentatsiooni sisu,
sealhulgas võimalikke allika-URL-e. See on deterministlikul otsingul põhinev plaan, **mitte**
LLM-i loodud vastus ega kontrollitud sertifikaadi õppekava. Tulemused võivad nädalate
lõikes kattuda; võrguühenduseta demos on tahtlikult vaid mõned viited. Vaadake
allikad üle ja kohandage harjutusi oma õpieesmärkidega.
Ülaltoodud käsu puhul kontrollige, kas olemas on `# Study plan: Azure Functions` ja jaotised
`## Week 1` kuni `## Week 4`. Nullnädalane väärtus lükatakse enne ühenduse loomist tagasi.

## Tõrkeotsing

- **`No module named mcp`:** Aktiveerige virtuaalkeskkond ja käivitage ülaltoodud
  paigalduskäsud uuesti, kasutades sama `python` käivitatavat faili.
- **PowerShell blokeerib aktiveerimise:** Käivitage virtuaalkeskkonna
  tõlgendaja otse, kasutades paigaldamiseks `-m pip` ning ülaltoodud serveri-
  ja kliendikäskudes selle asemel `python` väärtust `.\.venv\Scripts\python.exe`.
- **Ükski kohalik viide ei vasta otsingule:** Proovige `Azure Functions`, `Key Vault`või `MCP`.
  Võrguühenduseta demo ei otsi suvalisi teemasid.
- **Kaugavastus ei õnnestu:** Kontrollige URL-i ja teenusepakkuja toetatud versiooni.
  Kasutage `--legacy-server` ainult teadlikult vanema lõpp-punkti puhul; see ei
  tõenda praeguse protokolli tuge.
- **Otsingutööriist puudub:** Veenduge, et valitud server pakub tööriista
  `microsoft_docs_search`; mitte iga MCP-server ei paku seda tööriista.
- **Kohaliku stdio avastamise ajalõpp:** Windowsis Python 3.13.14 ja
  `mcp==2.3.0`korral aegus demo vaikeväärtustega päringu ajal `server/discover` ühes
  keskkonnas. PowerShellis väärtuse `$env:PYTHONUNBUFFERED = "1"` määramine võimaldas
  selles keskkonnas mõnel stdio-kutsel õnnestuda, kuid ei kõrvaldanud kõiki
  ajalõppe. Kasutage selle asemel [loopback-HTTP-serverit](#start-the-offline-server) siis
  kui mõni päring ikka nurjub. Tulemused võivad muude konfiguratsioonide korral erineda.

## Kaasaegsed kaugserverid

Valige enda kaasaegne lõpp-punkt käsuga `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Ülaltoodud [võrguühenduseta server](#start-the-offline-server) on üks näide. Jätke see
loopback-aadressiga seotuks; sellel puudub autentimine.

Klient kasutab sõnaselgelt **MCP 2026-07-28** . See saadab `server/discover`,
kontrollib serveri `supportedVersions`, võtab selle tulemuse kasutusele, loetleb tööriistad ja
kutsub seejärel välja `microsoft_docs_search`. Ainult SDK kuupäevarežiim võib avastuse kohapeal ette määrata, seega on serveri kontrollimisel oluline
sõnaselge `send_discover` .
Kaasaegset `initialize` käepigistust pole. SDK lisab iga päringu jaoks metaandmed
ja HTTP marsruutimise päised, sealhulgas päised `Mcp-Method` ja `Mcp-Name` tööriistakutsete jaoks.

Tagasilükatud avastamine põhjustab protsessi nullist erineva väljumiskoodi. Klient ei
lähe automaatselt üle varasemale versioonile. Tekstisisu ei käsitleta eelduslikult JSON-ina; ainult struktureeritud
tulemused serialiseeritakse ning tööriistavead, tühjad tulemused ja mittetoetatud mittetekstiline
sisu põhjustavad selgesõnalise tõrke, mitte ei muutu edukaks õppeplaaniks.

## Microsoft Learn: sõnaselge pärandtugi

Kuupäeval **3. detsember 2026**, tegi SDK päris päringu aadressile
`https://learn.microsoft.com/api/mcp` ja sai vastuseks
`Method 'server/discover' is not available.` Reaalajas otsing ja kahenädalane plaan
õnnestusid ainult sõnaselge pärandtugi korral, mille käigus lepiti kokku versioon **2025-06-18**.
. See ei tõenda, et väline teenus toetab MCP 2026-07-28.

Kuupäeva [5. detsembri juhtmevaatlused](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
säilitavad kaasaegse avastamisvea ja eraldi pärandkäepigistuse/kataloogi
loendi. Ka seal täheldati versiooni 2025-06-18, ilma ühtki tööriista kasutamata. Need kuupäevaga
jäädvustused täiendavad 3. detsembri vaatlust, mitte ei asenda seda.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Need on kirjutuskaitstud võrgukutsed. `--legacy-server` väljastab tegelikult kokku lepitud
versiooni standardveaväljundisse ja nõuab selgesõnaliselt valitud lõpp-punkti. Kasutage seda ainult siis, kui
soovite katsetada vanemat välist serverit, mitte kaasaegse toe sertifitseerimiseks.
Kui teenusepakkuja uuendab serverit, eemaldage lipp ja käivitage range avastamise kontroll uuesti.
Nende Learn'i päringute jaoks pole API-võtit ega Azure'i kontot vaja.

## Korratav võrguühenduseta valideerimine

Pärast selle näite nõuete installimist käivitage hoidla juurkataloogis:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testid käivitavad päris `MCPServer` instantsid, kasutavad installitud `Client`teeki ja
süstivad ainult dokumentatsiooniteenuse väljundit. HTTP-testid kontrollivad loopbacki kaudu tegelikult
saadetud päringuid: avastamist, tööriistade loetlemist,/väljakutseid, versiooni metaandmeid,
`Mcp-Method`, `Mcp-Name`ning algse käepigistuse ja seansipäise puudumist.
Samuti testitakse CLI alamprotsesse, stdio vaikevalikut, nädalasisu,
sisendipiiranguid ja vigade edastamist. Pilveteenustega ühendust ei võeta.

Võrguühenduseta testid ei tõenda, et VS Code, autentimist nõudvad teenusepakkujad või
kolmandate osapoolte pilvejuurutused toetavad sihtversiooni.

## Stsenaarium 3: dokumentatsioon redaktoris

Copiloti natiivseadistuse kohta vaadake `mcpServers` näidet
[redaktoris toimuvas juhendis](../scenario3/README.md). Kaasasolev
[konfiguratsioonifail](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) kasutab redaktori hallatavat `servers`
vormingut ainult olemasoleva kohaliku testkeskkonna ühilduvuse tagamiseks; ärge kasutage seda natiivse
tööruumi juurkataloogi `.mcp.json`jaoks. VS Code haldab protokolli ühilduvust ise, seega
ei kinnita ainuüksi konfiguratsioon sihtversiooni tuge.

## Allikad

- [Ametlik Pythoni SDK versioonis v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Kliendi teostus](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Seansi avastamise teostus](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)

## Mis edasi?

Pöörduge tagasi [juhtumiuuringu juurde](../../README.md#check-your-understanding) võrdlemaks
kohalikke ja kaugotsinguid või proovige valikulist [VS Code'i haru](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->