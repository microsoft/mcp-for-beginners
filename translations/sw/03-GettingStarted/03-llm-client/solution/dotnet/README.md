# Endesha mfano huu

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) kwa kutumia C# SDK rasmi 2.4.1.

Endesha mteja wa .NET unaounganisha modeli na seva ya kikokotoo cha ndani.

## Utakachojifunza

Badilisha zana za MCP kuwa ufafanuzi wa zana za modeli na utekeleze zana iliyochaguliwa.

## Mahitaji ya awali

> [!NOTE]
> Sambaza modeli inayotumika kama `gpt-5.1` katika Microsoft Foundry na usanidi
> endpoint yake, ufunguo wa API na jina la deployment.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Tumia [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Tumia nakala kamili ya hazina na utekeleze amri kutoka kwenye saraka hii. Maombi kwa mtoa huduma
yanaweza kutozwa. Kidokezo kisichobadilika cha hesabu na ufafanuzi wa zana
hutumwa kwa mtoa huduma wa modeli; tumia mifano isiyo na taarifa nyeti ukibadilisha.
Hoja za miito ya zana huchapishwa, kwa hiyo kagua matokeo kabla ya kuyashiriki.

Mteja wa MCP hubandika toleo la itifaki `2026-07-28` ili ugunduzi na metadata za kila ombi zisirudi kimyakimya kwenye handshake ya zamani. Mteja wa OpenAI huita modeli moja kwa moja; mfano huu hautumii sampuli za MCP zinazoanzishwa na seva.

## Jenga seva

Mteja huwasha seva ya .NET iliyokusanywa kutoka `02-client/solution/server`, kwa hiyo ijenge kwanza:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Sakinisha maktaba

```sh
dotnet restore
```

Hii husakinisha mteja wa OpenAI wa .NET na SDK ya Model Context Protocol.

## Endesha

```sh
dotnet run
```

Ukitumia modeli inayochagua zana ya `add` , kagua jina na hoja zake kisha
ingiza `y` ili kuidhinisha. Kukataa au ingizo lisiloingiliana husababisha mchakato kusitishwa kwa usalama. Matokeo
yanaweza kufanana na yafuatayo; chaguo na jibu la modeli yanaweza kutofautiana.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Mteja huorodhesha zana za seva, hutoa ufafanuzi wake kwa modeli,
na kuchapisha matokeo modeli inapochagua zana. Mfano huu hautumi
matokeo ya zana kurudi kwa modeli ili ipate jibu lingine.

## Jaribu bila vitambulisho vya wingu

Kutoka kwenye nakala kamili ya hazina, fuata [maagizo ya majaribio ya .NET](../../../tests/dotnet/README.md). Suite huwasha endpoint ya ndani ya modeli ya majaribio, hukagua ufafanuzi wa zana uliozalishwa, na kuthibitisha kuwa miito ya zana isiyoingiliana inakataliwa. Haitumi maombi yoyote ya wingu na haihitaji vitambulisho.

Utekelezaji wa moja kwa moja wa Microsoft Foundry unahitaji vitambulisho na deployment inayotumika.
Mock haithibitishi uidhinishaji wa wingu au upatikanaji wa modeli.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuwasha seva yake, hakikisha kuwa `dotnet build` imekamilika katika
saraka ya seva. Kwa hitilafu za mtoa huduma, hakikisha endpoint, jina la deployment,
na ufunguo wa API kwenye terminal hiyo hiyo; usishiriki ufunguo huo.

## Jipime uelewa

Je, mock ya nje ya mtandao huthibitisha ufikiaji wa deployment yako ya wingu? Hapana. Hujaribu
mteja na seva ya MCP bila kutuma ombi la wingu.

## Muhtasari

Mteja hutoa ufafanuzi wa zana za MCP kwa modeli na kuita seva.

## Kinachofuata

Endelea na [kwa kutumia seva katika VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->