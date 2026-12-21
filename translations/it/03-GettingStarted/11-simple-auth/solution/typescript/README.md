# Autorizzazione JWT locale

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server locale che verifica un token didattico firmato e il relativo ambito.

## Cosa imparerai

Genera un token, chiama uno strumento protetto e prova un ambito rifiutato.

## Prerequisiti

Usa Node.js 26.14.0 LTS. Questo esercizio locale con HS256 insegna la convalida dei token e i
controlli dell'ambito, non OAuth per la produzione. Non esporlo pubblicamente né riutilizzare i suoi
token didattici.
Consulta prima la [lezione sull'autenticazione](../../README.md) .

## Configurazione ed esecuzione

Da questa directory, installa le dipendenze ed esegui la build:

```sh
npm ci
npm run build
```

Genera un segreto di firma in PowerShell, quindi crea un token di breve durata:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Il generatore salva il token nel file ignorato `.env.token` senza
stamparlo né modificare `.env`. La generazione di un altro token sostituisce `.env.token`.
Non condividere il token né eseguire il commit del file. Limita l'accesso al file usando le autorizzazioni del sistema operativo.
Il token scade dopo un'ora.
Nei sistemi POSIX, il generatore imposta autorizzazioni riservate al proprietario prima della scrittura,
anche quando sostituisce un file esistente. Su Windows, configura autonomamente l'ACL del file;
i bit di modalità POSIX non forniscono la protezione ACL di Windows.
In un secondo terminale in questa directory, esegui `npm run client`. Il client legge
questo token e fissa `2026-07-28`;
il server verifica HS256, la scadenza, l'emittente, il pubblico, l'utente e l' `User.Read` ambito
a ogni richiesta. Imposta lo stesso `JWT_SECRET` quando riavvii il server.

Il server si associa a `127.0.0.1:8000/mcp`, rifiuta i valori Host non attendibili/valori Origin,
e non mantiene trasporti di sessione. `process-files` riceve esplicitamente l'elenco dei file
anziché mantenere uno stato nascosto per sessione. Il client
segnala `Files processed: 3`: l'esempio conta i nomi forniti; non
legge quei file. In `src/server.ts`modifica l'ambito richiesto da `User.Read`
a `User.Write`, esegui nuovamente la build e riavvia per osservare un `403`. Ripristina l'
ambito originale ed esegui nuovamente la build al termine.

## Concetti

Un JSON Web Token (JWT) contiene attestazioni come l'emittente e il pubblico.
HS256 firma il token usando un segreto condiviso; un ambito identifica un'autorizzazione.
Questo esercizio locale non è un server di autorizzazione OAuth.

## Risoluzione dei problemi

Se il client o lo script di verifica del token segnala `Run npm run generate first`,
esegui `npm run generate` da questa directory per creare `.env.token`, quindi riprova.

Se il client riceve `401`, genera un nuovo token con lo stesso `JWT_SECRET`
usato dal server in esecuzione. Se la connessione viene rifiutata, verifica che il server sia
in esecuzione.

## Esegui i test di regressione

Esegui `npm test` da questa directory per i test di regressione della generazione del token e del relativo file
. Anche la suite di convalida JavaScript condivisa esegue questi test.
Il test delle autorizzazioni POSIX viene ignorato su Windows e non convalida le ACL di Windows.

## Verifica la tua comprensione

Una firma valida da sola concede l'accesso? No. Questo server verifica anche
le attestazioni del token e l'ambito richiesto.

## Riepilogo

Il server verifica la firma del token, le attestazioni e l'ambito richiesto.

## Prossimi passi

Continua con [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->