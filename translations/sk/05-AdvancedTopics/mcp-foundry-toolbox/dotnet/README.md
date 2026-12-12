# .NET ukážka: hosťovaný agent s Foundry Toolboxom

**Voliteľné – vyžaduje cloud.** Táto ukážka patrí do
[lekcie 5.18](../README.md), ktorá je mimo bezplatnej začiatočníckej časti.

> [!WARNING]
> **Vyžaduje Azure (platené zdroje).** Potrebujete predplatné Azure,
> projekt Microsoft Foundry s toolboxom a nasadený model. Tieto
> zdroje môžu počas svojej existencie stáť peniaze. Po dokončení postupujte podľa pokynov v časti
> [Vyčistenie](#clean-up) keď skončíte.

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornenie týkajúce sa hosťovaného endpointu:** Tento cieľ sa vzťahuje na lokálny kód
a nástroje tohto kurzu, nie na hosťovaný endpoint Foundry Toolbox. Táto ukážka nepotvrdzuje,
ktorú revíziu MCP tento endpoint používa. Pred spoliehaním sa na akékoľvek
[lekcii 5.18](../README.md) správanie si prečítajte upozornenie v `2026-07-28` a
sledujte svoj pokrok v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čo tu nájdete

| Projekt | Účel |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hosťovaný agent na `http://localhost:8088`. Získava svoje nástroje z toolboxu s `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Odošle agentovi otázku a pred spustením každého nástroja, ktorý vyžaduje schválenie, sa vás opýta. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Kontrola schválenia. Bez závislostí od balíkov, takže sa ľahko testuje. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline testy kontroly schválenia. Azure nie je potrebné. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Šablóna nastavení. Skopírujte ju do `.env`; nikdy ju necommitujte `.env`. |

`HostedAgent` používa `Microsoft.Agents.AI.Foundry` a
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, čo sú
predbežné verzie balíkov.

## Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Predplatné Azure, projekt Foundry, nasadený chatovací model a
  toolbox. V ukážke schvaľovania označte jeden nástroj toolboxu
  `require_approval=always`. Pozrite si
  [Získanie endpointu toolboxu](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Prihlásenie cez [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prihlásený pomocou `az login`, s prístupom k projektu.

## Nastavenie

Spustite tieto príkazy z tohto `dotnet` priečinka:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Upravte `.env` a nastavte:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: názov nasadenia modelu.
- `TOOLBOX_NAME`: názov toolboxu.

Ak niektorá z týchto hodnôt chýba, agent sa zastaví s chybou. `AddFoundryToolboxes`
sa pripája ku konzumnému endpointu toolboxu, takže táto ukážka vždy používa
predvolenú verziu toolboxu. Ak chcete použiť novú verziu, povýšte ju; pozrite si
[Pripnutie verzie toolboxu](../README.md#pin-a-toolbox-version).

## Spustenie offline testov

```bash
dotnet run --project tests
```

Spustenie vypíše `PASS` pri každej kontrole a skončí s nenulovým kódom, ak niektorá
kontrola zlyhá.

## Spustenie agenta a volajúceho

1. Spustite hosťovaného agenta v jednom termináli:

   ```bash
   dotnet run --project HostedAgent
   ```

2. V druhom termináli položte otázku, ktorá vyžaduje schválenie nástroja:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Keď agent chce použiť nástroj, ktorý vyžaduje schválenie, volajúci zobrazí názov nástroja
   a argumenty a opýta sa `Approve this MCP tool call? (y/N):`. Napíšte `n`
   (alebo stlačte Enter) a potvrďte, že sa nástroj nespustí. Znova spustite volajúceho
   a napíšte `y` aby sa nástroj spustil.

Ak presmerujete vstup do volajúceho, zamietne každú žiadosť o schválenie
bez opýtania. Volajúci nikdy neodošle `"store": false`, pretože hostiteľ potrebuje
uložený stav, aby priradil vašu odpoveď k svojej požiadavke. Pozrite si
[Za schvaľovanie zodpovedá váš kód](../README.md#approval-is-your-codes-job).

## Vyčistenie

1. Zastavte agenta stlačením Ctrl+C a odstráňte `.env`.
2. Odstráňte toolbox a všetky ďalšie vytvorené zdroje. Po dokončení postupujte podľa pokynov v časti
   [Vyčistenie po dokončení](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->