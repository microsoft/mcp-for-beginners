# Kuanza

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Jenga seva yako ya kwanza ya MCP](../../../translated_images/sw/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Bofya picha iliyo juu ili kutazama video ya somo hili)_

## Safari yako ya kujifunza

Kamilisha kwanza [Dhana za msingi](../01-CoreConcepts/README.md). Kisha fuata masomo haya
masomo kwa mpangilio. A **seva** hutoa zana au data; **mteja** huunganisha
nayo. Modeli kubwa ya lugha (LLM) ni ya hiari kwa masomo mawili ya kwanza.
Stdio humaanisha ingizo na towe sanifu: mitiririko ambayo hosti hutumia kubadilishana
ujumbe na mchakato wa seva ya ndani.

1. [Jenga seva yako ya kwanza](01-first-server/README.md).
2. [Unda mteja](02-client/README.md).
3. [Ongeza LLM kwenye mteja wako](03-llm-client/README.md).
4. [Tumia seva katika Visual Studio Code](04-vscode/README.md).
5. [Tumia usafirishaji wa stdio wa ndani](05-stdio-server/README.md).
6. [Tumia HTTP Inayoweza Kutiririshwa](06-http-streaming/README.md).
7. [Kagua na utatue hitilafu za seva](13-mcp-inspector/README.md).

