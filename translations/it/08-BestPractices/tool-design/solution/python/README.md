# Progettazione degli strumenti in Python

> Questa lezione è conforme alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crea un banco ordini con strumenti tra cui un modello possa scegliere e che un client possa
verificare prima di fidarsi. Leggi la [panoramica della lezione](../../README.md) per prima.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS//Linux, attiva con `source .venv/bin/activate` invece.
`requirements.txt` blocca MCP SDK 2.3.0, oltre a Pydantic e alle `jsonschema`
versioni a cui viene risolto, così gli schemi generati e gli hash in
`tool_pins.json` rimangono stabili.

## Esegui

```powershell
python -W error demo.py
python pin_tools.py --check
```

La demo si connette a `server.py` e a `untrusted_server.py` in-process e stampa
un report JSON. Confrontalo con l' [output previsto](../../README.md#run-the-lab).
Il controllo dei pin stampa `All 4 tool definitions match their pins.` e termina con il codice
0. Termina con codice 1 se cambia una definizione di strumento o l'ordine degli strumenti.

Per eseguire il banco ordini tramite stdio, ad esempio con MCP Inspector, usa:

```powershell
python server.py
```

Se modifichi intenzionalmente il nome, il titolo, la descrizione, gli schemi o le annotazioni di uno strumento
di proposito, controlla la nuova definizione, poi esegui `python pin_tools.py` per riscrivere
`tool_pins.json`.

## Verifica

```powershell
python -W error -m unittest -v test_tool_design
```

Aspettati 37 test superati. La maggior parte si connette direttamente a un server in-process. Uno
viene avviato `server.py` due volte come sottoprocesso stdio per verificare che l'elenco degli strumenti sia
lo stesso dopo un riavvio. Il test di rete blocca le ricerche DNS, le connessioni socket non loopback
e il recupero degli URL mentre controlla i `$ref` valori remoti.

Se hai `pytest` installato, esegue la stessa suite:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->