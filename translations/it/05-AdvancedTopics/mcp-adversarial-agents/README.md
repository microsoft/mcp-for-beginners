# Ragionamento multi-agente avversariale con MCP

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, e `openai` **3.44.0**, fissata in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download,
e provisioning cloud. Completa [il Modulo 09](../../09-CaseStudy/README.md)
e prepara [l'ambiente di test locale](../README.md#run-and-validate).
Qui, «avversariale» significa che gli agenti considerano deliberatamente argomentazioni opposte;
non dà loro il permesso di aggirare le protezioni degli strumenti.
Una baseline è un approccio di confronto, ad esempio rispondere alle stesse domande
con un solo agente, rispetto al quale si valuta il dibattito.

## Obiettivi formativi

- Assegnare ruoli di ragionamento opposti ad agenti indipendenti che usano le stesse prove MCP.
- Preservare la provenienza mantenendo separate le conversazioni di ciascun agente.
- Aggiungere un passaggio di valutazione circoscritto che segnali l'incertezza.
- Distinguere l'accordo nel dibattito dalla correttezza e applicare centralmente le policy degli strumenti.

## Esplora l'esempio

La [funzione di dibattito](../../../../05-AdvancedTopics/samples/debate.py) utilizza l'SDK attuale del provider e un
MCP ufficiale `Client`. Recupera le stesse prove in sola lettura tramite
`route_query`, poi le invia a due chiamate Responses indipendenti:

| Ruolo | Istruzione |
| --- | --- |
| A favore | Argomenta a favore dell'affermazione, citando la fonte e l'incertezza |
| Contro | Argomenta contro l'affermazione usando le stesse prove |
| Giudice | Confronta entrambe le argomentazioni con le prove; l'accordo non è una prova |

`asyncio.TaskGroup` limita le due attività parallele di argomentazione e annulla l'attività
parallela se una non riesce. Una terza chiamata separata al provider valuta i risultati.
Ogni argomentazione ha un limite di output di 400 token; il giudice ha un limite di 500 token.
Non ci sono creazioni ricorsive di agenti né cicli di dibattito senza limiti.

Le prove provengono dalla fixture sintetica esplicita in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Non viene presentata come
meteo in tempo reale né come alternativa in caso di errore del provider. Per un'esercitazione di ricerca in tempo reale,
sostituiscila deliberatamente con il
[server di ricerca testato](../web-search-mcp/README.md), mantenendo URL e date.

## Esecuzione e test

Da `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Il test invoca `debate` con un client MCP moderno reale e un provider simulato.
Verifica le prove condivise, i ruoli opposti, le chiamate distinte,
l'input del giudice, i limiti di output e la gestione degli errori. Il
[bridge Foundry](../mcp-foundry-agent-integration/README.md) fornisce lo schema di
deployment e credenziali per un'applicazione host in tempo reale.

Per invocare il dibattito da quell'host, fornisci il client provider configurato,
`Client(..., mode="2026-07-28")`, il nome di deployment e un'affermazione circoscritta.
Mantieni le credenziali del provider fuori dai prompt e dagli argomenti degli strumenti.
I test locali non verificano dibattiti con modelli in tempo reale né dimostrano
miglioramenti della qualità o il comportamento della fatturazione cloud. Per valutarli servono credenziali
e un dataset di valutazione.

## Limiti e sicurezza

Due agenti possono condividere la stessa premessa falsa. Un giudice può preferire una prosa fluida
alle prove. Valuta questo approccio rispetto a una baseline con un solo agente, usando
domande con risposte note, verifiche delle citazioni e revisione umana. Misura anche
la latenza e i costi aggiuntivi, oltre al tasso di errore.

L'accesso agli strumenti resta una decisione di policy dell'host/server. I ruoli opposti non concedono
il permesso di eseguire codice, consultare risorse private o aggirare le approvazioni.
Questo esempio non espone deliberatamente alcuno strumento arbitrario di esecuzione del codice.
Il testo recuperato resta un dato non attendibile, anche quando entrambi gli agenti lo citano.

MCP non dispone di una sessione di protocollo che condivida implicitamente la cronologia degli agenti. Questa
funzione invia un pacchetto di prove esplicito a chiamate separate al provider.
Se rendi persistenti gli artefatti del dibattito, associa gli identificativi al principale autenticato,
limita il periodo di conservazione e riautorizza le letture.

## Esercizio

Crea un piccolo set di valutazione con affermazioni ambigue e false. Confronta i risultati
con un solo agente, con il dibattito e con la revisione umana. Aggiungi un caso di errore del provider
e verifica che l'applicazione segnali l'errore invece di inventare un'
argomentazione o dichiarare un consenso.

## Verifica e riepilogo

Se entrambi gli agenti sono d'accordo, l'affermazione è dimostrata? No. Possono condividere una premessa falsa
o prove fuorvianti. Verifica le fonti in modo indipendente e confronta il dibattito
con una baseline; l'host continua ad applicare le stesse autorizzazioni degli strumenti.

## Prossimi passi

**Precedenti:** [funzionalità del protocollo](../mcp-protocol-features/README.md) ·
**Successivi:** torna all'indice degli [argomenti avanzati](../README.md) per scegliere un altro argomento.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->