# Scoprire non equivale a fidarsi in Python

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Convalida un elenco locale del registro, fissa le definizioni degli strumenti approvate da una persona
e mantieni l'output degli strumenti come dati citati. Consulta prima la [panoramica del laboratorio](../../README.md)
come primo passo.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS/Linux, attiva con `source .venv/bin/activate` invece. L'unico
elemento fissato è MCP SDK 2.3.0. Il controllo dello schema usa `jsonschema`, che l'SDK
installa già.

## Esegui

```powershell
python -W error client.py
```

Il client convalida i tre elenchi in `fixtures`, avvia `server.py` tramite
stdio tre volte e stampa un rapporto JSON. Confrontalo con l'
[output previsto](../../README.md#run-the-lab).

L'opzione è Beta ed è facoltativa. Ogni esecuzione avvia il fixture su una porta libera,
`127.0.0.1` poi lo arresta:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## File

| File | Scopo |
| --- | --- |
| `trust_gate.py` | Convalida dell'elenco, riconciliazione dei pacchetti, elenco consentito associato all'origine, hashing delle definizioni, controllo degli strumenti e output citato |
| `server.py` | Il `MCPServer` fixture. Eseguilo con `--variant trusted` oppure `--variant changed` tramite stdio. Per l'opzione, `loopback_http` lo serve su `127.0.0.1` con un AI Catalog e una Server Card. |
| `client.py` | La procedura guidata in tre esecuzioni |
| `server_card.py` | Recupero e convalida della card dell'opzione Beta e confronto con `server/discover` |
| `server_card_elective.py` | Esegue l'opzione per una variante della card |
| `skill_gate.py` | Il controllo lato host dell'opzione Skills: verifiche del manifest, approvazioni associate all'origine, letture verificate su richiesta e `allowed-tools` autorizzazioni |
| `fixtures/skills.json` | Tre snapshot registrati `skills/list` trusted, un file aggiunto e una descrizione modificata |
| `test_discover_vs_trust.py` | I 37 test offline |
| `fixtures/` | Un elenco valido, uno non valido, uno con namespace errato e i metadati locali del pacchetto con il relativo `mcp-name` marcatore |
| `schema/` | Gli schemi fissati del registro e della Server Card, le relative licenze e [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) con URL, commit e hash SHA-256 |

## Verifica

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Aspettati 37 test superati. Puoi anche eseguirli con
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

I test non usano la rete oltre `127.0.0.1` e non usano credenziali, e il fixture
non scrive mai da nessuna parte. La maggior parte si connette a un server in-process. I test dell'opzione
avviano il fixture HTTP su una porta loopback libera, e i test degli script documentati
eseguono `client.py` e `server_card_elective.py` come processi secondari con
gli avvisi trattati come errori.

| Classe di test | Cosa dimostra |
| --- | --- |
| `ListingTests` | L'elenco valido supera la verifica. Quello non valido non supera lo schema fissato, mentre quello con namespace errato non supera i controlli di namespace e titolarità. I namespace simili, le discrepanze tra pacchetti, i marcatori npm o OCI errati, gli intervalli di versioni e le modifiche ai byte dello schema vengono rifiutati. |
| `DiscoveryIsNotPermissionTests` | Uno strumento individuato non è invocabile finché non viene inserito nell'elenco consentito. `readOnlyHint` non concede l'approvazione. L'approvazione dipende dall'origine configurata, non da `serverInfo`. |
| `ToolPoisoningTests` | Una definizione invariata supera il controllo. Una descrizione modificata, un nuovo strumento o una modifica alle sole annotazioni vengono bloccati finché una persona non li approva. L'output modificato e il testo iniettato restano dati citati con la loro origine. |
| `ServerCardElectiveTests` | Opzione Beta: una card accurata corrisponde a `server/discover` e non concede nulla; una card con divergenze viene scartata a favore di `server/discover`, una card non valida non supera lo schema, l'HTTP semplice al di fuori del loopback viene rifiutato e una voce del catalogo deve contenere esattamente uno tra `url` o `data`. |
| `DocumentedScriptsTests` | Entrambi gli script vengono eseguiti con `-W error`, non scrivono nulla su stderr e stampano i risultati principali. |

Torna alla [panoramica del laboratorio](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->