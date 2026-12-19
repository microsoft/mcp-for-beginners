# Patakbuhin ang mga halimbawang sitwasyon

Sinusubukan ng lokal na application na ito ang pagkuha ng mga reperensiya para sa suporta sa customer,
pagkuha ng mga kaso para sa pagsasanay sa pangangalagang pangkalusugan, at aritmetika sa pananalapi gamit ang
opisyal na MCP Python SDK. Inimbento ang lahat ng fixture. Hindi ito tumatawag sa isang modelo,
nagpapadala ng ticket, uma-access sa isang elektronikong rekord ng kalusugan (EHR), gumagawa ng pasiyang pinansyal,
o gumagamit ng panlabas na serbisyo.

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ito ang lokal na pagsasanay para sa [Mga aral mula sa maagang paggamit](../../README.md).
Maglaan ng 10–15 minuto para patakbuhin at suriin ito, bukod pa sa pag-install ng Python at
pag-download ng mga dependency.

Ipinapaliwanag ng pangunahing aralin ang stdio, JSON-RPC, mga schema, at iba pang termino sa MCP.
Sa Python, inirerehistro ng decorator ang isang function sa server, at inilalarawan at bina-validate ng isang Pydantic
model ang nakaayos na datos.

## Mga layunin sa pagkatuto

- Patakbuhin ang client at tukuyin ang mga resulta ng tatlong sintetikong tool nito.
- Ipaliwanag kung bakit hindi awtomatikong nangangailangan ng pagsusuri ng tao ang nakuhang prompt.

## Mga kinakailangan

- Python 3.10 o mas bago; CPython ang batayang bersyon sa halimbawang ito `3.13.17`.
- `mcp==2.3.0`, na naka-pin sa `requirements.txt`.
- `pytest==9.2.0` para sa mga pagsubok, naka-pin sa `requirements-test.txt`.

Magkahiwalay ang mga bersyon ng SDK at protocol.

## Mag-install at magpatakbo

Magbukas ng terminal sa ugat ng repository, pagkatapos ay lumipat sa direktoryo ng sample:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Sa PowerShell sa Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Sa macOS o Linux, lumipat sa `07-LessonsfromEarlyAdoption/samples/python`,
gamitin `python3` para gawin ang kapaligiran, patakbuhin ang `export PYTHONUNBUFFERED=1`, at
palitan ang `.\.venv\Scripts\python.exe` ng `./.venv/bin/python`.
Hindi kailangan ng mga kredensyal. Inilulunsad at isinasara ng client ang isang stdio
subprocess; hindi ito nag-iiwan ng serbisyong nakikinig sa network.

Kapag matagumpay itong tumakbo, maglalabas ang client ng JSON na naglalaman ng mga halagang ito, bukod sa
iba pang field:

| Field | Inaasahang halaga |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Dapat matapos ang test command nang may hindi serong bilang ng mga pumasa at walang
pagkabigo. Tinatawag ng client ang tatlong tool, binabasa ang resource, at kinukuha
ang prompt para sa pagsusuri sa iisang pagtakbo; hindi ito tumatawag ng modelo.

Patakbuhin ang `server.py` nang direkta lamang kapag ikinakabit ang isang stdio MCP client. Naghihintay ito ng
JSON-RPC sa stdin; hindi ito isang interactive na terminal application. Huwag kailanman mag-print ng
mga diagnostic sa stdout dahil nagdadala ng mga mensahe ng protocol ang stream na iyon.

## Pag-troubleshoot

- **Hindi makita ang Python:** Mag-install ng Python at muling buksan ang terminal; gamitin ang
  `python --version` (o `python3 --version` sa macOS/Linux) para tingnan ito.
- **Hindi ma-install ang isang dependency:** Suriin ang access sa network at kung may
  available na package, pagkatapos ay patakbuhin muli ang install command sa direktoryo ng sample. Itinatakda ng mga
  requirements file ang mga direktang dependency pero hindi ang lahat ng transitive package.
