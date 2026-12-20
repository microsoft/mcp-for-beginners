# Instradare le richieste degli strumenti MCP

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** e `mcp` **2.3.0** indicati nel file del modulo
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stadio 5 · Avanzato · Tempo stimato: 60–120 minuti**, esclusi configurazione, download,
e provisioning cloud. Completa [Modulo 09](../../09-CaseStudy/README.md)
e prepara l' [ambiente di test locale](../README.md#run-and-validate).
Il routing sceglie la destinazione che gestisce una richiesta.
La backpressure rallenta o rifiuta il nuovo lavoro quando un servizio raggiunge la propria capacità.
Un'operazione idempotente può essere ripetuta senza causare effetti aggiuntivi.

## Obiettivi di apprendimento

- Implementare il routing basato sui contenuti verso servizi noti.
- Distinguere il routing applicativo dal routing per metodo HTTP/per nome.
- Pianificare il bilanciamento del carico con scadenze, controlli di integrità e backpressure.
- Applicare l'autorizzazione prima di selezionare un backend.

## Esegui l'esempio

Il [server avanzato](../../../../05-AdvancedTopics/samples/advanced_server.py) espone lo
`route_query` strumento tramite l'SDK MCP ufficiale. Il suo enum degli argomenti seleziona
uno dei due backend noti, `weather` oppure `security`, e restituisce sia testo sia
un identificatore di origine. Le destinazioni non supportate causano errori di convalida dello schema.

Da `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Il client stampa il rilevamento del protocollo e i documenti fixture; non
invoca `route_query`. Il test invoca lo strumento con `security` e verifica che
il risultato `source` sia `security`; verifica anche che un URL arbitrario venga
rifiutato. Controlla il riepilogo di pytest con i test superati e/non superati. Se `mcp` non può essere importato,
attiva l'ambiente nel [setup del modulo](../README.md#run-and-validate).

Il [bridge Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
mostra un modello che seleziona questo strumento, con un elenco esplicito di elementi consentiti e un'approvazione
prima che l'host esegua la chiamata. Il modello non può fornire un URL di destinazione arbitrario
né modificare quali strumenti sono consentiti.

## Livelli di routing

| Livello | Responsabilità |
| --- | --- |
| Trasporto HTTP MCP | Corrispondenza `Mcp-Method`/`Mcp-Name` con l'operazione |
| Policy applicativa | Verificare identità, autorizzazioni, input e destinazioni |
| Router basato sui contenuti | Selezionare un backend idoneo per l'argomento richiesto |
| Bilanciatore del carico | Scegliere una replica integra all'interno del backend autorizzato |
| Client del provider | Limitare le richieste; usare credenziali specifiche del servizio |

Gli header di routing non sono attestazioni di identità. Non usare header generati dal modello
per aggirare la policy. Un argomento o il nome di un documento seleziona il contesto, non i privilegi.

## Scalare la decisione in sicurezza

Usa regole di routing esplicite prima di introdurre un classificatore basato su un modello.
Misura gli errori, la latenza e i costi del classificatore rispetto a query etichettate. Se un
classificatore non riesce a scegliere con sicurezza, restituisci una richiesta esplicitamente non supportata
oppure chiedi chiarimenti tramite una
[richiesta con più round trip (MRTR)](../mcp-protocol-features/README.md). In una
MRTR, il server richiede input e il client riprova con la risposta.
Non inviare silenziosamente dati sensibili a un provider diverso.

All'interno di un backend autorizzato, usa profondità della coda, latenza e stato di salute misurati
per il bilanciamento. Limita concorrenza e tentativi; un'invocazione dello strumento con effetti esterni
richiede idempotenza prima del failover. I circuit breaker devono segnalare
il servizio non disponibile, non restituire risultati inventati.

MCP non fornisce più una sessione di protocollo per l'affinità. Inserisci lo stato necessario tra chiamate
in un backend condiviso autorizzato e passa un
[handle creato dal server](../mcp-root-contexts/README.md). L'individuazione e i cataloghi degli strumenti
non devono variare in base alla connessione.

## Esercitazione

Aggiungi un terzo argomento nell'elenco consentito, quindi verifica il relativo routing e il rifiuto di un
URL arbitrario. Progetta un backend con due repliche e specificane la scadenza,
il limite di concorrenza, la policy di integrità e le regole di retry. L'esempio locale non
misura il carico né testa il failover distribuito; verifica questi aspetti nel tuo
deployment prima di farvi affidamento.

## Verifica e riepilogo

Un modello può selezionare un URL di backend arbitrario in questo esempio? No. Lo strumento
accetta solo i `weather` e `security` come argomenti.
Il routing sceglie una destinazione dopo i controlli della policy; la scelta del routing in sé non è un'autorizzazione.

## Prossimi passi

**Precedente:** [contesto esplicito](../mcp-root-contexts/README.md) ·
**Successivo:** [chiamare direttamente un modello](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->