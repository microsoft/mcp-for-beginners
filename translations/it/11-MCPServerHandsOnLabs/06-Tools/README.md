# Sviluppo di strumenti

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector facoltativo **2.18.0**.
Tutti gli strumenti si trovano nel [server canonico](../../../../11-MCPServerHandsOnLabs/solution/server.py); non assemblare
una seconda applicazione a partire da frammenti parziali.
Dedica 45–90 minuti, esclusa la configurazione. Completa
[l'implementazione del server](../05-MCP-Server/README.md) e installa i
[requisiti di test](../solution/README.md#run-without-external-services).

## Obiettivi di apprendimento

- Progettare strumenti con parametri convalidati.
- Implementare l'accesso al database resistente alle SQL injection.
- Esporre un'introspezione utile dello schema.
- Creare analisi personalizzate sulle vendite.
- Segnalare esplicitamente gli errori e degradare senza inventare dati.
- Limitare il lavoro degli strumenti e misurarne le prestazioni.

## Scegli un contratto circoscritto

| Strumento | Argomenti aziendali obbligatori | Risultato |
| --- | --- | --- |
| `health` | `store_id` | Stato del database |
| `schema` | `store_id` | Tabella retail visibile/metadati delle colonne |
| `sales_summary` | `start`, `end`; `store_id` forniti o selezionati tramite MRTR | Primi 50 aggregati dei ricavi dei prodotti |
| `search_products` | `store_id`, `query`; facoltativamente, limitati `limit`, `mode` | Corrispondenze di prodotti semantiche o ibride |
| `recommend_products` | `store_id`, positive `product_id`; facoltativamente, limitati `limit` | Prodotti simili autorizzati, escluso quello di partenza |

Le date definiscono un intervallo semiaperto `[start, end)` di massimo 366 giorni. Il testo di
ricerca contiene da 1 a 1000 caratteri; i limiti dei risultati vanno da 1 a 50. Gli identificatori degli store hanno una
forma vincolata, ma **è l'allowlist del soggetto**, e non quella forma a concedere l'accesso.

Le annotazioni degli strumenti di sola lettura aiutano gli host a prendere decisioni. Non applicano i
permessi. A farlo sono l'autorizzazione, le transazioni di sola lettura, i privilegi SELECT-only, RLS
e la parametrizzazione.

## Sostituisci SQL arbitrario con query con nome

L'app supporta l'individuazione dello schema e l'analisi dei ricavi tramite
operazioni esplicite. Il modello non può inviare SQL, scegliere un ruolo di
connessione, impostare direttamente il contesto RLS o fornire identificatori arbitrari.

Esamina `SALES_SQL` e `SEARCH_SQL` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Gli ID degli store, le date, i vettori, il testo e i limiti sono valori associati come parametri. Una blocklist di parole chiave
o un controllo testuale «solo SELECT» non sono un parser SQL né un confine di sicurezza.

Per aggiungere un nuovo report, specificane i parametri aziendali, scrivi una query fissa,
limita le join ai tenant e testa l'autorizzazione e l'associazione dei parametri SQL prima di registrare
lo strumento. Se gli identificatori devono variare, associa una piccola enumerazione esplicita a frammenti SQL fissi
; i segnaposto associano valori, non sintassi SQL.

## Segui il flusso MRTR

Chiama `sales_summary` con le date ma senza uno store:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Questo è un oggetto di parametri per la chiamata di uno strumento, non un envelope JSON-RPC grezzo completo.
L'SDK aggiunge i metadati della richiesta corrente.

Il server restituisce `input_required` con una `inputRequests.store` voce il cui
metodo è `elicitation/create` e il cui `params.requestedSchema` è uno schema a oggetto
. Un client compatibile raccoglie la scelta, quindi riprova lo stesso strumento
e gli stessi argomenti con `inputResponses`. Riporta gli eventuali valori opachi `requestState` senza modificarli, se
l'SDK ne ha restituito uno.

Il gestore usa `ctx.input_responses` e `types.ElicitResult` in Python,
non supposizioni sugli attributi in camelCase tipiche del formato wire. Controlla l'accettazione, il/rifiuto/l'annullamento,
convalida il valore selezionato e ripete l'autorizzazione prima di interrogare il database. Non viene eseguita alcuna operazione
sul database durante il turno di richiesta o in caso di annullamento.

Il flusso attuale non necessita di un handle di continuazione dell'applicazione: le date restano
esplicite e la risposta relativa allo store non è una capability. Non considerare input di risposta riprodotti o
non richiesti come autorizzazione. Se un esercizio successivo aggiunge operazioni che richiedono
approvazione, associa lo stato di/approvazione al chiamante autenticato e all'
azione esatta; questo esempio di selezione dello store non costituisce un'approvazione per effetti collaterali.

## Restituisci dati concreti ed errori utili

Il report usa un `CallToolResult` con contenuto leggibile da una persona e
`structured_content`. Gli altri strumenti restituiscono dizionari che l'SDK avvolge nei
risultati correnti. Uno store non autorizzato, un intervallo non valido, un embedding mancante o un errore di dipendenza
è un errore, mai un ripiego vuoto considerato riuscito.

La ricerca non restituisce silenziosamente risultati per parole chiave se il servizio di embedding non funziona.
Rendi visibile l'errore affinché l'host possa spiegarlo, riprovare secondo una policy esplicita e
limitata, oppure scegliere un altro strumento. Non divulgare al modello le risposte del provider o
i dettagli della connessione al database.

## Esercizio

Da `solution`, esegui i test MRTR e di convalida:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Confronta le chiamate con store mancante, store annullato e store non autorizzato nel
[codice sorgente dei test](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Verifica
che una selezione di Redmond con un principal autorizzato solo per Seattle non raggiunga né il
repository né il provider.

Progetta un report di inventario circoscritto usando la colonna esistente relativa alle scorte dei prodotti.
Definisci il contratto di autorizzazione e di output prima di aggiungerlo. Misura la
query su dati reali, invece di considerare i tempi ridotti dei test offline come risultati di
test di carico.

Verifica la tua comprensione: richiedere uno store tramite MRTR fornisce un input,
non un'autorizzazione. Il server deve autorizzare lo store selezionato prima di accedere
al repository o al provider.

## Cosa hai imparato

Gli strumenti validi espongono operazioni aziendali, non autorità grezza.
[Precedente: implementazione del server](../05-MCP-Server/README.md) |
[Successivo: ricerca semantica](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->