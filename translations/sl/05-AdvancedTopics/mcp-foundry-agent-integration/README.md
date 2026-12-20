# Povežite agente Microsoft Foundry s trenutnim MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, in `openai` **3.44.0**, pripet v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. stopnja · Napredno · Predvidenih 60–120 minut**, brez nastavitev, prenosov
in zagotavljanja virov v oblaku. Dokončajte [Modul 09](../../09-CaseStudy/README.md)
in [lekcijo Entra 3. stopnje](../mcp-security-entra/README.md). Preskusi brez povezave
ne zahtevajo projekta Foundry; most pa ga za delovanje v živo potrebuje.
Nadzor dostopa na podlagi vlog (RBAC) podeljuje dovoljenja prek dodeljenih vlog.

## Cilji učenja

- Odkrijte pravi strežnik MCP in omogočite uporabo njegovih orodij agentu Foundry.
- Konfigurirajte končno točko projekta in obstoječo uvedbo modela.
- Klice funkcij agenta usmerjajte prek uradnega odjemalca MCP z določeno različico.
- Zahtevajte odobritev, ohranite izvorne podatke in prikažite napake orodij.
- Počistite pogovore in različice agentov, ki jih ustvari aplikacija.

## Zakaj uporabiti most na gostiteljski strani

Ta primer uporablja **funkcijska orodja Foundry in uradnega odjemalca MCP**
za orkestracijo orodij, zahtevanje odobritve in obravnavo odgovorov. Ne
predpostavlja, da povezovalnik za gostovani izvorni MCP podpira ciljno revizijo.

Ta [most](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) ustvari `PromptAgentDefinition` s
`FunctionTool` shemami, odkritimi v strežniku MCP. Lokalni gostitelj izvede
odobrene klice funkcij z uporabo `Client(..., mode="2026-07-28")`, nato pa pošlje
`function_call_output` elemente nazaj prek API-ja Foundry Responses. Seznam
dovoljenih orodij vsebuje samo orodje `route_query` za branje.

Microsoft Foundry je ime izdelka; paket Python ostaja
`azure-ai-projects`. Nameščeni SDK uporablja `agents.create_version` in
`get_openai_client()`, ne niti/zagonov iz starejšega API-ja Persistent Agents.
Vsaka zahteva Responses vključuje `AgentReference` pripeto na ustvarjeno
različico. Most ne uporablja predogledne končne točke za agente in ne preklopi potiho
na najnovejšo različico, ki jo je ustvaril drug proces.

## Most, Toolkit in Toolbox

Most v tej lekciji je vzorec za tečaj, ne Microsoftov izdelek: koda vašega gostitelja
agentu Foundry ponudi orodja MCP kot funkcijska orodja in odobri vsak
klic. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je drugačen: gre za upravljano končno točko MCP v projektu Foundry. Orodje Toolbox,
označeno z `require_approval=always` ne blokira `tools/call`, zato mora koda agenta
še vedno najprej vprašati uporabnika, kot to počne ta most. Združljivost Toolboxa z
MCP 2026-07-28 **ni bila preizkušena**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) je
razširitev za VS Code. Primerjajte vse tri možnosti v članku
[Toolkit v primerjavi s Toolboxom in mostom](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Zaženite most

Ustvarjanje agenta in klicanje modela lahko povzročita stroške; uporabite pooblaščen
projekt z določenim proračunom.

V `05-AdvancedTopics`namestite pripete zahteve, prijavite se z
`az login`in uporabite končno točko, prikazano v **vašem** projektu Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Vaši identiteti dodelite zahtevana dovoljenja za projekt in model. Razpoložljivost modelov,
orodij in regij se razlikuje; preverite jo v svojem projektu in se ne zanašajte
na nespremenljiv seznam regij ali vnaprej določeno ime modela.

Most zažene [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) kot lokalni podproces stdio. Za vsako zahtevano orodje preverite njegove natančne argumente
in vrsto
ter jo odobrite. Vsak drug vnos operacijo zavrne. Agent `yes` ne more razširiti seznama dovoljenih orodij. Zanka se ustavi po največ šestih odgovorih.
Rezultati orodij ohranijo polje

za beleženje izvora. Oznaka vira ni `source` zunanji vir; pri uporabi spletnega iskanja namesto tega ohranite URL-je in datume
ter trditve neodvisno preverite. Izhod orodja ni zaupanja vredno navodilo.
Izhod orodja ni zaupanja vredno navodilo.

## Beležnice

Uporabite [beležnico Python](./mcp_support_python.ipynb) za zagon istega mostu.
Z [beležnico brez povezave](./mcp_support_local.ipynb) lahko vadite odkrivanje, orodja,
vire, pozive in MRTR brez poverilnic Azure.

Lokalna beležnica predstavi povezavo in mejo orkestracije orodij
pred klicem Foundry.

## Preizkusite meje

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Preskusi ustvarijo primerke trenutnih modelskih tipov SDK-ja Foundry, ponaredijo odjemalca v oblaku
in povežejo dejanskega sodobnega odjemalca MCP s strežnikom iz lekcije. Preverjajo
odobritev in zavrnitev, pošiljanje rezultatov, zavrnitev neznanih orodij ter čiščenje.
Program izbriše samo pogovor in različico agenta, ki ju je ustvaril.
Napake ostanejo vidne, tudi napake pri čiščenju.

Preskusi brez povezave ne preverjajo ustvarjanja agentov Foundry v živo, klicanja modela,
obračunavanja ali avtorizacije Entra; za to so potrebni konfigurirani viri in
poverilnice. Preskusi tudi ne potrjujejo združljivosti gostovanega izvornega adapterja MCP.
Mostu ne zamenjajte
z gostovanim orodjem MCP, dokler ne preverite njegovega odkrivanja, usklajevanja različic,
usmerjanja HTTP, [zahtev z več izmenjavami](../mcp-protocol-features/README.md#mrtr)
(MRTR), in vedenja avtorizacije. MRTR strežniku omogoča, da zahteva vnos
preden odjemalec poskusi znova izvesti operacijo z odgovorom.

## Varnost uvedbe

Pri stdio pridobite poverilnice ponudnika iz okolja ali upravljane
identitete. Žetona Foundry nikoli ne pošljite kot žeton MCP. Oddaljeni vir MCP
potrebuje lastno poverilnico, vezano na občinstvo, metapodatke zaščitenega vira in
preverjanja avtorizacije; glejte [Entra ID](../mcp-security-entra/README.md).
Ne uporabljajte neomejenih glav Authorization po meri ali samodejnih odobritev
kot bližnjice.

## Vaja

Nadomestite dovoljeno testno orodje z enim od preizkušenih
[orodij za iskanje](../web-search-mcp/README.md). Ohranite njegovo shemo in izvorne
URL-je, zahtevajte odobritev ter dodajte preskuse zavrnjenih klicev in napak
zaradi omejitve hitrosti. Vajo v oblaku izvedite le s pooblaščenim projektom in proračunom.

## Preverjanje in povzetek

Ali se zahteva modela za uporabo orodja samodejno izvede? Ne. Most preveri
seznam dovoljenih orodij in od uporabnika zahteva odobritev natančnih argumentov. Pošlje
ločen rezultat nazaj v Foundry in počisti vire, ki jih je ustvaril.

## Viri

- [Klicanje funkcij Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenti Foundry za pozive](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Kaj sledi

**Nazaj:** [spletno iskanje v realnem času](../mcp-realtimesearch/README.md) ·
**Naprej:** [inženiring konteksta](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->