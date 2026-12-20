# Verifiche del protocollo JavaScript e TypeScript

Questa lezione è incentrata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Cosa imparerai

Usa questo riferimento facoltativo di livello intermedio insieme a
[Test e debug](../../08-testing/README.md).
Fa parte della stima di 45–90 minuti di quella lezione, escluso il tempo di configurazione.
Eseguirai i test di esempio, poi verificherai che i server rispondano correttamente
a un client MCP reale.

## Prerequisiti

Completa il [primo server TypeScript](../../01-first-server/solution/typescript/README.md).
Per ripassare strumenti, risorse e prompt, consulta
[Concetti fondamentali](../../../01-CoreConcepts/README.md).
Usa Node.js 26.14.0 LTS e npm. I comandi qui sotto usano Bash (Git Bash su
Windows) dalla radice del repository. Leggi [Modulo 02](../../../02-Security/README.md)
prima di lavorare con gli esempi di autenticazione. I test non richiedono credenziali reali.

## Come funzionano le verifiche

Ogni esempio ha le proprie dipendenze. Il runner condiviso importa SDK 2.4.0
dall'esempio first-server invece di installarne un'altra copia. L'adapter Node
è alla versione 2.1.2; gli esempi che usano l'estensione MCP Apps fissano la versione 2.0.4.

## Passaggio 1: installa e compila

Installa i pacchetti esatti indicati in ogni lockfile prima di compilare. Anche il launcher padre
[MCP Apps](../../15-mcp-apps/README.md) compila `my-app` anche lui, quindi entrambi
devono prima avere i propri pacchetti. Esegui questo blocco in Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Passaggio 2: testa i singoli esempi

Esegui i test specifici degli esempi dalla radice del repository:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Passaggio 3: testa i server insieme

Esegui una sola volta la suite di protocollo condivisa, dalla radice del repository:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Cerca zero errori nel riepilogo finale dei test di Node. Se il runner segnala
un pacchetto SDK mancante oppure `build/index.js`, controlla quale esempio viene indicato
nel messaggio di errore. Completa entrambi i cicli del passaggio 1 prima di ripetere il passaggio 3.

Il runner avvia nove server che usano input e output standard (stdio),
tre destinazioni HTTP e un host di test per MCP Apps. I client usano la
`2026-07-28` revisione senza ripiegare su una versione precedente. Individuano le
funzionalità, elencano e chiamano gli strumenti e leggono risorse, modelli e prompt
quando disponibili. Altri controlli esaminano direttamente i messaggi: per esempio,
una versione non supportata restituisce `-32022` e una risorsa mancante restituisce `-32602`.

La stessa suite transpila ed esegue il vero
`02-client/client_example_typescript.ts`, oltre a eseguire il client
di base compilato.

I controlli HTTP coprono gli header di routing, i controlli locali di Host e Origin,
gli errori di autenticazione e i controlli del token descritti in
[Autenticazione semplice](../../11-simple-auth/README.md):
ambito, utente, emittente, destinatario e scadenza. Verificano anche l'
assenza di header di sessione del protocollo e confermano che non ci sia uno
stream GET autonomo.
L'esercizio JWT usa nomi di file forniti esplicitamente, non lo stato della connessione.
Il laboratorio JWT autonomo è un esercizio di firma dei token, non un server MCP.

I test del client del modello simulano il provider mentre eseguono il vero server
MCP. Non sono necessarie credenziali cloud, distribuzioni né servizi a pagamento.
Il rendering nel browser, le chiamate live al provider, le integrazioni con editor esterni e la
distribuzione/cloud in container richiedono verifiche separate.

## Inspector

Usa Inspector 2.18.0 con `--protocol-era modern`. Se un registry restituisce 404
per questa versione, compila la
[versione ufficiale](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
invece di sostituirla con un pacchetto precedente. I test dell'SDK non sono esecuzioni di Inspector.

Inspector semplifica l'output visualizzato. I test condivisi verificano anche i
campi nei messaggi di protocollo originali.

## Verifica la tua comprensione

Un test del client del modello superato significa che il tuo provider live è configurato?
No. La risposta del modello è simulata; il client chiama comunque un vero server
MCP locale.

## Riepilogo e passaggio successivo

I test mirati verificano i singoli esempi. La suite condivisa controlla i
messaggi che client e server si scambiano. Torna a
[Test e debug](../../08-testing/README.md) per pianificare il tuo test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->