# Atvejo analizė: dokumentacijos paieška ir studijų planai naudojant MCP

Per MCP įrankį įkelkite dokumentaciją į terminalą arba redaktorių. Šioje
pamokoje dokumentacijos paieškai naudojamas oficialus Python SDK, o tada ši
paieškos galimybė panaudojama savaitėmis suskirstytam studijų planui sudaryti.

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Trukmė:** 45–90 minučių, neįskaitant diegimo ir
atsisiuntimų. Pradėkite nuo [3 modulio kliento užduoties](../../03-GettingStarted/02-client/README.md)
ir [8 modulio](../../08-BestPractices/README.md). Jums reikia Python 3.10 ar naujesnės versijos
ir terminalo; diegimui būtina interneto prieiga. Numatytoji vietinė užduotis
nereikalauja nei paskyros, nei nuolatinio tinklo ryšio.

Klientas yra programa, kuri prašo įrankio; serveris teikia įrankį.
*stdio* reiškia, kad programos apsikeičia pranešimais per standartinę įvestį ir išvestį.
Šiame vadove tiek vietiniam serveriui, tiek pasirenkamam nuotoliniam pavyzdžiui naudojamas Streamable HTTP. Jei nenaudojate
arba naudojate `--server` (Python `--server demo`)klientas
paleidžia vietinį serverį ir vietoj to naudoja stdio.

## Mokymosi tikslai

- Prijungti klientą prie MCP serverio per stdio arba Streamable HTTP.
- Patikrinti MCP 2026-07-28 palaikymą atliekant tikrą aptikimo užklausą.
- Aptikti ir iškviesti `microsoft_docs_search` su užklausa.
- Apdoroti tipizuotus tekstinius rezultatus, struktūruotą išvestį ir įrankio klaidas.
- Paversti temą ir trukmę studijų planu, pagrįstu gauta dokumentacija.
- Konfigūruoti redaktoriaus klientą, nepainiojant kliento konfigūracijos su
  serverio protokolo suderinamumu.

## Protokolo ir teikėjo ribos

Vykdomuose Python pavyzdžiuose naudojamas `mcp==2.3.0` ir MCP **2026-07-28** pagal numatytuosius nustatymus.
Jie naudoja tikrą vietinį SDK serverį su aiškiai pažymėtu, atrinktu neprisijungus pasiekiamu
nuorodų rinkiniu. Modelio ar debesijos paskyros nereikia.

2026 m. gruodžio 3 d. **2026 m. gruodžio 3 d.**, viešasis Microsoft Learn galinis punktas atmetė tikrą
modernią aptikimo užklausą su `Method 'server/discover' is not available.`
Aiškiai pasirinkus senosios versijos suderinamumo režimą buvo suderinta **2025-06-18** ir sėkmingai
gauta dokumentacija. Todėl pavyzdyje niekada tyliai negrįžtama prie senesnės versijos: vietinis
modernus veikimas ir išorinis suderinamumas su senesne versija yra atskiros užduotys.

Modernus MCP yra pagrįstas užklausomis, o ne inicijavimo sesija. Žr.
[versijų kūrimas ir suderinamumas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP yra transportas; tai nereiškia, kad kiekvienas paieškos rezultatas
perduodamas žetonas po žetono. Pavyzdžiuose laukiama tipizuoto įrankio rezultato.

## 1 scenarijus: dokumentacijos paieška

Raskite abi šakas [sprendimų rodyklėje](./solution/README.md). Vadovaukitės
[Python sąrankos instrukcijomis](./solution/python/README.md), paleiskite vietinį HTTP
serverį, kaip ten aprašyta, tada paleiskite iš `solution/python` katalogo
kitame terminale:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klientas perduoda `server/discover`, patikrina `supportedVersions`, išvardija įrankius,
ir iškviečia `microsoft_docs_search`. Jis išspausdina grąžintą dokumentaciją, o ne daro prielaidą,
kad visi teksto blokai turi vienodą konkretaus tiekėjo JSON struktūrą.

Interaktyviai naudodami praleiskite `--query` ir įveskite kelias užklausas.
Patikrinkite [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) ir bendrąjį
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) , kad galėtumėte sekti užklausos eigą.

