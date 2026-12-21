# Test e debug

Questa lezione è incentrata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Stima della pianificazione:** 45–90 minuti, esclusa la configurazione.
**Prerequisito:** [Inspector](../13-mcp-inspector/README.md) e la fase di sicurezza
descritta in [il percorso di apprendimento](../README.md#your-learning-path).

**Percorso:**
[Precedente: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Successivo: Deployment](../09-deployment/README.md).

Prima di iniziare a testare il server MCP, è importante conoscere gli strumenti disponibili e le procedure consigliate per il debug. Test efficaci garantiscono che il server si comporti come previsto e aiutano a identificare e risolvere rapidamente i problemi. La sezione seguente illustra gli approcci consigliati per convalidare l'implementazione MCP.

## Panoramica

Questa lezione spiega come scegliere l'approccio di test giusto e lo strumento di test più efficace.

Il [gate upstream fissato](../../.github/conformance/README.md) esercita ora
entrambi i ruoli: 37 scenari server obbligatori e 32 scenari client obbligatori dell'SDK Python
con controlli negativi e prove wire conservate. Un
job server con baseline che termina con esito positivo continua a segnalare i problemi noti; non è un superamento pulito dei
test di conformità. Il gate client non ha una baseline di errori e la sua eccezione documentata per il legacy mock non costituisce una prova wire di luglio.
La sua eccezione documentata per il legacy mock non costituisce una prova wire di luglio.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Descrivere i vari approcci di test.
- Usare strumenti diversi per testare efficacemente il codice.


## Test dei server MCP

MCP offre strumenti per testare ed eseguire il debug dei server:

- **MCP Inspector**: Uno strumento da riga di comando utilizzabile sia come CLI sia in modalità visuale.
- **Test manuali**: Puoi usare uno strumento come curl per inviare richieste web, ma va bene qualsiasi strumento in grado di effettuare richieste HTTP.
- **Test unitari**: Puoi usare il framework di test che preferisci per verificare le funzionalità sia del server sia del client.

### Usare MCP Inspector

Inspector è realizzato con Node.js. Il `npx` comando può scaricare un pacchetto
se non è già disponibile localmente; npm potrebbe memorizzare nella cache il pacchetto scaricato.

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ti aiuta a:

- **Individuare le funzionalità del server**: Rilevare automaticamente le risorse, gli strumenti e i prompt disponibili
- **Testare l'esecuzione degli strumenti**: Provare parametri diversi e visualizzare le risposte in tempo reale
- **Visualizzare i metadati del server**: Esaminare le informazioni, gli schemi e le configurazioni del server

Crea il [primo server TypeScript](../01-first-server/solution/typescript/README.md)
ed esegui il comando seguente dalla relativa directory:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Il comando avvia Inspector e il server locale selezionato. Segui il
collegamento visualizzato per aprire l'interfaccia web, seleziona l'era del protocollo moderna e
connettiti per esaminare gli strumenti, le risorse e i prompt del server.

L'immagine seguente mostra Inspector 0.10.2 prima della connessione a un server locale;
l'interfaccia attuale potrebbe essere diversa.

![Versione precedente di Inspector con un server Node stdio disconnesso.](../../../../translated_images/it/connect.141db0b2bd05f096.webp)

Puoi anche eseguire questo strumento in modalità CLI; in tal caso aggiungi l' `--cli` attributo. Ecco un esempio di esecuzione dello strumento in modalità "CLI", che elenca tutti gli strumenti del server:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Se il tuo registro npm non trova Inspector 2.18.0, segui le
[istruzioni per la compilazione dai sorgenti](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
per un'alternativa basata solo sulla CLI.

### Test manuali

Oltre a eseguire Inspector per testare le funzionalità del server, un approccio simile consiste nell'usare un client in grado di effettuare richieste HTTP, come curl.

Le richieste HTTP moderne sono indipendenti. Non esistono né un handshake di inizializzazione né un
ID di sessione del protocollo. Avvia il server [TypeScript di base con autenticazione](../11-simple-auth/code/basic/typescript/README.md)
all' `http://127.0.0.1:8000/mcp`, impostando `MCP_TOKEN` un segreto generato localmente
in entrambe le shell. L'esempio Bash seguente usa curl; in PowerShell,
usa `curl.exe` e la sintassi corrispondente per le variabili d'ambiente.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

I risultati wire corretti contengono `resultType: "complete"`. Anche le operazioni di individuazione e gli elenchi
includono metadati della cache come `ttlMs` e `cacheScope`. Inspector e i metodi di utilità dell'SDK
possono normalizzare questi campi rimuovendoli: esamina le risposte raw
quando convalidi il contratto wire. Le revisioni non supportate restituiscono l'errore
`-32022`. Le credenziali mancanti restituiscono HTTP 401; gli header Host e Origin rifiutati
restituiscono 403. L'esempio non espone un endpoint GET stream indipendente.

Usa la [suite di protocollo/JS/TS automatizzata](../tests/javascript/README.md) per
verificare questi contratti in modo riproducibile senza credenziali cloud.

### Test unitari

Crea test unitari per gli strumenti e le risorse, così da verificare che funzionino come previsto. Ecco un esempio di codice di test.
Installa i [requisiti di test Python condivisi](../tests/python/README.md),
salva questo esempio come `test_example.py`ed eseguilo nello stesso ambiente:

```sh
python -m pytest -q test_example.py
```

Un'esecuzione riuscita riporta un test.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Il codice precedente esegue le seguenti operazioni:

- Sfrutta il framework pytest, che consente di creare test come funzioni e di usare istruzioni assert.
- Crea un server MCP con uno `add` strumento.
- Usa un' `assert` istruzione per verificare che determinate condizioni siano soddisfatte.

Per altri esempi, consulta i [test dei metodi list dell'SDK Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Con il file qui sopra, puoi testare il tuo server per assicurarti che le funzionalità vengano create come previsto.

Tutti gli SDK principali includono sezioni di test simili, che puoi adattare al runtime scelto.

### Tre strumenti, tre domande

Un risultato positivo con uno strumento non risponde alla domanda posta da un altro:

| Prova | Domanda a cui risponde | Cosa non dimostra |
| --- | --- | --- |
| Una chiamata riuscita in Inspector 2.18.0 | Questo client riesce a raggiungere questo server e a ottenere un risultato almeno una volta? | Quale revisione del protocollo è stata usata o come gestisce il server input non validi |
| Il ripristino di un pacchetto | La versione dell'SDK fissata è stata installata? | Che il codice usi l'API moderna o negozi `2026-07-28` |
| Uno scenario di conformità upstream superato | Il server soddisfa uno specifico requisito della specifica? | Che gli strumenti siano corretti o che vengano superati gli scenari non eseguiti |

Questo repository esegue in CI un gate di conformità upstream fissato. La
[guida al gate di conformità](../../.github/conformance/README.md) indica la versione esatta del
pacchetto, il commit e gli scenari, e include un server deliberatamente difettoso che deve far fallire il job. Usalo come modello per la tua CI: fissa la
suite, registra quali scenari sono stati eseguiti e mantieni un fixture negativo.
suite, registra quali scenari sono stati eseguiti e mantieni un fixture negativo.

## Verifica la comprensione

Perché testare un argomento non valido per uno strumento? Serve a verificare che un input non valido produca un
errore, anziché essere scambiato per un risultato corretto.

## Riepilogo

Usa Inspector per l'esplorazione interattiva, HTTP raw per i dettagli wire e
test automatizzati per verifiche ripetibili.

## Esempi 

- [Calcolatrice Java](../samples/java/calculator/README.md)
- [Calcolatrice .NET](../samples/csharp/README.md)
- [Calcolatrice JavaScript](../samples/javascript/README.md)
- [Calcolatrice TypeScript](../samples/typescript/README.md)
- [Calcolatrice Python](../samples/python/README.md)

## Risorse aggiuntive

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

## Prossimi passi

- Successivo: [Deployment](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->