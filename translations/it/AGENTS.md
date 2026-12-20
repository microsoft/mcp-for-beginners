# AGENTS.md

## Panoramica del progetto

**MCP for Beginners** è un programma didattico open source per imparare il Model Context Protocol (MCP) - un framework standardizzato per le interazioni tra modelli di IA e applicazioni client. Questo repository offre materiali didattici completi, con esempi di codice pratici in diversi linguaggi di programmazione.

### Tecnologie principali

- **Linguaggi di programmazione**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Framework e SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, precedentemente FastMCP) per Python
  - LangChain4j (Java)
- **Database**: PostgreSQL con estensione pgvector
- **Piattaforme cloud**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Strumenti di build**: npm, Maven, pip, Cargo
- **Documentazione**: Markdown con traduzione automatizzata in più lingue (oltre 48 lingue)

### Architettura

- **13 moduli didattici (00-12)**: Percorso di apprendimento progressivo, dai concetti fondamentali agli argomenti avanzati
- **Laboratori pratici**: Esercizi pratici con codice completo delle soluzioni in più linguaggi
- **Progetti di esempio**: Implementazioni funzionanti di server e client MCP
- **Sistema di traduzione**: Flusso di lavoro automatizzato di GitHub Actions per il supporto multilingue
- **Risorse immagini**: Cartella centralizzata delle immagini con versioni tradotte

## Versioni MCP attuali

Verificato il **2026-12-04 (UTC)** consultando le fonti ufficiali riportate di seguito. Queste sono
le versioni di destinazione per la migrazione, non una dichiarazione che tutti gli esempi siano già stati migrati.
La pagina di presentazione delle specifiche e la cronologia completa delle versioni pubblicate
indicano entrambe **2026-07-28** come ultima revisione stabile. Non fare riferimento a una
bozza o a una release candidate.

