# Imparare le claim JWT firmate

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Firma e verifica un token didattico locale senza avviare un server MCP.

## Cosa imparerai

Individuare le claim JWT comuni e spiegare cosa verifica una firma.

## Prerequisiti

Usa CPython **3.13.17** e **PyJWT[crypto]==2.15.1**.
Gli esempi MCP circostanti usano **mcp==2.3.0**; questo laboratorio sui prerequisiti non
espone un endpoint MCP.

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Su macOS o Linux, attiva l'ambiente con `source .venv/bin/activate`.
Il programma genera una chiave RSA effimera, firma un JWT RS256 valido per cinque minuti
e verifica la firma, l'emittente, il pubblico e la scadenza prima di stampare le claim.
La chiave e il token non vengono salvati su disco.

L'output è un dizionario Python contenente `iss` (emittente), `aud` (destinazione
pubblico), `sub` (soggetto), `client_id`, `scope`, `iat` (ora di emissione), e
`exp` (scadenza). Gli orari cambiano a ogni esecuzione.

## Cosa impari

I JSON Web Token (JWT) contengono claim: dichiarazioni come chi ha emesso un token e
a chi è destinato. RS256 è un algoritmo di firma che usa una chiave privata
per firmare e una chiave pubblica per verificare. JWKS è un insieme pubblicato di chiavi pubbliche che
un verificatore può usare per controllare le firme.

La firma dei JWT dimostra l'integrità, non un accesso OAuth o un server di autorizzazione.
La chiave generata dall'esempio serve solo a scopo didattico; non usare questo laboratorio
per creare token destinati al server protetto.
Il [server MCP di base](../../basic/python/README.md) si affida invece a un
JWKS di un emittente esterno e richiede un token di accesso associato a una risorsa.

Esegui i [test Python condivisi](../../../../tests/python/README.md) dalla
directory principale del repository per il laboratorio e per i casi di errore del verificatore HTTP reale.
In questo laboratorio non sono implementati l'accesso interattivo e PKCE.

Riferimento: [utilizzo di PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Risoluzione dei problemi

Se Python non riesce a importare `jwt` o `cryptography`, attiva l'ambiente virtuale
e riesegui `python -m pip install -r requirements.txt` da questa directory.

## Verifica la tua comprensione

La firma di un JWT implementa l'accesso OAuth? No. La firma dimostra l'integrità;
l'accesso e l'autorizzazione richiedono meccanismi aggiuntivi.

## Riepilogo

Una firma JWT protegge le claim da modifiche non rilevate; non
implementa l'accesso.

## Prossimi passi

Prosegui con il [server MCP di base](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->