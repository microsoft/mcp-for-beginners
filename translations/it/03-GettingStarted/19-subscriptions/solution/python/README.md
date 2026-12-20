# Sottoscrizioni in Python

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ascolta le modifiche alla bacheca, recupera i dati a ogni evento e ripristina la connessione dopo che il server
chiude il flusso. Leggi prima la [panoramica della lezione](../../README.md) per iniziare.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS/e Linux, attiva con `source .venv/bin/activate` invece.
L'unico vincolo di versione è MCP SDK 2.3.0.

## Esegui

```powershell
python -W error client.py
```

Il client si avvia `server.py` tramite stdio, esegue un ciclo di vita di sottoscrizione
e stampa un report JSON. Confrontalo con l'
[output previsto](../../README.md#run-the-lab).

## Verifica

```powershell
python -W error -m unittest -v test_subscriptions
```

Sono previsti 14 test superati. La maggior parte si connette direttamente a un server in-process.
Il test di perdita del trasporto esegue invece il dispatcher JSON-RPC dell'SDK su flussi
in memoria, chiude l'output del server senza un risultato di completamento e apre una
nuova connessione. Verifica `SubscriptionLost`, la nuova sottoscrizione, uno snapshot aggiornato
dopo una modifica non rilevata, nessuna riproduzione degli eventi e la consegna di nuovi eventi.
I test dei nuovi tentativi instradano il server tramite `recording_relay` da
`wire_recorder.py`, scartano la prima `add_task` risposta e riprovano con e senza
un `operation_key`. Il test del client documentato esegue il client stdio come
sottoprocesso con `--record`, quindi verifica la traccia registrata.

## Registra una traccia del protocollo

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Per registrare qualsiasi server stdio, in qualsiasi linguaggio, anteponi il registratore al suo
comando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Vedi [Distinguere il flusso di ascolto da quello delle chiamate](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->