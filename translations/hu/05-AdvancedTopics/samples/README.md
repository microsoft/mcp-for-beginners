# Futtatható, haladó MCP-példák

Ezek a minták a következőkre készültek: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, és
`azure-ai-ml` **1.35.2**, a teljes verziórögzítésekkel a
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). A tesztek `pytest` **9.2.0**.
Több oda-vissza kérést (MRTR) engednek a szervernek, hogy bemenetet kérjen, mielőtt a kliens
a válasszal újrapróbálkozik a művelettel.

Kövesse a [modul beállítására vonatkozó útmutatót](../README.md#run-and-validate) egy virtuális környezet létrehozásához és aktiválásához. A
könyvtárból `05-AdvancedTopics`, futtassa:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Forrás | Lecke | Külső szolgáltatás |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) és [kliens](../../../../05-AdvancedTopics/samples/advanced_client.py) | Kontextuskezelők, útválasztás, média, előrehaladás, erőforrások, promptok, MRTR | Nincs; nyilvános, szintetikus tesztadatok |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Állapotmentes Streamable HTTP, Host/Origin-ellenőrzések | Nincs; csak aritmetikai műveletek, helyi és hitelesítés nélküli |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Korlátozott adatfolyam-adapter és felszabadítás | Nincs; folyamaton belüli SDK-sorok |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Közvetlen szolgáltatócsere a Samplinghez | Konfigurált Foundry-modelltelepítés |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Felülvizsgált Azure ML-feladat és regisztráltmodell-eszköz | Konfigurált munkaterület, feladat és modell |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Két ellentétes álláspontú ügynök és egy bíró közös MCP-bizonyítékok alapján | Beinjektált szolgáltatóklienst |
| [Keresőszerver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Négy SerpAPI-eszköz | SerpAPI-kulcs az éles futtatáshoz |
| [Foundry-híd](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Jóváhagyott ügynökfüggvény-hívások modern MCP-n keresztül | Konfigurált Foundry-projekt |

A tesztek fizetős/felhőszolgáltatókat mockolnak a határfelületükön, soha nem éles
tartalékként. A helyi tesztek nem próbálják ki az éles Azure/Foundryt, a SerpAPI-t vagy
az elosztott üzenetközvetítőket; ezekhez rendelkezésre bocsátott erőforrások és hitelesítő adatok szükségesek. Egyetlen
sikeres helyi teszt sem igazolja a felhőbeli jogosultságokat vagy kapacitást.

A kontextusszerver identitáskötése az indító operációs rendszer felhasználójához kötődik, ezért
csak helyi stdio használatra alkalmas. Ne tegye elérhetővé megosztott HTTP-szolgáltatásként. Védett távoli erőforrásokhoz használja az
[OAuth-példát](../mcp-oauth2-demo/README.md) és a
[biztonsági útmutatót](../mcp-security/README.md) .

Az alapul szolgáló SDK API-król lásd a következőket:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry-függvényhívás](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
és az [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Térjen vissza a [modulok jegyzékéhez](../README.md) a lecke és a hozzá tartozó feladat kiválasztásához.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->