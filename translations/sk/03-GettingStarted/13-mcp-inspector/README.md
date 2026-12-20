# Ladenie pomocou MCP Inspector

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 30–45 minút, bez času na nastavenie.
**Predpokladané znalosti:** [Váš prvý server](../01-first-server/README.md) a
[Streamable HTTP](../06-http-streaming/README.md).

**Postup:** [Predchádzajúce: Streamable HTTP](../06-http-streaming/README.md) |
[Nasledujúce: Zabezpečenie MCP](../../02-Security/README.md).

> [!NOTE]
> Sieťové príklady v tejto príručke používajú **Streamable HTTP** prenos
> (`--transport http`) a `/mcp` koncový bod servera. Starší prenos HTTP+SSE
> prenos (`/sse` koncový bod) bol v špecifikácii MCP označený za zastaraný `2025-03-26`; používajte
> `--transport sse` iba na testovanie starších serverov, ktoré ešte neprešli na novší spôsob.

Nástroj **MCP Inspector** je nevyhnutným nástrojom na ladenie, ktorý vám umožňuje interaktívne testovať a riešiť problémy so servermi MCP bez potreby úplnej hostiteľskej aplikácie AI. Predstavte si ho ako „Postman pre MCP“ – poskytuje vizuálne rozhranie na odosielanie požiadaviek, zobrazovanie odpovedí a pochopenie správania servera.

## Čo sa naučíte

Pripojíte Inspector k serveru, skontrolujete jeho nástroje a odpovede a pomocou podrobností o
chybách vyriešite problémy s požiadavkou.

## Prečo používať MCP Inspector?

Pri vytváraní serverov MCP sa často stretnete s týmito problémami:

- **"Je môj server vôbec spustený?"** – Inspector zobrazuje stav pripojenia
- **"Sú moje nástroje správne zaregistrované?"** – Inspector zobrazuje zoznam všetkých dostupných nástrojov
- **"Aký je formát odpovede?"** – Inspector zobrazuje úplné odpovede vo formáte JSON
- **"Prečo tento nástroj nefunguje?"** – Inspector zobrazuje podrobné chybové hlásenia

## Predpoklady

- Node.js 26.14.0 LTS (používa sa pri kontrolách v príkazovom riadku)
- npm (je súčasťou Node.js)
- Server MCP na testovanie (pozrite si [Modul 3.1 – Prvý server](../01-first-server/README.md))

## Inštalácia

