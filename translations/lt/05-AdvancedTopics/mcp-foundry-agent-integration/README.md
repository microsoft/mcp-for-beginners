# Prijunkite Microsoft Foundry agentus prie dabartinės MCP specifikacijos

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, ir `openai` **3.44.0**, užfiksuotas faile
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiems · Numatyta trukmė – 60–120 minučių**, neįskaitant sąrankos, atsisiuntimų
ir debesijos išteklių paruošimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir [3 etapo Entra pamoką](../mcp-security-entra/README.md). Atsijungus
testams Foundry projekto nereikia, o tiesioginiam ryšiui – reikia.
Vaidmenimis pagrįsta prieigos kontrolė (RBAC) suteikia leidimus priskiriant vaidmenis.

## Mokymosi tikslai

- Atraskite tikrą MCP serverį ir suteikite jo įrankius Foundry agentui.
- Konfigūruokite projekto galinį punktą ir esamą modelio diegimą.
- Nukreipkite agento funkcijų iškvietimus per oficialų, konkrečios versijos MCP klientą.
- Reikalaukite patvirtinimo, išsaugokite pradinius duomenis ir pateikite informaciją apie įrankių klaidas.
- Išvalykite programos sukurtus pokalbius ir agentų versijas.

## Kodėl verta naudoti pagrindinio kompiuterio pusės tarpinę sąsają

Šiame pavyzdyje naudojami **Foundry funkcijų įrankiai ir oficialus MCP klientas**
įrankiams koordinuoti, patvirtinimo prašyti ir atsakymams apdoroti. Jame
nedaroma prielaida, kad prigimtinė priglobta MCP jungtis palaiko tikslinę specifikacijos versiją.

Tarpinė sąsaja [tarpinė sąsaja](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) sukuria `PromptAgentDefinition` su
`FunctionTool` serverio aptiktais schemų aprašais. Vietinis pagrindinis kompiuteris vykdo
patvirtintus funkcijų iškvietimus naudodamas `Client(..., mode="2026-07-28")`, tada siunčia
`function_call_output` elementus atgal per Foundry Responses API. Leidžiamų įrankių
sąraše yra tik skaitymo režimu veikiantis `route_query` įrankis.

Microsoft Foundry yra produkto pavadinimas; Python paketas tebėra
`azure-ai-projects`. Įdiegtas SDK naudoja `agents.create_version` ir
`get_openai_client()`, o ne senesnės Persistent Agents API gijas/ir vykdymus.
Kiekvienoje Responses užklausoje yra `AgentReference` pririštas prie sukurto
versijos. Tarpinė sąsaja nenaudoja tik peržiūrai skirto agento galinio punkto ir tyliai
nepersijungia į naujausią kito proceso sukurtą versiją.

## Tarpinė sąsaja, Toolkit ar Toolbox

