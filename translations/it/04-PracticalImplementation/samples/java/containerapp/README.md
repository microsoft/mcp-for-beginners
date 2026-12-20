# Calcolatore della sicurezza dei contenuti

Questa lezione è basata su [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 e
LangChain4j 1.24.1. Il client MCP seleziona esplicitamente `2026-07-28`, senza
fallback legacy.

Questo è un ramo avanzato facoltativo della
[lezione di implementazione pratica](../../../README.md), con una durata stimata di 60–120
minuti, esclusi configurazione, download e provisioning cloud. Dovresti avere
familiarità con Java, con l'esecuzione di un server MCP HTTP e con le variabili d'ambiente.
I test offline non richiedono risorse Azure; l'esercitazione web richiede una distribuzione di un modello Microsoft
Foundry, una risorsa Azure Content Safety e un
server della calcolatrice in esecuzione. I servizi cloud possono comportare costi.

Traccerai un prompt attraverso controlli, un modello e uno strumento calcolatrice, e
individuerai quali controlli non sostituiscono l'autenticazione o l'autorizzazione.
LangChain4j è una libreria Java che collega il modello al client MCP. Un
endpoint è l'indirizzo che l'applicazione usa per raggiungere un servizio. Una distribuzione
di un modello è un modello reso disponibile presso un endpoint di servizio.

## Architettura del sistema

Questo progetto mostra un'applicazione web che utilizza controlli di sicurezza dei contenuti prima di inoltrare i prompt degli utenti a un servizio di calcolo tramite Model Context Protocol (MCP).

![Diagramma di sequenza che mostra il controllo dei prompt, le chiamate alla calcolatrice e il controllo delle risposte.](../../../../../../translated_images/it/plant.b079fed84e945b7c.webp)

Il passaggio «Visualizza avviso» nel diagramma è incompleto per una risposta non sicura:
anche l'analisi di sicurezza visualizzata include il testo della risposta segnalata.

### Come funziona

1. **Input utente**: L'utente inserisce un prompt di calcolo nell'interfaccia web
2. **Controllo di sicurezza dei contenuti (Input)**: Il prompt viene analizzato dall'API Azure Content Safety
3. **Decisione di sicurezza (Input)**:
   - Se il contenuto è sicuro (gravità < 2 in tutte le categorie), procede verso la calcolatrice
   - Se il contenuto viene segnalato come potenzialmente dannoso, il processo si interrompe e restituisce un avviso
4. **Integrazione con la calcolatrice**: Il contenuto sicuro viene elaborato da LangChain4j, che comunica con il server MCP della calcolatrice
5. **Controllo di sicurezza dei contenuti (Output)**: La risposta del bot viene analizzata dall'API Azure Content Safety
6. **Decisione di sicurezza (Output)**:
   - Se la risposta del bot è sicura, viene mostrata all'utente
   - Se la risposta del bot viene segnalata come potenzialmente dannosa, il campo della risposta
     mostra un avviso, ma l'analisi di sicurezza visualizzata include comunque il
     testo della risposta segnalata
7. **Risposta**: I risultati (se sicuri) vengono mostrati all'utente insieme a entrambe le analisi di sicurezza

## Usa Model Context Protocol con i servizi di calcolo

Questo progetto mostra come usare Model Context Protocol (MCP) per chiamare i servizi MCP di calcolo da LangChain4j. L'implementazione usa un server MCP locale in esecuzione sulla porta 8080 per fornire operazioni di calcolo.

### Configura Azure Content Safety

Prima di usare le funzionalità di sicurezza dei contenuti, devi creare una risorsa del servizio Azure Content Safety:

1. Accedi al [Azure Portal](https://portal.azure.com)
2. Fai clic su «Crea una risorsa» e cerca «Content Safety»
3. Seleziona «Content Safety» e fai clic su «Crea»
4. Inserisci un nome univoco per la risorsa
5. Seleziona la sottoscrizione e il gruppo di risorse (oppure creane uno nuovo)
6. Scegli una regione supportata (consulta [la disponibilità delle regioni](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) per i dettagli)
7. Seleziona un piano tariffario appropriato
8. Fai clic su «Crea» per distribuire la risorsa
9. Una volta completata la distribuzione, fai clic su «Vai alla risorsa»
10. Nel riquadro a sinistra, in «Gestione risorse», seleziona «Chiavi ed endpoint»
11. Copia una delle chiavi e l'URL dell'endpoint da usare nel passaggio successivo

### Configura le variabili d'ambiente

Imposta l'endpoint del modello Microsoft Foundry, la chiave API e il nome della distribuzione esistente
nel terminale da cui avvierai l'app. L'esempio seguente
è per PowerShell; sostituisci localmente i segnaposto e non eseguire mai il commit delle chiavi:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

In una shell POSIX, usa `export` invece:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Per le funzionalità di sicurezza dei contenuti, imposta:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

L'applicazione richiede credenziali valide. Se mancano le impostazioni di Content Safety,
vengono usati valori segnaposto che non consentono l'autenticazione; anche un endpoint del modello mancante
impedisce l'avvio. Non incollare segreti nei prompt né
condividere output del terminale che li contenga.

### Avvia il server MCP della calcolatrice

In un terminale separato, segui le
[istruzioni del server Java della calcolatrice](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
per compilare ed eseguire il server su localhost:8080. Lascialo in esecuzione mentre usi
l'app. Il client si connette a `http://127.0.0.1:8080/mcp` tramite Streamable
HTTP.

## Descrizione del progetto

Questo progetto mostra l'integrazione di Model Context Protocol (MCP) con LangChain4j per chiamare servizi di calcolo. Le funzionalità principali includono:

- Uso di MCP per connettersi a un servizio di calcolo per operazioni matematiche di base
- Controllo di sicurezza dei contenuti a doppio livello sia sui prompt degli utenti sia sulle risposte del bot
- Integrazione con un modello Microsoft Foundry distribuito tramite LangChain4j
- Uso del trasporto Streamable HTTP per MCP (LangChain4j `StreamableHttpMcpTransport`)
- Realizzato con Java 25 LTS, Spring Boot 4.1.2 e LangChain4j 1.24.1

## Compilazione e test

```powershell
mvn clean verify
```

Esegui questo comando da `04-PracticalImplementation/samples/java/containerapp` e
aspettati che Maven `BUILD SUCCESS`. Se Maven o Java non vengono trovati, controlla le
versioni installate e il terminale `PATH`; se i download delle dipendenze non riescono, controlla
la connessione al registro e riprova dopo aver diagnosticato l'errore.

I test offline avviano un server di test locale e verificano che il client MCP possa
individuare, elencare e chiamare strumenti usando la versione e le intestazioni HTTP richieste.
Altri test sostituiscono il modello e i servizi Content Safety con simulazioni di test,
così da poter verificare il controllo di input e output senza Azure. L'elenco degli strumenti
della calcolatrice è fisso; il client non si iscrive alle modifiche dell'elenco degli strumenti.

Microsoft Entra ID è il servizio Microsoft per la gestione di identità e accessi.
Le chiamate in tempo reale a Content Safety, ai modelli Microsoft Foundry, a Entra ID e la
distribuzione Azure richiedono credenziali separate e devono essere verificate separatamente.
L'applicazione web si collega a `127.0.0.1` per impostazione predefinita; esamina l'autenticazione e le
protezioni HTTP prima di renderla accessibile oltre il tuo computer.

## Integrazione con Content Safety

Il progetto controlla sia gli input degli utenti sia le risposte del sistema:

1. **Controllo degli input**: Tutti i prompt degli utenti vengono analizzati per individuare categorie di contenuti dannosi, come incitamento all'odio, violenza, autolesionismo e contenuti sessuali, prima dell'elaborazione.

2. **Controllo degli output**: Il sistema controlla le risposte generate tramite gli
   stessi filtri di sicurezza dei contenuti. L'analisi mostra il testo controllato,
   comprese le risposte segnalate.

I controlli riducono il rischio, ma non garantiscono che tutti i contenuti dannosi vengano
rilevati. Esamina le categorie e le soglie del servizio in base al tuo caso d'uso.

## Client web

L'applicazione include un'interfaccia web intuitiva che consente agli utenti di interagire con il sistema Content Safety Calculator:

### Funzionalità dell'interfaccia web

- Modulo semplice e intuitivo per inserire prompt di calcolo
- Convalida della sicurezza dei contenuti a doppio livello (di input e output)
- Feedback in tempo reale sulla sicurezza del prompt e della risposta
- Indicatori di sicurezza codificati a colori per facilitarne l'interpretazione
- Design pulito e adattabile, compatibile con diversi dispositivi
- Esempi di prompt sicuri per guidare gli utenti

### Usa il client web

1. Avvia l'applicazione:
   ```sh
   mvn spring-boot:run
   ```

2. Apri il browser e vai a `http://localhost:8087`

3. Inserisci un prompt di calcolo nell'area di testo fornita (ad es. «Calcola la somma di 24,5 e 17,3»)

4. Fai clic su «Invia» per elaborare la richiesta

5. Visualizza i risultati, che includeranno:
   - Analisi della sicurezza dei contenuti del prompt
   - Il risultato del calcolo (se il prompt era sicuro)
   - Analisi della sicurezza dei contenuti della risposta del bot
   - Eventuali avvisi di sicurezza se l'input o l'output è stato segnalato

Per l'esempio precedente, una risposta riuscita dovrebbe mostrare un risultato pari a `41.8`
e entrambe le analisi di sicurezza. La formulazione del modello può variare. Se l'avvio non riesce,
controlla le variabili d'ambiente e verifica che la calcolatrice sia in ascolto sulla
porta 8080. Se i controlli o le chiamate al modello non riescono, controlla l'endpoint,
la distribuzione, le credenziali e l'accesso al servizio; non pubblicare credenziali quando
condividi gli errori. Premi Ctrl+C in ogni terminale per arrestare entrambi i processi locali.
Al termine, elimina le risorse cloud create solo per questa esercitazione.

## Verifica e continua

**Verifica:** Il superamento del controllo dell'input significa che la risposta generata è sicura
o che l'utente è autorizzato a chiamare uno strumento? No. L'app controlla la
risposta separatamente e il controllo non concede autorizzazioni né garantisce la
sicurezza.

L'app controlla il prompt, chiama il modello e la calcolatrice per gli input accettati,
e controlla la risposta. L'esempio è una dimostrazione locale, non un
confine di sicurezza per la produzione.
Torna alla [esercitazione della lezione](../../../README.md#exercise) oppure continua con le
[procedure consigliate.](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->