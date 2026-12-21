# Python-eksempel: hostet agent med Foundry Toolbox

**Valgfrit – cloud kræves.** Dette eksempel hører til
[lektion 5.18](../README.md), som ligger uden for det gratis begynderforløb.

> [!WARNING]
> **Kræver Azure (betalingsressourcer).** Du skal have et Azure-abonnement, et
> Microsoft Foundry-projekt med en toolbox og en udrullet model. Disse
> ressourcer kan koste penge, så længe de findes. Følg
> [Ryd op](#clean-up) når du er færdig.

<!-- Separate callouts. -->

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold om hostet endpoint:** Denne målsætning gælder kursets lokale kode
og værktøjer, ikke det hostede Foundry Toolbox-endpoint. Dette eksempel
bekræfter ikke, hvilken MCP-revision dette endpoint bruger. Læs forbeholdet i
[lektion 5.18](../README.md) , før du stoler på nogen `2026-07-28` adfærd, og
følg dine fremskridt i [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Indhold

| Fil | Formål |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hostet agent på `http://localhost:8088`. Henter sine værktøjer fra en toolbox med `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Sender et spørgsmål til agenten og spørger dig, før et værktøj, der kræver godkendelse, køres. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Godkendelseskontrollen: kun standardbiblioteket, så den er nem at teste. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Offline-tests af godkendelseskontrollen. Azure er ikke nødvendigt. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Skabelon til dine indstillinger. Kopiér den til `.env`; indsend aldrig `.env`. |

## Forudsætninger

- Python 3.13 eller nyere.
- Et Azure-abonnement, et Foundry-projekt, en udrullet chatmodel og en
  toolbox. Til godkendelsesdemoen skal du markere ét toolbox-værktøj
  `require_approval=always`. Se
  [Hent toolbox-endpointet](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Kontrollér, at [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  er logget ind med `az login`, og har adgang til projektet.

## Konfiguration

Kør disse kommandoer fra denne `python` mappe:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Rediger `.env` og angiv:

- `FOUNDRY_PROJECT_ENDPOINT`: projektets endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: navnet på din modeludrulning.
- `TOOLBOX_NAME`: navnet på din toolbox. Agenten følger toolboxens standard-
  version.
- Valgfrit `TOOLBOX_ENDPOINT`: indstil den til et versionsbestemt endpoint
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) for at fastlåse en
  version. Den har forrang frem for `TOOLBOX_NAME`.

## Kør offline-testene

Disse tests kontrollerer godkendelsesreglerne uden Azure:

```bash
python -m pytest -q
```

## Kør agenten og klienten

1. Start den hostede agent i én terminal:

   ```bash
   python main.py
   ```

2. I en anden terminal (med det samme virtuelle miljø aktiveret), stil et
   spørgsmål, der kræver dit godkendelsesværktøj:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Når agenten vil bruge et værktøj, der kræver godkendelse, viser klienten værktøjets
   navn og argumenter og spørger `Approve this MCP tool call? (y/N):`. Skriv `n`
   (eller tryk på Enter) og bekræft, at værktøjet ikke køres. Kør klienten
   igen, og skriv `y` for at lade det køre.

Hvis du sender input via en pipe til klienten eller kører den uden en terminal, afviser den alle
godkendelsesanmodninger uden at spørge. Klienten sender aldrig `"store": false`,
, fordi værten skal have gemt tilstand for at kunne knytte dit svar til dens anmodning. Se
[Godkendelse er din kodes ansvar](../README.md#approval-is-your-codes-job).

## Ryd op

1. Stop agenten med Ctrl+C, slet `.env`, og
   deaktivér og slet `.venv` , hvis du ikke har brug for den.
2. Slet toolboxen og alle andre ressourcer, du har oprettet. Følg
   [Ryd op, når du er færdig](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->