Verzia Inspector 2.17.0 je ovplyvnená [bezpečnostným upozornením upstream projektu](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Namiesto nej použite opravenú verziu 2.18.0.

Tieto príkazy vyžadujú, aby bola verzia Inspector 2.18.0 dostupná vo vašom registri npm.
Ak register túto verziu nenájde, namiesto použitia staršej verzie postupujte podľa
[pokynov na zostavenie zo zdrojového kódu](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a použite alternatívu určenú iba pre CLI.

### Možnosť 1: Spustenie pomocou npx (Odporúčané na rýchle testovanie)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Možnosť 2: Globálna inštalácia

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Možnosť 3: Pridanie do projektu

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Pridajte do `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Pripojenie k serveru

Vyberte generáciu protokolu **modernú** v používateľskom rozhraní. Príkazy CLI musia obsahovať
`--protocol-era modern`; pri jednorazovom cieli môže byť predvolená hodnota legacy.
Vyššie uvedená alternatíva zostavenia zo zdrojového kódu sa týka CLI, nie webového používateľského rozhrania.

Úplný lokálny príklad nájdete v
[návode na vytvorenie prvého servera v TypeScripte](../01-first-server/solution/typescript/README.md):
nainštalujte ho a zostavte, potom pomocou príkazu Inspector CLI vypíšte zoznam `add`
nástroja. Nižšie uvedené príkazy používajú zástupné cesty k serveru; nahraďte ich cestami
k vlastnému serveru.

### Servery stdio (Lokálny proces)

Pre servery komunikujúce prostredníctvom štandardného vstupu/a výstupu:

Inspector spúšťa server s minimálnym prostredím, preto premenné shellu
sa automaticky nepreposielajú. Používajte `-e` iba pre necitlivé hodnoty.
Pre servery, ktoré vyžadujú prihlasovacie údaje, použite bezpečný spôsob ich správy
vhodný pre vaše prostredie, namiesto toho, aby ste ich vkladali do argumentov.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumenty príkazu sa môžu zobrazovať vo výpise procesov a v histórii shellu. Nevkladajte
skutočné prihlasovacie údaje do príkazového riadka.

### Servery Streamable HTTP (Sieťové)

Pre servery spustené ako služby HTTP:

1. Najprv spustite server:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Spustite Inspector a pripojte sa:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Prehľad rozhrania Inspector

Nasledujúci koncepčný diagram znázorňuje reláciu Inspector; nejde o
presnú snímku aktuálneho používateľského rozhrania:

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

## Testovanie nástrojov

### Zobrazenie zoznamu dostupných nástrojov

Vstupná schéma opisuje parametre, ktoré nástroj prijíma.

1. Kliknite na kartu **Nástroje** tab
2. Inspector automaticky zavolá `tools/list`
3. Zobrazia sa všetky zaregistrované nástroje s týmito údajmi:
   - Názov nástroja
   - Opis
   - Vstupná schéma (parametre)

### Vyvolanie nástroja

1. Vyberte nástroj zo zoznamu
2. Do formulára zadajte požadované parametre
3. Kliknite na **Spustiť nástroj**
4. Zobrazte odpoveď na paneli výsledkov

**Príklad: Testovanie nástroja kalkulačky**

Toto je ilustračný výsledok; presné znenie závisí od servera.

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

### Ladenie chýb nástrojov

Keď nástroj zlyhá, Inspector zobrazí:

Nasledujúci príklad znázorňuje chybu protokolu. Niektoré zlyhania nástrojov namiesto toho
vracajú výsledok nástroja s `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Bežné kódy chýb:
| Kód | Význam |
|------|---------|
| -32700 | Chyba pri analýze (neplatný JSON) |
| -32600 | Neplatná požiadavka |
| -32601 | Metóda sa nenašla |
| -32602 | Neplatné parametre |
| -32603 | Interná chyba |

---

## Testovanie zdrojov

### Zobrazenie zoznamu zdrojov

URI identifikuje zdroj; jeho typ MIME opisuje druh obsahu, ktorý
vracia, napríklad `application/json`.

1. Kliknite na kartu **Zdroje** tab
2. Inspector zavolá `resources/list`
3. Zobrazí sa:
   - URI zdrojov
   - Názvy a opisy
   - Typy MIME

### Čítanie zdroja

1. Vyberte zdroj
2. Kliknite na **Čítať zdroj**
3. Zobrazte vrátený obsah

**Ilustračný výstup:** Zdroj a obsah na vašom serveri sa budú líšiť.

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

## Testovanie výziev

### Zobrazenie zoznamu výziev

1. Kliknite na kartu **Výzvy** tab
2. Inspector zavolá `prompts/list`
3. Zobrazte dostupné šablóny výziev

### Získanie výzvy

1. Vyberte výzvu
2. Vyplňte požadované argumenty
3. Kliknite na **Získať výzvu**
4. Zobrazte vykreslené správy výzvy

---

## Analýza denníka správ

Denník správ zobrazuje správy protokolu MCP. `2026-07-28` nemá
`initialize` potrasenie rukou a pred ním nemusí byť žiadna požiadavka. Každý server MUSÍ
implementovať `server/discover`; klient ho MÔŽE zavolať alebo MÔŽE najprv odoslať bežnú
požiadavku, pretože každá požiadavka obsahuje vlastnú verziu a možnosti
v `_meta`.

Nasledujúce dva prepisy sú **príkladmi dvoch platných poradí**, nie pravidlom
ktorým sa riadi Inspector alebo iný klient. Sú skrátené: kvôli čitateľnosti vynechávajú
povinné metadáta požiadaviek a obsah. Úplný príklad nájdete v
[manuálnom príklade HTTP](../08-testing/README.md#manual-testing) pre surové požiadavky.

**Príklad A: tento klient najprv zisťuje informácie.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Príklad B: tento klient zisťovanie vynecháva.** `tools/list` je prvá moderná
požiadavka a uspeje:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Krok `first-request-without-discovery` v spoločnom
[prepisovaní komunikácie 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) overuje
príklad B na skutočnom serveri. Spustite ho pomocou
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Na čo sa zamerať

- **Požiadavka/dvojice odpovedí**: Každá `→` by mala mať zodpovedajúcu `←`
- **Chybové hlásenia**: Hľadajte `"error"` v odpovediach
- **Časovanie**: Veľké časové odstupy môžu naznačovať problémy s výkonom
- **Verzia protokolu**: Pole `_meta` každej požiadavky uvádza verziu zo servera `supportedVersions`; nepodporovaná verzia spôsobí chybu `-32022`

---

## Integrácia s VS Code

Inspector môžete spustiť priamo z VS Code:

### Použitie launch.json

Otvorte zostavenú ukážku [prvého servera v TypeScripte](../01-first-server/solution/typescript/README.md)
ako pracovný priestor VS Code. Nasledujúce konfigurácie používajú jeho
`build/index.js`; najprv zostavte ukážku.

Najprv vygenerujte nový náhodný `MCP_INSPECTOR_API_TOKEN` v prostredí
použitom na spustenie VS Code. Napríklad v shelli s dostupným Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Spustite VS Code z tohto prostredia, aby jeho úlohy a konfigurácia spúšťania
zdedili rovnakú hodnotu. Token nikomu neposkytujte.

Pridajte do `.vscode/launch.json`:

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

### Použitie úloh

Pridajte do `.vscode/tasks.json`:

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

Úloha a prehliadač používajú ten istý token z prostredia. Úloha vypne
vlastné okno prehliadača nástroja Inspector; jej `endsPattern` čaká na správu o pripravenosti webovej
služby. Token a lokálnu adresu URL chráňte ako súkromné.

---

## Bežné scenáre ladenia

### Scenár 1: Server sa nepripojí

**Príznaky:** Inspector zobrazuje „Odpojené“ alebo zostane visieť na stave „Pripájanie...“

**Kontrolný zoznam:**
1. ✅ Je príkaz servera správny?
2. ✅ Sú nainštalované všetky závislosti?
3. ✅ Je cesta k serveru absolútna alebo relatívna k aktuálnemu adresáru?
4. ✅ Sú nastavené požadované premenné prostredia?

**Postup ladenia:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenár 2: Nástroje sa nezobrazujú

**Príznaky:** Karta Nástroje zobrazuje prázdny zoznam

**Možné príčiny:**
1. Nástroje neboli zaregistrované počas inicializácie servera
2. Server po spustení zlyhal
3. `tools/list` obslužná funkcia vracia prázdne pole

**Postup ladenia:**
1. Skontrolujte, či denník správ obsahuje odpoveď `tools/list` odpovede
2. Pridajte protokolovanie do kódu registrácie nástroja
3. Overte, či sú prítomné `@mcp.tool()` dekorátory (Python)

### Scenár 3: Nástroj vracia chybu

**Príznaky:** Volanie nástroja vracia chybovú odpoveď

**Postup ladenia:**
1. Pozorne si prečítajte chybové hlásenie
2. Skontrolujte, či typy parametrov zodpovedajú schéme
3. Pridajte blok try/catch s podrobnými chybovými hláseniami
4. Skontrolujte, či protokoly servera neobsahujú trasovania zásobníka

**Príklad vylepšeného spracovania chýb:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenár 4: Obsah zdroja je prázdny

**Príznaky:** Zdroj sa vráti, ale jeho obsah je prázdny alebo null

**Kontrolný zoznam:**
1. ✅ Cesta k súboru alebo URI je správna
2. ✅ Server má povolenie na čítanie zdroja
3. ✅ Obsah zdroja sa vracia správne

---

## Pokročilé funkcie nástroja Inspector

### Vlastné hlavičky (HTTP a SSE)

Tieto príkazy používajú zástupný token. Nevkladajte skutočné prihlasovacie údaje do
príkazového riadka, kde by ich mohli odhaliť iné procesy alebo história shellu.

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

### Trasovania zásobníka pri chybách Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (alebo `DEBUG`) spôsobí, že Inspector pri zlyhaní vypíše úplné trasovanie zásobníka. Ak chcete zistiť, čo robí váš server, pozrite si jeho výstup stderr, ktorý Inspector zobrazuje vo webovom používateľskom rozhraní, a správy na paneli histórie.

### Nahrávanie relácií

Inspector dokáže exportovať denníky správ na neskoršiu analýzu:
1. Kliknite na **Exportovať denník** na paneli správ
2. Uložte súbor JSON
3. Pred zdieľaním odstráňte z denníka prihlasovacie údaje, tokeny, osobné údaje a ďalšie
   citlivé informácie.

---

## Osvedčené postupy

1. **Testujte včas a často** – Používajte Inspector počas vývoja, nielen keď sa niečo pokazí
2. **Začnite jednoducho** – Pred zložitými volaniami nástrojov otestujte základné pripojenie
3. **Skontrolujte schému** – Mnohé chyby spôsobuje nesúlad typov parametrov
4. **Čítajte chybové hlásenia** – Chyby MCP sú zvyčajne výstižne opísané
5. **Nechajte Inspector otvorený** – Pomáha odhaľovať problémy počas vývoja

---

## Zhrnutie

Inspector vám pomáha vyhľadávať a volať funkcie servera a skúmať
odpovede. V príkladoch tejto lekcie používajte moderný režim protokolu.

## Overte si porozumenie

1. Čo zobrazuje Inspector pri vypísaní zoznamu nástrojov?
2. Dokazuje úspešné lokálne volanie nástroja, že vzdialené nasadenie je zabezpečené?

Zoznam nástrojov opisuje dostupné nástroje servera. Úspešné volanie pomáha
overiť správanie, ale nepotvrdzuje bezpečnosť vzdialeného nasadenia.

## Čo ďalej

Pokračujte témou [Zabezpečenie MCP](../../02-Security/README.md). Potom si prejdite
[jednoduché overovanie totožnosti](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), ako aj
[zabezpečenie Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Potom sa vráťte k [testovaniu](../08-testing/README.md) a
[nasadeniu](../09-deployment/README.md).

---

## Ďalšie zdroje

- [Úložisko MCP Inspector na GitHube](https://github.com/modelcontextprotocol/inspector)
- [Špecifikácia MCP – správy protokolu](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Špecifikácia JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->