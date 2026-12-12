# Eșantion Python: agent găzduit cu Foundry Toolbox

**Opțional – necesită cloud.** Acest eșantion face parte din
[lecția 5.18](../README.md), care nu face parte din traseul gratuit pentru începători.

> [!WARNING]
> **Necesită Azure (resurse cu plată).** Aveți nevoie de un abonament Azure, de un
> proiect Microsoft Foundry cu un toolbox și de un model implementat. Aceste
> resurse pot costa bani cât timp există. Urmați instrucțiunile
> [instrucțiunile de curățare](#clean-up) când terminați.

<!-- Separate callouts. -->

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Observație privind endpointul găzduit:** Acea țintă se aplică codului local și instrumentelor
acestui curs, nu endpointului Foundry Toolbox găzduit. Acest eșantion nu
atestă ce revizie MCP folosește endpointul respectiv. Citiți observația din
[lecția 5.18](../README.md) înainte să vă bazați pe vreun `2026-07-28` comportament și
urmăriți progresul în [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce conține

| Fișier | Scop |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agent găzduit pe `http://localhost:8088`. Își obține instrumentele dintr-un toolbox cu `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Trimite o întrebare agentului și vă întreabă înainte de a rula orice instrument care necesită aprobare. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Verificarea aprobării: numai biblioteca standard, deci ușor de testat. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Teste offline ale verificării aprobării. Nu este nevoie de Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Șablon pentru setările dvs. Copiați-l în `.env`; nu îl includeți niciodată într-un commit `.env`. |

## Cerințe preliminare

- Python 3.13 sau o versiune ulterioară.
- Un abonament Azure, un proiect Foundry, un model de chat implementat și un
  toolbox. Pentru demonstrația aprobării, marcați un instrument din toolbox ca
  `require_approval=always`. Consultați
  [Obțineți endpointul toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Utilitarul [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  autentificat cu `az login`, cu acces la proiect.

## Configurare

Rulați aceste comenzi din acest `python` director:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Editați `.env` și setați:

- `FOUNDRY_PROJECT_ENDPOINT`: endpointul proiectului dvs.,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: numele implementării modelului dvs.
- `TOOLBOX_NAME`: numele toolbox-ului dvs. Agentul folosește valoarea implicită a
  versiunii.
- Opțional `TOOLBOX_ENDPOINT`: setați-l la un endpoint cu versiune specificată
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) pentru a fixa o
  versiune. Are prioritate față de `TOOLBOX_NAME`.

## Rularea testelor offline

Aceste teste verifică regulile de aprobare fără Azure:

```bash
python -m pytest -q
```

## Rulați agentul și apelantul

1. Porniți agentul găzduit într-un terminal:

   ```bash
   python main.py
   ```

2. Într-un al doilea terminal (cu același mediu virtual activ), adresați o
   întrebare care necesită instrumentul dvs. de aprobare:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Când agentul dorește să folosească un instrument care necesită aprobare, apelantul afișează numele instrumentului
   și argumentele și vă întreabă `Approve this MCP tool call? (y/N):`. Tastați `n`
   (sau apăsați Enter) și confirmați că instrumentul nu rulează. Rulați apelantul
   din nou și tastați `y` pentru a-l lăsa să ruleze.

Dacă transmiteți date de intrare prin pipe către apelant sau îl rulați fără un terminal, acesta refuză fiecare
solicitare de aprobare fără să întrebe. Apelantul nu trimite `"store": false`,
deoarece gazda are nevoie de starea stocată pentru a asocia răspunsul dvs. cu solicitarea sa. Consultați
[Aprobarea ține de codul dvs.](../README.md#approval-is-your-codes-job).

## Curățare

1. Opriți agentul cu Ctrl+C, ștergeți `.env`, apoi
   dezactivați și ștergeți `.venv` dacă nu aveți nevoie de el.
2. Ștergeți toolbox-ul și orice alte resurse create. Urmați instrucțiunile din
   [secțiunea Curățare când terminați](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->