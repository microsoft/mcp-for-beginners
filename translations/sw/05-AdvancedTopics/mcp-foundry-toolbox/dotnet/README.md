# .NET sample: wakala mwenyeji anayetumia Foundry Toolbox

**Si lazima – huduma za wingu zinahitajika.** Sampuli hii ni sehemu ya
[somo la 5.18](../README.md), ambalo halipo kwenye mkondo wa bila malipo wa wanaoanza.

> [!WARNING]
> **Inahitaji Azure (na rasilimali zinazolipiwa).** Unahitaji usajili wa Azure,
> mradi wa Microsoft Foundry wenye kisanduku cha zana, na modeli iliyosambazwa. Rasilimali hizi
> zinaweza kugharimu pesa zikiwa bado zinapatikana. Fuata
> [Kusafisha](#clean-up) ukimaliza.

<!-- Separate callouts. -->

> Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahadhari kuhusu endpoint mwenyeji:** Lengo hilo linatumika kwa msimbo na zana za ndani za kozi hii
na si kwa endpoint mwenyeji ya Foundry Toolbox. Sampuli hii haithibitishi
ni toleo gani la MCP linalotumiwa na endpoint hiyo. Soma tahadhari katika
[somo la 5.18](../README.md) kabla ya kutegemea tabia yoyote, na `2026-07-28` na
ufuatilie maendeleo katika [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Yaliyomo hapa

| Mradi | Madhumuni |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Wakala mwenyeji kwenye `http://localhost:8088`. Hupata zana zake kutoka kwa kisanduku cha zana chenye `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Hutuma swali kwa wakala na kukuuliza kabla ya kuendesha zana yoyote inayohitaji idhini. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Ukaguzi wa idhini. Hakuna vitegemezi vya vifurushi, kwa hivyo ni rahisi kujaribu. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Majaribio ya haraka ya nje ya mtandao ya ukaguzi wa idhini. Haihitaji Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Kiolezo cha mipangilio yako. Nakili kwenye `.env`; usiweke kamwe kwenye hifadhi `.env`. |

`HostedAgent` hutumia `Microsoft.Agents.AI.Foundry` na
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, ambazo ni vifurushi vya toleo la majaribio.
vya toleo la majaribio.

## Mahitaji ya awali

- [SDK ya .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Usajili wa Azure, mradi wa Foundry, modeli ya gumzo iliyosambazwa na
  kisanduku cha zana. Kwa onyesho la idhini, weka alama kwenye zana moja ya kisanduku cha zana kuwa
  `require_approval=always`. Tazama
  [Pata endpoint ya kisanduku cha zana](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ya [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ukiwa umeingia kwa kutumia `az login`, na ukiwa na ruhusa ya kufikia mradi.

## Sanidi

Tekeleza amri hizi kutoka kwenye `dotnet` folda hii:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Hariri `.env` na uweke:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint ya mradi wako,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: jina la usambazaji wa modeli yako.
- `TOOLBOX_NAME`: jina la kisanduku chako cha zana.

Wakala husimama na kuonyesha hitilafu ikiwa mojawapo ya mipangilio hii haipo. `AddFoundryToolboxes`
huunganisha kwenye endpoint ya mtumiaji wa kisanduku cha zana, kwa hivyo sampuli hii hufuata kila wakati
toleo chaguomsingi la kisanduku cha zana. Ili kutumia toleo jipya, liweke rasmi; tazama
[Bainisha toleo la kisanduku cha zana](../README.md#pin-a-toolbox-version).

## Tekeleza majaribio ya nje ya mtandao

```bash
dotnet run --project tests
```

Uendeshaji huchapisha `PASS` kwa kila ukaguzi na hutoka kwa msimbo usio sifuri ikiwa ukaguzi wowote
utashindwa.

## Tekeleza wakala na programu inayoita

1. Anzisha wakala mwenyeji kwenye terminal moja:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Kwenye terminal ya pili, uliza swali linalohitaji zana yako ya idhini:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wakala anapotaka kutumia zana inayohitaji idhini, programu inayoita huonyesha jina la zana
   na hoja zake, kisha hukuuliza `Approve this MCP tool call? (y/N):`. Andika `n`
   (au bonyeza Enter) na uthibitishe kuwa zana haijaendeshwa. Tekeleza programu inayoita
   tena na uandike `y` ili iruhusiwe kuendeshwa.

Ukielekeza ingizo kwenye programu inayoita, itakataa kila ombi la idhini
bila kuuliza. Programu inayoita haitumi kamwe `"store": false`, kwa sababu mwenyeji anahitaji
hali iliyohifadhiwa ili kuoanisha jibu lako na ombi lake. Tazama
[Idhini ni jukumu la msimbo wako](../README.md#approval-is-your-codes-job).

## Safisha

1. Simamisha wakala kwa Ctrl+C na ufute `.env`.
2. Futa kisanduku cha zana na rasilimali nyingine zozote ulizounda. Fuata
   [Kusafisha ukimaliza](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->