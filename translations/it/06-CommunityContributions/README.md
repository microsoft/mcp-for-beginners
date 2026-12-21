# Community e contributi

Questa lezione fa riferimento a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Tempo stimato:** 20–40 minuti, esclusa la configurazione.
L'opzionale [esercitazione pratica sul CSV](samples/python/README.md) richiede circa
45–90 minuti, esclusa la configurazione.

**Prima di iniziare:** Completa gli [argomenti avanzati del modulo 05](../05-AdvancedTopics/README.md),
oppure ripassa le lezioni secondo necessità. Dovresti sapere come un client MCP chiama uno strumento di un
server e saper leggere funzioni Python e JSON. Per l'esercitazione
opzionale, ti servono anche un terminale e Python; il README di esempio
fornisce le istruzioni di configurazione.

[![Come contribuire a MCP: strumenti, documentazione, codice e altro](../../../translated_images/it/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Seleziona l'immagine per guardare la lezione. Se nel video trovi sintassi o procedure di contribuzione di SDK meno recenti, usa
la fonte versionata riportata qui sotto.

## Panoramica

Contribuisci al Model Context Protocol (MCP) tramite documentazione, segnalazioni di
problemi, correzioni di kit di sviluppo software ((SDK)) e server gestiti in modo indipendente. Questa lezione affianca le indicazioni per la comunità a uno strumento eseguibile per
i valori
separati da virgole ((CSV)), un formato di testo per dati tabulari.

Un SDK è una libreria che ti aiuta a implementare il protocollo. L'esempio usa l'SDK
Python `mcp==2.3.0` e CPython `3.13.17`. La versione del pacchetto e la
revisione del protocollo sono identificatori distinti.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- Trovare la comunità e il canale di contribuzione MCP più adatti.
- Distinguere le modifiche alle specifiche dai contributi a SDK e server.
- Eseguire ed esplorare uno strumento MCP personalizzato.
- Preparare un contributo circoscritto con prove riproducibili.
- Spiegare come condividere un server senza inventare un'API di pacchetto a livello di protocollo.

## L'ecosistema della comunità MCP

I manutentori del protocollo e degli SDK, gli autori di server, i fornitori di integrazioni
e gli utenti contribuiscono in repository diversi. Inizia dalla guida
alla contribuzione del progetto, senza presumere che un unico processo valga ovunque.
Una **segnalazione** descrive un problema o una proposta; una **richiesta di modifica ((PR))** propone
una modifica specifica che altri possono esaminare. Un server espone operazioni chiamate
**strumenti**, e un client richiede tali operazioni per conto dell'host.

### Canali e risorse ufficiali

- [Organizzazione MCP su GitHub](https://github.com/modelcontextprotocol)
- [Documentazione MCP](https://modelcontextprotocol.io/)
- [Specifiche MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canali di comunicazione MCP](https://modelcontextprotocol.io/community/communication)
- [Gruppi di lavoro e di interesse](https://modelcontextprotocol.io/community/working-interest-groups)
- [Server di riferimento](https://github.com/modelcontextprotocol/servers)
- [Panoramica degli SDK ufficiali](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Risorse della comunità

Elenchi gestiti dalla comunità, come
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) e
[PulseMCP](https://www.pulsemcp.com/) aiutano a scoprire i progetti. Non sono
prove che un server sia sicuro, mantenuto o compatibile con il tuo host.
Esamina il codice sorgente, la cronologia delle versioni, le autorizzazioni richieste e le prove dei test.
Usa la pagina ufficiale delle comunicazioni per trovare i canali di discussione attuali
anziché affidarti a un invito o a un tag non verificato.

## Contribuire a MCP

### Scegli il contributo giusto

Uno **schema** descrive la struttura dei dati. Un **test di regressione** rileva un
problema già osservato se si ripresenta.

| Contributo | Prove da includere |
| --- | --- |
| Specifiche o schema | Problema, revisione, discussione del gruppo, prototipo |
| Correzione di bug dell'SDK | Versione esatta, riproduzione, test di regressione non superato |
| Documentazione | Correzione basata sulle fonti, link, esempi eseguibili |
| Nuovo strumento o server | Versioni, schemi, limiti, test, installazione |
| Supporto alla comunità | Dettagli per riprodurre il problema senza dati privati |

Per le modifiche al protocollo, usa la guida alla contribuzione delle specifiche; per i bug degli SDK, il sistema di segnalazione
del SDK interessato; per le correzioni alla documentazione, segui la guida del repository
della documentazione. I nuovi server possono risiedere nei propri repository.

Anche la documentazione, la gestione delle segnalazioni, i test, il mentoring e i miglioramenti dell'accessibilità
sono contributi preziosi. Rispetta il codice di condotta, la licenza, i requisiti di contribuzione
e le norme sulla dichiarazione dell'uso dell'IA di ciascun repository.

### Procedura di contribuzione alle specifiche

La [guida ufficiale alla contribuzione](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
richiede prove concrete di implementazione e indirizza le proposte tramite la procedura
[Specification Enhancement Proposal ((SEP)) (proposta di miglioramento delle specifiche)](https://modelcontextprotocol.io/community/sep-guidelines).
Discuti una proposta con il gruppo di lavoro pertinente prima di redigerla e
ottieni uno sponsor prima di contrassegnare come pronta per la revisione una PR SEP.

Alla data della verifica, solo i membri dell'organizzazione `modelcontextprotocol` GitHub
possono aprire richieste di modifica al repository delle specifiche.
I non membri dovrebbero usare i modelli di segnalazione o i gruppi di lavoro per sottoporre una modifica
alla valutazione. Questa restrizione non si applica in generale agli SDK o ai repository di server indipendenti;
consulta le rispettive guide.

### Configura il repository di destinazione

Per lavorare sulle specifiche, segui le
[istruzioni di configurazione](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
attuali. Usa la `.nvmrc` (versione di Node) e le versioni delle dipendenze (indicate nel lockfile), non i requisiti di esecuzione di un SDK non correlato. I nomi degli script qui sotto sono stati verificati rispetto a
a
[`package.json` alla data di `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Attività | Script upstream |
| --- | --- |
| Convalida il sorgente dello schema TypeScript | `npm run check:schema:ts` |
| Rigenera gli artefatti dello schema | `npm run generate:schema` |
| Controlla la documentazione | `npm run check:docs` |
| Formatta il codice sorgente e la documentazione | `npm run format` |
| Visualizza un'anteprima della documentazione | `npm run serve:docs` |

L'esercitazione CSV locale non esegue questi comandi upstream. Alcuni richiedono una
shell compatibile con POSIX, come Bash; consulta la guida upstream per il tuo
ambiente. Non modificare manualmente gli artefatti dello schema generati.

## Esercitazione di contribuzione: un server CSV locale

Uno strumento MCP è un'operazione esposta da un server, non una sottoclasse di una
«libreria standard» definita dal protocollo. Questo esempio creato per il corso usa
l'SDK ufficiale Python e le sue API `MCPServer` e `@mcp.tool()` .

Apri l' [esempio eseguibile e le istruzioni di configurazione](samples/python/README.md).
L'esercitazione è facoltativa: puoi leggere le indicazioni per contribuire e passare
al modulo 07 senza installare nulla. Comunica tramite input e output standard
(standard input e output, (stdio)), un canale locale tra processi.
I sorgenti completi sono:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): riepiloga CSV, filtra le righe in base a una
  sottostringa letterale oppure converte le righe in record compatibili con JSON.
- [Client](../../../06-CommunityContributions/samples/python/client.py): avvia il server tramite stdio, invia richieste di
  individuazione, elenca il suo strumento e prova ogni operazione.
- [Test](../../../06-CommunityContributions/samples/python/test_csv_server.py): verifica il comportamento CSV, i limiti degli
  input, gli errori visibili e le richieste effettive del protocollo.

L'esercitazione accetta solo testo CSV. Non recupera URL, non legge file locali,
non carica modelli e non richiede pandas. L'input è limitato a 16.384 byte di UTF-8,
(una codifica di caratteri,)100 righe di dati e 32 colonne. Rifiuta intestazioni
duplicate o vuote e righe con larghezze incoerenti. I valori CSV restano
stringhe: la conversione non deduce tipi
numerici, non esegue formule e non modifica file.

### Contribuisci a correggere un bug

Supponiamo che un filtro CSV tratti erroneamente il valore di ricerca dell'utente come un'espressione
regolare. Un punto `.` corrisponderebbe allora a quasi tutte le righe invece che a un
punto letterale. Lo strumento di esempio
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) dimostra il comportamento previsto
con una vera chiamata allo strumento. È un'esercitazione del corso, non l'affermazione
che l'SDK ufficiale contenga quel bug.

Per contribuire a un progetto esistente:

1. Riproduci il comportamento segnalato con una versione esatta.
2. Aggiungi un test di regressione mirato che fallisca prima della correzione.
3. Apporta la modifica più circoscritta possibile ed esegui i controlli prescritti dal progetto.
4. Descrivi nella PR la causa, il comportamento atteso e i risultati osservati.

### Estendi lo strumento

Scegli un miglioramento, ad esempio la selezione di un sottoinsieme di colonne. Definisci il contratto
di/input/output, mantieni i limiti esistenti, rifiuta le colonne sconosciute
e aggiungi un test reale del client prima di modificare l'implementazione. Non restituire
un messaggio di successo per un'operazione non implementata.

Il server implementa già riepilogo, filtraggio e conversione. Un'operazione di trasformazione
non viene pubblicizzata di proposito: aggiungerla è un'attività di estensione,
non un percorso incompleto nascosto dietro una risposta di successo.

### Comprendi il comportamento attuale del protocollo

MCP `2026-07-28` trasporta versione, identità e funzionalità supportate in ogni richiesta;
non usa una negoziazione di inizializzazione né un ID di sessione MCP. Consulta
[la gestione delle versioni e la compatibilità](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Il client di esempio invia una richiesta `server/discover` per chiedere al server quali versioni del protocollo
e funzionalità supporta. Convalida la risposta e seleziona la revisione
di destinazione. Altrimenti, il client Python fissato a una versione specifica può usare un risultato di
individuazione creato localmente; la richiesta esplicita verifica quindi il server effettivo. In seguito
elenca lo strumento ed effettua vere chiamate tramite stdio.

L'SDK genera e convalida lo schema di input dello strumento (una descrizione degli
argomenti accettati) a partire dalla firma della funzione annotata. La convalida
dell'applicazione applica comunque i limiti di byte UTF-8 e di righe.
Un CSV non valido restituisce un risultato dello strumento con un errore, non dati inventati né una
risposta vuota presentata come riuscita. I test verificano anche il rifiuto di una revisione del protocollo non supportata.

## Creazione e condivisione di server MCP

### Usa un SDK ufficiale

La [panoramica degli SDK](https://modelcontextprotocol.io/docs/sdk) rimanda alle implementazioni
linguistiche e ai relativi livelli di supporto. Per un'altra lingua, parti dagli
esempi aggiornati e dai manifest dei pacchetti, anziché tradurre i nomi delle
classi Python inventando API.

L'esempio eseguibile di questo modulo è in Python. Per un'altra lingua, segui la
guida alla contribuzione del relativo SDK e verifica la versione scelta prima di pubblicarla.

### Condividi codice e istruzioni di installazione

Condividi un repository server con una licenza, dipendenze fissate a versioni specifiche, codice
sorgente eseguibile, test e un README. Documenta il trasporto, le revisioni del protocollo
supportate, gli schemi di input/e output, i casi di errore, le autorizzazioni e i limiti delle risorse.
Distingui un processo locale stdio da un servizio remoto.

Se distribuisci un pacchetto Python, segui la
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
e usa il relativo `pyproject.toml` flusso di lavoro attuale; verifica l'installazione dell'artefatto
compilato in un ambiente pulito. Non presumere che importare un pacchetto fittizio
`mcp_tools` o un pacchetto `mcp_server` implementi l'SDK MCP. La dipendenza
dell'SDK ufficiale usata qui è `mcp`.

Questa esercitazione non pubblica un pacchetto, non invia una voce al registro e non distribuisce
un servizio remoto. Per pubblicare servono un'identità di pacchetto, credenziali
e una revisione della versione. Non inserire mai credenziali nel codice sorgente o nei log.

### Usa il MCP Registry esistente

Il [MCP Registry ufficiale](https://modelcontextprotocol.io/registry/about)
fornisce già l'individuazione dei metadati dei server. Rimanda a pacchetti o server remoti;
non è un host di pacchetti né un registro di singole chiamate agli strumenti.
Al momento è documentato come anteprima, quindi consulta lo schema attuale e la
[guida alla pubblicazione](https://modelcontextprotocol.io/registry/quickstart)
prima di inviare metadati.

Per un progetto della comunità, valuta di migliorare la documentazione o creare una
directory di sola lettura basata sulla relativa API documentata. Non confondere una
demo CRUD in memoria con un registro di produzione. La pubblicazione e l'eliminazione richiedono verifica
dell'identità, autorizzazione, archiviazione persistente, misure contro gli abusi e un
responsabile operativo. Una voce nel registro non sostituisce la revisione del server.

### Laboratorio: individuare non significa fidarsi

[Individuare non significa fidarsi](discover-vs-trust/README.md) (45–60 minuti,
più un'attività facoltativa di 15 minuti) confronta una voce del Registry, una scheda del server
e `server/discover`, e un `tools/list`locale rispetto a uno schema fissato a una versione specifica e ai relativi metadati del pacchetto; fissi le definizioni degli strumenti affinché una descrizione `server.json`
modificata richieda una nuova approvazione e mantieni l'individuazione separata dalle
autorizzazioni. Il
confronto delle estensioni [classifica Skills, Server Cards ed Events in base alla fase del ciclo di vita pubblicata.](discover-vs-trust/extensions-comparison.md)
Non viene pubblicato nulla in un registro reale.
Nulla viene pubblicato in un registro reale.

## Buone pratiche di collaborazione e condivisione

Mantieni le richieste di modifica mirate e rispondi in modo costruttivo alle revisioni. Una buona
revisione verifica:

- **Chiarezza:** Un altro collaboratore riesce a installare e comprendere l'esempio?
- **Correttezza:** I test coprono il comportamento reale del protocollo e i casi di errore?
- **Compatibilità:** L'SDK, l'ambiente di esecuzione e la revisione del protocollo sono espliciti?
- **Autorizzazioni:** Sono chiari l'accesso ai dati, le chiamate esterne e gli effetti collaterali?
- **Completezza:** Sono documentate le dipendenze, le limitazioni e i comandi?

Segnala privatamente i problemi di sicurezza secondo la
procedura del progetto interessato. Non inserire dettagli non divulgati, token, dati CSV privati o log di riproduzione
sensibili in una segnalazione o PR pubblica.

## Punti chiave

- Scegli il repository giusto e segui la procedura di contribuzione aggiornata.
- Usa le API degli SDK ufficiali e identifica onestamente gli esempi didattici.
- Verifica le operazioni riuscite e gli errori tramite il trasporto effettivo.
- Condividi prove riproducibili, non affermazioni su esempi non eseguiti.
- Tieni distinta la distribuzione dei pacchetti, l'individuazione dei server e l'invocazione degli strumenti.

## Verifica la tua comprensione

1. Un server restituisce righe errate per un filtro letterale. Dove segnaleresti
   il problema e quali prove aiuterebbero un manutentore a riprodurlo?
2. Perché una voce nel registro non dimostra che sia sicuro eseguire un server?
3. Perché l'esempio richiede esplicitamente `server/discover`?

<details>
<summary>Risposte suggerite</summary>

1. Usa il sistema di gestione dei problemi di quel server e includi la sua versione, un
   input piccolo e non sensibile, il risultato previsto, quello effettivo e i passaggi per riprodurlo.
2. Una voce descrive un server, ma non ne convalida in modo indipendente il codice,
   le autorizzazioni, la manutenzione o la compatibilità.
3. La richiesta verifica le versioni e le funzionalità dichiarate dal server effettivo,
   invece di basarsi sul risultato di individuazione creato localmente dal client.

</details>

Per fare pratica, esegui l' [esercizio CSV facoltativo](samples/python/README.md), poi
prova il miglioramento in [Estendi lo strumento](#extend-the-tool). Se condividi una
modifica, segui le norme di contribuzione del progetto di destinazione.

## Risorse aggiuntive

- [SDK Python `v2.3.0` codice sorgente](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Guida alla contribuzione all'SDK Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Progetti della community MCP](https://github.com/topics/model-context-protocol)

## Prossimi passi

Precedente: [Argomenti avanzati](../05-AdvancedTopics/README.md) |
Esercizio facoltativo: [Esempio CSV locale](samples/python/README.md) |
Successivo: [Lezioni dai primi utilizzi](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->