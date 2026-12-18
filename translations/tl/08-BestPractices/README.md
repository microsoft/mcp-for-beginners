# Mga pinakamahusay na kasanayan sa pagbuo ng MCP

[![Video ng aralin tungkol sa pinakamahusay na kasanayan sa pagbuo ng MCP](../../../translated_images/tl/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Karagdagan lamang ang video. Gamitin ang may-bersyong gabay at mga executable na halimbawa
sa ibaba para sa kasalukuyang protocol.

## Pangkalahatang-ideya

Bumuo ng maaasahang mga tool ng Model Context Protocol (MCP) sa pamamagitan ng pagsusuri sa tatlong bagay:
ang mga mensahe sa pagitan ng client at server, ang gawi ng iyong application, at ang
mga panlabas na serbisyong tinatawag nito. Hindi sapat na pumasa lang ang isang unit test para patunayang
nakikipag-ugnayan ang client at server o handa na sa produksyon ang deployment.

Tinutukan sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kabilang dito ang isang lokal na Python MCP server at client, pati opsyonal na pagsasanay sa pagiging maaasahan ng SQLite.
Gumagamit ang mga halimbawa ng kathang-isip na data at hindi nangangailangan ng cloud
account o model API key.

**Antas:** Katamtaman. **Oras:** 20–40 minuto, hindi kasama ang pagse-set up at pag-download.

## Bago ka magsimula

Kumpletuhin ang [Praktikal na implementasyon](../04-PracticalImplementation/README.md)
o katumbas na pagsasanay sa unang MCP server at client. Dapat pamilyar ka
sa mga function ng Python, JSON object, command-line tool, at mga terminong MCP
*client*, *server*, at *tool*. Hindi mo kailangang may karanasan sa deployment sa produksyon.

Magsimula sa paghahanap ng dokumento sa ibaba, pagkatapos ay gamitin ang mga test nito para iugnay ang bawat
kasanayan sa isang nakikitang resulta. Pagkatapos ng pagsusuri ng kaalaman, piliin ang
opsyonal na aralin sa pagiging maaasahan o magpatuloy sa mga case study.

## Mga layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Magdisenyo ng mga nakatuong tool na may limitadong input at nakaayos na output.
- Ihiwalay ang mga error sa protocol sa mga pagkabigo sa pagpapatupad ng tool.
- Pagsamahin ang mga tool nang hindi itinatago ang mga pagkabigo o inuulit ang mga write na hindi tiyak ang kinalabasan.
- Mag-test ng gawi ng application, komunikasyon ng client-server, at mga raw na mensahe
  nang magkakahiwalay.
- Magplano ng mga kontrol sa access, pagsubaybay, caching, at mga performance test nang hindi
  napagkakamalang deployment sa produksyon ang isang pagsasanay.

## Mga pangunahing prinsipyo ng MCP

Gumagamit ang MCP ng JSON-RPC 2.0 (tinutukoy ng mga request ang isang method at may ID para maitugma
ang tugon), hindi isang istandardisadong koleksiyon ng mga REST route gaya ng
`GET /tools` o `POST /mcp/execute`. Para sa Streamable HTTP, magpadala ng mga JSON-RPC method
sa MCP POST endpoint ng server. Para sa stdio, makipagpalitan ng mga mensaheng pinaghihiwalay ng bagong linya
sa server process gamit ang mga stream ng standard input at output nito.

Ang SDK (software development kit) ay nagbibigay ng code para magpatupad ng client o
server. Inilalarawan ng schema ang anyo at mga limitasyon ng input o output.
Tinutukoy ng awtorisasyon kung maaaring magsagawa ng aksiyon ang isang natukoy na tumatawag.
Ang isang operasyon ay *idempotent* kapag hindi inuulit ang epekto nito kapag inulit ang operasyon.

### Magsimula sa discovery at pagtawag sa tool

Sinusunod ng lokal na halimbawa sa bandang huli ng araling ito ang mga hakbang na ito:

1. Itinatanong ng client sa server kung anong mga bersiyon ng protocol at kakayahan ang
   iniaalok nito. Tinatawag ang hakbang na ito na *discovery* at ginagamit nito ang `server/discover`.
2. Tinitingnan ng client kung iniaalok ng server ang `2026-07-28` at tinatawag ang
   `search_documents`. Sinusuri rin ng mga test ang mga available na tool.
3. Nagbabalik ng resulta ang server; tinitingnan ng client kung may error sa tool at
   bine-verify ang resulta bago ito gamitin.

Nasa bawat request ang bersiyon ng protocol, pagkakakilanlan ng client, at mga kakayahan ng client
sa isang metadata object na pinangalanang `_meta`. Hindi patunay ng pagkakakilanlan ang metadata na ito: kailangan pa rin ng mga protektadong operasyon ang pagpapatunay ng pagkakakilanlan at awtorisasyon.
Kailangan pa rin ng pagpapatunay ng pagkakakilanlan at awtorisasyon ang mga protektadong operasyon.
Sa rebisyong ito, hindi umaasa ang mga request sa MCP handshake o protocol session.

Para sa Streamable HTTP, ipadala ang mga header na `MCP-Protocol-Version` at `Mcp-Method` .
Ipadala rin ang `Mcp-Name` para sa `tools/call`, `resources/read`, at `prompts/get`.
Dapat tumugma ang bawat halaga ng header sa katumbas na field sa katawan ng request.
Gumagamit ng stdio ang lokal na pagsasanay, kaya hindi nito tine-test ang mga HTTP header na ito.

### Mga feature na dapat suriin kung kailangan mo ang mga ito

Gumagamit ang halimbawa ng maliit na bahagi lamang ng MCP. Kapag nagdagdag ang iyong application ng iba pang
feature, i-test ang mga ito nang magkakahiwalay:

| Kung kailangan ng iyong application ang... | Suriin ang gawi na ito |
| --- | --- |
| Mga resulta o magagamit-muling tugon | `resultType` ay `"complete"` o `"input_required"`, o `"task"` kapag napagkasunduan ang Tasks extension. Tanggihan ang halagang hindi mo nakikilala. May mga cache hint ang discovery, mga listahan, at pagbasa ng resource: `ttlMs` naglalarawan kung gaano katagal maaaring gamitin muli ang tugon, at `cacheScope` naglalarawan kung saan ito maaaring gamitin muli. |
| Mga notification sa pagbabago | Mag-opt in gamit ang `subscriptions/listen`. Hiwalay ang notification sa pagbabago sa mga update sa progreso para sa isang indibidwal na request. |
| Higit sa isang palitan ng mensahe para makumpleto ang isang request | Nagpapatuloy ang isang request na maraming round-trip (MRTR) gamit ang parehong `requestState` at bagong JSON-RPC ID. Bago pagkatiwalaan ang estadong iyon, bini-verify ng server ang integridad nito, tumatawag, nagpasimulang request, at pag-expire. |
| Matagalang gawain | Gamitin ang opsyonal na Tasks extension sa halip na ang eksperimental na Tasks API mula sa `2025-11-25`. Hindi pumipigil sa mga duplicate na write ang isang Task ID. |

Gumamit ng SDK na nagpapatupad sa napiling rebisyon, pagkatapos ay i-test ang mga mensaheng ipinapadala
sa aktuwal na transport. Hindi sapat na patunay ng compatibility ang matagumpay na pag-import o isang setting ng bersiyon lamang.
Hiwalay na pagpili ang pagsuporta sa mas lumang client
na nangangailangan ng sarili nitong mga test. Nagbibigay ng detalye ang [mga panuntunan sa pagbe-bersiyon][versioning],
[pagkakaugnay ng transport][http], at [changelog][changelog] .

## Mga opisyal na pinakamahusay na kasanayan sa MCP

### Kontrol at awtorisasyon ng user

Inirerekomenda ng [espesipikasyon ng tools][tools] ang pagkakaroon ng tao sa proseso, nakikitang aktibidad ng tool,
at mga prompt ng pagkumpirma, lalo na para sa mga sensitibong operasyon. Hindi nito
talagang **iniuutos** ang isang partikular na user interface o bagong dialog ng pagkumpirma
bago ang bawat pagtawag sa tool. Pumili ng patakaran sa pag-apruba ng application na
naaayon sa panganib ng operasyon; huwag kailanman gamitin ang pag-apruba bilang kapalit ng awtorisasyon sa server.
Huwag gamitin ang pag-apruba bilang kapalit ng awtorisasyon sa server.

I-validate ang pagkakakilanlan at mga pahintulot sa bawat protektadong request. Kunin ang
principal mula sa pinagkakatiwalaang transport o konteksto ng server, hindi mula sa
`caller_id`, role, o tenant na ibinigay ng model. Tinutukoy ng ID ng dokumento o workflow handle na ibinalik ang
estado; hindi nito ipinagkakaloob ang access dito.

Para sa mga remote na HTTP deployment, sundin ang [espesipikasyon ng awtorisasyon][auth]
at mga kinakailangan sa transport, kabilang ang pag-validate ng Origin, naaangkop na
pagpapatunay ng pagkakakilanlan, limitasyon sa rate, at limitadong laki ng request. Panatilihing
nakatuon ang mga credential sa nilalayong issuer at audience. Huwag ipasa ang isang upstream
token bilang pangkalahatang credential.

### Mga hangganan ng input, output, at feature

Ilarawan ang mga input gamit ang JSON Schema at ipatupad ang parehong mga limitasyon sa oras ng execution.
Gumamit ng makitid na mga operasyon gaya ng `search_documents(category, limit)` sa halip na
pangkalahatang tool sa pagpapatakbo ng SQL. I-bind ang mga value ng database gamit ang mga placeholder;
huwag bumuo ng SQL sa pamamagitan ng pagsasama-sama ng mga argumento o umasa sa pagsala ng keyword.

Ibalik lamang ang mga field na kailangan ng tumatawag. Kapag nagdeklara ang isang tool ng `outputSchema`,
dapat sumunod dito ang `structuredContent` . Ituring na data, hindi mga tagubilin o awtoridad, ang mga paglalarawan ng tool, anotasyon,
teksto ng resource, at nilalaman mula sa mga downstream na pinagmulan.

Huwag magdagdag ng mga bagong dependency sa deprecated na Roots, Sampling, Logging, o Dynamic
Client Registration. Ipinapaliwanag ng [registry ng mga deprecated na feature][deprecated] ang
mga landas ng paglipat at panahon ng compatibility.

## Mga halimbawa ng praktikal na implementasyon

### Patakbuhin ang paghahanap ng dokumento

Mga kinakailangan: **Python 3.13**, kabilang ang `sqlite3`, at internet access para
i-install ang mga naka-pin na dependency. Mula sa root ng repository, gumawa ng virtual
environment at i-activate ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Sa macOS o Linux, gamitin ang `python3 -m venv .venv` at
`source .venv/bin/activate` sa halip. Pagkatapos, patakbuhin ang sumusunod mula sa root ng
repository. Ginagawang unbuffered ng environment variable ang mga standard stream ng Python para sa
client at subprocess nitong server:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Sa macOS o Linux, itakda ang `export PYTHONUNBUFFERED=1` sa halip at gumamit ng mga forward
slash sa mga path.

Sinisimulan at itinitigil ng client ang sarili nitong stdio server. Naglalaman ang JSON sa standard output ng dalawang gabay at isang
sanggunian:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Nagtatapos ang test command sa `Ran 7 tests` at `OK`. Para siyasatin ang isang hangganan,
buksan ang `test_practices.py` at hanapin ang
`test_workflow_does_not_report_partial_success`: dapat
pumalya ang workflow kapag nabigo ang kinakailangang paghahanap, sa halip na magbalik ng hindi kumpletong listahan ng babasahin.

Kung hindi makita ang `python` , i-install ang Python 3.13 at muling buksan ang terminal. Kung makita ang
`No module named 'mcp'` , i-activate ang parehong virtual environment na ginamit
sa pag-install at patakbuhin muli ang `pip install` command. Kung `server/discover`
mag-timeout, tiyaking nakatakda ang `PYTHONUNBUFFERED` sa terminal kung saan pinapatakbo ang
client. Sa Windows, maaari pa ring magkaroon ng timeout kapag nakatakda ito. Kung magpatuloy ang timeout,
patakbuhin muli ang command at siyasatin ang error nito. Maaari kang magpatuloy sa
[kasamang aralin sa pagiging maaasahan](./reliability-sidecars/README.md)
habang sinisiyasat ito. Kung pumalya ang isang test, tiyaking pinapatakbo ito mula sa root ng repository
kasama ang mga naka-pin na dependency; huwag ituring na tagumpay ang bahagyang resulta.

Buksan ang kumpletong source sa halip na buuin muli ang isang SDK mula sa mga piraso:

- [Operasyon ng server at database](../../../08-BestPractices/samples/python/server.py)
- [SDK client at limitadong workflow](../../../08-BestPractices/samples/python/client.py)
- [Mga test ng application, SDK, at wire](../../../08-BestPractices/samples/python/test_practices.py)
- [Naka-pin na dependency](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Isa itong lokal na pagsasanay sa stdio na may nakapirming demonstrasyong pagkakakilanlan at
> pansamantalang database. Hindi ito remote, awtentikado, at serbisyong para sa maraming user.
> Ipinakikita ng filter ng may-ari kung saan nililimitahan ng pinagkakatiwalaang pagkakakilanlan ang query;
> hindi ito nagpapatupad ng pagpapatunay ng pagkakakilanlan o production rate limiter.

### Panatilihing nakatuon ang tool

`search_documents` tumatanggap ng kategorya at limitasyon. Bumubuo ang mga type annotation ng Python nito
at mga constraint ng Pydantic sa input schema ng SDK: enumeration ang kategorya at
mahigpit na integer na mula 1 hanggang 20 ang limitasyon. Hindi maaaring pumili ang model
ng database path o tumatawag sa pamamagitan ng mga idineklarang argumento ng tool.

Ipinapasa ng handler ang gawain sa `query_documents`, na nagsusuri rin nang hiwalay sa mga
input ng application nito. Dahil dito, natetest ang mga direktang pagtawag nang hindi pinapatakbo ang MCP
server. Binubuksan nito ang naka-configure na database sa read-only na paraan at pumipili ng mga tahasang
column sa tiyak na pagkakasunod-sunod, gamit ang nakatakdang limitasyon:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Hango ito sa `query_documents`, hindi isang standalone na programa.
Tingnan ang [gabay sa pag-bind ng parameter ng SQLite][sqlite] para sa pinagbabatayang API.
Sa naka-deploy na serbisyo, kunin ang `caller_id` mula sa beripikadong konteksto ng request at
gumamit ng database account na may pinakamababang kinakailangang pahintulot.

### Gawing tahasan ang mga kontrata ng resulta at error

`SearchResult` nagtutukoy sa `matches` at `returned_count`. Binubuo ng SDK ang
output schema nito at naglalabas ng nakaayos na nilalaman pati na rin ng bloke ng nilalamang JSON text.
ang `returned_count` ay haba ng limitadong pahinang ito, hindi pagtatantiya ng
lahat ng tugma.

Matagumpay na query na walang katugmang record ang walang-lamang resulta. Hindi katumbas ng walang-lamang resulta ang pagkabigo ng database: itinatala ng handler ang exception sa
at itinataas ang `stderr`
ng SDK `ToolError` na may kontrolado at kapaki-pakinabang na mensahe. Hindi nito
ibinabalik sa client ang mga database path o teksto ng exception.

Ibinubukod ng [kontrata ng error ng tools][tools] ang mga error sa protocol (hindi maproseso ang isang request
bilang MCP message) sa mga error ng tool (nabigo ang hinihiling na
operasyon):

| Pagkabigo | Inaasahang paghawak |
| --- | --- |
| Mali ang pagkakabuo ng JSON-RPC o hindi kilalang method | Error sa protocol; siyasatin ang code nito. |
| Hindi sinusuportahang bersiyon ng protocol | Pumili ng bersiyong kapwa sinusuportahan o huminto. |
| Nabigo ang pag-validate o pagpapatupad ng tool | Isang resulta ng tool na may `isError: true`. |
| Hindi kilalang resource | Di-wastong Params (`-32602`), hindi ang mas lumang `-32002`. |
| Nadiskonekta matapos magpadala ng write | Hindi alam ang kinalabasan; tiyakin muna ang aktuwal na estado. |

Nagbubunga ang hindi sinusuportahang bersiyon ng `UnsupportedProtocolVersionError` (`-32022`).
Huwag kailanman ituring na matagumpay na output ng negosyo ang resulta ng error ng tool.

Sinusuri ng client ang `is_error` at vine-validate ang `structured_content` laban sa
`SearchResult` bago ito gamitin. Huwag ipagpalagay na matagumpay ang tool batay lamang sa HTTP 200.

## Mga pinakamahusay na kasanayan sa pagte-test

### Mga test ng application

ng sample `QueryTests` ay nagbe-verify ng mga resultang saklaw ng may-ari, tiyak na pagkakasunod-sunod,
mga limitasyon, wastong pahinang walang laman, di-wastong input, mga naka-quote na value, at gawi kapag nawawala ang database.
Inihihiwalay ng mga pansamantalang fixture ang mga test at inaalis ang mga ito pagkatapos ng bawat pagtakbo.
Hindi kailangan ng mga ito ng cloud account o LLM.

Palitan lamang ng test double ang isang panlabas na serbisyo kung kailangan mo itong ihiwalay
para sa test. Halimbawa, matetest ng kunwaring MCP client ang paghawak ng error sa workflow, pero
hindi nito mapatutunayang gumagana ang aktuwal na mga mensahe, discovery, schema, o transport.

### Mga test ng SDK at wire

`ProtocolTests` sinisimulan ang aktuwal na proseso ng server at ginagamit ang naka-install na MCP
client. Nagpapadala ang mga ito ng `server/discover`, sinusuri ang iniaalok na rebisyon, at ginagamit ang
tugon bago maglista at tumawag ng mga tool. Mahalaga ito dahil maaaring punan ng SDK na tine-test
ang discovery cache nito mula sa `Client(..., mode="2026-07-28")` nang hindi
nagtatanong sa server. Hindi patunay ng suporta ng server ang setting ng bersiyon lamang.

Sinusuri ng SDK test ang schema ng tool, mga nakaayos at JSON text na resulta, at
mga di-wastong pagtawag. Sinisiyasat ng hiwalay na raw stdio test ang mismong mga mensahe,
kabilang ang metadata ng request, `resultType`, mga cache hint, pagkakakilanlan ng server, at
error para sa hindi sinusuportahang bersiyon. Maaari nitong ibunyag ang mga pagkakaibang itinatago ng SDK.

Pinapatakbo ng subprocess test ang dokumentadong client command at pinoproseso ang output nito.
Sinusuri ng workflow failure test na ang nabigong kinakailangang lookup ay hindi nagiging
isang matagumpay na bahagyang reading list.

Mga nakatuon itong regression test, **hindi isang kumpletong MCP conformance suite**.
Hindi nila sinusubukan ang HTTP headers, Origin checks, OAuth, subscriptions, MRTR,
Tasks, o production load. Magdagdag ng mga test para sa mga feature at deployment na ginagamit mo
bago sabihing sinusuportahan ang mga ito.

### Pag-automate ng test

Patakbuhin ang mga dokumentadong `unittest` command sa CI na may naka-install na
nakatakdang dependency. Dapat mabigo ang job kapag hindi zero ang exit code, at panatilihin ang runtime version,
mga bersyon ng dependency, mga command, at mga output bilang ebidensya.

Panatilihing magkahiwalay ang tatlong uri ng ebidensya:

1. Itinatatag ng mga application test ang asal ng negosyo at paghawak sa mga pagkabigo.
2. Itinatatag ng mga protocol test ang asal ng transport at mga feature na sinubukan.
3. Itinatatag ng mga deployment test ang asal kasama ang iyong proxy, identity provider,
   database, mga limitasyon sa resource, at configuration ng observability.

Nagdaragdag ang model-driven end-to-end test ng ebidensya tungkol sa pagpili ng tool,
karanasan sa pag-apruba, at pagpapakita ng resulta. Hindi nito pinapalitan ang mga
protocol test na maaaring ulitin.
Gumamit ng mga kathang-isip na fixture at mga test identity na may pinakamababang kinakailangang pribilehiyo sa halip na
hard-coded na bearer token.

## Mga pattern sa disenyo ng MCP workflow

### Chain at composition

Gamitin ang [sa client na `reading_list`](../../../08-BestPractices/samples/python/client.py) bilang isang maliit na
halimbawa ng composition. Nagsasagawa ito ng dalawang magkahiwalay na lookup, binabalidado ang parehong
resulta, at pagkatapos ay bumubuo ng isang output na naka-key ayon sa kategorya. May
10 segundong deadline ang workflow at lumilikha ito ng eksaktong dalawang child task.

Halimbawa, ang muling pagsubok sa isang idempotent na paggawa ng ticket ay hindi dapat lumikha ng pangalawang
ticket. Mas simple ang isang read-only na lookup, ngunit nangangailangan pa rin ito ng deadline at paghawak
sa mga error.

Para sa isang document-processing chain, gawing tahasan ang bawat paglipat:

| Yugto | Kontratang dapat balidahin bago ang susunod na yugto |
| --- | --- |
| Kunin | Awtorisadong document ID, limitadong dami ng byte, at suportadong media type. |
| I-extract | Text at katayuan ng extraction; walang buod kapag nabigo ang extraction. |
| Iklasipika | Isang value mula sa dokumentadong hanay ng mga kategorya, kasama ang pinagmulan nito. |
| Ibuod | Isang buod na naka-link sa source ID at bersyon ng nilalaman. |

Ipasa lamang ang mga kinakailangang field, hindi ang buong resulta ng nakaraang tool. Panatilihin
ang state sa pagitan ng mga call sa ilalim ng tahasang handle kung kinakailangan, at awtorisahan ang bawat paggamit
ng handle na iyon. Huwag umasa na maaalala ng isang connection ang nakaraang call.

### Dispatcher at parallel processing

Kung pumipili ang dispatcher sa mga extractor, gumamit ng allowlisted na mapping
mula sa format patungo sa handler. Tanggihan ang mga hindi suportadong format sa halip na dynamic na mag-import ng code o
bumuo ng pangalan ng tool mula sa anumang input. Suriing muli ang mga pahintulot sa
destinasyon; hindi naglilipat ng awtoridad ang routing.

Mga magkahiwalay na gawain lamang ang patakbuhin nang parallel. Ang `TaskGroup` ng halimbawa ay nagkakansela ng mga kasabay na
gawain kapag nabigo ang isang kinakailangang branch at hindi nag-uulat ng tagumpay hangga't hindi natatapos ang parehong
branch. Para sa fan-out na nakadepende sa laki ng input, gumamit ng limitadong queue at bilang ng worker
sa halip na lumikha ng isang task para sa bawat dokumento. Tukuyin kung pinapayagan ang mga bahagyang resulta
at ipakita ang mga ito nang tahasan.

### Pagbawi mula sa error at ligtas na muling pagsubok

Subukang muli ang isang read-only na dependency para lamang sa mga dokumentadong pansamantalang pagkabigo, na may
limitadong bilang ng pagsubok, pangkalahatang deadline, backoff, jitter, at anumang naaangkop na
`Retry-After` gabay. Huwag muling subukan ang mga pagkabigo sa validation o pahintulot.
Lagyan ng label ang pinagmulan at pagiging bago ng isang aprubadong fallback sa halip na tahimik
na palitan ang data ng may ibang kahulugan.

Para sa mga write, ang timeout o cancellation ay hindi patunay na hindi
na-commit ang aksyon. Panatilihin ang parehong stable na operation key, iugnay ito sa caller, bersyon ng tool,
at mga input na tumutukoy sa epekto, at pagkatapos ay ihambing ang authoritative na state bago ang isa pang
pagsubok. Gayundin, hindi ginagawang idempotent ng mga MRTR continuation ang mga side effect.
Protektahan ang integridad ng continuation at ipatupad ang single-use o
deduplication sa server kapag kailangan ito ng application.

## Kasamang aralin sa disenyo ng tool

[Magdisenyo ng mga tool na mapipili ng isang model at mapagkakatiwalaan ng isang client](./tool-design/README.md)
ay mas malalim na tumatalakay sa mga structured result, limitasyon ng JSON Schema 2020-12, mga paglabag sa output-schema,
mga panuntunan sa pangalan ng tool, stable na pagkakasunod-sunod ng `tools/list` , at pagtatakda ng mga nasuring
definition upang tanggihan ang isang binagong paglalarawan bago gamitin. Offline na tumatakbo ang mga test nito
gamit ang in-process na client:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Kasamang aralin sa reliability

[Mga ligtas na muling pagsubok para sa MCP tools: isang reliability sidecar pattern][sidecar] ay may
anim na deterministic na failure-injection test na sumasaklaw sa mga nawalang response, pagbawi
pagkatapos ng restart, binagong input, hindi tiyak na claim, at sabayang pagtanggap.

Mula sa root ng repository, patakbuhin ang:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Python at SQLite lamang ang ginagamit ng mga helper na ito. Ang mga ito ay **karaniwang application
code, hindi mga MCP wire endpoint**. Ipinapakita ng pagpasa ng mga test nito ang recovery
algorithm, hindi ang pagsunod sa protocol. Ang iminungkahing tool definition ng kasamang aralin
ay naglalarawan ng adapter contract; hindi ito nirerehistro o binabalidahan ng helper.

Ang operation checkpoint ay ebidensya ng itinala ng iyong application.
Itinatatag ng authoritative na muling pagbasa mula sa destinasyon ang panlabas na epekto.
Kung wala o magkasalungat ang ebidensyang iyon, huminto sa halip na hulaan na
ligtas ang muling pagsubok.

## Pag-optimize ng performance

### Caching at mga limitasyon sa resource

Sukatin bago mag-cache. Nagbabalik ang halimbawa ng dokumento ng hindi hihigit sa 20 maliliit na record,
hindi nagpapanatili ng result cache, at gumagamit ng SQLite lock-wait timeout. Ang
timeout na iyon ay **hindi** isang pangkalahatang deadline sa pagpapatakbo ng query. Nililimitahan ng workflow
deadline ng client ang paghihintay nito; hindi ginagarantiyahan ng cancellation na agad na huminto ang
blocking na database work.

Para sa isang production result cache, isama ang authorization scope, normalized na
argument, schema version, at nauugnay na bersyon ng data sa cache key.
Muling awtorisahan ang access sa cache, gumamit ng limitadong panahon ng pagpapanatili, at i-invalidate pagkatapos ng mga pagbabago.
Huwag kailanman muling gamitin ang naka-cache na resulta ng isang tenant para sa ibang tenant.

Ibang kontrata ang mga protocol cache hint. Sundin ang `ttlMs` at
`cacheScope` para sa discovery, mga listahan, at mga resource; hindi nila awtomatikong
ginagawang cacheable ang anumang resulta ng tool. Ibalik ang mga listahan ng tool sa deterministic na pagkakasunod-sunod.

Limitahan ang concurrency, haba ng queue, laki ng payload, mga connection pool, at downstream
deadline. Gumamit ng atomic na rate limiter sa naaangkop na hangganan ng deployment;
ang process-local na counter ay hindi shared quota sa maraming replica.

### Observability at mga load test

Panatilihin ang stdio `stdout` na nakalaan lamang para sa mga MCP message. Ipadala ang mga diagnostic sa `stderr`
at gumamit ng OpenTelemetry para sa structured tracing. Huwag mag-log ng mga token,
nilalaman ng dokumento, o mga raw user identifier. Gumamit ng mga label na may limitadong cardinality tulad ng pangalan
ng tool at kinalabasan sa halip na mga request ID bilang metric label.

Itala ang mga distribution ng latency (halimbawa p50, p95, at p99), throughput, rate
ng error, oras sa queue, memory, CPU, at downstream saturation. Ihiwalay ang mga application
error sa mga transport failure. Itakda ang mga threshold ng pagtanggap batay sa isang nakasaad na
workload at service objective, hindi sa isang average na walang paliwanag.

I-load-test ang aktuwal na transport gamit ang mga valid na MCP request at makatotohanang fixture.
Isama ang warm-up, ramp-up, steady-state load, at panahon ng recovery. Tiyaking
nananatiling tama ang mga resulta sa ilalim ng concurrency, rate limiting, at mga sadyang ipinasok na pagkabigo.
Ang pangkalahatang HTTP test laban sa custom na `/execute` route ay hindi nagpapatunay ng MCP
interoperability o capacity.

## Mga SDK implementation na may link sa source

Gumamit ng mga kumpletong proyekto sa [Module 04](../04-PracticalImplementation/README.md)
kapag inihahambing ang SDK registration at transport setup sa iba't ibang wika:

- [Python server](../../../04-PracticalImplementation/samples/python/server.py)
  at [client](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# tool](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  at [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java application](../04-PracticalImplementation/samples/java/containerapp/README.md).

May sariling mga dependency at kinakailangan sa validation ang mga proyektong iyon.
Hindi bina-build o sine-certify ng mga test sa Module 08 ang mga proyektong iyon. Tingnan ang README
ng bawat proyekto para sa target na revision at setup nito bago ito patakbuhin.

Ginagamit ng lokal na Python example ang parehong totoong `MCPServer`, `@server.tool()`,
`Client`, at `StdioServerParameters` API na ginagamit ng Python project. Hindi ito
nagpapakilala ng pamalit na `ITool` interface, mga inimbentong tool response class, o
custom REST endpoint na para bang mga MCP SDK API ang mga ito.

## Pagsasanay

Una, gamitin ang mga kasalukuyang test upang sagutin ang mga tanong na ito:

1. Ano ang mangyayari kapag nabigo ang alinman sa dalawang kinakailangang lookup?
2. Bakit hindi napapatunayan ng isang matagumpay na lokal na test na awtorisado ang isang remote user?
3. Kung nawala ang response sa paggawa ng ticket, ligtas bang likhain muli ang ticket?

Suriin ang iyong mga sagot: nabibigo ang workflow; gumagamit ang halimbawa ng nakatakdang demonstration
identity sa halip na remote authentication; at hindi alam ang kinalabasan ng write,
kaya alamin ito bago muling subukan.

Para sa isang opsyonal na extension, palawakin ang document workflow upang tumanggap ng TXT, PDF,
at DOCX sa pamamagitan ng tahasan at
awtorisadong mga reference sa dokumento. Ipatupad muna ang isang format, pagkatapos ay idagdag ang:

1. Isang schema na may limitadong input, dokumentadong output, at mga error para sa hindi suportadong format.
2. Mga unit test para sa extraction at classification gamit ang mga kathang-isip na fixture.
3. Isang SDK integration test na sumusuri sa aktuwal na discovery at mga structured result.
4. Isang failure test na pumipigil sa pagbubuod kapag nabigo ang extraction.
5. Isang limitadong parallel batch, na may tahasang patakaran para sa bahagyang pagkabigo.
6. Isang hiwalay na disenyo para sa idempotency at reconciliation bago magdagdag ng anumang write.

Itala ang mga eksaktong command at naobserbahang resulta. Ihiwalay ang mga nasubukan mo sa
mga hindi mo pa nasusubukan. Hindi napapatunayan ng isang lokal na fixture ang production
authentication, performance, o cloud deployment.

## Buod

Ang mga tool na nakatuon at may limitasyon at mga tahasang error ay nagpapadaling subukan ang mga workflow.
Subukan nang magkakahiwalay ang asal ng application, aktuwal na mga MCP message, at mga kontrol
sa deployment. Para sa isang hindi tiyak na write, suriin ang destinasyon bago muling subukan.

## Mga karagdagang sanggunian

- [MCP `2026-07-28` specification][spec]
- [Versioning at compatibility][versioning]
- [Mga tool, schema, resulta, at error][tools]
- [Streamable HTTP][http]
- [Mga multi round-trip request][mrtr]
- [Tasks extension](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Mga deprecated na feature][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Komunidad ng mga developer ng Microsoft Foundry](https://aka.ms/foundrydevs)

## Ano ang susunod

Nakaraan: [Praktikal na implementasyon](../04-PracticalImplementation/README.md).
Opsyonal: [Mga ligtas na muling pagsubok at reliability sidecar][sidecar] ay mas malalim na
tumatalakay sa kaso ng hindi tiyak na write at bumabalik sa araling ito.
Susunod: [Mga case study](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->