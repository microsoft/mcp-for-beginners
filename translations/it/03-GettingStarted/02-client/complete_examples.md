# Esempi di client MCP autonomi

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questi esempi autonomi completano il [tutorial client](./README.md).
Scegli un linguaggio per vedere come un client individua un server e chiama i relativi strumenti.
Gli esempi non offrono tutti le stesse operazioni.

## Cosa imparerai

Individuare il trasporto, avviare un client ed esaminare i risultati dei suoi strumenti.

## Prerequisiti

Completa le [primo server](../01-first-server/README.md) e
[primo client](./README.md) lezioni. Installa il runtime del linguaggio e le
dipendenze indicate per l'esempio scelto. Java si connette a un server già
in esecuzione; gli altri esempi avviano il server tramite input standard e
output (stdio).

## Client disponibili

### 1. Client Java (`client_example_java.java`)

- **Trasporto**: Streamable HTTP
- **Server di destinazione**: `http://127.0.0.1:8080/mcp`
- **Funzionalità**:
  - Individuazione moderna e funzionalità del server
  - Elenco degli strumenti
  - Operazioni della calcolatrice (add, subtract, multiply, divide, help)
  - Stampa i risultati degli strumenti

**Per eseguire:**

Il file dichiara `SDKClient` e usa l'SDK Java moderno ufficiale 2.2.0.
Avvia il primo server Java, quindi compila questa copia autonoma con Java 25
e Maven 3.9.16 da questa directory. Questo esempio PowerShell usa una directory temporanea
di output senza sostituire il sorgente della soluzione:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Rimuovi quella specifica directory temporanea al termine.
L'output include gli strumenti disponibili e i risultati delle operazioni
della calcolatrice e dello strumento help.

### 2. C# Client (`client_example_csharp.cs`)

- **Trasporto**: Stdio (Input standard/Output)
- **Server di destinazione**: Il primo server .NET compilato, avviato con `dotnet`
- **Funzionalità**:
  - Avvio automatico del server tramite trasporto stdio
  - Elenco degli strumenti
  - Lo `add` strumento (il# SDK pubblica il metodo `Add` come `add`)
  - Estrazione del risultato testuale da `CallToolResult`

**Per eseguire:** usa .NET SDK 10.0.404. Da questa directory, compila il server,
quindi crea un progetto console accanto all'esempio:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

L'elenco degli strumenti e `Add 5 + 3 = Sum 8` compaiono nell'output.
Scegli una nuova `csharp-example` directory per non sovrascrivere i file esistenti.

### 3. Client TypeScript (`client_example_typescript.ts`)

- **Trasporto**: Stdio (Input standard/Output)
- **Server di destinazione**: Il server TypeScript da `01-first-server/solution/typescript`
- **Funzionalità**:
  - Elenco degli strumenti e `add` strumento
  - Elenco e lettura dei modelli di risorse `greeting://World`
  - Elenco dei prompt e `review-code` prompt
  - Chiude la connessione in modo che il processo termini

**Per eseguire:** con Node.js 26.14.0, il client avvia il server con
`node build/index.js`, quindi eseguilo dal progetto TypeScript first-server.
Verifica che `src/client_example_typescript.ts` non esista prima di copiare:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

L'output include `Add 5 + 3 = 8`, una risorsa di saluto e il prompt di revisione.
La copia rimane nella directory `src` del progetto first-server.

### 4. Client Python (`client_example_python.py`)

- **Trasporto**: Stdio (Input standard/Output)  
- **Server di destinazione**: Il server Python da `01-first-server/solution/python`
- **Funzionalità**:
  - Modello/schema asincrono await per le operazioni
  - Individuazione degli strumenti e `add` e `subtract` strumenti
  - Elenco e lettura dei modelli di risorse `greeting://World`

**Per eseguire:** da questa directory, usa CPython 3.13.17 e un ambiente virtuale
con l'SDK Python MCP installato. Consulta la
[guida Python first-server](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

L'output elenca gli strumenti, i risultati di addizione e sottrazione e un saluto.
La rappresentazione esatta dei risultati strutturati dipende dall'SDK.

## Differenze principali tra le implementazioni

| Linguaggio | Trasporto | Avvio del server | Esecuzione | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Esterno | Sincrona | SDK MCP Java |
| C# | Stdio | Automatico | Async/await | SDK MCP .NET |
| TypeScript | Stdio | Automatico | Async/await | SDK MCP Node |
| Python | Stdio | Automatico | AsyncIO | SDK MCP Python |

## Verifica la comprensione

Quale esempio richiede l'avvio separato del server? Il client Java; i client
stdio avviano i propri server.

## Riepilogo

Questi client mostrano l'individuazione e le chiamate agli strumenti tramite HTTP o stdio.

## Prossimi passi

Continua con la [lezione sul client LLM](../03-llm-client/README.md).

## Risoluzione dei problemi

### Problemi comuni

1. **Connessione rifiutata**: Per Java, verifica il server e l'endpoint.
2. **Modulo non trovato**: Installa l'SDK MCP richiesto per il tuo linguaggio
3. **Autorizzazione negata**: Controlla i permessi dei file per il trasporto stdio
4. **Strumento non trovato**: Verifica che il server implementi gli strumenti previsti

### Suggerimenti per il debug

1. **Abilita la registrazione dettagliata** nel tuo SDK MCP
2. **Controlla i log del server** per eventuali messaggi di errore
3. **Verifica che i nomi e le firme degli strumenti** corrispondano tra client e server
4. **Esegui prima il test con MCP Inspector** per convalidare il funzionamento del server

## Documentazione correlata

- [Tutorial principale sui client](./README.md)
- [Esempi di server MCP](../01-first-server/README.md)
- [MCP con integrazione LLM](../03-llm-client/README.md)
- [Documentazione ufficiale MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->