# .NET ukážka: hostovaný agent s Foundry Toolboxom

**Voliteľné – vyžaduje cloud.** Táto ukážka patrí do
[lekcie 5.18](../README.md), ktorá je mimo bezplatnej úvodnej trasy.

> [!WARNING]
> **Vyžaduje Azure (platené prostriedky).** Potrebujete predplatné Azure,
> projekt Microsoft Foundry s nástrojmi a nasadený model. Tieto
> prostriedky môžu počas svojej existencie stáť peniaze. Po dokončení postupujte podľa pokynov na
> [Vyčistenie](#clean-up) po dokončení.

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornenie týkajúce sa hostovaného koncového bodu:** Tento cieľ sa vzťahuje na lokálny kód tohto kurzu
a jeho nástroje, nie na koncový bod hostovaného Foundry Toolboxu. Táto ukážka
nepotvrdzuje, ktorú revíziu MCP tento koncový bod používa. Predtým, než sa na niečo spoľahnete, prečítajte si upozornenie v
[lekcii 5.18](../README.md) skôr, než sa spoľahnete na akékoľvek `2026-07-28` správanie, a
sledujte postup v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čo tu nájdete

| Projekt | Účel |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hostovaný agent na `http://localhost:8088`. Svoje nástroje získava z toolboxu s `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Odošle agentovi otázku a pred spustením každého nástroja, ktorý vyžaduje schválenie, sa vás opýta. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Kontrola schválenia. Bez závislostí od balíkov, takže sa dá ľahko otestovať. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline testy kontroly schválenia. Azure nie je potrebné. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Šablóna nastavení. Skopírujte ju do `.env`; nikdy ju neukladajte do repozitára `.env`. |

`HostedAgent` používa `Microsoft.Agents.AI.Foundry` a
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`ktoré sú
predbežné verzie balíkov.

## Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Predplatné Azure, projekt Foundry, nasadený chatovací model a
  toolbox. Pre ukážku schvaľovania označte jeden nástroj toolboxu ako
  `require_approval=always`. Pozrite si
  [Získanie koncového bodu toolboxu](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Nástroj [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  musí byť prihlásený pomocou `az login`, a musí mať prístup k projektu.

## Nastavenie

Spustite tieto príkazy z tohto `dotnet` priečinka:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Upravte `.env` a nastavte:

- `FOUNDRY_PROJECT_ENDPOINT`: koncový bod projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: názov nasadenia modelu.
- `TOOLBOX_NAME`: názov toolboxu.

Agent skončí s chybou, ak niektorá z týchto hodnôt chýba. `AddFoundryToolboxes`
Pripája sa ku koncovému bodu toolboxu určenému pre používateľov, takže táto ukážka vždy používa
predvolenú verziu toolboxu. Ak chcete použiť novú verziu, povýšte ju; pozrite si
[Pripnutie verzie toolboxu](../README.md#pin-a-toolbox-version).

## Spustenie offline testov

```bash
dotnet run --project tests
```

Spustenie vypíše `PASS` pre každú kontrolu a skončí s nenulovým kódom, ak niektorá
kontrola zlyhá.

## Spustenie agenta a volajúceho

1. Spustite hostovaného agenta v jednom termináli:

   ```bash
   dotnet run --project HostedAgent
   ```

2. V druhom termináli položte otázku, pri ktorej treba použiť nástroj vyžadujúci vaše schválenie:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Keď agent chce použiť nástroj, ktorý vyžaduje schválenie, volajúci zobrazí názov nástroja
   a argumenty a opýta sa `Approve this MCP tool call? (y/N):`. Napíšte `n`
   (alebo stlačte Enter) a potvrďte, že sa nástroj nespustí. Spustite volajúceho
   znova a napíšte `y` aby sa nástroj spustil.

Ak presmerujete vstup do volajúceho, zamietne každú žiadosť o schválenie
bez opýtania. Volajúci nikdy neposiela `"store": false`, pretože hostiteľ potrebuje
uložený stav na spárovanie vašej odpovede s jeho požiadavkou. Pozrite si
[Schvaľovanie je úlohou vášho kódu](../README.md#approval-is-your-codes-job).

## Vyčistenie

1. Zastavte agenta pomocou Ctrl+C a odstráňte `.env`.
2. Odstráňte toolbox a všetky ostatné vytvorené prostriedky. Postupujte podľa pokynov v časti
   [Po dokončení vykonajte vyčistenie](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->