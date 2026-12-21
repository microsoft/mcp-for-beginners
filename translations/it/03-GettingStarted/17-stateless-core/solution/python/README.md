# Core senza stato in Python

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Scopri l'individuazione, i metadati per chiamata, gli handle espliciti e gli aspetti inter-replica dell'
autorizzazione. Leggi la [lezione e l'avvertenza sull'identità utilizzabile solo localmente](../../README.md)
prima di eseguire la modalità HTTP.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory, crea e attiva un ambiente virtuale,
poi installa le versioni esatte:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS//Linux, attiva con `source .venv/bin/activate` invece.
Le versioni fissate sono MCP SDK 2.3.0, Uvicorn 0.54.0 e httpx2 2.17.0.
La versione minima supportata dall'SDK è 2.0.0; 2.3.0 è la versione prevista dal repository.

## Esegui

```powershell
python -W error client.py
```

È previsto il rilevamento di `2026-07-28`, il rifiuto deliberato della versione non supportata
versione (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, e
`Documents: guide`. Entrambe le chiamate STDIO riportano la replica `stdio`.

Per HTTP, lascia il server in esecuzione:

```powershell
python -W error server.py --http
```

In un altro terminale con lo stesso ambiente:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Sono previste repliche diverse per la creazione e la continuazione, oltre a `Documents: guide`.
Arresta il server con Ctrl+C.

Il gateway inoltra immediatamente i blocchi della risposta, inclusi i messaggi di conferma della
sottoscrizione. Solo `subscriptions/listen` non ha un timeout di lettura; le chiamate ordinarie
mantengono un timeout upstream di cinque secondi. Chiude la risposta upstream
quando termina il flusso downstream. Vedi la [lezione 3.19](../../../19-subscriptions/README.md)
per gli eventi di modifica e il nuovo ascolto; il catalogo di questo esempio non cambia.
La versione esplicita del server fornisce i metadati di identità della risposta consigliati
. Questa identità non sostituisce mai la credenziale didattica.

## Verifica

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Sono previsti cinque test superati e due strumenti elencati. I test avviano e arrestano i propri
server. La provenienza dell'API e i limiti delle evidenze sono descritti nella [lezione](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->