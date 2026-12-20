# Integruokite MCP su įmonių DI paslaugomis

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ir
`azure-ai-ml` **1.35.2**, nurodytomis [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatoma trukmė: 60–120 minučių**, neįskaitant sąrankos, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
prieš grįždami į šią pamoką. Vietinei testavimo aplinkai vadovaukitės
[modulio sąrankos](../README.md#run-and-validate).
Vaidmenimis pagrįsta prieigos kontrolė (RBAC) suteikia teises pagal priskirtus vaidmenis.
Microsoft Foundry teikia paslaugas DI programoms kurti. Azure
Machine Learning (Azure ML) teikia ML užduočių ir modelių valdymo paslaugas.

## Mokymosi tikslai

- Iškviesti sukonfigūruotą Azure OpenAI/Foundry modelį iš MCP įrankio.
- Prijungti Microsoft Foundry agentą prie įrankių per oficialų MCP klientą.
- Pateikti operatoriaus sukonfigūruotą Azure ML konvejerį ir atskleisti modelio metaduomenis.
- Debesijos kredencialus ir išteklių pasirinkimą palikti už modelio valdomų įvesčių ribų.

## Pasirinkite pavyzdį

Šiuose šaltinio failuose naudojami dabartiniai SDK. Jų testuose naudojami imituoti teikėjai ir
oficialūs MCP klientai:

| Integracija | Šaltinis | Riba |
| --- | --- | --- |
| Tiesioginis modelio generavimas | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP įrankis iškviečia sukonfigūruotą Responses API diegimą |
| Foundry agento orkestravimas | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Pagrindinis procesas susieja patvirtintus funkcijų iškvietimus su šiuolaikiniu MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Vietinis serveris pateikia peržiūrėtą užduotį ir tikslią registruoto modelio versiją |

MCP perduoda užklausas, schemas ir rezultatus. Modelio išvados, agento
pokalbio būsena ir ML skaičiavimai lieka už protokolo ribų veikiančiomis paslaugomis.
Nei aptikimas, nei įrankio anotacija nesuteikia leidimo jomis naudotis.

## Tiesioginio modelio ir agento sąranka

Vadovaukitės [tiesioginio teikėjo generavimo](../mcp-sampling/README.md) instrukcijomis dėl
su OpenAI suderinamo galinio punkto ir [Foundry integracijos](../mcp-foundry-agent-integration/README.md)
projekto galinio punkto atveju. Naudokite tikrąjį diegimo pavadinimą iš savo ištekliaus,
o ne iš mokomosios medžiagos nukopijuotą modelio pavadinimą. Galinių punktų tipai nėra tarpusavyje pakeičiami.

`DefaultAzureCredential` naudoja jūsų autorizuotą kūrimo tapatybę arba
diegimo valdomą tapatybę. Suteikite tik kiekvienai paslaugai būtinus vaidmenis.
Modelio paslaugos turėtojo žetonas nėra MCP prieigos žetonas; neperduokite jo
kitam ištekliui.

## Azure ML konfigūracija

ML pavyzdys nepriima savavališkos prenumeratos, modelio, failų sistemos kelio
ar vykdomos užduoties kaip įrankio argumentų. Operatorius nustato:

| Kintamasis | Reikšmė |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Prenumerata, kurioje yra darbo sritis |
| `AZURE_RESOURCE_GROUP` | Darbo srities išteklių grupė |
| `AZURE_ML_WORKSPACE` | Esama darbo sritis |
| `AZURE_ML_JOB_FILE` | Absoliutus kelias iki peržiūrėto darbo/konvejerio YAML |
| `AZURE_ML_MODEL_NAME` | Esamo registruoto modelio pavadinimas |
| `AZURE_ML_MODEL_VERSION` | Tiksli registruoto modelio versija |

Iš `05-AdvancedTopics`, įdiegus nurodytas priklausomybes ir turint
autorizuotą tapatybę:

```powershell
python samples\ml_server.py
```

Sukonfigūruokite savo MCP pagrindinį procesą, kad jis paleistų šią stdio komandą. `model_metadata` nuskaito
sukonfigūruoto modelio tapatybę ir versiją. `submit_pipeline` iškviečia
`MLClient.jobs.create_or_update` naudodamas užduotį, įkeltą per `load_job`; įrankis
grąžina pateikimo pavadinimą, ID ir būseną, o ne teigia, kad užduotis užbaigta.
Peržiūrėtas YAML turi nurodyti autorizuotus skaičiavimo išteklius, aplinkas ir įvestis.

**Konvejerio pateikimas yra šalutinis poveikis ir gali kainuoti.** Prieš vykdymą reikalaukite pagrindinio proceso
patvirtinimo ir Azure RBAC. Destruktyvios/neidempotentinės
anotacijos yra tik užuominos, o ne vykdymo kontrolės priemonė. Neatskleiskite šio vietinio
proceso kaip neautentifikuotos nuotolinės paslaugos ir automatiškai nekartokite
neaiškios būsenos pateikimo. Naujo internetinio modelio galinio punkto diegimas sąmoningai
yra operatoriaus užduotis, o ne šalutinis poveikis, paslėptas modelio aptikime.

## Tikrinimas ir praktinė užduotis

```powershell
python -m pytest tests\test_providers.py -q
```

Testuose naudojami dabartiniai SDK modelių tipai ir mokamų/debesijos operacijų imitacijos.
Jie netikrina tiesioginio Foundry generavimo, agento kūrimo, Azure ML
pateikimo, prieigos prie modelio ar diegimo. Tikrinkite tai turėdami kredencialus ir
parengtus išteklius; imitavimas neįrodo tiesioginių teisių ar modelio
pasiekiamumo.

Pasirinkite vieną integraciją ir apibrėžkite jos tapatybės, sutikimo, duomenų saugojimo ir
išlaidų ribas. Prieš vykdydami praktinę užduotį išbandykite teikėjo gedimą ir atmestą
operaciją. Išsaugokite grąžintų užduočių ID, kad operatorius galėtų patikrinti arba
atšaukti darbą jo nepateikdamas iš naujo.

## Patikrinimas ir apžvalga

Jei `submit_pipeline` grąžina užduoties ID, ar mokymas baigtas? Ne. ID
patvirtina pateikimą, o ne užbaigimą; atskirai patikrinkite užduoties būseną. Pagrindinis
procesas turi patvirtinti šalutinį poveikį, o debesijos kredencialai turi likti atskirti nuo
MCP autorizavimo.

## Šaltiniai

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry funkcijų iškvietimas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK palaikymas](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Kas toliau

**Ankstesnis:** [09 modulio atvejo analizė](../../09-CaseStudy/README.md) ·
**Kitas:** [daugiamodalinis turinys](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->