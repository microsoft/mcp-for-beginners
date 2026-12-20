# Primo server .NET

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) e sull'SDK C# SDK 2.4.1.

Esegui un server .NET locale che espone uno strumento per l'addizione.

## Cosa imparerai

Avvia il server tramite stdio e ispeziona il suo strumento.

## Prerequisiti

Usa [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Per Inspector 2.18.0, installa [Node.js 26.14.0 LTS](https://nodejs.org/).
Esegui i comandi qui sotto da questa directory.
Consulta la [lezione sul primo server](../../README.md).

L'SDK gestisce `server/discover`, i metadati di versione e funzionalità per ogni richiesta e i `resultType` campi. Il test automatizzato fissa la versione del protocollo, così non può passare silenziosamente a una procedura di handshake precedente.

## -1- Installa le dipendenze

```bash
dotnet restore
```

## -2- Esegui l'esempio

```bash
dotnet run
```

Il server usa il trasporto stdio: attende un client su stdin e scrive i messaggi di log su stderr. Premi `Ctrl+C` per arrestarlo.

## -3- Testa l'esempio

Inspector avvia una propria copia del server, quindi non è necessario lasciare in esecuzione quello del passaggio 2. Esegui il comando seguente:

Prima compila, poi avvia il server compilato, così il ripristino dei pacchetti o l'output della compilazione non interferiscono con il protocollo:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Dovrebbe avviarsi un server web con un'interfaccia visiva che consente di testare l'esempio.

Una volta connesso il server, prova a elencare gli strumenti ed esegui `add`, con gli argomenti 2 e 4 dovresti vedere `Sum 6` nel risultato.

### Test in modalità CLI

Puoi avviarlo direttamente in modalità CLI eseguendo il comando seguente:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

L'elenco dovrebbe includere `add` e i relativi argomenti interi `a` e `b`. Le
risposte complete includono campi del protocollo come `resultType`, `ttlMs`, e
`cacheScope`. I log del server possono comparire anche su stderr.

> [!NOTE]
> Il metodo C# viene chiamato `Add`, ma l'SDK C# pubblica i nomi degli strumenti in snake_case, quindi lo strumento si chiama `add`.

Per invocare uno strumento, digita:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Il risultato dello strumento dovrebbe contenere `Sum 3`.

> [!TIP]
> Per saperne di più su [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test automatizzato del protocollo

Dopo aver clonato l'intero repository, segui [le istruzioni per i test .NET](../../../tests/dotnet/README.md). Compilano questo server e verificano il rilevamento, l'elenco degli strumenti, `add`e il rifiuto di una versione del protocollo non supportata.

Se il registro npm che usi non contiene la versione fissata di Inspector, le
istruzioni per i test collegate spiegano come compilarlo dal codice sorgente. Mantieni
`--protocol-era modern` per evitare il valore predefinito obsoleto della CLI.

## Risoluzione dei problemi

Se Inspector non riesce ad avviare il server, verifica che `dotnet build` sia stato completato e che
il file DLL compilato esista nel percorso indicato sopra.

## Verifica la tua comprensione

Perché compilare prima di avviare Inspector? Avviare il server compilato evita di
inserire l'output della compilazione nel flusso del protocollo stdio.

## Riepilogo

Inspector avvia il server e invoca il suo strumento di addizione tramite stdio.

## Prossimi passi

Prosegui con [il tuo primo client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->