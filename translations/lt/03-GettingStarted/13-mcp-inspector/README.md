# Derinimas naudojant MCP Inspector

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Planuojama trukmė:** 30–45 min., neįskaitant paruošimo.
**Būtina sąlyga:** [Jūsų pirmasis serveris](../01-first-server/README.md) ir
[Srautu perduodamas HTTP](../06-http-streaming/README.md).

**Mokymosi kelias:** [Ankstesnė tema: srautu perduodamas HTTP](../06-http-streaming/README.md) |
[Kita tema: MCP sauga](../../02-Security/README.md).

> [!NOTE]
> Šiame vadove pateiktuose tinklo pavyzdžiuose naudojamas **srautu perduodamo HTTP** transportas
> (`--transport http`) ir serverio `/mcp` galinis taškas. Senesnis HTTP+SSE
> transporto (`/sse` galinis taškas) MCP specifikacijoje buvo nebenaudojamas `2025-03-26`; naudokite jį
> `--transport sse` tik norėdami išbandyti dar nemigruotus senstelėjusius serverius.

„ **MCP Inspector** yra nepakeičiamas derinimo įrankis, leidžiantis interaktyviai išbandyti ir šalinti MCP serverių triktis, nereikalaujant visos AI prieglobos programos. Įsivaizduokite jį kaip „Postman MCP“ – jame pateikiama vaizdinė sąsaja užklausoms siųsti, atsakymams peržiūrėti ir serverio veikimui suprasti.

## Ko išmoksite

Prijungti Inspector prie serverio, peržiūrėti jo įrankius ir atsakymus bei naudoti klaidų
išsamią informaciją užklausos trikčiai šalinti.

## Kodėl verta naudoti MCP Inspector?

Kurdami MCP serverius dažnai susidursite su šiais iššūkiais:

- **"Ar mano serveris apskritai veikia?"** – Inspector rodo ryšio būseną
- **"Ar mano įrankiai tinkamai užregistruoti?"** – Inspector pateikia visų pasiekiamų įrankių sąrašą
- **"Koks yra atsakymo formatas?"** – Inspector pateikia visus JSON atsakymus
- **"Kodėl šis įrankis neveikia?"** – Inspector rodo išsamius klaidų pranešimus

## Būtinos sąlygos

- Node.js 26.14.0 LTS (naudojama komandų eilutės patikroms)
- npm (įdiegiama kartu su Node.js)
- Bandomas MCP serveris (žr. [3.1 modulis – pirmasis serveris](../01-first-server/README.md))

## Diegimas

