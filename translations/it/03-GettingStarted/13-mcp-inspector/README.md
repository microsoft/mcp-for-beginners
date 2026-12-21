# Debugging con MCP Inspector

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante. **Stima dei tempi:** 30–45 minuti, esclusa la configurazione.
**Prerequisito:** [Il tuo primo server](../01-first-server/README.md) e
[Streamable HTTP](../06-http-streaming/README.md).

**Percorso:** [Precedente: Streamable HTTP](../06-http-streaming/README.md) |
[Successivo: sicurezza MCP](../../02-Security/README.md).

> [!NOTE]
> Gli esempi di rete in questa guida usano il **Streamable HTTP** trasporto
> (`--transport http`) e l' `/mcp` endpoint. Il precedente HTTP+SSE
> trasporto (`/sse` endpoint) è stato deprecato nella specifica MCP `2025-03-26`; usa
> `--transport sse` solo per testare server legacy che non sono ancora stati migrati.

L' **MCP Inspector** è uno strumento essenziale per il debugging che ti permette di testare e risolvere interattivamente i problemi dei tuoi server MCP, senza dover ricorrere a un'applicazione host AI completa. Pensalo come a «Postman per MCP»: offre un'interfaccia visiva per inviare richieste, visualizzare le risposte e capire come si comporta il tuo server.

## Cosa imparerai

Collegare Inspector a un server, esaminarne gli strumenti e le risposte e usare i dettagli degli errori
per risolvere i problemi di una richiesta.

## Perché usare MCP Inspector?

Quando crei server MCP, ti capiterà spesso di affrontare queste difficoltà:

- **"Il mio server è davvero in esecuzione?"** - Inspector mostra lo stato della connessione
- **"I miei strumenti sono registrati correttamente?"** - Inspector elenca tutti gli strumenti disponibili
- **"Qual è il formato della risposta?"** - Inspector mostra le risposte JSON complete
- **"Perché questo strumento non funziona?"** - Inspector mostra messaggi di errore dettagliati

## Prerequisiti

- Node.js 26.14.0 LTS (usato per i controlli dalla riga di comando)
- npm (incluso con Node.js)
- Un server MCP da testare (vedi [Modulo 3.1 - Primo server](../01-first-server/README.md))

## Installazione

