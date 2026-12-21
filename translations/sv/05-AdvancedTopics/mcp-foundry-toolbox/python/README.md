# Python-exempel: värdbaserad agent med Foundry Toolbox

**Valfritt – moln krävs.** Det här exemplet ingår i
[lektion 5.18](../README.md), som ligger utanför det kostnadsfria nybörjarspåret.

> [!WARNING]
> **Kräver Azure (betalda resurser).** Du behöver en Azure-prenumeration, ett
> Microsoft Foundry-projekt med en verktygslåda och en distribuerad modell. Dessa
> resurser kan kosta pengar så länge de finns. Följ
> [Rensa](#clean-up) när du är klar.

<!-- Separate callouts. -->

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Anmärkning om värdbaserad slutpunkt:** Det målet gäller kursens lokala kod
och verktyg, inte den värdbaserade Foundry Toolbox-slutpunkten. Det här exemplet
intygar inte vilken MCP-version slutpunkten använder. Läs anmärkningen i
[lektion 5.18](../README.md) innan du förlitar dig på något `2026-07-28` beteende, och
följ förloppet i [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Vad ingår

| Fil | Syfte |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Värdbaserad agent på `http://localhost:8088`. Hämtar sina verktyg från en verktygslåda med `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Skickar en fråga till agenten och frågar dig innan något verktyg som kräver godkännande körs. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Godkännandekontrollen: endast standardbiblioteket, så den är enkel att testa. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offlinetester av godkännandekontrollen. Azure behövs inte. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Mall för dina inställningar. Kopiera den till `.env`; checka aldrig in `.env`. |

## Förutsättningar

- Python 3.13 eller senare.
- En Azure-prenumeration, ett Foundry-projekt, en distribuerad chattmodell och en
  verktygslåda. För godkännandedemon markerar du ett verktyg i verktygslådan
  `require_approval=always`. Se
  [Hämta verktygslådans slutpunkt](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Använd [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  som är inloggad med `az login`, med åtkomst till projektet.

## Konfigurera

Kör dessa kommandon från den här `python` mappen:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Redigera `.env` och ange:

- `FOUNDRY_PROJECT_ENDPOINT`: projektets slutpunkt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: modellens distributionsnamn.
- `TOOLBOX_NAME`: verktygslådans namn. Agenten använder verktygslådans standard-
  version.
- Valfritt `TOOLBOX_ENDPOINT`: ange en versionshanterad slutpunkt
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) för att låsa fast en
  version. Den har företräde framför `TOOLBOX_NAME`.

## Kör offlinetesterna

De här testerna kontrollerar godkännandereglerna utan Azure:

```bash
python -m pytest -q
```

## Kör agenten och anroparen

1. Starta den värdbaserade agenten i en terminal:

   ```bash
   python main.py
   ```

2. I en andra terminal (med samma virtuella miljö aktiverad), ställ en
   fråga som får agenten att använda verktyget som kräver godkännande:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. När agenten vill använda ett verktyg som kräver godkännande visar anroparen verktygets
   namn och argument och frågar `Approve this MCP tool call? (y/N):`. Skriv `n`
   (eller tryck på Retur) och bekräfta att verktyget inte körs. Kör anroparen
   igen och skriv `y` för att låta det köras.

Om du skickar indata via en pipe till anroparen eller kör den utan en terminal nekar den varje
godkännandebegäran utan att fråga. Anroparen skickar aldrig `"store": false`,
eftersom värden behöver lagrat tillstånd för att koppla ditt svar till dess begäran. Se
[Godkännande är din kods uppgift](../README.md#approval-is-your-codes-job).

## Rensa

1. Stoppa agenten med Ctrl+C, ta bort `.env`, och
   inaktivera och ta bort `.venv` om du inte behöver den.
2. Ta bort verktygslådan och alla andra resurser du skapade. Följ
   [Rensa när du är klar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->