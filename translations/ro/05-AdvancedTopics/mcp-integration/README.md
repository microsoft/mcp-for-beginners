# Integrarea MCP cu serviciile AI pentru companii

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, și
`azure-ai-ml` **1.35.2**, fixate în [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și configurarea serviciilor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
înainte de a reveni la această lecție. Pentru mediul de testare local, urmați
[instrucțiunile de configurare ale modulului](../README.md#run-and-validate).
Controlul accesului bazat pe roluri (RBAC) acordă permisiuni prin intermediul rolurilor atribuite.
Microsoft Foundry oferă servicii pentru crearea aplicațiilor AI. Azure
Machine Learning (Azure ML) oferă servicii pentru gestionarea lucrărilor și modelelor ML.

## Obiective de învățare

- Invocați un model Azure OpenAI configurat/Foundry dintr-un instrument MCP.
- Conectați un agent Microsoft Foundry la instrumente prin intermediul clientului MCP oficial.
- Trimiteți o conductă Azure ML configurată de operator și expuneți metadatele modelului.
- Păstrați acreditările cloud și selectarea resurselor în afara datelor de intrare controlate de model.

## Alegeți un exemplu

Aceste fișiere sursă folosesc SDK-uri actuale. Testele lor folosesc furnizori simulați și
clienți MCP oficiali:

| Integrare | Sursă | Limită |
| --- | --- | --- |
| Generarea directă a modelului | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Instrumentul MCP invocă o implementare configurată a Responses API |
| Orchestrarea agentului Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Gazda mapează apelurile de funcții aprobate la MCP modern |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Serverul local expune o lucrare verificată și versiunea exactă a modelului înregistrat |

MCP transportă solicitări, scheme și rezultate. Inferența modelului,
starea conversației agentului și resursele de calcul ML rămân servicii din afara protocolului.
Nici descoperirea, nici adnotarea unui instrument nu acordă permisiunea de a le utiliza.

## Configurarea directă a modelului și a agentului

Urmați instrucțiunile pentru [generarea directă prin furnizor](../mcp-sampling/README.md) pentru
punctul final compatibil cu OpenAI și [integrarea Foundry](../mcp-foundry-agent-integration/README.md)
pentru punctul final al proiectului. Folosiți numele real al implementării din resursa dvs.,
nu un nume de model copiat dintr-un tutorial. Tipurile de puncte finale nu sunt interschimbabile.

`DefaultAzureCredential` folosește identitatea dvs. de dezvoltare autorizată sau identitatea gestionată a unei
implementări. Acordați numai rolurile necesare fiecărui serviciu.
Tokenul bearer al serviciului de model nu este un token de acces MCP; nu îl transmiteți
către altă resursă.

## Configurarea Azure ML

Exemplul ML nu acceptă în argumentele instrumentului o subscripție, un model, o cale de sistem de fișiere
sau o lucrare executabilă arbitrare. Operatorul setează:

| Variabilă | Valoare |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscripția care conține spațiul de lucru |
| `AZURE_RESOURCE_GROUP` | Grupul de resurse al spațiului de lucru |
| `AZURE_ML_WORKSPACE` | Spațiul de lucru existent |
| `AZURE_ML_JOB_FILE` | Calea absolută către lucrarea verificată/YAML-ul conductei |
| `AZURE_ML_MODEL_NAME` | Numele modelului înregistrat existent |
| `AZURE_ML_MODEL_VERSION` | Versiunea exactă a modelului înregistrat |

Din `05-AdvancedTopics`, cu cerințele fixate instalate și o identitate
autorizată:

```powershell
python samples\ml_server.py
```

Configurați gazda MCP să lanseze comanda stdio respectivă. `model_metadata` citește
identitatea și versiunea modelului configurat. `submit_pipeline` apelează
`MLClient.jobs.create_or_update` folosind lucrarea încărcată de `load_job`; instrumentul
returnează numele, ID-ul și starea trimiterii, fără a pretinde că aceasta s-a încheiat.
Fișierul YAML verificat trebuie să facă referire la resurse de calcul, medii și intrări autorizate.

**Trimiterea conductei este un efect secundar și poate genera costuri.** Solicitați aprobarea gazdei
și autorizația RBAC Azure înainte de executare. Adnotările distructive/neidempotente
sunt indicii, nu un mecanism de aplicare a regulilor. Nu expuneți acest proces local
ca serviciu la distanță neautentificat și nu reîncercați automat o trimitere
cu rezultat incert. Implementarea unui nou punct final de model online este în mod deliberat
o sarcină a operatorului, nu un efect secundar ascuns în descoperirea modelelor.

## Validare și exercițiu

```powershell
python -m pytest tests\test_providers.py -q
```

Testele folosesc tipuri de modele SDK actuale și substituenți pentru operațiuni cloud/cu plată.
Ele nu testează generarea Foundry în timp real, crearea agenților, trimiterea lucrărilor Azure ML,
accesul la modele sau implementarea acestora. Testați-le cu acreditări și
resurse configurate; comportamentul simulat nu dovedește existența permisiunilor reale sau
disponibilitatea modelului.

Alegeți o integrare și definiți limitele privind identitatea, consimțământul, păstrarea datelor și
costurile. Testați eșecul unui furnizor și refuzul unei operațiuni înainte de a rula
exercițiul în timp real. Păstrați ID-urile lucrărilor returnate pentru ca operatorul să poată inspecta sau
anula lucrările fără a le trimite din nou.

## Verificare și recapitulare

Dacă `submit_pipeline` returnează un ID de lucrare, înseamnă că instruirea s-a încheiat? Nu. ID-ul
confirmă trimiterea, nu finalizarea; verificați separat starea lucrării. Gazda
trebuie să aprobe efectul secundar, iar acreditările cloud rămân separate de
autorizarea MCP.

## Referințe

- [SDK-ul Azure ML 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Apelarea funcțiilor Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Compatibilitatea SDK-ului Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Ce urmează

**Precedent:** [Studiul de caz din Modulul 09](../../09-CaseStudy/README.md) ·
**Următorul:** [conținut multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->