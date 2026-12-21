# Käivitatavad täpsemad MCP näited

Need näited on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythonit **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ja
`azure-ai-ml` **1.35.2**, koos kõigi täpsete versioonidega failis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Testides kasutatakse `pytest` **9.2.0**.
Mitme edasi-tagasi vooruga päringud (MRTR) võimaldavad serveril küsida sisendit enne, kui klient
toimingut vastuse abil uuesti proovib.

Järgige [mooduli seadistusjuhiseid](../README.md#run-and-validate) virtuaalkeskkonna loomiseks ja aktiveerimiseks
virtuaalkeskkond. Käivitage kataloogis `05-AdvancedTopics`järgmine käsk:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Allikas | Õppetund | Väline teenus |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ja [klient](../../../../05-AdvancedTopics/samples/advanced_client.py) | Konteksti haldus, marsruutimine, meedia, edenemine, ressursid, promptid, MRTR | Puudub; avalikud sünteetilised testandmed |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Olekuta Streamable HTTP, Host/Origin-kontrollid | Puudub; ainult aritmeetika, lokaalne ja autentimata |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Piiratud puhvriga vooadapter ja puhastamine | Puudub; SDK-sisesed järjekorrad |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Samplingu otsene asendus teenusepakkujaga | Konfigureeritud Foundry mudelijuurutus |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Üle vaadatud Azure ML-i töö ja registreeritud mudeli tööriist | Konfigureeritud tööruum, töö ja mudel |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Kaks vastandlikku agenti ja kohtunik jagatud MCP tõendusmaterjali põhjal | Süstitud teenusepakkuja klient |
| [Otsinguserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Neli SerpAPI tööriista | SerpAPI võti reaalajas käivitamiseks |
| [Foundry sild](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Heakskiidetud agendifunktsioonide kutsed kaasaegse MCP kaudu | Konfigureeritud Foundry projekt |

Testides matkitakse tasulisi/pilveteenusepakkujaid nende piiridel, mitte kunagi tootmise
varuvariandina. Kohalikud testid ei hõlma Azure'i reaalajas/Foundryt, SerpAPI-t ega
hajutatud sõnumivahendajaid; nende kasutamiseks on vaja ettevalmistatud ressursse ja mandaate. Ükski
edukas kohalik test ei tõenda pilve autoriseerimist ega mahtu.

Kontekstiserveri identiteediseos kasutab käivitava operatsioonisüsteemi kasutaja identiteeti ja sobib
ainult kohaliku stdio jaoks. Ärge tehke sellest jagatud HTTP-teenust. Kasutage
[OAuthi näidet](../mcp-oauth2-demo/README.md) ja
[turbejuhiseid](../mcp-security/README.md) kaitstud kaugressursside jaoks.

Aluseks olevate SDK API-de kohta vaadake
[Python SDK-d](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry funktsioonikutseid](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
ja [Azure ML SDK-d.](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Tagasi [mooduli indeksisse](../README.md) õppetunni ja selle harjutuse valimiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->