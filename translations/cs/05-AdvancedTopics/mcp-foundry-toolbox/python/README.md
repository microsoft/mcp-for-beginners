# Ukázka v Pythonu: hostovaný agent s Foundry Toolboxem

**Volitelné – vyžaduje cloud.** Tato ukázka patří do
[lekce 5.18](../README.md), která je mimo bezplatnou začátečnickou trasu.

> [!WARNING]
> **Vyžaduje Azure (placené prostředky).** Potřebujete předplatné Azure,
> projekt Microsoft Foundry s toolboxem a nasazený model. Tyto
> prostředky mohou po dobu své existence něco stát. Po dokončení postupujte podle
> [Úklid](#clean-up) .

<!-- Separate callouts. -->

> Tato lekce cílí na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornění k hostovanému endpointu:** Tento cíl se vztahuje na místní kód tohoto kurzu
a nástroje, nikoli na hostovaný endpoint Foundry Toolboxu. Tato ukázka
nepotvrzuje, kterou revizi MCP tento endpoint používá. Než se na cokoli spolehnete, přečtěte si upozornění v
[lekci 5.18](../README.md) než se spolehnete na jakékoli `2026-07-28` chování a
sledujte postup v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Co zde najdete

| Soubor | Účel |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hostovaný agent v `http://localhost:8088`. Získává své nástroje z toolboxu s `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Odešle agentovi otázku a před spuštěním libovolného nástroje vyžadujícího schválení se vás zeptá. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Kontrola schválení: pouze standardní knihovna, takže se snadno testuje. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline testy kontroly schválení. Azure není potřeba. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Šablona vašich nastavení. Zkopírujte ji do `.env`; nikdy necommitujte `.env`. |

## Předpoklady

- Python 3.13 nebo novější.
- Předplatné Azure, projekt Foundry, nasazený chatovací model a
  toolbox. Pro ukázku schválení označte jeden nástroj toolboxu jako
  `require_approval=always`. Viz
  [Získání endpointu toolboxu](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- S [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  přihlášený pomocí `az login`, s přístupem k projektu.

## Nastavení

Spusťte tyto příkazy z této `python` složky:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Upravte `.env` a nastavte:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: název nasazení modelu.
- `TOOLBOX_NAME`: název toolboxu. Agent používá výchozí
  verzi.
- Volitelné `TOOLBOX_ENDPOINT`: nastavte jej na verzovaný endpoint
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) pro připnutí konkrétní
  verze. Má přednost před `TOOLBOX_NAME`.

## Spuštění offline testů

Tyto testy ověřují pravidla schvalování bez Azure:

```bash
python -m pytest -q
```

## Spuštění agenta a volajícího

1. Spusťte hostovaného agenta v jednom terminálu:

   ```bash
   python main.py
   ```

2. Ve druhém terminálu (s aktivním stejným virtuálním prostředím)se zeptejte na
   otázku, která vyžaduje váš schvalovací nástroj:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Když agent chce použít nástroj vyžadující schválení, volající zobrazí název
   nástroje a argumenty a zeptá se `Approve this MCP tool call? (y/N):`. Zadejte `n`
   (nebo stiskněte Enter) a potvrďte, že se nástroj nespustí. Spusťte volajícího
   znovu a zadejte `y` , aby se nástroj spustil.

Pokud předáte vstup volajícímu přes pipe nebo jej spustíte bez terminálu, všechny
žádosti o schválení zamítne bez dotazu. Volající nikdy neodesílá `"store": false`,
, protože hostitel potřebuje uložený stav, aby mohl vaši odpověď přiřadit k požadavku. Viz
[Schvalování je úkolem vašeho kódu](../README.md#approval-is-your-codes-job).

## Úklid

1. Zastavte agenta pomocí Ctrl+C, odstraňte `.env`, a
   deaktivujte a odstraňte `.venv` pokud jej nepotřebujete.
2. Odstraňte toolbox a všechny další vytvořené prostředky. Po dokončení postupujte podle
   [Po dokončení proveďte úklid](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->