# .NET primer: gostovani agent s Foundry Toolboxom

**Izbirno – potreben je oblak.** Ta primer je del
[lekcije 5.18](../README.md), ki je zunaj brezplačne začetniške učne poti.

> [!WARNING]
> **Zahteva Azure (plačljive vire).** Potrebujete naročnino Azure,
> projekt Microsoft Foundry z orodjarno in uveden model. Ti
> viri lahko povzročajo stroške, dokler obstajajo. Upoštevajte
> [Čiščenje](#clean-up) ko končate.

<!-- Separate callouts. -->

> Ta lekcija uporablja [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Opozorilo glede gostovane končne točke:** Ta cilj velja za lokalno kodo tega tečaja
in orodja, ne pa za gostovano končno točko Foundry Toolbox. Ta primer ne
potrjuje, katero različico MCP podpira ta končna točka. Preden se zanesete na to, preberite opozorilo v
[lekciji 5.18](../README.md) in se zanesete na kakršno koli `2026-07-28` delovanje, ter
spremljajte napredek v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Vsebina

| Projekt | Namen |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Gostovani agent v `http://localhost:8088`. Orodja pridobi iz orodjarne z `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Agentu pošlje vprašanje in vas vpraša, preden se zažene katero koli orodje, ki zahteva odobritev. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Preverjanje odobritev. Brez odvisnosti od paketov, zato ga je preprosto preizkusiti. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Preskusi delovanja brez povezave za preverjanje odobritev. Azure ni potreben. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Predloga za vaše nastavitve. Kopirajte jo v `.env`; nikoli ne objavite `.env`. |

`HostedAgent` uporablja `Microsoft.Agents.AI.Foundry` in
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, ki so
predizdajni paketi.

## Predpogoji

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Naročnino Azure, projekt Foundry, uveden model za klepet in
  orodjarno. Za prikaz odobritev označite eno orodje orodjarne
  `require_approval=always`. Oglejte si
  [Pridobite končno točko orodjarne](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Program [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prijavljen z `az login`, z dostopom do projekta.

## Nastavitev

Te ukaze zaženite iz te `dotnet` mape:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Uredite `.env` in nastavite:

- `FOUNDRY_PROJECT_ENDPOINT`: končno točko projekta,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: ime uvedbe modela.
- `TOOLBOX_NAME`: ime orodjarne.

Agent se ustavi z napako, če katera koli od teh vrednosti manjka. `AddFoundryToolboxes`
se poveže s potrošniško končno točko orodjarne, zato ta primer vedno uporablja
privzeto različico orodjarne. Če želite uporabiti novo različico, jo promovirajte; glejte
[Pripnite različico orodjarne](../README.md#pin-a-toolbox-version).

## Zaženite preskuse brez povezave

```bash
dotnet run --project tests
```

Zagon izpiše `PASS` za vsako preverjanje in se konča z neničelno izhodno kodo, če katero koli
preverjanje ne uspe.

## Zaženite agenta in klicatelja

1. V enem terminalu zaženite gostovanega agenta:

   ```bash
   dotnet run --project HostedAgent
   ```

2. V drugem terminalu zastavite vprašanje, za katero je potrebno orodje z odobritvijo:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Ko agent želi uporabiti orodje, ki zahteva odobritev, klicatelj prikaže ime orodja
   in argumente ter vpraša `Approve this MCP tool call? (y/N):`. Vnesite `n`
   (ali pritisnite Enter) in potrdite, da se orodje ne zažene. Znova zaženite klicatelja
   in vnesite `y` da dovolite zagon.

Če vhod preusmerite v klicatelja, ta zavrne vsako zahtevo za odobritev
brez vprašanja. Klicatelj nikoli ne pošlje `"store": false`, ker gostitelj potrebuje
shranjeno stanje, da lahko vaš odgovor poveže z zahtevo. Oglejte si
[Odobritev je naloga vaše kode](../README.md#approval-is-your-codes-job).

## Čiščenje

1. Ustavite agenta s Ctrl+C in izbrišite `.env`.
2. Izbrišite orodjarno in vse druge vire, ki ste jih ustvarili. Upoštevajte
   [Čiščenje, ko končate](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->