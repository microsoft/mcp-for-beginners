# Kaj je Foundry Toolbox?

**Izbirno – potrebujete oblak.** Ta lekcija ni del brezplačne začetne učne poti.

**Raven:** Srednja; izbirno. **Predvideni čas:** 15 minut za
praktične korake, če že imate zbirko orodij; 30–45 minut, če vključite tudi
branje. **Predpogoj:** [Ustvarite odjemalca](../02-client/README.md),
[Preglejte strežnik in odpravljajte napake](../13-mcp-inspector/README.md), in
[Toolkit, Toolbox in most](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Izbirna pot:** Za [Preglejte strežnik in odpravljajte napake](../13-mcp-inspector/README.md);
se vrnite na [učno pot](../README.md#your-learning-path).

> [!WARNING]
> **Potrebujete Azure (plačljive vire).** Potrebujete naročnino na Azure, projekt
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> z zbirko orodij in uvedenim modelom. Ti viri lahko povzročajo stroške
> v času, ko obstajajo. Če sledite brezplačni začetni učni poti, preskočite to
> lekcijo; nič v nadaljevanju tečaja ni odvisno od nje.

<!-- Separate callouts. -->

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Omejitev gostovane končne točke:** Ta cilj velja za lokalno kodo in orodja v tem tečaju,
ne pa za Microsoftovo gostovano storitev. Ta lekcija ne potrjuje, katero revizijo MCP
uporablja gostovana končna točka Foundry Toolbox, tečaj pa te končne točke ni
preizkusil glede na `2026-07-28`. Preden se zanesete na kakršno koli `2026-07-28`
delovanje, preverite
[dokumentacijo Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
in različico protokola, ki jo vaš odjemalec dejansko izpogaja; skript za
[3. korak](#step-3-list-tools-with-python) jo izpiše. Napredek spremljajte v
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Po koncu počistite vire

Ta lekcija samo bere iz zbirke orodij, zato ne ustvari virov. Če ste
ustvarili zbirko orodij ali projekt samo za to lekcijo, ju nato izbrišite, da
ne boste več plačevali zanje:

1. Iz lupine izbrišite žeton za dostop (glejte [1. korak](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` v PowerShellu ali `unset TOKEN` v bashu.
2. Zbirko orodij izbrišite z orodjem
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` različice 1.25 ali novejše z `microsoft.foundry` razširitvijo), ali pa jo izbrišite
   na zavihku Toolboxes v Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ko izbrišete zbirko orodij, njena končna točka preneha delovati.
3. Če ste skupino virov ustvarili samo za to lekcijo, jo izbrišite v portalu Azure ali zaženite
   iz projektne mape; ta ukaz `azd down` je ustvaril
   jo. `azd down` trajno izbriše vse v tej skupini virov, zato ga ne zaženite v skupnem ali obstoječem projektu. Glejte
   Čiščenje virov
   [Čiščenje virov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Kaj se boste naučili

Ob koncu te lekcije boste znali:

- Razložiti, kaj je Foundry toolbox in katere vrste orodij lahko združuje.
- Opisati, kako se agenti povežejo z zbirko orodij.
- Prijaviti se z Microsoft Entra ID in navesti orodja zbirke orodij z MCP Inspectorjem
  in odjemalcem MCP za Python.
- Pojasniti, zakaj `require_approval=always` sam po sebi ne zaustavi klica orodja.

## Toolkit, Toolbox in most so različne stvari

**Foundry Toolkit** je razširitev za VS Code. **Foundry Toolbox** je upravljana
končna točka MCP v projektu Foundry; o njej govori ta lekcija. Vzorec
**MCP bridge** v [lekciji 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
je vzorec tečaja, pri katerem vaša koda posreduje orodja MCP agentu. Glejte
tudi [primerjalno tabelo](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) in
glosar [glosar](../../00-Introduction/glossary.md#foundry-toolbox).

## Kaj je zbirka orodij?

Zbirka [orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
je izbran nabor orodij, ki jih Foundry izpostavi prek **ene končne točke, združljive z MCP
končne točke**. Ustvarite jo enkrat v projektu Foundry, nato pa lahko vsak agent ali odjemalec MCP
z dostopom odkrije in uporablja njena orodja. Poverilnice za posamezno orodje so shranjene
v povezavah projekta, ne v kodi vašega agenta.

Vsaka sprememba zbirke orodij ustvari nespremenljivo **različico**. Prva različica
postane `default_version`; agente lahko uporabljajo poznejše različice šele po njihovi potrditvi.
jih vidi.

### Vrste orodij, ki jih lahko združuje zbirka orodij

Glede na [seznam podprtih orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
lahko ena zbirka orodij združuje:

- [strežnike MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  vključno z [upravljanimi strežniki MCP, ki jih poganjajo imenski prostori povezovalnikov](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Predogled**)
- [orodja OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [agente (A2A) za komunikacijo med agenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [spletno iskanje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), tolmač kode, iskanje datotek, brskalnik
  in avtomatizacijo, Fabric IQ, Work IQ ter orodje za opomnike
- [iskanje orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ki dodaja `tool_search` in `call_tool` pomožna orodja za velike zbirke orodij
- [veščine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Predogled**)

Nekaterih orodij agentov ni mogoče vključiti v zbirko orodij, vključno z
[klicanjem funkcij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Vse vrste orodij niso na voljo v vseh regijah ali z vsemi modeli.

## Kako se zbirka orodij poveže z agenti

Zbirka orodij je strežnik MCP, do katerega dostopate prek Streamable HTTP. Klicatelji pošiljajo
žeton nosilca Microsoft Entra za obseg `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Besedilni opis:* agent ali odjemalec MCP pošilja zahteve MCP z žetonom Entra na eno končno točko
zbirke orodij. Zbirka orodij vsako zahtevo posreduje ustreznemu
strežniku MCP, orodju OpenAPI, agentu A2A ali vgrajenemu orodju z uporabo poverilnic,
shranjenih v povezavah projekta.

Pogosti načini povezovanja:

- **gostovani agenti** z integracijami za Python in .NET, ki jih vzdržuje Microsoft
  [integracijami za Python in .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (glejte [gostovane agente](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** z [uporabo Foundry Toolbox z LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **kateri koli odjemalec MCP**, kot sta MCP Inspector ali odjemalec Python v tej
  lekciji, za preverjanje, katera orodja izpostavlja zbirka orodij.

Zbirka orodij ima dva [vzorca končnih točk](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Vloga | Končna točka | Uporaba |
| --- | --- | --- |
| Odjemalec | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Povezuje agente; vedno uporablja `default_version` |
| Razvijalec | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Pred potrditvijo preizkusite določeno različico |

`{project_endpoint}` je videti tako
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Za odobritev je odgovoren vaš agent

Zbirka orodij lahko orodje označi kot `require_approval=always`. Končna točka **ne
blokira** `tools/call` za to orodje: agent ga lahko še vedno pokliče, ne da bi koga vprašal. Vaša lastna koda
agenta mora uporabniku prikazati ime orodja in argumente ter počakati na pritrditev
pred klicem. Sam sistemski poziv tega ne zagotavlja. Glejte
tudi
[Uveljavljanje odobritve orodja](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
navodila za odobritev v [Dodajte odjemalcu LLM](../03-llm-client/README.md),
in tipizirano odobritev v`yes` lekciji
[5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Z navedbo orodij jih ne zaženete. Primeri v tej lekciji orodja samo navedejo.

## Pred začetkom

Potrebujete:

- Obstoječ projekt Foundry, ki že vsebuje zbirko orodij. Če jo želite ustvariti, upoštevajte navodila
  [Ustvarjanje in upravljanje zbirke orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ali [hitri vodnik za zbirko orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Vlogo **uporabnika Foundry** v projektu
  ([predpogoje](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Vmesnik [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  prijavljen v `az login` najemnika, ki je lastnik projekta.
- Node.js 26.14.0 LTS za MCP Inspector in Python 3.13 za odjemalca Python.

### Pridobite končno točko zbirke orodij

Uporabite **odjemalsko** končno točko. Izberite eno od možnosti:

- V VS Code izberite **Foundry Toolkit** v vrstici dejavnosti. V razdelku
  **Moji viri**, razširite projekt in nato **Orodja**. Na zavihku **Toolboxes**
  kopirajte vrednost iz stolpca **URL končne točke** .
- Ali zaženite `azd ai toolbox show <toolbox-name>` in sestavite URL po zgornjem vzorcu za odjemalce.
  po zgornjem vzorcu za odjemalce.

Shranite ga v spremenljivko okolja. V PowerShellu:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

V bashu:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1. korak: Prijavite se in pridobite žeton

Inspector potrebuje žeton nosilca. Pridobite kratkotrajni žeton Entra za Foundry in
ga shranite v spremenljivko okolja. Žetona nikoli ne vstavite v URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Z žetonom ravnajte kot z geslom. Ne izpisujte ga, delite z drugimi ali vključite v objavo.
> Žetoni, vneseni v ukazno vrstico, se lahko znajdejo v zgodovini lupine ali na seznamu
> procesov, zato po koncu počistite spremenljivko (glejte
> [Čiščenje](#clean-up-when-you-finish)).

## 2. korak: Navedite orodja z MCP Inspectorjem

Zaženite pripeto različico CLI orodja Inspector za zbirko orodij. Pošlje `tools/list` in
izpiše rezultat.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Vsako orodje v rezultatu ima `name`, `description`, `inputSchema`in
pri orodjih zbirke orodij tudi `_meta.tool_configuration.require_approval` vrednost. Inspector
pri izpisu zakrije občutljive glave. Za več možnosti orodja Inspector glejte
tudi [Pregled in odpravljanje napak v strežniku](../13-mcp-inspector/README.md).

## 3. korak: Navedite orodja s Pythonom

Skript [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) se prijavi z
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ki znova uporabi vašo `az login` sejo. Poveže se z zbirko orodij, navede vsa
orodja in izpiše ime, nastavitev odobritve ter opis vsakega orodja. Orodij nikoli
ne pokliče in nikoli ne izpiše žetona.

V mapi `16-foundry-toolbox/python` zaženite:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skript prebere `TOOLBOX_ENDPOINT` iz okolja. Namesto tega lahko kopirate
`.env.example` v `.env` in tja prilepite končno točko; `.env` Git prezre
. Če spremenljivka manjka, se skript ustavi pred prijavo.

Jedro skripta pošlje žeton v glavi in zahteva seznam orodij:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` omogoča odjemalcu, da uporabi starejši postopek povezovanja, kadar
ga strežnik potrebuje. Skript izpiše različico protokola, ki jo je odjemalec dejansko
izpogajal, zato lahko vidite, katero različico je uporabila vaša zbirka orodij.

Primer izpisa (je zgolj ponazoritev; imena, različice in opisi vaših orodij
bodo drugačni):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Če bi `send_email` uporabljal agent, bi morala koda agenta pred klicem vprašati
uporabnika.

## Drugi jeziki

Microsoft vzdržuje integracije zbirke orodij samo za **Python in .NET** , zato ta
lekcija ne vključuje primerov za TypeScript, Java ali Rust. Za klic zbirke orodij iz
drugega jezika bi uporabili običajnega odjemalca MCP Streamable HTTP, pridobili svoj
žeton Entra za `https://ai.azure.com/.default`in sami implementirali pogodbo za izvajalno okolje gostovanih agentov
sami
([Uporaba zbirke orodij z gostovanim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Primeri za druge jezike so načrtovani, ko jih bo mogoče prikazati brez
kode za prijavo po meri.

## Odpravljanje težav

| Simptom | Kaj preveriti |
| --- | --- |
| HTTP 401 | Žeton je potekel ali pa je bil uporabljen napačen obseg. Pridobite nov žeton za `https://ai.azure.com/.default`. |
| HTTP 403 | Preverjata se dva dostopa: vaša identiteta pri klicu zbirke orodij in zbirka orodij pri klicu posameznega nadaljnjega orodja. Najprej preverite projekt, različico in svojo vlogo; glejte [Preverjanje pristnosti zbirke orodij](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Ni orodij ali pa jih je manj, kot ste pričakovali | Preverite ime zbirke orodij in ali so orodja v privzeti različici. Pri orodjih MCP, A2A ali OpenAPI preverite njihove povezave in dovoljenja. Vgrajena orodja se morda še pripravljajo; počakajte nekaj sekund in poskusite znova. |
| Orodja nove različice se ne prikažejo | Porabniška končna točka ponuja samo privzeto različico. [Promovirajte različico](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ali pa jo preizkusite z razvijalsko končno točko. |
| Še kaj | Spremljajte [Odpravljanje težav](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) in [diagnosticiranje napak pri odkrivanju](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). V zahtevkih za podporo nikoli ne vključujte žetonov. |

## Preverite svoje razumevanje

1. Katera je upravljana končna točka MCP: Foundry Toolkit ali Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit je razširitev za VS Code.*
2. Orodje je označeno kot `require_approval=always`. Ali bo toolbox zavrnil
   `tools/call` ki ga ni nihče odobril? *Ne. Koda vašega agenta mora uporabnika vprašati
   najprej..*
3. Zakaj v agentih uporabljati porabniško končno točko? *Vedno ponuja privzeto
   različico, zato lahko promovirate novo različico, ne da bi spreminjali kodo agenta.*

## Povzetek in naslednji korak

Orodje Foundry Toolbox omogoča dostop do številnih vrst orodij prek ene končne točke MCP, pri čemer ste prijavljeni
z Microsoft Entra ID. Z orodjema Inspector in Python ste izpisali njegova orodja
ne da bi zagnali katero koli od njih. Ne pozabite [počistiti](#clean-up-when-you-finish),
nato pa se vrnite na [učno pot](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->