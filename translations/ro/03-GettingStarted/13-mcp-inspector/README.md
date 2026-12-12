# Depanarea cu MCP Inspector

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Estimare de timp:** 30–45 de minute, fără timpul necesar configurării.
**Condiție prealabilă:** [Primul tău server](../01-first-server/README.md) și
[HTTP cu fluxuri](../06-http-streaming/README.md).

**Parcurs:** [Anterior: HTTP cu fluxuri](../06-http-streaming/README.md) |
[Următorul: Securitatea MCP](../../02-Security/README.md).

> [!NOTE]
> Exemplele de rețea din acest ghid folosesc transportul **HTTP cu fluxuri** și
> (`--transport http`) endpointul serverului `/mcp` punct final. Vechiul transport HTTP+SSE
> transport (`/sse` endpoint) a fost depreciat în specificația MCP `2025-03-26`; folosiți
> `--transport sse` numai pentru a testa servere vechi care nu au migrat încă.

Instrumentul **MCP Inspector** este esențial pentru depanare și vă permite să testați și să depanați interactiv serverele MCP fără să aveți nevoie de o aplicație gazdă AI completă. Gândiți-vă la el ca la „Postman pentru MCP” – oferă o interfață vizuală pentru trimiterea solicitărilor, vizualizarea răspunsurilor și înțelegerea comportamentului serverului.

## Ce vei învăța

Să conectezi Inspector la un server, să-i examinezi instrumentele și răspunsurile și să folosești detaliile
erorilor pentru a depana o solicitare.

## De ce să folosești MCP Inspector?

La crearea serverelor MCP, te vei confrunta adesea cu următoarele provocări:

- **"Serverul meu este măcar în funcțiune?"** – Inspector afișează starea conexiunii
- **"Instrumentele mele sunt înregistrate corect?"** – Inspector listează toate instrumentele disponibile
- **"Care este formatul răspunsului?"** – Inspector afișează răspunsurile JSON complete
- **"De ce nu funcționează acest instrument?"** – Inspector afișează mesaje de eroare detaliate

## Cerințe preliminare

- Node.js 26.14.0 LTS (folosit pentru verificări în linia de comandă)
- npm (este inclus cu Node.js)
- Un server MCP de testat (vezi [Modulul 3.1 – Primul server](../01-first-server/README.md))

## Instalare