### Užduotis: prisijunkite prie Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Jei griežtas aptikimas atmetamas, atkreipkite dėmesį į ne nulinį išėjimo kodą; nevadinkite to
sėkmingu moderniu prisijungimu. Jei norite sąmoningai naudoti senesnę išorinę
paslaugą, paleiskite dar kartą su aiškia suderinamumo vėliavėle:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Užrašykite stderr išvestą suderintą versiją. Palyginkite ją su vietine
modernia demonstracija. Sėkminga paieška pati savaime nepatvirtina protokolo laikotarpio.

## 2 scenarijus: savaitinio studijų plano sudarymas

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI priima tokias pačias temos ir trukmės įvestis kaip ir ankstesnė žiniatinklio pokalbio
užduotis. Jis gauna šaltinių medžiagą kiekvienai savaitei ir sukuria Markdown
skyrius apie pagrindus, vadovėlius ir baigiamojo projekto/peržiūrą. Praleiskite
argumentus, kad reikšmes įvestumėte interaktyviai.

Išvestis yra paieška pagrįstas planas, o ne LLM sugeneruotas atsakymas ar išsami
sertifikavimo programa. Neprisijungus naudojamos nuorodos sąmoningai ribotos.
Peržiūrėkite įgyvendinimą faile [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Užduotis: palyginkite neprisijungus ir tiesiogiai gaunamą studijų medžiagą

1. Sudarykite keturių savaičių vietinį planą `Azure Functions`.
2. Atkreipkite dėmesį į `OFFLINE DEMO` žymą ir sąmoningai mažą šaltinių rinkinį.
3. Sudarykite dviejų savaičių planą Learn platformoje, naudodami aiškią suderinamumo
   komandą, pateiktą [sprendimo README faile](./solution/python/README.md).
4. Palyginkite grąžintus šaltinius, nustatykite pasikartojantį turinį ir pakoreguokite savo
   mokymosi tikslus. Įrankio turinį laikykite šaltinio duomenimis, o ne vykdytinomis instrukcijomis.
5. Išbandykite nulinę trukmę ir patikrinkite, kad programa ją atmeta, užuot
   pateikusi neribotą arba tuščią planą.

## 3 scenarijus: dokumentacijos įrankių naudojimas VS Code

Norėdami nustatyti GitHub Copilot natyviai, naudokite darbo srities šakninio katalogo `.mcp.json` formatą
su `mcpServers`arba įtraukite serverį į **Copilot Global** MCP serverio
tinkinimus programoje VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Nedėkite šio natyvaus formato į `.vscode/mcp.json`; redaktoriaus valdoma byla
naudoja `servers` schemą, skirtą nebenaudojamai Local harness. Žr.
[redaktoriaus vadovą](./solution/scenario3/README.md) sąrankos informacijai.
VS Code pats tvarko protokolo suderinamumą; šis JSON nepatvirtina, kad
serveris palaiko MCP 2026-07-28. Grafinės sąsajos veiksmai čia neišbandyti.

## Pasitikrinkite, ką supratote

Kodėl neprisijungus gaunami rezultatai kartojasi skirtingomis savaitėmis? Vietinis serveris ieško
nedideliame atrinktame sąraše; jis neieško tiesioginiame žiniatinklyje. Kodėl sėkminga tiesioginė
paieška neįrodo dabartinio protokolo palaikymo? Išorinis serveris galėjo suderinti
senesnę versiją. Sąrankos klaidas ir laukiamą išvestį rasite
[Python sprendime](./solution/python/README.md#troubleshooting).

## Santrauka

Vietoje iškvietėte tik skaitymui skirtą įrankį ir panaudojote jo rezultatus studijų plane.
Patikrinkite šaltinius prieš imdamiesi veiksmų ir atskirkite suderinamumą su senesnėmis versijomis
nuo dabartinio protokolo aptikimo.

## Papildomi ištekliai

- [Oficialus Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP serveris](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP serverių konfigūravimas programoje VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Kas toliau

- Ankstesnis: [8 modulis: geroji praktika](../../08-BestPractices/README.md)
- Pasirinkite kitą atvejo analizę: [Atvejų analizių apžvalga](../README.md)
- Po atvejų analizių: [5 modulis: išplėstinės temos](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->