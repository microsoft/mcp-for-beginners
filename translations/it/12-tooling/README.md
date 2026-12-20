# Strumenti MCP

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## La fase finale: approfondisci

**Precedente:** [laboratori su database MCP e RAG](../11-MCPServerHandsOnLabs/README.md)

**Livello:** Intermedio. **Durata:** 20–40 minuti per esplorare questa panoramica e
le relative risorse, senza contare installazione, download e provisioning del cloud.

Usa questa fase finale facoltativa dopo i laboratori su database e RAG per collegare i server MCP
a un'applicazione host: il
programma che rende disponibili gli strumenti del server a un agente IA. Per gli esercizi qui non serve una
distribuzione Azure né un database in esecuzione.

Dovresti già conoscere client, server, strumenti e uso sicuro degli strumenti grazie ai
[concetti fondamentali](../01-CoreConcepts/README.md) e alla
[sicurezza](../02-Security/README.md). Se qualcuno di questi termini non ti è familiare,
consulta prima quei moduli.

## Scegli il prossimo passo

1. Segui [Usare i server MCP nell'app GitHub Copilot](./01-copilot-app/README.md)
   per collegare un server di documentazione pubblico e una calcolatrice locale, quindi esamina
   un risultato effettivo di uno strumento. La guida richiede 45–90 minuti, esclusa la configurazione.
2. Confronta il comportamento dell'host e del server con la specifica attuale. Una
   chiamata allo strumento riuscita da sola non dimostra quale revisione del protocollo è stata usata.
3. Utilizza le risorse seguenti per esplorare un server pertinente al tuo lavoro. Esamina
   il suo autore, le autorizzazioni e le indicazioni sulla sicurezza prima di connetterlo.

## Verifica la tua comprensione

Prima di continuare, spiega la differenza tra una risposta dell'IA e il risultato
di uno strumento. Una risposta può essere generata senza chiamare un server; un risultato di uno strumento
mostra una chiamata al server e i dati restituiti.

## Risorse MCP ufficiali

- 📘 [Documentazione MCP](https://modelcontextprotocol.io/) –
  Tutorial dettagliati e guide utente
- 📜 [Specifica MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Architettura del protocollo e riferimenti tecnici
- 🧑‍💻 [Organizzazione GitHub di MCP](https://github.com/modelcontextprotocol) –
  SDK open source, strumenti ed esempi di codice
- 🌐 [Comunità MCP](https://modelcontextprotocol.io/community/communication) –
  Partecipa alle discussioni e contribuisci alla comunità
- 🔒 [Guida alla sicurezza MCP per Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Best practice di sicurezza e misure di mitigazione dei rischi

## Comunità e supporto

### Ricevi assistenza

- **Discord di Azure AI**: [Unisciti per ricevere supporto da esperti](https://discord.com/invite/ByRwuEEgH4)
- **Comunità MCP**: [Partecipa alle discussioni più ampie su MCP](https://modelcontextprotocol.io/community/communication)

## Concludi il percorso

Dopo la guida, scegli un'attività che vuoi migliorare con MCP, individua gli
strumenti e i dati minimi necessari e controlla le relative autorizzazioni prima di connettere
un server. Torna alla [pagina iniziale del curriculum](../README.md) per ripassare un argomento o
condividere con la comunità qui sopra ciò che hai imparato.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->