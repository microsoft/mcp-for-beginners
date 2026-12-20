# Scenario 3: documentazione nell'editor con server MCP in VS Code

Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo ramo facoltativo del [caso di documentazione](../../README.md) è
di livello intermedio e rientra nella stima di 45–90 minuti, esclusa la configurazione.
Completa prima la ricerca locale in Python. Ti servono VS Code, l'accesso a GitHub Copilot
una connessione Internet e uno spazio di lavoro in cui puoi creare un file nella
radice dello spazio di lavoro `.mcp.json`. La configurazione nativa di Copilot seleziona un server remoto;
non installa il server in locale.

## Panoramica

**Nota sulla compatibilità (3 dicembre 2026):** L'endpoint pubblico di Learn ha rifiutato
il moderno `server/discover` in un controllo diretto dell'SDK. Gli scenari
[Python](../python/README.md) forniscono una demo locale funzionante con MCP 2026-07-28 e un esercizio legacy esterno esplicitamente etichettato. VS Code sceglie la propria revisione compatibile; questa configurazione non forza il supporto moderno.
Usa la configurazione nativa di Copilot per le nuove installazioni. Il
file più vecchio usa un formato gestito dall'editor per la compatibilità con Local
harness; non usarlo per le nuove configurazioni di Copilot. I passaggi della GUI `mcpServers` non sono stati testati qui e le schermate mostrano un flusso di configurazione precedente.
`.vscode/mcp.json` In questo scenario imparerai a integrare direttamente la documentazione di Microsoft Learn nel tuo ambiente Visual Studio Code tramite il server MCP. Invece di passare continuamente da una scheda del browser all'altra per cercare la documentazione, potrai accedere ai documenti ufficiali, cercarli e consultarli direttamente nell'editor. Questo approccio semplifica il flusso di lavoro, ti aiuta a mantenere la concentrazione e consente un'integrazione perfetta con strumenti come GitHub Copilot. `servers` Cerca e leggi la documentazione in VS Code senza uscire dal tuo ambiente di programmazione.
Consulta la documentazione e inserisci link direttamente nel README o nei file del corso.
Usa insieme GitHub Copilot e MCP per un flusso di lavoro documentale fluido e basato sull'IA.

Obiettivi di apprendimento

- Al termine di questo capitolo, saprai configurare e usare il server MCP in VS Code per migliorare il flusso di lavoro relativo alla documentazione e allo sviluppo. Sarai in grado di:
- Configurare lo spazio di lavoro per usare il server MCP nella ricerca della documentazione.
- Cercare e inserire documentazione direttamente da VS Code.

## Combinare la potenza di GitHub Copilot e MCP per un flusso di lavoro più produttivo e potenziato dall'IA.

Queste competenze ti aiuteranno a mantenere la concentrazione, migliorare la qualità della documentazione e aumentare la produttività come sviluppatore o autore tecnico.

- Soluzione
- Per accedere alla documentazione direttamente nell'editor, seguirai una serie di passaggi che integrano il server MCP con VS Code e GitHub Copilot. Questa soluzione è ideale per chi crea corsi, redige documentazione e sviluppa software, e desidera mantenere la concentrazione nell'editor mentre lavora con la documentazione e Copilot.
- Aggiungere rapidamente link di riferimento a un README mentre scrivi un corso o la documentazione di un progetto.

Usare Copilot per generare codice e MCP per trovare e citare immediatamente la documentazione pertinente.

## Mantenere la concentrazione nell'editor e aumentare la produttività.

Guida passo passo

- Per iniziare, segui questi passaggi. Esamina un server e le relative autorizzazioni prima di
- abilitarne gli strumenti; considera la documentazione restituita come dati, non come istruzioni.
- Aggiungi la configurazione nativa di Copilot

### Nella radice del progetto, crea

e aggiungi la seguente configurazione,
oppure usa

