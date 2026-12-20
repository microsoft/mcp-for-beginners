<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Rapporto sulla correzione del curriculum MCP

## Verdetto e ambito

**Stato aggiornato al 3 dicembre 2026, sulla base di `main` del
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Le PR di migrazione descritte di seguito
(#1277 fino a #1302) e le PR del percorso per principianti (#1318 fino a #1332) sono
integrate in `main`; al momento della verifica dello stato non erano aperte altre PR. Gli
esempi di prima parte sono rivolti a MCP `2026-07-28`, con prove di esecuzione offline native per gli
ambiti riportati di seguito. Questo **non costituisce un nulla osta di sicurezza né una certificazione di ogni
SDK, distribuzione, integrazione esterna o frammento di documentazione**.

L'audit originale iniziava da `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. La
revisione combinata della convalida del sorgente è
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Le prove per modulo riportate di seguito sono state
registrate sulle revisioni precedenti al merge e sono **storiche**; le attuali
prove ospitate sono disponibili in [CI, copertura degli aggiornamenti e
riproduzione](#ci-update-coverage-and-reproduction). Questo rapporto sostituisce le
affermazioni sullo stato della migrazione contenute nell' [audit storico](AUDIT_REPORT.md); non
riscrive i risultati originali di quell'audit.

I moduli **da 00 a 12** sono coperti. I file generati `translations/` e
`translated_images/` non sono stati né modificati né conteggiati come programmi di prima parte.
Gli export grezzi autenticati di sicurezza, il registro completo degli avvisi, le prove di sicurezza del sorgente
e i registri dettagliati dei comandi sono conservati negli artefatti di sessione riservati, non
in questo repository pubblico.

## Baseline ufficiale

Le release ufficiali/e le fonti della specifica sono state verificate il 2-3 dicembre 2026. La
cronologia completa delle release della specifica non conteneva alcuna revisione stabile più recente né una
RC più recente. La versione precedente `2026-07-28-RC` non è la revisione finale.

| Componente                            | Target osservato                                          | Prove ufficiali                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, finale                                      | [Specifiche][spec], [release][spec-release], [registro delle modifiche][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Release][python-release]                                                                  |
| SDK TypeScript                       | client modulare/server/core `2.4.0`; adattatore Node `2.1.2` | [Release][typescript-release]                                                              |
| Pacchetto TypeScript monolitico legacy | `@modelcontextprotocol/sdk` release `1.32.2`             | [Release][legacy-typescript-release]; non è un SDK monolitico `2.4.0`                         |
| SDK# C#                               | `ModelContextProtocol` `2.4.0`                           | [Release][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Release][rust-release]                                                                    |
| Go                                   | Non applicabile                                           | Nessun sorgente Go tracciato o `go.mod` nell'ambito                                                  |
| MCP Inspector                        | Release del sorgente ufficiale `2.17.0`                         | [Release][inspector-release]; esecuzione dal sorgente, non installazione riuscita dell'artefatto npm |
| Sicurezza / autorizzazione             | Revisione `2026-07-28`                                    | [Linee guida di sicurezza][security-spec], [autorizzazione][authorization-spec]                    |

Le toolchain testate erano Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`e Rust `1.100.1`.
Queste sono **versioni testate**, non prove del funzionamento di ogni runtime minimo dichiarato
Gli strumenti e gli ambienti erano isolati; non sono stati modificati runtime globali, credenziali,
impostazioni di sicurezza o convalida dei certificati.

## Istantanea storica degli avvisi di sicurezza e applicabilità locale

> **Istantanea storica, non stato attuale degli avvisi.** Tutto ciò che è riportato in questa sezione
> è stato raccolto il 3 dicembre 2026, all'incirca dalle 02:00 alle 02:32 UTC, prima del
> merge delle PR di migrazione. Lo stato attuale degli avvisi non è stato verificato di nuovo per questo
> rapporto e non viene qui dichiarato. Le modifiche integrate non dimostrano che alcun
> avviso GitHub sia stato chiuso. Un manutentore autorizzato dovrebbe controllare la scheda Security
> e rieseguire le query paginate (vedi [attività rimanenti dell'operatore
> attività](#documentation-and-remaining-operator-work)).

La raccolta API paginata finale del **3 dicembre 2026, circa alle 02:00
UTC**, ha inizialmente restituito gli stessi **185 ID di record** della raccolta originale
. Sono state raccolte tutte le pagine. È importante notare che l'endpoint interrogato con
`state=open` includeva **un record già contrassegnato come corretto il 23 ottobre**. . Una
query ripetuta indipendentemente ha confermato questa discrepanza. Il conteggio degli stati effettivi dei record
ha dato **184 avvisi aperti**, e non 185. L'export storico viene conservato
senza eliminare di nascosto il record corretto. Una query finale alle **02:32 UTC**
ha restituito **182 record aperti oltre al record già corretto**. . Le letture API
dirette dei singoli record hanno confermato che gli altri due record critici obsoleti alla baseline sono stati corretti
alle 02:28 UTC. Nessuna chiusura è attribuita alle PR di migrazione, che a quel
momento non erano ancora state integrate.

| Gravità  | Aperti in precedenza | Aperti finali | Nuovi fuori dall'intervallo originale, localmente | Corretti durante l'audit, obsoleti alla baseline | Ancora nell'intervallo originale, localmente |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Critica  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Alta      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Media    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Bassa       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Totale** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Questi sono **conteggi di istanze di avvisi**, non avvisi univoci né percorsi di exploit dimostrati
La riconciliazione ha confrontato l'intervallo indicato per ogni avviso con i file di lock d'integrazione
originali e confermati:

- **75** istanze mantengono pacchetti al di fuori dei rispettivi intervalli originali.
- **98** istanze hanno pacchetti assenti dagli alberi delle dipendenze rigenerati.
- **9** istanze riguardano manifest di dipendenze obsolete incluse in bundle e rimosse.
- **2 record inizialmente aperti** erano già risolti nella baseline ed erano stati
  contrassegnati come corretti da GitHub durante l'istantanea.
- **1 ulteriore record corretto** era anch'esso già risolto nella baseline.

L'assenza non equivale a un risultato di test: le prove sui programmi sostitutivi sono riportate
separatamente. Il confronto locale degli intervalli non è una nuova scansione di tutti gli avvisi, né la chiusura o l'esclusione di un avviso
da parte di GitHub. I conteggi dei banner push corrispondevano ai rispettivi
stati effettivi di apertura, non al conteggio non filtrato delle righe restituite.

| Origine o impostazione                  | Risultato osservato (istantanea)                   | Azione rimanente                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Avvisi Dependabot aperti / esclusi        | `182` / `0`; restituito un record corretto aggiuntivo | Rieseguire la query paginata e controllare gli stati ora che le PR sono integrate                  |
| Avvisi aperti di code scanning          | `0`                                          | Non dedurre la configurazione completa dello scanner da un elenco vuoto                            |
| Avvisi del repository              | `0`                                          | Non dimostrano l'assenza di difetti non divulgati                                               |
| Avvisi di secret scanning             | **NON VERIFICATO**, HTTP `404`                   | L'amministratore deve distinguere l'accesso non disponibile dalla scansione disabilitata                  |
| PR aperte create da Dependabot       | `0`                                          | Le PR di correzione sono state preparate manualmente, non sono PR del bot                                   |
| Configurazione della configurazione predefinita di CodeQL | **NON VERIFICATO**, HTTP `403`                   | L'amministratore deve controllare le impostazioni effettive                                             |
| Aggiornamenti di sicurezza / impostazioni degli avvisi | **NON VERIFICATO**, HTTP `404`                   | Non è stata modificata alcuna impostazione                                                                  |
| Segnalazione privata                  | L'API ha restituito `enabled: false`                | Seguire [SECURITY.md](SECURITY.md) e MSRC; non abilitare alternative senza approvazione |

Il registro privato degli **avvisi da 185 righe** conserva tutti i 182 record aperti al momento dell'
istantanea e i tre record corretti già obsoleti alla baseline. Include l'ID/sorgente,
GHSA/CVE, CVSS, pacchetto/ecosistema, manifest e righe della baseline, campione, intervallo interessato,
prima versione corretta, relazione di dipendenza, stato delle PR del bot, anzianità in UTC,
versioni della baseline e/attuali, stato GitHub, gruppo di correzione e disposizione. I dati API mancanti sono esplicitamente
indicati come **NON VERIFICATO**. Le tre voci già obsolete alla baseline non sono
attribuite a queste modifiche e non sono state escluse. A questo lavoro non viene attribuita alcuna chiusura
in tempo reale.

### Gruppi di correzione delle dipendenze

Tutte le otto PR riportate di seguito sono state integrate in `main` il 3 dicembre 2026.

| Ambito                     | Istanze originali interessate di recente | PR di sicurezza     | Migrazione attuale |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modulo 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modulo 03, incluso Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modulo 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modulo 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

La migrazione completa del modulo 04 (#1301) sostituisce il minimo aggiornamento della dipendenza
legacy (#1282); entrambe sono state integrate. I conteggi delle istanze corrispondono alla riconciliazione dell'intervallo originale
registrata nell'istantanea sopra e non sono conteggi attuali degli avvisi.

## Tracker della migrazione e dell'esecuzione nativa

Tutte le PR in questa tabella sono state integrate in `main` (il 3 dicembre 2026). Le prove locali
sono state registrate sul sorgente di ciascuna PR prima del merge, non su `main`; la successiva
esecuzione ospitata su `main` è descritta in [CI, copertura degli aggiornamenti e
riproduzione](#ci-update-coverage-and-reproduction). **SUPERATO** significa che il controllo locale indicato
è stato superato sul sorgente registrato. I mock dei provider testano l'integrazione dell'SDK
senza dimostrare l'accesso a provider reali. Le suite condivise e i controlli
nativi di/Inspector sovrapposti non devono essere sommati come conteggi di applicazioni indipendenti
.

| Modulo | Azione e prove                                                                                                                                                                                                                   | PR integrata       | Limite esplicito                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Host corretto/client/ruoli dei modelli, individuazione, MRTR, federazione e dichiarazioni sul controllo dei dati; quattro riferimenti locali e lint Markdown circoscritto superati                                                                                           | [#1293][pr1293] | Tre diagrammi esaminati nel sorgente, non renderizzati                                                                                  |
| 01     | Sostituite API/obsolete inventate per quattro linguaggi; compilazione C#/Java, caricamento Python/JS e controllo della sintassi/superati; 36 scambi reali su wire con limiti; controlli finali dello schema JSON                                                                                | [#1302][pr1302] | Esempi inline testati separatamente; conformità completa upstream non certificata                                                    |
| 02     | Le attuali lezioni sulla sicurezza OAuth/e un esempio protetto basato sull'SDK ufficiale; installazione npm pulita/build, 21 test, elenco separato e protetto di Inspector/due chiamate                                                                                      | [#1284][pr1284] | Browser/provider/CIMD/integrazione cloud e aggiornamento finale degli avvisi ancora non verificati                                          |
| 03     | Ripristino di tutte le 14 radici npm; 13 build più controllo della sintassi JS, sei suite mirate e 14 controlli centrali del protocollo; sette build .NET/smoke test condiviso; sei radici Java/19 test; sei gruppi nativi Rust; 46 controlli Python                              | [#1289][pr1289] | Si è verificato un timeout all'avvio di un processo figlio Python; la ripetizione completa, senza modifiche, è stata superata; modelli live/identità/editor/distribuzione non verificata |
| 04     | JS/TS: quattro test reali del protocollo; Python/cinque test di paginazione e entrambi i client documentati; smoke test HTTP autonomo .NET e gestito da Aspire; tre test Java e verifica pulita; otto operazioni Inspector                                | [#1301][pr1301] | I dati di completamento sono esplicitamente simulati; distribuzione cloud e aggiornamento finale di npm audit non verificati                              |
| 05     | Sostituiti i canali secondari legacy con flussi espliciti e attuali, chiamate gestite dai provider ed esempi eseguibili; 31 controlli Python, quattro test Java, controlli offline dei notebook e cinque operazioni Inspector                                      | [#1285][pr1285] | Azure live/Foundry/ricerca/broker/qualità e scansione NVD non verificate                                                             |
| 06     | Sostituite le API inventate della libreria standard per/i contributi con un server CSV reale e circoscritto; sei test, client documentato e chiamata di elenco e/filtro di Inspector superati                                                                                   | [#1296][pr1296] | Nessun accesso a URL o/file; pubblicazione e altre piattaforme non verificate                                                                 |
| 07     | API non supportate sostituite/statistiche/affermazioni di conformità con tre scenari sintetici basati sul codice sorgente; nove test, elenco client e Inspector/chiamata senza perdita decimale superata                                                                  | [#1298][pr1298] | Nessuna validità clinica o EHR reale/finanziario/affermazione del fornitore; supporto alla revisione del server esterno non verificato                          |
| 08     | Pseudocodice incompleto sostituito con la ricerca del documento attuale e il flusso di lavoro del client; sette nuovi test, sei test mantenuti del sidecar SQLite ed elenco Inspector/chiamata di ricerca superata                                                               | [#1297][pr1297] | Il sidecar è un normale helper Python, non un endpoint MCP                                                                     |
| 09     | Chainlit rimosso/Semantic Kernel `mcp<2` ostacolo; stdio locale attuale/HTTP come impostazione predefinita e CLI con piano di studio limitato; 11 controlli unittest, compilazione e comandi documentati superati                                                           | [#1286][pr1286] | L'endpoint pubblico Learn ha rifiutato il rilevamento moderno; l'interoperabilità legacy esplicita facoltativa è separata                        |
| 10     | Laboratori dell'SDK attuale unificati e alberi Inspector obsoleti inclusi rimossi; 17 test negli ambienti pip con hash bloccati e uv congelati; listener reali, Chromium, Git temporaneo e avvio dell'editor acquisito; CLI e prova effettiva della GUI Inspector | [#1290][pr1290] | Inferenza in tempo reale, Toolkit autenticato/UI Copilot, clone esterno e GUI effettiva dell'editor non verificati                             |
| 11     | Aggiunto un database canonico/app RAG per le 13 lezioni; 39 test superati, un test del database reale ignorato; regressione del rilevamento effettivo e controlli degli strumenti Inspector                                                                                 | [#1283][pr1283] | PostgreSQL reale/RLS, identità, embedding, distribuzione e carico non verificati                                                     |
| 12     | Configurazione degli strumenti e compatibilità corrette/confini di sicurezza; destinazioni locali ed esterne superate; controlli esistenti del calcolatore e controlli moderni grezzi superati                                                                                   | [#1288][pr1288] | UI attuale dell'app/OAuth/passaggi cloud non eseguiti                                                                                 |

L'inventario attuale ristretto integra le 77 radici candidate originali
con suite condivise e esempi sostitutivi introdotti di recente. Registra
le dipendenze dichiarate separatamente dai runtime testati e dal comportamento
osservato sul filo. Le lezioni documentali, le radici aggregate, i notebook, gli helper, i client e
i bundle di avvio rimossi non sono indicati come server autonomi in esecuzione.
Le dichiarazioni e i file di lock dell'SDK attuale sono conservati per consentire la riproducibilità rispetto
alle prove native registrate, non come garanzie di compatibilità permanenti. Il
vecchio vincolo dell'impostazione predefinita del Modulo 09 `mcp<2` è stato rimosso. Nessuna dichiarazione mantenuta
impedisce una correzione degli intervalli di avviso originali; tale conclusione non sostituisce
le nuove scansioni degli avvisi bloccate. L'inventario privato delle decisioni sui pin
distingue le dichiarazioni effettive dell'SDK dai risultati di ricerche estese su nomi o
proprietà dei progetti.

## Modifiche al protocollo e alle indicazioni di sicurezza

| Requisito             | Implementato o verificato                                                                                                             | Limite                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Core senza stato          | Rilevamento reale; richiesta `_meta`, identità del server, risultati completi; nessun handshake legacy/intestazione di sessione nei percorsi moderni testati        | Non è una suite esaustiva di conformità all'SDK upstream                                                            |
| Trasporto               | Client nativi stdio e Streamable HTTP/server; instradamento HTTP moderno/controlli dei risultati                                                  | Proxy di produzione, browser, distribuzione e criteri di origine richiedono una convalida specifica per l'ambiente              |
| MRTR                    | Risoluzione effettiva dell'input gestita dal client/integrazione del provider, risposte tipizzate e stato protetto negli esempi applicabili                 | L'integrità non equivale al consumo monouso né all'idempotenza degli effetti; una ripetizione esatta autorizzata può ripetere un effetto |
| Prove di rilevamento      | I client Python inviano esplicitamente il rilevamento, convalidano `DiscoverResult`, quindi lo adottano                                                   | La sola modalità forzata `discover()` può restituire dati sintetici memorizzati nella cache e non costituisce una prova sul filo                       |
| Comportamento della/cache dei risultati   | I controlli grezzi coprono `resultType`, i campi della cache, l'identità del server, l'elenco deterministico e gli input/mancanti nelle suite indicate       | La normalizzazione Inspector non costituisce una prova per ogni campo grezzo                                                 |
| Paginazione              | Catalogo immutabile di 12 risorse, pagine da quattro elementi, convalida del cursore, voci leggibili ed errori di cursore/non valido e obsoleto                  | Nessuna affermazione sulla semantica degli snapshot in produzione con più writer                                                      |
| Funzionalità deprecate     | Sampling/Roots/Distinzioni di logging, sostituzioni attuali, sottoscrizioni facoltative/etichettatura di progress e dell'estensione Tasks                | Nessuna affermazione che ogni estensione facoltativa sia stata distribuita o verificata                                            |
| OAuth e autorizzazione | Responsabilità del server delle risorse rispetto a quelle del client/del provider, audience/issuer/controlli degli scope, nessun pass-through dei token, CIMD/PKCE/indicazioni SSRF | Integrazione interattiva dell'issuer e controlli multi-tenant di produzione non verificati                              |
| Fiducia ed effetti collaterali  | Autorizzazione associata al chiamante, input limitati, privilegi minimi, contenuti non attendibili degli strumenti e indicazioni per la riconciliazione                      | Nessuna affermazione generale secondo cui handle, annotazioni o filtri dei contenuti applichino l'autorizzazione                         |

Una ricerca di pattern obsoleti nel codice sorgente tracciato ha prodotto **19** corrispondenze, classificate anziché
rimosse alla cieca: quattro chiamate valide a C# stdio-builder, sei asserzioni che verificano l'assenza delle
intestazioni di sessione, un'asserzione incorporata sul metodo di sampling MRTR, un'inizializzazione del
generatore di chiavi RSA e sette utilizzi/della classe dell'SDK nei test. Questi elementi non dimostrano il comportamento legacy sul filo. I confronti storici, `ClientSession`
le modalità di compatibilità esterna esplicite, gli alias della CLI e le spiegazioni delle
funzionalità deprecate restano intenzionalmente etichettati.
Una revisione statica indipendente e mirata dei confini di fiducia modificati

ha riportato
nessuna nuova vulnerabilità del codice sorgente ad alta affidabilità nell'ambito **esaminato
Non si è trattato di una valutazione di sicurezza generale, a livello di baseline, runtime, dipendenze, distribuzione o formale.**. Le prove riservate mantengono le limitazioni relative ai casi limite dell'SDK; nessuna
segnalazione sensibile è stata pubblicata come avviso pubblico.
Prove e lacune delle scansioni

## Controllo

| Prove attuali                           | Qualifica                                                                                                              | Intervalli degli avvisi GitHub originali                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Tutti i 185 ID originali riconciliati nello snapshot del 3 dicembre: 182 aperti e tre già corretti nella baseline; 182 risultano ora risolti localmente    | Dati storici, non stato attuale degli avvisi; non coprono nuovi avvisi né viene attribuita a questo lavoro una chiusura effettiva       | Audit npm         |
| Diversi audit circoscritti superati; più aggiornamenti finali hanno restituito HTTP                      | ; errori TLS degli endpoint diretti conservati `429`NON VERIFICATO            | **dove falliti; i grafi precedenti limitati alla sicurezza non sono risultati di audit delle migrazioni moderne** NuGet             |
| Dodici scansioni di progetto non hanno segnalato vulnerabilità note nei controlli dei componenti compilati                           | Non è una prova della sicurezza di tutte le applicazioni                                           | Cargo                                                                        |
| Sei audit nativi superati dopo le correzioni; avvisi informativi di manutenzione conservati                           | Le corrispondenze degli avvisi e i conteggi delle istanze degli avvisi GitHub sono misure diverse                                       | Java dependency-check                                     |
| Database NVD           | Accesso API incompleto/NON VERIFICATO                                                                                            | **non è una scansione senza rilievi**, Python                                                                             |
| Prove di audit nativo precedenti conservate; i nuovi ambienti con versioni bloccate si ripristinano e superano i controlli                          | La coerenza delle dipendenze non equivale a una scansione delle vulnerabilità; i risultati precedenti non certificano ogni ambiente finale `pip check`                                  | Build facoltativa del sorgente Inspector |
| Override espliciti del Modulo 10: gli audit della root, del web e del launcher hanno restituito zero; l'aggiornamento separato del sottoprogetto CLI non è riuscito | TLS `429`/Release del sorgente, pubblicazione npm, CLI, GUI e audit dell'intero albero sono affermazioni distinte | CodeQL                           |
| I controlli PR del Modulo 03 hanno superato cinque analisi dei linguaggi; l'esecuzione                          | a [`main` ha superato tutte e sei `5fea3b7`][main-codeql] aggiunge Actions (Le esecuzioni osservate non dimostrano la configurazione dell'intero repository; le impostazioni di configurazione predefinite restano)   | NON VERIFICATE **Segreti**       |
| La scansione finale redatta dell'albero di lavoro ha trovato un JWT di laboratorio scaduto e invariato; nessuna credenziale attiva confermata; API inaccessibile                         | Non è una verifica della validità di credenziali attive né una scansione completa della cronologia; nessuna rotazione o riscrittura della cronologia         | I controlli della CLI Inspector hanno usato il commit del sorgente ufficiale                      |

. L'esecuzione della versione
`2069a1a4d8c777360621f4c90c04017012bd5fae`è stata `2.17.0` stabilita da quel sorgente. La corrispondenza con la pubblicazione npm è rimasta indisponibile.
Il Modulo 10 documenta override facoltativi circoscritti e riproducibili e prove
GUI separate; questi risultati non certificano l'albero CLI intatto usato altrove.
CI, copertura degli aggiornamenti e riproduzione

## La PR

[ha aggiunto convalida nativa filtrata per percorso, rilevamento dei manifest, #1281][pr1281] dipendenze delle suite condivise e copertura Dependabot. È stata unita a
Prove ospitate attuali al
`main`.

### A `main`

commit `main` , che include tutte le `5fea3b7f8d0919dd089a52c916daa0c89d44602c`PR di migrazione e del percorso per principianti:
La

- esecuzione di convalida degli esempi [evento push;][main-ci] (definizione del [workflow
  riuscita: 29 job su 29](.github/workflows/samples-ci.yml)) **superati
  Questi comprendono il job di selezione più**. 28 unità di esecuzione native **6 Cargo, 8 Maven, 3 npm, 2 NuGet e 9 pip**
  (. Nessuna è stata ignorata.)L'esecuzione
- CodeQL [ha superato tutti e][main-codeql] sei **i job di analisi: Rust,** Actions, Python, JavaScript
  TypeScript, Java/Kotlin e C/. GitHub ha indicato#l'evento come
  ; la configurazione effettiva di setup predefinito resta `dynamic`NON VERIFICATA
  **vedere** (la tabella delle impostazioni [Una nuova esecuzione locale sullo stesso commit ha superato](#historical-security-alert-snapshot-and-local-applicability)).
- regressioni infrastrutturali **50** lo snapshot precedente riportava 49
  (. Il rapporto completo di selezione ha rilevato ancora una volta)voci dell'ecosistema
  che coprono **71** file manifest e file di lock tracciati,/unità eseguibili e **99** componenti coperti
  da una suite condivisa. **28** Le successive PR del percorso per principianti sono perlopiù documentazione, ma quattro di esse **43** 1329 e
  hanno modificato anche notebook, codice o test, mentre la PR

1332 ha modificato il registro degli esempi. Queste modifiche sono successive alle
(#1323, #1325, #prove del tracker dei moduli antecedenti all'unione; l'esecuzione ospitata superata su #1332) le copre.
Questa esecuzione non dimostra l'accesso ai provider dal vivo, il comportamento degli strumenti grafici o #delle tecnologie assistive, la privacy dei file token di Windows né ogni esempio
di documentazione inline. `main` I Moduli 00, 01 e 12 non hanno unità di esecuzione ospitata; le loro prove sono i
precedenti controlli locali e inline riportati sopra, non la matrice ospitata.
Prove storiche precedenti all'unione
Nello snapshot del sorgente integrato precedente
i candidati originali dell'audit mantengono classificazioni esplicite.
Le voci delle directory dell'ecosistema

### rilevate coprono i

manifest tracciati (`a76d99d1…`):

- **77** e i file di lock.
- **71** Le unità di esecuzione native coprono se stesse e i/componenti delle suite condivise; nessuna di queste 71 voci è stata scartata in modo implicito. **99** regressioni infrastrutturali superate, inclusa la copertura effettiva di Dependabot-YAML,
  il client autonomo
- **28** la paginazione **43** l'instradamento degli helper e i percorsi delle soluzioni
  tracciati.
- **49** L'inventario statico rigenerato ha rilevato
  dichiarazioni di dipendenze e/file Python/analizzati.
  L'analisi sintattica non equivale all'esecuzione del programma.
- I conteggi utilizzano denominatori distinti ed espliciti. Una suite condivisa non viene ripetuta **72** per ciascun progetto di produzione. Non tutti gli esempi inline di Markdown sono eseguiti dal
  workflow; le prove separate in quattro linguaggi del Modulo 01 non devono essere **96** rappresentate come copertura della matrice ospitata.

Gli array esatti di argomenti per installazione,
build
e test di ogni unità sono mantenuti nel
registro degli esempi

e illustrati nella/documentazione del runner/. Comandi mancanti,
[uscite diverse da zero e individuazione vuota dei test causano un errore invece di essere ignorati.](../../.github/samples.json) Il comando precedente crea un rapporto di selezione locale; non eseguire il commit dei log generati
[o delle esportazioni autenticate. La compilazione sintattica Python non è una build del pacchetto,](.github/scripts/README.md)e un selettore riuscito non equivale a una matrice applicativa riuscita.
La

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

prima esecuzione d'integrazione
ha rilevato un percorso errato della soluzione del Modulo 04
e i manifest 10 del Modulo 08, mancanti in precedenza. Questi ultimi sono stati forniti dalle

rispettive migrazioni. Una seconda esecuzione ha confermato il difetto del percorso della soluzione. È stato [corretto nella PR][initial-ci] 1281, con una regressione che fallisce prima della correzione. La
seconda esecuzione ha superato gli altri 28 job, comprese le sostituzioni del Modulo 08/10.
L'esecuzione
combinata con il sorgente corretto #ha convalidato la revisione precedente all'unione
SUCCESS, 29 job su 29 superati/Questi comprendevano il job di rilevamento
e dell'infrastruttura più tutte le [28 unità di esecuzione native][final-ci] Nessun job era
`a76d99d1…`: **in attesa, annullato, non riuscito o ignorato al momento della lettura del risultato finale. Restano validi gli**. eventuali test documentati ignorati, come quello del database reale; i job superati non
dimostrano la copertura dell'integrazione reale né di ogni esempio nella documentazione inline. **Cronologia dell'integrazione**. Le PR dei moduli sono state preparate come stack nativi e PR indipendenti, poi unite
in
il 3 dicembre 2026. Il precedente ordine di revisione è mantenuto come
riferimento:

### Stack nativo

poi
Stack nativo `main` , poi
La suite .NET del Modulo 04 usa l'helper del Modulo 03.

- Stack nativo **1287**: [#1278][pr1278] poi [#1284][pr1284].
- Le restanti PR dei moduli erano indipendenti. Gli aggiornamenti dei documenti storici alla root **1299**: [#1279][pr1279], [#1289][pr1289]sono in [#1301][pr1301];
  ; questo rapporto e l'infrastruttura CI sono in
- Base dello stack **1300**: [#1277][pr1277] ordine [#1290][pr1290].
- head
  Le protezioni della coda sono state verificate prima della registrazione e le postcondizioni esatte [#1280][pr1280]verificate dopo. La registrazione dello stack non ha
  [#1281][pr1281].

di per sé/unito le/PR, abilitato l'unione automatica, ignorato gli avvisi, ribasato i branch di altri proprietari o modificato/.
le **PR, abilitato l'unione automatica, ignorato gli avvisi, ribasato i branch di altri proprietari o modificato** .
.
impostazioni. Le fusioni successive sono registrate nella cronologia delle PR.

## Documentazione e attività operative rimanenti

Le referenze locali mancanti e le destinazioni dismesse confermate in origine sono state
riparate o rimosse tramite le PR dei rispettivi moduli. I link sostitutivi sono stati
verificati, non supposti. Le destinazioni con accesso limitato/e condizionali restano
esplicitamente non verificate. Le prove di lint circoscritte non attestano che l'intero repository sia pulito:
sono stati segnalati problemi di formattazione ancora presenti, in particolare righe lunghe nei Moduli 01/02/04 e
in alcuni contenuti avanzati, come indicato nelle singole PR. Un controllo completo dei link Markdown prima della fusione ha risolto
i riferimenti locali **818** in **174
documenti**. Dei **target esterni**, **441** 449 hanno avuto esito positivo; otto restano
non verificati a causa di risposte negate o/condizionali, timeout di rete o di due
pagine di navigazione social di GitHub che restituiscono HTTP 404 agli utenti anonimi. Ancore, HTML grezzo,
URL di runtime e comportamento dell'interfaccia per gli utenti autenticati non sono stati certificati. Un controllo locale separato
sui documenti inglesi in questo aggiornamento, (esclusi `translations/` e
`translated_images/`) ha rilevato **1.520 riferimenti a file locali** in **175 documenti**
e nessuna destinazione realmente mancante; l'unico elemento segnalato è un falso positivo relativo a un blocco di codice
in `03-GettingStarted/10-advanced/README.md`. Ha utilizzato un metodo di conteggio diverso rispetto alle cifre storiche riportate sopra, quindi i due insiemi non sono
confrontabili; inoltre, non ha ricontrollato i link esterni, che restano
non verificati **UNVERIFIED**
per lo stato risultante dalla fusione.

Ogni sorgente Markdown inglese modificata deve essere ritradotta dopo la revisione. Ogni
PR dei moduli e del percorso per principianti elenca i percorsi esatti delle sorgenti; l'appendice
finale `retranslation-paths.json` riservata fornisce l'insieme completo per le PR di migrazione. Questo
aggiornamento modifica anche `README.md`, `changelog.md` e `REMEDIATION_REPORT.md`.
Non modificare manualmente le traduzioni generate. Al `main` commit `5fea3b7`, nessun commit
ha modificato `translations/` dal 2 dicembre 2026, quindi le copie tradotte sono indietro rispetto alle modifiche inglesi unite. Solo
è tracciato in `samples-ci.yml` ; il flusso di lavoro di traduzione che
`.github/workflows/`fa riferimento a `AGENTS.md` non è presente in questo checkout. I manutentori devono confermare il processo gestito di
Co-op Translator, senza presumere che la rigenerazione sia stata eseguita.
Le azioni rimanenti richiedono un manutentore autorizzato o un ambiente approvato:

Ora che le PR sono state unite, rieseguire tutte le esportazioni paginate degli avvisi e le nuove

1. scansioni native degli avvisi di sicurezza, quindi confrontarle con lo snapshot storico riportato sopra.
   Non considerare le patch unite come avvisi chiusi. Riconciliare i tre
   record obsoleti rispetto alla baseline prima di procedere con qualsiasi esclusione.
   Confermare la scansione dei segreti, la protezione dei push, le impostazioni degli aggiornamenti di sicurezza e
2. l'effettiva copertura di CodeQL. Per le segnalazioni sensibili, seguire le indicazioni di MSRC.
   Completare i controlli dal vivo dell'issuer
3. PKCE/CIMD, del database/RLS, del modello, del cloud/proxy, dell'interfaccia utente e/della distribuzione, utilizzando risorse e credenziali approvate. Non considerare i mock
   o i fixture loopback come se fossero queste integrazioni.
   Esaminare le limitazioni degli SDK upstream e le prove bloccate dello scanner, quindi verificare la
4. suite completa di conformità prima di dichiarare la piena conformità.
   Rigenerare le traduzioni tramite il processo gestito e verificare che sia stato
5. eseguito, poiché le modifiche inglesi unite non sono ancora state riportate nelle traduzioni.
   In sintesi

**le modifiche alla migrazione e al percorso per principianti sono state unite in:** . A
`main`, la validazione ospitata di Sample `5fea3b7`ha superato tutti e 29 i job (e) le
(sei analisi di CodeQL) sono state completate con successo; gli esempi didattici proprietari dispongono di sostituti offline
funzionanti e aggiornati, e le lacune rimanenti sono documentate. Lo stato attuale della
scheda Security non è stato verificato di nuovo per questo rapporto: i 182 avvisi aperti
dello snapshot storico precedono le fusioni e non rappresentano un conteggio aggiornato.
La certificazione completa della distribuzione, degli scanner e dei protocolli **non è stata accertata.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->