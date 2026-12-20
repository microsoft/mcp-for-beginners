# GitHub Copilot Agent režimo serverio naudojimas

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Planuojama trukmė:** 45–90 minučių, neįskaitant parengimo.
**Būtina sąlyga:** [Kliento kūrimas](../02-client/README.md), vietinis MCP
serveris, Visual Studio Code ir GitHub Copilot plėtinys.
Pratimui naudojama Node.js 26.14.0 LTS ir visa saugyklos kopija.

**Kelionė:** [Ankstesnė: klientas su LLM](../03-llm-client/README.md) |
[Kita: stdio transportas](../05-stdio-server/README.md).

Visual Studio Code su GitHub Copilot yra MCP priegloba. Priegloba kiekvienam serveriui sukuria
MCP klientą, todėl to serverio įrankiai tampa pasiekiami jūsų
redaktoriuje. Pavyzdžiui, GitHub MCP serveris gali leisti jums dirbti su GitHub naudojant
raginimus, o ne įvedant kiekvieną komandą terminale.

## Apžvalga

Šioje pamokoje aptariama, kaip prijungti MCP serverį prie Copilot seanso
programoje Visual Studio Code.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Naudoti MCP serverį per Visual Studio Code.
- Paleisti tokias funkcijas kaip įrankiai per GitHub Copilot.
- Sukonfigūruoti Visual Studio Code, kad aptiktų ir valdytų jūsų MCP serverį.

## Naudojimas

Naudokite VS Code sąsają, kad įtrauktumėte serverį į Copilot seansą. Peržiūrėkite
serverio komandą ir teises prieš jį paleisdami.

### Ankstesnės sąsajos pavyzdžiai

Šios ekrano kopijos rodo ankstesnę sąsają. Copilot seansams atlikite toliau
pateiktus dabartinius veiksmus.

![Ankstesnis pokalbio režimo meniu, kuriame pasirinktas Agent.](../../../../translated_images/lt/chat-mode-agent.729a22473f822216.webp)
![Ankstesnis įrankių parinkiklis, kuriame pateikti fetch ir memory serverių įrankiai.](../../../../translated_images/lt/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Ankstesnis serverių sąrašas, kuriame rodomi sustabdyti fetch ir memory serveriai.](../../../../translated_images/lt/mcp-list-servers.fce89eefe3f30032.webp)

Kituose skyriuose išsamiau aptarsime, kaip naudoti grafinę sąsają.

## Veikimo būdas

Štai kaip turėtume elgtis bendrais bruožais:

- Sukonfigūruoti failą, kad būtų aptiktas MCP serveris.
- Paleisti/prisijungti prie minėto serverio, kad jis pateiktų savo galimybes.
- Naudoti šias galimybes per GitHub Copilot Chat sąsają.

Puiku, dabar, kai suprantame eigą, pabandykime per pratimą naudoti MCP serverį programoje Visual Studio Code.

## Pratimas: serverio naudojimas

Šiame pratime sukonfigūruosime Visual Studio Code, kad aptiktų jūsų MCP serverį ir jį būtų galima naudoti GitHub Copilot Chat sąsajoje.

### -1- Sukurkite serverį

Šiame pavyzdyje daroma prielaida, kad atidarėte šią saugyklą VS Code; pradėkite nuo
[pirmojo TypeScript serverio](../01-first-server/solution/typescript/README.md).
Pirmiausia sukurkite tą serverį atskirame projekto aplanke:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Įtraukite serverį į Copilot

1. VS Code pokalbio seanse pasirinkite **Copilot** kaip seanso tikslą.
1. Atidarykite komandų paletę, paleiskite **MCP: Add Server**, ir pasirinkite **Command
   (stdio)**.
1. Įveskite `node` ir nurodykite absoliutų sukompiliuoto
   `01-first-server/solution/typescript/build/index.js` failo kelią savo darbinėje kopijoje.
   Jei kelyje yra tarpų, įrašykite jį kabutėse.
1. Pavadinkite serverį `hello-mcp`, tada pasirinkite **Global** > **Copilot Global**.
   Prieš patvirtindami peržiūrėkite serverio patikimumo raginimą.

Vadovaujamoje sąrankoje naudojama Copilot savoji konfigūracija. Senesnis
`.vscode/mcp.json` `servers` formatas valdomas redaktoriaus ir priklauso
nebenaudojamam Local vykdymo karkasui; tinkamus esamus įrašus galima persiųsti, tačiau
jų nereikėtų naudoti kaip numatytojo naujos Copilot sąrankos varianto. Žr.
[konfigūracijos nuorodą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
dėl bendrinimo darbo srityje ir suderinamumo.

### -3- Paleiskite įrankį

1. Paprašykite Copilot panaudoti `hello-mcp` sudėties įrankį, kad sudėtų 22 ir 1.
1. Jei būsite paraginti, peržiūrėkite ir patvirtinkite įrankio iškvietimą. Patikrinkite iškvietimo informaciją
   ir įsitikinkite, kad naudotas `add` įrankis ir grąžinta 23.

Jei serveris nepasileidžia, patikrinkite absoliutų kelią, įsitikinkite, kad `node` yra
jūsų PATH kintamajame, ir peržiūrėkite serverio išvestį naudodami **MCP: List Servers**. Jei reikia
daugiau pagalbos, žr. [MCP trikčių šalinimą](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Užduotis

Įtraukite serverį į Copilot, iškvieskite jo `add` įrankį ir patikrinkite rezultatą.
Tada išjunkite serverį, kai jo nebereikės.

## Sprendimas

[Sprendimas](./solution/README.md)

## Pagrindinės išvados

Šio skyriaus pagrindinės išvados:

- Visual Studio Code su GitHub Copilot yra priegloba, kuri sukuria klientą
  kiekvienam prijungiamam MCP serveriui.
- GitHub Copilot Chat sąsaja naudojama sąveikai su serveriais.
- Savoji Copilot konfigūracija skiriasi nuo senesnio, redaktoriaus valdomo formato.
  Nedėkite API raktų į bendrinamus konfigūracijos failus.

## Pasitikrinkite, ką išmokote

Kodėl reikia tikrinti ir įrankio iškvietimą, ir pokalbio atsakymą? Iškvietimo informacija
parodo, kuris MCP įrankis buvo iškviestas ir ką jis grąžino.

## Pavyzdžiai

- [Java skaičiuotuvas](../samples/java/calculator/README.md)
- [.NET skaičiuotuvas](../samples/csharp/README.md)
- [JavaScript skaičiuotuvas](../samples/javascript/README.md)
- [TypeScript skaičiuotuvas](../samples/typescript/README.md)
- [Python skaičiuotuvas](../samples/python/README.md)

## Papildomi ištekliai

- [Visual Studio dokumentacija](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Kas toliau?

- Toliau: [stdio serverio kūrimas](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->