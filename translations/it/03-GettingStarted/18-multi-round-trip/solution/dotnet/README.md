# Input a più round trip con .NET

Questa lezione segue la [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Scopri `InputRequiredException`, lo stato protetto con scadenza e un handler di elicitation dell'SDK
che richiede una decisione reale all'utente. Leggi i
[limiti di identità e di protezione dai replay](../../README.md#protect-continuation-state).

## Prerequisiti e configurazione

Usa .NET SDK 10.0.404 e Python 3.13.17 per l'esecutore di test della libreria standard.
In questa directory:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` e `ModelContextProtocol.AspNetCore` sono fissati alla versione
2.4.1, con destinazione `net10.0`. La versione minima supportata dell'SDK è 2.0.0; questo esempio usa
la destinazione più recente del repository. La compilazione considera gli avvisi come errori.

## Esegui

```powershell
dotnet run --no-build -- --client
```

Attendi `input_required: original request has ended`. Digita `brief` quando
richiesto, quindi attendi `complete: brief note about MCP`Ripeti con `decline`
oppure `cancel`; non è previsto alcun messaggio. L'SDK ripropone lo stato e riprova solo dopo che l'
handler restituisce la decisione dell'utente.

Per HTTP, lascia questo server in esecuzione:

```powershell
dotnet run --no-build -- --http
```

In un altro terminale:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

L'interazione è la stessa. Arresta il server con Ctrl+C.

## Verifica

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Attendi cinque test superati e lo strumento `preview_note` . I test avviano e arrestano
i propri server. Inspector verifica il rilevamento; i test del client SDK esercitano
l'intero round trip. Consulta [le fonti API e le prove](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->