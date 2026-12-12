# Ladenie pomocou MCP Inspector

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 30–45 minút bez započítania prípravy.
**Predpokladané znalosti:** [Váš prvý server](../01-first-server/README.md) a
[Streamable HTTP](../06-http-streaming/README.md).

**Postup:** [Predchádzajúca: Streamable HTTP](../06-http-streaming/README.md) |
[Nasledujúca: Zabezpečenie MCP](../../02-Security/README.md).

> [!NOTE]
> Sieťové príklady v tejto príručke používajú prenos **Streamable HTTP** a
> (`--transport http`) koncový bod servera `/mcp` . Starší prenos HTTP+SSE
> prenos (`/sse` koncový bod) bol v špecifikácii MCP označený ako zastaraný `2025-03-26`; používajte ho
> `--transport sse` iba na testovanie starších serverov, ktoré ešte neprešli na nový spôsob.

Nástroj **MCP Inspector** je nevyhnutný nástroj na ladenie, ktorý umožňuje interaktívne testovať a riešiť problémy so servermi MCP bez potreby plnohodnotnej hostiteľskej aplikácie AI. Predstavte si ho ako „Postman pre MCP“ – poskytuje vizuálne rozhranie na odosielanie požiadaviek, zobrazovanie odpovedí a porozumenie správaniu servera.

## Čo sa naučíte

Pripojiť Inspector k serveru, skontrolovať jeho nástroje a odpovede a pomocou podrobností o chybách
riešiť problémy s požiadavkou.

## Prečo používať MCP Inspector?

Pri vytváraní serverov MCP sa často stretnete s týmito problémami:

- **"Je môj server vôbec spustený?"** – Inspector zobrazuje stav pripojenia
- **"Sú moje nástroje správne zaregistrované?"** – Inspector uvádza všetky dostupné nástroje
- **"Aký je formát odpovede?"** – Inspector zobrazuje úplné odpovede JSON
- **"Prečo tento nástroj nefunguje?"** – Inspector zobrazuje podrobné chybové hlásenia

## Predpoklady

- Node.js 26.14.0 LTS (používa sa na kontroly v príkazovom riadku)
- npm (je súčasťou Node.js)
- Server MCP na testovanie (pozrite si [Modul 3.1 – Prvý server](../01-first-server/README.md))

## Inštalácia

