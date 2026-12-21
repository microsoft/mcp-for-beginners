# Pythoni näidis: Foundry Toolboxiga majutatud agent

**Valikuline – vaja on pilveühendust.** See näidis kuulub
[õppetükki 5.18](../README.md), mis jääb tasuta algajate rajast välja.

> [!WARNING]
> **Vajab Azure'i (tasulisi ressursse).** Vaja on Azure'i tellimust,
> Microsoft Foundry projekti koos tööriistakastiga ja juurutatud mudelit. Need
> ressursid võivad olemasolu ajal raha maksta. Kui olete lõpetanud, järgige juhiseid
> [Puhastamine](#clean-up) .

<!-- Separate callouts. -->

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Majutatud lõpp-punkti hoiatus:** See siht puudutab selle kursuse kohalikku koodi
ja tööriistu, mitte majutatud Foundry Toolboxi lõpp-punkti. See näidis ei
kinnita, millist MCP versiooni see lõpp-punkt räägib. Enne millelegi lootmist lugege
[õppetükki 5.18](../README.md) enne kui loodate mingile `2026-07-28` käitumisele, ja
jälgige edenemist jaotises [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Siin sisalduv

| Fail | Eesmärk |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Majutatud agent failis `http://localhost:8088`. Hangib oma tööriistad tööriistakastist, milles on `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Saadab agendile küsimuse ja küsib teilt enne mis tahes heakskiitu vajava tööriista käivitamist. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Heakskiidukontroll: ainult standardteek, seega on seda lihtne testida. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Heakskiidukontrolli võrguühenduseta testid. Azure'it pole vaja. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Seadete mall. Kopeerige see faili `.env`; ärge kunagi lisage `.env`. |

## Eeltingimused

- Python 3.13 või uuem.
- Azure'i tellimus, Foundry projekt, juurutatud vestlusmudel ja
  tööriistakast. Heakskiidu demo jaoks märkige üks tööriistakasti tööriist
  `require_approval=always`. Vt
  [Tööriistakasti lõpp-punkti hankimine](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Sisselogitud [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  käsuga `az login`, millel on juurdepääs projektile.

## Seadistamine

Käivitage need käsud sellest `python` kaustast:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Muutke faili `.env` ja määrake:

- `FOUNDRY_PROJECT_ENDPOINT`: projekti lõpp-punkt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: mudeli juurutuse nimi.
- `TOOLBOX_NAME`: tööriistakasti nimi. Agent kasutab tööriistakasti vaike-
  versiooni.
- Valikuline `TOOLBOX_ENDPOINT`: määrake see versiooniga lõpp-punktiks
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) ühe versiooni
  kinnitamiseks. See on eelisjärjekorras `TOOLBOX_NAME`.

## Käivitage võrguühenduseta testid

Need testid kontrollivad heakskiidureegleid Azure'ita:

```bash
python -m pytest -q
```

## Agendi ja helistaja käivitamine

1. Käivitage majutatud agent ühes terminalis:

   ```bash
   python main.py
   ```

2. Teises terminalis (sama virtuaalkeskkond aktiivsena)olles esitage küsimus, mis vajab teie
   heakskiidutööriista:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kui agent soovib heakskiitu vajavat tööriista kasutada, kuvab helistaja tööriista
   nime ja argumendid ning küsib `Approve this MCP tool call? (y/N):`. Sisestage `n`
   (või vajutage sisestusklahvi) ja kinnitage, et tööriist ei käivitu. Käivitage helistaja
   uuesti ja sisestage `y` selle käivitamiseks.

Kui suunate sisendi helistajasse toru kaudu või käivitate selle ilma terminalita, keelab see kõik
heakskiidutaotlused küsimata. Helistaja ei saada kunagi `"store": false`,
, sest host vajab salvestatud olekut, et siduda teie vastus tema päringuga. Vt
[Heakskiitmine on teie koodi ülesanne](../README.md#approval-is-your-codes-job).

## Puhastamine

1. Peatage agent klahvikombinatsiooniga Ctrl+C, kustutage `.env`ja
   desaktiveerige ning kustutage `.venv` kui te seda enam ei vaja.
2. Kustutage tööriistakast ja kõik muud loodud ressursid. Kui olete lõpetanud, järgige juhiseid
   [Puhastamine, kui olete lõpetanud](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->