# Lezioni dalle prime adozioni

[![Video introduttivo sulle lezioni apprese dai primi utenti di MCP](../../../translated_images/it/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Usa il sorgente versionato qui sotto quando nel video compaiono sintassi SDK meno recenti.

MCP standardizza l'accesso a strumenti, risorse e prompt. Non seleziona un
modello, non impone la conformità agli standard di settore e non rende sicure di per sé le azioni di uno strumento.
Questo modulo distingue gli **scenari didattici** dai **progetti esterni documentati
e poi trasforma gli scenari in un'applicazione locale eseguibile.**, Questa lezione è rivolta a

specifica MCP 2026-07-28 [Livello](https://modelcontextprotocol.io/specification/2026-07-28).

**Intermedio, con indicazioni adatte ai principianti.:** Durata **20–40 minuti:** per la lezione principale e l'esercitazione locale, esclusi configurazione e download. I
progetti facoltativi richiedono più tempo.
Prima di iniziare

## Continua dal

Modulo 06: Community e contributi [Rivedi i concetti e assicurati di sapere come interagiscono host, client, server, strumento, risorsa e](../06-CommunityContributions/README.md).
prompt.
Se questi concetti non ti sono familiari, ripassa i
Concetti fondamentali [Per l'esercitazione locale servono Python e un terminale; le](../01-CoreConcepts/README.md).
istruzioni di configurazione
[elencano le versioni. Non servono un account cloud](samples/python/README.md) né dati reali dei clienti.
In questa lezione, una

fixture **è un dato di test fisso, il** routing dei modelli **indica** la scelta del provider del modello che gestisce una richiesta, mentre
l'autorizzazione **consiste nel** verificare se un'identità è autorizzata a eseguire un'azione.
Un
SDK **è un kit di sviluppo software, uno** schema **descrive la struttura dei** dati e un
trasporto **trasferisce messaggi tra client e server.** JSON-RPC
**è il formato dei messaggi usato da MCP per richieste, risposte e** notifiche; i
metadati **sono informazioni aggiuntive associate a un messaggio.** Una
cache **memorizza temporaneamente i risultati per riutilizzarli; un** tenant **è un'** organizzazione o un altro cliente isolato.
Segui questo percorso: esegui il client locale, leggi i tre scenari, verifica la tua comprensione e poi scegli se approfondire la

guida ai server Microsoft
. La guida è un
[percorso facoltativo](microsoft-mcp-servers.md)prima di proseguire con il
Modulo 10: Creare flussi di lavoro MCP [Obiettivi di apprendimento](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Al termine di questo modulo, saprai:

Analizzare i requisiti d'integrazione per assistenza clienti, sanità e finanza.

- Creare ed eseguire un'applicazione MCP con strumenti, risorse e prompt.
- Distinguere le funzionalità del protocollo dalle policy di host, provider e autorizzazione.
- Valutare un'implementazione esterna usando fonti e prove eseguibili.
- Progettare esperimenti per il routing, la gestione dei prompt e la generazione sottoposta a revisione.
- Eseguire l'applicazione didattica

## Inizia con l'

esempio Python [. Usa l'](samples/python/README.md)SDK ufficiale e solo dati sintetici. Non servono account, chiavi API, download di modelli,
`mcp==2.3.0` cartelle cliniche, database o risorse a pagamento.
Il

server [espone tre strumenti di sola lettura, una risorsa](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) e un prompt. Il
client [avvia quel server tramite](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) input e output standard
stdio (, ne individua le funzionalità e invoca ogni)funzionalità. Segui il README dell'esempio per eseguirlo una volta, poi tieni aperto l'output JSON mentre leggi gli scenari qui sotto. Se l'individuazione va in timeout, consulta la sezione di risoluzione dei problemi dell'esempio e usa i valori previsti elencati per seguire i concetti mentre analizzi l'errore.
Un unico linguaggio eseguibile rende confrontabili le lezioni di dominio. Per altri linguaggi,
studia le implementazioni funzionanti negli esempi versionati
C
e

Java. Si tratta di artefatti distinti del Modulo 04, non di implementazioni C o
Java degli scenari del
[Modulo 07.# Novità del protocollo](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
Il [changelog 2026-07-28](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
descrive le modifiche rilevanti per questi esempi. L'SDK gestisce i messaggi del protocollo, così il codice dell'applicazione può concentrarsi su strumenti e dati.#/Le richieste moderne sono autonome e non richiedono un
handshake né una sessione a livello di protocollo.

### annuncia le versioni e le funzionalità supportate.

Ogni richiesta include la versione del protocollo e le funzionalità del client in [I risultati includono](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
per identificarne il tipo. Per i risultati memorizzabili nella cache,
indica il tempo di validità in millisecondi e

- specifica
  `initialize`/`notifications/initialized` se una risposta è destinata a essere pubblica o privata.
- `server/discover` Le risorse mancanti usano JSON-RPC
- ; le revisioni non supportate usano `_meta`.
  Le richieste HTTP Streamable richiedono `resultType` e, ove applicabile,
  `ttlMs` Questo esempio usa stdio e `cacheScope` non verifica le intestazioni HTTP né l'autorizzazione remota.
  Le nuove applicazioni non dovrebbero adottare Roots, Sampling o Logging, ormai deprecati.
- Mantieni le chiamate ai provider di modelli nell'applicazione e la diagnostica stdio su stderr. `-32602`L'SDK gestisce le buste. Il solo uso di Python `-32022`.
- non costituisce `Mcp-Method` una prova dell'individuazione: quella modalità preimposta un risultato di individuazione locale. L'esempio invia esplicitamente una richiesta di individuazione al sottoprocesso e adotta la risposta convalidata. `Mcp-Name`.
  L'SDK può supportare anche client meno recenti; questo non è un esempio di rifiuto delle versioni legacy. **Tre scenari didattici**.
- Sono scenari
  inventati a fini formativi

e non resoconti relativi a clienti identificati o anonimi. `Client(mode="2026-07-28")` Non sono supportati da risultati misurati in termini di riduzione dei costi, miglioramento clinico,
rapidità di distribuzione o certificazione di conformità.
Scenario 1: Assistenza clienti aziendale
Problema

## Diversi team di assistenza desiderano risposte coerenti mentre sperimentano provider di modelli differenti. Le conoscenze condivise non dovrebbero dipendere dai dati di addestramento di un modello né autorizzarlo ad aggiornare gli account dei clienti.

Progettazione dell'applicazione **Rendi accessibili gli articoli di assistenza approvati tramite uno strumento di sola lettura,**, rendi visibili le loro revisioni ed esponi un prompt riutilizzabile per la revisione. L'host sceglie il modello e presenta la risposta proposta a un revisore. Se in seguito si aggiunge uno strumento separato per la gestione dei ticket, questo richiede una propria policy di autorizzazione e conferma; un prompt che chiede l'approvazione non è un meccanismo di applicazione delle regole.
Prova
Nell'output del client, trova

### . Il client invoca

**con:** Il risultato contiene l'articolo
, la sua revisione, indicazioni fisse e
. Il

**topic mette in guardia dal chiedere password o token di accesso. I topic sconosciuti producono errori espliciti dello strumento.:** Il
prompt include l'articolo selezionato e la relativa revisione.
Recuperare un prompt non esegue un modello né invia una risposta a un cliente. La
risorsa descrive il set di dati fisso e i confini dei dati.
Lezione

**MCP standardizza l'interfaccia per accedere al contesto approvato. Il routing dei modelli,:** l'archiviazione delle credenziali, l'isolamento della cache, l'applicazione della revisione e le `support`autorizzazioni del sistema di ticket restano responsabilità dell'applicazione. Le annotazioni degli strumenti sono suggerimenti,
`lookup_support_article` non controlli di accesso. `topic="billing"`.
Esercizio di progettazione `KB-DEMO-001`Proponi una chiave di cache che includa tenant, revisione dell'articolo,
`requires_human_review=true`contesto di autorizzazione e configurazione del modello. Spiega come la revoca dell'accesso `account_access` invalida le risposte memorizzate nella cache. Non memorizzare testo dei clienti solo perché due
richieste sembrano simili.

Misura prima di dichiarare un miglioramento `review_support_response` Usa le stesse domande sintetiche e
la stessa rubrica di revisione per ciascun provider. Registra separatamente correttezza delle risposte, attribuzione delle fonti,
`training://scenarios` latenza, token e costi effettivi. L'esempio non effettua chiamate ai modelli, quindi non fornisce prove sui costi dei modelli o sulla qualità delle risposte.

**Scenario 2: Riferimenti sanitari e revisione umana:** Problema
Un team clinico vuole esercitarsi nella revisione di riepiloghi generati dall'IA
senza esporre dati dei pazienti né confondere il recupero di riferimenti con una diagnosi.
Progettazione dell'applicazione

**Inizia con un caso fittizio fisso e una provenienza esplicita.:** Una distribuzione reale richiederebbe verifica dell'identità, autorizzazione a livello di cartella clinica,
accesso limitato allo stretto necessario, regole di conservazione e registri di audit adeguatamente protetti. Un'organizzazione sanitaria deve valutare in modo indipendente i requisiti legali,
clinici e contrattuali applicabili; un'impostazione dell'SDK non può certificare la
conformità HIPAA.

**Prova:** Trova
nell'output del client. Il client invoca
con
e restituisce un

### flusso di lavoro fittizio e tre passaggi di revisione: confermare la fixture, confrontarla con una fonte approvata e richiedere una revisione clinica qualificata per l'interpretazione.

**Non accetta sintomi, anamnesi, identificativi dei pazienti né query arbitrarie.:** Gli altri ID di caso e gli argomenti obbligatori mancanti vengono rifiutati.
Lezione

**Definisci i confini dei dati prima di aggiungere un connettore a una cartella clinica elettronica:** (EHR).
Questo esempio recupera un riferimento didattico; non
formula diagnosi, consiglia trattamenti, si integra con un EHR né dimostra l'efficacia clinica.
Esercizio di progettazione
Traccia il confine di autorizzazione tra host,
server MCP e archivio EHR. Decidi dove verificare l'

**accesso del professionista che effettua la richiesta a:** ogni richiesta `healthcare` Descrivi eventi di audit utili senza inserire
`get_training_case` testo dei pazienti nei log diagnostici. `case_id="DEMO-001"` Misura prima di dichiarare un miglioramento
Con fixture sintetiche approvate dai clinici,
valuta la fedeltà alle fonti e le informazioni omesse. L'esempio non dimostra la
sicurezza clinica, l'efficacia nel mondo reale né la conformità legale: non sono stati svolti studi
clinici, distribuzioni reali o valutazioni di conformità.

**Scenario 3: Calcolo del rischio finanziario:** Problema
(Più reparti hanno bisogno di un calcolo riproducibile con input espliciti) e una formula tracciabile, anziché di valori generati da un modello senza revisione.
Progettazione dell'applicazione
Mantieni i calcoli deterministici nel codice dell'applicazione.

**Esponi input limitati e output strutturati tramite MCP. Definisci la versione della formula:** indipendentemente dal protocollo e conserva una provenienza sufficiente per la revisione.
Prova
Trova **nell'output del client. Il client invoca**. con questi argomenti stringa:
La formula dimostrativa moltiplica l'esposizione per la probabilità di default,

**moltiplicando il risultato per uno meno il tasso di recupero. La perdita attesa è pari a:** USD.
L'output include le stringhe di input,
e una limitazione che specifica che non si tratta di un modello di rischio calibrato
né di consulenza finanziaria.

### Gli importi sono stringhe decimali da zero a

**, con al massimo due:** cifre decimali. Le probabilità e i tassi di recupero vanno da zero a uno, con
al massimo quattro cifre decimali. Notazione scientifica, valori non finiti e

**valori fuori intervallo vengono rifiutati.:** L'aritmetica
evita le imprecisioni in virgola mobile binaria; l'importo finale viene arrotondato ai centesimi con la regola half-up.
Lezione

**Una formula riproducibile non dimostra la calibrazione del modello,:** l'equità, l'approvazione normativa o l'idoneità per prestiti o investimenti. `finance` Questi aspetti richiedono prove e governance indipendenti.
`estimate_demo_expected_loss` Esercizio di progettazione

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Aggiungi una seconda versione della formula usando fixture sintetiche.
Richiedi la selezione esplicita della versione e casi di regressione ai limiti di arrotondamento. `"12.00"` Spiega come un revisore potrebbe distinguere una modifica della formula da una modifica degli input.
Misura prima di dichiarare un miglioramento `formula_version="demo-el-v1"`,
`synthetic=true`Verifica i risultati noti, i casi limite
e il comportamento di rifiuto. I test verificano l'aritmetica e il comportamento del trasporto,

non l'accuratezza predittiva del rischio, il rilevamento delle frodi o la conformità normativa. `999999999.99`Impara dai progetti esterni documentati
Leggi la
guida ai server MCP di Microsoft
per consultare le fonti, `Decimal` i limiti di configurazione e lo stato di compatibilità di ciascun server. Un repository pubblico
o una pagina web accessibile non dimostrano la

**compatibilità a livello di protocollo.:** Automazione del browser con Playwright MCP
La
fonte Playwright MCP

**descrive strumenti per browser che usano snapshot strutturati dell'accessibilità.:** Uno snapshot dell'accessibilità rappresenta gli elementi accessibili della pagina e
le loro relazioni sotto forma di dati strutturati.
Usa l'implementazione dell'autore invece di ricostruirla con un'

**API:** inventata.
Per un esperimento didattico, usa un profilo browser isolato e una pagina locale usa e getta. Richiedi prima la navigazione e l'ispezione, poi confronta ogni test generato con asserzioni esplicite. Considera i contenuti delle pagine come input non attendibili.
L'accesso al browser può esporre credenziali ed eseguire scritture; MCP di per sé non applica una sandbox al browser né rende verificabile ogni interazione.

## Prima di affidarti a Playwright MCP, verifica le revisioni del protocollo e il comportamento del browser supportati dalla versione in uso; misura separatamente gli effetti sulla produttività.

Azure MCP e hosting sono questioni diverse [Il](microsoft-mcp-servers.md) README di Azure MCP
descrive strumenti per i servizi Azure e opzioni separate di hosting remoto.
Azure MCP Server non è sinonimo di hosting gestito per applicazioni MCP arbitrarie. Se scegli di distribuire, usa i modelli di distribuzione documentati; `2026-07-28` in questa lezione non c'è alcuna

### risorsa personalizzata eseguibile.

Per un esperimento, individua un'operazione di sola lettura e il ruolo con i privilegi minimi richiesto prima di collegare un account. Non abilitare operazioni di scrittura [solo per esplorare il catalogo.](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
Verifica l'accesso ai servizi Azure, la distribuzione, la configurazione dell'identità, i confini delle autorizzazioni cloud
e le revisioni del protocollo nel tuo ambiente.
NLWeb e Foundry
Il
README di NLWeb `createServer` descrive interfacce web conversazionali che usano contenuti web strutturati e una

funzionalità
che interagisce con MCP. Presenta implementazioni proof of concept,
non una garanzia valida per ogni distribuzione.
Il
vecchio repository sperimentale di Foundry

ora indirizza gli utenti a un'anteprima del server MCP remoto di Foundry. Non seguire le
vecchie istruzioni di avvio sperimentali come se descrivessero il servizio attuale.
Verifica il supporto del protocollo e la prontezza per la produzione per una distribuzione specifica;

### non presumere che uno dei due progetti abbia risultati misurati sui clienti.

Progetti pratici [Sono esercizi di estensione, non esempi aggiuntivi già completati o testati.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
Inizia localmente con fixture sintetiche e provider simulati.
Progetto 1: Creare un routing multi-provider
Progetto
1: Creare un routing multi-provider `mcp.microsoft.com/v1` Aggiungi routing

per provider
usando configurazione esplicita e dati sintetici.
Documenta i

criteri di selezione
e confronta i risultati di test riproducibili.

### Non inviare dati dei clienti a provider esterni.

Definisci [metriche e casi di test](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
per confrontare qualità, latenza e costi.
Registra le `ask` impostazioni
dei provider e le versioni dei modelli.

Progetto [2: Gestire prompt e risorse](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
Crea prompt
riutilizzabili

per attività distinte.
Espone risorse versionate

## e aggiungi

metadati
per indicarne provenienza e data di aggiornamento.

### Verifica la gestione degli errori.

**Obiettivo:** Mantenere un'unica interfaccia MCP confrontando tre adattatori per modelli.

Implementa una politica di instradamento lato host con ID espliciti per provider e modelli.
Inizia con tre stub locali deterministici, poi verifica provider non disponibili,
timeout e formati di risposta diversi. Mantieni le credenziali dei provider al di fuori
dei prompt e del controllo del codice sorgente. Aggiungi una cache con consapevolezza del tenant solo dopo averne specificato le
regole di invalidazione. Riporta le decisioni di instradamento, la latenza e gli errori senza
registrare i corpi delle richieste contenenti dati sensibili.

**Prove di accettazione:** Esegui lo stesso insieme di fixture con ogni adattatore; mostra
quale provider ha gestito ciascuna richiesta, verifica la propagazione dei timeout e dimostra
che una voce della cache non può essere condivisa tra tenant o oltre i limiti di autorizzazione. Una dashboard
è utile solo se riflette queste misurazioni, anziché risparmi inventati.

### Progetto 2: Gestire versioni approvate dei prompt

**Obiettivo:** Versiona, rivedi e recupera i prompt tramite un'API coerente.

Estendi lo scenario di supporto con un archivio di prompt versionato. Separa le versioni in bozza da quelle
approvate, applica l'approvazione nel codice dell'applicazione e autorizza separatamente le operazioni di lettura
e modifica. Includi la versione del prompt nei record di valutazione.
Con MCP moderno, non fare dipendere il catalogo degli strumenti dalle richieste precedenti
di una connessione; applica il controllo degli accessi ai dati protetti al momento dell'esecuzione.

**Prove di accettazione:** Dimostra che una modifica non autorizzata viene rifiutata, che una versione non approvata
non può essere fornita come approvata e che una valutazione può essere riprodotta
con una versione specificata. Usa solo un archivio di test locale.

### Progetto 3: Generare contenuti con revisione

**Obiettivo:** Crea un flusso di generazione con revisione, feedback e provenienza.

Usa lo strumento e il prompt di supporto per preparare il contesto per uno stub di modello locale.
Mantieni i contenuti recuperati separati dalle istruzioni attendibili. Memorizza la revisione
della fonte, la configurazione del modello e la decisione del revisore insieme a ogni bozza.
Rendi la pubblicazione un'operazione separata ed esplicitamente autorizzata; non aggiungere scritture reali
di email, ticket o post sui social media per questo esercizio.

**Prove di accettazione:** Dimostra la generazione di bozze e i flussi di revisione con esito
negativo e positivo, nonché un input contenente istruzioni fuorvianti incorporate.
Misura la corrispondenza fattuale con gli articoli fissi, non solo la fluidità del testo generato.

## Direzioni future e ricerca

Considerale domande da approfondire, non garanzie del protocollo già implementate:

- Come dovrebbero interagire l'autorizzazione e l'aggiornamento della cache tra organizzazioni?
- Quali flussi di lavoro multimodali traggono vantaggio dalle risorse MCP anziché dall'input degli strumenti?
- Come può un host confrontare le modifiche a schemi, autorizzazioni e versioni prima di abilitare
  un server aggiornato?
- Quali prove dovrebbe richiedere un registro oltre alla descrizione dell'editore?
- Come dovrebbe bilanciare una distribuzione edge i limiti delle risorse con la latenza delle risposte?

Confronta le proposte con la
[specifica attuale](https://modelcontextprotocol.io/specification/2026-07-28/)
e le [estensioni](https://modelcontextprotocol.io/extensions/overview).
Non descrivere un'estensione di conformità proposta o un processo di certificazione come una
funzionalità già esistente.

## Verifica la tua comprensione

1. Nell'output del client, quale campo mostra che il caso sanitario è
   sintetico? Perché questo risultato non dimostra l'efficacia clinica?
2. Verifica che `finance.expected_loss_usd` sia `"12.00"`. Calcola
   1,000 × 0.02 × (1 − 0.40) e confrontalo con il risultato.
3. Se un prompt richiede l'approvazione umana, cos'altro deve fare l'applicazione
   prima di pubblicare una risposta?

**Verifica:** Il campo dell'oggetto sanitario `synthetic` è `true`; una fixture fittizia
Il calcolo dà 12 USD. L'applicazione
deve applicare autonomamente la revisione e l'autorizzazione: il solo testo del prompt non
impedisce una scrittura.

## Ulteriori esercizi

1. Sostituisci la politica applicativa di uno scenario mantenendone invariata l'interfaccia MCP.
   Individua quali test dovrebbero cambiare e quali dovrebbero restare invariati.
2. Scrivi una specifica tecnica per un progetto pratico, includendo i limiti
   dei dati, il comportamento in caso di errore e criteri di accettazione eseguibili.
3. Scegli un server esterno dalla guida complementare. Registra la versione esatta,
   la versione dell'host, il trasporto, la risposta di individuazione e il risultato di uno strumento di sola lettura.
   Registra ogni passaggio che non riesci a eseguire e spiega perché.
4. Proponi un esperimento in un altro settore. Distingui gli obiettivi illustrativi dai
   risultati misurati e indica quali elementi confuterebbero la tua ipotesi.

## Risorse aggiuntive

- [SDK Python ufficiale v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Ciclo di vita del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorizzazione del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Directory dei progetti MCP di Microsoft](https://github.com/microsoft/mcp)

## Riepilogo e prossimi passi

L'esempio usa MCP per esporre riferimenti sintetici e operazioni aritmetiche
deterministiche. L'applicazione rimane responsabile delle autorizzazioni, della revisione e di qualsiasi chiamata
ai modelli. Le descrizioni delle fonti di server esterni non dimostrano la compatibilità
né la sicurezza.

Facoltativamente, esplora la [guida ai server Microsoft](microsoft-mcp-servers.md), oppure
prosegui il percorso guidato con [Modulo 10: Creare flussi di lavoro MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->