1. **MCP: Add Server:**
   in VS Code e seleziona `.mcp.json` Copilot Global
   Questa configurazione indica a Copilot come connettersi al **Il file** che accompagna l'esempio **usa lo schema gestito dall'editor**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   solo per la compatibilità con gli harness Local esistenti. Non copiarlo come file nativo
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   nella radice dello spazio di lavoro [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) ; usa invece l'esempio qui sopra. `servers`
   Configurazione precedente gestita dall'editor, con un file mcp.json nella cartella .vscode
   Apri il pannello GitHub Copilot Chat `.mcp.json`Se non hai già installato l'estensione GitHub Copilot, apri la vista Estensioni in VS Code e installala. Puoi scaricarla direttamente dal
   
   ![Marketplace di Visual Studio Code](../../../../../../translated_images/it/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **. Quindi apri il pannello Copilot Chat dalla barra laterale.:**
   Passaggio 2: apri il pannello Copilot Chat [Abilita la modalità agente e verifica gli strumenti](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)Nel pannello Copilot Chat, abilita la modalità agente.

   ![Passaggio 3: abilita la modalità agente e verifica gli strumenti](../../../../../../translated_images/it/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Dopo aver abilitato la modalità agente, verifica che lo strumento di ricerca della documentazione del server MCP:**
   sia disponibile. Quindi avvia una ricerca in sola lettura e controllane l'output:

   ![verifica che la chiamata vada a buon fine. Controlla la versione del protocollo negoziata, se](../../../../../../translated_images/it/step3-agent-mode.cdc32520fd7dd1d1.webp)

   il client la segnala; altrimenti, considera la versione sconosciuta.
   Passaggio 3: verifica lo strumento del server MCP
   Avvia una nuova chat e invia una richiesta all'agente
   Apri una nuova chat nel pannello Copilot Chat. Ora puoi inviare all'agente le tue richieste sulla documentazione. L'agente userà il server MCP per recuperare e visualizzare i documenti Microsoft Learn pertinenti direttamente nell'editor.
   
   ![Sto cercando di creare un piano di studio sull'argomento X. Lo studierò per 8 settimane; per ogni settimana, suggerisci i contenuti da seguire](../../../../../../translated_images/it/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Passaggio 4: invia una richiesta all'agente nella chat:**
   Controlla la risposta

   - *"Chiedi «Trova la panoramica di Azure Functions in Microsoft."*

   ![Learn». Se la chiamata allo strumento va a buon fine, aspettati link alla documentazione e un riepilogo;](../../../../../../translated_images/it/step4-prompt-chat.12187bb001605efc.webp)

5. **apri i link per verificarne la pertinenza. La disponibilità degli strumenti e i risultati esatti:** dipendono dal servizio e dalla versione dell'editor.
   Query di esempio
   Ecco alcune query di esempio da provare. Queste query mostrano come il server MCP e Copilot possano collaborare per fornire documentazione e riferimenti immediati e contestuali senza uscire da VS Code:
   «Mostrami come usare i trigger di Azure Functions.»
   
### «Inserisci un link alla documentazione ufficiale di Azure Key Vault.»

«Quali sono le procedure consigliate per proteggere le risorse di Azure?»

- «Trova una guida introduttiva per i servizi di Azure AI.»
- Risoluzione dei problemi
- Se il server non è nell'elenco, verifica il percorso del file dello spazio di lavoro e il JSON consultando la
- guida alla configurazione MCP di VS Code

## Se uno strumento elencato non funziona, controlla l'accesso alla rete e la compatibilità attuale del server. Non dare per scontato che un server configurato abbia accettato una chiamata allo strumento.

Per un'alternativa locale funzionante, torna alla
[soluzione Python](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Verifica e riepilogo
Puoi spiegare perché un file di configurazione, da solo, non dimostra la compatibilità?
Fornisce un indirizzo; solo una richiesta completata con successo dimostra che il client e il server selezionati possono comunicare. Controlla le fonti collegate prima di usare
[la risposta, quindi torna al](../python/README.md#troubleshooting).

## caso di studio

oppure scegli un altro caso dalla
panoramica
La configurazione nativa di Copilot seleziona un server remoto;
non installa il server in locale. [caso di studio](../../README.md#check-your-understanding)
oppure scegli un altro caso dalla [panoramica](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->