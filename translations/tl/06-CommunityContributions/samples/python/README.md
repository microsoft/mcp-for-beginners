# Halimbawa ng kontribusyon sa lokal na CSV

Tinutukan ng araling ito ang [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Panggitna. **Tinatayang oras:** 45–90 minuto, hindi kasama ang pag-setup at
mga pag-download ng dependency.

Ginagamit ng server na ito, na ginawa para sa kurikulum, ang opisyal na Python SDK upang ipakita ang
isang kapaki-pakinabang na kontribusyon na hindi nangangailangan ng database, modelo, API key, o serbisyo sa network.
Gumagamit ito ng `mcp==2.3.0` at CPython `3.13.17`. Ang minimum na bersyon ng Python para sa SDK
ay 3.10; hindi pa lubusang nasusubukan ang ibang runtime para sa halimbawang ito.

## Mga gagawin mo

Magpapatakbo ka ng kliyenteng nagsisimula ng lokal na server, tumutuklas sa tool nito, at humihiling dito na
ibuod, salain, at i-convert ang CSV (mga value na pinaghihiwalay ng kuwit) na teksto. Pagkatapos, babaguhin mo ang filter ng
kliyente at huhulaan ang resulta. Kakailanganin mo ang mga batayang kaalaman sa Python, JSON,
terminal, at pagtawag sa MCP tool mula sa
[aralin ng komunidad](../../README.md).

Kakailanganin mo ng lokal na kopya ng repositoryong ito, CPython `3.13.17`, isang terminal,
at koneksyon sa network para ma-install ang mga naka-pin na package. Hindi
kailangan ng account o API key. Gumamit ng sintetikong data: huwag maglagay ng personal o kumpidensyal na CSV data sa
halimbawang code, mga pampublikong isyu, o log.

## Mag-setup at magpatakbo

Mula sa ugat ng repositoryo, pumunta sa direktoryo ng halimbawa at gumawa ng nakahiwalay na
Python environment. Kailangan ng koneksyon sa network para sa pag-install ng package; hindi ito kailangan sa pagpapatakbo ng
halimbawa.

Sa Windows PowerShell, gamit ang napiling CPython sa `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Sa macOS o Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Suriin ang inilalabas na bersyon bago magpatuloy. Tumakbo na ang mga pagsusuri at kliyente sa
Linux gamit ang CPython `3.13.17`. Ang eksaktong mga hakbang para gumawa ng bagong virtual environment at
CPython `3.13.17` sa macOS at Windows ay **HINDI NASUBUKAN** dahil hindi pa
pinapatakbo ang mga ito. Sa Windows gamit ang CPython `3.13.14`, paminsan-minsang nagkaroon ng mga timeout sa pagtuklas at pagsasara; hindi ito nangangahulugang
may pagkakamali sa pag-setup.
Para sa paggamit lang ng runtime, i-install ang `requirements.txt` sa halip; kailangan ng utos para sa mga pagsusuri ang
ang `requirements-test.txt`.

Inilulunsad ng kliyente ang `csv_server.py` gamit ang kaparehong interpreter, nagpapadala ng aktuwal na
`server/discover`, sinusuri at ginagamit ang resulta nito, inililista ang tool, at tinatawag ang lahat ng
tatlong operasyon. Naka-pin ito sa makabagong rebisyon; hindi ito bumabalik sa
lumang initialization handshake. Ipinapasa ang mga pagkabigo sa halip na ipakita
na matagumpay ang mga resulta. Sa stdout lang nagsusulat ng mga mensahe ng protocol ang server;
sa stderr naman ang mga diagnostic ng SDK.

Kasama sa output na JSON ang `protocol: "2026-07-28"`, isang tool na pinangalanang
`csv_processor`, buod na may `rowCount: 2`, filter na nagbabalik kay Grace sa
New York, at dalawang na-convert na rekord. `supported_versions` ang aktuwal na
listahang inaanunsyo ng server, hindi isang nakapirming inaasahang iisa lang ang
rebisyong sinusuportahan nito.

## Sumubok ng ibang filter

1. Buksan ang `client.py` sa isang text editor. Hanapin ang `filter_value="York"` at palitan ang
   `York` ng `London`. I-save ang file.
2. Mula sa direktoryo ng halimbawa, patakbuhin muli ang kliyente gamit ang kaparehong interpreter:
   `.\.venv\Scripts\python.exe client.py` sa PowerShell, o
   `.venv/bin/python client.py` sa macOS/Linux.
3. Sa `results.filter`, asahan na ang `filteredRowCount` ay magiging `1` at ang `data` ay magiging
   maglalaman ng Ada sa London sa halip na Grace sa New York. Pareho pa ring rekord ang laman ng buod at
   conversion.
4. Palitan muli ang `London` ng `York` at i-save. Patakbuhin muli ang kliyente at mga pagsusuri upang
   maibalik at mapatunayan ang orihinal na halimbawa.

Bakit tumugma ang filter sa London? Sinusuri nito kung lumilitaw ang value ng filter
bilang literal na substring na sensitibo sa malaki at maliit na titik sa field na `city` .

## Pag-troubleshoot

- **Iba ang bersyon ng Python o hindi makita ang utos:** i-install ang CPython
  `3.13.17` at tiyaking nasa path ng terminal mo ang interpreter na may bersyon.
  Muling gawin ang virtual environment gamit ang interpreter na iyon.
- **Nabigo ang pag-install ng package:** suriin ang koneksyon sa network at patakbuhin muli ang utos na pang-install
  mula sa direktoryong ito. Ini-install din ng mga requirement ng pagsusuri ang SDK.
- **`No module named mcp` o `pytest`:** gamitin ang Python ng virtual environment
  na ipinakita sa itaas at i-install ang `requirements-test.txt` sa environment na iyon.
- **`server/discover` nag-time out:** kumpirmahing gumagamit ang virtual environment ng
  nakadokumentong bersyon ng Python at mga dependency, saka subukang muli. Naghihintay ang kliyente
  nang sampung segundo para sa tugon; maaaring lumampas dito ang mabagal na pagsisimula ng server.
- **Error tungkol sa mga header ng CSV o lapad ng row:** magbigay ng natatangi at hindi blangkong mga header
  at magkapareho ang bilang ng mga field sa bawat row. Tingnan ang mga limitasyon sa ibaba.
- **Bumagsak ang kliyente o mga pagsusuri pagkatapos ng eksperimento sa filter:** ibalik ang `York` sa
  `client.py`; inaasahan ng pagsusuri ng dokumentadong kliyente ang orihinal na halimbawa.

## Kontrata ng tool

Nangangailangan ang lahat ng tawag ng `csv_data` (tekstong CSV) at `operation`.

| Operasyon | Mga karagdagang argumento | Resultang may istruktura |
| --- | --- | --- |
| `summary` | Wala | Mga column, bilang, unang limang sample na row |
| `filter` | `filter_column`, `filter_value` | Mga bilang at katugmang rekord |
| `convert` | Wala | `columns`, `rowCount`, lahat ng row sa `data` |

Ang mga field ng buod ay `columns`, `columnCount`, `rowCount`, at `sampleRows`.
Ang mga field ng filter ay `originalRowCount`, `filteredRowCount`, at `data`.

Ang pag-filter ay gumagamit ng pagtutugmang **literal na substring** na sensitibo sa malaki at maliit na titik, hindi ng regular na
expression. Tumutugma ang blangkong value ng filter sa bawat row. Nagdudulot ng error ang mga argumento ng filter sa
ibang operasyon. Pinananatili ng conversion ang mga value bilang string,
kabilang ang mga identifier gaya ng `"001"`. Wasto ang CSV na header lang ang laman at nagbabalik ito ng
walang data row.

Tumatanggap ang server ng hanggang 16,384 UTF-8 byte, 100 data row, at 32 column.
Dapat hindi blangko at natatangi ang mga header, at dapat tumugma ang bawat rekord sa lapad ng header.
Sinusuportahan ang mga naka-quote na kuwit at bagong linya. Tinatanggihan ang mga blangkong rekord na walang field dahil hindi tugma ang lapad.
Nagbubunga ng nakikitang resulta ng error sa tool ang nawawalang input, mga hindi sinusuportahang operasyon,
sirang CSV, at paglampas sa mga limitasyon.

Hindi tumatanggap ang server ng mga URL, nagbubukas ng mga file, nagsusuri ng mga formula, o naghihinuha ng
mga numerikong uri ng data. Nagbabalik ang conversion ng mga rekord na tugma sa JSON; hindi ito
nag-e-export ng spreadsheet. Mga limitasyon ito sa antas ng application, hindi mga limitasyon sa laki ng mensahe o rate sa antas ng transportasyon.
Dapat pa ring magtakda ang host ng hangganan sa mga papasok na mensahe,
concurrency, at kabuuang resource ng proseso. Hindi ipinapakita ng lokal na pagsasanay na ito ang
pag-deploy ng remote HTTP, pagpapatotoo, paglalathala sa registry,
o integrasyon sa UI ng host.

## Mga pagsusuri

`python -m pytest -q` sinusubok nito ang naka-install na opisyal na SDK gamit ang totoong subprocess
stdio, hindi kunwaring transportasyon. Sinasaklaw nito ang pagtuklas, ang binuong input
schema, lahat ng tatlong operasyon, literal na pag-filter, mga naka-quote na field, napapanatiling
mga string value, mga walang laman na resulta, sirang input, eksaktong mga limitasyon at paglabag sa limitasyon,
at ang dokumentadong kliyente. Tinitiyak ng raw-wire na pagsusuri ang makabagong
metadata, kumpletong mga sobre ng resulta, at pagtanggi sa hindi sinusuportahang bersyon
nang hindi nagpapadala ng `initialize`.

Walang hakbang na pag-compile/o pagbuo para sa mga Python source file na ito. Ang pag-install,
mga import, pagsusuri, at end-to-end na pagpapatakbo ng kliyente ang mahahalagang maipapatakbong
pagsusuri; hindi ito pagbuo ng naka-package na distribusyon.

## Mga sanggunian

Code ng kurikulum ang gawi ng CSV, hindi ito bahagi ng built-in na standard library ng MCP.
Para tuklasin ang mga SDK API na ginamit dito, tingnan ang:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, mga schema na hango sa uri, at opisyal na pangalan ng package.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  pagpaparehistro ng tool at paghahatid sa pamamagitan ng stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` para sa mga nakikitang pagkabigo sa application.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  naka-pin na mode ng kliyente at pagtuklas na may mga uri/ng listahan/at resulta ng tawag.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` at `adopt`.

Sanggunian ng protocol:
[Pag-bersyon at pagiging tugma ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Mahahalagang punto

Tinutuklas ng kliyente ang isang lokal na tool at tinatawag ito gamit ang tekstong CSV. Ibinabalik ng server
ang mga resultang may istruktura, pinananatili ang mga string, at tinatanggihan ang di-wastong input.

## Ano ang susunod

Bumalik sa [aralin ng komunidad](../../README.md), o magpatuloy sa
[Mga aral mula sa maagang paggamit](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->