Kisha, soma kuhusu [usalama wa MCP](../02-Security/README.md), halafu
[uthibitishaji rahisi](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), na
[usalama wa Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Rudi hapa kwa ajili ya [majaribio](08-testing/README.md) na
[usambazaji](09-deployment/README.md), kisha endelea na
[utekelezaji wa vitendo](../04-PracticalImplementation/README.md).

### Njia za hiari

Chunguza [Microsoft Foundry Toolkit](07-aitk/README.md) au
[hosti nyingine za MCP](12-mcp-hosts/README.md) baada ya kuweza kuendesha seva ya ndani.
Baada ya safari ya msingi, jaribu [matumizi ya kina ya seva](10-advanced/README.md),
[maombi yasiyo na hali na vishikio vilivyoainishwa wazi](17-stateless-core/README.md),
[ingizo la mtumiaji la mizunguko mingi](18-multi-round-trip/README.md) (ikiwemo
hali ya URL: uliza kwenye kivinjari bila kufichua vitambulisho),
[usajili na matukio ya mabadiliko](19-subscriptions/README.md),
[hamisha peer ya Novemba na uthibitishe itifaki iliyotumika](20-migrate-legacy-peer/README.md), au
[MCP Apps](15-mcp-apps/README.md). Haya yanazidi njia ya wanaoanza.

Vielelezo vya Sampling vinavyojitegemea viliondolewa. Tazama
[mahali somo la 3.14 lilipohamishiwa](14-sampling/README.md): muulize mtumiaji katika 3.18, au uite
modeli moja kwa moja katika 5.6.

**Hiari – huduma ya wingu inahitajika:** [Foundry Toolbox ni nini?](16-foundry-toolbox/README.md)
huorodhesha zana zilizo katika kisanduku cha zana cha Microsoft Foundry. Inahitaji Azure (rasilimali za kulipia)
na haijajumuishwa katika mkondo wa bure wa wanaoanza.

Itifaki ya Model Context (MCP) ni itifaki iliyo wazi inayosanifisha jinsi programu zinavyotoa muktadha kwa LLM. Fikiria MCP kama tundu la USB-C la programu za AI - hutoa njia sanifu ya kuunganisha modeli za AI na vyanzo tofauti vya data na zana.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kusanidi mazingira ya uendelezaji wa MCP katika C#, Java, Python, TypeScript na JavaScript
- Kujenga na kusambaza seva za msingi za MCP zenye vipengele maalum (rasilimali, vidokezo na zana)
- Kuunda programu za hosti zinazounganishwa na seva za MCP
- Kujaribu na kutatua hitilafu katika utekelezaji wa MCP
- Kuelewa changamoto za kawaida za usanidi na suluhisho zake
- Kuunganisha utekelezaji wako wa MCP na huduma maarufu za LLM

## Kusanidi Mazingira Yako ya MCP

Kabla ya kuanza kufanya kazi na MCP, ni muhimu kuandaa mazingira yako ya uendelezaji na kuelewa mtiririko wa msingi wa kazi. Sehemu hii itakuongoza katika hatua za awali za usanidi ili kuhakikisha unaanza kutumia MCP kwa urahisi.

### Mahitaji ya Awali

Kabla ya kuanza uendelezaji wa MCP, hakikisha una:

- **Mazingira ya Uendelezaji**: Kwa lugha uliyochagua (C#, Java, Python, TypeScript au JavaScript)
- **IDE/Kihariri**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm au kihariri chochote cha kisasa cha msimbo
- **Wasimamizi wa Vifurushi**: NuGet, Maven/Gradle, pip au npm/yarn
- **Funguo za API**: Kwa mifano tu inayopiga huduma ya nje ya AI; seva na mteja wa kwanza wa
  ndani havihitaji ufunguo. Usihifadhi funguo kwenye udhibiti wa msimbo wa chanzo.


### SDK Rasmi

Katika sura zijazo utaona suluhisho zilizojengwa kwa kutumia Python, TypeScript,
Java na .NET. Hizi hapa SDK rasmi.

Usaidizi wa SDK kwa MCP `2026-07-28` unazinduliwa kwa kujitegemea kwa kila lugha.
Kabla ya kuendesha mfano, angalia toleo la kifurushi chake na maelezo ya toleo la SDK
ili kujua marekebisho ya itifaki yanayotumika. Tazama
[orodha rasmi ya SDK](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Hutunzwa kwa ushirikiano na Microsoft
- [SDK ya Java](https://github.com/modelcontextprotocol/java-sdk) - Hutunzwa kwa ushirikiano na Spring AI
- [SDK ya TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Utekelezaji rasmi wa TypeScript
- [SDK ya Python](https://github.com/modelcontextprotocol/python-sdk) - Utekelezaji rasmi wa Python (`MCPServer`, inayoitwa `FastMCP` kabla ya SDK 2.x)
- [SDK ya Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Utekelezaji rasmi wa Kotlin
- [SDK ya Swift](https://github.com/modelcontextprotocol/swift-sdk) - Hutunzwa kwa ushirikiano na Loopwork AI
- [SDK ya Rust](https://github.com/modelcontextprotocol/rust-sdk) - Utekelezaji rasmi wa Rust
- [SDK ya Go](https://github.com/modelcontextprotocol/go-sdk) - Utekelezaji rasmi wa Go

## Hakiki uelewa wako

1. Kuna tofauti gani kati ya mteja wa MCP na seva ya MCP?
2. Ni usafirishaji upi unaoanzisha seva ya ndani kama mchakato mdogo?
3. Unapaswa kusoma nini kabla ya kuonyesha seva kwa watumiaji wengine?

Mteja wa MCP huunganisha kwenye seva, ambayo hutoa uwezo kama vile zana.
Usafirishaji wa stdio hutumia mchakato mdogo wa ndani. Soma hatua ya usalama kabla ya
kuifanya seva ipatikane kwa wengine.

## Mambo Muhimu ya Kukumbuka

- Kusanidi mazingira ya uendelezaji wa MCP ni rahisi kwa kutumia SDK mahususi za lugha
- Kujenga seva za MCP kunahusisha kuunda na kusajili zana zenye skima zilizo wazi
- Wateja wa MCP huunganisha kwenye seva na modeli ili kutumia uwezo uliopanuliwa
- Kujaribu na kutatua hitilafu ni muhimu ili utekelezaji wa MCP uwe wa kuaminika
- Chaguo za usambazaji huanzia uendelezaji wa ndani hadi suluhisho za wingu

## Mazoezi

Tuna seti ya sampuli zinazokamilisha mazoezi utakayoyaona katika sura zote za sehemu hii. Aidha, kila sura ina mazoezi na kazi zake yenyewe

- [Kikokotoo cha Java](./samples/java/calculator/README.md)
- [Kikokotoo cha .NET](./samples/csharp/README.md)
- [Kikokotoo cha JavaScript](./samples/javascript/README.md)
- [Kikokotoo cha TypeScript](./samples/typescript/README.md)
- [Kikokotoo cha Python](./samples/python/README.md)

## Nyenzo za Ziada

- [Jenga Ajenti kwa kutumia Model Context Protocol kwenye Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Nini kinafuata

Anza na somo la kwanza: [Kuunda seva yako ya kwanza ya MCP](01-first-server/README.md)

Baada ya Inspector, fuata hatua za usalama na majaribio katika
[safari yako ya kujifunza](#your-learning-path) kabla ya kuendelea na Moduli ya 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->