- **Hindi makita ang isang module:** Patakbuhin ang mga command para sa pag-install at client gamit ang Python ng
  virtual environment, hindi ang system interpreter.
- **Mukhang naghihintay ang server:** Ihinto ang direktang inilunsad na `server.py` gamit ang
  Ctrl+C at patakbuhin na lang ang `client.py` sa halip. Inaasahan ng server ang mga mensahe ng protocol sa
  stdin, hindi mga command na tina-type.
- **`server/discover` nagkaka-timeout:** Tiyaking nakatakda ang `PYTHONUNBUFFERED=1` sa
  terminal at subukang muli ang client. Hindi tiyak kung makakatulong ito: hindi
  ipinapasa ng SDK ang variable na iyon sa server subprocess, at nagkakaroon ng timeout kahit
  nakatalaga ito. Kung magpapatuloy ang problema, itala ang buong error, bersyon ng Python,
  at mga bersyon ng naka-install na package. Maaaring magkaiba ang mga hindi naka-pin na transitive dependency
  sa iba't ibang installation.
- **Bumagsak ang isang test o naiiba ang output:** Suriin ang mga bersyon ng Python at naka-install na SDK,
  at basahin ang iniulat na error.

## Basahin ang implementasyon

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) nagrerehistro ng mga tool, resource, at prompt gamit ang
`MCPServer` mga decorator. Gumagawa ang mga Pydantic model ng mga schema para sa nakaayos na output ng tool.
Nililimitahan ng mga uri ng `Literal` Python ang mga input para sa suporta at pangangalagang pangkalusugan sa mga partikular na
halaga; nililimitahan ng mga schema ng decimal-string ang mga input sa pananalapi. Nagbabalik ang server ng
tahasang mga error ng tool para sa mga di-wastong input. Inilalarawan ng mga annotation ng tool ang gawi
pero hindi nagbibigay o nagpapatupad ng mga pahintulot.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) ay gumagamit ng sariling `sys.executable` ng kapaligiran para sa
subprocess. Sa SDK na ito, ang naka-pin na client mode lamang ang nagbibigay ng sintetikong discovery,
kaya tahasan nitong ipinapadala ang `server/discover`, bine-validate ang mga ibinalik na bersyon,
at ginagamit ang aktuwal na resulta. Hindi tinatanggap ang naka-cache na discovery bilang ebidensiya.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) sumasaklaw sa dalawang paksa tungkol sa suporta,
sa kaso ng pangangalagang pangkalusugan, sa lahat ng ipinahayag na primitive, sa eksaktong mga hangganan ng lugi at pag-round
off, sa mga di-wastong argumento, sa nawawalang resource `-32602`, sa dokumentadong
client, sa metadata ng raw na modernong resulta, at sa hindi sinusuportahang bersyon `-32022`.

## Pinagmulan at mga limitasyon

Sinusunod ng pagpaparehistro ang opisyal na source sa
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Halimbawa ng tool at resource](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Halimbawa ng prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementasyon ng client](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementasyon ng discovery at adoption](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Mga orihinal na halimbawa para sa pagtuturo ang mga fixture ng domain at aritmetika, hindi kinopya
mula sa mga implementasyon ng customer o klinikal na/pinansyal na modelo. Lokal na stdio lamang ang
sinubukan. Hindi sinubukan ang HTTP, authentication, deployment, pagruruta ng modelo, pagsunod sa mga regulasyon, mga panlabas na
server, at pagpapatakbo sa labas ng Windows. Hindi naka-disable o saklaw ng mga test na ito ang
legacy compatibility ng SDK.

## Buod at mga susunod na hakbang

Bumalik sa [tatlong sitwasyon](../../README.md#three-illustrative-scenarios)
at ihambing ang mga paglalarawan ng mga ito sa output. Kumukuha ang sample ng sintetikong
datos at prompt para sa pagsusuri; hindi nito ipinapatupad ang pag-apruba o tumatawag ng modelo. Pagkatapos,
subukan ang pagsusuri ng kaalaman sa pangunahing aralin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->