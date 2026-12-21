# Odpravljanje napak z MCP Inspectorjem

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna. **Predviden čas:** 30–45 minut, brez časa za nastavitev.
**Predpogoj:** [Vaš prvi strežnik](../01-first-server/README.md) in
[Streamable HTTP](../06-http-streaming/README.md).

**Pot:** [Prejšnje: Streamable HTTP](../06-http-streaming/README.md) |
[Naslednje: Varnost MCP](../../02-Security/README.md).

> [!NOTE]
> Primeri omrežnih povezav v tem vodniku uporabljajo prenos **Streamable HTTP** ;
> (`--transport http`) in končno točko strežnika `/mcp` . Starejša končna točka HTTP+SSE
> je bila zastarela v specifikaciji MCP (`/sse` ; uporabljajte) samo za preizkušanje starejših strežnikov, ki še niso bili preseljeni. `2025-03-26`Orodje
> `--transport sse` je nepogrešljivo orodje za odpravljanje napak, ki vam omogoča interaktivno preizkušanje in odpravljanje težav s strežniki MCP, ne da bi potrebovali celotno aplikacijo gostitelja UI. Predstavljajte si ga kot »Postman za MCP« – ponuja vizualni vmesnik za pošiljanje zahtev, ogled odgovorov in razumevanje delovanja strežnika.

Kaj se boste naučili **Povezati Inspector s strežnikom, pregledati njegova orodja in odgovore ter uporabiti podrobnosti o napakah za odpravljanje težav z zahtevo.** Zakaj uporabljati MCP Inspector?

## Pri izdelavi strežnikov MCP se boste pogosto srečali s temi izzivi:

Ali moj strežnik sploh deluje
– Inspector prikaže stanje povezave

## Ali so moja orodja pravilno registrirana

– Inspector prikaže seznam vseh razpoložljivih orodij

- **"Kakšna je oblika odgovora?"** – Inspector prikaže celotne odgovore JSON
- **"Zakaj to orodje ne deluje?"** – Inspector prikaže podrobna sporočila o napakah
- **"Pogoji?"** Node.js 26.14.0 LTS
- **"uporablja se za preverjanja v ukazni vrstici?"** npm

## je priložen Node.js

- Strežnik MCP za preizkus (glejte)
- Modul 3.1 – Prvi strežnik (Namestitev)
- Inspector 2.17.0 je podvržen (varnostnemu obvestilu za izdajo [Namesto tega uporabite popravljeno izdajo 2.18.0.](../01-first-server/README.md))

## Ti ukazi zahtevajo, da je Inspector 2.18.0 na voljo v vašem registru npm.

