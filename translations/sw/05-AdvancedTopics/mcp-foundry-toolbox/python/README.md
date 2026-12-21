# Sampuli ya Python: wakala mwenyeji na Foundry Toolbox

**Hiari – inahitaji wingu.** Sampuli hii ni sehemu ya
[somo la 5.18](../README.md), ambalo liko nje ya mkondo wa bure wa wanaoanza.

> [!WARNING]
> **Inahitaji Azure (rasilimali za kulipia).** Unahitaji usajili wa Azure, mradi wa
> Microsoft Foundry wenye toolbox, na modeli iliyowekwa. Rasilimali hizi
> zinaweza kugharimu pesa zikiwa bado zipo. Fuata
> [Safisha](#clean-up) ukimaliza.

<!-- Separate callouts. -->

> Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahadhari kuhusu endpoint inayopangishwa:** Lengo hilo linahusu msimbo wa ndani wa kozi hii
na zana, si endpoint ya Foundry Toolbox inayopangishwa. Sampuli hii
haithibitishi toleo la MCP ambalo endpoint hiyo inatumia. Soma tahadhari katika
[somo la 5.18](../README.md) kabla ya kutegemea `2026-07-28` tabia yoyote, na
ufuatilie maendeleo katika [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Yaliyomo hapa

| Faili | Kusudi |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Wakala mwenyeji kwenye `http://localhost:8088`. Hupata zana zake kutoka kwa toolbox yenye `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Hutuma swali kwa wakala na kukuuliza kabla ya kuendesha zana yoyote inayohitaji idhini. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Ukaguzi wa idhini: maktaba ya kawaida pekee, kwa hivyo ni rahisi kuujaribu. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Majaribio ya nje ya mtandao ya ukaguzi wa idhini. Azure haihitajiki. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Kiolezo cha mipangilio yako. Nakili hadi `.env`; usiwahi kuwasilisha `.env`. |

## Masharti ya awali

- Python 3.13 au toleo la baadaye.
- Usajili wa Azure, mradi wa Foundry, modeli ya mazungumzo iliyowekwa na
  toolbox. Kwa onyesho la idhini, weka alama kwenye zana moja ya toolbox kama
  `require_approval=always`. Tazama
  [Pata endpoint ya toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Tumia [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ukiwa umeingia kwa kutumia `az login`, na uwe na ufikiaji wa mradi.

## Sanidi

Tekeleza amri hizi kutoka kwenye `python` folda:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Hariri `.env` na uweke:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint ya mradi wako,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: jina la utumiaji wa modeli yako.
- `TOOLBOX_NAME`: jina la toolbox yako. Wakala hutumia toleo chaguomsingi la toolbox
  lake.
- Hiari `TOOLBOX_ENDPOINT`: iweke kuwa endpoint yenye toleo
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) ili kubandika toleo moja
  la toleo. Inapewa kipaumbele kuliko `TOOLBOX_NAME`.

## Tekeleza majaribio ya nje ya mtandao

Majaribio haya hukagua kanuni za idhini bila Azure:

```bash
python -m pytest -q
```

## Endesha wakala na mteja

1. Anzisha wakala mwenyeji kwenye terminal moja:

   ```bash
   python main.py
   ```

2. Katika terminal ya pili (huku mazingira yale yale ya mtandaoni yakiwa yamewashwa), uliza
   swali linalohitaji zana yako ya idhini:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wakati wakala anapotaka zana inayohitaji idhini, mteja huonyesha jina la zana
   na hoja zake, kisha huuliza `Approve this MCP tool call? (y/N):`. Andika `n`
   (au bonyeza Enter) na uthibitishe kuwa zana haitekelezwi. Endesha mteja
   tena na uandike `y` ili kuiruhusu iendeshe.

Ukipeleka ingizo kwa mteja kupitia pipe au kuiendesha bila terminal, itakataa kila
ombi la idhini bila kuuliza. Mteja hatumi `"store": false`,
kwa sababu mwenyeji anahitaji hali iliyohifadhiwa ili kulinganisha jibu lako na ombi lake. Tazama
[Idhini ni jukumu la msimbo wako](../README.md#approval-is-your-codes-job).

## Safisha

1. Simamisha wakala kwa Ctrl+C, futa `.env`, na
   zima na ufute `.venv` ikiwa huitaji.
2. Futa toolbox na rasilimali nyingine ulizounda. Fuata
   [Safisha ukimaliza](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->