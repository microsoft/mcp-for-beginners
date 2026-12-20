# Paleiskite šį pavyzdį

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

Paleiskite .NET klientą, kuris prijungia modelį prie vietinio skaičiuotuvo serverio.

## Ko išmoksite

Paverskite MCP įrankius modelio įrankių apibrėžtimis ir vykdykite pasirinktą įrankį.

## Būtinosios sąlygos

> [!NOTE]
> Įdiekite aktyvų modelį, pvz., `gpt-5.1` „Microsoft Foundry“ ir sukonfigūruokite
> jo galinį punktą, API raktą ir diegimo pavadinimą.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (vykdymo aplinką 10.0.15).
Nukopijuokite visą saugyklą ir vykdykite komandas iš šio katalogo. Teikėjo
užklausos gali būti apmokestinamos. Fiksuota aritmetinė užklausa ir įrankių apibrėžtys
siunčiamos modelio teikėjui; pakeitę jas naudokite neskelbtinus duomenis neatskleidžiančius pavyzdžius.
Atspausdinami įrankio iškvietimo argumentai, todėl prieš bendrindami peržiūrėkite išvestį.

MCP klientas naudoja nurodytą protokolo versiją `2026-07-28` kad įrankių aptikimas ir kiekvienos užklausos metaduomenys nepastebimai negrįžtų prie senosios užklausų sekos. „OpenAI“ klientas modelį iškviečia tiesiogiai; šiame pavyzdyje nenaudojama serverio inicijuojama MCP atranka.

## Sukurkite serverį

Klientas paleidžia sukompiliuotą .NET serverį iš `02-client/solution/server`, todėl pirmiausia jį sukurkite:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Įdiekite bibliotekas

```sh
dotnet restore
```

Taip įdiegiama „OpenAI“ .NET kliento biblioteka ir „Model Context Protocol“ SDK.

## Paleiskite

```sh
dotnet run
```

Naudodami modelį, kuris pasirenka `add` įrankį, peržiūrėkite jo pavadinimą ir argumentus, tada
įveskite `y` kad patvirtintumėte. Atmetus veiksmą arba įvestį pateikus neinteraktyviuoju režimu, veiksmas saugiai nutraukiamas. Išvestis
gali atrodyti taip; modelio pasirinkimas ir atsakymas gali skirtis.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klientas pateikia serverio įrankių sąrašą, perduoda jų apibrėžtis modeliui
ir atspausdina rezultatą, kai modelis pasirenka įrankį. Šiame pavyzdyje įrankio rezultatas
modeliui nesiunčiamas, kad jis pateiktų dar vieną atsakymą.

## Išbandykite be debesijos kredencialų

Turėdami visą saugyklos kopiją, vadovaukitės [.NET testavimo instrukcijomis](../../../tests/dotnet/README.md). Testų rinkinys paleidžia vietinį fiktyvų modelio galinį punktą, patikrina sugeneruotą įrankio apibrėžtį ir įsitikina, kad neinteraktyvus įrankio iškvietimas atmetamas. Jis nesiunčia užklausų į debesiją ir nereikalauja kredencialų.

Norint vykdyti „Microsoft Foundry“ realiuoju režimu, reikia kredencialų ir aktyvaus diegimo.
Fiktyvus modelis netikrina prieigos prie debesijos ir modelio pasiekiamumo.

## Trikčių šalinimas

Jei klientas negali paleisti serverio, patikrinkite, ar `dotnet build` buvo sėkmingai įvykdyta
serverio kataloge. Jei kyla teikėjo klaidų, tame pačiame terminale patikrinkite galinį punktą, diegimo pavadinimą
ir API raktą; nesidalykite raktu.

## Pasitikrinkite, ar supratote

Ar neprisijungus veikiantis fiktyvus modelis patikrina prieigą prie jūsų debesijos diegimo? Ne. Jis išbando
klientą ir MCP serverį, nesiųsdamas užklausų į debesiją.

## Santrauka

Klientas pateikia modeliui MCP įrankių apibrėžtis ir iškviečia serverį.

## Kas toliau

Tęskite nuo [serverio naudojimo programoje „VS Code“](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->