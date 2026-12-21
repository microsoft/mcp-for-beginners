# .NET Streamable HTTP serveris

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

Paleiskite vietinį skaičiuoklės serverį per Streamable HTTP.

## Ko išmoksite

Rasti HTTP serverio sudėties įrankį ir jį iškviesti.

## Būtinosios sąlygos

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (vykdymo aplinką 10.0.15) ir [Node.js 26.14.0 LTS](https://nodejs.org/) (skirtą Inspector 2.18.0).
Vykdykite toliau pateiktas komandas iš šio katalogo.
Peržiūrėkite [Streamable HTTP pamoką](../../README.md).

SDK aptarnauja būsenos neturinčias užklausas su `server/discover`, kiekvienos užklausos versijos ir galimybių metaduomenimis bei `resultType` laukais. Dabartiniai HTTP klientai siunčia `Mcp-Method` o įrankių iškvietimams – `Mcp-Name`; nėra nei inicijavimo pasisveikinimo, nei protokolo seanso.

## -1- Įdiekite priklausomybes

```bash
dotnet restore
```

## -2- Paleiskite pavyzdį

```bash
dotnet run
```

Serveris pagal numatytuosius nustatymus susieja `127.0.0.1:3001` ir teikia MCP per Streamable
HTTP adresu `/mcp`. Numatytoji Host leidžiamų reikšmių sąrašo konfigūracija leidžia tik atgalinio ryšio vardus ir
adresus. Užklausos be `Origin` antraštės priimamos; pateikta
`Origin` antraštė turi tiksliai atitikti užklausos schemą ir pagrindinę dalį. Ši vietinė
demonstracinė programa neturi autentifikavimo. Prieš nuotolinį viešinimą įjunkite HTTPS ir autorizavimą bei sukonfigūruokite
`AllowedHosts` savo diegimo pagrindinio kompiuterio vardui.

## -3- Išbandykite pavyzdį

Prieš vykdydami toliau pateiktą komandą atidarykite atskirą terminalą (ir įsitikinkite, kad serveris vis dar veikia).

Kai serveris veikia viename terminale, atidarykite kitą terminalą ir vykdykite šią komandą:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Taip turėtų būti paleistas žiniatinklio serveris su vaizdine sąsaja, kurioje galėsite išbandyti pavyzdį.

> Pasirinkite **Streamable HTTP** kaip perdavimo būdą ir nustatykite URL į `http://127.0.0.1:3001/mcp`.

Kai serveris prisijungs: 

- pabandykite išvardyti įrankius ir paleisti `add_numbers`, nurodę argumentus 2 ir 4, rezultate turėtumėte matyti 6.

> [!NOTE]
> C# metodas iškviečiamas `AddNumbers`; MCP C# SDK pateikia jį snake_case snake_case formatu kaip `add_numbers`.

### Testavimas CLI režimu

Galite paleisti tiesiogiai CLI režimu, vykdydami šią komandą:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Sąraše turėtų būti `add_numbers` su sveikaisiais skaičiais kaip įvestimis `a` ir `b`. Išsamiuose
atsakymuose taip pat yra `resultType`, `ttlMs`, taip pat `cacheScope`.

Norėdami iškviesti įrankį, įveskite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Įrankio rezultate turėtų būti `3`.

> [!TIP]
> Sužinokite daugiau apie [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatinis protokolo testas

Jei turite visą saugyklos kloną, vadovaukitės [.NET testavimo instrukcijomis](../../../tests/dotnet/README.md). Testų rinkinys tikrina aptikimą, sąrašų gavimą, `add_numbers`nepalaikomos versijos klaidas, HTTP metaduomenų antraštes, protokolo seansų nebuvimą ir nepatikimų kilmių, į sąrašą neįtrauktų pagrindinių kompiuterių bei atskirų GET srautų atmetimą.

Jei jūsų npm registre nėra prisegtos Inspector laidos, susietose
testavimo instrukcijose paaiškinama, kaip ją sukurti iš pradinio kodo. Palikite
`--protocol-era modern` kad būtų išvengta pasenusio numatytojo CLI režimo.

## Trikčių šalinimas

Jei Inspector nepavyksta prisijungti, patikrinkite, ar serveris veikia 3001 prievade ir
ar pasirinkote Streamable HTTP su anksčiau nurodytu galiniu punktu.

## Pasitikrinkite, ką išmokote

Ar ši vietinio kompiuterio demonstracinė programa autentifikuoja skambinančiuosius? Ne. Prieš suteikdami nuotolinę prieigą, pridėkite tinkamą autorizavimą
ir diegimo valdiklius.

## Santrauka

Vietinis serveris apdoroja skaičiuoklės įrankio iškvietimus per Streamable HTTP.

## Kas toliau

Tęskite naudodami [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->