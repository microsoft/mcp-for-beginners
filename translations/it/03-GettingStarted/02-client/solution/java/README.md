# Client Java per calcolatrice MCP

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilizza l'SDK Java ufficiale di MCP 2.2.0, gestito tramite Spring AI 2.1.0,
su Spring Boot 4.1.2.

## Cosa imparerai

- Individuare un server e visualizzarne gli strumenti.
- Chiamare ogni strumento della calcolatrice con i builder di richieste tipizzate dell'SDK.
- Inviare richieste HTTP indipendenti senza sessione né handshake di avvio.

## Prerequisiti

- Java 25 LTS, ad esempio Temurin 25.0.5.1+2.
- Maven 3.9.16 oppure il wrapper Maven incluso.
- Il [server della calcolatrice del capitolo 1](../../../01-first-server/solution/java/README.md)
  in esecuzione su `http://127.0.0.1:8080/mcp` con `spring.ai.mcp.server.protocol=MODERN`.
- Consulta la [prima lezione sul client](../../README.md).

## Compilazione e test

Da questa directory:

```powershell
.\mvnw.cmd clean verify
```

Su macOS o Linux, usa `./mvnw clean verify`.

## Esecuzione

Lascia il server della calcolatrice in esecuzione in un altro terminale:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Il client stampa i risultati dell'individuazione, l'elenco degli strumenti e quelli delle operazioni di addizione,
sottrazione, moltiplicazione, divisione, potenza, radice quadrata e modulo,
valore assoluto e aiuto. Ad esempio, l'addizione restituisce `5.00 + 3.00 = 8.00`.
Il separatore decimale dipende dalle impostazioni locali.

## Come funzionano le richieste

`SDKClient.java` utilizza i pacchetti moderni dell'SDK ufficiale:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Crea un client sincrono e individua il server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Chiama uno strumento:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

L'SDK fornisce metadati di versione e funzionalità per ogni richiesta, oltre alle
`MCP-Protocol-Version`, `Mcp-Method` e `Mcp-Name` intestazioni HTTP.
Il server restituisce risultati con `resultType: "complete"` e metadati della cache
per l'individuazione e gli elenchi.

## Risoluzione dei problemi

Se la connessione viene rifiutata, avvia prima il server del capitolo 1. Se l'individuazione
non riesce, assicurati che utilizzi Spring AI 2.1.0 e `MODERN`, non il trasporto legacy basato su sessione
. Questo client non avvia un server incorporato.

## Verifica la tua comprensione

Perché avviare il server della calcolatrice separatamente? Questo client si connette al suo
endpoint HTTP Streamable invece di avviare un processo server.

## Riepilogo

Il client individua un server HTTP in esecuzione e chiama gli strumenti della sua calcolatrice.

## Prossimi passi

Continua con la [lezione sul client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->