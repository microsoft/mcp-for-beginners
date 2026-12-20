# Integrarea MCP cu serviciile AI pentru întreprinderi

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilizați Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, și
`azure-ai-ml` **1.35.2**, fixate în [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată 60–120 de minute**, fără configurare, descărcări,
și furnizarea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
înainte de a reveni la această lecție. Pentru mediul local de testare, urmați
[configurarea modulului](../README.md#run-and-validate).
Controlul accesului bazat pe roluri (RBAC) acordă permisiuni prin roluri atribuite.
Microsoft Foundry oferă servicii pentru crearea aplicațiilor AI. Azure
Machine Learning (Azure ML) oferă servicii pentru gestionarea lucrărilor și modelelor ML.

## Obiective de învățare

- Apelați un model Azure OpenAI/Foundry configurat dintr-un instrument MCP.
- Conectați un agent Microsoft Foundry la instrumente prin intermediul clientului MCP oficial.
- Trimiteți un pipeline Azure ML configurat de operator și expuneți metadatele modelului.
- Păstrați acreditările cloud și selectarea resurselor în afara intrărilor controlate de model.

## Alegeți un exemplu

Aceste fișiere sursă folosesc SDK-uri actuale. Testele lor utilizează furnizori simulați și
clienți MCP oficiali:

| Integrare | Sursă | Limită |
| --- | --- | --- |
| Generare directă a modelului | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Instrumentul MCP apelează o implementare Responses API configurată |
| Orchestrarea agentului Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Gazda mapează apelurile de funcții aprobate la MCP modern |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Serverul local expune o lucrare verificată și o versiune exactă a modelului înregistrat |

MCP transportă solicitări, scheme și rezultate. Inferența modelului, starea
conversației agentului și resursele de calcul ML rămân servicii din afara protocolului.
Nici descoperirea, nici adnotarea unui instrument nu acordă permisiunea de a le utiliza.

## Configurarea directă a modelului și a agentului

Urmați [generarea directă de la furnizor](../mcp-sampling/README.md) pentru
punctul final compatibil cu OpenAI și [integrarea Foundry](../mcp-foundry-agent-integration/README.md)
pentru punctul final al proiectului. Utilizați numele real al implementării din resursa dvs.,
nu un nume de model copiat dintr-un tutorial. Tipurile de puncte finale nu sunt interschimbabile.

`DefaultAzureCredential` utilizează identitatea dvs. de dezvoltare autorizată sau o
identitate gestionată a implementării. Acordați doar rolurile necesare fiecărui serviciu.
Tokenul bearer al serviciului de model nu este un token de acces MCP; nu îl transmiteți
către o altă resursă.

## Configurarea Azure ML

Exemplul ML nu acceptă în argumentele instrumentului niciun abonament, model, cale de sistem de fișiere
sau lucrare executabilă arbitrară. Operatorul stabilește:

| Variabilă | Valoare |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Abonamentul care conține spațiul de lucru |
| `AZURE_RESOURCE_GROUP` | Grupul de resurse al spațiului de lucru |
| `AZURE_ML_WORKSPACE` | Spațiul de lucru existent |
| `AZURE_ML_JOB_FILE` | Calea absolută către lucrarea verificată/YAML-ul pipeline-ului |
| `AZURE_ML_MODEL_NAME` | Numele modelului înregistrat existent |
| `AZURE_ML_MODEL_VERSION` | Versiunea exactă a modelului înregistrat |

Din `05-AdvancedTopics`, cu cerințele fixate instalate și o
identitate autorizată:

```powershell
python samples\ml_server.py
```

Configurați gazda MCP să lanseze acea comandă stdio. `model_metadata` citește
identitatea și versiunea modelului configurat. `submit_pipeline` apelează
`MLClient.jobs.create_or_update` cu lucrarea încărcată de `load_job`; instrumentul
returnează numele, ID-ul și starea trimiterii, fără a pretinde că lucrarea s-a încheiat.
YAML-ul verificat trebuie să facă referire la resurse de calcul, medii și intrări autorizate.

**Trimiterea unui pipeline este un efect secundar și poate genera costuri.** Solicitați aprobarea gazdei
și RBAC Azure înainte de execuție. Adnotările distructive/neidempotente
sunt indicii, nu un mecanism de aplicare. Nu expuneți acest
proces local ca serviciu la distanță neautentificat și nu reîncercați automat o
trimitere cu rezultat incert. Implementarea unui nou punct final de model online este în mod deliberat
o sarcină a operatorului, nu un efect secundar ascuns în descoperirea modelului.

## Validare și exercițiu

```powershell
python -m pytest tests\test_providers.py -q
```

Testele folosesc tipuri de modele SDK actuale și substituenți pentru operațiuni cloud/cu costuri.
Nu testează generarea Foundry în direct, crearea agentului, trimiterea în Azure ML,
accesul la model sau implementarea. Testați-le cu acreditări și
resurse pregătite; comportamentul simulat nu dovedește permisiunile live sau
disponibilitatea modelului.

Alegeți o integrare și trasați limitele identității, consimțământului, păstrării datelor și
costurilor. Testați o defecțiune a furnizorului și o operațiune refuzată înainte de a rula
exercițiul live. Păstrați ID-urile lucrărilor returnate, astfel încât operatorul să poată inspecta sau
anula lucrările fără să le trimită din nou.

## Verificare și recapitulare

Dacă `submit_pipeline` returnează un ID de lucrare, s-a încheiat instruirea? Nu. ID-ul
confirmă trimiterea, nu finalizarea; verificați separat starea lucrării. Gazda
trebuie să aprobe efectul secundar, iar acreditările cloud rămân separate de
autorizarea MCP.

## Referințe

- [SDK Azure ML 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Apelarea funcțiilor Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Suport pentru SDK-ul Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Ce urmează

**Anterior:** [Studiu de caz din Modulul 09](../../09-CaseStudy/README.md) ·
**Următorul:** [conținut multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->