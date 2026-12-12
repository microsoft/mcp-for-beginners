# Ukážka v Pythone: hosťovaný agent s Foundry Toolbox

**Voliteľné – vyžaduje cloud.** Táto ukážka patrí do
[lekcie 5.18](../README.md), ktorá je mimo bezplatného kurzu pre začiatočníkov.

> [!WARNING]
> **Vyžaduje Azure (platené zdroje).** Potrebujete predplatné Azure,
> projekt Microsoft Foundry s nástrojmi a nasadený model. Tieto
> zdroje môžu počas svojej existencie generovať náklady. Po dokončení postupujte podľa pokynov na
> [vyčistenie](#clean-up) .

<!-- Separate callouts. -->

> Táto lekcia sa zameriava na [špecifikáciu MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).

**Poznámka k hosťovanému koncovému bodu:** Tento cieľ sa týka lokálneho kódu a nástrojov
tohto kurzu, nie hosťovaného koncového bodu Foundry Toolbox. Táto ukážka nepotvrdzuje,
ktorú revíziu MCP tento koncový bod používa. Skôr než sa spoľahnete na čokoľvek, prečítajte si upozornenie v
[lekcii 5.18](../README.md) až potom sa spoľahnite na akékoľvek `2026-07-28` správanie a
sledujte svoj pokrok v časti [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čo tu nájdete

| Súbor | Účel |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hosťovaný agent na `http://localhost:8088`. Nástroje získava z toolboxu s `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Odošle agentovi otázku a pred spustením každého nástroja, ktorý vyžaduje schválenie, sa vás opýta. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Kontrola schválenia: používa iba štandardnú knižnicu, takže sa dá jednoducho otestovať. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline testy kontroly schválenia. Azure nie je potrebné. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Šablóna vašich nastavení. Skopírujte ju do `.env`; nikdy ho necommitujte `.env`. |

## Požiadavky

- Python 3.13 alebo novší.
- Predplatné Azure, projekt Foundry, nasadený chatovací model a
  toolbox. V ukážke schvaľovania označte jeden nástroj toolboxu
  `require_approval=always`. Pozrite si
  [Získanie koncového bodu toolboxu](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Rozhranie [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prihlásené pomocou `az login`s prístupom k projektu.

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

- `FOUNDRY_PROJECT_ENDPOINT`: koncový bod vášho projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: názov nasadenia vášho modelu.
- `TOOLBOX_NAME`: názov vášho toolboxu. Agent používa predvolenú verziu
  toolboxu.
- Voliteľne `TOOLBOX_ENDPOINT`: nastavte verziovaný koncový bod
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) a pripnite tak jednu
  verziu. Má prednosť pred `TOOLBOX_NAME`.

## Spustenie offline testov

Tieto testy overujú pravidlá schvaľovania bez Azure:

```bash
python -m pytest -q
```

## Spustenie agenta a volajúceho

1. V jednom termináli spustite hosťovaného agenta:

   ```bash
   python main.py
   ```

2. V druhom termináli (s aktivovaným rovnakým virtuálnym prostredím)položte
   otázku, ktorá vyžaduje schválenie nástroja:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Keď agent požiada o nástroj, ktorý vyžaduje schválenie, volajúci zobrazí názov nástroja
   a argumenty a opýta sa `Approve this MCP tool call? (y/N):`. Zadajte `n`
   (alebo stlačte Enter) a overte, že sa nástroj nespustí. Znova spustite volajúceho
   a zadajte `y` aby sa nástroj spustil.

Ak vstup presmerujete do volajúceho alebo ho spustíte bez terminálu, všetky požiadavky na
schválenie zamietne bez opýtania. Volajúci nikdy neodošle `"store": false`,
pretože hostiteľ potrebuje uložený stav, aby mohol priradiť vašu odpoveď k svojej požiadavke. Pozrite si
[Schvaľovanie je úlohou vášho kódu](../README.md#approval-is-your-codes-job).

## Vyčistenie

1. Zastavte agenta pomocou Ctrl+C, odstráňte `.env`a
   deaktivujte a odstráňte `.venv` ak ho nepotrebujete.
2. Odstráňte toolbox a všetky ďalšie vytvorené zdroje. Po dokončení postupujte podľa pokynov na
   [vyčistenie](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->