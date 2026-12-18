# Paggamit ng mga MCP server sa GitHub Copilot app

Tinutumbok ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nakaraan:** [Pangkalahatang-ideya ng Module 12](../README.md)

**Antas:** Katamtaman. **Tagal:** 45–90 minuto, hindi kasama ang pag-install,
mga pag-download ng dependency, at paglalaan ng mga cloud resource.

Ikonekta ang isang server ng dokumentasyon at isang lokal na calculator sa
[GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Ang app ang **host**: ikokonekta ng MCP client nito sa bawat server at gagawing available sa agent ang mga piniling
tool. Ang isang **tool** ay operasyong iniaalok ng isang server, gaya ng
pagdaragdag ng dalawang numero. Hindi patunay na tumakbo ang isang tool ang prompt lamang; tingnan ang
tawag sa tool at ang resulta nito.

Gumagamit ang mga pagsasanay ng dalawang paraan ng pakikipag-ugnayan, na tinatawag na **transport**. Kumokonekta ang HTTP
sa isang network endpoint, o URL. Sa **stdio**, nagsisimula ang app ng lokal na proseso ng server
at nagpapalitan ng mga mensahe sa pamamagitan ng karaniwang input at output nito.

## Mga layunin sa pagkatuto

- Hanapin at pamahalaan ang mga MCP server sa app.
- Ikonekta ang isang naka-host na server ng dokumentasyon at suriin ang mga resulta ng tool nito.
- Magrehistro ng lokal na stdio server gamit ang executable at mga argumento.
- Ihiwalay ang mga setting ng transport, pagpapatotoo, at pagiging tugma ng protocol.

## Bago ka magsimula

Kailangan mo ang [GitHub Copilot app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
isang naka-sign in na account na pinapayagang gumamit nito, at pahintulot na magdagdag ng mga MCP server.
Kailangan ng pagsasanay sa Microsoft Learn ng internet access. Kailangan naman ng pagsasanay sa calculator
ng lokal na session, clone ng repository na ito, at CPython 3.13.17.
Hindi kailangan ng mga cloud resource at API key.

Para sa lokal na pagsasanay, gumawa ng virtual environment at i-install ang
[mga dependency ng halimbawa ng calculator](../../03-GettingStarted/samples/python/README.md).
Maaaring hindi mamana ng app ang na-activate na environment o gumaganang
directory ng iyong terminal, kaya itala ang mga ganap na path papunta sa Python executable nito at sa
`mcp_calculator_server.py`.

Sinusunod ng mga hakbang ang [mga tagubilin sa pag-customize ng app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Mas lumang layout ang ipinapakita ng mga screenshot. Hindi pa nasusubukan dito ang kasalukuyang interface ng app at ang koneksiyon nito
sa mga server na ito, kaya maaaring magkaiba ang mga label at prompt.
Kung nahaharangan ka ng patakaran ng organisasyon, magtanong sa administrator mo.

## Hakbang 1: Hanapin ang mga kontrol ng MCP

1. Sa sidebar ng app, piliin ang **I-customize**, pagkatapos ay **MCP**.
2. Tingnan ang mga available na server o piliin ang opsyong magdagdag ng custom na server.
3. Para pamahalaan ang naka-install nang server, buksan ang **Naka-install**.

Available din sa app ang mga MCP server na naka-configure sa repository at CLI,
ayon sa mga opisyal na tagubilin. Suriin ang saklaw ng configuration bago
baguhin ito: magkaibang setting ang personal na pag-install at server na tinukoy sa repository.
Huwag kopyahin ang mga setting ng VS Code papunta sa app o ipagpalagay na pare-pareho ang schema ng configuration na ginagamit ng lahat ng client.
Suriin ang pinagmulan ng server, publisher nito, hinihinging access, at utos ng paglunsad bago ito i-install. Nagpapatakbo ng code sa makinang naglulunsad dito ang isang lokal na server.

Suriin ang pinagmulan ng server, publisher nito, hinihinging access, at utos ng paglunsad bago ito i-install. Nagpapatakbo ng code sa makinang naglulunsad dito ang isang lokal na server.
Paganahin lang ang mga tool na kailangan para sa pagsasanay at suriin ang mga pahintulot ng tool bago payagan ang pagpapatakbo.
Huwag ipagpalagay na nagbibigay ng walang limitasyong access ang pagdaragdag ng server
o na kailangang i-restart ang bawat bersyon ng app; tingnan ang status nito at anumang tagubilin sa pag-reload.
o na kailangang i-restart ang bawat bersyon ng app; tingnan ang status nito at anumang tagubilin sa pag-reload.
o na kailangang i-restart ang bawat bersyon ng app; tingnan ang status nito at anumang tagubilin sa pag-reload.

## Hakbang 2: Kumonekta sa Microsoft Learn

Ang [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
ay naghahanap sa opisyal na dokumentasyon at kumukuha ng mga artikulo at sample ng code. Ang
inilathalang endpoint nito ay gumagamit ng Streamable HTTP at hindi nangangailangan ng pagpapatotoo.
Maaaring magbalik ng tugon bilang stream ng mga event ang Streamable HTTP. Ang server-sent events
(SSE) ang format na ginagamit para sa ganitong stream; hiwalay na opsyon ang
mas lumang SSE transport.

1. Sa **I-customize** > **MCP**, hanapin ang Microsoft Learn. Kung nakalista ito, piliin
   ito at suriin ang mga prompt sa pag-install. Kung hindi ito nakalista, magdagdag ng custom na
   server gamit ang mga halagang ito:

   | Setting | Halaga |
   | --- | --- |
   | Pangalan | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), hindi ang lumang SSE transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Pagpapatotoo | Wala; huwag magdagdag ng mga kredensyal |

2. Kumpirmahin ang endpoint at kumpletuhin ang pag-install. Sa **Naka-install**, suriin
   ang status ng koneksiyon at anumang naiulat na error.
3. Sa isang chat kung saan available ang server, isumite ang:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Suriin ang pag-invoke sa tool, mga argumento nito, at mga ibinalik na link
   ng dokumentasyon. Hindi patunay na gumana ang koneksiyong ito ang sagot ng modelo kung walang resulta ng tool.
   Kung hindi available ang tool, suriin ang status ng server, mga paghihigpit ng patakaran, at mga error sa halip na ituring na tagumpay ang sagot.
   Kung hindi available ang tool, suriin ang status ng server, mga paghihigpit ng patakaran, at mga error sa halip na ituring na tagumpay ang sagot.

Nagbalik ng mga resulta ang endpoint gamit ang lumang `2025-03-26` revision.
Hindi pa natitiyak ang suporta nito sa `2026-07-28` ; hindi ipinapakita ng matagumpay na paghahanap kung aling revision ang ginamit ng app mo.
; hindi ipinapakita ng matagumpay na paghahanap kung aling revision ang ginamit ng app mo.

Hindi pagsubok ng MCP ang pagbukas ng endpoint sa browser. Binabanggit sa dokumentasyon ng Learn
na maaaring magbalik ng HTTP 405 ang pag-access sa browser. Hindi rin dahilan ang nabigong koneksiyon para huwag paganahin ang pag-verify ng TLS o magdagdag ng mga kredensyal sa pampublikong endpoint na ito.
na maaaring magbalik ng HTTP 405 ang pag-access sa browser. Hindi rin dahilan ang nabigong koneksiyon para huwag paganahin ang pag-verify ng TLS o magdagdag ng mga kredensyal sa pampublikong endpoint na ito.

## Hakbang 3: Ikonekta ang sarili mong stdio server

Gamitin ang [Python calculator](../../03-GettingStarted/samples/python/README.md).
Inilalantad nito ang `add`, `subtract`, `multiply`, at `divide`, at hindi nangangailangan ng API key
o database.

1. Sa terminal, pumunta sa `03-GettingStarted/samples/python` sa clone mo,
   i-activate ang virtual environment na inilalarawan sa README ng halimbawa, at patakbuhin ang:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Gumagana rin ang mga utos na ito sa macOS at Linux pagkatapos i-activate ang environment.
   Asahan ang `1 passed`. Sinisimulan ng pagsubok ang calculator gamit ang `-u` opsyon ng Python
   para sa unbuffered output. Sinusubukan nito ang calculator sa pamamagitan ng stdio, hindi ang koneksiyon nito
   sa app. Lutasin ang anumang pagkabigo sa dependency o pagsubok bago magpatuloy.
2. Sa **I-customize** > **MCP**, magdagdag ng custom na server gamit ang mga sumusunod na setting.
   Nag-iiba ang eksaktong pangalan ng field depende sa bersyon ng app; sa mas lumang screenshot sa ibaba
   tinatawag ang stdio transport na **Lokal**.

   | Setting | Halaga |
   | --- | --- |
   | Pangalan | `Calculator` |
   | Transport | stdio (Lokal), hindi HTTP o lumang SSE |
   | Utos | Ganap na path papunta sa Python executable ng iyong virtual environment |
   | Mga argumento | `-u`, pagkatapos ay ang ganap na path papunta sa `mcp_calculator_server.py`, bilang dalawang argumento |
   | Mga variable ng environment | Walang kailangan para sa halimbawang ito |

   Halimbawa, sa Windows, maaaring ganito ang utos
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   at maaaring ganito ang argumento ng script
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Palitan ang dalawang ito ng mga aktuwal mong path. Kung may mga puwang ang path, panatilihing hiwalay ang
   executable sa mga argumento nito. Ilagay ang `-u` bago ang path ng script,
   at panatilihing iisang argumento ang path ng script ayon sa mga tuntunin ng form sa paglalagay ng argumento.
   Hiwalay na kino-configure nito ang proseso ng server ng app mula sa pagsubok.

   ![Screenshot ng mas lumang form ng custom na server na nagpapakita ng Local transport, command, mga argument, at mga variable ng environment.](../../../../translated_images/tl/config-stdio.7f605ca4d41a23a1.webp)

   Hindi mga halagang gagamitin sa pagsasanay na ito ng calculator ang mga placeholder ng file system sa screenshot.
   Sinisimulan ng host ang proseso ng stdio; huwag magsimula ng hiwalay na HTTP listener o maglagay ng URL.
   Sa labas ng Windows, piliin ang Python executable ng virtual environment mo para sa operating system na iyon.
   Sa labas ng Windows, piliin ang Python executable ng virtual environment mo para sa operating system na iyon.

3. I-save ang configuration at suriin ang status ng server at mga inilalantad nitong tool.
4. Sa isang chat kung saan available ang server, isumite ang:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Kumpirmahing aktuwal na tumakbo ang `add` pag-invoke gamit ang mga argumentong iyon at
   nagbalik ng `8`. Opsyonal, ulitin gamit ang `divide`, gamit ang `a=10` at `b=0`, upang
   suriin ang error ng tool sa halip na bigyang-kahulugan ito bilang wastong resulta.

Sa stdio, dala ng stdout ang mga MCP message. Sa stderr dapat mapunta ang mga diagnostic ng server.
Hindi patunay ng pagkabigo o tagumpay ang prosesong naghihintay ng MCP input sa terminal; gumamit ng MCP client para tingnan ang pagtuklas, paglilista, at pag-invoke.
Hindi patunay ng pagkabigo o tagumpay ang prosesong naghihintay ng MCP input sa terminal; gumamit ng MCP client para tingnan ang pagtuklas, paglilista, at pag-invoke.

Hindi pa nasusubukan dito ang koneksiyon ng app sa calculator at kung paano nito ipinapakita ang mga error.
Hindi pinatutunayan ng hiwalay na pagsubok kung aling revision ang gagamitin ng naka-install mong app.
Hindi pinatutunayan ng hiwalay na pagsubok kung aling revision ang gagamitin ng naka-install mong app.

## Hakbang 4: I-configure ang pagpapatotoo at mga variable ng environment

Para sa HTTP server na nangangailangan ng pagpapatotoo, sundin ang mga tagubilin ng provider nito.
Mas piliin ang sinusuportahang daloy ng pag-sign in sa OAuth ng host kapag nangangailangan ng OAuth ang provider; isa itong protocol para magbigay ng limitadong access sa isang serbisyo.
Mas piliin ang sinusuportahang daloy ng pag-sign in sa OAuth ng host kapag nangangailangan ng OAuth ang provider; isa itong protocol para magbigay ng limitadong access sa isang serbisyo.
Tumutukoy sa client ang OAuth client ID; hindi ito isang access
token at hindi nito kinukumpleto ang awtorisasyon kapag ito lang ang inilagay.

Kung tahasang nangangailangan ang provider ng API-key header, ilagay lang ito sa nilalayong configuration ng server at tiyakin kung paano ito iniimbak ng host.
Kung tahasang nangangailangan ang provider ng API-key header, ilagay lang ito sa nilalayong configuration ng server at tiyakin kung paano ito iniimbak ng host.
Huwag mag-paste ng mga token sa prompt, screenshot, source code, o ibinabahaging configuration.
Gumamit ng HTTPS para sa mga remote endpoint; tiyaking nakatali sa loopback sa makinang nagpapatakbo ng client ang anumang HTTP listener para sa development.
Gumamit ng HTTPS para sa mga remote endpoint; tiyaking nakatali sa loopback sa makinang nagpapatakbo ng client ang anumang HTTP listener para sa development.

![Screenshot ng mas lumang form ng HTTP server na nagpapakita ng URL, mga header, at opsyonal na field para sa OAuth client ID.](../../../../translated_images/tl/config-http.b30537274d2c549a.webp)

Ipinapakita ng mas lumang form na ito ang mga field na partikular sa transport, hindi ang beripikadong suporta
sa daloy ng OAuth ng bawat provider. Hindi pa nasusubukan dito ang pag-iimbak ng kredensyal, pagpaparehistro ng OAuth,
pag-refresh ng token, at mga authenticated na koneksiyon.

Para sa stdio, ibigay ang mga kinakailangang variable ng environment sa child process sa halip na ilagay ang mga lihim sa mga argumento ng utos nito.
Huwag ipagpalagay na namamana ang mga arbitraryong variable mula sa isang interactive na shell. Walang kinakailangang lihim ang calculator.
Huwag ipagpalagay na namamana ang mga arbitraryong variable mula sa isang interactive na shell. Walang kinakailangang lihim ang calculator.
Suriin ang mga pahintulot ng server kahit hindi kailangan ng mga kredensyal.

## Hiwalay na suriin ang pagiging tugma ng protocol

Ang [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
ang batayan, hindi isang pangkalahatang pahayag tungkol sa bawat host at panlabas na serbisyo.

- [Pag-version](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  may metadata ng protocol ang bawat makabagong request; walang `initialize`
  handshake. Ipinapatupad ng mga server ang `server/discover`, na maaaring gamitin ng mga client upang
  malaman ang mga sinusuportahang bersyon at kakayahan.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  gumagamit ang mga request ng POST, mga header ng bersyon at paraan, at katugmang metadata ng request.
  `tools/call` nangangailangan din ng `Mcp-Name`. Inalis ang mga protocol session at ang lumang GET SSE
  stream. Maaari pa ring SSE stream ang tugon sa isang request.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  nakikipag-ugnayan ang isang lokal na child process sa pamamagitan ng stdin at stdout. Hindi awtomatikong
  pinipili ng pagpili sa stdio ang makabagong protocol.

Ang lumang **SSE** opsyon sa transport ay hindi katulad ng SSE na tugon sa isang
request na Streamable HTTP. Gamitin lang ito kapag sadyang kumokonekta sa isang lumang
serbisyo gamit ang katugmang client. Itala bilang luma ang anumang lumang koneksiyon,
hindi bilang patunay ng pagiging tugma sa makabagong protocol.

Sinusuri ng hiwalay na pagsubok ng calculator ang makabagong pagtuklas at mga tawag; hindi nito
pinatutunayan kung aling revision ang pinili ng app. Para sa sarili mong koneksiyon, itala ang build ng host,
bersyon ng server, transport, naobserbahang revision ng protocol, mga argumento ng tool,
at resulta o error. Hindi katibayan sa wire ang mga bersyon ng SDK at berdeng indicator ng koneksiyon.
at resulta o error. Hindi katibayan sa wire ang mga bersyon ng SDK at berdeng indicator ng koneksiyon.

## Pag-troubleshoot

| Sintomas | Ano ang susuriin |
| --- | --- |
| Hindi nakalista ang Microsoft Learn | Idagdag ito bilang custom na HTTP server gamit ang URL sa itaas; suriin ang patakaran ng organisasyon at access sa network. |
| Hindi magsimula ang calculator | Suriin ang mga ganap na path ng Python at script, ang piniling stdio transport, at kung naka-install ang mga dependency sa Python environment na iyon. Patakbuhin muli ang utos na pytest. |
| Nagti-time out ang pagsubok sa calculator sa `server/discover` | Suriin ang mga bersyon ng Python at SDK mo at ulitin ang pagsubok. Sinisimulan ng pagsubok ang server gamit ang `-u`; kung pumalya pa rin ito, itala ang error sa halip na ipagpalagay na gumagana ang koneksiyon. |
| Nagti-time out ang koneksiyon ng app sa calculator | Tiyaking `-u` nauuna sa path ng script sa mga argumento ng server ng app. Kung pumalya pa rin ang koneksiyon, suriin ang status at error ng server. |
| Hindi available ang tool sa chat | Suriin ang status ng server at mga naka-enable na tool sa **Naka-install**, pagkatapos ay suriin ang anumang prompt o error tungkol sa pahintulot. Tiyaking ginagamit ng chat ang environment kung saan available ang server. |
| Walang tawag sa tool ang tugon | Tahasang hilingin ang pinangalanang tool at suriin ang pag-invoke. Huwag ituring na matagumpay na koneksiyon ang sagot na walang tulong ng tool. |
| Nagbabalik ng error ang paghahati sa sero | Inaasahan ito: tinatanggihan ng halimbawa ang serong panghati. Subukan ang panghating hindi sero para sa matagumpay na resulta. |

Huwag huwag paganahin ang pag-verify ng TLS o magbahagi ng mga kredensyal para lamang malutas ang error.

## Buod

Natutuhan mo kung paano mag-configure ng naka-host na HTTP server at lokal na stdio server,
at kung paano ihiwalay ang aktuwal na pag-invoke ng tool sa hindi beripikadong sagot.
Ituring na magkakahiwalay na pagsusuri ang pagpapatotoo, mga pahintulot ng tool, at pagiging tugma ng protocol
kapag ikinokonekta ang sarili mong mga serbisyo.

Bilang panghuling pagsusuri, ipaliwanag kung bakit hindi pinatutunayan ng matagumpay na `add` resulta na ginamit ng app ang
ang `2026-07-28`: maaaring magbigay ng gayunding resulta ang isang katugmang lumang koneksiyon.
Kapag tapos ka na, huwag paganahin o alisin ang calculator server sa **I-customize** >
**Naka-install** kung hindi mo na ito kailangan.

Bumalik sa [pangkalahatang-ideya ng module](../README.md#finish-the-journey) upang pumili ng
susunod na proyekto o ibahagi ang natutuhan mo.

## Mga karagdagang mapagkukunan

- [I-customize ang GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Sanggunian sa configuration ng repository ng app](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Gumagamit ng `.github/github-app.yml` para sa mga setting ng repository ng app; huwag ipagpalagay na ito ay
  schema ng configuration ng MCP server.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Mga channel ng komunikasyon ng komunidad ng MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->