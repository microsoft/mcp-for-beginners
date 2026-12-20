# Lab 4: automatizzare un flusso di lavoro con GitHub e VS Code

Crea strumenti MCP che clonano un repository GitHub esplicitamente autorizzato e aprono
la cartella risultante in VS Code con MCP SDK **2.3.0**.
Questa lezione è basata su [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Livello:** Intermedio. **Durata:** 45–90 minuti, esclusi configurazione, download,
e provisioning del cloud.

## Obiettivi di apprendimento

- Distinguere l'intento del modello dall'autorizzazione dell'operatore.
- Limitare l'accesso al file system e ai processi prima di aggiungere strumenti a un agente.
- Restituire risultati tipizzati ed errori di esecuzione espliciti.
- Testare gli strumenti con effetti collaterali tramite route MCP reali e fixture isolate.
- Distinguere il codice didattico locale da un servizio di produzione autenticato.

## Prerequisiti

Completa [Labs 1-3](../README.md#learning-path). Installa CPython **3.13.17**
e Git. Per avviare l'editor è inoltre necessario VS Code o VS Code
Insiders e l'approvazione esplicita dell'operatore. Per il debugging è facoltativo debugpy
**1.8.22** e [Inspector **2.18.0**](../inspector/README.md).
Per i test non è necessario alcun abbonamento a un modello.

## Progettare gli strumenti

Leggi [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Fornisce
`git_clone_repo` e `open_in_vscode`; lo strumento meteo copiato è stato rimosso.
Gli strumenti restituiscono modelli Pydantic, così i client ricevono un output leggibile dalle macchine.

L'operatore (la persona che esegue il server) configura una directory dedicata già esistente
`MCP_WORKSPACE`. Una allowlist è un insieme esplicito di valori consentiti.
Ogni cartella richiesta deve trovarsi, dopo la risoluzione rigorosa, al suo interno. La clonazione inoltre
richiede un URL HTTPS GitHub esatto in `MCP_ALLOWED_REPOSITORIES`.
Le destinazioni esistenti vengono rifiutate. Il processo Git non esegue la ricorsione nei sottomoduli
e ha un timeout limitato. Non viene usata alcuna shell.

L'apertura di un progetto è un effetto collaterale distinto. Richiedi `MCP_ALLOW_EDITOR=1`
e un eseguibile nativo attendibile in `MCP_VSCODE_EXE` o
`MCP_VSCODE_INSIDERS_EXE`. Gli strumenti non trasformano un percorso fornito dal modello in
un comando shell e non si affidano alle associazioni di file di Windows.

Un'annotazione come `destructiveHint: false` è un metadato descrittivo, non
un'autorizzazione. Un'installazione autenticata richiede comunque autorizzazioni per utente
e una procedura di conferma prima di clonare o avviare un editor.

## Eseguire l'esempio

Segui [le istruzioni e i comandi esatti dell'esempio](code/github_mcp_server/README.md).
Per impostazione predefinita, l'individuazione funziona, ma entrambi gli strumenti rifiutano gli effetti collaterali. Mantieni questa
impostazione predefinita mentre esplori gli schemi e i risultati degli errori in Inspector.
Prova `git_clone_repo` con un URL HTTPS GitHub e una nuova cartella relativa
senza configurare una allowlist. Aspettati un errore che indica che il repository non è
in `MCP_ALLOWED_REPOSITORIES`; la clonazione non dovrebbe avviarsi.

Per Agent Builder desktop o la modalità agente di Copilot, aggiungi manualmente l'endpoint
Streamable HTTP locale oppure configura il processo stdio. Usa solo una versione dell'host
che supporti il protocollo di destinazione e autorizza solo gli strumenti previsti.
Scegli un modello disponibile nel tuo account; non fare affidamento sul nome di un modello
del vecchio workshop.

Dopo che l'operatore ha configurato l'area di lavoro, la allowlist dei repository e l'editor,
un esempio di prompt è:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

I prompt degli strumenti non sostituiscono la conferma imposta dall'host. Non fornire
credenziali né eseguire questo prompt su un repository reale durante la convalida
automatizzata.

## Eseguire test senza modifiche esterne

Dall'ambiente di convalida della [directory radice del modulo](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Il test Git crea e clona un repository locale temporaneo. Sostituisce solo
la sorgente GitHub remota, quindi le operazioni effettive di Git e del file system vengono eseguite
all'interno della fixture. Il test dell'editor acquisisce l'invocazione esatta del processo nativo
senza aprire un'applicazione. I casi di destinazione ripetuta, URL non valido, uscita dal percorso,
permessi e timeout restituiscono errori espliciti tramite MCP.

Questi test non dimostrano che una clonazione GitHub reale o una GUI desktop funzionino. Esegui tali
verifiche solo con un'autorizzazione distinta, in una directory dedicata. Consulta il
[confine di produzione](../README.md#connect-and-deploy-safely) prima di distribuire
qualsiasi servizio che avvii processi.

## Verifiche e risoluzione dei problemi

Perché il prompt di esempio non costituisce un'autorizzazione sufficiente? Il modello può richiedere
uno strumento, ma il server impone l'area di lavoro, la allowlist degli URL e l'impostazione
dell'editor; anche un host di produzione richiede una conferma specifica dell'utente. Se una chiamata
viene rifiutata dopo l'approvazione, controlla l'URL esatto, l'area di lavoro esistente e la
cartella relativa seguendo le [istruzioni dell'esempio](code/github_mcp_server/README.md#troubleshooting).

## Risultati del workshop

Hai sperimentato la selezione dei modelli, l'individuazione moderna degli strumenti, l'automazione del browser,
le funzionalità meteo tipizzate e gli strumenti per flussi di lavoro consapevoli delle autorizzazioni.
Precedente: [Lab 3: creare ed eseguire il debug di un server meteo](../lab3/README.md).
Continua con
[Modulo 11](../../11-MCPServerHandsOnLabs/README.md), oppure consulta la
[panoramica del Modulo 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->