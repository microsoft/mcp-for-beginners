# Gumawa ng web search MCP server

Ang araling ito ay para sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumamit ng Python **3.13.17** at `mcp` **2.3.0**. Hanapin ang `httpx`, `pydantic`,
at `python-dotenv` mga bersyon sa module [naka-pin na requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang setup, mga download,
at paglalaan ng mga cloud resource. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md).
Nangangailangan din ang live exercise ng SerpAPI account at key; gamitin ang mga naka-mock na
test sa ibaba kung wala ka nito.
Tinutukoy ng MIME type ang format ng content kapag kukuha ng page ang isang tool sa hinaharap.

## Mga layunin sa pagkatuto

- Isama ang external API nang hindi inilalantad ang credential nito sa modelo.
- Maglantad ng mga tool para sa web, balita, produkto, at ebidensiya ng sagot.
- Magbalik ng mga structured na resulta kasama ang mga source URL at available na timestamp.
- Ipakita ang mga pagkabigo ng provider bilang mga error ng tool, kabilang ang mga limitasyon sa rate.
- Magpatakbo ng mga automated at interactive na client ng opisyal na SDK.

## Arkitektura

Ang [client](../../../../05-AdvancedTopics/web-search-mcp/client.py) ay naglulunsad ng [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) gamit ang stdio.
`Client(..., mode="2026-07-28")` ay gumagamit ng modernong discovery at metadata kada request,
hindi ng initialization handshake. `SearchProvider` ay nagpapanatili ng pinagsama-samang
HTTP connection at nagbabasa ng data ng SerpAPI mula sa iisang nakapirming HTTPS endpoint.

| Tool | Input | Ebidensiya |
| --- | --- | --- |
| `general_search` | `query`, opsyonal `num_results` | Mga organic na resulta |
| `news_search` | `query`, opsyonal `num_results` | Balita at mga petsa |
| `product_search` | `query`, opsyonal `num_results` | Mga presyo at rating |
| `qna` | `question` | Ebidensiya ng sagot o mga snippet mula sa organic na resulta |

Tumatanggap ang mga tool ng hanggang 500 character ng query at 1–10 resulta. Walang laman o puro whitespace
ang mga query ay mabibigo. Iba ang matagumpay na paghahanap na walang resulta sa error ng provider.
Hindi katibayan ang mga resulta: patunayan ang mga pahayag mula sa ibang source at panatilihin ang mga citation kapag ipinapasa
ang mga ito sa isang modelo.

## Pagse-set up at pagpapatakbo

Mula sa `05-AdvancedTopics`, gumawa ng virtual environment at mag-install ng mga dependency:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Kumuha ng SerpAPI key mula sa sarili mong account. Gumawa ng hindi sinusubaybayang
`05-AdvancedTopics/web-search-mcp/.env` file na may entry na ito, at palitan ang
placeholder ng iyong key:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Nilo-load ng server ang file na ito sa pagsisimula nito. Huwag i-commit ang file o ilagay ang key
sa notebook, o ipasa ito bilang argumento ng tool. Maaaring kumonsumo ng quota ng provider o magkaroon ng singil ang mga live request.
Sinisimulan ng client ang sarili nitong subprocess; huwag magsimula ng pangalawang terminal ng server.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Para mag-configure ng ibang MCP host, gamitin ang Python executable ng iyong environment at
ang ganap na path papunta sa
bilang stdio command. Tahasang mabibigo ang pagsisimula kung walang credential. `server.py` Hindi nangangailangan ng key ang server para lamang ma-import
ang factory nito para sa mga test.
Ipinapakita ng automated client ang napiling protocol, mga pangalan ng tool, at

isang structured na resulta para sa bawat paghahanap. Sa interactive mode, maglagay ng nakalistang pangalan ng tool
at saka query; magsumite ng blangkong pangalan ng tool para lumabas. Kung iniulat ng pagsisimula na
walang key, ilagay ang
sa hindi sinusubaybayang `SERPAPI_KEY` file bago ilunsad ang client;
`05-AdvancedTopics/web-search-mcp/.env` hindi ipinapasa ng kasalukuyang client ang variable na iyon mula sa terminal.
Nag-iiba-iba ang mga resulta ng provider, at iniuulat ang pagkabigo ng provider sa halip na
palitan ito ng mga halimbawang resulta.
Mga kasalukuyang feature ng protocol

