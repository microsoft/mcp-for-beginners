# Ladění pomocí MCP Inspector

Tato lekce se vztahuje k [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 30–45 minut bez započítání přípravy.
**Předpoklady:** [Váš první server](../01-first-server/README.md) a
[Streamable HTTP](../06-http-streaming/README.md).

**Průvodce:** [Předchozí: Streamable HTTP](../06-http-streaming/README.md) |
[Další: zabezpečení MCP](../../02-Security/README.md).

> [!NOTE]
> Síťové příklady v této příručce používají transport **Streamable HTTP** a
> (`--transport http`) koncový bod serveru `/mcp` . Starší transport HTTP+SSE
> a (`/sse` koncový bod) byly ve specifikaci MCP `2025-03-26`zastaralé; používejte
> `--transport sse` pouze k testování starších serverů, které ještě nepřešly na novější verzi.

Nástroj **MCP Inspector** je nezbytný nástroj pro ladění, který umožňuje interaktivně testovat a řešit potíže se servery MCP, aniž byste potřebovali kompletní hostitelskou aplikaci s AI. Představte si ho jako „Postman pro MCP“ – nabízí vizuální rozhraní k odesílání požadavků, prohlížení odpovědí a zjišťování, jak se váš server chová.

## Co se naučíte

Připojit Inspector k serveru, prohlížet jeho nástroje a odpovědi a využívat podrobnosti o
chybách k řešení potíží s požadavky.

## Proč používat MCP Inspector?

Při vytváření serverů MCP se často setkáte s těmito problémy:

- **"Je můj server vůbec spuštěný?"** – Inspector zobrazuje stav připojení
- **"Jsou mé nástroje správně zaregistrované?"** – Inspector vypíše všechny dostupné nástroje
- **"Jaký je formát odpovědi?"** – Inspector zobrazuje úplné odpovědi JSON
- **"Proč tento nástroj nefunguje?"** – Inspector zobrazuje podrobné chybové zprávy

## Předpoklady

- Node.js 26.14.0 LTS (používaný ke kontrolám z příkazového řádku)
- npm (je součástí Node.js)
- Server MCP k testování (viz [Modul 3.1 – První server](../01-first-server/README.md))

## Instalace

Inspector 2.17.0 je ovlivněn [bezpečnostním upozorněním z upstreamu](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Místo toho použijte opravenou verzi 2.18.0.

Tyto příkazy vyžadují, aby byla verze Inspector 2.18.0 dostupná ve vašem registru npm.
Pokud registr tuto verzi nenajde, použijte
[pokyny k sestavení ze zdrojového kódu](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternativu pouze pro CLI, místo abyste použili starší verzi.

### Možnost 1: Spuštění pomocí npx (Doporučeno pro rychlé testování)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Možnost 2: Globální instalace

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Možnost 3: Přidání do projektu

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Přidejte do `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Připojení k serveru

V uživatelském rozhraní vyberte generaci protokolu **moderní** . Příkazy CLI musí obsahovat
`--protocol-era modern`; výchozí hodnota pro jednorázový cíl může být legacy.
Výše uvedená alternativa se sestavením ze zdrojového kódu pokrývá CLI, nikoli webové uživatelské rozhraní.

Úplný místní příklad najdete v
[průvodci TypeScriptu k vytvoření prvního serveru](../01-first-server/solution/typescript/README.md):
nainstalujte jej a sestavte, potom pomocí příkazu Inspector CLI vypište `add`
nástroj. Níže uvedené příkazy používají zástupné cesty k serveru; nahraďte je cestami
k vlastnímu serveru.

### Servery stdio (Místní proces)

Pro servery, které komunikují prostřednictvím standardního vstupu/a výstupu:

Inspector spouští server s minimálním prostředím, takže proměnné shellu
se automaticky nepředávají. Použijte `-e` pouze pro necitlivé hodnoty.
U serverů vyžadujících přihlašovací údaje použijte bezpečný způsob jejich předávání
vhodný pro vaše prostředí, místo abyste tajné údaje vkládali do argumentů.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumenty příkazů se mohou zobrazit ve výpisech procesů a historii shellu. Nevkládejte
skutečné přihlašovací údaje do příkazového řádku.

### Servery Streamable HTTP (Síť)

Pro servery spuštěné jako služby HTTP:

1. Nejprve spusťte server:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Spusťte Inspector a připojte se:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Přehled rozhraní Inspectoru

Následující koncepční diagram znázorňuje relaci Inspectoru; nejde o
přesný snímek obrazovky aktuálního uživatelského rozhraní:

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

## Testování nástrojů

### Výpis dostupných nástrojů

Vstupní schéma popisuje parametry, které nástroj přijímá.

1. Klikněte na kartu **Nástroje** tab
2. Inspector automaticky zavolá `tools/list`
3. Zobrazí se všechny zaregistrované nástroje s těmito údaji:
   - Název nástroje
   - Popis
   - Vstupní schéma (parametry)

### Volání nástroje

1. Vyberte nástroj ze seznamu
2. Vyplňte ve formuláři požadované parametry
3. Klikněte na **Spustit nástroj**
4. Zobrazte odpověď v panelu výsledků

**Příklad: testování nástroje kalkulačky**

Jde o ilustrativní výsledek; přesné znění závisí na serveru.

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

### Ladění chyb nástrojů

Když nástroj selže, Inspector zobrazí:

Následující příklad představuje protokolovou chybu. Některá selhání nástrojů místo toho
vracejí výsledek nástroje s `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Běžné kódy chyb:
| Kód | Význam |
|------|---------|
| -32700 | Chyba parsování (neplatný JSON) |
| -32600 | Neplatný požadavek |
| -32601 | Metoda nebyla nalezena |
| -32602 | Neplatné parametry |
| -32603 | Interní chyba |

---

## Testování prostředků

### Výpis prostředků

Identifikátor URI označuje prostředek; jeho typ MIME popisuje druh obsahu, který
vrací, například `application/json`.

1. Klikněte na kartu **Prostředky** tab
2. Inspector zavolá `resources/list`
3. Zobrazí se:
   - Identifikátory URI prostředků
   - Názvy a popisy
   - Typy MIME

### Čtení prostředku

1. Vyberte prostředek
2. Klikněte na **Načíst prostředek**
3. Zobrazte vrácený obsah

**Ilustrativní výstup:** Prostředek a jeho obsah na vašem serveru se budou lišit.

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

## Testování výzev

### Výpis výzev

1. Klikněte na kartu **Výzvy** tab
2. Inspector zavolá `prompts/list`
3. Zobrazte dostupné šablony výzev

### Získání výzvy

1. Vyberte výzvu
2. Vyplňte případné požadované argumenty
3. Klikněte na **Získat výzvu**
4. Zobrazte vykreslené zprávy výzvy

---

## Analýza protokolu zpráv

Protokol zpráv zobrazuje zprávy protokolu MCP. `2026-07-28` neprovádí
`initialize` handshake a není nutné, aby mu předcházel požadavek. Každý server MUSÍ
implementovat `server/discover`; klient jej MŮŽE zavolat nebo MŮŽE nejprve odeslat běžný
požadavek, protože každý požadavek obsahuje vlastní verzi a možnosti
v `_meta`.

Níže uvedené dva přepisy jsou **příklady dvou platných pořadí**, nikoli pravidlo
kterým se řídí Inspector nebo jiný klient. Jsou zkrácené: kvůli čitelnosti vynechávají
povinná metadata požadavků a obsah. Úplné příklady
[ručních požadavků HTTP](../08-testing/README.md#manual-testing) najdete u nezpracovaných požadavků.

**Příklad A: tento klient nejprve provede zjišťování.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Příklad B: tento klient zjišťování přeskočí.** `tools/list` je první moderní
požadavek a je úspěšný:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Krok `first-request-without-discovery` v přepisu na vodiči sdíleném
[3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ověřuje
příklad B vůči skutečnému serveru. Spusťte jej pomocí
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Na co se zaměřit

- **Požadavek/dvojice odpovědí**: Každý `→` by měl mít odpovídající `←`
- **Chybové zprávy**: Hledejte `"error"` v odpovědích
- **Časování**: Velké prodlevy mohou ukazovat na problémy s výkonem
- **Verze protokolu**: Pole `_meta` každého požadavku uvádí verzi z `supportedVersions`serveru; nepodporovaná verze vrátí chybu `-32022`

---

## Integrace s VS Code

Inspector můžete spouštět přímo z VS Code:

### Použití souboru launch.json

Otevřete sestavený příklad [prvního serveru v TypeScriptu](../01-first-server/solution/typescript/README.md)
jako pracovní prostor VS Code. Následující konfigurace používají jeho
`build/index.js`; nejprve příklad sestavte.

Nejprve vygenerujte nový náhodný `MCP_INSPECTOR_API_TOKEN` v prostředí
použitém ke spuštění VS Code. Například v shellu s dostupným Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Spusťte VS Code z tohoto prostředí, aby jeho úlohy a konfigurace spouštění
převzaly stejnou hodnotu. Token nikomu nesdělujte.

Přidejte do `.vscode/launch.json`:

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

### Použití úloh

Přidejte do `.vscode/tasks.json`:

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

Úloha a prohlížeč používají stejný token zadaný prostředím. Úloha vypne
vlastní okno prohlížeče Inspectoru; její `endsPattern` čeká na zprávu o připravenosti webové
služby. Token i místní adresu URL uchovávejte v tajnosti.

---

## Běžné scénáře ladění

### Scénář 1: Server se nepřipojí

**Příznaky:** Inspector zobrazuje „Odpojeno“ nebo zůstává viset na „Připojování…“

**Kontrolní seznam:**
1. ✅ Je příkaz serveru správný?
2. ✅ Jsou nainstalované všechny závislosti?
3. ✅ Je cesta k serveru absolutní, nebo relativní k aktuálnímu adresáři?
4. ✅ Jsou nastavené požadované proměnné prostředí?

**Postup ladění:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scénář 2: Nástroje se nezobrazují

**Příznaky:** Karta Nástroje zobrazuje prázdný seznam

**Možné příčiny:**
1. Nástroje nebyly zaregistrovány při inicializaci serveru
2. Server po spuštění havaroval
3. `tools/list` obslužná rutina vrací prázdné pole

**Postup ladění:**
1. V protokolu zpráv zkontrolujte odpověď `tools/list` zprávy
2. Přidejte do kódu registrace nástrojů protokolování
3. Ověřte, zda jsou přítomny `@mcp.tool()` dekorátory (Pythonu)

### Scénář 3: Nástroj vrací chybu

**Příznaky:** Volání nástroje vrací chybovou odpověď

**Postup ladění:**
1. Pečlivě si přečtěte chybovou zprávu
2. Zkontrolujte, zda typy parametrů odpovídají schématu
3. Přidejte try/catch s podrobnými chybovými zprávami
4. Zkontrolujte výpisy serveru, zda neobsahují trasování zásobníku

**Příklad lepšího zpracování chyb:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scénář 4: Obsah prostředku je prázdný

**Příznaky:** Prostředek se vrátí, ale jeho obsah je prázdný nebo null

**Kontrolní seznam:**
1. ✅ Cesta k souboru nebo URI je správná
2. ✅ Server má oprávnění ke čtení prostředku
3. ✅ Obsah prostředku se vrací správně

---

## Pokročilé funkce Inspectoru

### Vlastní hlavičky (HTTP a SSE)

Tyto příkazy používají zástupný token. Skutečné přihlašovací údaje nepředávejte
na příkazovém řádku, kde by je mohly odhalit jiné procesy nebo historie shellu.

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

### Trasování zásobníku při chybách Inspectoru

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (nebo `DEBUG`) způsobí, že Inspector při selhání vypíše úplné trasování zásobníku. Chcete-li zjistit, co váš server dělá, podívejte se na jeho výstup stderr, který Inspector zobrazuje ve webovém uživatelském rozhraní, a na zprávy v panelu historie.

### Záznam relací

Inspector může exportovat protokoly zpráv k pozdější analýze:
1. Klikněte na **Exportovat protokol** v panelu zpráv
2. Uložte soubor JSON
3. Před sdílením z protokolu odstraňte přihlašovací údaje, tokeny, osobní údaje i další
   citlivé informace.

---

## Doporučené postupy

1. **Testujte včas a často** – Inspector používejte při vývoji, nejen když se něco pokazí
2. **Začněte jednoduše** – Než začnete testovat složitá volání nástrojů, ověřte základní připojení
3. **Zkontrolujte schéma** – Mnoho chyb způsobují neshody v typech parametrů
4. **Čtěte chybové zprávy** – Chyby MCP bývají obvykle výstižné
5. **Nechávejte Inspector otevřený** – Pomáhá odhalovat problémy během vývoje

---

## Shrnutí

Inspector vám pomůže zjišťovat a volat funkce serveru a zkoumat
odpovědi. V příkladech této lekce používejte moderní režim protokolu.

## Ověřte si znalosti

1. Co Inspector zobrazí při výpisu nástrojů?
2. Dokazuje úspěšné místní volání nástroje, že je vzdálené nasazení zabezpečené?

Seznam nástrojů popisuje dostupné nástroje serveru. Úspěšné volání pomáhá
ověřit chování, ale nepotvrzuje zabezpečení vzdáleného nasazení.

## Co bude dál

Pokračujte na [zabezpečení MCP](../../02-Security/README.md). Poté si projděte
[jednoduché ověřování](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)a
[zabezpečení Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Poté se vraťte k [testování](../08-testing/README.md) a
[nasazení](../09-deployment/README.md).

---

## Další zdroje

- [Repozitář MCP Inspector na GitHubu](https://github.com/modelcontextprotocol/inspector)
- [Specifikace MCP – zprávy protokolu](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Specifikace JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->