# Sicurezza MCP avanzata con Azure Content Safety

Questa lezione si basa sulla [specifica MCP 2026-07-28][mcp-spec].
Applica gli attuali [requisiti di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e le [best practice di sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
prima di aggiungere l'ispezione dei contenuti. Il filtraggio dei contenuti è un livello di difesa,
non una prova che un'operazione sia autorizzata o che l'output dello strumento sia sicuro.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Livello:** Concetto da principiante a intermedio. **Tempo stimato:** 20 minuti,
esclusa la configurazione.

**Prerequisiti:** Completa prima la [lezione sulla sicurezza](./README.md) . Un
**tentativo di jailbreak** cerca di indurre un sistema di IA a ignorare le proprie protezioni.
L'ispezione dei contenuti verifica la presenza di rischi nel testo; non stabilisce se chi effettua la chiamata
dispone delle autorizzazioni necessarie. Per questo concetto non servono un account Azure né un'implementazione.

## Obiettivi di apprendimento

Dopo aver letto questo concetto, sarai in grado di:

- Descrivere come l'ispezione dei contenuti può aiutare a individuare testi rischiosi.
- Spiegare perché un esito positivo dell'ispezione non sostituisce l'autorizzazione.

Per JWT e MRTR, consulta i [termini avanzati](./README.md#terms-for-the-advanced-references).

> **Rischio MCP affrontato secondo OWASP**: [MCP06 - Sovversione del flusso di intenti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety offre diversi strumenti efficaci che possono migliorare la sicurezza delle tue implementazioni MCP. Per un'esperienza pratica di implementazione, consulta il [Workshop del Summit sulla sicurezza MCP (Sherpa)](https://azure-samples.github.io/sherpa/) Campo 3: I/O Sicurezza.

## Prompt Shields

Prompt Shields di Microsoft per l'IA aiuta a rilevare i tentativi diretti e indiretti di iniezione di prompt
tramite:

1. **Rilevamento avanzato**: Usa l'apprendimento automatico per identificare istruzioni dannose incorporate nei contenuti.
2. **Evidenziazione**: Trasforma il testo di input per aiutare i sistemi di IA a distinguere tra istruzioni valide e input esterni.
3. **Delimitatori e marcatura dei dati**: Segna i confini tra dati attendibili e non attendibili.
4. **Integrazione di Content Safety**: Funziona con Azure AI Content Safety per rilevare tentativi di jailbreak e contenuti dannosi.
5. **Aggiornamenti continui**: Microsoft aggiorna regolarmente i meccanismi di protezione contro le minacce emergenti.

## Implementazione di Azure Content Safety con MCP

Un'applicazione può combinare diversi controlli:
- Analizzare gli input prima dell'elaborazione
- Convalidare gli output prima di restituirli
- Usare blocklist per schemi dannosi noti
- Sfruttare i modelli di sicurezza dei contenuti di Azure, aggiornati continuamente

## Preservare i confini delle richieste e della fiducia

Autorizza ogni richiesta in modo indipendente. Convalida i `_meta` campi
e gli header HTTP `MCP-Protocol-Version`, `Mcp-Method`, nonché gli `Mcp-Name`
header applicabili prima dell'invio. Non esistono handshake MCP né sessioni di protocollo.
Usa `server/discover`, argomenti espliciti dello strumento e stato associato all'entità
handle come descritto nell' [elenco di controllo del modulo](./README.md#secure-the-current-request-model).

Considera i documenti recuperati e l'output dello strumento come dati non attendibili anche dopo che un
classificatore li ha accettati. Limita le autorizzazioni degli strumenti, blocca l'accesso al file system
e richiedi l'approvazione per le azioni sensibili. Un rilevatore può non individuare un'iniezione;
non deve mai concedere nuove autorizzazioni né sostituire la convalida dell'ambito/JWT.
I tentativi MRTR richiedono una nuova autorizzazione e nuovi controlli dei contenuti.

## Verifica la tua comprensione

Un chiamante autorizzato richiede un riepilogo di un documento recuperato. Un servizio di
ispezione dei contenuti non segnala il documento, ma questo contiene un'istruzione
che chiede di inviare altrove altri file. L'assistente dovrebbe inviarli?

**Risposta:** No. Un rilevatore può non individuare un attacco e un esito positivo non
concede l'autorizzazione a inviare file. Considera il documento non attendibile e autorizza separatamente
l'azione proposta; quando opportuno, chiedi anche un'approvazione.

## Risorse di Azure Content Safety

Per saperne di più sull'implementazione di Azure Content Safety con i tuoi server MCP, consulta queste risorse ufficiali:

1. [Documentazione di Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Documentazione ufficiale di Azure Content Safety.
2. [Documentazione di Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Scopri come prevenire gli attacchi di iniezione di prompt.
3. [Riferimento API di Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Riferimento API dettagliato per implementare Content Safety.
4. [Guida introduttiva: Azure Content Safety con C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Guida rapida all'implementazione con C#.
5. [Librerie client di Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Librerie client per vari linguaggi di programmazione.
6. [Rilevamento dei tentativi di jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Indicazioni specifiche per rilevare e prevenire i tentativi di jailbreak.
7. [Best practice di sicurezza per Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Indicazioni sulla difesa in profondità, inclusi il filtraggio dei contenuti e Prompt Shields.

Per un'implementazione più approfondita, consulta la nostra [guida all'implementazione di Azure Content Safety](./azure-content-safety-implementation.md).

## Conclusione

L'ispezione dei contenuti aiuta a individuare testi rischiosi, ma non trasforma contenuti non attendibili
in istruzioni autorizzate.

## Prossimi passi

- Precedente: [Lezione sulla sicurezza](./README.md)
- Prossimo facoltativo: [Schema di implementazione di Azure Content Safety](./azure-content-safety-implementation.md)
- Torna a: [Panoramica del modulo di sicurezza](./README.md)
- Prosegui con il percorso principale: [Autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->