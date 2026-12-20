# Testare și depanare

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Estimare de planificare:** 45–90 de minute, fără a include configurarea.
**Cerință preliminară:** [Inspector](../13-mcp-inspector/README.md) și etapa de securitate
descrise în [traseul de învățare](../README.md#your-learning-path).

**Parcurs:**
[Anterior: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Următorul: Implementare](../09-deployment/README.md).

Înainte de a începe testarea serverului MCP, este important să înțelegeți instrumentele disponibile și cele mai bune practici pentru depanare. Testarea eficientă garantează că serverul se comportă conform așteptărilor și vă ajută să identificați și să rezolvați rapid problemele. Următoarea secțiune prezintă abordările recomandate pentru validarea implementării MCP.

## Prezentare generală

Această lecție prezintă modul de alegere a abordării de testare potrivite și a celui mai eficient instrument de testare.

Setul de [verificări upstream fixat](../../.github/conformance/README.md) testează acum
ambele roluri: 37 de scenarii obligatorii pentru server și 32 de scenarii obligatorii pentru clientul Python SDK,
cu controale negative și dovezi wire păstrate. Un job pentru server care trece și ține cont de baza de eșecuri raportează în continuare eșecurile cunoscute; nu reprezintă o
trecere curată a conformității. Verificarea pentru client nu are o bază de eșecuri, iar excepția documentată pentru simulările legacy
nu reprezintă dovezi wire din iulie.
Această excepție nu constituie dovezi wire din iulie.

## Obiectivele învățării

La sfârșitul acestei lecții, veți putea:

- Descrie diferite abordări de testare.
- Folosi diverse instrumente pentru a testa eficient codul.


## Testarea serverelor MCP

MCP oferă instrumente care vă ajută să testați și să depanați serverele:

- **MCP Inspector**: Un instrument de linie de comandă care poate fi folosit atât ca instrument CLI, cât și ca instrument vizual.
- **Testare manuală**: Puteți folosi un instrument precum curl pentru a efectua solicitări web, dar orice instrument care poate efectua solicitări HTTP este potrivit.
- **Testare unitară**: Puteți folosi cadrul de testare preferat pentru a testa funcționalitățile atât ale serverului, cât și ale clientului.

### Utilizarea MCP Inspector

Inspector este construit cu Node.js. Comanda `npx` poate descărca un pachet
dacă acesta nu este deja disponibil local; npm poate memora în cache pachetul descărcat.

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) vă ajută să:

- **Descoperiți capabilitățile serverului**: Detectați automat resursele, instrumentele și solicitările disponibile
- **Testați executarea instrumentelor**: Încercați diferiți parametri și vedeți răspunsurile în timp real
- **Vizualizați metadatele serverului**: Examinați informațiile, schemele și configurațiile serverului

Construiți primul server [TypeScript](../01-first-server/solution/typescript/README.md)
și rulați următoarea comandă din directorul său:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Comanda pornește Inspector și serverul local selectat. Urmați
linkul afișat pentru a accesa interfața web, selectați generația modernă de protocol și
conectați-vă pentru a inspecta instrumentele, resursele și solicitările serverului.

Imaginea următoare prezintă Inspector 0.10.2 înainte de conectarea unui server local;
interfața actuală poate fi diferită.

![Versiune anterioară a Inspector, care afișează un server Node stdio deconectat.](../../../../translated_images/ro/connect.141db0b2bd05f096.webp)

