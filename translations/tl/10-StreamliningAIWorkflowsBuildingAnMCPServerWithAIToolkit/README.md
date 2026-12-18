# Bumuo ng mga MCP workflow gamit ang Microsoft Foundry Toolkit

Nakaraang aralin sa serye: [Module 07: Mga aral mula sa maagang paggamit](../07-LessonsfromEarlyAdoption/README.md).
Ilapat ang mga konsepto nito sa MCP sa isang browser agent, isang weather server, at isang
awtorisadong Git/workflow sa editor.
Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Isa itong **panggitnang antas na** karugtong ng landas para sa mga baguhan. Tapusin muna ang
mga naunang aralin tungkol sa mga MCP client, server, at tool. Tumatagal ang bawat lab nang
**45–90 minuto**, hindi kasama ang pagse-set up ng software, mga download, at anumang
paglalaan ng cloud resource. Sunod-sunod ang mga lab; opsyonal na sanggunian ang pahina ng Inspector para sa Labs 2–4.
opsyonal na sanggunian ito para sa Labs 2–4.

Ang isang **agent** ay isang application na gumagamit ng modelo at mga tool upang magsagawa ng isang
gawain. Ang **host** ang nagpapatakbo sa agent, ikinokonekta naman ito ng isang MCP **client** sa isang
**server**, at inilalantad ng server ang mga kakayahan gaya ng mga tool. Nagsasagawa ng operasyon ang isang tool; nagbibigay ng datos ang isang resource; nagbibigay naman ang isang prompt ng muling magagamit na template ng mensahe.
Nagsasagawa ng operasyon ang isang tool; nagbibigay ng datos ang isang resource; nagbibigay naman ang isang prompt ng muling magagamit na template ng mensahe.
Ang isang **deployment** ay ang pinangalanang instance ng modelo mula sa iyong provider.
Halimbawa, ang Python agent sa browser lab ang host, `mcp.Client` ang
client, at ang browser adapter ang server.
**stdio** ang nagkokonekta sa isang lokal na client at server sa pamamagitan ng standard input at output.
Sa halip, gumagamit ng mga HTTP request ang Streamable HTTP; `127.0.0.1` ang kasalukuyang
loopback address ng computer, hindi isang pampublikong network address.

## Landas ng pag-aaral

| Lab | Mga matututuhan mo | Maipapatakbong halimbawa |
| --- | --- | --- |
| [1: Suriin ang mga modelo at agent](lab1/README.md) | Paghambingin ang mga deployment, magdisenyo ng mga prompt, at tukuyin ang host/client/hangganan ng server | Walang MCP server sa pagsasanay na ito na UI lang ang ginagamit |
| [2: Ikonekta ang isang browser agent](lab2/README.md) | Tuklasin ang mga tool, i-automate ang Chromium, at isalin ang mga tawag sa tool para sa isang model provider | [Browser adapter at agent](lab2/code/README.md) |
| [3: Bumuo ng weather server](lab3/README.md) | Mag-publish ng mga naka-type na tool, resource, at prompt; mag-debug ng stdio at HTTP | [Halimbawa ng weather](lab3/code/weather_mcp/README.md) |
| [4: I-automate ang isang workflow sa pag-develop](lab4/README.md) | Pahintulutan ang pag-clone mula sa GitHub at pagbukas ng editor; magsubok nang walang panlabas na pagsusulat | [Halimbawa ng Git/editor](lab4/code/github_mcp_server/README.md) |

