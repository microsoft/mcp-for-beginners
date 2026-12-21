# Servizio MCP di calcolatrice di base

> [!NOTE]
> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 e LangChain4j 1.24.1.
> Il `MODERN` trasporto gestisce richieste POST indipendenti su `/mcp`.

Questo servizio fornisce operazioni di calcolo di base tramite il Model Context Protocol (MCP) con Spring Boot e il trasporto WebFlux Streamable HTTP. È progettato come semplice esempio per chi è agli inizi e vuole imparare a implementare MCP.

Per ulteriori informazioni, consulta la [documentazione di riferimento](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) di MCP Server Boot Starter.

## Cosa imparerai

Creare un server locale per calcolatrice, individuarne gli strumenti e distinguere un
test del protocollo offline da un client basato su un modello.

## Prerequisiti

Consulta la [lezione sul primo server](../../../01-first-server/README.md) e
installa Java 25. Il wrapper Maven incluso scarica Maven quando necessario.
Inspector richiede Node.js 26.14.0; il client opzionale basato su un modello richiede anche un
deployment di Microsoft Foundry e le relative credenziali.

## Panoramica

Il servizio mostra:
- Supporto per l'endpoint del trasporto Streamable HTTP (`/mcp` endpoint)
- Registrazione automatica degli strumenti tramite le `@Tool` annotazioni di Spring AI
- Funzioni di calcolo di base:
  - Addizione, sottrazione, moltiplicazione e divisione
  - Calcolo della potenza e radice quadrata
  - Modulo (resto) e valore assoluto
  - Funzione di aiuto con le descrizioni delle operazioni

## Usare il servizio

Il servizio espone i seguenti endpoint API tramite il protocollo MCP:

- `add(a, b)`: Somma due numeri
- `subtract(a, b)`: Sottrae il secondo numero dal primo
- `multiply(a, b)`: Moltiplica due numeri
- `divide(a, b)`: Divide il primo numero per il secondo (con controllo della divisione per zero)
- `power(base, exponent)`: Calcola la potenza di un numero
- `squareRoot(number)`: Calcola la radice quadrata (con controllo dei numeri negativi)
- `modulus(a, b)`: Calcola il resto della divisione
- `absolute(number)`: Calcola il valore assoluto
- `help()`: Fornisce informazioni sulle operazioni disponibili

## Client di test

Nel pacchetto è incluso un semplice client di test `com.microsoft.mcp.sample.client` . La `SDKClient` classe mostra le operazioni disponibili del servizio di calcolatrice.

## Usare il client LangChain4j

Il progetto include un client di esempio LangChain4j in
`com.microsoft.mcp.sample.client.LangChain4jClient` che mostra come
integrare il servizio di calcolatrice con un modello Microsoft Foundry.

### Prerequisiti

1. Crea una risorsa Microsoft Foundry e distribuisci un modello attivo, ad esempio
   `gpt-5.1`.
