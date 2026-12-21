# Exemplu Python: agent găzduit cu Foundry Toolbox

**Opțional – necesită cloud.** Acest exemplu face parte din
[lecția 5.18](../README.md), care nu face parte din traseul gratuit pentru începători.

> [!WARNING]
> **Necesită Azure (resurse plătite).** Ai nevoie de un abonament Azure, de un
> proiect Microsoft Foundry cu un toolbox și de un model implementat. Aceste
> resurse pot costa bani cât timp există. Urmează instrucțiunile pentru
> [Curățare](#clean-up) când termini.

<!-- Separate callouts. -->

> Lecția aceasta vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Atenționare privind endpointul găzduit:** Această țintă se aplică codului local
și instrumentelor acestui curs, nu endpointului Foundry Toolbox găzduit. Acest exemplu nu
certifică ce revizie MCP folosește acel endpoint. Citește avertizarea din
[lecția 5.18](../README.md) înainte să te bazezi pe vreun `2026-07-28` comportament și
urmărește progresul în [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce găsești aici

| Fișier | Scop |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agent găzduit pe `http://localhost:8088`. Își obține instrumentele de la un toolbox cu `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Trimite agentului o întrebare și îți cere acordul înainte de a rula orice instrument care necesită aprobare. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Verificarea aprobării: doar biblioteca standard, deci este ușor de testat. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Teste offline pentru verificarea aprobării. Nu este nevoie de Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Șablon pentru setările tale. Copiază-l în `.env`; nu-l include niciodată într-un commit `.env`. |

## Cerințe preliminare

- Python 3.13 sau o versiune ulterioară.
- Un abonament Azure, un proiect Foundry, un model de chat implementat și un
  toolbox. Pentru demonstrația privind aprobările, marchează un instrument din toolbox ca
  `require_approval=always`. Consultă
  [Obține endpointul toolbox-ului](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Utilitarul [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  autentificat cu `az login`și cu acces la proiect.

## Configurare

Rulează aceste comenzi din acest `python` folder:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Editează `.env` și setează:

- `FOUNDRY_PROJECT_ENDPOINT`: endpointul proiectului tău,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: numele implementării modelului.
- `TOOLBOX_NAME`: numele toolbox-ului. Agentul folosește versiunea implicită a toolbox-ului
  .
- Opțional `TOOLBOX_ENDPOINT`: setează-l la un endpoint cu versiune
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) pentru a fixa o
  versiune. Are prioritate față de `TOOLBOX_NAME`.

## Rulează testele offline

Aceste teste verifică regulile de aprobare fără Azure:

```bash
python -m pytest -q
```

## Rulează agentul și clientul

1. Pornește agentul găzduit într-un terminal:

   ```bash
   python main.py
   ```

2. Într-un al doilea terminal (cu același mediu virtual activ), adresează-i o
   întrebare care necesită instrumentul tău de aprobare:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Când agentul dorește să folosească un instrument care necesită aprobare, clientul afișează numele instrumentului
   și argumentele și întreabă `Approve this MCP tool call? (y/N):`. Tastează `n`
   (sau apasă Enter) și confirmă că instrumentul nu rulează. Rulează clientul
   din nou și tastează `y` pentru a-l lăsa să ruleze.

Dacă redirecționezi intrarea către client sau îl rulezi fără terminal, acesta respinge fiecare
solicitare de aprobare fără să întrebe. Clientul nu trimite `"store": false`,
deoarece gazda are nevoie de starea salvată pentru a asocia răspunsul tău cu solicitarea ei. Consultă
[Aprobarea ține de codul tău](../README.md#approval-is-your-codes-job).

## Curățare

1. Oprește agentul cu Ctrl+C, șterge `.env`și
   dezactivează și șterge `.venv` dacă nu-ți mai trebuie.
2. Șterge toolbox-ul și orice alte resurse pe care le-ai creat. Urmează instrucțiunile
   [Curățare când termini](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->