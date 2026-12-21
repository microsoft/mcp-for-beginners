# .NET primjer: hostirani agent s Foundry Toolboxom

**Neobavezno – potreban je oblak.** Ovaj je primjer dio
[lekcije 5.18](../README.md), koja je izvan besplatnog početničkog programa.

> [!WARNING]
> **Potreban je Azure ((plaćeni resursi)).** Potreban vam je Azure pretplatnički račun,
> projekt Microsoft Foundryja s alatnim skupom i implementirani model. Ti
> resursi mogu stvarati troškove dok postoje. Kad završite, slijedite upute za
> [čišćenje](#clean-up) .

<!-- Separate callouts. -->

> Ova je lekcija namijenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Napomena o hostiranoj krajnjoj točki:** Ta se ciljna verzija odnosi na lokalni kod ovog tečaja
i alate, a ne na hostiranu krajnju točku Foundry Toolboxa. Ovaj primjer ne
potvrđuje koju verziju MCP-a ta krajnja točka podržava. Prije nego što se oslonite na bilo kakvo
[lekciji 5.18](../README.md) ponašanje, pročitajte napomenu u `2026-07-28` ponašanje, a
pratite napredak u [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Što se ovdje nalazi

| Projekt | Namjena |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hostirani agent na `http://localhost:8088`. Alate dobiva iz alatnog skupa s `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Šalje agentu pitanje i traži vašu potvrdu prije pokretanja svakog alata za koji je ona potrebna. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Provjera odobrenja. Nema ovisnosti o paketima pa ju je lako testirati. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Izvanmrežni testovi provjere odobrenja. Azure nije potreban. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Predložak vaših postavki. Kopirajte ga u `.env`; nikad ga nemojte predati u repozitorij `.env`. |

`HostedAgent` upotrebljava `Microsoft.Agents.AI.Foundry` i
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, a to su
pretverzijski paketi.

## Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure pretplatnički račun, projekt Foundry, implementirani model za razgovor i
  alatni skup. Za demonstraciju odobrenja označite jedan alat alatnog skupa
  `require_approval=always`. Pogledajte
  [Dohvaćanje krajnje točke alatnog skupa](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure [CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prijavljen s `az login`, s pristupom projektu.

## Postavljanje

Pokrenite ove naredbe iz ove `dotnet` mape:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Uredite `.env` i postavite:

- `FOUNDRY_PROJECT_ENDPOINT`: krajnju točku projekta,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: naziv implementiranog modela.
- `TOOLBOX_NAME`: naziv alatnog skupa.

Agent će se zaustaviti uz pogrešku ako nešto od navedenog nedostaje. `AddFoundryToolboxes`
povezuje se s krajnjom točkom za korisnike alatnog skupa, pa ovaj primjer uvijek upotrebljava
zadanu verziju alatnog skupa. Da biste upotrijebili novu verziju, promovirajte je; pogledajte
[Prikvačivanje verzije alatnog skupa](../README.md#pin-a-toolbox-version).

## Pokretanje izvanmrežnih testova

```bash
dotnet run --project tests
```

Pokretanje ispisuje `PASS` za svaku provjeru i završava izlaznim kodom koji nije nula ako
neka provjera ne uspije.

## Pokretanje agenta i pozivatelja

1. Pokrenite hostirani agent u jednom terminalu:

   ```bash
   dotnet run --project HostedAgent
   ```

2. U drugom terminalu postavite pitanje za koje je potreban alat koji zahtijeva vaše odobrenje:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kad agent želi upotrijebiti alat za koji je potrebno odobrenje, pozivatelj prikazuje naziv alata
   i argumente te pita `Approve this MCP tool call? (y/N):`. Upišite `n`
   ((ili pritisnite Enter)) i potvrdite da se alat ne pokreće. Ponovno pokrenite pozivatelja
   i upišite `y` kako biste dopustili njegovo pokretanje.

Ako preusmjerite unos u pozivatelja, on će odbiti svaki zahtjev za odobrenje
bez postavljanja pitanja. Pozivatelj nikad ne šalje `"store": false`, jer hostu treba
pohranjeno stanje kako bi vaš odgovor mogao povezati sa svojim zahtjevom. Pogledajte
[Odobravanje je odgovornost vašeg koda](../README.md#approval-is-your-codes-job).

## Čišćenje

1. Zaustavite agenta tipkama Ctrl+C i izbrišite `.env`.
2. Izbrišite alatni skup i sve druge resurse koje ste stvorili. Slijedite upute za
   [čišćenje kad završite](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->