Inspector 2.17.0 è interessato da un [avviso di sicurezza a monte](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Usa invece la versione corretta 2.18.0.

Questi comandi richiedono che Inspector 2.18.0 sia disponibile nel tuo registro npm.
Se il registro non trova questa versione, segui le
[istruzioni per compilare dal codice sorgente](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
per usare un'alternativa solo CLI, invece di installare una versione precedente.

### Opzione 1: esecuzione con npx (Consigliato per test rapidi)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opzione 2: installazione globale

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opzione 3: aggiunta al progetto

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Aggiungi a `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Connessione al server

Seleziona l'era del protocollo **moderna** nell'interfaccia utente. I comandi CLI devono includere
`--protocol-era modern`; per una destinazione ad hoc, l'impostazione predefinita può essere legacy.
L'alternativa basata sulla compilazione dal sorgente descritta sopra riguarda la CLI, non l'interfaccia web.

Per un esempio locale completo, segui la
[guida TypeScript per il primo server](../01-first-server/solution/typescript/README.md):
installala e compilala, quindi usa il comando CLI di Inspector per elencare lo `add`
strumento. I comandi qui sotto usano percorsi segnaposto per il server; sostituiscili con i percorsi
del tuo server.

### Server stdio (Processo locale)

Per i server che comunicano tramite input standard/e output:

Inspector avvia il server con un ambiente minimo, quindi le variabili della shell
non vengono inoltrate automaticamente. Usa `-e` solo per valori non sensibili.
Per i server che richiedono credenziali, usa un meccanismo sicuro per gestirle,
adatto al tuo ambiente, invece di inserirle negli argomenti.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Gli argomenti dei comandi possono comparire negli elenchi dei processi e nella cronologia della shell. Non
inserire credenziali reali nella riga di comando.

### Server Streamable HTTP (Rete)

Per i server eseguiti come servizi HTTP:

1. Avvia prima il server:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Avvia Inspector e connettiti:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Panoramica dell'interfaccia di Inspector

Il seguente diagramma concettuale illustra una sessione di Inspector; non è
uno screenshot esatto dell'interfaccia attuale:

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

## Test degli strumenti

### Elenco degli strumenti disponibili

Uno schema di input descrive i parametri accettati da uno strumento.

1. Fai clic sulla scheda **Strumenti** di
2. Inspector chiama automaticamente `tools/list`
3. Vedrai tutti gli strumenti registrati, con:
   - Nome dello strumento
   - Descrizione
   - Schema di input (parametri)

### Invocazione di uno strumento

1. Seleziona uno strumento dall'elenco
2. Inserisci i parametri obbligatori nel modulo
3. Fai clic su **Esegui strumento**
4. Visualizza la risposta nel pannello dei risultati

**Esempio: test di uno strumento calcolatrice**

Questo è un risultato illustrativo; il testo esatto dipende dal server.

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

### Debug degli errori degli strumenti

Quando uno strumento non riesce, Inspector mostra:

Quello che segue è un errore di protocollo illustrativo. Alcuni errori degli strumenti invece
restituiscono un risultato dello strumento con `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Codici di errore comuni:
| Codice | Significato |
|------|---------|
| -32700 | Errore di parsing (JSON non valido) |
| -32600 | Richiesta non valida |
| -32601 | Metodo non trovato |
| -32602 | Parametri non validi |
| -32603 | Errore interno |

---

## Test delle risorse

### Elenco delle risorse

Un URI identifica una risorsa; il suo tipo MIME descrive il tipo di contenuto che
restituisce, ad esempio `application/json`.

1. Fai clic sulla scheda **Risorse** di
2. Inspector chiama `resources/list`
3. Vedrai:
   - URI delle risorse
   - Nomi e descrizioni
   - Tipi MIME

### Lettura di una risorsa

1. Seleziona una risorsa
2. Fai clic su **Leggi risorsa**
3. Visualizza il contenuto restituito

**Output illustrativo:** La risorsa e il contenuto del tuo server saranno diversi.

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

## Test dei prompt

### Elenco dei prompt

1. Fai clic sulla scheda **Prompt** di
2. Inspector chiama `prompts/list`
3. Visualizza i modelli di prompt disponibili

### Recupero di un prompt

1. Seleziona un prompt
2. Inserisci gli eventuali argomenti obbligatori
3. Fai clic su **Ottieni prompt**
4. Visualizza i messaggi del prompt renderizzati

---

## Analisi del log dei messaggi

Il log dei messaggi mostra i messaggi del protocollo MCP. `2026-07-28` non ha un
`initialize` handshake e non è necessario che venga prima alcuna richiesta. Ogni server DEVE
implementare `server/discover`; un client PUÒ chiamarlo oppure PUÒ inviare prima una normale
richiesta, perché ogni richiesta contiene la propria versione e le proprie capacità
in `_meta`.

Le due trascrizioni seguenti sono **esempi di due sequenze valide**, non una regola
seguita da Inspector o da un qualsiasi altro client. Sono abbreviate: omettono
metadati obbligatori della richiesta e contenuti, per facilitarne la lettura. Usa l'
[esempio HTTP completo del manuale](../08-testing/README.md#manual-testing) per le richieste grezze.

**Esempio A: questo client esegue prima la discovery.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Esempio B: questo client salta la discovery.** `tools/list` è la prima richiesta
moderna e ha esito positivo:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Il `first-request-without-discovery` passaggio nella trascrizione wire condivisa
[3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) verifica
l'esempio B con un server reale. Eseguilo con
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Cosa osservare

- **Richiesta/Coppie di risposte**: Ogni `→` dovrebbe avere una corrispondente `←`
- **Messaggi di errore**: Cerca `"error"` nelle risposte
- **Tempistiche**: Intervalli lunghi potrebbero indicare problemi di prestazioni
- **Versione del protocollo**: Il `_meta` di ogni richiesta dichiara una versione tra quelle del server `supportedVersions`; una versione non supportata restituisce l'errore `-32022`

---

## Integrazione con VS Code

Puoi eseguire Inspector direttamente da VS Code:

### Uso di launch.json

Apri il progetto creato [esempio TypeScript del primo server](../01-first-server/solution/typescript/README.md)
come area di lavoro di VS Code. Le configurazioni seguenti usano il suo
`build/index.js`; compila prima l'esempio.

Per prima cosa, genera un nuovo `MCP_INSPECTOR_API_TOKEN` casuale nell'ambiente
usato per avviare VS Code. Ad esempio, in una shell in cui è disponibile Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Avvia VS Code da quell'ambiente, così che le attività e la configurazione di avvio
ereditino lo stesso valore. Non condividere il token.

Aggiungi a `.vscode/launch.json`:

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

### Uso delle attività

Aggiungi a `.vscode/tasks.json`:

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

L'attività e il browser usano lo stesso token fornito dall'ambiente. L'attività disattiva
la finestra del browser di Inspector; il suo `endsPattern` attende il messaggio di avvio del servizio web. Mantieni privati il token e l'URL locale.
Keep the token and local URL private.

---

## Scenari comuni di debugging

### Scenario 1: impossibile connettersi al server

**Sintomi:** Inspector mostra «Disconnesso» o resta bloccato su «Connessione in corso…»

**Lista di controllo:**
1. ✅ Il comando del server è corretto?
2. ✅ Tutte le dipendenze sono installate?
3. ✅ Il percorso del server è assoluto o relativo alla directory corrente?
4. ✅ Le variabili d'ambiente obbligatorie sono impostate?

**Passaggi di debug:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenario 2: gli strumenti non vengono visualizzati

**Sintomi:** La scheda Strumenti mostra un elenco vuoto

**Possibili cause:**
1. Gli strumenti non sono stati registrati durante l'inizializzazione del server
2. Il server si è arrestato in modo anomalo dopo l'avvio
3. `tools/list` il gestore restituisce un array vuoto

**Passaggi di debug:**
1. Controlla nel log dei messaggi la `tools/list` risposta
2. Aggiungi la registrazione al codice di registrazione dello strumento
3. Verifica che i `@mcp.tool()` decoratori siano presenti (Python)

### Scenario 3: lo strumento restituisce un errore

**Sintomi:** La chiamata allo strumento restituisce una risposta di errore

**Approccio di debug:**
1. Leggi attentamente il messaggio di errore
2. Verifica che i tipi dei parametri corrispondano allo schema
3. Aggiungi un blocco try/catch con messaggi di errore dettagliati
4. Controlla i log del server per individuare le tracce dello stack

**Esempio di gestione degli errori migliorata:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenario 4: contenuto della risorsa vuoto

**Sintomi:** La risorsa viene restituita, ma il contenuto è vuoto o null

**Lista di controllo:**
1. ✅ Il percorso del file o l'URI è corretto
2. ✅ Il server dispone dell'autorizzazione per leggere la risorsa
3. ✅ Il contenuto della risorsa viene restituito correttamente

---

## Funzionalità avanzate di Inspector

### Intestazioni personalizzate (HTTP e SSE)

Questi comandi usano un token segnaposto. Evita di passare credenziali reali nella
riga di comando, dove altri processi o la cronologia della shell potrebbero esporle.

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

### Tracce dello stack per gli errori di Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (o `DEBUG`) fa sì che Inspector stampi le tracce dello stack complete in caso di errore. Per vedere cosa sta facendo il server, controlla l'output stderr, mostrato da Inspector nell'interfaccia web, e i messaggi nel pannello della cronologia.

### Registrazione delle sessioni

Inspector può esportare i log dei messaggi per analizzarli in seguito:
1. Fai clic su **Esporta log** nel pannello dei messaggi
2. Salva il file JSON
3. Prima di condividerlo, rimuovi credenziali, token, dati personali e altre
   informazioni sensibili dal log.

---

## Procedure consigliate

1. **Testa spesso e fin dalle prime fasi** - Usa Inspector durante lo sviluppo, non solo quando qualcosa si rompe
2. **Inizia con semplicità** - Verifica la connettività di base prima di chiamare strumenti complessi
3. **Controlla lo schema** - Molti errori sono dovuti a tipi di parametri non corrispondenti
4. **Leggi i messaggi di errore** - Gli errori MCP sono solitamente descrittivi
5. **Tieni Inspector aperto** - Ti aiuta a individuare i problemi durante lo sviluppo

---

## Riepilogo

Inspector ti aiuta a individuare e chiamare le funzionalità del server e a esaminare
le risposte. Per gli esempi di questa lezione, usa la modalità del protocollo moderno.

## Verifica la tua comprensione

1. Cosa mostra Inspector quando elenchi gli strumenti?
2. Una chiamata locale riuscita a uno strumento dimostra che una distribuzione remota è sicura?

L'elenco degli strumenti descrive gli strumenti disponibili sul server. Una chiamata riuscita aiuta
a verificarne il comportamento, ma non dimostra che una distribuzione remota sia sicura.

## Prossimamente

Continua con [sicurezza MCP](../../02-Security/README.md). Poi affronta
[autenticazione semplice](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), e
[sicurezza di Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Dopodiché, torna a [test](../08-testing/README.md) e
[distribuzione](../09-deployment/README.md).

---

## Risorse aggiuntive

- [Repository GitHub di MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Specifiche MCP - Messaggi di protocollo](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Specifiche JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->