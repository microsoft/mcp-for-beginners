# Input con più round trip in Python

Questa lezione si basa sulla specifica [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Impara a restituire `input_required`, proteggere lo stato, ottenere una decisione dell'utente e
riprovare con un'eco esatta dello stato. Leggi
[l'identità della lezione e i limiti di riproduzione](../../README.md#protect-continuation-state).

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS//Linux, attiva con `source .venv/bin/activate` invece.
Le versioni bloccate sono MCP SDK 2.3.0, Uvicorn 0.54.0 e httpx2 2.17.0.
La versione minima supportata dall'SDK è 2.0.0; questo esempio usa la versione più recente prevista dal repository.

## Esegui

```powershell
python -W error client.py
```

Aspettati `input_required: original request has ended`. Digita `brief` quando
ti viene richiesto, quindi aspettati `complete: brief note about MCP`. Ripeti con `decline`
oppure `cancel`; non dovrebbe comparire alcuna nota. Il client non fornisce mai automaticamente il consenso.

Per HTTP, lascia il server in esecuzione:

```powershell
python -W error server.py --http
```

In un altro terminale con lo stesso ambiente:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

L'interazione è la stessa. Arresta il server con Ctrl+C.

## Esegui il laboratorio in modalità URL

`url_server.py` espone `demo_forecast`, che raccoglie una chiave API fittizia sulla
propria pagina locale di loopback. `url_client.py` mostra l'URL esatto e chiede conferma prima di
aprire un browser, non recupera mai l'URL autonomamente e riprova la chiamata originale
per ottenere il risultato. Leggi prima la
[guida dettagliata della lezione](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Digita `open`, accedi alla pagina come `local-process`, inserisci una chiave come
`demo-key-12345`, quindi premi Invio nel terminale. Aspettati
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Digita `decline` invece per vedere
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Aggiungi `--no-browser` per stampare l'URL invece di aprire un browser.

Per HTTP, lascia `python -W error url_server.py --http` in esecuzione, quindi esegui:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Accedi alla pagina come `local-alice`, l'identità inviata da questo client.

Entrambi i client rifiutano un `resultType` che non riconoscono, invece di considerarlo
completo; vedi
[Controlla resultType prima di agire](../../README.md#check-resulttype-before-you-act).

## Verifica

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Aspettati cinque test di protocollo superati, `Ran 27 tests` con `OK` per la modalità URL
e `resultType` test, e lo `preview_note` strumento. I test avviano e arrestano
i propri server e attendono che ogni server HTTP risponda prima di iniziare.
Inspector verifica il rilevamento; i test del client SDK esercitano l'intero round trip.
Vedi [le fonti API e le prove](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->