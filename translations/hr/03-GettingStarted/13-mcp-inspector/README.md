# Otklanjanje pogrešaka pomoću MCP Inspectora

Ova je lekcija usklađena sa specifikacijom [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna. **Procijenjeno trajanje:** 30–45 minuta, ne uključujući postavljanje.
**Preduvjet:** [Vaš prvi poslužitelj](../01-first-server/README.md) i
[Streamable HTTP](../06-http-streaming/README.md).

**Putovanje:** [Prethodno: Streamable HTTP](../06-http-streaming/README.md) |
[Sljedeće: MCP sigurnost](../../02-Security/README.md).

> [!NOTE]
> Mrežni primjeri u ovom vodiču koriste **Streamable HTTP** prijenos
> (`--transport http`) i poslužiteljevu `/mcp` krajnju točku. Stariji HTTP+SSE
> prijenos (`/sse` krajnja točka) zastarjela je u specifikaciji MCP-a `2025-03-26`; upotrebljavajte
> `--transport sse` samo za testiranje naslijeđenih poslužitelja koji još nisu migrirani.

MCP **Inspector** osnovni je alat za otklanjanje pogrešaka koji vam omogućuje interaktivno testiranje i rješavanje problema s MCP poslužiteljima bez potrebe za potpunom aplikacijom AI hosta. Zamislite ga kao „Postman za MCP” – nudi vizualno sučelje za slanje zahtjeva, pregled odgovora i razumijevanje ponašanja poslužitelja.

## Što ćete naučiti

Povezati Inspector s poslužiteljem, pregledati njegove alate i odgovore te upotrijebiti pojedinosti o pogrešci
za otklanjanje problema sa zahtjevom.

## Zašto upotrebljavati MCP Inspector?

Pri izradi MCP poslužitelja često ćete naići na sljedeće izazove:

- **"Je li moj poslužitelj uopće pokrenut?"** – Inspector prikazuje stanje veze
- **"Jesu li moji alati ispravno registrirani?"** – Inspector prikazuje sve dostupne alate
- **"U kojem je obliku odgovor?"** – Inspector prikazuje cijele JSON odgovore
- **"Zašto ovaj alat ne radi?"** – Inspector prikazuje detaljne poruke o pogreškama

## Preduvjeti

- Node.js 26.14.0 LTS (za provjere naredbenog retka)
- npm (dolazi uz Node.js)
- MCP poslužitelj za testiranje (pogledajte [Modul 3.1 – Prvi poslužitelj](../01-first-server/README.md))

## Instalacija

Inspector 2.17.0 zahvaćen je [sigurnosnim upozorenjem u upstreamu](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Umjesto njega upotrijebite zakrpano izdanje 2.18.0.

Za ove naredbe Inspector 2.18.0 mora biti dostupan u vašem npm registru.
Ako registar ne može pronaći tu verziju, upotrijebite
[upute za izgradnju iz izvornog koda](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
za CLI alternativu; nemojte umjesto nje upotrebljavati stariju verziju.

### 1. mogućnost: Pokretanje pomoću npx (Preporučeno za brzo testiranje)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 2. mogućnost: Globalna instalacija

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 3. mogućnost: Dodavanje u projekt

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Dodajte u `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Povezivanje s poslužiteljem

Odaberite modernu eru **modernu** u sučelju. CLI naredbe moraju sadržavati
`--protocol-era modern`; zadana vrijednost za ad hoc cilj može biti naslijeđena.
Gornja alternativa iz izvornog koda odnosi se na CLI, a ne na web-sučelje.

Za cjelovit lokalni primjer slijedite
[vodič za prvi poslužitelj u TypeScriptu](../01-first-server/solution/typescript/README.md):
instalirajte ga i izgradite, a zatim upotrijebite naredbu Inspector CLI-ja da biste prikazali `add`
alat. Naredbe u nastavku koriste rezervirana mjesta za putanje poslužitelja; zamijenite ih putanjama
vlastitog poslužitelja.

### stdio poslužitelji (Lokalni proces)

Za poslužitelje koji komuniciraju putem standardnog ulaza/i izlaza:

Inspector pokreće poslužitelj s minimalnim okruženjem, pa se varijable ljuske
ne prosljeđuju automatski. Upotrebljavajte `-e` samo za vrijednosti koje nisu osjetljive.
Za poslužitelje kojima su potrebne vjerodajnice upotrijebite siguran mehanizam za vjerodajnice
primjeren vašem okruženju, umjesto da tajne navodite kao argumente.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumenti naredbe mogu se pojaviti u popisima procesa i povijesti ljuske. Nemojte
navoditi stvarne vjerodajnice u naredbenom retku.

### Streamable HTTP poslužitelji (Mreža)

Za poslužitelje koji rade kao HTTP usluge:

1. Najprije pokrenite poslužitelj:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Pokrenite Inspector i povežite se:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Pregled sučelja Inspectora

Sljedeći konceptualni dijagram prikazuje sesiju Inspectora; nije
točna snimka zaslona trenutačnog sučelja:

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

## Testiranje alata

### Prikaz dostupnih alata

Ulazna shema opisuje parametre koje alat prihvaća.

1. Kliknite karticu **Alati** karticu
2. Inspector automatski poziva `tools/list`
3. Prikazat će se svi registrirani alati s ovim podacima:
   - Naziv alata
   - Opis
   - Ulazna shema (parametri)

### Pozivanje alata

1. Odaberite alat s popisa
2. Ispunite obavezne parametre u obrascu
3. Kliknite **Pokreni alat**
4. Pregledajte odgovor na ploči s rezultatima

**Primjer: testiranje alata kalkulatora**

Ovo je ilustrativni rezultat; točan tekst ovisi o poslužitelju.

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

### Otklanjanje pogrešaka alata

Ako alat ne uspije, Inspector prikazuje:

Sljedeće je ilustrativna pogreška protokola. Neki neuspjesi alata umjesto toga
vraćaju rezultat alata s `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Uobičajeni kodovi pogrešaka:
| Kod | Značenje |
|------|---------|
| -32700 | Pogreška raščlambe (nevaljan JSON) |
| -32600 | Nevaljan zahtjev |
| -32601 | Metoda nije pronađena |
| -32602 | Nevaljani parametri |
| -32603 | Interna pogreška |

---

## Testiranje resursa

### Prikaz resursa

URI identificira resurs; njegova vrsta MIME opisuje vrstu sadržaja koji
vraća, primjerice `application/json`.

1. Kliknite karticu **Resursi** karticu
2. Inspector poziva `resources/list`
3. Prikazat će se:
   - URI-jevi resursa
   - Nazivi i opisi
   - Vrste MIME

### Čitanje resursa

1. Odaberite resurs
2. Kliknite **Pročitaj resurs**
3. Pregledajte vraćeni sadržaj

**Ilustrativni izlaz:** Resurs i sadržaj na vašem poslužitelju razlikovat će se.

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

## Testiranje upita

### Prikaz upita

1. Kliknite karticu **Upiti** karticu
2. Inspector poziva `prompts/list`
3. Pregledajte dostupne predloške upita

### Dohvaćanje upita

1. Odaberite upit
2. Ispunite sve obavezne argumente
3. Kliknite **Dohvati upit**
4. Pogledajte generirane poruke upita

---

## Analiza zapisnika poruka

Zapisnik poruka prikazuje poruke protokola MCP-a. `2026-07-28` nema
`initialize` rukovanje uspostavom veze, a nijedan zahtjev ne mora prethoditi. Svaki poslužitelj MORA
implementirati `server/discover`; klijent ga MOŽE pozvati ili MOŽE najprije poslati običan
zahtjev jer svaki zahtjev sadrži vlastitu verziju i mogućnosti
u `_meta`.

Dva transkripta u nastavku **primjeri su dvaju valjanih redoslijeda**, a ne pravilo
kojeg se Inspector ili bilo koji drugi klijent pridržava. Skraćeni su: izostavljaju
obavezne metapodatke zahtjeva i sadržaj radi čitljivosti. Za sirove zahtjeve upotrijebite cjeloviti
[ručni HTTP primjer](../08-testing/README.md#manual-testing) za neobrađene zahtjeve.

**Primjer A: ovaj klijent najprije otkriva mogućnosti.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Primjer B: ovaj klijent preskače otkrivanje.** `tools/list` je prvi moderni
zahtjev i uspijeva:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Korak `first-request-without-discovery` u zajedničkom
[transkriptu protokola 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) provjerava
primjer B u stvarnom poslužitelju. Pokrenite ga pomoću
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Na što treba obratiti pozornost

- **Zahtjev/Parovi odgovora**: Svaki `→` trebao bi imati odgovarajući par `←`
- **Poruke o pogreškama**: Potražite `"error"` u odgovorima
- **Vremenska usklađenost**: Veliki razmaci mogu upućivati na probleme s performansama
- **Verzija protokola**: Polje `_meta` svakog zahtjeva navodi verziju iz poslužiteljeva `supportedVersions`; nepodržana verzija vraća pogrešku `-32022`

---

## Integracija s VS Codeom

Inspector možete pokrenuti izravno iz VS Codea:

### Upotreba datoteke launch.json

Otvorite izgrađeni [primjer prvog poslužitelja u TypeScriptu](../01-first-server/solution/typescript/README.md)
kao radni prostor u VS Codeu. Sljedeće konfiguracije upotrebljavaju njegovu
`build/index.js`; najprije izgradite primjer.

Najprije generirajte novi nasumični `MCP_INSPECTOR_API_TOKEN` u okruženju
u kojem se pokreće VS Code. Primjerice, u ljusci s dostupnim Node.jsom:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Pokrenite VS Code iz tog okruženja kako bi njegove zadaće i konfiguracija pokretanja
naslijedile istu vrijednost. Nemojte dijeliti token.

Dodajte u `.vscode/launch.json`:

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

### Upotreba zadaća

Dodajte u `.vscode/tasks.json`:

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

Zadaća i preglednik upotrebljavaju isti token dobiven iz okruženja. Zadaća isključuje
vlastiti prozor preglednika Inspectora; njezin `endsPattern` čeka poruku o spremnosti web
usluge. Token i lokalni URL držite u tajnosti.

---

## Uobičajeni scenariji otklanjanja pogrešaka

### Scenarij 1: Poslužitelj se ne povezuje

**Simptomi:** Inspector prikazuje „Disconnected” ili se zaglavi na „Connecting...”

**Kontrolni popis:**
1. ✅ Je li naredba poslužitelja točna?
2. ✅ Jesu li instalirane sve ovisnosti?
3. ✅ Je li putanja poslužitelja apsolutna ili relativna u odnosu na trenutačni direktorij?
4. ✅ Jesu li postavljene potrebne varijable okruženja?

**Koraci za otklanjanje pogrešaka:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenarij 2: Alati se ne prikazuju

**Simptomi:** Kartica Alati prikazuje prazan popis

**Mogući uzroci:**
1. Alati nisu registrirani tijekom inicijalizacije poslužitelja
2. Poslužitelj se srušio nakon pokretanja
3. `tools/list` rukovatelj vraća prazan niz

**Koraci za otklanjanje pogrešaka:**
1. Provjerite zapisnik poruka tražeći odgovor `tools/list` odgovor
2. Dodajte zapisivanje u kod za registraciju alata
3. Provjerite postoje li `@mcp.tool()` dekoratori (Python)

### Scenarij 3: Alat vraća pogrešku

**Simptomi:** Poziv alata vraća odgovor s pogreškom

**Pristup otklanjanju pogrešaka:**
1. Pažljivo pročitajte poruku o pogrešci
2. Provjerite odgovaraju li vrste parametara shemi
3. Dodajte try/catch s detaljnim porukama o pogreškama
4. U zapisnicima poslužitelja potražite tragove stoga poziva

**Primjer poboljšanog rukovanja pogreškama:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenarij 4: Sadržaj resursa je prazan

**Simptomi:** Resurs se vraća, ali njegov je sadržaj prazan ili null

**Kontrolni popis:**
1. ✅ Putanja datoteke ili URI točni su
2. ✅ Poslužitelj ima dozvolu za čitanje resursa
3. ✅ Sadržaj resursa ispravno se vraća

---

## Napredne značajke Inspectora

### Prilagođena zaglavlja (HTTP i SSE)

Ove naredbe upotrebljavaju rezervirani token. Nemojte navoditi stvarne vjerodajnice u
naredbenom retku jer bi ih drugi procesi ili povijest ljuske mogli izložiti.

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

### Tragovi stoga poziva za pogreške Inspectora

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ili `DEBUG`) uzrokuje da Inspector prikaže cijele tragove stoga poziva u slučaju pogreške. Da biste vidjeli što radi vaš poslužitelj, pogledajte njegov izlaz stderr, koji Inspector prikazuje u web-sučelju, kao i poruke na ploči povijesti.

### Snimanje sesija

Inspector može izvesti zapisnike poruka za naknadnu analizu:
1. Kliknite **Izvezi zapisnik** na ploči s porukama
2. Spremite JSON datoteku
3. Prije dijeljenja iz zapisnika uklonite vjerodajnice, tokene, osobne podatke i druge
   osjetljive informacije.

---

## Najbolji postupci

1. **Testirajte rano i često** – Upotrebljavajte Inspector tijekom razvoja, a ne samo kad nešto pođe po zlu
2. **Počnite jednostavno** – Provjerite osnovnu povezivost prije složenih poziva alata
3. **Provjerite shemu** – Mnoge pogreške uzrokuje nepodudaranje vrsta parametara
4. **Pročitajte poruke o pogreškama** – Pogreške MCP-a obično su jasne i opisne
5. **Ostavite Inspector otvoren** – Pomaže uočiti probleme tijekom razvoja

---

## Sažetak

Inspector vam pomaže otkriti i pozivati značajke poslužitelja te istražiti
odgovore. Za primjere u ovoj lekciji upotrijebite moderni način rada protokola.

## Provjerite svoje razumijevanje

1. Što Inspector prikazuje pri izlistavanju alata?
2. Dokazuje li uspješan lokalni poziv alata da je udaljena implementacija sigurna?

Popis alata opisuje alate dostupne na poslužitelju. Uspješan poziv pomaže
provjeriti ponašanje, ali ne potvrđuje sigurnost udaljene implementacije.

## Što slijedi

Nastavite na temu [MCP sigurnost](../../02-Security/README.md). Zatim proučite
[jednostavnu autentifikaciju](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), i
[sigurnost Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Nakon toga vratite se na [testiranje](../08-testing/README.md) i
[implementaciju](../09-deployment/README.md).

---

## Dodatni resursi

- [MCP Inspector – GitHub repozitorij](https://github.com/modelcontextprotocol/inspector)
- [Specifikacija MCP-a – poruke protokola](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Specifikacija JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->