2. Imposta l'endpoint del modello, la chiave API e il nome del deployment:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   In PowerShell, usa:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Controlla il
   [calendario di ritiro dei modelli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   prima di selezionare un deployment.
4. Assicurati che il server della calcolatrice sia in esecuzione su `localhost:8080`.

### Eseguire il client LangChain4j

Questo esempio mostra come:
- Connettersi al server MCP della calcolatrice tramite il trasporto Streamable HTTP (`http://localhost:8080/mcp`)
- Usare LangChain4j per creare un chatbot che sfrutta le operazioni della calcolatrice
- Integrarsi con un modello Microsoft Foundry distribuito

Il client invia le seguenti richieste di esempio per mostrare le funzionalità:
1. Calcolare la somma di due numeri
2. Calcolare la radice quadrata di un numero
3. Ottenere informazioni di aiuto sulle operazioni disponibili della calcolatrice

Con il server in esecuzione, apri un secondo terminale in questa directory del progetto ed
esegui il client. Il client si trova nei sorgenti di test, quindi richiede il
classpath dei test:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

In PowerShell, usa:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Controlla l'output della console per vedere come il modello usa gli strumenti della calcolatrice.
Le risposte dipendono dal modello distribuito. Il client registra le richieste e
le risposte: non condividere i log che contengono informazioni sensibili.

### Configurazione del modello Microsoft Foundry

Il client LangChain4j usa l'endpoint compatibile con Azure OpenAI v1 esposto da
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` deve corrispondere al nome assegnato al modello al momento del
deployment, che potrebbe differire dal nome del modello sottostante.

## Dipendenze

Il progetto richiede le seguenti dipendenze principali:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Il server passa al trasporto Streamable HTTP in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Compilare il progetto

Compila il progetto con Maven:
```bash
./mvnw clean verify
```

Su Windows, esegui `.\mvnw.cmd clean verify`. I test avviano un
porta loopback casuale e usano MCP Java SDK 2.2.0 e LangChain4j 1.24.1 per individuare e invocare
tutti gli strumenti della calcolatrice.
Non sono necessarie credenziali cloud. Le chiamate live a Microsoft Foundry restano un
passaggio separato che richiede credenziali.

Il server si associa a `127.0.0.1` e convalida gli header Host e Origin rispetto alle allowlist
loopback. Ogni richiesta trasporta la propria versione e le proprie funzionalità.

## Avviare il server

### Usare Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Usare MCP Inspector

MCP Inspector è uno strumento utile per interagire con i servizi MCP. Per usarlo con questo servizio di calcolatrice:

1. **Installa e avvia MCP Inspector** in una nuova finestra del terminale:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Accedi all'interfaccia web** facendo clic sull'URL mostrato dall'app (in genere http://localhost:6274)

3. **Configura la connessione**:
   - Imposta il tipo di trasporto su "Streamable HTTP"
   - Imposta l'URL sull'endpoint MCP del server in esecuzione: `http://127.0.0.1:8080/mcp`
   - Fai clic su "Connect"

4. **Usa gli strumenti**:
   - Fai clic su "List Tools" per visualizzare le operazioni disponibili della calcolatrice
   - Seleziona uno strumento e fai clic su "Run Tool" per eseguire un'operazione

La seguente schermata storica di Inspector v0.10.2 mostra solo un `divide`
risultato. Il trasporto SSE e l' `/sse` URL non corrispondono alla configurazione attuale qui sopra.

![Versione precedente di Inspector che mostra la divisione di 1 per 2 con risultato positivo pari a 0,50.](../../../../../../translated_images/it/tool.c75a0b2380efcf1a.webp)

Per una verifica CLI deterministica del protocollo attuale, specifica esplicitamente l'era del protocollo:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Lo strumento restituisce `5.00 + 3.00 = 8.00`. In caso contrario, le destinazioni Inspector ad hoc
usano per impostazione predefinita l'era del protocollo precedente.

### Usare Docker

Il progetto include un Dockerfile per la distribuzione in container:

1. **Compila l'immagine Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Esegui il container Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Questa procedura:
- Crea un'immagine Docker multi-stage con Maven 3.9.16 ed Eclipse Temurin 25
- Crea un'immagine container ottimizzata
- Espone il servizio sulla porta 8080
- Avvia il servizio MCP della calcolatrice all'interno del container

Puoi accedere al servizio su `http://localhost:8080` quando il container è in esecuzione.
`SERVER_ADDRESS` consente l'inoltro delle porte del container; la porta pubblicata sull'host
rimane accessibile solo tramite loopback. Controlla le allowlist e l'autorizzazione prima di qualsiasi
distribuzione non locale. L'esecuzione in container è distinta dai test Maven.

## Risoluzione dei problemi

### Problemi comuni di connessione al modello

1. **Errori di autenticazione**: Verifica che `AZURE_OPENAI_API_KEY` appartenga alla
   risorsa identificata da `AZURE_OPENAI_ENDPOINT`.
2. **Deployment non trovato**: Verifica che `AZURE_OPENAI_DEPLOYMENT` corrisponda esattamente al
   nome del deployment in Microsoft Foundry.
3. **Limitazione della frequenza**: Controlla la quota del deployment e riprova dopo l'intervallo
   indicato dal servizio.
4. **Connessione al server della calcolatrice rifiutata**: Verifica che il server sia in esecuzione sulla porta
   8080. Il client LangChain4j usa `localhost`, mentre il server è in ascolto su
   loopback IPv4 (`127.0.0.1`). Se `localhost` sul tuo computer viene risolto come IPv6,
   configura Java affinché preferisca IPv4 prima di avviare il client Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   In una shell POSIX, usa
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` invece.

Per ulteriore assistenza, consulta la
[documentazione di LangChain4j](https://github.com/langchain4j/langchain4j) e la
[documentazione di Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Verifica la tua comprensione

Un test locale superato richiede un deployment live del modello? No. I test Maven
usano fixture locali; le chiamate live al modello richiedono credenziali e un deployment separati.

## Riepilogo

La calcolatrice espone strumenti aritmetici tramite Streamable HTTP locale. I
test offline verificano il servizio MCP separatamente dal client opzionale basato su un modello.

## Prossimi passi

Continua con [il tuo primo client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->