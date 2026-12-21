# Šio pavyzdžio paleidimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis klientas naudoja didelį kalbos modelį (LLM) iš teikėjo: jis išvardija
MCP serverio įrankius, perduoda juos modeliui ir iškviečia modelio pasirinktą įrankį.

## Ko išmoksite

Perduoti modeliui MCP įrankių aprašus ir vykdyti jo pasirinktą įrankį.

## Būtinosios sąlygos

Jums reikia [Node.js](https://nodejs.org/) 26.14.0 LTS versijos ir modelio diegimo aplinkoje
Microsoft Foundry (Azure OpenAI). Naudokite palaikomą Node.js LTS versiją.
Toliau pateiktas komandas vykdykite iš šio katalogo. Užklausos teikėjui gali būti apmokestinamos.

## -1- Įdiekite priklausomybes

```bash
npm ci
```

## -2- Sukonfigūruokite Microsoft Foundry

Norėdami atlikti patikrą neprisijungę, paleiskite `npm test`. Tai sukuria pavyzdį, imituoja modelio
galinį punktą localhost ir patikrina patvirtinimą bei atsisakymą, kai sąveika nevykdoma. Šis
testas nepatikrina veikiančio Microsoft Foundry diegimo.

Įdiekite aktyvų modelį, pavyzdžiui, `gpt-5.1` Microsoft Foundry, tada nustatykite:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Programoje „PowerShell“ tas pačias reikšmes nustatykite taip:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Vietoj vietaženklių įrašykite savo reikšmes. `AZURE_OPENAI_DEPLOYMENT` yra
diegimo pavadinimas, kuris gali skirtis nuo modelio pavadinimo. Neįtraukite raktų į versijų valdymą.
Teikėjas gauna raginimą ir įrankių aprašus. Naudokite neskelbtinos informacijos
neturinčius pavyzdžius ir peržiūrėkite teikėjo duomenų tvarkymo politikas.

## -3- Sukurkite pavyzdį

```bash
npm run build
```

## -4- Paleiskite klientą

```sh
npm run client
```

Klientas paleidžia serverį (`build/index.js`) per standartinę įvestį ir
išvestį ((stdio)) ir baigęs darbą išeina. Turėtumėte matyti panašų rezultatą:
Jei modelis pasirenka įrankį, peržiūrėkite jo pavadinimą ir argumentus, tada įveskite `y` kad
jį patvirtintumėte. Atsisakius arba įvesties režimui nesąveikaujant su naudotoju, veiksmas saugiai atmetamas. Modelis gali
atsakyti nepasirinkęs įrankio.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Šiame pavyzdyje išspausdinamas įrankio rezultatas, bet jis neperduodamas
modeliui, kad šis pateiktų galutinį atsakymą. Žurnaluose yra įrankio argumentų ir rezultatų, todėl naudokite
duomenų, kuriuose nėra neskelbtinos informacijos, ir prieš bendrindami peržiūrėkite žurnalus.

## Trikčių šalinimas

Jei klientas praneša, kad būtini `AZURE_OPENAI_ENDPOINT` ir
`AZURE_OPENAI_API_KEY` , abu nustatykite terminale, kuriame paleidžiate
klientą. Jei diegimo nepavyksta rasti, patikrinkite galinį punktą ir
`AZURE_OPENAI_DEPLOYMENT` pagal savo Foundry diegimo informaciją.

## Pasitikrinkite, ar supratote

Ar testas neprisijungus įrodo, kad Foundry diegimas veikia? Ne. Jis imituoja
modelio galinį punktą ir netikrina prieigos prie debesijos leidimų.

## Santrauka

Modelis pasirenka įrankį, o MCP klientas jį vykdo.

## Kas toliau

Tęskite [naudodami serverį programoje VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->