Inspector 2.17.0 sa týka [bezpečnostné upozornenie dodávateľa](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Namiesto toho použite opravenú verziu 2.18.0.

Tieto príkazy vyžadujú, aby bol Inspector 2.18.0 dostupný vo vašom registri npm.
Ak register túto verziu nenájde, použite
[pokyny na zostavenie zo zdrojového kódu](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ako alternatívu dostupnú iba cez CLI namiesto použitia staršej verzie.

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

V používateľskom rozhraní vyberte éru protokolu **modernú** . Príkazy CLI musia obsahovať
`--protocol-era modern`; predvolená hodnota pre jednorazový cieľ však môže byť legacy.
Alternatíva zostavenia zo zdrojového kódu sa vzťahuje na CLI, nie na webové používateľské rozhranie.

Ak chcete kompletný lokálny príklad, postupujte podľa
[návodu na vytvorenie prvého servera v TypeScripte](../01-first-server/solution/typescript/README.md):
nainštalujte ho a zostavte, potom pomocou príkazu Inspector CLI vypíšte jeho `add`
nástroj. Nižšie uvedené príkazy používajú zástupné cesty k serveru; nahraďte ich cestami
k vlastnému serveru.

### Servery stdio (Lokálny proces)

Pre servery, ktoré komunikujú cez štandardný vstup/a výstup:

Inspector spúšťa server s minimálnym prostredím, takže premenné shellu
sa automaticky nepreberajú. Používajte `-e` iba pre necitlivé hodnoty.
Pre servery, ktoré vyžadujú prihlasovacie údaje, použite bezpečný mechanizmus na ich správu
vhodný pre vaše prostredie, namiesto vkladania tajných údajov do argumentov.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumenty príkazu sa môžu zobrazovať vo výpisoch procesov a v histórii shellu. Nevkladajte
skutočné prihlasovacie údaje do príkazového riadka.

### Servery Streamable HTTP (Sieť)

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

Nasledujúci koncepčný diagram znázorňuje reláciu nástroja Inspector; nejde o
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

### Zobrazenie dostupných nástrojov

Vstupná schéma opisuje parametre, ktoré nástroj prijíma.

1. Kliknite na kartu **Nástroje** Nástroje
2. Inspector automaticky zavolá `tools/list`
3. Zobrazia sa všetky zaregistrované nástroje s týmito údajmi:
   - Názov nástroja
   - Opis
   - Vstupná schéma (parametre)

### Vyvolanie nástroja

1. Vyberte nástroj zo zoznamu
2. Vyplňte požadované parametre vo formulári
3. Kliknite na **Spustiť nástroj**
4. Zobrazte odpoveď na paneli výsledkov

**Príklad: Testovanie nástroja kalkulačky**

Toto je ilustračný výsledok; presný text závisí od servera.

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

Nasleduje ilustračná chyba protokolu. Niektoré zlyhania nástrojov namiesto toho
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
| -32700 | Chyba analýzy (neplatný JSON) |
| -32600 | Neplatná požiadavka |
| -32601 | Metóda sa nenašla |
| -32602 | Neplatné parametre |
| -32603 | Interná chyba |

---

## Testovanie zdrojov

### Zobrazenie zdrojov

Identifikátor URI označuje zdroj; jeho typ MIME opisuje druh obsahu, ktorý
vracia, napríklad `application/json`.

1. Kliknite na kartu **Zdroje** Zdroje
2. Inspector zavolá `resources/list`
3. Zobrazia sa:
   - Identifikátory URI zdrojov
   - Názvy a opisy
   - Typy MIME

### Čítanie zdroja

1. Vyberte zdroj
2. Kliknite na **Načítať zdroj**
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

### Zobrazenie výziev

1. Kliknite na kartu **Výzvy** Výzvy
2. Inspector zavolá `prompts/list`
3. Zobrazte dostupné šablóny výziev

### Získanie výzvy

1. Vyberte výzvu
2. Vyplňte všetky požadované argumenty
3. Kliknite na **Získať výzvu**
4. Zobrazte vykreslené správy výzvy

---

## Analýza denníka správ

Denník správ zobrazuje správy protokolu MCP. `2026-07-28` nemá žiadne
`initialize` podanie rúk a nemusí mu predchádzať žiadna požiadavka. Každý server MUSÍ
implementovať `server/discover`; klient ho MÔŽE zavolať alebo MÔŽE najprv odoslať bežnú
požiadavku, pretože každá požiadavka obsahuje vlastnú verziu a možnosti
v `_meta`.

Nasledujúce dva výpisy sú **príkladmi dvoch platných poradí**, nie pravidlom
ktorým sa riadi Inspector alebo iný klient. Sú skrátené: kvôli čitateľnosti vynechávajú
povinné metadáta požiadaviek a obsah. Úplné surové požiadavky nájdete v
[manuálnom príklade HTTP](../08-testing/README.md#manual-testing) pre surové požiadavky.

**Príklad A: tento klient najprv zisťuje možnosti.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Príklad B: tento klient zisťovanie preskočí.** `tools/list` je prvá moderná
požiadavka a uspeje:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Krok `first-request-without-discovery` vo zdieľanom
[drôtovom výpise 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) overuje
príklad B na skutočnom serveri. Spustite ho pomocou
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Na čo sa zamerať

- **Požiadavka/dvojice odpovedí**: Každá `→` by mala mať zodpovedajúcu `←`
- **Chybové hlásenia**: Hľadajte `"error"` v odpovediach
- **Časovanie**: Veľké oneskorenia môžu naznačovať problémy s výkonom
- **Verzia protokolu**: Pole `_meta` každej požiadavky uvádza verziu zo servera `supportedVersions`; nepodporovaná verzia vráti chybu `-32022`

---

## Integrácia s VS Code

Inspector môžete spustiť priamo z VS Code:

### Používanie launch.json

Otvorte zostavenú ukážku [prvého servera v TypeScripte](../01-first-server/solution/typescript/README.md)
ako pracovný priestor VS Code. Nasledujúce konfigurácie používajú jej
`build/index.js`; najprv ukážku zostavte.

Najprv vytvorte nové náhodné `MCP_INSPECTOR_API_TOKEN` v prostredí
použitom na spustenie VS Code. Napríklad v shelli, kde je dostupný Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Spustite VS Code z tohto prostredia, aby jeho úlohy a konfigurácia spustenia
zdedili rovnakú hodnotu. Token nikomu neposielajte.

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

### Používanie úloh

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

Úloha a prehliadač používajú rovnaký token z prostredia. Úloha vypne
vlastné okno prehliadača nástroja Inspector; jej `endsPattern` čaká na správu o pripravenosti webovej
služby. Token aj lokálnu adresu URL uchovávajte v tajnosti.

---

## Bežné scenáre ladenia

### Scenár 1: Server sa nepripojí

**Príznaky:** Inspector zobrazuje „Odpojené“ alebo zostáva visieť na „Pripája sa...“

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
3. `tools/list` obslužná rutina vracia prázdne pole

**Postup ladenia:**
1. V denníku správ skontrolujte odpoveď `tools/list` odpoveď
2. Pridajte zaznamenávanie do kódu registrácie nástrojov
3. Overte, či sú prítomné `@mcp.tool()` dekorátory (Python)

### Scenár 3: Nástroj vracia chybu

**Príznaky:** Volanie nástroja vracia chybovú odpoveď

**Postup ladenia:**
1. Pozorne si prečítajte chybové hlásenie
2. Skontrolujte, či sa typy parametrov zhodujú so schémou
3. Pridajte blok try/catch s podrobnými chybovými hláseniami
4. Skontrolujte protokoly servera a vyhľadajte trasovania zásobníka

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
1. ✅ Cesta k súboru alebo identifikátor URI je správny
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

### Trasovania zásobníka pri chybách nástroja Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (alebo `DEBUG`) spôsobí, že Inspector pri zlyhaní vypíše úplné trasovania zásobníka. Ak chcete zistiť, čo server robí, pozrite si jeho výstup stderr, ktorý Inspector zobrazuje vo webovom rozhraní, a správy na paneli histórie.

### Zaznamenávanie relácií

Inspector dokáže exportovať denníky správ na neskoršiu analýzu:
1. Kliknite na **Exportovať denník** na paneli správ
2. Uložte súbor JSON
3. Pred zdieľaním odstráňte z denníka prihlasovacie údaje, tokeny, osobné údaje a ďalšie
   citlivé informácie.

---

## Osvedčené postupy

1. **Testujte včas a často** – Používajte Inspector počas vývoja, nielen keď sa niečo pokazí
2. **Začnite jednoducho** – Pred zložitými volaniami nástrojov otestujte základné pripojenie
3. **Skontrolujte schému** – Mnohé chyby vznikajú pri nesúlade typov parametrov
4. **Čítajte chybové hlásenia** – Chyby MCP zvyčajne obsahujú výstižný opis
5. **Nechajte Inspector otvorený** – Pomáha odhaľovať problémy počas vývoja

---

## Zhrnutie

Inspector pomáha objavovať a volať funkcie servera a skúmať
odpovede. V príkladoch tejto lekcie používajte moderný režim protokolu.

## Overte si porozumenie

1. Čo Inspector zobrazuje pri výpise nástrojov?
2. Dokazuje úspešné lokálne volanie nástroja, že vzdialené nasadenie je zabezpečené?

Zoznam nástrojov opisuje dostupné nástroje servera. Úspešné volanie pomáha
overiť správanie, ale nepotvrdzuje bezpečnosť vzdialeného nasadenia.

## Čo ďalej

Pokračujte na tému [Zabezpečenie MCP](../../02-Security/README.md). Potom si prejdite témy
[jednoduchého overovania](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), a
[zabezpečenia Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Potom sa vráťte k [testovaniu](../08-testing/README.md) a
[nasadzovaniu](../09-deployment/README.md).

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