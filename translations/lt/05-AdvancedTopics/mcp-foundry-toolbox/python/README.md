# „Python“ pavyzdys: priglobtas agentas su Foundry Toolbox

**Neprivaloma – reikalingi debesijos ištekliai.** Šis pavyzdys priklauso
[5.18 pamokai](../README.md), kuri nepatenka į nemokamą pradedančiųjų kursą.

> [!WARNING]
> **Reikalinga „Azure“ (mokami ištekliai).** Reikalinga Azure prenumerata, „
> Microsoft Foundry“ projektas su įrankių rinkiniu ir įdiegtas modelis. Šie
> ištekliai gali kainuoti, kol jie egzistuoja. Baigę vadovaukitės
> [Išvalymas](#clean-up) kai baigsite.

<!-- Separate callouts. -->

> Šioje pamokoje taikoma [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Pastaba dėl priglobto galinio punkto:** Ši versija taikoma šio kurso vietiniam kodui
ir įrankiams, o ne priglobtam Foundry Toolbox galiniam punktui. Šis pavyzdys
nepatvirtina, kurią MCP versiją naudoja tas galinis punktas. Perskaitykite pastabą, pateiktą
[5.18 pamokoje](../README.md) prieš pasikliaudami bet kokia `2026-07-28` elgsena, ir
stebėkite pažangą įraše [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Kas čia pateikta

| Failas | Paskirtis |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Priglobtas agentas, veikiantis su `http://localhost:8088`. Įrankius gauna iš įrankių rinkinio, kuriame yra `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Siunčia agentui klausimą ir prieš paleidžiant bet kurį patvirtinimo reikalaujantį įrankį paprašo jūsų leidimo. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Patvirtinimo patikra: naudojama tik standartinė biblioteka, todėl ją lengva testuoti. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Patvirtinimo patikros testai neprisijungus. Azure nereikia. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Nustatymų šablonas. Nukopijuokite jį į `.env`; niekada neįkelkite `.env`. |

## Būtinosios sąlygos

- Python 3.13 arba naujesnė versija.
- Azure prenumerata, Foundry projektas, įdiegtas pokalbių modelis ir
  įrankių rinkinys. Patvirtinimo demonstracijai vieną įrankių rinkinio įrankį pažymėkite
  `require_approval=always`. Žr.
  [Gaukite įrankių rinkinio galinio punkto adresą](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Naudokite [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prisijungę naudodami `az login`, turėdami prieigą prie projekto.

## Sąranka

Vykdykite šias komandas iš šio `python` aplanko:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Redaguokite `.env` ir nustatykite:

- `FOUNDRY_PROJECT_ENDPOINT`: projekto galinio punkto adresas,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: modelio diegimo pavadinimas.
- `TOOLBOX_NAME`: įrankių rinkinio pavadinimas. Agentas naudoja numatytąją įrankių rinkinio
  versiją.
- Pasirinktinai `TOOLBOX_ENDPOINT`: nustatykite versijuotą galinį punktą
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) , kad prisegtumėte vieną
  versiją. Ji turi pirmenybę prieš `TOOLBOX_NAME`.

## Vykdykite testus neprisijungę

Šie testai tikrina patvirtinimo taisykles nenaudojant Azure:

```bash
python -m pytest -q
```

## Paleiskite agentą ir kvietimo programą

1. Paleiskite priglobtą agentą viename terminale:

   ```bash
   python main.py
   ```

2. Antrame terminale (aktyvinę tą pačią virtualiąją aplinką)užduokite
   klausimą, kuriam reikia jūsų patvirtinimo įrankio:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kai agentas nori naudoti patvirtinimo reikalaujantį įrankį, kvietimo programa parodo įrankio
   pavadinimą ir argumentus bei klausia `Approve this MCP tool call? (y/N):`. Įveskite `n`
   (arba paspauskite Enter) ir patvirtinkite, kad įrankis nepaleidžiamas. Vėl paleiskite kvietimo programą
   ir įveskite `y` , kad leistumėte jį paleisti.

Jei nukreipiate įvestį į kvietimo programą arba paleidžiate ją be terminalo, ji atmeta kiekvieną
patvirtinimo užklausą nepaklaususi. Kvietimo programa niekada nesiunčia `"store": false`,
nes pagrindinei programai reikia išsaugotos būsenos, kad jūsų atsakymą susietų su jos užklausa. Žr.
[Patvirtinimas – jūsų kodo užduotis](../README.md#approval-is-your-codes-job).

## Išvalykite išteklius

1. Sustabdykite agentą paspausdami Ctrl+C, ištrinkite `.env`ir
   išjunkite ir ištrinkite `.venv` , jei jums jų nebereikia.
2. Ištrinkite įrankių rinkinį ir visus kitus sukurtus išteklius. Vadovaukitės
   [instrukcijomis „Išvalymas“, kai baigsite.](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->