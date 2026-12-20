# Contesto esplicito e handle generati dal server

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
L'esempio usa Python **3.13.17** e l' `mcp` SDK **2.3.0**.

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, escluse configurazione, download
e provisioning del cloud. Completa [Modulo 09](../../09-CaseStudy/README.md)
e prepara l' [ambiente di test locale](../README.md#run-and-validate).
Un handle è un identificatore opaco usato per fare riferimento a uno stato conservato dal server. OS significa
sistema operativo.

## Obiettivi di apprendimento

- Passare il contesto in modo esplicito tramite argomenti degli strumenti e URI delle risorse.
- Distinguere la selezione del contesto dal permesso di accedere ai dati.
- Creare, usare, far scadere e revocare un handle di contesto opaco.
- Progettare uno stato condiviso tra chiamate senza sessioni di protocollo.

## Perché sostituisce Roots

Spesso un'applicazione deve fare riferimento allo stesso documento in più chiamate. Questo
non richiede che un client dichiari le radici del file system né che un server ricordi
una connessione inizializzata. Scegli uno dei tre modelli attuali:

| Requisito | Modello |
| --- | --- |
| Contesto ridotto | Passare il nome di un documento consentito come argomento |
| Contenuto indirizzabile | Lettura `lesson://documents/weather` |
| Stato condiviso tra chiamate | Passare come argomento un handle opaco generato dal server |

Né un URI né un handle costituiscono una decisione di autorizzazione. Un percorso del file system fornito
non concede il permesso di leggere quel percorso.

## Eseguire l'esempio

Da `05-AdvancedTopics`, installa i [requisiti con versioni fissate](../../../../05-AdvancedTopics/requirements.txt)
in un ambiente virtuale, quindi esegui:

```powershell
python samples\advanced_client.py
```

Il [server](../../../../05-AdvancedTopics/samples/advanced_server.py) usa una piccola allowlist pubblica di documenti
invece di accettare percorsi arbitrari del file system. Il
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) apre `weather`, passa l'handle restituito
handle a `read_context`e lo chiude in un `finally` blocco. Usa
`Client(..., mode="2026-07-28")`; non c'è alcun handshake di inizializzazione.

Il `ContextStore` associa ogni handle all'identità dell'utente locale del sistema operativo, lo fa scadere
dopo 60 secondi e ricontrolla l'allowlist dei documenti a ogni lettura. La revoca
rimuove l'handle. Gli handle sconosciuti, scaduti, di un altro proprietario o revocati producono
lo stesso errore, così i chiamanti non possono distinguere l'handle di un altro utente.

Questo è un **esempio di contesto solo stdio**. Il suo legame con l'utente del sistema operativo è appropriato
per un subprocess avviato localmente, non per un server HTTP remoto condiviso. Una versione distribuita
deve ottenere l'identità dal middleware di autenticazione convalidato,
non da un argomento dello strumento, dai metadati del client o da un'intestazione di richiesta arbitraria.
Se più repliche ne hanno bisogno, archivia gli handle in un backend condiviso autorizzato.
Mantieni la scadenza e i controlli di autorizzazione per ogni operazione anche quando l'handle è
crittograficamente imprevedibile.

## Dimostrare che l'handle del chiamante A viene negato al chiamante B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` in
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) esegue due client in-process
contro un unico `ContextStore`con le identità `alice` e `bob`,
e negozia `2026-07-28`. Alice apre un contesto e riceve un handle. Bob
ripropone esattamente quell'handle e riceve lo stesso `Context unavailable` errore di
un handle contraffatto, quindi l'errore non rivela che l'handle esiste. Anche il
`close_context` fallisce, e Alice può ancora leggere in seguito. Rimuovi il controllo di
`entry.principal != principal` in `ContextStore.read` e questo test
fallisce. Un handle identifica uno stato; non autorizza mai il chiamante.

## MRTR non è una sessione

Quando uno strumento ha bisogno di ulteriori input non sensibili, restituisci un `InputRequiredResult`
e lascia che il client riprovi l'operazione originale con `inputResponses`.
La [lezione sul protocollo](../mcp-protocol-features/README.md) illustra questo flusso.
Se usi `requestState`, associa lo stato protetto da controlli d'integrità all'identità,
all'operazione e ai parametri, e imposta una scadenza breve; se l'operazione lo richiede, imponi lato server che lo stato possa essere usato una sola volta.
Questo esempio non necessita di `requestState` perché la scelta del
destinatario influisce solo su un riepilogo di sola lettura.

## Esercizio

Esegui i test del contesto, poi aggiungi un terzo documento all'allowlist del server.
Verifica che un nome sconosciuto, una stringa di directory traversal, un proprietario errato, un handle scaduto
e un handle chiuso producano un errore. Spiega da dove proverrebbe l'identità in
una distribuzione remota.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Storia: come funzionavano Roots

> [!NOTE]
> Prima di `2026-07-28`, un server poteva inviare una richiesta non sollecitata `roots/list` per scoprire quali directory il client esponeva. Roots è deprecato nella versione
> e diventa idoneo alla rimozione il 2027-07-28 o in una data successiva; quella
> `2026-07-28` data non è una promessa di rimozione. Un server che ha ancora bisogno di roots per
> compatibilità li richiede all'interno del risultato di un
> MRTR, non come richiesta avviata dal `input_required` server. Roots non è mai stato un confine di controllo degli accessi: il
> client non lo applica, quindi il server deve comunque autorizzare ogni percorso.
> Insegna invece gli argomenti espliciti, gli URI delle risorse e gli handle generati dal server,
> come fa questa lezione.
> Verifica e riepilogo

## Il possesso di un handle dimostra che il chiamante può leggere un documento? No. Il

server deve verificare il chiamante e la scadenza a ogni lettura. Questo esempio locale associa
gli handle all'utente del sistema operativo; un servizio condiviso ha bisogno di un'identità autenticata
e di un archivio condiviso appropriato.
Riferimenti

## Funzionalità deprecate e alternative

- [Ciclo di vita senza stato](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Richieste con più round trip](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Quale sarà il prossimo passo](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Precedente

**contenuti multimodali:** [Successivo](../mcp-multi-modality/README.md) ·
**instradamento:** [instradamento](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->