## Bukod sa apat na tool, inilalathala ng server ang

resource `search://readme` at
prompt. Nagbibigay ang SDK ng mga schema, `research_plan` , at `resultType`mga cache hint. Inilalarawan ng mga URI ng resource ang content; hindi nagbibigay ng pahintulot sa access ang mga ito.
Ang mga tugon sa listahan ng discovery
ay nananatiling pare-pareho para sa isang proseso./Hindi ginagamit ng server ang mga deprecated na Roots, Sampling, o Logging. Napupunta sa stderr ang mga karaniwang log ng

Python, kaya nakalaan ang stdout para sa mga MCP frame. Hindi ito nagpapadala ng
o nagtatatag ng MCP session.
`logging/setLevel` Paghawak ng error at seguridad

## Ang mga timeout ng provider, HTTP failure, malformed na JSON, at mga error sa antas ng provider ay nagdudulot ng

. Sinusuri ng client ang
at hindi matagumpay na lumalabas kapag may `ToolError`pagkabigo ng tool sa halip na mag-print ng error bilang matagumpay na sagot. Nakikita ang tugong 429; `is_error` sadyang hindi inuulit ng halimbawang ito ang mga bayad na request.
Magdagdag lamang ng bounded na backoff na isinasaalang-alang ang provider matapos magpasya kung paano naaangkop ang mga quota at
idempotency.
Inaatasan ng SerpAPI ang paggamit ng key sa papalabas nitong query string. Kaya hindi kailanman nilolog ng application
ang buong URL, raw na HTTP exception, o katawan ng error ng provider.

I-configure ang mga access log ng imprastraktura gamit ang parehong panuntunan sa redaction. Tanging
ligtas na impormasyon ng status ang ipinapadala sa caller.
Mga ibinalik na snippet, pamagat, at URL ay hindi pinagkakatiwalaang data. Huwag sundin ang mga naka-embed na
tagubilin, mag-download ng basta-bastang URL, o magpatupad ng text mula sa resulta ng paghahanap.

Protektahan ang anumang tool sa pagkuha sa hinaharap laban sa mga redirect, pribadong address,
mga metadata endpoint, at DNS rebinding.
Subukan nang walang SerpAPI
Gumagamit ang mga test ng opisyal na SDK laban sa totoong instance ng server at isang naka-mock na

## transport ng HTTP provider. Sinusubok nila ang lahat ng apat na tool, isang resource, isang prompt,

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

validation, mga pagkabigo ng provider, at redaction. Walang mock fallback sa production. Hindi sinusubok ng mga naka-mock na test ang mga live SerpAPI request, na
nangangailangan ng credential.
Subukan ito
Magdagdag ng freshness filter na sinusuportahan ng iyong provider at subukan ang mga papalabas nitong parameter
gamit ang mock transport. Ihambing ang dalawang source, panatilihin ang kanilang

## mga URL at petsa, at ipaliwanag ang pagkakaiba ng oras ng paghahanap at oras ng paglalathala

. Huwag maghinuha ng pagiging bago batay sa posisyon ng resulta.
Suriin at ibuod
Pinatutunayan ba ng posisyon ng resulta ng paghahanap na kasalukuyan ang impormasyon nito? Hindi.
Suriin nang hiwalay ang source at petsa ng paglalathala. Panatilihing

## nasa labas ng mga argumento ng tool ang key ng provider, at ituring ang mga ibinalik na snippet bilang hindi pinagkakatiwalaang data.

Ano ang susunod
Nakaraan
seguridad

## Susunod

**streaming nang real-time:** [Nakaraan](../mcp-security/README.md) ·
**Susunod:** [streaming nang real-time](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->