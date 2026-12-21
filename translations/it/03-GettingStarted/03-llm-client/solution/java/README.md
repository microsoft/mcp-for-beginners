# Client LLM per calcolatrice

> [!NOTE]
> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Usa LangChain4j 1.24.1 e Spring Boot 4.1.2. Il client seleziona esplicitamente
> `2026-07-28`, quindi non ricorre mai silenziosamente a un handshake legacy.
> Avvia il server del capitolo 1 con il `MODERN` trasporto di Spring AI 2.1.0.

Applicazione Java che mostra come usare LangChain4j per connettersi a un servizio MCP (Model Context Protocol) di calcolatrice tramite l'API compatibile con OpenAI di MiniMax.
Un LLM è un modello linguistico di grandi dimensioni. Una definizione di strumento indica al modello quali
operazioni sono disponibili e quali argomenti accettano.

## Cosa imparerai

Connettere un modello a un server di calcolatrice ed esaminarne le risposte.

## Prerequisiti

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (oppure usa il Maven wrapper incluso)
- Una chiave API MiniMax
- Il [server di calcolatrice](../../../01-first-server/solution/java/README.md)
  in esecuzione su `http://127.0.0.1:8080/mcp`

Esegui i comandi da questa directory. Le richieste al provider potrebbero comportare dei costi.
Gli esempi di prompt e le definizioni degli strumenti vengono inviati a MiniMax; usa
esempi non sensibili se li modifichi.

Per ogni chiamata a uno strumento suggerita dal modello, controlla il nome e gli argomenti visualizzati.
Digita `y` per approvarla; qualsiasi altra risposta o l'esecuzione senza una console
interattiva nega la chiamata. L'approvazione non garantisce che uno strumento sia sicuro.

## Ottieni una chiave API

Questa applicazione usa l'API compatibile con OpenAI di MiniMax. Segui questi passaggi per ottenere la chiave e l'endpoint:

### 1. Scegli un endpoint
1. Usa `https://api.minimax.io/v1` per l'endpoint globale
2. Usa `https://api.minimaxi.com/v1` per l'endpoint cinese

### 2. Crea una chiave API
1. Crea una chiave API MiniMax dal tuo account MiniMax
2. Conserva la chiave in un luogo sicuro

### 3. Imposta le variabili di ambiente

#### Su Windows (Prompt dei comandi):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Su Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Su macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Configurazione e installazione

1. **Clona il progetto o spostati nella directory del progetto**

2. **Installa le dipendenze**:
   ```cmd
   mvnw clean install
   ```
   Su macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Oppure, se Maven è installato globalmente:
   ```cmd
   mvn clean install
   ```

3. **Imposta le variabili di ambiente** (consulta la sezione «Ottenere la chiave API» qui sopra)

4. **Avvia il servizio MCP Calculator**:
   Avvia il server di calcolatrice collegato prima del client. Il suo endpoint HTTP
   Streamable è `http://127.0.0.1:8080/mcp`.

## Esegui l'applicazione

Su Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Su macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Cosa fa l'applicazione

L'applicazione mostra tre interazioni principali con il servizio di calcolatrice:

1. **Addizione**: Calcola la somma di 24.5 e 17.3
2. **Radice quadrata**: Calcola la radice quadrata di 144
3. **Aiuto**: Mostra le funzioni di calcolatrice disponibili

## Output previsto

Se l'esecuzione ha esito positivo, dovresti vedere un output simile a:
La formulazione del modello e la scelta degli strumenti possono variare.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Risoluzione dei problemi

### Problemi comuni

1. **"OPENAI_API_KEY la variabile di ambiente non è impostata"**
   - Imposta `OPENAI_API_KEY` nello stesso terminale da cui esegui l'applicazione.
   - Se apri un nuovo terminale, impostala di nuovo prima di eseguire l'applicazione.

2. **Connessione rifiutata a `127.0.0.1:8080`**
   - Verifica che il servizio MCP Calculator sia in esecuzione sulla porta 8080
   - Controlla se un altro servizio sta usando la porta 8080

3. **"Autenticazione non riuscita"**
   - Verifica che la chiave API sia valida
   - Controlla che `OPENAI_BASE_URL` corrisponda all'endpoint che intendevi usare

4. **Errori di compilazione Maven**
   - Assicurati di usare Java 25 LTS: `java -version`
   - Prova a pulire la compilazione: `mvnw clean`

### Debug

Per abilitare la registrazione di debug, aggiungi il seguente argomento JVM durante l'esecuzione:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

I log possono contenere dati delle richieste; usa esempi non sensibili ed esaminali
prima di condividerli.

## Configurazione

L'applicazione è configurata per:

- Usare `MiniMax-M3.1-Flash` per impostazione predefinita; imposta `MINIMAX_MODEL_ID=MiniMax-M3` per il
  altro modello attuale
- Mantenere i valori legacy o personalizzati `MINIMAX_MODEL_ID` configurati esplicitamente;
  la disponibilità dipende dall'endpoint
- Connettersi a `OPENAI_BASE_URL` se è impostato; altrimenti usare `https://api.minimaxi.com/v1` quando `MINIMAX_REGION=cn_zh`, oppure `https://api.minimax.io/v1` per impostazione predefinita
- Connettersi al servizio MCP all'indirizzo `http://127.0.0.1:8080/mcp` (HTTP Streamable)
- Usare un timeout di 60 secondi per le richieste

## Dipendenze

Dipendenze principali usate in questo progetto:
- **LangChain4j**: Per l'integrazione AI e la gestione degli strumenti
- **LangChain4j MCP**: Per il supporto al Model Context Protocol
- **LangChain4j OpenAI official**: Per l'integrazione con l'API compatibile con OpenAI di MiniMax
- **Spring Boot**: Per il framework applicativo e l'iniezione delle dipendenze

## Test senza credenziali cloud

Esegui `mvn clean verify` per eseguire i test delle richieste al modello usando mock locali,
oltre a un test fixture MCP basato sul protocollo attuale che verifica la factory
del client di produzione. Non vengono effettuate richieste a MiniMax o Azure. Le chiamate ai modelli live richiedono credenziali
personali e non sono verificate dalla suite offline.

## Licenza

Consulta la [licenza](../../../../../../LICENSE) del repository per i dettagli.

## Verifica la tua comprensione

Il test offline dimostra che le credenziali del provider funzionano? No. Le chiamate live
richiedono credenziali personali e una distribuzione disponibile.

## Riepilogo

Il client connette un modello agli strumenti di calcolatrice esposti dal server MCP.

## Prossimi passi

Prosegui con [usando un server in VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->