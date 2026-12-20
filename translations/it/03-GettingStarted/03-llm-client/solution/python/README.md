# Collegare un modello agli strumenti MCP

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Collega un modello a una calcolatrice MCP locale tramite un client Python.

## Cosa imparerai

Lascia che il modello selezioni uno strumento e ne restituisca il risultato per formulare una risposta finale.

## Prerequisiti

Usa CPython **3.13.17**, **mcp==2.3.0**, e **openai==3.44.0**.
Ti servono un provider compatibile con OpenAI e un modello configurato.
Consulta l' [esempio di client Python](../../../02-client/solution/python/README.md)
per l'individuazione e lo stdio (input e output standard).

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Su macOS o Linux, usa `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. Il passaggio di copia mantiene intatto un
`.env` file esistente.
Compila `OPENAI_BASE_URL`, `OPENAI_API_KEY`e `OPENAI_MODEL` in `.env`.
Usa un endpoint compatibile con OpenAI, ad esempio quello della tua risorsa Azure OpenAI,
`https://<resource>.openai.azure.com/openai/v1/`e il nome del modello distribuito.
Non eseguire mai il commit di `.env` né inviare le credenziali del provider al server MCP.
Mantieni il file privato; le richieste al provider potrebbero comportare dei costi.
Il provider riceve il prompt, le descrizioni degli strumenti e i risultati degli strumenti. Usa
esempi non sensibili e consulta le informative del provider sul trattamento dei dati.

```powershell
python client.py
```

Controlla il nome e gli argomenti dello strumento proposti, quindi inserisci `y` per approvare la
chiamata. Un rifiuto o un input non interattivo interrompe l'esecuzione senza chiamare lo
strumento. Il client stampa la risposta finale del modello su `Add 2 to 20`. Il risultato
aritmetico corretto è `22`, ma le parole e il comportamento del modello possono variare.

Il client avvia `server.py` tramite stdio, individua esplicitamente il server moderno
, comunica al modello gli schemi dei suoi strumenti, chiede conferma prima di eseguire lo strumento MCP selezionato
e restituisce il risultato dello strumento al provider per ottenere una risposta finale.
I nomi di strumenti sconosciuti e gli argomenti JSON non validi generano errori espliciti.

## Risoluzione dei problemi

Se manca una variabile `OPENAI_` obbligatoria, verifica che `.env` si trovi in questa
directory e contenga l'endpoint, la chiave API e il nome del modello distribuito. Se
il provider rifiuta una richiesta, verifica questi valori e la
disponibilità della distribuzione senza condividere la chiave.

## Cosa impari e verifichi

È il modello a selezionare lo strumento; è il client MCP a eseguirlo. Uno schema dello strumento descrive
i relativi parametri di input. Mantenere la chiamata originale dello strumento dell'assistente e il suo
`tool_call_id` (l'identificatore che associa un risultato alla chiamata) nella conversazione con il
provider consente al modello di utilizzare il risultato anziché indovinarlo.

Esegui i [test Python condivisi](../../../tests/python/README.md) dalla
radice del repository. Il mock offline del provider invia richieste `add(2, 20)` tramite un
client SDK reale e verifica che `22` venga restituito al provider.
L'esecuzione nel cloud richiede credenziali del provider e un modello distribuito.

Schema di riferimento: [client SDK ufficiale](https://py.sdk.modelcontextprotocol.io/client/).

## Verifica la tua comprensione

Chi esegue lo strumento selezionato dal modello? Il client MCP chiama il server MCP,
quindi restituisce il risultato al modello.

## Riepilogo

Il client esegue lo strumento selezionato dal modello e gli restituisce il risultato.

## Prossimi passi

Continua con [usando un server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->