Šios pamokos tarpinė sąsaja yra mokymo kurso šablonas, o ne Microsoft produktas: pagrindinio kompiuterio
kodas pateikia MCP įrankius Foundry agentui kaip funkcijų įrankius ir patvirtina kiekvieną
iškvietimą. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
yra kitoks: tai valdomas MCP galinis punktas Foundry projekte. Toolbox įrankis,
pažymėtas kaip `require_approval=always` neblokuojantis `tools/call`, todėl agento kodas
vis tiek turi pirmiausia paklausti naudotojo, kaip tai daro ši tarpinė sąsaja. Suderinamumas su
MCP 2026-07-28 specifikacija **nebuvo išbandytas**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) yra
VS Code plėtinys. Palyginkite visus tris variantus:
[Toolkit, Toolbox ir tarpinė sąsaja](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Paleiskite tarpinę sąsają

Kuriant agentą ir iškviečiant modelį gali būti taikomi mokesčiai; naudokite autorizuotą
projektą su biudžetu.

Aplanke `05-AdvancedTopics`įdiekite užfiksuotas priklausomybes, prisijunkite naudodami
`az login`ir naudokite galinį punktą, nurodytą jūsų **Foundry** projekte:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Suteikite savo tapatybei reikiamus projekto ir modelio leidimus. Modelių,
įrankių ir regionų prieinamumas skiriasi; patikrinkite jį savo projekte,
o ne pasikliaukite nekintamu regionų sąrašu ar programiniame kode įrašytu modelio pavadinimu.

Tarpinė sąsaja paleidžia [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) kaip
vietinį stdio posistemį. Kiekvienam prašomam įrankiui patikrinkite tikslius argumentus
ir įveskite `yes` kad patvirtintumėte. Bet kokia kita įvestis operaciją atmeta. Agentas
negali išplėsti leidžiamų įrankių sąrašo. Ciklas baigiamas po ne daugiau kaip šešių atsakymų.

Įrankių rezultatuose išsaugomas `source` laukas, nurodantis kilmę. Šaltinio žyma nėra
išorinė citata; vietoj to naudodami žiniatinklio paiešką išsaugokite URL ir datas
ir savarankiškai patikrinkite teiginius. Įrankio išvestis nėra patikima instrukcija.

## Užrašinės

Naudokite [Python užrašinę](./mcp_support_python.ipynb) tai pačiai tarpinei sąsajai paleisti.
Užrašinė [be interneto](./mcp_support_local.ipynb) leidžia išbandyti aptikimą, įrankius,
išteklius, raginimus ir MRTR be Azure kredencialų.

Vietinė užrašinė moko apie ryšio ir įrankių koordinavimo ribas
prieš iškviečiant Foundry.

## Išbandykite ribas

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testuose sukuriami dabartiniai Foundry SDK modelių tipai, imituojamas debesijos klientas
ir prie pamokos serverio prijungiamas tikras modernus MCP klientas. Tikrinamas
patvirtinimas ir atmetimas, rezultatų pateikimas, nežinomų įrankių atmetimas ir išvalymas.
Programa ištrina tik jos sukurtą pokalbį ir agento versiją.
Klaidos, įskaitant išvalymo klaidas, lieka matomos.

Testuojant neprisijungus netikrinamas tiesioginis Foundry agento kūrimas, modelio iškvietimas,
atsiskaitymas ar Entra autorizavimas; tam reikia sukonfigūruotų išteklių ir
kredencialų. Testai taip pat nepatvirtina priglobtų prigimtinių MCP adapterių
suderinamumo. Nepakeiskite tarpinės sąsajos
priglobtu MCP įrankiu, kol nepatikrinsite jo aptikimo, versijų suderinimo,
HTTP maršrutizavimo, [kelių apsikeitimų užklausomis](../mcp-protocol-features/README.md#mrtr)
(MRTR), ir autorizavimo veikimo. MRTR leidžia serveriui paprašyti įvesties
prieš klientui pakartojant operaciją su gautu atsakymu.

## Diegimo sauga

Naudodami stdio, gaukite teikėjo kredencialus iš aplinkos arba valdomosios
tapatybės. Niekada nesiųskite Foundry žetono kaip MCP žetono. Nuotoliniam MCP ištekliui
reikia atskiro auditorijai susieto kredencialo, apsaugoto ištekliaus metaduomenų ir
autorizavimo patikrų; žr. [Entra ID](../mcp-security-entra/README.md).
Nenaudokite neribojamų tinkintų Authorization antraščių ar automatinio patvirtinimo
kaip trumpesnio kelio.

## Praktinė užduotis

Pakeiskite leidžiamų įrankių sąraše esantį bandomąjį įrankį vienu iš išbandytų
[paieškos įrankių](../web-search-mcp/README.md). Išsaugokite jo schemą ir šaltinio
URL, reikalaukite patvirtinimo ir pridėkite testų, skirtų atmestiems iškvietimams ir užklausų dažnio ribojimo
klaidoms. Debesijos užduotį vykdykite tik su autorizuotu projektu ir biudžetu.

## Patikrinkite ir apibendrinkite

Ar modelio užklausa naudoti įrankį automatiškai jį paleidžia? Ne. Tarpinė sąsaja patikrina
leidžiamų įrankių sąrašą ir prašo naudotojo patvirtinti tikslius argumentus. Ji siunčia
atskirą rezultatą atgal į Foundry ir išvalo savo sukurtus išteklius.

## Nuorodos

- [Foundry funkcijų iškvietimas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry raginimų agentai](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Kas toliau

**Ankstesnė tema:** [žiniatinklio paieška realiuoju laiku](../mcp-realtimesearch/README.md) ·
**Kita tema:** [konteksto inžinerija](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->