Če registra te različice ne najde, uporabite [navodila za gradnjo iz izvorne kode](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
za alternativo, ki uporablja samo CLI, namesto da bi izbrali starejšo različico.

Te ukaze lahko uporabite, če je Inspector 2.18.0 na voljo v vašem registru npm.
Če register te različice ne najde, uporabite
[navodila za gradnjo iz izvorne kode](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
za alternativo, ki uporablja samo CLI, namesto da bi izbrali starejšo različico.

### Možnost 1: Zagon z npx (Priporočeno za hitro preizkušanje)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Možnost 2: Globalna namestitev

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Možnost 3: Dodajanje v projekt

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Dodajte v `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Povezovanje s strežnikom

V uporabniškem vmesniku izberite obdobje protokola **modern** . Ukazi CLI morajo vključevati
`--protocol-era modern`; privzeta nastavitev za priložnostni cilj je lahko legacy.
Zgornja alternativa z gradnjo iz izvorne kode velja za CLI, ne pa za spletni uporabniški vmesnik.

Za celoten lokalni primer sledite vodniku
[za prvi strežnik TypeScript](../01-first-server/solution/typescript/README.md):
ga namestite in zgradite, nato pa uporabite njegov ukaz CLI Inspector za izpis seznama `add`
orodja. Spodnji ukazi uporabljajo nadomestne poti do strežnika; zamenjajte jih s potmi
do svojega strežnika.

### Strežniki stdio (Lokalni proces)

Za strežnike, ki komunicirajo prek standardnega vhoda/in izhoda:

Inspector zažene strežnik z minimalnim okoljem, zato se spremenljivke lupine
ne posredujejo samodejno. Uporabite `-e` samo za neobčutljive vrednosti.
Za strežnike, ki zahtevajo poverilnice, uporabite varen mehanizem za poverilnice,
primeren za vaše okolje, namesto da skrivnosti vnašate med argumente.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumenti ukaza so lahko vidni na seznamih procesov in v zgodovini lupine. Ne
vnašajte pravih poverilnic v ukazno vrstico.

### Strežniki Streamable HTTP (Omrežje)

Za strežnike, ki se izvajajo kot storitve HTTP:

1. Najprej zaženite strežnik:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Zaženite Inspector in se povežite:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Pregled vmesnika Inspector

Naslednji konceptualni diagram prikazuje sejo Inspectorja; ne gre za
natančen posnetek zaslona trenutnega uporabniškega vmesnika:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Preizkušanje orodij

### Prikaz seznama razpoložljivih orodij

Vhodna shema opisuje parametre, ki jih orodje sprejema.

1. Kliknite zavihek **Orodja** v Inspectorju
2. Inspector samodejno pokliče `tools/list`
3. Prikazana bodo vsa registrirana orodja z naslednjimi podatki:
   - Ime orodja
   - Opis
   - Vhodna shema (parametri)

### Klicanje orodja

1. Na seznamu izberite orodje
2. V obrazec vnesite zahtevane parametre
3. Kliknite **Zaženi orodje**
4. Oglejte si odgovor na plošči z rezultati

**Primer: preizkušanje orodja za računanje**

To je ponazoritveni rezultat; natančno besedilo je odvisno od strežnika.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Odpravljanje napak orodij

Ko orodje odpove, Inspector prikaže:

Naslednji primer je ponazoritvena napaka protokola. Nekatere napake orodij namesto tega
vrnejo rezultat orodja z `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Pogoste kode napak:
| Koda | Pomen |
|------|---------|
| -32700 | Napaka pri razčlenjevanju (neveljaven JSON) |
| -32600 | Neveljavna zahteva |
| -32601 | Metoda ni najdena |
| -32602 | Neveljavni parametri |
| -32603 | Notranja napaka |

---

## Preizkušanje virov

### Prikaz seznama virov

URI določa vir; njegova vrsta MIME opisuje vrsto vsebine, ki jo
vrne, na primer `application/json`.

1. Kliknite zavihek **Viri** v Inspectorju
2. Inspector pokliče `resources/list`
3. Prikazani bodo:
   - URI-ji virov
   - Imena in opisi
   - Vrste MIME

### Branje vira

1. Izberite vir
2. Kliknite **Preberi vir**
3. Oglejte si vrnjeno vsebino

**Ponazoritveni izhod:** Vir in vsebina vašega strežnika se bosta razlikovala.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Preizkušanje pozivov

### Prikaz seznama pozivov

1. Kliknite zavihek **Pozivi** v Inspectorju
2. Inspector pokliče `prompts/list`
3. Oglejte si razpoložljive predloge pozivov

### Pridobivanje poziva

1. Izberite poziv
2. Vnesite zahtevane argumente
3. Kliknite **Pridobi poziv**
4. Oglejte si upodobljena sporočila poziva

---

## Analiza dnevnika sporočil

Dnevnik sporočil prikazuje sporočila protokola MCP. `2026-07-28` nima
`initialize` rokovanja, prav tako ni treba, da je pred njim kakšna zahteva. Vsak strežnik MORA
implementirati `server/discover`; odjemalec ga LAHKO pokliče ali pa LAHKO najprej pošlje običajno
zahtevo, saj vsaka zahteva vsebuje svojo različico in zmožnosti
v `_meta`.

Spodnja prepisa sta **primera dveh veljavnih vrstnih redov**, in ne pravilo
ki bi mu sledil Inspector ali kateri koli drug odjemalec. Sta skrajšana: zaradi preglednosti izpuščata
obvezne metapodatke zahtev in vsebino. Za surove zahteve uporabite celoten
[ročni primer HTTP](../08-testing/README.md#manual-testing) .

**Primer A: ta odjemalec najprej izvede odkrivanje.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Primer B: ta odjemalec preskoči odkrivanje.** `tools/list` je prva sodobna
zahteva in uspe:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Korak `first-request-without-discovery` v skupnem
[prepisu protokola 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) preveri
primer B z dejanskim strežnikom. Zaženite ga z
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Na kaj morate biti pozorni

- **Zahteva/pari odgovorov**: Vsaka `→` mora imeti ustrezen `←`
- **Sporočila o napakah**: Poiščite `"error"` v odgovorih
- **Časovna razporeditev**: Velike vrzeli lahko kažejo na težave z zmogljivostjo
- **Različica protokola**: Polje `_meta` vsake zahteve navaja različico iz strežnikovega `supportedVersions`; nepodprta različica vrne napako `-32022`

---

## Integracija z VS Code

Inspector lahko zaženete neposredno iz VS Code:

### Uporaba launch.json

Odprite zgrajeni vzorčni projekt [za prvi strežnik TypeScript](../01-first-server/solution/typescript/README.md)
kot delovni prostor VS Code. Naslednje konfiguracije uporabljajo njegov
`build/index.js`; najprej zgradite vzorčni projekt.

Najprej ustvarite svež naključni `MCP_INSPECTOR_API_TOKEN` v okolju
za zagon VS Code. Primer v lupini, kjer je na voljo Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Zaženite VS Code iz tega okolja, da njegove naloge in konfiguracija zagona
podedujejo isto vrednost. Žetona ne delite z drugimi.

Dodajte v `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Uporaba opravil

Dodajte v `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Opravilo in brskalnik uporabljata isti žeton iz okoljske spremenljivke. Opravilo izklopi
lastno okno brskalnika Inspectorja; njegov `endsPattern` čaka na sporočilo spletne storitve
o pripravljenosti. Žeton in lokalni URL ohranite zasebna.

---

## Pogosti primeri odpravljanja napak

### Primer 1: Strežnika ni mogoče povezati

**Simptomi:** Inspector prikaže »Disconnected« ali obvisi pri »Connecting…«

**Kontrolni seznam:**
1. ✅ Ali je ukaz za strežnik pravilen?
2. ✅ Ali so nameščene vse odvisnosti?
3. ✅ Ali je pot do strežnika absolutna ali relativna glede na trenutni imenik?
4. ✅ Ali so nastavljene zahtevane okoljske spremenljivke?

**Koraki za odpravljanje napak:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Primer 2: Orodja niso prikazana

**Simptomi:** Zavihek Orodja je prazen

**Možni vzroki:**
1. Orodja med inicializacijo strežnika niso registrirana
2. Strežnik se je po zagonu sesul
3. `tools/list` upravljalnik vrne prazno polje

**Koraki za odpravljanje napak:**
1. V dnevniku sporočil poiščite odgovor `tools/list` klic orodij
2. Dodajte beleženje v kodo za registracijo orodij
3. Preverite, ali so prisotni `@mcp.tool()` dekoratorji (Python)

### Primer 3: Orodje vrne napako

**Simptomi:** Klic orodja vrne odgovor z napako

**Pristop k odpravljanju napak:**
1. Pozorno preberite sporočilo o napaki
2. Preverite, ali se vrste parametrov ujemajo s shemo
3. Dodajte try/catch s podrobnimi sporočili o napakah
4. V dnevnikih strežnika poiščite sledi sklada

**Primer izboljšanega obravnavanja napak:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Primer 4: Vsebina vira je prazna

**Simptomi:** Vir je vrnjen, vendar je vsebina prazna ali null

**Kontrolni seznam:**
1. ✅ Pot do datoteke ali URI je pravilen
2. ✅ Strežnik ima dovoljenje za branje vira
3. ✅ Vsebina vira je pravilno vrnjena

---

## Napredne funkcije Inspectorja

### Glave po meri (HTTP in SSE)

Ti ukazi uporabljajo nadomestni žeton. Pravih poverilnic ne podajajte v
ukazni vrstici, kjer bi jih lahko razkrili drugi procesi ali zgodovina lupine.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Sledi sklada za napake Inspectorja

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ali `DEBUG`) povzroči, da Inspector ob napaki izpiše celotne sledi sklada. Če želite videti, kaj počne vaš strežnik, si oglejte njegov izhod stderr, ki ga Inspector prikaže v spletnem uporabniškem vmesniku, ter sporočila na plošči z zgodovino.

### Snemanje sej

Inspector lahko izvozi dnevnike sporočil za poznejšo analizo:
1. Kliknite **Izvozi dnevnik** na plošči s sporočili
2. Shranite datoteko JSON
3. Pred deljenjem iz dnevnika odstranite poverilnice, žetone, osebne podatke in druge
   občutljive podatke.

---

## Dobre prakse

1. **Preizkušajte zgodaj in pogosto** – Inspector uporabljajte med razvojem, ne šele ob težavah
2. **Začnite preprosto** – Pred zapletenimi klici orodij preizkusite osnovno povezljivost
3. **Preverite shemo** – Veliko napak povzročajo neujemanja vrst parametrov
4. **Preberite sporočila o napakah** – Napake MCP so običajno opisne
5. **Inspector naj bo odprt** – Pomaga odkriti težave med razvojem

---

## Povzetek

Inspector vam pomaga odkriti in klicati funkcije strežnika ter raziskati
odgovore. V primerih v tej lekciji uporabite sodobni način protokola.

## Preverite svoje razumevanje

1. Kaj Inspector prikaže, ko izpišete seznam orodij?
2. Ali uspešen lokalni klic orodja dokazuje, da je oddaljena uvedba varna?

Seznam orodij opisuje orodja, ki so na voljo v strežniku. Uspešen klic pomaga
preveriti delovanje, vendar ne zagotavlja varnosti oddaljene uvedbe.

## Kaj sledi

Nadaljujte na [Varnost MCP](../../02-Security/README.md). Nato obravnavajte
[preprosto preverjanje pristnosti](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), in
[varnost Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Nato se vrnite k [preizkušanju](../08-testing/README.md) in
[uvajanju](../09-deployment/README.md).

---

## Dodatni viri

- [Repozitorij MCP Inspector na GitHubu](https://github.com/modelcontextprotocol/inspector)
- [Specifikacija MCP – sporočila protokola](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Specifikacija JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->