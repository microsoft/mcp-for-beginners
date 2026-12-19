# Pagsisimula

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Buuin ang Iyong Unang MCP Server](../../../translated_images/tl/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(I-click ang larawan sa itaas para panoorin ang video ng araling ito)_

## Landas ng iyong pagkatuto

Unahin ang pagkumpleto sa [Mga pangunahing konsepto](../01-CoreConcepts/README.md). Pagkatapos, sundin ang mga
aralin ayon sa pagkakasunod-sunod. Ang isang **server** ay naglalantad ng mga tool o data; ang isang **client** ay kumokonekta
rito. Opsyonal ang isang malaking language model (LLM) para sa unang dalawang aralin.
Ang ibig sabihin ng Stdio ay standard input at output: ang mga stream na ginagamit ng isang host para makipagpalitan ng
mga mensahe sa isang lokal na proseso ng server.

1. [Buuin ang iyong unang server](01-first-server/README.md).
2. [Gumawa ng client](02-client/README.md).
3. [Magdagdag ng LLM sa iyong client](03-llm-client/README.md).
4. [Gumamit ng server sa Visual Studio Code](04-vscode/README.md).
5. [Gamitin ang lokal na stdio transport](05-stdio-server/README.md).
6. [Gamitin ang Streamable HTTP](06-http-streaming/README.md).
7. [Suriin at i-debug ang isang server](13-mcp-inspector/README.md).

Susunod, pag-aralan ang [seguridad ng MCP](../02-Security/README.md), pagkatapos ay
[simpleng pagpapatotoo](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), at
[seguridad ng Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Bumalik dito para sa [pagsubok](08-testing/README.md) at
[pag-deploy](09-deployment/README.md), pagkatapos ay magpatuloy sa
[praktikal na implementasyon](../04-PracticalImplementation/README.md).

### Mga opsyonal na landas

Galugarin ang [Microsoft Foundry Toolkit](07-aitk/README.md) o
[iba pang MCP host](12-mcp-hosts/README.md) kapag nakapagpatakbo ka na ng lokal na server.
Pagkatapos ng pangunahing landas, subukan ang [mas masulong na paggamit ng server](10-advanced/README.md),
[mga stateless request at tahasang handle](17-stateless-core/README.md),
[input ng user sa maraming round trip](18-multi-round-trip/README.md) (kabilang ang
URL mode: magtanong sa browser nang hindi inilalantad ang mga kredensyal),
[mga subscription at kaganapan ng pagbabago](19-subscriptions/README.md),
[ilipat ang isang peer ng November at patunayan kung aling protocol ang tumakbo](20-migrate-legacy-peer/README.md), o
[MCP Apps](15-mcp-apps/README.md). Lampas ang mga ito sa landas para sa mga baguhan.

Inalis na ang mga standalone na Sampling demo. Tingnan
[kung saan inilipat ang aralin 3.14](14-sampling/README.md): magtanong sa isang user sa 3.18, o tumawag sa
isang modelo nang direkta sa 5.6.

**Opsyonal – kailangan ng cloud:** [Ano ang Foundry Toolbox?](16-foundry-toolbox/README.md)
inililista ang mga tool sa isang Microsoft Foundry toolbox. Kailangan nito ng mga (may bayad na resource sa Azure)
at hindi ito bahagi ng libreng landas para sa mga baguhan.

Ang Model Context Protocol (MCP) ay isang bukas na protocol na nagtatakda ng pamantayan kung paano nagbibigay ng konteksto ang mga application sa mga LLM. Isipin ang MCP na parang USB-C port para sa mga AI application—nagbibigay ito ng istandardisadong paraan para ikonekta ang mga AI model sa iba't ibang data source at tool.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Mag-set up ng mga development environment para sa MCP sa C#, Java, Python, TypeScript, at JavaScript
- Bumuo at mag-deploy ng mga pangunahing MCP server na may mga pasadyang feature (mga resource, prompt, at tool)
- Gumawa ng mga host application na kumokonekta sa mga MCP server
- Subukan at i-debug ang mga implementasyon ng MCP
- Unawain ang mga karaniwang hamon sa pag-set up at ang mga solusyon sa mga ito
- Ikonekta ang mga implementasyon mo ng MCP sa mga sikat na serbisyo ng LLM

## Pag-set Up ng Iyong MCP Environment

Bago ka magsimulang magtrabaho sa MCP, mahalagang ihanda ang iyong development environment at unawain ang pangunahing daloy ng trabaho. Gagabayan ka ng seksiyong ito sa mga unang hakbang sa pag-set up para matiyak na magiging maayos ang pagsisimula mo sa MCP.

### Mga Kinakailangan

Bago sumabak sa pag-develop ng MCP, tiyaking mayroon ka ng mga sumusunod:

- **Development environment**: Para sa wikang pinili mo (C#, Java, Python, TypeScript, o JavaScript)
- **IDE/o editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, o anumang makabagong code editor
- **Mga package manager**: NuGet, Maven/Gradle, pip, o npm/yarn
- **Mga API key**: Para lamang sa mga halimbawang tumatawag sa isang panlabas na serbisyo ng AI; hindi kailangan ng una
  na lokal na server at client ang mga ito. Huwag isama ang mga key sa source control.


### Mga opisyal na SDK

Sa mga susunod na kabanata, makakakita ka ng mga solusyong binuo gamit ang Python, TypeScript,
Java at .NET. Narito ang mga opisyal na SDK.

Unti-unting inilulunsad ang suporta ng SDK para sa MCP `2026-07-28` nang magkakahiwalay para sa bawat wika.
Bago magpatakbo ng halimbawa, tingnan ang bersyon ng package nito at ang mga tala ng release ng SDK
para sa mga sinusuportahang rebisyon ng protocol. Tingnan ang
[opisyal na listahan ng SDK](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Pinananatili sa pakikipagtulungan sa Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Pinananatili sa pakikipagtulungan sa Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Ang opisyal na implementasyon ng TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Ang opisyal na implementasyon ng Python (`MCPServer`, na tinawag na `FastMCP` bago ang SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Ang opisyal na implementasyon ng Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Pinananatili sa pakikipagtulungan sa Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Ang opisyal na implementasyon ng Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Ang opisyal na implementasyon ng Go

## Suriin ang iyong pagkaunawa

1. Ano ang pagkakaiba ng isang MCP client at isang MCP server?
2. Aling transport ang nagsisimula ng lokal na server bilang subprocess?
3. Ano ang dapat mong pag-aralan bago ilantad ang isang server sa ibang mga user?

Kumokonekta ang isang MCP client sa isang server, na naglalantad ng mga kakayahan gaya ng mga tool.
Gumagamit ang stdio transport ng lokal na subprocess. Pag-aralan ang yugto ng seguridad bago
gawing available sa iba ang isang server.

## Mahahalagang Punto

- Madaling mag-set up ng MCP development environment gamit ang mga SDK na partikular sa bawat wika
- Kasama sa pagbuo ng mga MCP server ang paggawa at pagrerehistro ng mga tool na may malinaw na schema
- Kumokonekta ang mga MCP client sa mga server at modelo para magamit ang mas malawak na mga kakayahan
- Mahalaga ang pagsubok at pag-debug para sa maaasahang mga implementasyon ng MCP
- Iba-iba ang mga opsyon sa pag-deploy, mula sa lokal na development hanggang sa mga solusyong nakabatay sa cloud

## Pagsasanay

Mayroon kaming koleksiyon ng mga sample na umaakma sa mga pagsasanay na makikita mo sa lahat ng kabanata sa seksiyong ito. Bukod dito, mayroon ding kani-kaniyang pagsasanay at takdang-aralin ang bawat kabanata

- [Java Calculator](./samples/java/calculator/README.md)
- [.NET Calculator](./samples/csharp/README.md)
- [JavaScript Calculator](./samples/javascript/README.md)
- [TypeScript Calculator](./samples/typescript/README.md)
- [Python Calculator](./samples/python/README.md)

## Mga Karagdagang Mapagkukunan

- [Bumuo ng mga Agent gamit ang Model Context Protocol sa Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Ano ang susunod

Magsimula sa unang aralin: [Paggawa ng iyong unang MCP Server](01-first-server/README.md)

Pagkatapos ng Inspector, sundin ang mga yugto ng seguridad at pagsubok sa
[iyong landas ng pagkatuto](#your-learning-path) bago magpatuloy sa Module 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->