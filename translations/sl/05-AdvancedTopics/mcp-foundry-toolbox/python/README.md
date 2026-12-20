# Primer v Pythonu: gostujoči agent z orodjem Foundry Toolbox

**Izbirno – potreben je oblak.** Ta primer je del
[lekcije 5.18](../README.md), ki ni del brezplačne začetne učne poti.

> [!WARNING]
> **Zahteva Azure (plačljive vire).** Potrebujete naročnino Azure,
> projekt Microsoft Foundry z naborom orodij in uveden model. Ti
> viri so lahko plačljivi, dokler obstajajo. Ko končate, upoštevajte navodila za
> [čiščenje](#clean-up) .

<!-- Separate callouts. -->

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Opozorilo glede gostujoče končne točke:** Ta cilj velja za lokalno kodo tega tečaja
in orodja, ne pa za gostujočo končno točko Foundry Toolbox. Ta primer ne
potrjuje, katero različico MCP uporablja ta končna točka. Preden se zanesete na kar koli, preberite opozorilo v
[lekciji 5.18](../README.md) preden se zanesete na kakršno koli `2026-07-28` delovanje, in
spremljajte napredek v [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Kaj je tukaj

| Datoteka | Namen |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Gostujoči agent v `http://localhost:8088`. Orodja pridobiva iz nabora orodij z `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Agentu pošlje vprašanje in vas vpraša za dovoljenje, preden zažene katero koli orodje, ki ga zahteva. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Preverjanje odobritve: uporablja samo standardno knjižnico, zato ga je preprosto preizkusiti. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Preizkusi preverjanja odobritve brez povezave. Azure ni potreben. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Predloga za vaše nastavitve. Kopirajte jo v `.env`; nikoli ne potrdite `.env`. |

## Predpogoji

- Python 3.13 ali novejši.
- Naročnina Azure, projekt Foundry, uveden model za klepet in
  nabor orodij. Za predstavitev odobritve označite eno orodje nabora orodij
  `require_approval=always`. Glejte
  [Pridobite končno točko nabora orodij](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- V [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  prijavljen `az login`, z dostopom do projekta.

## Nastavitev

Te ukaze zaženite iz te `python` mape:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Uredite `.env` in nastavite:

- `FOUNDRY_PROJECT_ENDPOINT`: končno točko projekta,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: ime uvedbe modela.
- `TOOLBOX_NAME`: ime nabora orodij. Agent uporablja privzeto
  različico nabora orodij.
- Izbirno `TOOLBOX_ENDPOINT`: nastavite različico z različico
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) za pripenjanje določene
  različice. Ta ima prednost pred `TOOLBOX_NAME`.

## Zaženite preizkuse brez povezave

Ti preizkusi preverijo pravila odobritve brez Azure:

```bash
python -m pytest -q
```

## Zagon agenta in klicatelja

1. Zaženite gostujočega agenta v enem terminalu:

   ```bash
   python main.py
   ```

2. V drugem terminalu (z aktivnim istim virtualnim okoljem), zastavite
   vprašanje, pri katerem je treba odobriti uporabo orodja:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Ko želi agent uporabiti orodje, za katero je potrebna odobritev, klicatelj prikaže ime orodja
   in argumente ter vpraša `Approve this MCP tool call? (y/N):`. Vnesite `n`
   (ali pritisnite Enter) in preverite, da se orodje ne zažene. Znova zaženite klicatelja
   in vnesite `y` da dovolite zagon.

Če klicatelju posredujete vhod prek cevi ali ga zaženete brez terminala, bo zavrnil vsako
zahtevo za odobritev, ne da bi vprašal. Klicatelj nikoli ne pošlje `"store": false`,
ker gostitelj potrebuje shranjeno stanje, da vaš odgovor poveže z zahtevo. Glejte
[Odobritev je odgovornost vaše kode](../README.md#approval-is-your-codes-job).

## Čiščenje

1. Ustavite agenta s Ctrl+C, izbrišite `.env`, in
   deaktivirajte in izbrišite `.venv` , če ga ne potrebujete.
2. Izbrišite nabor orodij in vse druge vire, ki ste jih ustvarili. Upoštevajte navodila za
   [čiščenje, ko končate](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->