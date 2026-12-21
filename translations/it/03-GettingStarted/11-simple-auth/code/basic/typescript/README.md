# Autenticazione locale con bearer

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server locale protetto da una credenziale bearer.

## Cosa imparerai

Invia un token didattico con una richiesta e osserva il rifiuto di un token non valido.

## Prerequisiti

Usa Node.js 26.14.0 LTS. Si tratta di una credenziale didattica locale, non di un server di
autorizzazione OAuth né di un'architettura di autenticazione per la produzione. Le distribuzioni remote
richiedono HTTPS e il flusso di autorizzazione previsto dalla specifica.
Consulta prima la [lezione sull'autenticazione](../../../README.md) .

## Configura ed esegui

Da questa directory, installa le dipendenze e compila l'esempio:

```sh
npm ci
npm run build
```

In PowerShell, genera un token didattico casuale e avvia il server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copia privatamente il token visualizzato; non inserirlo in un commit né condividere l'output del terminale.
In un secondo terminale PowerShell in questa directory, imposta
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` ed esegui
`npm run client`.
Il client con versione fissata individua il server e chiama `get-current-time`.
L'output elenca lo strumento e include l'ora UTC corrente; l'ora varia.
Il server si associa solo a `127.0.0.1:8000`, controlla Host e Origin e convalida
la credenziale bearer a ogni richiesta. Non crea una sessione MCP.

Modifica il valore di ambiente del client per verificare `401 Unauthorized`. Le credenziali
mancanti e quelle senza il `Bearer` prefisso vengono rifiutate anch'esse.

## Concetti

Una credenziale bearer concede l'accesso a chiunque la presenti. Mantienila privata.
Questo esempio confronta un token locale; non emette né convalida token OAuth.

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server sia ancora in esecuzione e che entrambi i
terminali usino lo stesso token e che la porta 8000 non sia occupata da un altro processo.

## Verifica la comprensione

Il token didattico è un'implementazione OAuth pronta per la produzione? No. Questo esempio
usa una credenziale bearer locale e non implementa un server di autorizzazione.

## Riepilogo

Il client invia un token didattico locale al server con ogni richiesta.

## Prossimi passi

Prosegui con la [soluzione di autenticazione](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->