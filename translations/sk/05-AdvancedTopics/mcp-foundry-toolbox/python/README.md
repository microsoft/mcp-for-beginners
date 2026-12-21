# Ukážka Pythonu: hosťovaný agent s Foundry Toolbox

**Voliteľné – vyžaduje cloud.** Táto ukážka patrí do
[lekcie 5.18](../README.md), ktorá je mimo bezplatnej začiatočníckej časti.

> [!WARNING]
> **Vyžaduje Azure (platené prostriedky).** Potrebujete predplatné Azure, projekt
> Microsoft Foundry s toolboxom a nasadený model. Tieto
> prostriedky môžu počas svojej existencie stáť peniaze. Postupujte podľa
> [Vyčistenie](#clean-up) po dokončení.

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Upozornenie k hosťovanému koncovému bodu:** Tento cieľ sa vzťahuje na lokálny kód
a nástroje tohto kurzu, nie na hosťovaný koncový bod Foundry Toolbox. Táto ukážka nepotvrdzuje,
ktorú revíziu MCP tento koncový bod používa. Predtým, než sa spoľahnete na akékoľvek
[lekcii 5.18](../README.md) skôr, než sa spoľahnete na akékoľvek `2026-07-28` správanie, a
sledujte pokrok v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čo tu nájdete

| Súbor | Účel |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hosťovaný agent na `http://localhost:8088`. Získava nástroje z toolboxu s `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Odošle agentovi otázku a pred spustením každého nástroja, ktorý vyžaduje schválenie, sa vás opýta. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Kontrola schválenia: používa iba štandardnú knižnicu, takže sa ľahko testuje. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline testy kontroly schválenia. Azure nie je potrebné. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Šablóna vašich nastavení. Skopírujte ju do `.env`; nikdy ju neukladajte do commitu `.env`. |

## Predpoklady

- Python 3.13 alebo novší.
- Predplatné Azure, projekt Foundry, nasadený chatovací model a
  toolbox. V ukážke schválenia označte jeden nástroj toolboxu
  `require_approval=always`. Pozrite si
  [Získanie koncového bodu toolboxu](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Nástroj [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prihlásený pomocou `az login`, s prístupom k projektu.

## Nastavenie

Spustite tieto príkazy z tohto `python` priečinka:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Upravte `.env` a nastavte:

- `FOUNDRY_PROJECT_ENDPOINT`: koncový bod projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: názov nasadenia modelu.
- `TOOLBOX_NAME`: názov toolboxu. Agent používa predvolenú
  verziu.
- Voliteľné `TOOLBOX_ENDPOINT`: nastavte ho na verzovaný koncový bod
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) a pripnite tak jednu
  verziu. Má prednosť pred `TOOLBOX_NAME`.

## Spustenie offline testov

Tieto testy overujú pravidlá schvaľovania bez Azure:

```bash
python -m pytest -q
```

## Spustenie agenta a volajúceho

1. Spustite hosťovaného agenta v jednom termináli:

   ```bash
   python main.py
   ```

2. V druhom termináli (s aktívnym rovnakým virtuálnym prostredím), položte
   otázku, ktorá vyžaduje váš nástroj schválenia:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Keď agent chce použiť nástroj, ktorý vyžaduje schválenie, volajúci zobrazí názov nástroja
   a argumenty a opýta sa `Approve this MCP tool call? (y/N):`. Zadajte `n`
   (alebo stlačte Enter) a potvrďte, že sa nástroj nespustí. Znova spustite volajúceho
   a zadajte `y` , aby sa spustil.

Ak presmerujete vstup do volajúceho alebo ho spustíte bez terminálu, zamietne každú
žiadosť o schválenie bez opýtania. Volajúci nikdy neposiela `"store": false`,
, pretože hostiteľ potrebuje uložený stav, aby priradil vašu odpoveď k svojej požiadavke. Pozrite si
[Schvaľovanie je úlohou vášho kódu](../README.md#approval-is-your-codes-job).

## Vyčistenie

1. Zastavte agenta pomocou Ctrl+C, odstráňte `.env`, a
   deaktivujte a odstráňte `.venv` , ak ho nepotrebujete.
2. Odstráňte toolbox a všetky ďalšie vytvorené prostriedky. Postupujte podľa
   [Po dokončení vykonajte vyčistenie](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->