# Python-eksempel: agent med Foundry Toolbox hos en vertstjeneste

**Valgfritt – skyen kreves.** Dette eksemplet hører til
[leksjon 5.18](../README.md), som ligger utenfor det gratis nybegynnersporet.

> [!WARNING]
> **Krever Azure (betalte ressurser).** Du trenger et Azure-abonnement, et
> Microsoft Foundry-prosjekt med en verktøykasse og en distribuert modell. Disse
> ressursene kan koste penger så lenge de finnes. Følg
> [Rydd opp](#clean-up) når du er ferdig.

<!-- Separate callouts. -->

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold om endepunktet hos vertstjenesten:** Dette målet gjelder den lokale koden og verktøyene i dette kurset
og ikke Foundry Toolbox-endepunktet hos vertstjenesten. Dette eksemplet bekrefter ikke
hvilken MCP-revisjon dette endepunktet støtter. Les forbeholdet i
[leksjon 5.18](../README.md) før du baserer deg på en bestemt `2026-07-28` oppførsel, og
følg fremdriften i [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Dette finner du her

| Fil | Formål |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agent hos en vertstjeneste på `http://localhost:8088`. Henter verktøyene sine fra en verktøykasse med `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Sender et spørsmål til agenten og spør deg før et verktøy som krever godkjenning, kjøres. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Godkjenningssjekken: bruker bare standardbiblioteket, så den er enkel å teste. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Frakoblede tester av godkjenningssjekken. Azure er ikke nødvendig. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Mal for innstillingene dine. Kopier den til `.env`; ikke sjekk den inn `.env`. |

## Forutsetninger

- Python 3.13 eller nyere.
- Et Azure-abonnement, et Foundry-prosjekt, en distribuert chatmodell og en
  verktøykasse. For godkjenningsdemonstrasjonen merker du ett verktøy i verktøykassen
  `require_approval=always`. Se
  [Hent endepunktet for verktøykassen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  pålogget med `az login`, med tilgang til prosjektet.

## Konfigurer

Kjør disse kommandoene fra denne `python` mappen:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Rediger `.env` og angi:

- `FOUNDRY_PROJECT_ENDPOINT`: endepunktet for prosjektet ditt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: navnet på modellutrullingen din.
- `TOOLBOX_NAME`: navnet på verktøykassen din. Agenten følger standardversjonen til verktøykassen
  versjon.
- Valgfritt `TOOLBOX_ENDPOINT`: angi et versjonsbasert endepunkt
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) for å låse til én
  versjon. Det har forrang fremfor `TOOLBOX_NAME`.

## Kjør de frakoblede testene

Disse testene sjekker godkjenningsreglene uten Azure:

```bash
python -m pytest -q
```

## Kjør agenten og kalleren

1. Start agenten hos vertstjenesten i én terminal:

   ```bash
   python main.py
   ```

2. I en annen terminal (med det samme virtuelle miljøet aktivert), still et
   spørsmål som krever godkjenning fra verktøyet ditt:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Når agenten vil bruke et verktøy som krever godkjenning, viser kalleren verktøyets
   navn og argumenter og spør `Approve this MCP tool call? (y/N):`. Skriv `n`
   (eller trykk på Enter) og bekreft at verktøyet ikke kjøres. Kjør kalleren
   på nytt og skriv `y` for å la det kjøre.

Hvis du sender inndata via pipe til kalleren eller kjører den uten en terminal, avslår den alle
forespørsler om godkjenning uten å spørre. Kalleren sender aldri `"store": false`,
fordi verten trenger lagret tilstand for å koble svaret ditt til forespørselen. Se
[Godkjenning er din kodes ansvar](../README.md#approval-is-your-codes-job).

## Rydd opp

1. Stopp agenten med Ctrl+C, slett `.env`, og
   deaktiver og slett `.venv` hvis du ikke trenger det.
2. Slett verktøykassen og eventuelle andre ressurser du opprettet. Følg
   [Rydd opp når du er ferdig](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->