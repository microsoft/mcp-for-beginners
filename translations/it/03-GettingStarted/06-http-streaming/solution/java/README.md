# Trasmettere in streaming l'avanzamento dei calcoli tramite HTTP

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Eseguire un server e un client Java che trasmettono in streaming l'avanzamento dei calcoli tramite HTTP.

## Prerequisiti

Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 e MCP Java SDK 2.2.0.
Consulta prima la [lezione su Streamable HTTP](../../README.md) per prima.

## Cosa imparerai

- Esporre l'aritmetica come un vero strumento MCP tramite Streamable HTTP.
- Inviare notifiche di avanzamento prima che un calcolo sia completato.
- Consumare l'avanzamento trasmesso in streaming e il risultato finale con l'SDK ufficiale.
- Restituire errori espliciti dello strumento per operazioni non valide.

**Nota sulla versione legacy:** La precedente dimostrazione ad hoc `GET /calculate` SSE è stata
sostituita da `POST /mcp`. SSE continua a incapsulare una risposta POST in streaming;
non è un trasporto legacy separato né una connessione GET riprendibile.

## Configurazione

Nella directory `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Il server si associa a `127.0.0.1:8080` e consente solo intestazioni Host e Origin di loopback
. Non richiede una sessione né una procedura di handshake di inizializzazione.
Questo esempio locale non prevede autenticazione; non esporlo pubblicamente.

In un altro terminale, dalla `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Su macOS e Linux, usa `/` nei percorsi dei JAR.

## Come funziona lo streaming

`CalculatorController.calculate` è un `@McpTool` metodo.
`McpSyncNotifier` Il parametro indica a Spring AI di trasmettere in streaming la risposta.
`notifier.progress` emette notifiche di avanzamento prima che lo strumento restituisca un
risultato MCP finale. L'SDK gestisce l'incapsulamento HTTP e i metadati delle richieste.

Il client individua il server e chiama:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Vedrai `Calculating: 7.0 mul 5.0`, `Calculation complete`, e un risultato finale
dello strumento contenente `35.0`. Ogni risultato include `resultType`.

## Operazioni ed errori

Lo `calculate` strumento richiede un valore numerico `a`, un valore numerico `b`e una `op` stringa:
`add`, `sub`, `mul`, oppure `div`. La divisione per zero e le operazioni sconosciute producono
errori dello strumento invece di un risultato positivo `NaN`.

## Test

`mvn clean verify` nel server avvia una porta locale casuale ed esegue un client SDK ufficiale. Verifica il
rilevamento, l'elenco degli strumenti, tutte e quattro le operazioni,
gli eventi di avanzamento ordinati, i casi di errore e gli elenchi vuoti di risorse/prompt
Non sono necessarie credenziali o servizi esterni.

Con il server in esecuzione, controlla lo strumento dalla riga di comando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

L'era di protocollo esplicita evita il valore predefinito meno recente dell'Inspector per le destinazioni ad hoc
. Il contenuto finale dello strumento è `35.0`.

Il client usa `127.0.0.1:8080` come endpoint fisso. Se la porta 8080 è
occupata, arresta l'altro servizio se è tuo, quindi avvia il server. Arresta
le applicazioni con Ctrl+C nei terminali da cui sono state avviate.

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server sia in esecuzione su
`127.0.0.1:8080`. Se i comandi Maven non vengono trovati, installa Maven 3.9.16 e
verifica che sia incluso nel PATH.

## Verifica la comprensione

Quando riceve il client le notifiche di avanzamento? Durante la richiesta,
prima del risultato finale dello strumento.

## Riepilogo

Il server trasmette in streaming notifiche di avanzamento prima di restituire un risultato dello strumento.

## Prossimi passi

Continua con [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->