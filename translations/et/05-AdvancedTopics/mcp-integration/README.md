# MCP integreerimine ettevõtte AI-teenustega

See õppetund on suunatud [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythoni **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ja
`azure-ai-ml` **1.35.2**, failis [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · edasijõudnuile · eeldatav kestus 60–120 minutit**, (v.a seadistamine, allalaadimised,
ja pilvekeskkonna ettevalmistamine. Läbi [moodul 09](../../09-CaseStudy/README.md)
enne selle õppetunni juurde naasmist. Kohaliku testikeskkonna seadistamiseks järgi
[mooduli seadistusjuhiseid](../README.md#run-and-validate).
Rollipõhine juurdepääsukontroll (RBAC) annab õigused määratud rollide kaudu.
Microsoft Foundry pakub teenuseid tehisintellektirakenduste loomiseks. Azure
Machine Learning (Azure ML) pakub teenuseid ML-tööde ja mudelite haldamiseks.

## Õpieesmärgid

- Käivita konfigureeritud Azure OpenAI/Foundry mudel MCP-tööriistast.
- Ühenda Microsoft Foundry agent ametliku MCP-kliendi kaudu tööriistadega.
- Esita operaatori konfigureeritud Azure ML-i konveier ja avalda mudeli metaandmed.
- Hoia pilvemandaadid ja ressursside valik mudeli juhitavast sisendist väljaspool.

## Näite valimine

Need lähtefailid kasutavad ajakohaseid SDK-sid. Nende testides kasutatakse simuleeritud pakkujaid ja
ametlikke MCP-kliente:

| Integratsioon | Lähtekood | Piir |
| --- | --- | --- |
| Otsene mudeli genereerimine | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP-tööriist käivitab konfigureeritud Responses API juurutuse |
| Foundry agendi orkestreerimine | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Host vastendab heakskiidetud funktsioonikutsed kaasaegse MCP-ga |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Kohalik server avaldab ülevaadatud töö ja täpse registreeritud mudeliversiooni |

MCP edastab päringuid, skeeme ja tulemusi. Mudeli järeldamine, agendi
vestluse olek ja ML-arvutus jäävad protokollivälisteks teenusteks.
Ei avastamine ega tööriista annotatsioon anna nende kasutamiseks luba.

## Otsese mudeli ja agendi seadistamine

Järgi [otsepakkuja genereerimist](../mcp-sampling/README.md) OpenAI-ühilduva lõpp-punkti ja
ning [Foundry integratsiooni](../mcp-foundry-agent-integration/README.md)
projekti lõpp-punkti jaoks. Kasuta oma ressursi tegelikku juurutuse nime,
mitte õppetükist kopeeritud mudelinime. Lõpp-punktide tüübid ei ole omavahel asendatavad.

`DefaultAzureCredential` kasutab sinu volitatud arendajaidentiteeti või
juurutuse hallatavat identiteeti. Anna ainult iga teenuse jaoks vajalikud rollid.
Mudeliteenuse bearer-token ei ole MCP juurdepääsutoken; ära edasta seda
teisele ressursile.

## Azure ML-i konfiguratsioon

ML-i näide ei aktsepteeri tööriistaargumentides suvalist tellimust, mudelit, failisüsteemi teed
ega käivitatavat tööd. Operaator määrab:

| Muutuja | Väärtus |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Tööruumi sisaldav tellimus |
| `AZURE_RESOURCE_GROUP` | Tööruumi ressursirühm |
| `AZURE_ML_WORKSPACE` | Olemasolev tööruum |
| `AZURE_ML_JOB_FILE` | Ülevaadatud töö absoluutne tee/konveieri YAML-fail |
| `AZURE_ML_MODEL_NAME` | Olemasoleva registreeritud mudeli nimi |
| `AZURE_ML_MODEL_VERSION` | Registreeritud mudeli täpne versioon |

Asukohast `05-AdvancedTopics`, kuhu on installitud fikseeritud sõltuvused ja millel on
volitatud identiteet:

```powershell
python samples\ml_server.py
```

Seadista oma MCP-host selle stdio-käsu käivitamiseks. `model_metadata` loeb
konfigureeritud mudeli identiteedi ja versiooni. `submit_pipeline` kutsub
`MLClient.jobs.create_or_update` käsuga, mille töö on laaditud failist `load_job`; tööriist
tagastab esitamise nime, ID ja oleku, mitte ei väida, et töö on lõpetatud.
Ülevaadatud YAML peab viitama volitatud arvutusressurssidele, keskkondadele ja sisenditele.

**Konveieri esitamine on kõrvalmõjuga toiming ja võib kaasa tuua kulusid.** Nõua hosti
kinnitust ja Azure RBAC-i enne käivitamist. Hävitavad/mitte-idempotentsed
annotatsioonid on vihjed, mitte jõustamismehhanism. Ära avalda seda kohalikku
protsessi autentimata kaugteenusena ega proovi ebakindla tulemusega esitamist automaatselt uuesti.
Uue veebipõhise mudeli lõpp-punkti juurutamine on teadlikult
operaatori ülesanne, mitte kõrvalmõju, mis on peidetud mudeli avastamise sisse.

## Valideerimine ja harjutus

```powershell
python -m pytest tests\test_providers.py -q
```

Testid kasutavad ajakohaseid SDK mudelitüüpe ning tasuliste/pilvetoimingute jaoks makette.
Need ei testi Foundry reaalajas genereerimist, agentide loomist, Azure ML-i
esitamist, mudeli juurdepääsu ega juurutamist. Testi neid mandaatide ja
ettevalmistatud ressurssidega; makettide käitumine ei tõesta reaalsete õiguste ega mudeli
kättesaadavust.

Vali üks integratsioon ja joonista selle identiteedi, nõusoleku, andmete säilitamise ja
kulude piirid. Testi enne reaalajas harjutuse käivitamist pakkuja tõrget ja keelatud toimingut.
Säilita tagastatud tööde ID-d, et operaator saaks tööd kontrollida või
tühistada ilma seda uuesti esitamata.

## Kontroll ja kokkuvõte

Kui `submit_pipeline` tagastab töö ID, kas treening on lõpetatud? Ei. ID
kinnitab esitamist, mitte lõpetamist; kontrolli töö olekut eraldi. Host
peab kõrvalmõjuga toimingu heaks kiitma ja pilvemandaadid jäävad
MCP autoriseerimisest eraldi.

## Viited

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry funktsioonikutsed](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK tugi](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Mis järgmiseks

**Eelmine:** [Mooduli 09 juhtumiuuring](../../09-CaseStudy/README.md) ·
**Järgmine:** [multimodaalne sisu](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->