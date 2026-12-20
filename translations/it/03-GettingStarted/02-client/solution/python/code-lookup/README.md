# Esercizio facoltativo: ricerca di codice locale tramite stdio

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17** e **mcp==2.3.0**, come indicato nella
[configurazione del client Python](../README.md). Ti servirà anche Git.

Crea un repository Git usa e getta, selezionalo esplicitamente e usa un client MCP
per individuare e chiamare uno strumento di ricerca locale. Non serve un account cloud.
Dopo aver installato la dipendenza fissata a una versione specifica, l'esercizio non richiede accesso alla rete.

## Prepara un repository usa e getta

Da questa directory, scegli una **cartella nuova e vuota** . Questi esempi creano una
cartella chiamata `lookup-fixture` nella directory temporanea del sistema e vi copiano
solo l'esempio incluso nel pacchetto. Se il percorso esiste già, scegline un altro.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS o Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Il client avvia `server.py` con la directory selezionata, invia una richiesta reale
`server/discover`, elenca `find_symbol`e lo chiama per `parse_config`. Il
risultato indica la posizione della definizione alla riga 1 e di una chiamata alla riga 6 all'interno di
`load_config`. Prova a modificare il repository usa e getta `example.py` e a rieseguire il client.
Al termine, rimuovi solo la cartella usa e getta che hai creato.

## Comprendi i limiti

- Selezionare una cartella non equivale a creare una sandbox. Il processo del server ha i permessi
  del sistema operativo dell'utente che lo ha avviato. Usa una cartella usa e getta,
  esamina qualsiasi server prima di eseguirlo e, se necessario, applica l'isolamento a livello di sistema operativo.
- Questo esempio legge solo `example.py` e non crea un indice né una cache.
  Altri server locali di ricerca del codice potrebbero scrivere indici o cache. `git init`
  scrive invece una `.git` directory.
- Questo client non si connette a un modello. Un client connesso a un modello potrebbe inviare
  al proprio fornitore le righe di codice sorgente restituite. Esamina i dati e le autorizzazioni prima di
  abilitare un'integrazione di questo tipo; non inviare segreti.
- Lo strumento analizza la sintassi Python senza eseguire il file. Rileva le chiamate dirette a nomi,
  non un grafo delle chiamate completo o verificato: alias, metodi, chiamate
  dinamiche, importazioni e comportamento in fase di esecuzione richiedono un'analisi separata.
  Le chiamate nei decoratori e nei valori predefiniti delle funzioni vengono attribuite alla funzione che le contiene
  oppure all'ambito del modulo se non ne esiste una. Legge al massimo 64 KiB
  e rifiuta un collegamento simbolico a `example.py`.

Esegui i [test Python condivisi del Modulo 03](../../../../tests/python/README.md)
per verificare il rilevamento, le chiamate e la gestione degli errori. Come esempio della community,
[Sem](https://github.com/Ataraxy-Labs/sem) è un server open source di ricerca del codice
che applica idee correlate a repository reali. Non è richiesto né
raccomandato da questo esercizio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->