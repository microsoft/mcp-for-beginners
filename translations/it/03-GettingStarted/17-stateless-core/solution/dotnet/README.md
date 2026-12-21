# Nucleo senza stato con .NET

Questa lezione è pensata per [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Impara la vera individuazione, i metadati per richiesta, gli handle espliciti e il supporto tra repliche per
l'autorizzazione. Leggi la [lezione e l'avviso sull'identità solo locale](../../README.md)
prima di eseguire la modalità HTTP.

## Prerequisiti e configurazione

Usa .NET SDK 10.0.404 e Python 3.13.17 per il runner di test della libreria standard.
In questa directory:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` e `ModelContextProtocol.AspNetCore` sono fissati alla versione
2.4.1, destinato a `net10.0`. La versione minima dell'SDK supportata è 2.0.0; questo esempio usa
la versione di destinazione più recente del repository. La compilazione considera gli avvisi come errori.

## Esegui

```powershell
dotnet run --no-build -- --client
```

Dovresti vedere `Discovered 2026-07-28`, entrambi i nomi degli strumenti e un risultato contenente `guide`.
Il client fissa la revisione ed esegue l'individuazione reale senza ricorrere a fallback legacy.

Per HTTP, lascia questo server in esecuzione:

```powershell
dotnet run --no-build -- --http
```

In un altro terminale:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Dovresti ottenere un risultato JSON contenente `guide`. I test verificano che la creazione e
la continuazione usino repliche diverse. Arresta il server con Ctrl+C.

## Verifica

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Aspettati cinque test superati e due strumenti elencati. I test avviano e arrestano i propri
server. La provenienza dell'API e i limiti delle evidenze sono descritti nella [lezione](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->