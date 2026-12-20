# Kas yra „Foundry Toolbox“?

**Pasirenkama – reikalinga debesija.** Ši pamoka nepriklauso nemokamam pradedančiųjų kursui.

**Lygis:** Vidutinis; pasirenkama. **Planuojama trukmė:** 15 min.
praktiniams veiksmams, jei jau turite įrankių rinkinį; 30–45 min., įskaitant
skaitymą. **Būtinos žinios:** [Kliento kūrimas](../02-client/README.md),
[Serverio tikrinimas ir derinimas](../13-mcp-inspector/README.md)ir
[„Toolkit“, „Toolbox“ ir tilto palyginimas](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Pasirenkamas kelias:** Atlikę [Serverio tikrinimas ir derinimas](../13-mcp-inspector/README.md);
grįžkite į [mokymosi kelią](../README.md#your-learning-path).

> [!WARNING]
> **Reikalinga „Azure“ (mokama prenumerata).** Jums reikia „Azure“ prenumeratos,
> [„Microsoft Foundry“](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekto su įrankių rinkiniu ir įdiegto modelio. Kol šie ištekliai egzistuoja, jie gali kainuoti
> pinigų. Jei mokotės nemokamame pradedančiųjų
> kurse, šią pamoką praleiskite; tolesnėje kurso dalyje jos nereikės.

<!-- Separate callouts. -->

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Pastaba apie priglobtą galinį tašką:** Ši nuostata taikoma šio kurso vietiniam kodui ir
įrankiams, o ne „Microsoft“ priglobtai paslaugai. Šioje pamokoje netvirtinama, kurią MCP
versiją naudoja priglobtas „Foundry Toolbox“ galinis taškas, ir kurse šis galinis taškas
nebuvo išbandytas naudojant `2026-07-28`. Prieš pasikliaudami bet kokia `2026-07-28`
elgsena, patikrinkite
[„Foundry Toolbox“ dokumentaciją](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ir protokolo versiją, dėl kurios iš tiesų susitaria jūsų klientas;
[3 veiksmo scenarijus](#step-3-list-tools-with-python) ją parodo. Pažangą stebėkite
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Baigę išvalykite išteklius

Šioje pamokoje tik skaitomi duomenys iš įrankių rinkinio, todėl ištekliai nekuriami. Jei
specialiai šiai pamokai sukūrėte įrankių rinkinį ar projektą, vėliau jį ištrinkite, kad
nebereikėtų už jį mokėti:

1. Išvalykite prieigos žetoną iš savo apvalkalo (žr. [1 veiksmą](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` „PowerShell“ aplinkoje arba `unset TOKEN` „bash“ aplinkoje.
2. Ištrinkite įrankių rinkinį naudodami
   [„Azure Developer CLI“](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 ar naujesnę versiją su `microsoft.foundry` plėtiniu)arba ištrinkite jį
   „Foundry Toolkit“ skirtuke „Toolboxes“:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ištrynus įrankių rinkinį, jo galinis taškas nustos veikti.
3. Jei išteklių grupę sukūrėte tik šiai pamokai, ištrinkite ją „Azure“ portale arba paleiskite
   komandą `azd down` projekto aplanke, iš kurio buvo
   sukurta. `azd down` Ji visam laikui ištrina viską, kas yra toje išteklių
   grupėje, todėl nepaleiskite jos bendrinamam ar esamam projektui. Žr.
   [Išteklių išvalymas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Ko išmoksite

Baigę šią pamoką galėsite:

- Paaiškinti, kas yra „Foundry Toolbox“ įrankių rinkinys ir kokio tipo įrankius jis gali grupuoti.
- Apibūdinti, kaip agentai prisijungia prie įrankių rinkinio.
- Prisijungti naudojant „Microsoft Entra ID“ ir išvardyti įrankių rinkinio įrankius naudojant MCP Inspector
  ir „Python“ MCP klientą.
- Paaiškinti, kodėl `require_approval=always` savaime nesustabdo įrankio iškvietimo.

## „Toolkit“, „Toolbox“ ir tiltas – skirtingi dalykai

**„Foundry Toolkit“** yra „VS Code“ plėtinys. **„Foundry Toolbox“** yra valdomas
MCP galinis taškas „Foundry“ projekte; apie jį ir kalbama šioje pamokoje. O
**MCP tiltas** iš [5.13 pamokos](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
yra kurso šablonas, pagal kurį jūsų kodas perduoda MCP įrankius agentui. Žr.
palyginimo [lentelę](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ir
žodynėlį [žodynėlį](../../00-Introduction/glossary.md#foundry-toolbox).

## Kas yra įrankių rinkinys?

Įrankių [rinkinys](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
yra atrinktas įrankių rinkinys, kurį „Foundry“ pateikia per **vieną su MCP suderinamą
galinį tašką**. Jį sukuriate vieną kartą „Foundry“ projekte, o bet kuris agentas ar MCP klientas,
turintis prieigą, gali rasti ir naudoti jo įrankius. Kiekvieno įrankio kredencialai saugomi
projekto ryšiuose, o ne agento kode.

Kiekvienas įrankių rinkinio pakeitimas sukuria nekintamą **versiją**. Pirmoji versija
tampa `default_version`; vėlesnes versijas reikia paskelbti, kad agentai
jas matytų.

### Įrankių tipai, kuriuos galima grupuoti įrankių rinkinyje

Pagal [palaikomų įrankių sąrašą](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
viename įrankių rinkinyje galima sujungti:

- [MCP serverius](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  įskaitant [valdomus MCP serverius, kuriuos teikia jungčių vardų sritys](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Peržiūra**)
- [„OpenAPI“ įrankius](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [agentų tarpusavio (A2A) įrankius](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [žiniatinklio paiešką](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- „Foundry IQ“ („Azure AI Search“), kodo interpretatorių, failų paiešką, naršyklę
  automatizavimą, „Fabric IQ“, „Work IQ“ ir priminimų įrankį
- [įrankių paiešką](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  kuri prideda `tool_search` ir `call_tool` pagalbinių funkcijų dideliems įrankių rinkiniams
- [įgūdžius](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Peržiūra**)

Kai kurių agentų įrankių negalima įtraukti į įrankių rinkinį, įskaitant
[funkcijų iškvietimą](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Ne visi įrankių tipai pasiekiami kiekviename regione ar su kiekvienu modeliu.

## Kaip įrankių rinkinys jungiamas prie agentų

Įrankių rinkinys yra MCP serveris, pasiekiamas per „Streamable HTTP“. Iškvietėjai siunčia
„Microsoft Entra“ prieigos raktą su „Bearer“ schema, skirtą aprėpčiai `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstinis aprašas:* agentas arba MCP klientas siunčia MCP užklausas su „Entra“
žetonu į vieną įrankių rinkinio galinį tašką. Įrankių rinkinys persiunčia kiekvieną iškvietimą atitinkamam
MCP serveriui, „OpenAPI“ įrankiui, A2A agentui arba integruotajam įrankiui, naudodamas
projekto ryšiuose saugomus kredencialus.

Dažniausi prisijungimo būdai:

- **Priglobti agentai** su „Microsoft“ prižiūrimomis
  [„Python“ ir „.NET“ integracijomis](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (žr. [priglobtus agentus](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **„LangChain“** naudojant [„Foundry Toolbox“ su „LangChain“](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Bet kuris MCP klientas**, pvz., MCP Inspector arba šioje
  pamokoje naudojamas „Python“ klientas, skirtas patikrinti, kokius įrankius teikia įrankių rinkinys.

Įrankių rinkinys turi du [galinių taškų šablonus](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Paskirtis | Galinis taškas | Naudojimas |
| --- | --- | --- |
| Vartotojas | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Prijungti agentus; visada pateikia `default_version` |
| Kūrėjas | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Išbandyti konkrečią versiją prieš ją paskelbiant |

`{project_endpoint}` atrodo taip
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Už patvirtinimą atsakingas jūsų agentas

Įrankių rinkinys gali pažymėti įrankį kaip `require_approval=always`. Galinis taškas **ne
blokuoja** `tools/call` to įrankio iškvietimo: agentas vis tiek gali jį iškviesti niekam
nepaklausęs. Jūsų agento kodas turi parodyti naudotojui įrankio pavadinimą ir
argumentus, palaukti patvirtinimo ir tik tada jį iškviesti. Vien sistemos raginimas
to neužtikrina. Žr.
[Įrankio patvirtinimo užtikrinimas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
patvirtinimo gaires skiltyje [LLM įtraukimas į klientą](../03-llm-client/README.md),
ir tipizuotą patvirtinimą –`yes` pamokoje
[5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Įrankių išvardijimas jų nepaleidžia. Šios pamokos pavyzdžiuose įrankiai tik išvardijami.

## Prieš pradedant

Jums reikės:

- Esamo „Foundry“ projekto, kuriame jau yra įrankių rinkinys. Norėdami jį sukurti, vadovaukitės
  [Įrankių rinkinio kūrimo ir tvarkymo instrukcijomis](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  arba [sparčiosios įrankių rinkinio pradžios instrukcijomis.](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Projekte priskirto vaidmens **„Foundry User“** „Foundry User“
  ([būtinosiomis sąlygomis](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Prisijungusios [„Azure CLI“](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  su paskyra, turinčia prieigą `az login` prie projektą valdančio nuomotojo.
- MCP Inspector reikia „Node.js 26.14.0 LTS“, o „Python“ klientui – „Python 3.13“.

### Gaukite įrankių rinkinio galinį tašką

Naudokite **vartotojo** galinį tašką. Galite:

- „VS Code“ pasirinkti **„Foundry Toolkit“** veiklos juostoje. Skiltyje
  **„My Resources“**, išskleiskite savo projektą, tada – **„Tools“**. Skirtuke **„Toolboxes“**
  nukopijuokite reikšmę iš stulpelio **„Endpoint URL“** .
- Arba paleiskite `azd ai toolbox show <toolbox-name>` ir sudarykite URL pagal aukščiau pateiktą
  vartotojo šabloną.

Įrašykite jį į aplinkos kintamąjį. „PowerShell“ aplinkoje:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

„bash“ aplinkoje:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1 veiksmas: prisijunkite ir gaukite žetoną

Inspector reikia prieigos žetono su „Bearer“ schema. Gaukite trumpalaikį „Entra“ žetoną „Foundry“ paslaugai ir
įrašykite jį į aplinkos kintamąjį. Niekada neįtraukite žetono į URL.

„PowerShell“ aplinkoje:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

„bash“ aplinkoje:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Saugokite žetoną kaip slaptažodį. Jo nerodykite, nesidalykite juo ir neįtraukite į kodo saugyklą.
> Komandinėje eilutėje įvesti žetonai gali patekti į apvalkalo istoriją arba procesų
> sąrašus, todėl baigę išvalykite kintamąjį (žr.
> [Išteklių išvalymas](#clean-up-when-you-finish)).

## 2 veiksmas: išvardykite įrankius naudodami MCP Inspector

Paleiskite prisegtą Inspector CLI įrankių rinkiniui patikrinti. Jis siunčia `tools/list` ir
parodo rezultatą.

„PowerShell“ aplinkoje:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

„bash“ aplinkoje:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Kiekvienas rezultato įrankis turi `name`, `description`, `inputSchema`ir
o įrankių rinkinio įrankiai – `_meta.tool_configuration.require_approval` reikšmę. „
Inspector“ išvestyje paslepia slaptas antraštes. Daugiau informacijos apie Inspector
parinktis rasite skiltyje [Serverio tikrinimas ir derinimas](../13-mcp-inspector/README.md).

## 3 veiksmas: išvardykite įrankius naudodami „Python“

Šis [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) scenarijus prisijungia naudodamas
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ir pakartotinai naudoja jūsų `az login` sesiją. Jis prisijungia prie įrankių rinkinio, išvardija visus
įrankius ir parodo kiekvieno įrankio pavadinimą, patvirtinimo nuostatą bei aprašą. Jis niekada
neiškviečia įrankio ir neparodo žetono.

Iš `16-foundry-toolbox/python` aplanko:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Scenarijus skaito `TOOLBOX_ENDPOINT` iš aplinkos. Galite nukopijuoti
`.env.example` į `.env` ir ten įklijuoti galinį tašką; `.env` „Git“ nepaiso
šio kintamojo. Jei kintamojo nėra, scenarijus sustoja dar prieš prisijungdamas.

Pagrindinė scenarijaus dalis siunčia žetoną antraštėje ir prašo pateikti įrankius:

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

`mode="auto"` leidžia klientui grįžti prie senesnio prisijungimo rankos paspaudimo, jei
to reikia serveriui. Scenarijus parodo protokolo versiją, dėl kurios klientas iš tiesų
susitarė, todėl matysite, kurią versiją naudojo jūsų įrankių rinkinys.

Pavyzdinė išvestis (pateikta tik kaip pavyzdys; jūsų įrankių pavadinimai, versijos ir aprašai
skirsis):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Jei agentas naudotų `send_email` , jo kodas prieš iškviesdamas įrankį turėtų paprašyti
naudotojo leidimo.

## Kitos programavimo kalbos

„Microsoft“ palaiko įrankių rinkinių integracijas tik su **„Python“ ir „.NET“** , todėl šioje
pamokoje nepateikiama „TypeScript“, „Java“ ar „Rust“ pavyzdžių. Norint iškviesti įrankių rinkinį iš
kitos kalbos, reikėtų naudoti paprastą MCP „Streamable HTTP“ klientą, gauti savo
„Entra“ žetoną, skirtą `https://ai.azure.com/.default`, ir pačiam įgyvendinti priglobto agento
vykdymo aplinkos sutartį
([Įrankių rinkinio naudojimas su priglobtu agentu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Kitų kalbų pavyzdžius planuojama parengti, kai tai bus galima parodyti be
pasirinktinio prisijungimo kodo.

## Trikčių šalinimas

| Požymis | Ką patikrinti |
| --- | --- |
| HTTP 401 | Žetono galiojimas baigėsi arba naudota netinkama aprėptis. Gaukite naują žetoną, skirtą `https://ai.azure.com/.default`. |
| HTTP 403 | Tikrinama prieiga dviem etapais: jūsų tapatybės prieiga prie įrankių rinkinio ir įrankių rinkinio prieiga prie kiekvieno tolesnio įrankio. Pirmiausia patikrinkite projektą, versiją ir savo vaidmenį; žr. [Įrankių rinkinio autentifikavimas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Įrankių nėra arba jų mažiau nei tikėtasi | Patikrinkite įrankių rinkinio pavadinimą ir ar numatytojoje versijoje yra įrankių. Jei tai MCP, A2A ar „OpenAPI“ įrankiai, patikrinkite jų ryšius ir teises. Integruotieji įrankiai gali būti dar diegiami; palaukite kelias sekundes ir bandykite dar kartą. |
| Naujos versijos įrankiai nerodomi | Vartotojo galinis punktas pateikia tik numatytąją versiją. [Perkelkite versiją](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), arba išbandykite ją naudodami kūrėjo galinį punktą. |
| Dar kas nors | Peržiūrėkite [Trikčių šalinimas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ir [Aptikimo trikčių diagnostika](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Niekada neįtraukite prieigos raktų į pagalbos užklausas. |

## Pasitikrinkite, ar supratote

1. Kuris yra valdomas MCP galinis punktas: Foundry Toolkit ar Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit yra VS Code plėtinys.*
2. Įrankis pažymėtas `require_approval=always`. Ar įrankių rinkinys atmes
   `tools/call` kurio niekas nepatvirtino? *Ne. Jūsų agento kodas turi paprašyti naudotojo
   pirmiausia.*
3. Kodėl agentuose naudoti vartotojo galinį punktą? *Jis visada pateikia numatytąją
   versiją, todėl galite perkelti naują versiją nekeisdami agento kodo.*

## Santrauka ir kitas žingsnis

Foundry įrankių rinkinys suteikia prieigą prie įvairių įrankių per vieną MCP galinį punktą, prie kurio prisijungiama
naudojant Microsoft Entra ID. Naudodami Inspector ir Python išvardijote jo įrankius
nė vieno iš jų nevykdydami. Nepamirškite [išvalyti](#clean-up-when-you-finish),
ir grįžti į [mokymosi kelią](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->