# Isama ang MCP sa mga enterprise AI service

Ang araling ito ay nakabatay sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumamit ng Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, at
`azure-ai-ml` **1.35.2**, naka-pin sa [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pagse-setup, mga download,
at paglalaan ng mga cloud resource. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
bago bumalik sa araling ito. Para sa lokal na kapaligiran ng pagsubok, sundin ang
[pagse-setup ng module](../README.md#run-and-validate).
Kontrol sa pag-access na batay sa tungkulin (RBAC) ay nagbibigay ng mga pahintulot sa pamamagitan ng mga itinalagang tungkulin.
Nagbibigay ang Microsoft Foundry ng mga serbisyo para sa pagbuo ng mga AI application. Nagbibigay ang Azure
Machine Learning (Azure ML) ng mga serbisyo para sa pamamahala ng mga ML job at modelo.

## Mga layunin sa pagkatuto

- Tumawag sa isang naka-configure na Azure OpenAI/Foundry model mula sa isang MCP tool.
- Ikonekta ang isang Microsoft Foundry agent sa mga tool sa pamamagitan ng opisyal na MCP client.
- Magsumite ng Azure ML pipeline na na-configure ng operator at ilantad ang metadata ng modelo.
- Panatilihing hiwalay sa input na kontrolado ng modelo ang mga kredensyal sa cloud at pagpili ng resource.

## Pumili ng halimbawa

Gumagamit ang mga source file na ito ng mga kasalukuyang SDK. Gumagamit ang mga pagsubok ng mga naka-mock na provider at
mga opisyal na MCP client:

| Integrasyon | Source | Hangganan |
| --- | --- | --- |
| Direktang pagbuo ng modelo | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Tumatawag ang MCP tool sa isang naka-configure na Responses API deployment |
| Orkestrasyon ng Foundry agent | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Itinatakda ng host ang mga aprubadong function call sa mga modernong MCP tool |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Inilalantad ng lokal na server ang isang nasuring job at ang eksaktong bersyon ng nakarehistrong modelo |

Naghahatid ang MCP ng mga kahilingan, schema, at resulta. Nananatili sa mga serbisyong nasa labas ng protocol ang inferensiya ng modelo,
estado ng pag-uusap ng agent, at pag-compute ng ML.
Hindi nagbibigay ng pahintulot para gamitin ang mga ito ang pagtuklas o anotasyon ng tool.

## Direktang pag-setup ng modelo at agent

Sundin ang [direktang pagbuo sa provider](../mcp-sampling/README.md) para sa
endpoint na tugma sa OpenAI at ang [integrasyon sa Foundry](../mcp-foundry-agent-integration/README.md)
para sa endpoint ng proyekto. Gamitin ang aktuwal na pangalan ng deployment mula sa iyong resource,
hindi ang pangalan ng modelong kinopya mula sa tutorial. Hindi mapagpapalit-palit ang mga uri ng endpoint.

`DefaultAzureCredential` ay gumagamit ng iyong awtorisadong development identity o ng
managed identity ng deployment. Ibigay lamang ang mga tungkuling kailangan ng bawat serbisyo.
Hindi MCP access token ang bearer token ng serbisyo ng modelo; huwag itong ipasa
sa ibang resource.

## Konfigurasyon ng Azure ML

Hindi tumatanggap ang halimbawa ng ML ng arbitraryong subscription, modelo, path ng filesystem,
o executable job sa mga argumento ng tool nito. Itinatakda ng operator ang:

| Variable | Halaga |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Subscription na naglalaman ng workspace |
| `AZURE_RESOURCE_GROUP` | Resource group ng workspace |
| `AZURE_ML_WORKSPACE` | Umiiral na workspace |
| `AZURE_ML_JOB_FILE` | Ganap na path ng nasuring job/pipeline YAML |
| `AZURE_ML_MODEL_NAME` | Pangalan ng umiiral na nakarehistrong modelo |
| `AZURE_ML_MODEL_VERSION` | Eksaktong bersyon ng nakarehistrong modelo |

Mula sa `05-AdvancedTopics`, kapag naka-install na ang mga naka-pin na requirement at may
awtorisadong identity:

```powershell
python samples\ml_server.py
```

I-configure ang MCP host mo para ilunsad ang stdio command na iyon. `model_metadata` binabasa ang
pagkakakilanlan at bersyon ng naka-configure na modelo. `submit_pipeline` tumatawag sa
`MLClient.jobs.create_or_update` gamit ang job na ni-load ng `load_job`; ibinabalik ng tool
ang pangalan, ID, at status ng isinumite sa halip na sabihing kumpleto na ito.
Dapat tumukoy ang nasuring YAML sa mga awtorisadong compute, environment, at input.

**May epekto ang pagsumite ng pipeline at maaari itong magdulot ng mga singil.** Hilingin ang pag-apruba ng host
at Azure RBAC bago isagawa. Mga pahiwatig lamang ang mga/hindi idempotent na
anotasyon para sa mga mapanirang operasyon, hindi mekanismo ng pagpapatupad. Huwag ilantad ang lokal na prosesong ito
bilang malayuang serbisyong walang pagpapatotoo o awtomatikong ulitin ang isang
hindi tiyak na pagsumite. Sadyang gawain ng operator ang pag-deploy ng bagong online model
endpoint, hindi isang epektong nakatago sa pagtuklas ng modelo.

## Pagpapatunay at pagsasanay

```powershell
python -m pytest tests\test_providers.py -q
```

Gumagamit ang mga pagsubok ng mga kasalukuyang uri ng modelo ng SDK at mga mock para sa mga bayad na/operasyon sa cloud.
Hindi sinusubok ng mga ito ang live na pagbuo sa Foundry, paggawa ng agent, pagsumite sa Azure ML,
pag-access sa modelo, o pag-deploy. Subukan ang mga ito gamit ang mga kredensyal at
nakalaang resource; hindi patunay ng mga live na pahintulot o pagiging
available ng modelo ang gawi ng mga mock.

Pumili ng isang integrasyon at ilarawan ang mga hangganan nito sa identity, pahintulot, pagpapanatili ng data, at
gastos. Subukan ang pagkabigo ng provider at pagtanggi sa operasyon bago patakbuhin
ang live na pagsasanay. Itago ang mga ibinalik na job ID para masuri o
makansela ng operator ang trabaho nang hindi ito muling isinusumite.

## Suriin at ibuod

Kung `submit_pipeline` ay nagbalik ng job ID, tapos na ba ang pagsasanay? Hindi. Kinukumpirma ng ID
ang pagsumite, hindi ang pagkumpleto; hiwalay na tingnan ang status ng job. Dapat aprubahan ng
host ang epektong ito, at nananatiling hiwalay ang mga kredensyal sa cloud sa
awtorisasyon ng MCP.

## Mga sanggunian

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Pagtawag ng function sa Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Suporta ng Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Ano ang susunod

**Nakaraan:** [Pag-aaral ng kaso sa Module 09](../../09-CaseStudy/README.md) ·
**Susunod:** [nilalamang multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->