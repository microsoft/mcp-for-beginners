# .NET sample: agente ospitato con Foundry Toolbox

**Opzionale – cloud necessario.** Questo esempio fa parte della
[lezione 5.18](../README.md), che è al di fuori del percorso gratuito per principianti.

> [!WARNING]
> **Richiede Azure (risorse a pagamento).** Serve un abbonamento Azure, un
> progetto Microsoft Foundry con una toolbox e un modello distribuito. Queste
> risorse possono avere un costo finché esistono. Segui le istruzioni di
> [Pulizia](#clean-up) al termine.

<!-- Separate callouts. -->

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nota sull'endpoint ospitato:** Questo obiettivo si applica al codice locale di questo corso
e agli strumenti, non all'endpoint Foundry Toolbox ospitato. Questo esempio non
certifica quale revisione MCP utilizzi tale endpoint. Leggi la nota nella
[lezione 5.18](../README.md) prima di fare affidamento su qualsiasi `2026-07-28` comportamento e
segui i progressi in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Contenuto

| Progetto | Scopo |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agente ospitato su `http://localhost:8088`. Ottiene gli strumenti da una toolbox con `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Invia una domanda all'agente e ti chiede conferma prima di eseguire qualsiasi strumento che richieda approvazione. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Il controllo dell'approvazione. Nessuna dipendenza da pacchetti, quindi è facile da testare. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Test rapidi offline del controllo dell'approvazione. Non serve Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Modello per le impostazioni. Copialo in `.env`; non eseguire mai il commit di `.env`. |

`HostedAgent` usa `Microsoft.Agents.AI.Foundry` e
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, che sono
pacchetti prerelease.

## Prerequisiti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Un abbonamento Azure, un progetto Foundry, un modello di chat distribuito e una
  toolbox. Per la demo dell'approvazione, contrassegna uno strumento della toolbox come
  `require_approval=always`. Vedi
  [Recuperare l'endpoint della toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- L' [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  con una sessione autenticata con `az login`, con accesso al progetto.

## Configurazione

Esegui questi comandi da questa `dotnet` cartella:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Modifica `.env` e imposta:

- `FOUNDRY_PROJECT_ENDPOINT`: l'endpoint del progetto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: il nome della distribuzione del modello.
- `TOOLBOX_NAME`: il nome della toolbox.

L'agente si arresta con un errore se manca uno qualsiasi di questi valori. `AddFoundryToolboxes`
si connette all'endpoint consumer della toolbox, quindi questo esempio utilizza sempre la
versione predefinita della toolbox. Per usare una nuova versione, promuovila; vedi
[Fissare una versione della toolbox](../README.md#pin-a-toolbox-version).

## Eseguire i test offline

```bash
dotnet run --project tests
```

L'esecuzione stampa `PASS` per ogni controllo e termina con un codice diverso da zero se uno qualsiasi dei
controlli non riesce.

## Eseguire l'agente e il client

1. Avvia l'agente ospitato in un terminale:

   ```bash
   dotnet run --project HostedAgent
   ```

2. In un secondo terminale, poni una domanda che richieda lo strumento soggetto alla tua approvazione:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Quando l'agente vuole usare uno strumento che richiede approvazione, il client mostra il
   nome e gli argomenti dello strumento e chiede `Approve this MCP tool call? (y/N):`. Digita `n`
   (oppure premi Invio) e verifica che lo strumento non venga eseguito. Avvia di nuovo il client
   e digita `y` per consentirne l'esecuzione.

Se reindirizzi l'input al client, questo rifiuta ogni richiesta di approvazione
senza chiedere. Il client non invia mai `"store": false`, perché l'host deve avere
uno stato memorizzato per associare la tua risposta alla sua richiesta. Vedi
[L'approvazione spetta al tuo codice](../README.md#approval-is-your-codes-job).

## Pulizia

1. Arresta l'agente con Ctrl+C ed elimina `.env`.
2. Elimina la toolbox e tutte le altre risorse che hai creato. Segui le istruzioni di
   [Pulizia al termine](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->