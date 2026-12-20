# Configurazione dei client host MCP più diffusi

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante; facoltativo. **Tempo stimato:** 45–90 minuti, esclusa la
configurazione. **Prerequisito:** [Il tuo primo server](../01-first-server/README.md).

**Percorso facoltativo:** Dal [tuo primo server](../01-first-server/README.md);
poi torna al [percorso di apprendimento](../README.md#your-learning-path).

> [!NOTE]
> Gli esempi HTTP in questa guida usano il trasporto **Streamable HTTP** disponibile all'indirizzo
> del server `/mcp` endpoint (ad esempio `http://localhost:8080/mcp`). Il
> vecchio trasporto HTTP+SSE (`/sse` endpoint) è stato deprecato nella specifica MCP
> `2025-03-26`; usalo solo per i server legacy che non sono ancora stati migrati.
> Gli `localhost` esempi sono solo locali. I server remoti richiedono HTTPS e
> un'autenticazione e un'autorizzazione appropriate.

Questa guida spiega come configurare e usare i server MCP con le più diffuse
applicazioni host di IA. Ogni host ha il proprio approccio alla configurazione. Consulta la
documentazione per verificare il supporto della revisione del protocollo e delle funzionalità del server.

## Cosa imparerai

Individuare un host e i relativi client MCP, scegliere una connessione locale o HTTP e
esaminare le autorizzazioni richieste da un server prima di connetterti.

## Che cos'è un host MCP?

Un **host MCP** è un'applicazione di IA che crea un client MCP per ogni
server a cui si connette. L'host è l'interfaccia che usi; i client
scambiano messaggi con i server, che forniscono strumenti e dati.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Prerequisiti

- Un server MCP a cui connettersi (vedi [Modulo 3.1 - Primo server](../01-first-server/README.md))
- L'applicazione host installata sul sistema
- Una conoscenza di base dei file di configurazione JSON

---

## 1. Claude Desktop

**Claude Desktop** è l'applicazione desktop ufficiale di Anthropic, con supporto nativo per MCP.

### Installare Claude Desktop

1. Scarica Claude Desktop da [claude.ai/download](https://claude.ai/download)
2. Installalo e accedi con il tuo account Anthropic

### Configurare Claude Desktop

Claude Desktop usa un file di configurazione JSON per definire i server MCP.
I percorsi e i nomi dei server negli esempi seguenti sono segnaposto; sostituiscili con
i comandi dei server che hai installato. Controlla ogni comando prima di eseguirlo.

**Percorso del file di configurazione:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Esempio di configurazione:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Opzioni di configurazione

| Campo | Descrizione | Esempio |
|-------|-------------|---------|
| `command` | L'eseguibile da avviare | `"python"`, `"node"`, `"npx"` |
| `args` | Argomenti della riga di comando | `["-m", "my_server"]` |
| `env` | Variabili di ambiente | `{"API_KEY": "xxx"}` |
| `cwd` | Directory di lavoro | `"/path/to/server"` |

> **Server remoti:** `claude_desktop_config.json` avvia server locali (stdio)
> . Per connettere Claude Desktop a un server remoto Streamable HTTP, apri
> **Impostazioni → Connettori → Aggiungi connettore personalizzato** e inserisci l'URL del
> `https://.../mcp` server. Vedi [Connettersi ai server MCP remoti](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Verificare la configurazione

1. Salva il file di configurazione
2. Riavvia completamente Claude Desktop (chiudi e riapri)
3. Apri una nuova conversazione
4. Cerca l'icona 🔌 che indica i server connessi
5. Prova a chiedere a Claude di usare uno dei tuoi strumenti

### Risoluzione dei problemi di Claude Desktop

**Il server non appare:**
- Controlla la sintassi del file di configurazione con un validatore JSON
- Verifica che il percorso del comando sia corretto
- Controlla i log di Claude Desktop: Aiuto → Mostra log

**Il server si arresta all'avvio:**
- Prima prova a eseguire manualmente il server nel terminale
- Controlla che le variabili di ambiente siano impostate correttamente
- Verifica che tutte le dipendenze siano installate

---

## 2. VS Code con GitHub Copilot

VS Code supporta MCP tramite le estensioni di GitHub Copilot Chat.

### Prerequisiti di VS Code

1. VS Code 1.99+ installato
2. Estensione GitHub Copilot installata
3. Estensione GitHub Copilot Chat installata

### Configurare VS Code

Per una nuova sessione Copilot, segui la [lezione su VS Code](../04-vscode/README.md)
e usa la configurazione Copilot nativa. Gli esempi seguenti usano il vecchio
formato gestito dall'editor per l'elemento Local deprecato; le voci esistenti idonee
possono essere inoltrate a Copilot. Consulta il [riferimento della configurazione](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
per i diversi formati e le relative limitazioni.

**Configurazione legacy dell'area di lavoro** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Usa `"type": "http"` per i server che usano il trasporto Streamable HTTP e `"type": "sse"` solo per i server che usano ancora il trasporto legacy HTTP+SSE.

**Configurazione legacy utente:** le voci utente gestite dall'editor usano lo stesso
`servers` formato, ad esempio:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Vedi [Usare i server MCP in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) per tutte le opzioni.

### Usare MCP in VS Code

1. Apri una sessione di chat e seleziona **Copilot** come destinazione della sessione.
2. Seleziona **Configura strumenti** nell'input della chat per visualizzare gli strumenti MCP e abilitarli o disabilitarli
3. Usa il linguaggio naturale per invocare gli strumenti: «Calcola 25 * 48 con la calcolatrice»

### Risoluzione dei problemi di VS Code

**I server MCP non si caricano:**
- Controlla il pannello Output → «MCP» per i log degli errori
- Ricarica la finestra: Ctrl+Shift+P → «Developer: Reload Window»
- Verifica prima che il server funzioni autonomamente

---

## 3. Cursor

**Cursor** è un editor di codice basato sull'IA con supporto MCP integrato.

### Installare Cursor

1. Scarica Cursor da [cursor.com](https://cursor.com)
2. Installalo e accedi

### Configurare Cursor

Cursor usa un formato di configurazione simile a quello di Claude Desktop.

**Percorso del file di configurazione:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Esempio di configurazione:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

La `github` voce usa il server MCP remoto ufficiale di GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); il vecchio `@modelcontextprotocol/server-github` pacchetto npm è archiviato e non più mantenuto. `${env:GITHUB_PAT}` legge un token di accesso personale GitHub dall'ambiente, quindi il token non viene memorizzato nel file.

### Usare MCP in Cursor

1. Apri la chat IA di Cursor (Ctrl+L / Cmd+L)
2. Gli strumenti MCP appaiono automaticamente nei suggerimenti
3. Chiedi all'IA di eseguire attività usando i server connessi

---

## 4. Cline

**Cline** è un agente di programmazione open source disponibile come estensione di VS Code, plugin di JetBrains e strumento da riga di comando. Tutte le versioni condividono lo stesso supporto MCP. Le sezioni seguenti si riferiscono alla CLI.

### Installare Cline

```bash
npm install -g cline
```

### Configurare Cline

Prima accedi o configura un provider di modelli:

```bash
cline auth
```

Aggiungi server MCP con la procedura guidata interattiva. Per un server stdio, tutto ciò che segue `--` è il comando e i relativi argomenti; per i server remoti sono necessari un trasporto e un URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

La procedura guidata richiede un terminale interattivo (TTY).

### Usare Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Consulta `cline --help` e [cline.bot](https://cline.bot) per tutte le opzioni.

---

## 5. Windsurf

**Windsurf** è un altro editor di codice basato sull'IA con supporto MCP.

### Configurare Windsurf

Windsurf fa ora parte di Devin Desktop e la configurazione MCP è cambiata. I server MCP vengono configurati in un `mcp_config.json` file, a livello di progetto (incluso nel repository) oppure a livello utente. I percorsi e il formato del file sono descritti nella [documentazione MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Supporta i trasporti stdio, Streamable HTTP e SSE.

---

## Confronto tra i tipi di trasporto

Consulta la documentazione aggiornata dell'host per verificare i trasporti e le versioni del protocollo
supportati. MCP definisce due trasporti standard:

- **stdio** (standard input/output) connette un host a un processo locale che avvia.
- **Streamable HTTP** può connettersi a un server locale o remoto (l'endpoint di solito
  `/mcp`).

HTTP+SSE legacy (`/sse`) è deprecato. Alcuni host lo accettano ancora per i server più vecchi,
ma i nuovi server dovrebbero usare Streamable HTTP.

---

## Risoluzione dei problemi più comuni

### Il server non si avvia

1. **Prima prova a eseguire manualmente il server:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Controlla il percorso del comando:**
   - Se possibile, usa percorsi assoluti
   - Verifica che l'eseguibile si trovi nel PATH

3. **Verifica le dipendenze:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Il server si connette, ma gli strumenti non funzionano

1. **Controlla i log del server** - La maggior parte degli host offre opzioni di registrazione dei log
2. **Verifica la registrazione degli strumenti** - Usa MCP Inspector per eseguire un test
3. **Controlla le autorizzazioni** - Alcuni strumenti hanno bisogno di accedere ai file o alla/rete

### Le variabili di ambiente non vengono passate

- Alcuni host filtrano le variabili di ambiente
- Usa il campo di `env` configurazione in modo esplicito
- Evita di inserire dati sensibili nei file di configurazione (usa una gestione dei segreti)

---

## Procedure consigliate per la sicurezza

1. **Non inserire mai chiavi API** nei file di configurazione
2. **Usa variabili di ambiente** per i dati sensibili
3. **Limita le autorizzazioni del server** allo stretto necessario
4. **Esamina il codice del server** prima di concedergli accesso al sistema
5. **Usa elenchi di elementi consentiti** per l'accesso al file system e alla rete

## Verifica la comprensione

Perché esaminare un server prima di aggiungerlo a un host? Gli strumenti del server potrebbero accedere a
file o reti usando le autorizzazioni concesse sul tuo computer.

## Riepilogo

Un host MCP si connette a ogni server tramite un client. Scegli un trasporto
supportato da entrambe le parti ed esamina le autorizzazioni del server prima di connetterti.

---

## Prossimi passi

Torna al [percorso di apprendimento](../README.md#your-learning-path). Per altri
contenuti, consulta [MCP Inspector](../13-mcp-inspector/README.md),
[il tuo primo server](../01-first-server/README.md), oppure gli
[argomenti avanzati](../../05-AdvancedTopics/README.md).

---

## Risorse aggiuntive

- [Documentazione MCP di Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Usare i server MCP in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Specifiche MCP - Trasporti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Documentazione MCP di Cursor](https://cursor.com/docs/context/mcp)
- [Registro ufficiale dei server MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->