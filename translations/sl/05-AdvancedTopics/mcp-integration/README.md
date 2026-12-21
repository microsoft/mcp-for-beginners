# Integracija MCP s poslovnimi storitvami UI

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, in
`azure-ai-ml` **1.35.2**, pripeto v [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. stopnja · Napredno · Predviden čas 60–120 minut**, brez nastavitve, prenosov
in priprave oblačnih virov. Preden se vrnete k tej lekciji, dokončajte [Modul 09](../../09-CaseStudy/README.md)
. Za lokalno testno okolje upoštevajte navodila za
[nastavitev modula](../README.md#run-and-validate).
Nadzor dostopa na podlagi vlog (RBAC) dodeljuje dovoljenja prek dodeljenih vlog.
Microsoft Foundry ponuja storitve za razvoj aplikacij UI. Azure
Machine Learning (Azure ML) ponuja storitve za upravljanje opravil in modelov ML.

## Učni cilji

- Pokličite konfiguriran model Azure OpenAI/Foundry iz orodja MCP.
- Povežite agenta Microsoft Foundry z orodji prek uradnega odjemalca MCP.
- Pošljite cevovod Azure ML, ki ga je konfiguriral operater, in omogočite dostop do metapodatkov modela.
- Poverilnice za oblak in izbiro virov ohranite zunaj vnosa, ki ga nadzoruje model.

## Izberite primer

Te izvorne datoteke uporabljajo aktualne SDK-je. Njihovi testi uporabljajo ponarejene ponudnike in
uradne odjemalce MCP:

| Integracija | Vir | Meja |
| --- | --- | --- |
| Neposredno ustvarjanje modela | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Orodje MCP pokliče konfigurirano uvedbo Responses API |
| Orkestracija agenta Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Gostitelj preslika odobrene klice funkcij v sodobni MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Lokalni strežnik izpostavi pregledano opravilo in točno določeno registrirano različico modela |

MCP prenaša zahteve, sheme in rezultate. Sklepanje modela, stanje pogovora agenta
in računski viri ML ostajajo storitve zunaj protokola.
Niti odkrivanje niti opomba orodja ne podeljujeta dovoljenja za njihovo uporabo.

## Neposredna nastavitev modela in agenta

Upoštevajte navodila za [neposredno ustvarjanje prek ponudnika](../mcp-sampling/README.md) za
končno točko, združljivo z OpenAI, in [integracijo Foundry](../mcp-foundry-agent-integration/README.md)
za končno točko projekta. Uporabite dejansko ime uvedbe iz svojega vira,
ne imena modela, prepisanega iz vadnice. Vrste končnih točk niso zamenljive.

`DefaultAzureCredential` uporablja vašo pooblaščeno razvojno identiteto ali upravljano identiteto
uvedbe. Vsaki storitvi dodelite samo zahtevane vloge.
Žeton nosilca storitve modela ni žeton za dostop MCP; ne posredujte ga
drugemu viru.

## Konfiguracija Azure ML

Primer ML ne sprejema poljubne naročnine, modela, poti datotečnega sistema
ali izvedljivega opravila kot argumentov orodja. Operater nastavi:

| Spremenljivka | Vrednost |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Naročnina, ki vsebuje delovni prostor |
| `AZURE_RESOURCE_GROUP` | Skupina virov delovnega prostora |
| `AZURE_ML_WORKSPACE` | Obstoječi delovni prostor |
| `AZURE_ML_JOB_FILE` | Absolutna pot do pregledanega opravila/YAML cevovoda |
| `AZURE_ML_MODEL_NAME` | Ime obstoječega registriranega modela |
| `AZURE_ML_MODEL_VERSION` | Točna različica registriranega modela |

Iz `05-AdvancedTopics`, z nameščenimi pripetimi zahtevami in
pooblaščeno identiteto:

```powershell
python samples\ml_server.py
```

Konfigurirajte gostitelja MCP, da zažene ta ukaz stdio. `model_metadata` prebere
identiteto in različico konfiguriranega modela. `submit_pipeline` pokliče
`MLClient.jobs.create_or_update` z opravilom, ki ga je naložil `load_job`; orodje
vrne ime, ID in stanje oddanega opravila, ne da bi trdilo, da je opravilo končano.
Pregledani YAML se mora sklicevati na pooblaščene računske vire, okolja in vhode.

**Oddaja cevovoda je stranski učinek in lahko povzroči stroške.** Pred izvedbo zahtevajte odobritev gostitelja
in Azure RBAC. Destruktivne/neidempotentne
opombe so namigi, ne mehanizem za uveljavljanje pravil. Tega lokalnega
procesa ne izpostavljajte kot oddaljeno storitev brez preverjanja pristnosti in ne ponavljajte samodejno
negotove oddaje. Uvedba nove končne točke spletnega modela je namenoma
naloga operaterja, ne stranski učinek, skrit v odkrivanju modela.

## Preverjanje in vaja

```powershell
python -m pytest tests\test_providers.py -q
```

Testi uporabljajo aktualne tipe modelov SDK in nadomestke za plačljive/oblačne operacije.
Ne preverjajo ustvarjanja prek Foundry v živo, ustvarjanja agentov, oddaje opravil Azure ML,
dostopa do modela ali uvedbe. To preizkusite s poverilnicami in
pripravljenimi viri; vedenje nadomestkov ne dokazuje dovoljenj v živo ali
razpoložljivosti modela.

Izberite eno integracijo in določite njene meje glede identitete, privolitve, hrambe podatkov in
stroškov. Pred izvedbo v živo preizkusite napako ponudnika in zavrnjeno operacijo.
Ohranite vrnjene ID-je opravil, da jih lahko operater pregleda ali
prekliče, ne da bi opravilo oddal znova.

## Preverjanje in povzetek

Če `submit_pipeline` vrne ID opravila, ali je bilo učenje dokončano? Ne. ID
potrjuje oddajo, ne pa dokončanja; stanje opravila preverite ločeno. Gostitelj
mora odobriti stranski učinek, poverilnice za oblak pa ostanejo ločene od
pooblastitve MCP.

## Viri

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Klicanje funkcij Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Podpora SDK za Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Kaj sledi

**Prejšnje:** [Študija primera modula 09](../../09-CaseStudy/README.md) ·
**Naslednje:** [večpredstavnostna vsebina](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->