Puteți rula acest instrument și în modul CLI, caz în care adăugați `--cli` atributul. Iată un exemplu de rulare a instrumentului în modul „CLI”, care listează toate instrumentele serverului:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Dacă registrul npm nu găsește Inspector 2.18.0, folosiți
[instrucțiunile pentru compilarea din sursă](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ca alternativă exclusiv CLI.

### Testare manuală

Pe lângă rularea instrumentului Inspector pentru a testa capabilitățile serverului, o abordare similară este să rulați un client capabil să folosească HTTP, cum ar fi curl.

Solicitările HTTP moderne sunt independente. Nu există o negociere de inițializare sau un
ID de sesiune de protocol. Porniți serverul TypeScript cu autentificare de bază [de bază](../11-simple-auth/code/basic/typescript/README.md)
la `http://127.0.0.1:8000/mcp`, setând `MCP_TOKEN` la un secret generat local
în ambele shell-uri. Exemplul Bash următor folosește curl; în PowerShell,
folosiți `curl.exe` și sintaxa corespunzătoare pentru variabilele de mediu.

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

Rezultatele wire reușite conțin `resultType: "complete"`. Descoperirea și listele
includ, de asemenea, metadate de cache precum `ttlMs` și `cacheScope`. Metodele utilitare din Inspector și SDK
pot normaliza și elimina aceste câmpuri: inspectați răspunsurile brute
atunci când validați contractul wire. Reviziile nesuportate returnează eroarea
`-32022`. Lipsa acreditărilor returnează HTTP 401; valorile Host și Origin respinse
returnează 403. Exemplul nu expune un flux GET independent.

Folosiți [suita de protocoale JS/TS automatizată](../tests/javascript/README.md) pentru a
verifica aceste contracte în mod repetabil, fără acreditări cloud.

### Testare unitară

Creați teste unitare pentru instrumentele și resursele dvs. pentru a vă asigura că funcționează conform așteptărilor. Iată un exemplu de cod de testare.
Instalați cerințele de testare [comune pentru Python](../tests/python/README.md),
salvați acest exemplu ca `test_example.py`și rulați-l în același mediu:

```sh
python -m pytest -q test_example.py
```

O rulare reușită raportează un test.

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

Codul de mai sus face următoarele:

- Folosește cadrul pytest, care vă permite să creați teste ca funcții și să utilizați instrucțiuni assert.
- Creează un server MCP cu un instrument `add` .
- Folosește instrucțiunea `assert` pentru a verifica dacă anumite condiții sunt îndeplinite.

Pentru mai multe exemple, consultați [testele metodelor de listare din Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Având fișierul de mai sus, puteți testa propriul server pentru a vă asigura că funcționalitățile sunt create așa cum trebuie.

Toate SDK-urile majore au secțiuni similare despre testare, așa că le puteți adapta mediului de execuție ales.

### Trei instrumente, trei întrebări

Un rezultat pozitiv cu un instrument nu răspunde la întrebarea adresată de alt instrument:

| Dovezi | Întrebarea la care răspund | Ce nu demonstrează |
| --- | --- | --- |
| Un apel reușit în Inspector 2.18.0 | Poate acest client să ajungă la acest server și să obțină un rezultat o dată? | Ce revizie de protocol a fost folosită sau cum gestionează serverul datele de intrare nevalide |
| Restaurarea unui pachet | S-a instalat versiunea fixată a SDK-ului? | Că acel cod folosește API-ul modern sau negociază `2026-07-28` |
| Un scenariu de conformitate upstream trecut cu succes | Respectă serverul o cerință specifică a specificației? | Că instrumentele dvs. sunt corecte sau că trec scenariile pe care nu le-ați rulat |

Acest depozit rulează în CI o verificare de conformitate upstream fixată. Ghidul
[pentru verificarea conformității](../../.github/conformance/README.md) precizează exact versiunea
pachetului, commitul și scenariile și include un server defectat intenționat,
care trebuie să determine eșecul jobului. Folosiți-l ca model pentru propriul CI: fixați suita,
înregistrați ce scenarii au fost rulate și păstrați o mostră negativă.

## Verificați-vă înțelegerea

De ce să testați un argument nevalid al unui instrument? Verificați dacă datele de intrare nevalide produc o
eroare, în loc să fie considerate în mod greșit un rezultat reușit.

## Rezumat

Folosiți Inspector pentru explorare interactivă, HTTP brut pentru detalii wire și
teste automatizate pentru verificări repetabile.

## Exemple 

- [Calculator Java](../samples/java/calculator/README.md)
- [Calculator .NET](../samples/csharp/README.md)
- [Calculator JavaScript](../samples/javascript/README.md)
- [Calculator TypeScript](../samples/typescript/README.md)
- [Calculator Python](../samples/python/README.md)

## Resurse suplimentare

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Ce urmează

- Următorul: [Implementare](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->