# Verifica degli esempi Python del Modulo 03

Questa lezione fa riferimento a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17** e MCP Python SDK **2.3.0**.

## Cosa imparerai

Usa questo riferimento intermedio facoltativo insieme a
[Test e debug](../../08-testing/README.md).
Rientra nella stima di 45–90 minuti della lezione, esclusa la configurazione.
Eseguirai i controlli degli esempi Python e distinguerai il traffico MCP reale dalle
risposte simulate del provider.

## Prerequisiti

Completa [Primo server Python](../../01-first-server/solution/python/README.md)
e leggi [Modulo 02](../../../02-Security/README.md) prima degli esempi di autorizzazione
. Per ripassare client, strumenti e trasporti, consulta
[Concetti fondamentali](../../../01-CoreConcepts/README.md). Inizia dalla radice del repository
con l'ambiente virtuale della lezione sul primo server attivo. Esegui
`python --version` per confermare l'interprete.

## Come funzionano i controlli

Una *fixture* prepara un test e ne esegue la pulizia al termine. Queste fixture avviano
server sul computer locale e generano chiavi di firma temporanee. Il provider
del modello è simulato; le richieste ai server MCP sono reali. Non ti serve
un account cloud né un token di accesso.

## Eseguire la suite

### Passaggio 1: installa i pacchetti di test

Nell'ambiente attivo, esegui:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Passaggio 2: esegui entrambi i gruppi di test

Passa entrambe le directory a pytest per controllare gli esempi e la calcolatrice:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Un'esecuzione completata correttamente termina con il riepilogo di `passed` pytest, senza errori. Se
pytest non riesce a importare un pacchetto, usa `python -m pip --version` per controllare l'
ambiente prima di ripetere il passaggio 1. Se un test non riesce, ripeti il passaggio 2 con
`-x` per fermarti al primo errore e vederne il nome.

## Copertura per directory di esempio

Tutti i percorsi qui sotto sono relativi a `03-GettingStarted`. Per la terminologia dei token, relativa a
(JWT e alle chiavi pubbliche usate per verificarlo), consulta
[Autenticazione semplice](../../11-simple-auth/README.md).
MRTR sta per [richiesta con più round trip][mrtr]: il
server può chiedere al client di fornire altri dati.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Directory di esempio | Copertura |
| --- | --- |
| `01-first-server/solution/python` | Individuazione, entrambi gli strumenti e un modello |
| `02-client/solution/python` | Client avviato al di fuori della propria directory; ricerca facoltativa del codice tramite stdio |
| `03-llm-client/solution/python` | Risultato dello strumento restituito a un modello simulato |
| `05-stdio-server/solution/python` | Quattro strumenti e argomenti non validi |
| `06-http-streaming/solution/python` | Avanzamento, instradamento e intestazioni HTTP |
| `10-advanced/code/python` | Definizioni degli strumenti, convalida e client |
| `11-simple-auth/code/basic/python` | Verifica del token e `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Firma del token; nessun server MCP |
| `11-simple-auth/solution/python` | Verifica del token e `Admin.Write` |
| `16-foundry-toolbox/python` | Intestazione Bearer, elenco degli strumenti e metadati di approvazione con un sostituto locale; nessun Azure |
| `samples/python` | Strumenti della calcolatrice, divisione per zero e client |

Alcuni esempi condividono helper: i due esempi di autenticazione usano gli stessi
controlli dei token.
Esegui entrambi i percorsi nel passaggio 2 per esercitare il codice condiviso oltre
alla calcolatrice. La suite compila anche gli snippet Python selezionati delle lezioni
ed esegue offline l'esempio sui test e la calcolatrice Toolkit.

## Controlli di protocollo e sicurezza

L'individuazione chiede a un server quali funzionalità supporta. I client fissano `mode="2026-07-28"`,
inviando un effettivo `server/discover` con
`client.session.send_discover("2026-07-28")`, convalidano `DiscoverResult`e
lo adottano. In questo SDK, `session.discover()` da solo restituisce il risultato sintetico
memorizzato nella cache e installato dalla modalità con versione fissata. Il fallback automatico legacy e un
risultato sintetico non dimostrano il supporto moderno.
Altri test esaminano direttamente i messaggi. Controllano il tipo di risultato,
se i risultati possono essere riutilizzati, se gli elenchi ripetuti degli strumenti mantengono
lo stesso ordine e se una versione non supportata restituisce `-32022`.
I test esercitano gli strumenti, le risorse e i modelli di risorse. Questi
server non offrono prompt.

I controlli HTTP richiedono richieste POST con metadati corrispondenti di versione/metodo/nome e senza
inizializzazione legacy, intestazioni di sessione o flusso GET autonomo.
I test di autorizzazione distinguono le credenziali mancanti o non valide (401)
da quelle prive dell'autorizzazione per l'operazione (403). Inoltre
controllano le firme, la scadenza e l'emittente e il destinatario previsti del token.
I test MRTR usano [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), un server di
elicitation riservato ai test, al posto degli esempi Sampling rimossi. Esercitano
chiamate reali tramite stdio e HTTP, approvazione,/rifiuto,/annullamento, manomissione, scadenza,
modifica degli argomenti, rifiuto della continuazione tra strumenti e tra chiamanti, e
riproduzione identica. Il test del soggetto autenticato usa ancora il verificatore
JWT reale della soluzione di autenticazione.

## Limiti

La suite non verifica un provider di modelli reale, l'accesso né la distribuzione.
La fixture di test conserva i record in memoria; un riavvio li cancella.
Lo stato sigillato non impedisce che una riproduzione identica crei un altro
record. Le modifiche in produzione richiedono idempotenza persistente e legata al chiamante e
autorizzazione per ogni operazione. La fixture non è un esempio di distribuzione.

Approfondimenti: [test ufficiali dell'SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
e [autorizzazione](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifica la comprensione

Se un test del client del modello ha esito positivo, quale percorso ha verificato? Il modello simulato
può richiedere uno strumento e riceverne il risultato tramite un client MCP e un
server reali. Non ha testato il tuo account provider attivo.

## Riepilogo e passaggio successivo

Puoi usare i controlli locali per esercitare strumenti, trasporti e autorizzazione
senza inviare dati a un provider. Torna a
[Test e debug](../../08-testing/README.md) per progettare un controllo personalizzato.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->