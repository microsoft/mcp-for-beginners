# Confronto tra Skills, Server Cards ed Events

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards ed Events sono estensioni ufficiali di MCP. Tutte e tre sono
in **Beta**: "L'uso reale è incoraggiato. Le modifiche incompatibili sono documentate." Ognuna
può facilmente essere scambiata per qualcosa che non è, e nessuna autorizza
a fare alcunché. Questa pagina spiega cosa standardizza ciascuna, come funziona
il relativo flusso e cosa non dimostra.

Immagina un hotel. Una Skill è una procedura stampata che la reception ti
consegna, contrassegnata dal nome della reception che te l'ha data. Una Server Card è l'insegna all'esterno. Un Event è una telefonata della reception alla tua camera per avvisarti dell'arrivo di un pacco. Leggeresti la procedura prima di seguirla, confronteresti l'insegna con la persona alla
reception e decideresti comunque da solo se scendere a ritirare il pacco.
Leggeresti la procedura prima di seguirla, confronteresti l'insegna con la persona alla
reception e decideresti comunque da solo se scendere a ritirare il pacco.

Le estensioni sono disattivate per impostazione predefinita. Un server pubblicizza un'estensione in
`server/discover`, e un client la usa solo dopo averla attivata e averne visto
L'SDK Python fissato da questo laboratorio, `mcp==2.3.0`, non ha supporto integrato
per nessuna delle tre: una ricerca nel suo codice sorgente non trova `skills/list`,
`skills/get`, `events/list`, `events/poll`, né `server-card`. Per questo
l'unica parte eseguibile di questa pagina è l'esercitazione facoltativa sulle Server Card, che il laboratorio
implementa manualmente.

## A colpo d'occhio

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Estensione** | `io.modelcontextprotocol/skills` | MCP Server Card, tipo MIME `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stato** | Beta, destinazione non ancora indicata | Beta, destinazione non ancora indicata | Beta, destinazione non ancora indicata |
| **Etichetta Beta nella panoramica delle estensioni dal** | 2026-10-29 (giorno in cui anche la specifica è passata a `specification/beta/` quella fase) | 2026-10-29 | 2026-11-20 (la specifica è stata aggiunta in Beta il 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), definitivo. Aperto il 2026-04-23, unito il 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), definitivo. Aperto il 2026-01-21, unito il 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), definitivo. Aperto il 2026-10-05, unito il 2026-11-19. |
| **Cosa standardizza** | La distribuzione di Agent Skills tramite MCP: `skills/list`, `skills/get`, facoltativo `resources/directory/read`, e una voce della skill con frontmatter più un manifest degli hash dei file. I file vengono letti con `resources/read`. | Un documento JSON che descrive l'identità e i dettagli di connessione di un server prima della connessione, reperibile tramite un AI Catalog all'indirizzo `/.well-known/ai-catalog.json` | La sottoscrizione agli eventi di un sistema upstream con argomenti: `events/list`, poi polling (`events/poll`), push (`events/stream`), o consegna tramite webhook (`events/subscribe`) con un cursore riprendibile |
| **Chi lo fornisce** | Un server MCP connesso, tramite la connessione MCP | L'operatore del server, su un'origine HTTP. Un catalogo può rimandare a schede su altri domini. | Un server MCP connesso che funge da ponte verso un sistema upstream, come la posta o la gestione degli incidenti |
| **Quando lo leggi** | Dopo che `server/discover` pubblicizza l'estensione, quando l'host crea l'elenco delle skill o il modello o l'utente ne seleziona una | Prima di connettersi a un server HTTP remoto, ad esempio per configurare la connessione | Dopo che `server/discover` pubblicizza l'estensione, quando ti iscrivi e ogni volta che arriva un evento |
| **Cosa non dimostra** | Che la skill sia sicura o scritta da chi pensi. Gli hash dimostrano che il file corrisponde alla voce, non che l'uno o l'altra siano affidabili. Il nome di una skill non implica paternità né approvazione. | Che abbia valore autorevole. I client NON DEVONO trattare i contenuti della scheda come autorevoli per le decisioni di sicurezza o di controllo degli accessi. Il supporto alle estensioni può variare da un utente all'altro. Una scheda non elenca strumenti. | Che il payload sia vero o sicuro. I payload non sono attendibili, come i risultati degli strumenti. Ricevere un evento non autorizza mai l'agente ad agire. |
| **Non è la stessa cosa di** | Le skill di un fornitore, come le [skill negli agenti Microsoft Foundry (in anteprima)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), che crei e versioni all'interno di quel prodotto. Le skill del filesystem locale, che gli host NON DEVONO consentire a una skill fornita tramite MCP di imitare. Uno strumento, che viene eseguito sul server anziché fornire istruzioni al modello. | Un registro `server.json`, in cui un editore invia una pubblicazione al MCP Registry tramite uno spazio dei nomi autenticato. `server/discover`, che è in tempo reale e per connessione. Un catalogo per utente degli strumenti che hai il permesso di chiamare. | `notifications/tools/list_changed` e il resto della famiglia `list_changed` , che indicano soltanto che un elenco è cambiato e non contengono argomenti, payload o cursore. `notifications/resources/updated`. I Tasks, che tengono traccia di un'operazione avviata dal client stesso. |
| **Supporto nell' `mcp==2.3.0`** | Nessuno | Nessuno. Questo laboratorio recupera e convalida le schede con codice proprio. | Nessuno |
| **In questo laboratorio** | Confrontato qui, non eseguito | L' [esercitazione facoltativa Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Confrontato qui, non eseguito |

Per un confronto affiancato tra la voce del registro, la Server Card, `server/discover`e `tools/list`
consulta
[Quattro modi per conoscere un server](README.md#four-ways-to-learn-about-a-server).

## Individuazione delle Skills vincolata all'origine

L'identità di una skill è costituita dalla coppia formata dall'etichetta assegnata dall'host al server che l'ha fornita
e dall'URI della skill. Due server possono entrambi fornire
`skill://refunds/SKILL.md`, ma si tratta di due skill non correlate.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Il server dichiara `resources` e `io.modelcontextprotocol/skills` in
   `server/discover`. I client chiamano `skills/list` e `skills/get` solo dopo aver
   visto tale dichiarazione.
