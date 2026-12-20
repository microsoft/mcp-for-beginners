# Integrazione della ricerca semantica

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector opzionale **2.18.0**.
Gli [adattatori per provider e repository](../../../../11-MCPServerHandsOnLabs/solution/retail.py) e il
[comando di acquisizione](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sono il codice sorgente eseguibile per questa fase.
Dedica 45–90 minuti, esclusi la configurazione e il provisioning del cloud. Completa
[lo sviluppo degli strumenti](../06-Tools/README.md). L'acquisizione e la ricerca dal vivo richiedono
il database del lab 04 e la configurazione opzionale del provider del lab 03;
i test degli adattatori non richiedono nessuno dei due servizi.

## Obiettivi di apprendimento

- Integra gli embedding di Azure OpenAI in Microsoft Foundry.
- Usa la similarità coseno di pgvector.
- Crea una ricerca di prodotti in linguaggio naturale.
- Combina segnali di ricerca full-text e vettoriale.
- Misura e ottimizza le query vettoriali.
- Genera consigli basati sulla similarità tra prodotti.

## Mantieni compatibili l'acquisizione e il recupero

Un embedding è una rappresentazione numerica, non un identificatore di documento né un'autorizzazione. Confronta i vettori solo se sono stati prodotti usando impostazioni compatibili per
il modello
e la distribuzione, oltre alle dimensioni. Questo esempio richiede 1536 dimensioni/e memorizza
il vettore `vector(1536)`. Seleziona una distribuzione che supporti tale richiesta;
non dedurre la compatibilità dal nome della distribuzione scelto dall'utente.

L'adattatore del provider dell'app usa l'endpoint della risorsa insieme a
`/openai/v1/embeddings`un token di accesso Entra. Il campo `model` è il nome effettivo della distribuzione.
Ottiene un token di accesso Entra separato per il provider e non inoltra
un token MCP. Consulta la [guida ufficiale agli embedding](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Non si ricorre a vettori casuali o classifiche inventate. Gli errori HTTP sono
segnalati chiaramente; i vettori malformati, non finiti, nulli o di lunghezza errata vengono rifiutati.
Il test del provider iniettato verifica la richiesta in uscita e la struttura della risposta,
ma per verificare una distribuzione e un'identità reali è necessaria una chiamata dal vivo con
credenziali appropriate.

## Genera i vettori dei prodotti

Completa la [configurazione del database](../04-Database/README.md) e
[la configurazione del provider](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Esamina le descrizioni prima di inviarle a un provider esterno. I
record inclusi sono sintetici; i dati reali del catalogo/e dei clienti possono avere ulteriori
requisiti di residenza dei dati e riservatezza.

Fornisci `INGEST_DATABASE_URL` solo al processo di acquisizione dell'operatore, usando
l'accesso separato e limitato che eredita i permessi `mcp_ingest` dal lab 04. Può leggere
le descrizioni dei prodotti e inserire o aggiornare gli embedding nel rispetto delle policy limitate al negozio, ma non
modificare dati di vendita o dei clienti. È separato dall'accesso di runtime. Il processo di acquisizione
non riceve testo arbitrario da un chiamante MCP e non è esposto come strumento.

Da `solution`, esegui:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Fornisci anche `DATABASE_URL` e `ALLOWED_STORES` come descritto nella
[configurazione della soluzione](../solution/README.md#run-against-real-dependencies), e
le impostazioni del provider del lab 03. Il programma di acquisizione non mostra alcun messaggio di completamento:
un'uscita normale indica che ha terminato; in caso di errore, viene stampato un messaggio. Cancella la
DSN di acquisizione dal terminale al termine, usando `Remove-Item Env:INGEST_DATABASE_URL`.

L'acquisizione applica l'ambito del negozio a ogni transazione, chiama il provider reale al di fuori
della transazione e poi associa il vettore restituito come valore SQL. Non
mantiene aperta una transazione del database mentre attende una richiesta di embedding esterna.
Le esecuzioni successive aggiornano gli `(store_id, product_id)` embedding esistenti.

Il piccolo laboratorio usa una sola distribuzione configurata e nessuna cache di embedding. Per una
migrazione del modello, ricrea il corpus di vettori in una tabella e un indice/con versione e
cambia le query in modo atomico; non mescolare vettori vecchi e/nuovi. Una chiave di cache per la produzione
deve includere tenant,/classificazione dei dati, versione del modello, dimensioni e
testo normalizzato, con dimensioni limitate, scadenza e invalidazione.

## Confronta il recupero semantico e quello ibrido

Chiama `search_products` tramite un host compatibile, ad esempio la configurazione opzionale di
[VS Code](../09-VS-Code/README.md), con:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Questo è l'oggetto degli argomenti dello strumento. Lo strumento verifica l'autorizzazione **prima**
di chiamare il provider, quindi i negozi per cui la richiesta è negata non comportano né lavoro del provider né
letture del database. L'esempio fornito `client.py` mostra `sales_summary` solo la struttura;
non esegue questa ricerca. Se non disponi di un host compatibile, usa invece i test offline
del provider e del protocollo; non verificano la ricerca dal vivo.

La modalità semantica ordina in base a `1 - cosine_distance`. La modalità ibrida combina quel punteggio
con il punteggio full-text di PostgreSQL usando pesi espliciti nell'esempio, 0,7 e 0,3.
Questi punteggi non sono probabilità di rilevanza calibrate e i pesi non sono
un valore ottimale supportato da prove. Un criterio deterministico di spareggio basato sull'ID del prodotto stabilizza
l'ordinamento a parità di punteggio.

La query ibrida fissa privilegia la chiarezza e una valutazione precisa su un dataset piccolo.
Non garantisce un recupero efficiente dei candidati HNSW. Con dati più grandi, confronta
insiemi di candidati filtrati per tenant, la fusione reciproca dei ranghi e le baseline esatte
prima di modificare il comportamento del recupero. La fusione reciproca dei ranghi combina le classifiche
usando la posizione di ciascun elemento negli elenchi; il richiamo misura quanti elementi
pertinenti trova una ricerca. Valuta il richiamo dopo il filtraggio RLS.

## Consiglia prodotti correlati

`recommend_products(store_id, product_id, limit)` legge il vettore del prodotto di partenza
nel medesimo contesto del negozio, interroga i prodotti simili ed esclude quello di partenza.
Un ID prodotto appartenente a un altro negozio non aggira RLS né il controllo del negozio
dell'applicazione. Gli embedding mancanti generano errori espliciti.

La ricerca restituisce gli ID, i nomi e le descrizioni dei prodotti di origine, oltre alla similarità. Un host
può usare questi dati come contesto per la generazione aumentata dal recupero, con citazioni
e separazione tra istruzioni e/dati. Questo esempio non inventa una distribuzione di un modello di chat
né invia di nascosto i risultati della ricerca a un secondo provider.

## Metti alla prova

Prepara un piccolo insieme di valutazione della rilevanza: testo della query, negozio autorizzato, prodotti attesi
ed elementi deliberatamente irrilevanti. Confronta il richiamo semantico e ibrido a un
limite fisso, la latenza e il costo del provider. Includi risultati vuoti e un negozio senza
vettori. Non dichiarare mai queste misurazioni sulla base di risposte simulate del provider.

Esegui prima i test dell'adattatore del provider da `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

I test dovrebbero terminare senza errori; usano un provider iniettato.
Dopo l'acquisizione dal vivo, verifica il numero di vettori/e le dimensioni per negozio, quindi esegui una ricerca
usando il ruolo di runtime. Registra la versione effettiva del modello/e della distribuzione/e le date insieme a
alle tue misurazioni.

Verifica la tua comprensione: se l'acquisizione degli embedding dal provider non riesce, la ricerca restituisce un
errore anziché risultati inventati. Per confrontare la rilevanza dal vivo servono
vettori reali generati con impostazioni compatibili per il modello e le dimensioni.

## Cosa hai imparato

Un recupero efficace richiede vettori compatibili, isolamento dei tenant e una rilevanza
misurata. [Precedente: sviluppo degli strumenti](../06-Tools/README.md) |
[Successivo: test e debugging](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->