# Registrare strumenti Python con schemi

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server Python di basso livello che descrive e convalida gli argomenti di uno strumento.
Uno schema descrive i nomi e i tipi di argomento previsti.

## Cosa imparerai

Registrare uno strumento con uno schema e richiamarlo da un client MCP.

## Prerequisiti

Usa CPython **3.13.17** e **mcp==2.3.0**.

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Su macOS o Linux, attiva con `source .venv/bin/activate`.
Il client avvia il server stdio di basso livello e richiama `add(5, 3)`.
L'output elenca lo `add` strumento e il contenuto del risultato contiene `8.0`.

## Cosa impari

`tools/schema.py` definisce il modello di input usando Pydantic, una libreria Python per la
convalida dei dati;
`tools/add.py` associa lo schema al relativo gestore. Il server pubblicizza lo schema
completo `model_json_schema()` invece di ricostruire manualmente uno schema con perdita di informazioni.
Registra i gestori dell'SDK `on_*` e restituisce errori dello strumento in caso di input non validi.

Esegui i [test Python condivisi](../../../tests/python/README.md) dalla
radice del repository. Verificano il rilevamento, le chiamate corrette e non valide, la stabilità dell'elenco
e l'esecuzione del client al di fuori di questa directory.

Modello di riferimento: [guida ufficiale al server di basso livello](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Risoluzione dei problemi

Se Python non riesce a importare `mcp` o `pydantic`, attiva l'ambiente virtuale e
riesegui `python -m pip install -r requirements.txt` da questa directory.

## Verifica la comprensione

Perché fornire uno schema di input completo? Indica ai client quali argomenti lo strumento
accetta e consente la convalida.

## Riepilogo

Il server convalida gli argomenti dello strumento rispetto a uno schema e gestisce ogni chiamata.

## Prossimi passi

Torna alla [lezione avanzata sul server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->