2. `skills/list` restituisce il frontmatter di ogni skill e un manifest completo
   dei suoi file, con hash SHA-256 e dimensioni. Se l'host dispone solo di un URI,
   `skills/get` restituisce quella singola voce. Un URI sconosciuto restituisce `-32602`.
3. Quando l'host legge un file elencato, DEVE verificarne la dimensione e l'hash e
   NON DEVE usare contenuti non corrispondenti. DEVE anche confrontare il
   `SKILL.md` frontmatter con la voce.
4. Gli host DEVONO contrassegnare i contenuti delle skill con il server di origine nel momento in cui
   entrano nel contesto del modello e DEVONO identificare i server tramite un'etichetta assegnata dall'host,
   non tramite `serverInfo.name`.
5. Se un host conserva un'approvazione, DEVE associarla a ogni `uri` e
   `digest` presente nella voce. Se l'insieme cambia, l'approvazione viene revocata e
   l'host DEVE chiedere di nuovo prima di caricare o eseguire.

L'individuazione non equivale a un'autorizzazione. Gli host DEVONO trattare i contenuti delle skill come input non attendibile
e NON DEVONO attribuire loro autorità maggiore rispetto al resto del contesto. L'esecuzione del codice lato host
e il campo `allowed-tools` richiedono un'approvazione esplicita per ogni skill. La
specifica consente agli host di subordinare il caricamento stesso all'approvazione; in questo laboratorio si consiglia di
farlo e di chiedere nuovamente ogni volta che il manifest cambia.

L' [esercitazione sulle Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
verifica ogni passaggio numerato rispetto alle istantanee registrate in
`SkillsElectiveTests` in
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
In questo laboratorio non c'è alcun server `skills/list` attivo.

## Recupero pubblico delle Server Card

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. I client che effettuano l'individuazione a livello di dominio DOVREBBERO provare
   `/.well-known/ai-catalog.json`.
2. Una voce Server Card contiene un `identifier`, un `type` di
   `application/mcp-server-card+json`, ed esattamente uno tra `url` e `data`.
