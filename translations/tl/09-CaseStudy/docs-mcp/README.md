# Pag-aaral ng kaso: Pagkuha ng dokumentasyon at mga plano sa pag-aaral gamit ang MCP

Magdala ng dokumentasyon sa iyong terminal o editor sa pamamagitan ng MCP tool. Ginagamit ng
araling ito ang opisyal na Python SDK para sa paghahanap ng dokumentasyon, at muling ginagamit ang kakayahang iyon sa paghahanap upang bumuo ng
lingguhang plano sa pag-aaral.

Para sa araling ito ang target ay [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Intermediate. **Oras:** 45–90 minuto, hindi kasama ang pag-install at
mga download. Magsimula sa [pagsasanay ng client sa module 3](../../03-GettingStarted/02-client/README.md)
at [module 8](../../08-BestPractices/README.md). Kailangan mo ng Python 3.10 o mas bago
at terminal; kailangan ng internet access para sa pag-install. Hindi kailangan ng
account o tuloy-tuloy na koneksyon sa network para sa default na lokal na pagsasanay.

Ang client ay programang humihiling ng tool; ang server naman ang nagbibigay ng tool.
*stdio* ay nangangahulugang nagpapalitan ng mga mensahe ang mga programa sa pamamagitan ng standard input at output.
Ginagamit ng walkthrough ang Streamable HTTP para sa lokal na server at sa opsyonal na
halimbawa ng remote. Kapag wala ang `--server` (o mayroon nito, `--server demo`)sa halip ay sinisimulan ng Python client
ang lokal na server at ginagamit nito ang stdio.

## Mga layunin sa pagkatuto

- Ikonekta ang isang client sa MCP server gamit ang stdio o Streamable HTTP.
- Tiyakin ang suporta sa MCP 2026-07-28 sa pamamagitan ng aktuwal na discovery request.
- Tuklasin at tawagin ang `microsoft_docs_search` gamit ang isang query.
- Pangasiwaan ang mga resulta ng text na may uri, structured output, at mga pagkabigo ng tool.
- Gawing plano sa pag-aaral ang isang paksa at tagal, na nakabatay sa ibinalik na dokumentasyon.
- I-configure ang isang editor client nang hindi ipinagkakamali ang configuration ng client at
  pagiging tugma sa protocol ng server.

## Mga hangganan ng protocol at provider

Gumagamit bilang default ang mga maipapatakbong halimbawa sa Python ng `mcp==2.3.0` at MCP **2026-07-28** .
Gumagamit ang mga ito ng aktuwal na lokal na SDK server na may malinaw na label at piniling offline na
set ng sanggunian. Hindi kailangan ng modelo o cloud account.

Noong **Disyembre 3, 2026**, tinanggihan ng pampublikong endpoint ng Microsoft Learn ang isang aktuwal na
modernong discovery request gamit ang `Method 'server/discover' is not available.`
Matagumpay na nakipagnegosasyon ang tahasang legacy compatibility run gamit ang **2025-06-18** at
nakakuha ito ng dokumentasyon. Kaya hindi kailanman tahimik na nagda-downgrade ang halimbawa: magkahiwalay na pagsasanay ang lokal na
modernong paggamit at panlabas na legacy interoperability.

Nakabatay sa mga request ang modernong MCP, hindi ito initialization session. Tingnan ang
[versioning at compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Transport ang Streamable HTTP; hindi nito ipinahihiwatig na ipinadadala nang paisa-isang token ang bawat resulta ng paghahanap.
Hinihintay ng mga halimbawa ang resulta ng tool na may uri.

## Sitwasyon 1: Maghanap ng dokumentasyon

Hanapin ang dalawang branch sa [solution index](./solution/README.md). Sundin ang
[mga tagubilin sa pag-set up ng Python](./solution/python/README.md), simulan doon ang lokal na HTTP
server gaya ng inilalarawan, at patakbuhin mula sa `solution/python` directory ang command
sa isa pang terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Ipinadadala ng client ang `server/discover`, sinusuri ang `supportedVersions`, inililista ang mga tool,
at tinatawag ang `microsoft_docs_search`. Ipinapakita nito ang ibinalik na dokumentasyon sa halip na
ipagpalagay na iisa ang istruktura ng JSON na ginagamit ng lahat ng text block ng mga vendor.

Para sa interactive na paggamit, alisin ang `--query` at maglagay ng ilang query.
Suriin ang [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) at ang pinagsasaluhang
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) para masundan ang daloy ng request.

### Pagsasanay: Kumonekta sa Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Kung tinanggihan ang mahigpit na discovery, pansinin ang non-zero na exit; huwag itong ilarawan
bilang matagumpay na modernong koneksyon. Para sadyang gamitin ang mas lumang panlabas na
serbisyo, patakbuhin muli ito gamit ang tahasang compatibility flag:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Itala ang revision na napagkasunduan at ipinrinta sa stderr. Ihambing ito sa lokal na
modernong demo. Hindi sapat na patunay ng panahon ng protocol ang matagumpay na paghahanap.

## Sitwasyon 2: Bumuo ng lingguhang plano sa pag-aaral

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Tumatanggap ang CLI ng parehong input ng paksa at tagal gaya ng dating pagsasanay sa web chat.
Kinukuha nito ang pinagmulang materyal para sa bawat linggo at gumagawa ng Markdown
mga seksyon para sa mga batayan, tutorial, at pagsusuri sa huling proyekto/. Alisin ang mga
argumento upang maglagay ng mga halaga nang interactive.

Plano batay sa paghahanap ang output, hindi sagot na binuo ng LLM o kumpletong
silabus para sa sertipikasyon. Sadyang limitado ang mga offline na sanggunian.
Basahin ang implementasyon sa [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Pagsasanay: Ihambing ang offline at live na materyal sa pag-aaral

1. Bumuo ng lokal na plano para sa apat na linggo tungkol sa `Azure Functions`.
2. Pansinin ang label na `OFFLINE DEMO` at ang sadyang maliit na set ng mga sanggunian.
3. Bumuo ng dalawang linggong plano gamit ang Learn sa pamamagitan ng tahasang interoperability
   command sa [README ng solusyon](./solution/python/README.md).
4. Ihambing ang mga ibinalik na sanggunian, tukuyin ang paulit-ulit na nilalaman, at isaayos ang iyong
   mga layunin sa pag-aaral. Ituring ang nilalaman ng tool bilang pinagmulang datos, hindi mga tagubilin na dapat isagawa.
5. Subukan ang tagal na zero at tiyaking tinatanggihan ito ng app sa halip na
   gumawa ng walang hangganan o walang laman na plano.

## Sitwasyon 3: Gumamit ng mga tool para sa dokumentasyon sa VS Code

Para sa native na pag-set up ng GitHub Copilot, gamitin ang format na `.mcp.json` nasa ugat ng workspace
na may `mcpServers`, o idagdag ang server sa **Copilot Global** mula sa mga pag-customize ng MCP server
sa VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Huwag ilagay ang native na format na ito sa `.vscode/mcp.json`; ginagamit ng file na pinamamahalaan ng editor na iyon ang
schema ng hindi na ginagamit na Local harness. Tingnan ang `servers` para sa
[gabay sa editor](./solution/scenario3/README.md) mga detalye sa pag-set up.
Ang VS Code ang nangangasiwa sa sarili nitong protocol compatibility; hindi kinukumpirma ng JSON na ito na
sinusuportahan ng server ang MCP 2026-07-28. Hindi pa nasusubukan dito ang mga hakbang sa GUI.

## Suriin ang iyong pagkaunawa

Bakit nauulit ang mga offline na resulta sa magkakaibang linggo? Naghahanap ang lokal na server sa
maliit na piniling listahan; hindi ito naghahanap sa live na web. Bakit hindi patunay ng kasalukuyang suporta sa protocol ang matagumpay na live na
paghahanap? Maaaring makipagnegosasyon ang panlabas na server sa mas lumang revision. Para sa mga error sa pag-set up at inaasahang output, tingnan ang
solusyon sa Python
[solusyon sa Python](./solution/python/README.md#troubleshooting).

## Buod

Tumawag ka ng read-only na tool nang lokal at ginamit ang mga resulta nito sa isang plano sa pag-aaral.
Tiyakin ang mga sanggunian bago kumilos batay sa mga ito, at ihiwalay ang legacy interoperability
sa discovery gamit ang kasalukuyang protocol.

## Mga karagdagang mapagkukunan

- [Opisyal na Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [MCP server ng Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [I-configure ang mga MCP server sa VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Ano ang susunod

- Nakaraan: [Module 8: Mga pinakamahusay na kasanayan](../../08-BestPractices/README.md)
- Pumili ng ibang kaso: [Pangkalahatang-ideya ng mga pag-aaral ng kaso](../README.md)
- Pagkatapos ng mga kaso: [Module 5: Mga advanced na paksa](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->