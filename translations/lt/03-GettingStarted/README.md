# Darbo pradžia

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Sukurkite pirmąjį MCP serverį](../../../translated_images/lt/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

## Jūsų mokymosi kelias

Pirmiausia išmokite [pagrindines sąvokas](../01-CoreConcepts/README.md). Tada atlikite šias
pamokas nurodyta tvarka. A **serveris** pateikia įrankius arba duomenis; a **klientas** prie jo prisijungia
Didelis kalbos modelis (LLM) pirmose dviejose pamokose nėra būtinas.
Stdio reiškia standartinę įvestį ir išvestį: srautus, kuriuos pagrindinė programa naudoja keisdamasi
pranešimais su vietinio serverio procesu.

1. [Sukurkite pirmąjį serverį](01-first-server/README.md).
2. [Sukurkite klientą](02-client/README.md).
3. [Pridėkite LLM prie kliento](03-llm-client/README.md).
4. [Naudokite serverį programoje Visual Studio Code](04-vscode/README.md).
5. [Naudokite vietinį stdio transportą](05-stdio-server/README.md).
6. [Naudokite Streamable HTTP](06-http-streaming/README.md).
7. [Patikrinkite serverį ir šalinkite jo triktis](13-mcp-inspector/README.md).

Toliau susipažinkite su [MCP saugumu](../02-Security/README.md), tada – su
[paprastuoju autentifikavimu](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), ir
[Microsoft Entra saugumu](../05-AdvancedTopics/mcp-security-entra/README.md).
Grįžkite čia ir išmokite [testuoti](08-testing/README.md) ir
[diegti](09-deployment/README.md), o tada tęskite nuo
[praktinio įgyvendinimo](../04-PracticalImplementation/README.md).

### Papildomi mokymosi keliai

Susipažinkite su [Microsoft Foundry Toolkit](07-aitk/README.md) arba
[kitais MCP pagrindiniais įrenginiais](12-mcp-hosts/README.md) kai jau galėsite paleisti vietinį serverį.
Baigę pagrindinį mokymosi kelią, išbandykite [pažangų serverio naudojimą](10-advanced/README.md),
[būsenos neturinčias užklausas ir aiškiai nurodomas nuorodas](17-stateless-core/README.md),
[kelių etapų naudotojo įvestį](18-multi-round-trip/README.md) (įskaitant
URL režimą: pateikite užklausą naršyklėje neatskleisdami prisijungimo duomenų),
[prenumeratas ir pasikeitimų įvykius](19-subscriptions/README.md),
[perkelkite lapkričio mėnesio „peer“ ir įrodykite, kuris protokolas buvo naudojamas](20-migrate-legacy-peer/README.md), arba
[MCP Apps](15-mcp-apps/README.md). Tai temos, kurios peržengia pradedančiųjų mokymosi kelio ribas.

Atskirų Sampling demonstracijų nebeliko. Žr.
[kur perkelta 3.14 pamoka](14-sampling/README.md): paprašykite naudotojo 3.18 pamokoje arba tiesiogiai iškvieskite
modelį 5.6 pamokoje.

**Pasirinktinai – reikalinga debesija:** [Kas yra Foundry Toolbox?](16-foundry-toolbox/README.md)
pateikiami Microsoft Foundry įrankių rinkinio įrankiai. Tam reikia Azure (mokamų išteklių)
ir tai neįtraukta į nemokamą pradedančiųjų mokymosi kelią.

Model Context Protocol (MCP) yra atvirasis protokolas, standartizuojantis, kaip programos pateikia kontekstą LLM. Galvokite apie MCP kaip apie AI programoms skirtą USB-C jungtį – ji suteikia standartizuotą būdą prijungti AI modelius prie įvairių duomenų šaltinių ir įrankių.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Parengti MCP kūrimo aplinkas C#, Java, Python, TypeScript ir JavaScript kalboms
- Kurti ir diegti pagrindinius MCP serverius su pasirinktinėmis funkcijomis (ištekliais, raginimais ir įrankiais)
- Kurti pagrindines programas, kurios jungiasi prie MCP serverių
- Testuoti MCP realizacijas ir šalinti jų triktis
- Suprasti įprastas sąrankos problemas ir jų sprendimus
- Prijungti MCP realizacijas prie populiarių LLM paslaugų

## MCP aplinkos parengimas

Prieš pradedant dirbti su MCP, svarbu parengti kūrimo aplinką ir suprasti pagrindinę darbo eigą. Šiame skyriuje apžvelgsime pradinius sąrankos veiksmus, kad galėtumėte sklandžiai pradėti dirbti su MCP.

### Būtinosios sąlygos

Prieš pradėdami kurti MCP sprendimus, įsitikinkite, kad turite:

- **Kūrimo aplinka**: Pasirinktai kalbai (C#, Java, Python, TypeScript arba JavaScript)
- **IDE/arba redaktorių**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm arba bet kurį šiuolaikinį kodo redaktorių
- **Paketų tvarkytuvės**: NuGet, Maven/Gradle, pip arba npm/yarn
- **API raktai**: Tik pavyzdžiams, kurie iškviečia išorinę AI paslaugą; pirmajam
  vietiniam serveriui ir klientui jų nereikia. Nelaikykite raktų šaltinio kodo saugykloje.


### Oficialūs SDK

Tolesniuose skyriuose aptarsime sprendimus, sukurtus naudojant Python, TypeScript,
Java ir .NET. Štai oficialūs SDK.

MCP SDK palaikymas `2026-07-28` įvairioms kalboms diegiamas atskirai.
Prieš paleisdami pavyzdį, patikrinkite jo paketo versiją ir SDK leidimo pastabas,
kad sužinotumėte, kurios protokolo versijos palaikomos. Žr.
[oficialų SDK sąrašą](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – prižiūrimas bendradarbiaujant su Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) – prižiūrimas bendradarbiaujant su Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) – oficialus TypeScript įgyvendinimas
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) – oficialus Python įgyvendinimas (`MCPServer`, vadintas `FastMCP` iki SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – oficialus Kotlin įgyvendinimas
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) – prižiūrimas bendradarbiaujant su Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) – oficialus Rust įgyvendinimas
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) – oficialus Go įgyvendinimas

