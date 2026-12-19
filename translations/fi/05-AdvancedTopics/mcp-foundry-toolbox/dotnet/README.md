# .NET-esimerkki: Foundry Toolboxia käyttävä isännöity agentti

**Valinnainen – edellyttää pilvipalvelua.** Tämä esimerkki kuuluu
[oppituntiin 5.18](../README.md), joka ei kuulu maksuttomaan aloittelijoiden oppimispolkuun.

> [!WARNING]
> **Edellyttää Azurea (maksullisia resursseja).** Tarvitset Azure-tilauksen,
> Microsoft Foundry -projektin, jossa on toolbox, sekä käyttöönotetun mallin. Nämä
> resurssit voivat maksaa niin kauan kuin ne ovat olemassa. Noudata ohjeita kohdassa
> [Siivoa resurssit](#clean-up) kun olet valmis.

<!-- Separate callouts. -->

> Tässä oppitunnissa käytetään [MCP-määrityksen versiota 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Isännöidyn päätepisteen huomautus:** Tämä versio koskee kurssin paikallista koodia
ja työkaluja, ei isännöityä Foundry Toolbox -päätepistettä. Tämä esimerkki ei
vahvista, mitä MCP-versiota kyseinen päätepiste käyttää. Lue huomautus kohdassa
[oppitunti 5.18](../README.md) ennen kuin luotat mihinkään `2026-07-28` toimintaan, ja
seuraa edistymistä kohdassa [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Sisältö

| Projekti | Tarkoitus |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Isännöity agentti käyttää palvelua `http://localhost:8088`. Se hakee työkalunsa toolboxista, jossa on `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Lähettää agentille kysymyksen ja pyytää sinulta hyväksynnän ennen sellaisen työkalun suorittamista, joka sitä edellyttää. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Hyväksynnän tarkistus. Ei pakettiriippuvuuksia, joten testaaminen on helppoa. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Hyväksynnän tarkistuksen offline-sav testit. Azurea ei tarvita. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Asetustesi malli. Kopioi se tiedostoksi `.env`; älä koskaan lisää sitä versionhallintaan `.env`. |

`HostedAgent` käyttää paketteja `Microsoft.Agents.AI.Foundry` ja
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, jotka ovat
esijulkaisuversioita.

## Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure-tilaus, Foundry-projekti, käyttöönotettu keskustelumalli ja
  toolbox. Hyväksyntädemossa merkitse yksi toolboxin työkalu
  `require_approval=always`Katso
  [Toolboxin päätepisteen hakeminen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Ohjelman [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  on oltava kirjautuneena sisään `az login`, ja sillä on oltava projektin käyttöoikeus.

## Käyttöönotto

Suorita nämä komennot tästä `dotnet` kansiosta:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Muokkaa tiedostoa `.env` ja määritä:

- `FOUNDRY_PROJECT_ENDPOINT`: projektisi päätepiste,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: mallin käyttöönoton nimi.
- `TOOLBOX_NAME`: toolboxin nimi.

Agentti pysähtyy virheeseen, jos jokin näistä puuttuu. `AddFoundryToolboxes`
yhdistää toolboxin kuluttajan päätepisteeseen, joten tämä esimerkki käyttää aina
toolboxin oletusversiota. Jos haluat käyttää uutta versiota, ota se käyttöön. Katso
[Toolbox-version kiinnittäminen](../README.md#pin-a-toolbox-version).

## Offline-testien suorittaminen

```bash
dotnet run --project tests
```

Suoritus tulostaa `PASS` jokaisesta tarkistuksesta ja palauttaa nollasta poikkeavan poistumiskoodin, jos jokin
tarkistus epäonnistuu.

## Agentin ja kutsujan suorittaminen

1. Käynnistä isännöity agentti yhdessä pääteikkunassa:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Kysy toisessa pääteikkunassa kysymys, joka edellyttää hyväksyntätyökalua:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kun agentti haluaa käyttää hyväksyntää edellyttävää työkalua, kutsuja näyttää työkalun
   nimen ja argumentit ja kysyy `Approve this MCP tool call? (y/N):`Kirjoita `n`
   (tai paina Enteriä) ja varmista, ettei työkalu käynnisty. Suorita kutsuja
   uudelleen ja kirjoita `y` salliaksesi työkalun suorittamisen.

Jos ohjaat syötteen kutsujalle, se hylkää kaikki hyväksyntäpyynnöt
kysymättä. Kutsuja ei koskaan lähetä `"store": false`, koska isäntä tarvitsee
tallennettua tilaa, jotta se voi yhdistää vastauksesi pyyntöönsä. Katso
[Hyväksyntä on koodisi vastuulla](../README.md#approval-is-your-codes-job).

## Siivoaminen

1. Pysäytä agentti painamalla Ctrl+C ja poista `.env`.
2. Poista toolbox ja kaikki muut luomasi resurssit. Noudata ohjeita kohdassa
   [Siivoa resurssit](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->