Inspector 2.17.0 versijai taikomas [aukštesnio lygio saugos įspėjimas](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Vietoj jos naudokite pataisytą 2.18.0 versiją.

Šioms komandoms reikia, kad Inspector 2.18.0 būtų pasiekiama jūsų npm registre.
Jei registre šios versijos rasti nepavyksta, naudokite
[šaltinio kodo versijos kūrimo instrukcijas](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kaip alternatyvą, skirtą tik CLI, užuot pasirinkę senesnę versiją.

### 1 parinktis: paleidimas naudojant npx (Rekomenduojama greitai išbandyti)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 2 parinktis: įdiegimas visame kompiuteryje

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 3 parinktis: įtraukimas į projektą

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Įtraukite į `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Prisijungimas prie serverio

Pasirinkite protokolo versiją **modernią** naudotojo sąsajoje. CLI komandose būtina nurodyti
`--protocol-era modern`; numatytoji ad hoc taikinio versija gali būti senoji.
Aukščiau pateikta šaltinio kodo versijos kūrimo alternatyva skirta CLI, o ne žiniatinklio naudotojo sąsajai.

Jei reikia išsamaus vietinio pavyzdžio, vadovaukitės
[„TypeScript“ pirmojo serverio vadovu](../01-first-server/solution/typescript/README.md):
įdiekite ir sukurkite jį, tada naudokite jo Inspector CLI komandą, kad išvardytumėte `add`
įrankį. Toliau pateiktose komandose naudojami vietaženklių serverių keliai; pakeiskite juos savo serverio
keliais.

### stdio serveriai (Vietinis procesas)

Serveriams, kurie bendrauja naudodami standartinę įvestį/ir išvestį:

Inspector paleidžia serverį su minimalia aplinka, todėl apvalkalo kintamieji
automatiškai neperduodami. Naudokite `-e` tik neskelbtinoms reikšmėms.
Jei serveriui reikalingi prisijungimo duomenys, naudokite jūsų aplinkai
tinkamą saugų prisijungimo duomenų tvarkymo būdą, o ne įtraukite paslaptis į argumentus.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Komandų argumentai gali būti matomi procesų sąrašuose ir apvalkalo istorijoje. Nedėkite
tikrų prisijungimo duomenų į komandų eilutę.

### Srautu perduodamo HTTP serveriai (Tinklas)

HTTP paslaugomis veikiantiems serveriams:

1. Pirmiausia paleiskite serverį:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Paleiskite Inspector ir prisijunkite:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector sąsajos apžvalga

Toliau pateiktoje koncepcinėje diagramoje pavaizduota Inspector sesija; tai nėra
tikslus dabartinės naudotojo sąsajos ekrano vaizdas:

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

## Įrankių bandymas

### Pasiekiamų įrankių sąrašo peržiūra

Įvesties schema aprašo įrankio priimamus parametrus.

1. Spustelėkite skirtuką **Įrankiai** «
2. Inspector automatiškai iškviečia `tools/list`
3. Matysite visus užregistruotus įrankius ir jų:
   - pavadinimus
   - aprašus
   - įvesties schemas (parametrus)

### Įrankio iškvietimas

1. Sąraše pasirinkite įrankį
2. Formoje užpildykite privalomus parametrus
3. Spustelėkite **Vykdyti įrankį**
4. Rezultatų srityje peržiūrėkite atsakymą

**Pavyzdys: skaičiuotuvo įrankio bandymas**

Tai pavyzdinis rezultatas; tikslus tekstas priklauso nuo serverio.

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

### Įrankių klaidų derinimas

Kai įrankis neveikia, Inspector parodo:

Toliau pateiktas pavyzdinis protokolo klaidos atvejis. Kai kurios įrankių klaidos vietoj to
grąžina įrankio rezultatą su `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Dažniausiai pasitaikantys klaidų kodai:
| Kodas | Reikšmė |
|------|---------|
| -32700 | Analizės klaida (netinkamas JSON) |
| -32600 | Netinkama užklausa |
| -32601 | Metodas nerastas |
| -32602 | Netinkami parametrai |
| -32603 | Vidinė klaida |

---

## Išteklių bandymas

### Išteklių sąrašo peržiūra

URI identifikuoja išteklių; jo MIME tipas nurodo, kokio tipo turinį jis
grąžina, pavyzdžiui, `application/json`.

1. Spustelėkite skirtuką **Ištekliai** «
2. Inspector iškviečia `resources/list`
3. Matysite:
   - išteklių URI
   - pavadinimus ir aprašus
   - MIME tipus

### Ištekliaus skaitymas

1. Pasirinkite išteklių
2. Spustelėkite **Skaityti išteklių**
3. Peržiūrėkite grąžintą turinį

**Pavyzdinė išvestis:** Jūsų serverio išteklius ir turinys skirsis.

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

## Užklausų šablonų bandymas

### Užklausų šablonų sąrašo peržiūra

1. Spustelėkite skirtuką **Užklausų šablonai** «
2. Inspector iškviečia `prompts/list`
3. Peržiūrėkite pasiekiamus užklausų šablonus

### Užklausos šablono gavimas

1. Pasirinkite užklausos šabloną
2. Užpildykite visus privalomus argumentus
3. Spustelėkite **Gauti užklausos šabloną**
4. Peržiūrėkite sugeneruotus užklausos pranešimus

---

## Pranešimų žurnalo analizė

Pranešimų žurnale rodomi MCP protokolo pranešimai. `2026-07-28` neturi
`initialize` sutikimo patvirtinimo, ir užklausos nereikia siųsti pirmiau. Kiekvienas serveris PRIVALO
įgyvendinti `server/discover`; klientas GALI jį iškviesti arba GALI pirmiau siųsti įprastą
užklausą, nes kiekvienoje užklausoje pateikiama jos pačios versija ir galimybės
skiltyje `_meta`.

Toliau pateikti du įrašai yra **dviejų galiojančių eiliškumo variantų pavyzdžiai**, o ne taisyklė,
kurios laikosi Inspector ar kuris nors kitas klientas. Jie sutrumpinti: dėl aiškumo praleisti
privalomi užklausos metaduomenys ir turinys. Neapdorotoms užklausoms naudokite išsamų
[rankinį HTTP pavyzdį](../08-testing/README.md#manual-testing) neapdorotoms užklausoms.

**A pavyzdys: šis klientas pirmiausia aptinka galimybes.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**B pavyzdys: šis klientas praleidžia aptikimą.** `tools/list` yra pirmoji šiuolaikinė
užklausa ir ji sėkminga:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

„ `first-request-without-discovery` veiksmas bendrame
[3.17 laidiniame įraše](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) patikrina
B pavyzdį tikrame serveryje. Paleiskite jį naudodami
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Į ką atkreipti dėmesį

- **Užklausų/ir atsakymų poros**: kiekviena `→` turi turėti atitinkamą `←`
- **Klaidų pranešimai**: Ieškokite `"error"` atsakymuose
- **Trukmė**: Dideli tarpai gali reikšti našumo problemas
- **Protokolo versija**: Kiekvienos užklausos `_meta` nurodo serverio palaikomą versiją `supportedVersions`; nepalaikoma versija grąžina klaidą `-32022`

---

## Integravimas su VS Code

Inspector galite paleisti tiesiogiai iš VS Code:

### launch.json naudojimas

Atidarykite sukurtą [„TypeScript“ pirmojo serverio pavyzdį](../01-first-server/solution/typescript/README.md)
kaip VS Code darbo sritį. Toliau pateiktose konfigūracijose naudojamas jo
`build/index.js`; pirmiausia sukurkite pavyzdį.

Pirmiausia sugeneruokite naują atsitiktinį `MCP_INSPECTOR_API_TOKEN` aplinkoje
naudojamoje paleisti VS Code. Pavyzdžiui, apvalkale, kuriame pasiekiama Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Paleiskite VS Code iš tos aplinkos, kad jos užduotys ir paleidimo konfigūracija
paveldėtų tą pačią reikšmę. Nesidalykite prieigos raktu.

Įtraukite į `.vscode/launch.json`:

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

### Užduočių naudojimas

Įtraukite į `.vscode/tasks.json`:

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

Užduotyje ir naršyklėje naudojamas tas pats aplinkos kintamojo pateiktas prieigos raktas. Užduotis išjungia
pačios Inspector atidaromą naršyklės langą; jos `endsPattern` laukia, kol žiniatinklio
paslauga praneš, kad yra parengta. Laikykite prieigos raktą ir vietinį URL privačiai.

---

## Dažniausi derinimo atvejai

### 1 atvejis: nepavyksta prisijungti prie serverio

**Požymiai:** Inspector rodo „Atjungta“ arba stringa ties „Jungiamasi...“

**Kontrolinis sąrašas:**
1. ✅ Ar teisinga serverio komanda?
2. ✅ Ar įdiegtos visos priklausomybės?
3. ✅ Ar serverio kelias yra absoliutus, arba nurodytas dabartinio katalogo atžvilgiu?
4. ✅ Ar nustatyti būtini aplinkos kintamieji?

**Derinimo veiksmai:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### 2 atvejis: nerodomi įrankiai

**Požymiai:** Skirtuke „Įrankiai“ sąrašas tuščias

**Galimos priežastys:**
1. Įrankiai neužregistruoti inicijuojant serverį
2. Serveris užstrigo po paleidimo
3. `tools/list` tvarkyklė grąžina tuščią masyvą

**Derinimo veiksmai:**
1. Pranešimų žurnale patikrinkite `tools/list` atsakymą
2. Įtraukite registravimo kodą į įrankio registravimo vietą
3. Patikrinkite, ar yra `@mcp.tool()` dekoratoriai (Python)

### 3 atvejis: įrankis grąžina klaidą

**Požymiai:** Iškvietus įrankį grąžinamas klaidos atsakymas

**Derinimo būdas:**
1. Atidžiai perskaitykite klaidos pranešimą
2. Patikrinkite, ar parametrų tipai atitinka schemą
3. Įtraukite try/ir catch su išsamiais klaidų pranešimais
4. Serverio žurnaluose ieškokite dėklo pėdsakų

**Patobulinto klaidų apdorojimo pavyzdys:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### 4 atvejis: tuščias ištekliaus turinys

**Požymiai:** Išteklius grąžinamas, bet jo turinys tuščias arba null

**Kontrolinis sąrašas:**
1. ✅ Failo kelias arba URI nurodytas teisingai
2. ✅ Serveris turi teisę skaityti išteklių
3. ✅ Ištekliaus turinys grąžinamas tinkamai

---

## Išplėstinės Inspector funkcijos

### Pasirinktinės antraštės (HTTP ir SSE)

Šiose komandose naudojamas vietaženklis prieigos raktas. Neperduokite tikrų prisijungimo duomenų
komandų eilutėje, kur juos gali atskleisti kiti procesai arba apvalkalo istorija.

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

### Inspector klaidų dėklo pėdsakai

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (arba `DEBUG`) priverčia Inspector išspausdinti visus dėklo pėdsakus įvykus klaidai. Norėdami pamatyti, ką daro jūsų serveris, peržiūrėkite jo stderr išvestį, kurią Inspector rodo žiniatinklio naudotojo sąsajoje, ir pranešimus istorijos srityje.

### Sesijų įrašymas

Inspector gali eksportuoti pranešimų žurnalus, kad galėtumėte juos vėliau analizuoti:
1. Spustelėkite **Eksportuoti žurnalą** pranešimų srityje
2. Išsaugokite JSON failą
3. Prieš bendrindami pašalinkite prisijungimo duomenis, prieigos raktus, asmens duomenis ir kitą
   neskelbtiną informaciją iš žurnalo.

---

## Geriausia praktika

1. **Bandykite anksti ir dažnai** – naudokite Inspector kurdami, o ne tik tada, kai kas nors sugenda
2. **Pradėkite nuo paprastų dalykų** – prieš sudėtingus įrankių iškvietimus patikrinkite pagrindinį ryšį
3. **Patikrinkite schemą** – daug klaidų kyla dėl parametrų tipų neatitikimo
4. **Perskaitykite klaidų pranešimus** – MCP klaidos paprastai būna informatyvios
5. **Palikite Inspector atidarytą** – jis padeda pastebėti problemas kuriant

---

## Santrauka

Inspector padeda aptikti ir iškviesti serverio funkcijas bei ištirti
atsakymus. Šios pamokos pavyzdžiuose naudokite šiuolaikinio protokolo režimą.

## Pasitikrinkite, ką išmokote

1. Ką Inspector rodo išvardijus įrankius?
2. Ar sėkmingas vietinio įrankio iškvietimas įrodo, kad nuotolinis diegimas yra saugus?

Įrankių sąraše aprašomi pasiekiami serverio įrankiai. Sėkmingas iškvietimas padeda
patikrinti veikimą, tačiau neįrodo nuotolinio diegimo saugumo.

## Kas toliau

Tęskite temą [MCP sauga](../../02-Security/README.md). Tada išnagrinėkite
[paprastą autentifikavimą](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)ir
[Microsoft Entra saugą](../../05-AdvancedTopics/mcp-security-entra/README.md).
Po to grįžkite prie [bandymo](../08-testing/README.md) ir
[diegimo](../09-deployment/README.md).

---

## Papildomi ištekliai

- [MCP Inspector „GitHub“ saugykla](https://github.com/modelcontextprotocol/inspector)
- [MCP specifikacija – protokolo pranešimai](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 specifikacija](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->