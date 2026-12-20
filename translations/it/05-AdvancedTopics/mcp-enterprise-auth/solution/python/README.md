# Autenticazione aziendale in Python

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui la delega utente, l'estensione delle credenziali client e l'autorizzazione gestita dall'azienda
con un IdP locale, un server di autorizzazione MCP locale e due
server MCP locali. Leggi prima la [panoramica della lezione](../../README.md) .

> [!CAUTION]
> Questi sono esempi didattici, non codice per la produzione. Firmano i token con
> chiavi ES256 temporanee generate in memoria, usano un orologio fisso e instradano
> le richieste «HTTP» tramite chiamate a funzione. Non pubblicano un JWKS, non ruotano
> le chiavi, non archiviano in modo sicuro i segreti e non aprono socket. Negli ambienti reali, usa il tuo provider di identità e
> il supporto OAuth dell'SDK MCP.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS/Linux, attiva con `source .venv/bin/activate` invece.
L'unico vincolo di versione è MCP SDK 2.3.0. Installa anche PyJWT e `cryptography`, che
gli esempi usano per firmare i token. Per eseguire i test con pytest, installa anche
`"pytest>=9.2.0,<10"`. Funziona anche il runner `unittest` della libreria standard.

## Esegui

```powershell
python -W error demo.py
```

La demo esegue otto scenari e stampa un unico report JSON. Il report non
contiene mai un token. Confrontalo con l'
[output previsto](../../README.md#expected-output).

Per rigenerare le trascrizioni HTTP in `../../transcripts`, esegui:

```powershell
python -W error demo.py --write-transcripts
```

Un test confronta le trascrizioni salvate con l'output appena generato: rigenerale
ogni volta che modifichi un esempio.

## Verifica

```powershell
python -W error -m pytest -q
```

Oppure, senza pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Aspettati 33 test superati. Non richiedono la rete: un test disabilita i socket ed
esegue tutti gli scenari. Ogni test termina con un audit che verifica ogni token emesso o
accettato rispetto ai limiti ricavati dalla configurazione, così un flusso che amplia
l'accesso fa fallire il test che lo ha eseguito. Vedi
[Verifica il comportamento](../../README.md#verify-the-behavior) per sapere a quali test è associato
ogni criterio.

## Contenuto di questa directory

| File | Funzione |
| --- | --- |
| `idp.py` | IdP aziendale. Autentica gli utenti, quindi scambia un ID token con un ID-JAG (RFC 8693) in base ai criteri dei gruppi. |
| `authorization_server.py` | Server di autorizzazione MCP con un issuer che include un percorso. Supporta `authorization_code` con PKCE, `refresh_token`, `client_credentials`, e il grant JWT bearer per gli ID-JAG. Rifiuta i token di aggiornamento, a meno che non siano configurati. |
| `resource_server.py` | Livello HTTP del server MCP. Verifica `typ`, `iss`, `aud`, lo scope e le `Mcp-Method` e `Mcp-Name` intestazioni, e fornisce i metadati delle risorse protette. |
| `discovery.py` | Costruisce gli URL dei metadati nell'ordine SEP-2351 e verifica i metadati `issuer`. |
| `client.py` | I tre client: delega utente, servizio e agente EMA. Include anche il controllo RFC 9207, la negoziazione dell'estensione, il fallback e le credenziali associate all'issuer. |
| `world.py` | Collega i componenti in un unico ambiente in memoria, instrada le richieste in base all'host e al percorso e rifiuta gli host che non gestisce. |
| `tokens.py` | Helper didattici per firmare e verificare JWT. |
| `wire.py` | Tipi di richiesta e risposta simili a HTTP. |
| `asgi.py` | Un adattatore ASGI che consente ai provider OAuth dell'SDK MCP di chiamare gli esempi all'interno del processo. |
| `demo.py` | Esegue gli scenari, stampa il report e genera le trascrizioni. |
| `test_enterprise_auth.py` | I test. |

## Prova un'impostazione diversa per l'esempio

`world.build_world()` accetta argomenti con nome che modificano una sola impostazione alla volta.
Per esempio, disattiva il profilo ID-JAG nei metadati del server di autorizzazione
e assegna un client di fallback all'agente EMA. Da questa directory:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Output previsto:

```text
200 ['fallback:authorization_code']
```

Senza `fallback=`, l'agente genera un errore `ExtensionUnavailable` prima di inviare
qualsiasi richiesta di token. Per le altre impostazioni, leggi `build_world` in `world.py` , ad esempio
come `metadata_location`, `issue_refresh_tokens`, `include_iss`, e
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->