# Implementare Azure Content Safety con MCP

Questa lezione è basata sulla [specifica MCP 2026-07-28][mcp-spec].
Applica gli attuali [requisiti di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e [le best practice ufficiali di sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Descrive un modello di integrazione, non un'implementazione eseguibile dell'SDK di Azure.
L'esempio di autorizzazione locale associato non distribuisce risorse Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Livello:** Riferimento di progettazione intermedio. **Tempo stimato:** 20 minuti,
esclusa la configurazione.

**Prerequisiti:** Leggi i [concetti di Azure Content Safety](./azure-content-safety.md)
e completa la [lezione sulla sicurezza](./README.md). **Il middleware** è codice che
viene eseguito nell'ambito dell'elaborazione delle richieste; un **classificatore** analizza i contenuti alla ricerca di
potenziali rischi. Il risultato di un classificatore non concede autorizzazioni. Consulta i
[termini avanzati](./README.md#terms-for-the-advanced-references) per OAuth
termini delle richieste. Questa pagina descrive dove inserire i controlli; non è un'implementazione eseguibile dell'SDK di
Azure. Per configurare il servizio, usa la guida introduttiva di Azure collegata.

## Obiettivi di apprendimento

Dopo aver letto questo riferimento di progettazione, sarai in grado di:

- Inserire l'ispezione dei contenuti e l'autorizzazione nel flusso delle richieste.
- Descrivere cosa fare quando un controllo di ispezione richiesto va in timeout.

> **Rischio MCP affrontato da OWASP**: [MCP06 - Sovversione del flusso di intenti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Per rafforzare la sicurezza di MCP contro la prompt injection, l'avvelenamento degli strumenti e altre vulnerabilità specifiche dell'IA, è altamente consigliato integrare Azure Content Safety. Questa guida all'implementazione è in linea con il [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrazione con il server MCP

Per integrare Azure Content Safety con il server MCP, aggiungi il filtro di sicurezza dei contenuti come middleware nella pipeline di elaborazione delle richieste:

1. Inizializza il filtro durante l'avvio del server.
2. Autentica ogni richiesta, convalida gli ambiti e gli argomenti e controlla i relativi
   `Host`, `Origin`, riservati `_meta`e intestazioni HTTP replicate.
3. Ispeziona i contenuti non attendibili prima di eseguire gli strumenti. Mantieni i permessi delle operazioni
   indipendenti dalla decisione del classificatore dei contenuti.
4. Ispeziona i contenuti in uscita prima di restituirli, compresi quelli ottenuti
   dagli strumenti a valle. Mantieni l' `resultType` involucro del protocollo.
5. Registra gli eventi di sicurezza con dati oscurati e invia avvisi in caso di violazioni delle policy, senza
   registrare token, dati personali o contenuti sensibili non elaborati.
6. In caso di errore durante l'ispezione, interrompi l'azione protetta e restituisci un
   errore esplicito. Non procedere mai come se il controllo di sicurezza fosse stato superato.

MCP `2026-07-28` non ha una stretta di mano di inizializzazione né una sessione di protocollo. Usa
`server/discover` e argomenti espliciti o handle associati al principal. Per
MRTR, autorizza nuovamente e ispeziona i contenuti a ogni nuovo tentativo; verifica l'elemento protetto
`requestState` prima di utilizzarlo. Consulta la
[lista di controllo del modello delle richieste](./README.md#secure-the-current-request-model).

L'ispezione dei contenuti può aiutare a individuare testi pericolosi o avversari, ma non può
garantire il rilevamento dell'avvelenamento degli strumenti, dell'esfiltrazione dei dati o di contenuti dannosi.
Usa controlli di integrità degli strumenti, controlli di accesso e gestione dell'output come
misure di difesa separate.

## Verificare un caso di errore

Supponiamo che il servizio di ispezione vada in timeout prima che uno strumento esegua un'azione
che, secondo la tua policy, deve essere sottoposta a ispezione. Interrompi l'azione e restituisci un
errore esplicito invece di considerare il timeout come un esito positivo. Riprova solo
dopo aver autorizzato una nuova richiesta e aver completato correttamente l'ispezione.

## Best practice per l'integrazione di Azure Content Safety

1. **Elenchi di blocco personalizzati**: Crea elenchi di blocco personalizzati specifici per i modelli di injection in MCP
2. **Regolazione della gravità**: Regola le soglie di gravità in base al tuo caso d'uso specifico e alla tua tolleranza al rischio
3. **Copertura completa**: Applica i controlli di sicurezza dei contenuti a tutti gli input e gli output
4. **Memorizzazione nella cache**: Usa come chiave per i risultati dell'ispezione il contenuto, la policy, la/versione del modello e la
   separazione tra tenant. Rispetta `ttlMs`/`cacheScope` per i risultati MCP; non riutilizzare
   contenuti memorizzati nella cache o decisioni di autorizzazione appartenenti a un altro principal.
5. **Comportamento in caso di errore**: Adotta un comportamento fail-closed per le operazioni che richiedono un'ispezione
   quando il servizio va in timeout o non è disponibile; restituisci un errore esplicito
6. **Feedback agli utenti**: Fornisci agli utenti un feedback chiaro quando i contenuti vengono bloccati per motivi di sicurezza
7. **Miglioramento continuo**: Aggiorna regolarmente gli elenchi di blocco e i modelli in base alle minacce emergenti

I classificatori non prevengono in modo affidabile ogni prompt injection. Considera i contenuti accettati
non attendibili, applica il principio del privilegio minimo, limita l'accesso al file system dopo
aver risolto i collegamenti simbolici e richiedi l'approvazione umana per le azioni sensibili.

## Risorse aggiuntive

### Linee guida di sicurezza MCP di OWASP
- [Guida alla sicurezza Azure per MCP di OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 completo con implementazioni per Azure
- [MCP06 - Prompt injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Modelli dettagliati per mitigare la prompt injection
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Il Camp 3: I/O Security pratico tratta la sicurezza dei contenuti

### Documentazione Azure
- [Panoramica di Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Documentazione di Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Guida introduttiva ad Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## In sintesi

Ispeziona i contenuti come livello separato e interrompi le azioni protette quando un'ispezione richiesta
non riesce. Continua ad autorizzare le richieste e a limitare l'accesso agli strumenti.

## Prossimi passi

- Precedente: [Concetti di Azure Content Safety](./azure-content-safety.md)
- Torna a: [Lezione sulla sicurezza](./README.md)
- Prosegui con il percorso principale: [Autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->