Inspector 2.17.0 este afectat de o [recomandare de securitate din amonte](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Folosiți în schimb versiunea corectată 2.18.0.

Pentru aceste comenzi, Inspector 2.18.0 trebuie să fie disponibil în registrul npm.
Dacă registrul nu găsește această versiune, folosiți
[instrucțiunile pentru compilarea din sursă](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pentru o alternativă exclusiv pentru CLI, în loc să folosiți o versiune mai veche.

### Opțiunea 1: Rulare cu npx (Recomandat pentru testare rapidă)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opțiunea 2: Instalare globală

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opțiunea 3: Adăugare la proiect

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Adăugați la `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Conectarea la server

Selectați generația protocolului **modern** în interfața utilizatorului. Comenzile CLI trebuie să includă
`--protocol-era modern`; valoarea implicită pentru o țintă ad hoc poate fi cea veche.
Alternativa de compilare din sursă de mai sus este pentru CLI, nu pentru interfața web.

Pentru un exemplu local complet, urmați
[ghidul TypeScript pentru primul server](../01-first-server/solution/typescript/README.md):
instalați-l și compilați-l, apoi folosiți comanda Inspector CLI pentru a lista `add`
instrumentul. Comenzile de mai jos folosesc căi substituente pentru server; înlocuiți-le cu căile
serverului propriu.

### Servere stdio (Proces local)

Pentru servere care comunică prin intrarea standard/și ieșirea standard:

Inspector pornește serverul cu un mediu minimal, astfel încât variabilele shell
nu sunt transmise automat. Folosiți `-e` numai pentru valori care nu sunt sensibile.
Pentru servere care necesită acreditări, folosiți un mecanism securizat pentru acreditări,
adecvat mediului dumneavoastră, în loc să includeți secretele în argumente.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumentele comenzilor pot apărea în listele de procese și în istoricul shellului. Nu
includeți acreditări reale în linia de comandă.

### Servere HTTP cu fluxuri (Rețea)

Pentru serverele care rulează ca servicii HTTP:

1. Porniți mai întâi serverul:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Lansați Inspector și conectați-vă:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Prezentarea interfeței Inspector

Următoarea diagramă conceptuală ilustrează o sesiune Inspector; nu este
o captură de ecran exactă a interfeței actuale:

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

## Testarea instrumentelor

### Listarea instrumentelor disponibile

O schemă de intrare descrie parametrii acceptați de un instrument.

1. Faceți clic pe fila **Instrumente** din
2. Inspector apelează automat `tools/list`
3. Veți vedea toate instrumentele înregistrate, împreună cu:
   - Numele instrumentului
   - Descrierea
   - Schema de intrare (parametrii)

### Apelarea unui instrument

1. Selectați un instrument din listă
2. Completați parametrii obligatorii în formular
3. Faceți clic pe **Execută instrumentul**
4. Vizualizați răspunsul în panoul cu rezultate

**Exemplu: testarea unui instrument de calcul**

Acesta este un rezultat ilustrativ; textul exact depinde de server.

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

### Depanarea erorilor instrumentelor

Când un instrument eșuează, Inspector afișează:

Următorul exemplu este o eroare de protocol ilustrativă. Unele erori ale instrumentelor, în schimb,
returnează un rezultat al instrumentului cu `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Coduri de eroare frecvente:
| Cod | Semnificație |
|------|---------|
| -32700 | Eroare de analiză (JSON nevalid) |
| -32600 | Solicitare nevalidă |
| -32601 | Metodă negăsită |
| -32602 | Parametri nevalizi |
| -32603 | Eroare internă |

---

## Testarea resurselor

### Listarea resurselor

Un URI identifică o resursă; tipul MIME descrie tipul de conținut pe care îl
returnează, de exemplu `application/json`.

1. Faceți clic pe fila **Resurse** din
2. Inspector apelează `resources/list`
3. Veți vedea:
   - URI-urile resurselor
   - Numele și descrierile
   - Tipurile MIME

### Citirea unei resurse

1. Selectați o resursă
2. Faceți clic pe **Citește resursa**
3. Vizualizați conținutul returnat

**Rezultat ilustrativ:** Resursa și conținutul serverului dumneavoastră vor fi diferite.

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

## Testarea prompturilor

### Listarea prompturilor

1. Faceți clic pe fila **Prompturi** din
2. Inspector apelează `prompts/list`
3. Vizualizați șabloanele de prompt disponibile

### Obținerea unui prompt

1. Selectați un prompt
2. Completați toate argumentele obligatorii
3. Faceți clic pe **Obține promptul**
4. Consultați mesajele promptului randat

---

## Analiza jurnalului de mesaje

Jurnalul de mesaje afișează mesajele protocolului MCP. `2026-07-28` nu are
`initialize` handshake, iar nicio solicitare nu trebuie să o preceadă. Fiecare server TREBUIE să
implementeze `server/discover`; un client POATE să-l apeleze sau POATE trimite mai întâi o
solicitare obișnuită, deoarece fiecare solicitare conține propria versiune și propriile capabilități
în `_meta`.

Cele două transcrieri de mai jos sunt **exemple pentru două ordonări valide**, nu o regulă
urmată de Inspector sau de orice alt client. Sunt prescurtate: omit
metadatele obligatorii ale solicitărilor și conținutul, pentru lizibilitate. Folosiți exemplul HTTP
[manual complet](../08-testing/README.md#manual-testing) pentru solicitări brute.

**Exemplul A: acest client face mai întâi descoperirea.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Exemplul B: acest client omite descoperirea.** `tools/list` este prima solicitare modernă
și reușește:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Pasul `first-request-without-discovery` din
[transcrierea de pe fir 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) verifică
Exemplul B pe un server real. Rulați-l cu
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### La ce să fii atent

- **Solicitare/Perechi răspuns**: Fiecare `→` ar trebui să aibă un element corespunzător `←`
- **Mesaje de eroare**: Căutați `"error"` în răspunsuri
- **Durată**: Intervalele mari pot indica probleme de performanță
- **Versiunea protocolului**: Fiecare solicitare `_meta` declară o versiune din partea serverului `supportedVersions`; o versiune neacceptată returnează eroarea `-32022`

---

## Integrarea cu VS Code

Puteți rula Inspector direct din VS Code:

### Folosirea launch.json

Deschideți exemplul compilat [primului server TypeScript](../01-first-server/solution/typescript/README.md)
ca spațiu de lucru VS Code. Configurațiile următoare folosesc
`build/index.js`; mai întâi compilați exemplul.

Mai întâi, generați un `MCP_INSPECTOR_API_TOKEN` aleatoriu nou în mediul
folosit pentru a porni VS Code. De exemplu, într-un shell cu Node.js disponibil:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Porniți VS Code din acel mediu, astfel încât sarcinile și configurația de lansare
să moștenească aceeași valoare. Nu partajați tokenul.

Adăugați la `.vscode/launch.json`:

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

### Folosirea sarcinilor

Adăugați la `.vscode/tasks.json`:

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

Sarcina și browserul folosesc același token furnizat prin mediu. Sarcina dezactivează
fereastra de browser proprie a Inspector; parametrul său `endsPattern` așteaptă mesajul de disponibilitate al serviciului web. Păstrați tokenul și adresa URL locală
private.

---

## Scenarii frecvente de depanare

### Scenariul 1: serverul nu se conectează

**Simptome:** Inspector afișează „Deconectat” sau rămâne blocat la „Se conectează...”

**Listă de verificare:**
1. ✅ Comanda serverului este corectă?
2. ✅ Sunt instalate toate dependențele?
3. ✅ Calea serverului este absolută sau relativă la directorul curent?
4. ✅ Sunt setate variabilele de mediu obligatorii?

**Pași de depanare:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenariul 2: instrumentele nu apar

**Simptome:** Fila Instrumente afișează o listă goală

**Cauze posibile:**
1. Instrumentele nu au fost înregistrate la inițializarea serverului
2. Serverul s-a blocat după pornire
3. `tools/list` gestorul returnează o matrice goală

**Pași de depanare:**
1. Verificați dacă jurnalul de mesaje conține răspunsul `tools/list` răspuns
2. Adăugați înregistrarea în jurnal în codul de înregistrare a instrumentului
3. Verificați dacă sunt prezente `@mcp.tool()` decoratoarele (Python)

### Scenariul 3: instrumentul returnează o eroare

**Simptome:** Apelul instrumentului returnează un răspuns de eroare

**Abordare de depanare:**
1. Citiți cu atenție mesajul de eroare
2. Verificați dacă tipurile parametrilor corespund schemei
3. Adăugați un bloc try/catch cu mesaje de eroare detaliate
4. Verificați dacă jurnalele serverului conțin urme de stivă

**Exemplu de tratare îmbunătățită a erorilor:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenariul 4: conținutul resursei este gol

**Simptome:** Resursa este returnată, dar conținutul este gol sau null

**Listă de verificare:**
1. ✅ Calea fișierului sau URI-ul este corect
2. ✅ Serverul are permisiunea de a citi resursa
3. ✅ Conținutul resursei este returnat corect

---

## Funcții avansate Inspector

### Anteturi personalizate (HTTP și SSE)

Aceste comenzi folosesc un token substituent. Evitați să transmiteți acreditări reale în
linia de comandă, unde alte procese sau istoricul shellului le-ar putea expune.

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

### Urme de stivă pentru erorile Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (sau `DEBUG`) face ca Inspector să afișeze urmele complete ale stivei atunci când eșuează. Pentru a vedea ce face serverul, consultați rezultatul stderr, afișat de Inspector în interfața web, și mesajele din panoul istoricului.

### Înregistrarea sesiunilor

Inspector poate exporta jurnalele de mesaje pentru analize ulterioare:
1. Faceți clic pe **Exportă jurnalul** în panoul de mesaje
2. Salvați fișierul JSON
3. Înainte de partajare, eliminați acreditările, tokenurile, datele cu caracter personal și alte
   informații sensibile din jurnal.

---

## Bune practici

1. **Testați devreme și des** – Folosiți Inspector în timpul dezvoltării, nu doar când apar probleme
2. **Începeți simplu** – Testați conectivitatea de bază înainte de apeluri complexe ale instrumentelor
3. **Verificați schema** – Multe erori sunt cauzate de nepotriviri între tipurile parametrilor
4. **Citiți mesajele de eroare** – Erorile MCP sunt de obicei descriptive
5. **Țineți Inspector deschis** – Vă ajută să detectați problemele pe măsură ce dezvoltați

---

## Rezumat

Inspector vă ajută să descoperiți și să apelați funcțiile serverului și să analizați
răspunsurile. Folosiți modul de protocol modern pentru exemplele din această lecție.

## Verifică-ți înțelegerea

1. Ce afișează Inspector când listați instrumentele?
2. Dovedește un apel local reușit al unui instrument că o implementare la distanță este sigură?

Lista instrumentelor descrie instrumentele disponibile pe server. Un apel reușit ajută
la verificarea comportamentului, dar nu demonstrează că o implementare la distanță este sigură.

## Ce urmează

Continuați cu [Securitatea MCP](../../02-Security/README.md). Apoi parcurgeți
[autentificarea simplă](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), și
[securitatea Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
După aceea, reveniți la [testare](../08-testing/README.md) și
[implementare](../09-deployment/README.md).

---

## Resurse suplimentare

- [Depozitul GitHub MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Specificația MCP – Mesaje de protocol](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Specificația JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->