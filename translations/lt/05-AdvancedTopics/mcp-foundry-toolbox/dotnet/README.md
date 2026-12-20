# .NET pavyzdys: priglobtas agentas su Foundry Toolbox

**Pasirinktinai – reikalingas debesis.** Šis pavyzdys priklauso
[5.18 pamokai](../README.md), kuri nepatenka į nemokamą pradedančiųjų kursą.

> [!WARNING]
> **Reikalinga Azure prenumerata su (mokamais ištekliais).** Reikalinga Azure prenumerata,
> „Microsoft Foundry“ projektas su įrankių dėže ir įdiegtas modelis. Šie
> ištekliai gali kainuoti, kol jie naudojami. Baigę vadovaukitės
> [Išvalymas](#clean-up) kai baigsite.

<!-- Separate callouts. -->

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Priglobto galinio punkto išlyga:** Šis tikslas taikomas šio kurso vietiniam kodui
ir įrankiams, bet ne priglobtam „Foundry Toolbox“ galiniam punktui. Šis pavyzdys nepatvirtina,
kurią MCP versiją naudoja tas galinis punktas. Prieš pasikliaudami kokiu nors
[5.18 pamokoje](../README.md) elgesiu, perskaitykite išlygą ir `2026-07-28` veiksmus
stebėkite skiltyje [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Kas čia pateikta

| Projektas | Paskirtis |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Priglobtas agentas `http://localhost:8088`. Įrankius jis gauna iš įrankių dėžės su `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Siunčia agentui klausimą ir prieš paleidžiant bet kurį patvirtinimo reikalaujantį įrankį paprašo jūsų leidimo. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Patvirtinimo patikra. Nėra paketų priklausomybių, todėl lengva išbandyti. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Patvirtinimo patikros neprisijungus atliekami greitieji testai. Azure nereikia. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Jūsų nustatymų šablonas. Nukopijuokite jį į `.env`; niekada neįtraukite į commit `.env`. |

`HostedAgent` naudoja `Microsoft.Agents.AI.Foundry` ir
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, kurie yra
išankstinės versijos paketai.

## Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure prenumerata, Foundry projektas, įdiegtas pokalbių modelis ir
  įrankių dėžė. Patvirtinimo demonstracijai pažymėkite vieną įrankių dėžės įrankį
  `require_approval=always`. Žr.
  [Gauti įrankių dėžės galinį punktą](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Reikalinga [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prisijungusi naudojant `az login`, turinti prieigą prie projekto.

## Sąranka

Vykdykite šias komandas iš šio `dotnet` aplanko:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Redaguokite `.env` ir nustatykite:

- `FOUNDRY_PROJECT_ENDPOINT`: projekto galinis punktas,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: modelio diegimo pavadinimas.
- `TOOLBOX_NAME`: įrankių dėžės pavadinimas.

Jei kurio nors iš šių parametrų trūksta, agentas sustabdomas ir pateikiama klaida. `AddFoundryToolboxes`
jungiasi prie įrankių dėžės vartotojo galinio punkto, todėl šiame pavyzdyje visada naudojama
numatytoji įrankių dėžės versija. Norėdami naudoti naują versiją, ją paskelbkite; žr.
[Prisegti įrankių dėžės versiją](../README.md#pin-a-toolbox-version).

## Vykdyti neprisijungus atliekamus testus

```bash
dotnet run --project tests
```

Paleidus išvedama `PASS` kiekvienos patikros rezultatas ir grąžinamas nenulinis kodas, jei kuri nors
patikra nepavyksta.

## Paleisti agentą ir kvietėją

1. Pirmame terminale paleiskite priglobtą agentą:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Antrame terminale užduokite klausimą, kuriam reikia jūsų patvirtinimo įrankio:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kai agentas nori naudoti patvirtinimo reikalaujantį įrankį, kvietėjas parodo įrankio
   pavadinimą ir argumentus bei klausia `Approve this MCP tool call? (y/N):`. Įveskite `n`
   (arba paspauskite Enter) ir patvirtinkite, kad įrankis nepaleidžiamas. Paleiskite kvietėją
   dar kartą ir įveskite `y` kad įrankis būtų paleistas.

Jei nukreipiate įvestį į kvietėją, jis atmeta kiekvieną patvirtinimo užklausą
neprašydamas. Kvietėjas niekada nesiunčia `"store": false`, nes pagrindinei programai reikia
išsaugotos būsenos, kad susietų jūsų atsakymą su užklausa. Žr.
[Patvirtinimą turi atlikti jūsų kodas](../README.md#approval-is-your-codes-job).

## Išvalymas

1. Sustabdykite agentą paspausdami Ctrl+C ir ištrinkite `.env`.
2. Ištrinkite įrankių dėžę ir visus kitus sukurtus išteklius. Vadovaukitės
   [Išvalymas kai baigsite](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->