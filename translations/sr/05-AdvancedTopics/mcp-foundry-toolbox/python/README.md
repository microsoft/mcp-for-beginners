# Python узорак: хостовани агент са Foundry Toolbox

**Опционо – потребан је облак.** Овај узорак припада
[лекцији 5.18](../README.md), која је изван бесплатног почетничког курса.

> [!WARNING]
> **Потребан је Azure (плаћени ресурси).** Потребна вам је Azure претплата,
> Microsoft Foundry пројекат са алатницом и распоређен модел. Ови
> ресурси могу коштати док постоје. Пратите
> [Чишћење](#clean-up) када завршите.

<!-- Separate callouts. -->

> Ова лекција циља [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Напомена о хостованој крајњој тачки:** Тај циљ се односи на локални код овог курса
и алате, а не на хостовану крајњу тачку Foundry Toolbox. Овај узорак не
потврђује коју ревизију MCP-а та крајња тачка подржава. Прочитајте напомену у
[лекцији 5.18](../README.md) пре него што се ослоните на било какво `2026-07-28` понашање, и
пратите напредак у [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Шта је овде

| Датотека | Сврха |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Хостовани агент на `http://localhost:8088`. Своје алате добија из алатнице са `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Шаље агенту питање и пита вас пре него што покрене било који алат за који је потребно одобрење. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Провера одобрења: користи само стандардну библиотеку, па је лако тестирати. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Офлајн тестови провере одобрења. Azure није потребан. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Шаблон за ваша подешавања. Копирајте га у `.env`; никада не урезујте `.env`. |

## Предуслови

- Python 3.13 или новији.
- Azure претплата, Foundry пројекат, распоређен модел за ћаскање и
  алатница. За демонстрацију одобрења, означите један алат алатнице
  `require_approval=always`. Погледајте
  [Преузмите крајњу тачку алатнице](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Алатка [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  пријављен помоћу `az login`, са приступом пројекту.

## Подешавање

Покрените ове команде из ове `python` фасцикле:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Уредите `.env` и поставите:

- `FOUNDRY_PROJECT_ENDPOINT`: крајњу тачку вашег пројекта,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: име вашег распоређеног модела.
- `TOOLBOX_NAME`: име ваше алатнице. Агент користи подразумевану
  верзију.
- Опционо `TOOLBOX_ENDPOINT`: поставите је на крајњу тачку са верзијом
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) да бисте је фиксирали на
  верзију. Ово има предност у односу на `TOOLBOX_NAME`.

## Покретање офлајн тестова

Ови тестови проверавају правила одобравања без Azure-а:

```bash
python -m pytest -q
```

## Покретање агента и позиваоца

1. Покрените хостованог агента у једном терминалу:

   ```bash
   python main.py
   ```

2. У другом терминалу (са активним истим виртуелним окружењем), поставите
   питање за које је потребан ваш алат за одобравање:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Када агент затражи алат за који је потребно одобрење, позивалац приказује назив алата
   и аргументе и пита `Approve this MCP tool call? (y/N):`. Откуцајте `n`
   (или притисните Enter) и потврдите да се алат не покреће. Поново покрените позиваоца
   и откуцајте `y` да бисте дозволили његово покретање.

Ако проследите улаз позиваоцу цевоводом или га покренете без терминала, он одбија сваки
захтев за одобрење без питања. Позивалац никада не шаље `"store": false`,
јер је хосту потребно сачувано стање да би повезао ваш одговор са захтевом. Погледајте
[Одобравање је одговорност вашег кода](../README.md#approval-is-your-codes-job).

## Чишћење

1. Зауставите агента помоћу Ctrl+C, избришите `.env`, и
   деактивирајте и избришите `.venv` ако вам више није потребно.
2. Избришите алатницу и све друге ресурсе које сте креирали. Пратите
   [Чишћење када завршите](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->