3. Un client DOVREBBE inviare `Accept: application/mcp-server-card+json` quando
   riceve la scheda. Un server PUÒ ospitare la propria scheda all'indirizzo
   `<streamable-http-url>/server-card`.
4. In produzione, le schede ospitate DEVONO usare HTTPS. HTTP è previsto solo per lo sviluppo locale
   ; ecco perché l'esercitazione usa `127.0.0.1`.
5. I client DOVREBBERO verificare le dichiarazioni di una scheda rispetto alla connessione attiva e
   preferire i valori di runtime in caso di discordanza. I client NON DEVONO trattare i contenuti della scheda
   come autorevoli per le decisioni di sicurezza o di controllo degli accessi.

L'individuazione non equivale a un'autorizzazione. Una scheda è una descrizione pubblica e preventiva. Non
elenca gli strumenti, non è specifica per utente e il supporto alle estensioni viene
negoziato in `server/discover`.

## Consegna degli eventi upstream

Questa sequenza mostra la consegna tramite polling. Push e webhook consegnano la stessa
struttura dell'evento.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Un client NON DEVE inviare richieste `events/*` a un server che non ha
   pubblicizzato l'estensione.
2. `events/list` descrive ogni tipo di evento. Il client si iscrive indicando un nome
   e gli argomenti; un `null` cursore indica «inizia da adesso».
3. Ogni evento è `{eventId, name, timestamp, data, cursor}`. Il client
   memorizza il cursore e riprende da quel punto.
4. `truncated: true` indica che alcuni eventi potrebbero essere stati saltati. I client DOVREBBERO trattare
   il fenomeno come un'interruzione e memorizzare il nuovo cursore.
5. I payload DEVONO essere trattati con la stessa cautela dei risultati degli strumenti; inoltre,
   i client DOVREBBERO ripulirli o isolarli prima che raggiungano un modello.

L'individuazione non equivale a un'autorizzazione. Ricevere un evento non autorizza l'agente ad
agire. Le chiamate agli strumenti che ne conseguono seguono la normale autorizzazione MCP e, in un
host come quello di questo laboratorio, passano attraverso la stessa procedura di approvazione degli strumenti.

> [!NOTE]
> Questi tre flussi sono in Beta e facoltativi. Non ti servono per completare il
> laboratorio. Consulta la [panoramica delle estensioni](https://modelcontextprotocol.io/extensions/overview)
> per conoscere lo stato attuale prima di basarti su una di esse.

## Provenienza delle fonti

Fasi e date delle fasi:

- [Panoramica delle estensioni](https://modelcontextprotocol.io/extensions/overview),
  la fonte di ogni etichetta di fase e della descrizione Beta. La cronologia, in
  `modelcontextprotocol/modelcontextprotocol` indica le etichette:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills e Server
  Cards) e `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «Spostare la specifica Skills allo stato/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «Aggiungere la specifica dell'estensione Events in stato Beta», 2026-11-19.
- Le date delle pull request SEP provengono da GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  e [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Flussi e regole:

- Skills:
  [panoramica](https://modelcontextprotocol.io/extensions/skills/overview) e
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (negoziazione delle funzionalità L35-67, URI delle skill L196-205, integrità L476-512,
  considerazioni sulla sicurezza L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) e
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, voci del catalogo L33-43, flusso del client L102-126,
  coerenza L146-179, posizione di hosting L181-200, sicurezza del trasporto
  L287-290).
- Events:
  [panoramica](https://modelcontextprotocol.io/extensions/events/overview) e
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introduzione L11-17, fallback L78, cursore di polling L281, lacune L689,
  payload non attendibili L823-831, autorizzazione L837-843).
- Skill dei fornitori:
  [Usare le skill con gli agenti Microsoft Foundry (in anteprima)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  NON È VERIFICATO se questa funzionalità può utilizzare skill fornite tramite MCP.
- Supporto dell'SDK: una ricerca nel pacchetto `mcp==2.3.0` installato per i nomi dei metodi
  e gli identificatori delle estensioni indicati sopra non ha prodotto risultati.

Torna al [laboratorio](README.md) oppure a [Contributi della community](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->