# Progettazione del database e dello schema

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector facoltativo **2.18.0**.
L'SQL di questa lezione serve a configurare il database, non a creare un server MCP indipendente.
Dedica 45–90 minuti, esclusi installazione e provisioning. Completa la
[configurazione](../03-Setup/README.md); per l'esercitazione dal vivo serve inoltre un'
installazione PostgreSQL usa e getta, pgvector, `psql`e un ruolo di provisioning.

## Obiettivi di apprendimento

- Progettare uno schema retail multi-tenant.
- Usare PostgreSQL con pgvector.
- Configurare RLS per l'isolamento dei dati.
- Generare dati di test sintetici.
- Ottimizzare le query retail sulla base dei piani misurati.
- Implementare e verificare le procedure di backup/e ripristino.

## Creare un modello retail coerente

Leggi [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dall'inizio alla fine prima di applicarlo.
Crea sei tabelle con chiavi tenant:

| Tabella | Scopo | Relazione importante |
| --- | --- | --- |
| `stores` | Registro dei tenant | `store_id` chiave primaria |
| `products` | Catalogo, prezzi e inventario | `(store_id, product_id)` |
| `customers` | Record sintetici dei clienti | `(store_id, customer_id)` |
| `sales` | Acquisti dei clienti con data | Chiave esterna composita del cliente |
| `sale_items` | Quantità e prezzo del prodotto al momento della vendita | Chiavi esterne composite per vendita e prodotto |
| `product_embeddings` | Vettori di ricerca | Chiave esterna composita del prodotto |

Il prezzo al momento della vendita appartiene alla voce, così le successive variazioni dei prezzi di catalogo non
riscrivono i ricavi storici. I vincoli numerici impediscono prezzi e quantità di inventario negativi e quantità di vendita non positive. Le chiavi composite impediscono riferimenti tra negozi diversi
anche quando i negozi riutilizzano gli stessi ID numerici di prodotto e
cliente./Tutte e sei le tabelle abilitano e forzano RLS. La policy SELECT confronta

con un'impostazione locale alla transazione e non restituisce righe se tale impostazione è `store_id`
mancante
o vuota. Il/ruolo riceve solo l'autorizzazione SELECT. `mcp_reader` Provisiona un database di laboratorio usa e getta

## Usa un'installazione PostgreSQL isolata con pgvector disponibile e un listener locale protetto da password oppure un servizio privato approvato. Non abilitare

l'autenticazione trust, non esporre un host condiviso e non riutilizzare un database di produzione.
Come operatore, crea un
nuovo database dedicato e vuoto

usando gli strumenti **approvati. Per esempio, con gli strumenti** e
installati, seleziona prima l'host previsto e l'utente di provisioning tramite `createdb` la configurazione protetta di libpq. L'identità di provisioning deve poter `psql` creare il database, i ruoli e l'estensione. In un cluster condiviso, verifica prima che
i nomi dei ruoli
e
non siano già in uso: i ruoli sono
a livello di cluster. `mcp_reader` I comandi seguenti vengono eseguiti da `mcp_ingest` . Usa una richiesta di password oppure un file di
credenziali protetto invece di incorporare una password in un comando:

normalmente non produce output in caso di successo; ogni `solution`comando termina con
. Interrompi l'esecuzione se un comando non riesce. I file creano oggetti; non eliminano

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` database esistenti né sovrascrivono silenziosamente un laboratorio precedente. Il seed richiede un superutente di provisioning perché RLS forzato si applica ai normali proprietari. `psql` Nel cluster dedicato, crea un login non proprietario che eredita
`COMMIT`. Usa una richiesta interattiva della password, non una password SQL salvata nel codice:
In psql, esegui
, poi, se necessario, concedi CONNECT al database di laboratorio dedicato, in base ai criteri di accesso al database. Tieni separati il ruolo di provisioning e quello di acquisizione dati da

. Verifica che il login di runtime non possa
`mcp_reader`creare oggetti in

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

o `\password zava_app`; revoca i privilegi di creazione nello schema pubblico
se le impostazioni predefinite del cluster li concedono ancora.
Per la fase degli embedding, crea un login `zava_app`diverso
che erediti `public` e imposta la relativa password in modo interattivo: `retail`Questo gruppo riceve dallo schema l'accesso in lettura e l'autorizzazione INSERT
e UPDATE solo sugli embedding,

con policy di scrittura limitate al negozio. Non concede autorizzazioni di scrittura su vendite o clienti, né **l'appartenenza a** al login di runtime. Usa questo login solo per `mcp_ingest`
Il file seed contiene due negozi, tre prodotti, clienti sintetici e

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

vendite con totali noti. Non contiene/embedding inventati
Eseguilo come/superutente di provisioning dedicato; RLS forzato non giustifica in alcun modo
la concessione di autorizzazioni di scrittura al ruolo di runtime. `INGEST_DATABASE_URL`.

Verifica l'isolamento effettivo
Configura **con il login di runtime con privilegi limitati ed esegui il**. test RLS dal vivo
. Verifica il contesto mancante, entrambi i negozi su un pool con una sola connessione, le richieste simultanee, la pulizia dopo il rollback e il rifiuto delle scritture.
Le simulazioni offline delle transazioni non dimostrano il funzionamento di RLS. Un parser PostgreSQL non dimostra che l'estensione pgvector esista né che le concessioni di ruoli e le policy funzionino. Esegui il

## test dal vivo sul tuo database per verificare queste proprietà.

Comprendere la memorizzazione e gli indici vettoriali `TEST_DATABASE_URL` L'esempio usa
[, la distanza coseno e un indice HNSW. È una](../solution/README.md#verify-real-postgresql-isolation).
scelta esplicita dello schema, non un'affermazione sull'output di ogni modello. Gli embedding di acquisizione e quelli delle query devono usare la stessa configurazione di
modello in produzione e la stessa dimensione.

Esamina la
ricerca semantica
prima di generare i vettori.

## La distanza coseno confronta le direzioni dei vettori. L'indice Hierarchical Navigable Small World

HNSW `vector(1536)`consente di trovare in modo efficiente i vettori vicini.
La query delle vendite con limiti ha un indice
. Le descrizioni dei prodotti/hanno un indice invertito generalizzato
GIN [per la ricerca full-text. La semplice](../07-Semantic-Search/README.md) query di ranking ibrido combinato potrebbe non
usare in modo ottimale né l'indice testuale
(né quello vettoriale; mantieni il ranking esatto per i piccoli laboratori,) poi valuta il recupero dei candidati,

la fusione `(store_id, sold_on)` e i piani selettivi per tenant su dati reali.
Usa (su query rappresentative in sola lettura in un database di test. Confronta i piani e i risultati prima e) dopo l'indicizzazione. Non forzare
, non impostare parametri privilegiati del server sulle normali connessioni del pool
e non dichiarare valori di throughput senza averli misurati./Esercitazione di backup e ripristino
Usando/approvati, esegui il backup solo del database di laboratorio dedicato in formato custom. Ripristinalo in un

altro database usa e getta vuoto `EXPLAIN (ANALYZE, BUFFERS)` con
e interrompi l'operazione in caso di errori. I ruoli sono oggetti a livello di cluster: ricrea deliberatamente l'appartenenza al ruolo con privilegi limitati e controlla le concessioni dopo il ripristino./Verifica il numero di righe, i totali di ricavi noti, le dimensioni dei vettori, il rifiuto di RLS in assenza di contesto e i risultati per i negozi autorizzati sul database ripristinato. La semplice presenza di un file su disco non costituisce un test di ripristino riuscito. Proteggi i file di backup come dati sensibili e applica i criteri di conservazione della tua organizzazione.
`enable_seqscan=off`Verifica la tua comprensione: il login di runtime non deve essere proprietario delle tabelle né poter aggirare
RLS. Il seed include ricavi di Seattle pari a

## per due giacche antipioggia;

il test dal vivo verifica questo dato sul database effettivo. `pg_dump`Cosa hai imparato
L'integrità dello schema, il privilegio minimo, RLS e l'ambito delle transazioni si rafforzano a vicenda. **e** Precedente: configurazione `pg_restore`
Successivo: implementazione del server
Istruzioni operative per il ripristino

La query dei prodotti ha un indice
per la ricerca full-text. La semplice
query di ranking ibrido combinato potrebbe non
usare in modo ottimale né l'indice testuale

né quello vettoriale; mantieni il ranking esatto per i piccoli laboratori,
poi valuta il recupero dei candidati `"160.00"` e la fusione su dati reali.
Usa

## su query rappresentative in sola lettura in un database di test. Confronta i piani e i risultati prima e dopo l'indicizzazione.

Non forzare
, non impostare parametri privilegiati del server sulle normali connessioni del pool e non dichiarare valori di throughput senza averli misurati. [Precedente: configurazione](../03-Setup/README.md) |
[Successivo: implementazione del server](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->