| Componente | Versione di destinazione | Supporto del protocollo o policy di runtime | Fonte ufficiale |
|---|---|---|---|
| Specifiche MCP | `2026-07-28` | Revisione stabile attuale | [Specifiche](https://modelcontextprotocol.io/specification/2026-07-28), [versioni](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [registro delle modifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Usa l'attuale `MCPServer` API e verifica il protocollo di destinazione | [Versione](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK JavaScript | `2.4.0` | Usa i pacchetti modulari client, server e core; non usare l'adattatore legacy per i nuovi esempi | [Versione](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adattatore Node.js per JavaScript | `2.1.2` | Le versioni dell'adattatore seguono una propria sequenza | [Versioni dei pacchetti SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK# C (`ModelContextProtocol`) | `2.4.1` | Verifica il rilevamento moderno e la negoziazione per richiesta, non solo la versione del pacchetto; la versione 2.4.1 (2026-12-04) corregge la serializzazione dei contenuti annotati, scrive le proprietà definite dall'utente con valore null e corregge la doppia codifica base64 nel sampling; l'estensione Tasks è un pacchetto distinto `ModelContextProtocol.Extensions.Tasks` pacchetto 2.4.1 (dipendenza con versione esatta) | [Versione](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Usa `io.modelcontextprotocol.modern`; l'API legacy non è quella di destinazione | [Versione](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Seleziona `MODERN` esplicitamente; un'impostazione predefinita legacy non dimostra la conformità | [Versione](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Verifica il comportamento rispetto al protocollo di destinazione dopo aver migrato l'API | [Versione](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, se serve un'alternativa in Go | `1.9.0` | Supporta la revisione di destinazione; non aggiungere un altro linguaggio senza una motivazione specifica per la lezione | [Versione](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Usa questa versione stabile, non una versione predefinita più vecchia del mirror dei pacchetti | [Versione](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suite di conformità upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fissato in [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); gli errori previsti sono registrati come baseline in [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Un riferimento a una pre-release: il tag npm `latest` tag (`0.1.16`) è precedente a `2026-07-28` e non ha requisiti definiti per essa. Imposta nuovamente il riferimento a una versione stabile quando ne sarà disponibile una che copra `2026-07-28` | [Repository di conformità](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Ultima versione LTS verificata; usa la stessa versione nelle istruzioni degli esempi e in CI | [Indice delle versioni](https://nodejs.org/dist/index.json) |
| SDK .NET / runtime | `10.0.404` / `10.0.15` | Canale LTS attivo; usa come destinazione `net10.0` | [Metadati delle versioni](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | La famiglia Java LTS più recente è la 25 | [Famiglie LTS](https://api.adoptium.net/v3/info/available_releases), [versione](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versione di CPython supportata, selezionata per una convalida riproducibile degli esempi; non si afferma che la 3.13 sia la versione minor più recente | [Versioni Windows](https://www.python.org/downloads/windows/), [versione](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilatore stabile attuale verificato | [Manifest del canale stabile](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Ogni lezione attuale e README degli esempi deve specificare:

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa il [registro delle modifiche della revisione](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
come lista di controllo per la migrazione. L'aggiornamento di un SDK da solo non basta: verifica
`server/discover`, i metadati delle richieste, `resultType`, gli errori di versione e ogni
funzionalità esposta dall'esempio. Aggiorna o sostituisci gli esempi invece di presentare
il comportamento del protocollo legacy come attuale. Mantieni visibili gli impedimenti inevitabili e
contrassegna le verifiche non eseguite come **NON VERIFICATO** indicandone il motivo.

Una chiamata riuscita in MCP Inspector, il ripristino riuscito di un pacchetto e il superamento
di uno scenario di conformità upstream rispondono a tre domande diverse: «questo
peer risponde a questa chiamata?», «questi pacchetti vengono risolti?» e «questa
implementazione supera i controlli di questo scenario?». Non presentare una risposta
come prova di un'altra.

**Cronologia degli audit:** Gli audit datati precedenti e le analisi delle lacune restano nella cronologia
per garantire la tracciabilità. Quando un audit più recente o questa tabella è in disaccordo con uno più vecchio, la fonte datata più recente prevale. Indicalo esplicitamente quando aggiorni una
pagina che cita un audit precedente, invece di eliminare la registrazione precedente.
pagina che cita un audit precedente, invece di eliminare la registrazione precedente.

## Comandi di configurazione

Questo repository è incentrato sulla documentazione. La maggior parte della configurazione si svolge nei singoli progetti di esempio e laboratori.

### Configurazione del repository

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Utilizzo dei progetti di esempio

I progetti di esempio si trovano in:
- `03-GettingStarted/samples/` Esempi specifici per linguaggio
- `03-GettingStarted/01-first-server/solution/` Prime implementazioni di server
- `03-GettingStarted/02-client/solution/` Implementazioni di client
- `11-MCPServerHandsOnLabs/` Laboratori completi di integrazione con database

Ogni progetto di esempio contiene le proprie istruzioni di configurazione:

#### Progetti/TypeScript/JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Progetti Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Progetti Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Flusso di lavoro di sviluppo

### Prontezza MCP 7-28

#### Lista di controllo della prontezza del repository

- [x] **Chiarezza per i nuovi collaboratori**: Questo file definisce lo scopo del repository, la
  struttura, le regole per contribuire e i percorsi di configurazione degli esempi.
- [x] **Comandi di build/test/e lint con flag esatti**:
  - Lint della documentazione del repository:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Verifica dei pattern dei link nella documentazione del repository:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Convalida degli esempi TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Convalida degli esempi Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Convalida degli esempi Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un flusso di lavoro realistico che possa diventare uno strumento MCP**:
  `validate_curriculum_change`
- [x] **Gli input/e gli output sono espliciti** (vedi le specifiche qui sotto).
- [x] **Le autorizzazioni e i casi di errore sono documentati** (vedi le specifiche qui sotto).
- [x] **La possibilità di testare in CI è esplicita** (comandi deterministici,
  codici di uscita espliciti e output leggibili dalle macchine).

#### Flusso di lavoro candidato per uno strumento MCP: `validate_curriculum_change`

##### Obiettivo

Convalidare le modifiche alla documentazione del programma didattico e lo stato di salute
del codice rappresentativo degli esempi prima dell'integrazione.

##### Input

- `changed_paths: string[]` (obbligatorio) - percorsi relativi modificati nella PR.
- `run_docs_lint: boolean` (predefinito `true`)
- `run_links_audit: boolean` (predefinito `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (tutti per impostazione predefinita `false`)

##### Output

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Autorizzazioni

- Leggere i file dell'area di lavoro e scrivere gli artefatti generati dallo strumento (ad es. report di lint
  e log dei test) solo; nessuna scrittura in `translations/` o
  `translated_images/`.
- Eseguire comandi shell locali.
- Accesso di rete facoltativo solo per il ripristino dei pacchetti (`npm ci`,
  `python -m pip install`, `mvn` e la risoluzione delle dipendenze).
- Nessuna autorizzazione per eseguire push, merge o modificare `translations/` o
  `translated_images/`.

##### Casi di errore

- `E_NO_INPUT_PATHS`: `changed_paths` vuoto.
- `E_INVALID_PATH`: il percorso di input esce dalla directory radice del repository.
- `E_LINT_FAILED`: il lint Markdown restituisce un codice diverso da zero.
- `E_LINK_AUDIT_FAILED`: il comando di verifica dei link restituisce un codice diverso da zero.
- `E_SAMPLE_TEST_FAILED`: il test dell'esempio/o la build restituiscono un codice diverso da zero.
- `E_TIMEOUT`: il comando ha superato il timeout configurato.

##### Contratto CI consigliato

Per automatizzare la convalida, configura un job CI che:

- Si avvii per le pull request che modificano `*.md`, il codice degli esempi o questo file.
- Esegua i comandi esatti elencati sopra.
- Conservi i log come artefatti.
- Fallisca in caso di qualsiasi codice di uscita diverso da zero.

#### Se distribuisci un server MCP da questo repository

- [ ] Leggi il registro delle modifiche MCP `2026-07-28` finale:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifica che la versione dell'SDK selezionata supporti MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Rimuovi le ipotesi su sessioni e handshake; considera ogni richiesta
  autosufficiente:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Invia `Mcp-Method` e `Mcp-Name` header per le richieste HTTP raw:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Restituisci Invalid Params (`-32602`) se manca una risorsa.
- [ ] Migra Roots, Sampling, Logging e Dynamic Client Registration deprecati:
  Migra Roots, Sampling, Logging e Dynamic Client Registration deprecati:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Usa l'estensione Tasks anziché la precedente API core sperimentale:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Rivedi l'autorizzazione per il rafforzamento di OAuth e OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struttura della documentazione

- **Moduli 00-12**: Contenuti didattici fondamentali in ordine sequenziale (il modulo 12 è `12-tooling`)
- **traduzioni/**: Versioni specifiche per lingua (generate automaticamente, non modificare direttamente)
- **translated_images/**: Versioni localizzate delle immagini (generate automaticamente)
- **images/**: Immagini e diagrammi sorgente

### Modifiche alla documentazione

1. Modifica solo i file Markdown inglesi nelle directory dei moduli nella radice (00-12)
2. Aggiorna le immagini nella `images/` directory, se necessario
3. L'azione GitHub co-op-translator genererà automaticamente le traduzioni
4. Le traduzioni vengono rigenerate al push sul branch main

### Utilizzo delle traduzioni

- **Traduzione automatizzata**: Il flusso di lavoro di GitHub Actions gestisce tutte le traduzioni
- **NON modificare manualmente i** file nella directory `translations/` directory
- I metadati di traduzione sono incorporati in ogni file tradotto
- Lingue supportate: oltre 48, tra cui arabo, cinese, francese, tedesco, hindi, giapponese, coreano, portoghese, russo, spagnolo e molte altre

## Istruzioni per i test

### Convalida della documentazione

Poiché si tratta principalmente di un repository di documentazione, i test si concentrano su:

1. **Verifica dei pattern dei link**: Elenca i link Markdown da esaminare

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Convalida degli esempi di codice**: Verifica che gli esempi di codice vengano compilati/ed esegui

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown**: Verifica la coerenza della formattazione

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Test dei progetti di esempio

Ogni esempio specifico per linguaggio include il proprio metodo di test

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Linee guida per lo stile del codice

### Stile della documentazione

- Usa un linguaggio chiaro e adatto ai principianti
- Includi esempi di codice in più linguaggi, ove applicabile
- Segui le buone pratiche Markdown:
  - Usa intestazioni in stile ATX (`#` sintassi)
  - Usa blocchi di codice delimitati con identificatori del linguaggio
  - Includi testo alternativo descrittivo per le immagini
  - Mantieni ragionevole la lunghezza delle righe (nessun limite rigido, ma usa il buon senso)

### Stile degli esempi di codice

#### TypeScript/JavaScript
- Usa i moduli ES (`import`/`export`)
- Segui le convenzioni della modalità strict di TypeScript
- Includi annotazioni di tipo
- Usa come target ES2022

#### Python
- Segui le linee guida di stile PEP 8
- Usa suggerimenti di tipo ove opportuno
- Includi docstring per funzioni e classi
- Usa le funzionalità moderne di Python (3.10+, la versione minima supportata da `mcp` SDK)

#### Java
- Segui le convenzioni di Spring Boot
- Usa le funzionalità di Java 21
- Segui la struttura standard dei progetti Maven
- Includi commenti Javadoc

### Organizzazione dei file

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Build e distribuzione

### Distribuzione della documentazione

Il repository usa GitHub Pages o servizi simili per ospitare la documentazione (se applicabile). Le modifiche al branch principale attivano:

1. Flusso di lavoro di traduzione (`.github/workflows/co-op-translator.yml`)
2. Traduzione automatizzata di tutti i file Markdown in inglese
3. Localizzazione delle immagini, se necessario

### Non è necessario alcun processo di build

Questo repository contiene principalmente documentazione in Markdown. Per i contenuti del curriculum di base non è necessaria alcuna compilazione o procedura di build.

### Distribuzione dei progetti di esempio

I singoli progetti di esempio possono includere istruzioni per la distribuzione:
- Consulta `03-GettingStarted/09-deployment/` per indicazioni sulla distribuzione del server MCP
- Esempi di distribuzione in Azure Container Apps in `11-MCPServerHandsOnLabs/`

## Linee guida per i contributi

### Procedura per le pull request

1. **Crea un fork e clonalo**: Crea un fork del repository e clonalo in locale
2. **Crea un branch**: Usa nomi descrittivi per i branch (ad es., `fix/typo-module-3`, `add/python-example`)
3. **Apporta le modifiche**: Modifica solo i file Markdown in inglese (non le traduzioni)
4. **Esegui test in locale**: Verifica che il rendering Markdown sia corretto
5. **Invia la PR**: Usa titoli e descrizioni chiari per le PR
6. **CLA**: Firma il Microsoft Contributor License Agreement quando richiesto

### Formato del titolo della PR

Usa titoli chiari e descrittivi:
- `[Module XX] Brief description` per modifiche specifiche a un modulo
- `[Samples] Description` per modifiche al codice di esempio
- `[Docs] Description` per aggiornamenti generali alla documentazione

### Cosa contribuire

- Correzioni di bug nella documentazione o negli esempi di codice
- Nuovi esempi di codice in altri linguaggi
- Chiarimenti e miglioramenti ai contenuti esistenti
- Nuovi casi di studio o esempi pratici
- Segnalazioni di problemi relativi a contenuti poco chiari o errati

### Cosa NON fare

- Non modificare direttamente i file nella `translations/` directory
- Non modificare la `translated_images/` directory
- Non aggiungere file binari di grandi dimensioni senza prima discuterne
- Non modificare i file del flusso di lavoro di traduzione senza coordinarsi

## Note aggiuntive

### Manutenzione del repository

- **Registro delle modifiche**: Tutte le modifiche significative sono documentate in `changelog.md`
- **Guida allo studio**: Usa `study_guide.md` per una panoramica della navigazione del curriculum
- **Modelli per le issue**: Usa i modelli di issue di GitHub per segnalazioni di bug e richieste di funzionalità
- **Codice di condotta**: Tutti i collaboratori devono rispettare il Microsoft Open Source Code of Conduct

### Percorso di apprendimento

Segui i moduli nell'ordine indicato (00-12) per un apprendimento ottimale:
1. **00-02**: Fondamenti (Introduzione, concetti fondamentali, sicurezza)
2. **03**: Per iniziare con l'implementazione pratica
3. **04-05**: Implementazione pratica e argomenti avanzati
4. **06-10**: Comunità, buone pratiche e applicazioni nel mondo reale
5. **11**: Laboratori completi di integrazione con database (13 laboratori in sequenza)
6. **12**: Strumenti per lo sviluppo MCP

### Risorse di supporto

- **Documentazione**: https://modelcontextprotocol.io/
- **Specifica**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunità e discussioni**: [Discord di Microsoft Foundry](https://aka.ms/foundry/discord)
- **Corsi correlati**: Consulta README.md per altri percorsi di apprendimento Microsoft

### Risoluzione dei problemi comuni

**D: La mia PR non supera il controllo della traduzione**
R: Assicurati di aver modificato solo file Markdown in inglese nelle directory dei moduli nella radice, non le versioni tradotte.

**D: Come faccio ad aggiungere una nuova lingua?**
R: Il supporto delle lingue è gestito tramite il flusso di lavoro co-op-translator. Apri una issue per discutere l'aggiunta di nuove lingue.

**D: Gli esempi di codice non funzionano**
R: Assicurati di aver seguito le istruzioni di configurazione nel README dell'esempio specifico. Verifica di avere installato le versioni corrette delle dipendenze.

**D: Le immagini non vengono visualizzate**
R: Verifica che i percorsi delle immagini siano relativi e usino barre oblique. Le immagini devono trovarsi nella `images/` directory oppure in `translated_images/` per le versioni localizzate.

### Considerazioni sulle prestazioni

- Il flusso di lavoro di traduzione può richiedere diversi minuti per essere completato
- Le immagini di grandi dimensioni devono essere ottimizzate prima del commit
- Mantieni i singoli file Markdown mirati e di dimensioni ragionevoli
- Usa link relativi per una maggiore portabilità

### Governance del progetto

Questo progetto segue le pratiche open source di Microsoft:
- Licenza MIT per il codice e la documentazione
- Microsoft Open Source Code of Conduct
- È necessario il CLA per contribuire
- Problemi di sicurezza: segui le linee guida di SECURITY.md
- Supporto: consulta SUPPORT.md per le risorse di assistenza

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->