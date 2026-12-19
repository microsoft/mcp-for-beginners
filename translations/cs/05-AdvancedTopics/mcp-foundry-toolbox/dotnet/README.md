# .NET ukázka: hostovaný agent s Foundry Toolboxem

**Volitelné – vyžaduje cloud.** Tato ukázka patří do
[lekce 5.18](../README.md), která je mimo bezplatnou začátečnickou sérii.

> [!WARNING]
> **Vyžaduje Azure (placené prostředky).** Potřebujete předplatné Azure,
> projekt Microsoft Foundry s toolboxem a nasazený model. Tyto
> prostředky mohou po dobu své existence něco stát. Po dokončení postupujte podle pokynů
> [Vyčištění](#clean-up) až skončíte.

<!-- Separate callouts. -->

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poznámka k hostovanému endpointu:** Tento cíl se vztahuje na místní kód tohoto kurzu
a nástroje, nikoli na hostovaný endpoint Foundry Toolboxu. Tato ukázka nepotvrzuje,
jakou revizi MCP tento endpoint používá. Než se na cokoli spolehnete, přečtěte si upozornění v
[lekce 5.18](../README.md) než se spolehnete na jakékoli `2026-07-28` chování a
sledujte průběh v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Co zde najdete

| Projekt | Účel |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hostovaný agent v `http://localhost:8088`. Nástroje získává z toolboxu s `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Odešle agentovi otázku a před spuštěním jakéhokoli nástroje, který vyžaduje schválení, se vás zeptá. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Kontrola schválení. Bez závislostí na balíčcích, takže se snadno testuje. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline smoke testy kontroly schválení. Azure není potřeba. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Šablona nastavení. Zkopírujte ji do `.env`; nikdy necommitujte `.env`. |

`HostedAgent` používá `Microsoft.Agents.AI.Foundry` a
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, které jsou
předběžné verze balíčků.

## Předpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Předplatné Azure, projekt Foundry, nasazený chatovací model a
  toolbox. Pro ukázku schvalování označte jeden nástroj toolboxu
  `require_approval=always`. Viz
  [Získání endpointu toolboxu](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Rozhraní [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  přihlášené pomocí `az login`, s přístupem k projektu.

## Nastavení

Spusťte tyto příkazy z této `dotnet` složky:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Upravte `.env` a nastavte:

- `FOUNDRY_PROJECT_ENDPOINT`endpoint projektu:
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`název nasazení modelu.
- `TOOLBOX_NAME`název toolboxu.

Pokud některá z těchto hodnot chybí, agent skončí s chybou. `AddFoundryToolboxes`
připojuje se ke konzumentskému endpointu toolboxu, takže tato ukázka vždy používá jeho
výchozí verzi. Chcete-li použít novou verzi, povyšte ji; viz
[Připnutí verze toolboxu](../README.md#pin-a-toolbox-version).

## Spuštění offline testů

```bash
dotnet run --project tests
```

Spuštění vypíše `PASS` u každé kontroly a skončí s nenulovým kódem, pokud některá
kontrola selže.

## Spuštění agenta a volajícího

1. Spusťte hostovaného agenta v jednom terminálu:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Ve druhém terminálu položte otázku, která vyžaduje použití nástroje, jehož spuštění musíte schválit:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Když agent chce použít nástroj, který vyžaduje schválení, volající zobrazí název nástroje
   a argumenty a zeptá se `Approve this MCP tool call? (y/N):`Napište `n`
   (nebo stiskněte Enter) a potvrďte, že se nástroj nespustí. Spusťte volajícího
   znovu a napište `y` aby se nástroj spustil.

Pokud přesměrujete vstup do volajícího, zamítne každou žádost o schválení
bez dotazu. Volající nikdy neodešle `"store": false`, protože hostitel potřebuje
uložený stav, aby mohl vaši odpověď přiřadit ke své žádosti. Viz
[Schvalování je odpovědností vašeho kódu](../README.md#approval-is-your-codes-job).

## Vyčištění

1. Zastavte agenta pomocí Ctrl+C a odstraňte `.env`.
2. Odstraňte toolbox a všechny další prostředky, které jste vytvořili. Postupujte podle pokynů
   [Vyčištění po dokončení](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->