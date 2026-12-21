# Servizio MCP per calcolatrice di base

> [!NOTE]
> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utilizza Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 e Java 25 LTS.
> Il `MODERN` trasporto gestisce richieste POST indipendenti su `/mcp`.

Questo servizio fornisce operazioni di calcolo di base tramite il Model Context Protocol (MCP) con Spring Boot e il trasporto WebFlux Streamable HTTP. È pensato come semplice esempio per chi è alle prime armi e sta imparando a implementare MCP.

## Cosa imparerai

Creare un server HTTP locale e individuare o chiamare gli strumenti della calcolatrice.

Per ulteriori informazioni, consulta la [documentazione di riferimento di MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .


## Usare il servizio

Il servizio espone i seguenti strumenti tramite il protocollo MCP:

- `add(a, b)`: Sommare due numeri
- `subtract(a, b)`: Sottrarre il secondo numero dal primo
- `multiply(a, b)`: Moltiplicare due numeri
- `divide(a, b)`: Dividere il primo numero per il secondo (con controllo della divisione per zero)
- `power(base, exponent)`: Calcolare la potenza di un numero
- `squareRoot(number)`: Calcolare la radice quadrata (con controllo dei numeri negativi)
- `modulus(a, b)`: Calcolare il resto della divisione
- `absolute(number)`: Calcolare il valore assoluto
- `help()`: Elencare le operazioni della calcolatrice disponibili

## Prerequisiti

- Java 25 LTS (JDK), ad esempio [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Il wrapper Maven incluso scarica Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) per `npx`, per testare il server
  con MCP Inspector.

Esegui i comandi seguenti da questa directory.

## Dipendenze

Il progetto richiede le seguenti dipendenze principali:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Il trasporto è selezionato in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Il server è in ascolto su `127.0.0.1`. Il suo validatore dell'intestazione SDK consente solo valori di Host e Origin
localhost. Non richiede una sessione né un handshake
di inizializzazione: ogni richiesta include la propria versione e le proprie funzionalità.
Questo esempio locale non autentica i chiamanti; non esporlo pubblicamente.

## Compilare il progetto

Compila il progetto usando il wrapper Maven:

```bash
./mvnw clean verify
```

Su Windows, usa `.\mvnw.cmd clean verify`. I test avviano una porta locale casuale,
usano il client SDK ufficiale per individuare e chiamare tutti e nove gli strumenti e verificano
i tipi dei risultati a livello di protocollo, i criteri della cache, la mancata corrispondenza delle versioni e il rifiuto di Origin.

## Avviare il server

### Usa Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Il server è in ascolto su `127.0.0.1:8080`. Lascialo in esecuzione mentre lo testi,
perché Inspector si connette tramite HTTP. Verificalo con
`curl http://127.0.0.1:8080/health`; la risposta include `"status":"UP"`.

### Usare MCP Inspector

MCP Inspector è uno strumento utile per interagire con i servizi MCP. Per usarlo con questo servizio di calcolatrice:

1. **Installa e avvia MCP Inspector** in una nuova finestra del terminale:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Accedi all'interfaccia web** facendo clic sull'URL visualizzato dall'app (in genere http://localhost:6274)

3. **Configura la connessione**:
   - Imposta il tipo di trasporto su "Streamable HTTP"
   - Imposta l'URL sull'endpoint MCP del server in esecuzione:
     `http://127.0.0.1:8080/mcp`
   - Fai clic su "Connect"

4. **Usa gli strumenti**:
   - Fai clic su "List Tools" per visualizzare le operazioni della calcolatrice disponibili
   - Seleziona uno strumento e fai clic su "Run Tool" per eseguire un'operazione

Questa immagine storica di Inspector 0.10.2 mostra una chiamata a uno strumento. Mostra il
trasporto HTTP+SSE deprecato, non le impostazioni di connessione attuali riportate sopra.

![Versione precedente di Inspector che mostra i dati di input della divisione e un risultato corretto di 0.50.](../../../../../../translated_images/it/tool.40e180a7b0d0fe20.webp)

### Usare MCP Inspector in modalità CLI

Con il server in esecuzione, puoi anche testarlo dalla riga di comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Il `add` testo del risultato è `5.00 + 3.00 = 8.00`. Gli altri campi nell'output di
Inspector possono variare.

Specifica `--protocol-era modern` esplicitamente: altrimenti le destinazioni di Inspector ad hoc
usano per impostazione predefinita un protocollo meno recente. Inspector normalizza il suo output CLI; la
risposta grezza del server include anche `resultType: "complete"`, verificato dai
test automatici del protocollo.

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server sia in esecuzione sulla porta 8080.
Se il pacchetto Inspector fissato non è disponibile nel tuo registro npm, usa le
[istruzioni per compilare dai sorgenti](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
come alternativa disponibile solo da CLI.

## Verifica la tua comprensione

Perché è necessario lasciare in esecuzione il server Java quando si usa Inspector? Inspector si connette all'endpoint HTTP
già attivo sul server, anziché avviare il server.

## Riepilogo

Il server locale espone gli strumenti della calcolatrice tramite Streamable HTTP.

## Prossimi passi

Continua con [il tuo primo client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->