Nauna pa sa paglipat na ito ang orihinal na [video ng workshop](https://youtu.be/r34Csn3rkeQ) at mga screenshot
Gamitin ang code at mga command na nasa repository sa halip na
muling buuin ang mga lumang template file ng Toolkit.

## Mga bersyon at kinakailangan

Ang reproducible na baseline ay CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, at opsyonal na Inspector **2.18.0** gamit ang Node.js **26.14.0 LTS**.
Mga nasubukang available na bersyon ang mga naka-pin na bersyon ng model provider at browser library,
hindi mga pahayag na ang mga ito ang pinakabagong inilathalang package.

I-install muna ang Python at Git. Para sa mga visual na pagsasanay, i-install ang VS Code,
ang mga extension na Python at Python Debugger, at
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
Opsyonal ang GitHub Copilot. Hindi kailangan ng Azure resource o credential para sa
mga default na browser at/weather flow o mga automated na pagsubok.

**Microsoft Foundry** ang kasalukuyang pangalan ng produkto. Nakadepende sa bersyon ng extension at account ang mga label sa UI ng Toolkit at
kung aling mga provider ang available. Nakatalaga ang pangalan ng model
deployment sa iyong resource; huwag itong palitan ng pangalan ng modelo mula sa
lumang screenshot. Ginagamit ng opsyonal na agent ang
[Azure OpenAI sa v1 API ng Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
sa `/openai/v1/`, hindi ang hindi na ginagamit na endpoint ng GitHub Models o isang lumang preview API.

## I-install at subukan ang buong module

Patakbuhin ang mga PowerShell command na ito mula sa direktoryong ito. Nakaiiwas sa limitasyon ng Windows sa maximum na haba ng path ang maikling path ng virtual environment
na lumalampas sa lumang maximum na limitasyon sa haba ng path ng Windows sa `pywin32` dependency.
Gumamit ng bagong environment sa halip na muling gamitin ang interpreter ng ibang proyekto.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Asahan ang hindi serong bilang ng mga test at walang pagkabigo. Sa default na pagtakbo ng agent, inilulunsad ang
Chromium, binubuksan ang kasamang pahina, at inililimbag ang `resultType: "complete"` na may
`structuredContent.title` na katumbas ng `MCP browser lesson`. Hindi ito tumatawag sa modelo.
Sa macOS/at Linux, gamitin ang `python3`, isang maikling path gaya ng `/tmp/mcp10-env`, at ang
environment na iyon `bin/python`; maaaring kailanganin ang mga kinakailangan ng system ng Playwright sa Linux
`python -m playwright install --with-deps chromium`.

Nakatala sa mga naka-commit na lock file ang eksaktong mga bersyon ng dependency at hash. Bilang
alternatibo sa pip, i-install ang uv **0.13.10** at patakbuhin ang:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Mga araling pinapatakbo mula sa source ang mga ito, hindi mga naka-install na Python distribution. Kung hindi available ang isang
package host, gumamit ng aprubadong mirror o lutasin ang problema sa TLS;
huwag i-disable ang pag-verify ng certificate. Tingnan ang
[pagse-set up ng Inspector](inspector/README.md) para sa opsyonal nitong paraan ng pagbuo mula sa source.

### Pagbabago ng mga dependency

Panatilihing `pyproject.toml`, `uv.lock`, at `requirements.lock` magkakasabay. Pagkatapos ng
sadyang pagbabago sa dependency, gamitin ang nakadokumentong bersyon ng uv upang buuing muli
ang dalawang lock file mula sa direktoryong ito:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

I-update kung kinakailangan ang baseline ng bersyon sa itaas. Sinusuri ng Sample validation workflow
kung tugma ang manifest sa `uv.lock` at kung tumutugma ang mga requirement na may beripikasyon ng hash sa isang naka-freeze na export. Pagkatapos, sinusubukan nito ang dalawang nakadokumentong paraan ng pag-install
sa magkakahiwalay na malilinis na environment, kabilang ang mga pagsubok sa lokal na HTTP client
at server/at ang default na daloy ng browser agent para sa lokal na pahina. Hindi bineberipika ng mga pagsusuring ito ang
opsyonal na live-model access, pag-sign in sa Azure, o mga panlabas na pagsusulat sa GitHub.
opsyonal na live-model access, pag-sign in sa Azure, o mga panlabas na pagsusulat sa GitHub.

## Unawain ang koneksyon

Sa mga halimbawang ito, natutukoy ng client sa pamamagitan ng discovery ang pagkakakilanlan ng server,
mga sinusuportahang bersyon, at mga kakayahan nito. Ginagamit ng client ang
`Client(..., mode="2026-07-28")` na sinusundan ng
`client.session.send_discover("2026-07-28")`, bineberipika ang naka-type na tugon,
at ginagamit ito. Nilalampasan nito ang synthetic discovery cache na nilalagyan ng datos sa explicit-version mode.
Sinusuri nito ang ipinahayag na bersyon at hindi kailanman
lumilipat pabalik sa `initialize`. Pinangangasiwaan ng SDK 2.3.0 ang bersyon para sa bawat request, kakayahan ng client,
at metadata ng pagkakakilanlan, mga HTTP `Mcp-Method`/`Mcp-Name` header, pagkakakilanlan ng server,
mga cache hint, at `resultType`. Sarili at kumpleto ang bawat HTTP request; hindi ginagamit ng mga
halimbawa ang `Mcp-Session-Id`, resumable na SSE, o implicit na estado ng koneksyon.

Sinusubok ng mga test ang mga SDK route para sa mga tool, resource, at prompt. Gumagamit ang mga ito ng
synthetic na panahon, pansamantalang lokal na Git repository, nakuhang tawag sa editor,
at mga ginayang tugon ng provider. Hindi sila gumagawa ng mga GitHub repository, nagbubukas ng editor, nagde-deploy sa Azure, o nagkakaroon ng gastos sa modelo.
at mga ginayang tugon ng provider. Hindi sila gumagawa ng mga GitHub repository, nagbubukas ng editor, nagde-deploy sa Azure, o nagkakaroon ng gastos sa modelo.

## Ligtas na kumonekta at mag-deploy

Mas piliin ang stdio para sa mga desktop tool. Nagbi-bind lang ang HTTP sa `127.0.0.1`; naka-enable ang allowlist ng Host/at Origin
Nangangalang ulap na agent ay hindi makaaabot sa iyong lokal na loopback
address. Walang authentication ang mga HTTP server ng lab at hindi serbisyong pang-produksyon ang mga ito. Huwag ilantad ang mga ito sa pamamagitan ng mga pampublikong tunnel o baguhin ang bind address
bilang mabilisang solusyon.
bilang `0.0.0.0` bilang mabilisang solusyon.

Para sa produksyon, magpatupad ng TLS, MCP authorization na may mga token na nakatali sa audience,
mga pahintulot sa tool kada user, tahasang allowlist ng origin, mga quota, timeout,
at mga nakahiwalay na worker. Huwag ipasa ang mga credential ng provider sa mga MCP server o
ituring na awtoridad ang tekstong/mula sa pahina ng server para magsagawa ng mga pagbabago. Suriin ang
[mga pinakamahusay na kagawian sa seguridad ng MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
bago mag-deploy.

## Pag-troubleshoot

- Kung `python --version` ay hindi 3.13.17, i-install ang bersyong iyon at buuing muli ang
  environment bago i-install ang lock file.
- Kung hindi naka-install ang Chromium, patakbuhin muli ang command na `playwright install chromium` iyon
  gamit ang parehong `$python` interpreter na ginamit sa pagpapatakbo ng agent.
- Kung ginagamit na ang port 3001, ihinto ang ibang server bago simulan ang susunod, o itakda ang
  kasunod nito `PORT` at i-update ang URL ng client.
- Kung `server/discover` nag-time out, tingnan ang bersyon ng Python, environment, at
  mga error ng server. Hindi matagumpay ang pagtakbo hangga't hindi natatapos ang discovery.
- Hindi pinatutunayan ng test na gumagamit ng fixture na gumagana ang isang live provider, pag-clone mula sa GitHub,
  o desktop host. Sundin nang hiwalay ang mga opsyonal na hakbang para sa live na paggamit sa bawat lab.

## Mga susunod na hakbang

Magsimula sa [Lab 1](lab1/README.md). Pagkatapos ng Lab 4, magpatuloy sa
[Module 11: Mga praktikal na lab sa MCP server](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->