## Pasitikrinkite, ką išmokote

1. Kuo skiriasi MCP klientas ir MCP serveris?
2. Kuris transportas paleidžia vietinį serverį kaip antrinį procesą?
3. Ką reikėtų išnagrinėti prieš suteikiant kitiems naudotojams prieigą prie serverio?

MCP klientas jungiasi prie serverio, kuris pateikia tokias galimybes kaip įrankiai.
Stdio transportas naudoja vietinį antrinį procesą. Prieš
suteikdami kitiems prieigą prie serverio, išnagrinėkite saugumo etapą.

## Svarbiausios išvados

- MCP kūrimo aplinką lengva parengti naudojant konkrečiai kalbai skirtus SDK
- Kuriant MCP serverius reikia sukurti ir užregistruoti įrankius su aiškiomis schemomis
- MCP klientai jungiasi prie serverių ir modelių, kad galėtų naudotis išplėstomis galimybėmis
- Testavimas ir derinimas yra būtini patikimoms MCP realizacijoms
- Diegimo galimybės apima ir vietinį kūrimą, ir debesija pagrįstus sprendimus

## Praktika

Turime pavyzdžių rinkinį, papildantį pratimus, kuriuos rasite visuose šio skyriaus skyriuose. Be to, kiekviename skyriuje yra savų pratimų ir užduočių

- [Java skaičiuotuvas](./samples/java/calculator/README.md)
- [.NET skaičiuotuvas](./samples/csharp/README.md)
- [JavaScript skaičiuotuvas](./samples/javascript/README.md)
- [TypeScript skaičiuotuvas](./samples/typescript/README.md)
- [Python skaičiuotuvas](./samples/python/README.md)

## Papildomi ištekliai

- [Kurkite agentus naudodami Model Context Protocol platformoje Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Kas toliau

Pradėkite nuo pirmosios pamokos: [Pirmojo MCP serverio kūrimas](01-first-server/README.md)

Baigę darbą su Inspector, prieš tęsdami 4 modulį atlikite saugumo ir testavimo etapus, nurodytus
[savo mokymosi kelyje](#your-learning-path) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->