# Kliyente ng elicitation na URL-mode sa Java

> Para sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Isa itong port sa Java ng `url_client.py`, ang kliyente mula sa aralin ng
[laboratoryo ng URL-mode](../../README.md#run-the-url-mode-lab). Ginagamit lamang nito ang makabago at opisyal na
API (`io.modelcontextprotocol.modern`) ng
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
server na Python `url_server.py`. Walang Java server para sa laboratoryong ito.

Ipinapakita ng kliyente ang pangalan ng server, ang buong URL, at ang destination host, saka
nagtatanong muna bago magbukas ng anuman. Hindi ito kailanman nagpapadala ng request sa URL mismo, at
nalalaman lamang nito ang kinalabasan sa pamamagitan ng muling pagsubok sa orihinal na `tools/call`.

## Mga kailangang ihanda

- Temurin JDK 25 (sinubukan gamit ang 25.0.5.1+2) at Maven 3.9.x.
- Ang [solusyon sa Python](../python/README.md) na kapaligiran, na nagpapatakbo sa
  `url_server.py` at pagsusuri ng pagkakatugma.

## Bumuo at sumubok

Sa `solution/java`:

```powershell
mvn -B -ntp verify
```

Asahan ang `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` at
`BUILD SUCCESS`. Isinusulat ng build ang `target/url-client.jar`.

## Patakbuhin

Sa STDIO, sinisimulan ng kliyente ang `../python/url_server.py` gamit ang `python` mula sa
iyong `PATH`. I-activate ang kapaligiran ng Python, saka sa `solution/java`:

```powershell
java -jar target/url-client.jar
```

Idagdag ang `--python <path>` para gumamit ng ibang interpreter, `--no-browser` para ipakita ang
URL sa halip na magbukas ng browser, o `--city` para palitan ang lungsod.

I-type ang `open`. Bubuksan ng iyong default na browser ang pahina. Mag-sign in bilang `local-process`,
maglagay ng pekeng key gaya ng `demo-key-12345`, at piliin ang **Kumonekta**. Bumalik sa
terminal at pindutin ang Enter.

Para sa HTTP, simulan ang server sa `solution/python` habang aktibo ang kapaligiran nito:

```powershell
python -W error url_server.py --http
```

Pagkatapos, sa ibang terminal sa `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Nagpapadala ang kliyente ng `Bearer local-alice`, kaya mag-sign in sa pahina bilang `local-alice`.
Ginamit ng pagtakbong ito ang `--no-browser`, at pinindot ang Enter nang isang beses bago matapos ang
hakbang sa browser. Nag-iiba ang port at link ID sa bawat pagtakbo:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

I-restart ang server, patakbuhin muli ang kliyente, at i-type ang `decline` para makakita ng malinaw na
hindi matagumpay na resulta:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Tiyakin ang pagkakatugma sa kliyente ng Python

Habang aktibo ang kapaligiran ng Python, sa `solution/java`, pagkatapos ng build:

```powershell
python -W error parity_check.py
```

Asahan ang `Ran 6 tests` at `OK`. Nagsisimula ang bawat senaryo ng bagong `url_server.py`,
dahil naaalala ng server ang key na nakakonekta. Tina-type ng script ang mga
sagot ng tao at ginagampanan nito ang papel ng browser: nilo-load nito ang pahina, saka ipinapadala ang form kasama ang
sariling `Origin`ng pahina. Walang totoong browser na bubukas. Pinatutunayan ng mga pagsubok na:

- `test_http_open_connect_and_retry`: kapag itinago ang mga port at link ID, magkapareho ang mga transcript ng
  Java at Python. Pareho nilang ipinapakita ang pahintulot, maagang
  muling pagsubok, hakbang sa browser, at pagkatapos ay `complete:`.
- `test_http_decline`: magkaparehong transcript na nagtatapos sa `error: decline:`.
- `test_http_unrecognized_answer_cancels`: magkaparehong transcript; isang
  hindi nakikilalang sagot ang nagkakansela at hindi kailanman nagbubukas ng browser.
- `test_stdio_open_connect_and_retry`: magkaparehong transcript sa STDIO, kasama ang
  ng `local-process` pag-sign in.
- `test_unknown_result_type_is_invalid_not_complete`: binabago ng proxy ang
  panghuling `resultType` bilang `mystery`, at pumapalya ang kliyente sa Java sa halip na
  mag-print ng resulta.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: inaalis ng proxy ang
  panghuling `resultType`, at tinatanggap ng kliyente sa Java ang resulta bilang kumpleto.
  Tingnan ang [Mga ginagawa at hindi ginagawa rito ng Java SDK](#what-the-java-sdk-does-and-doesnt-do-here).

Sinasaklaw ng mga JUnit test sa `UrlClientTest` ang pagsisiyasat ng URL, pagtakas sa mga control
at kahawig na character, pahintulot, at hindi muling pagbubukas ng link.

## Mga hakbang sa pagsasanay at ebidensiya

Ito ang anim na hakbang ng pagsasanay sa pagkakatugma ng Java sa araling ito.

1. **I-anunsiyo ang `elicitation.url` sa bawat request.** Nagpaparehistro lamang ang kliyente ng
   URL handler gamit ang `ToolSpec.urlElicitation`, at binubuo ng SDK ang mga kakayahan ng kliyente para sa bawat
   request mula sa mga nakarehistrong handler. `url_server.py`
   Tinatanggihan ng `elicitation.url` ang request na walang `-32021` bago ito gumawa ng
   link, kaya pinatutunayan ito ng unang tawag at ng maagang muling pagsubok.
2. **Ipakita ang server, buong URL, at host, saka humingi ng pahintulot.** Tingnan ang
   `UrlModeUser.consent`; kapareho ng sa kliyente ng Python ang mga transcript.
3. **Magbukas lamang pagkatapos ng `open`.** Ang `open` ay tumatawag sa `java.awt.Desktop.browse` (o
   nagpi-print ng URL gamit ang `--no-browser`). Walang landas ng code ang kliyente na nagpapadala ng
   request sa URL. `onlyOpenStartsTheBrowser` sinusuri ang tuntunin ng pahintulot.
4. **Ulitin ang orihinal na tawag.** Bawat `callOnce()` ay nagpapadala ng bagong JSON-RPC request
   na may bagong ID. Pinananatili ng muling pagsubok ang parehong mga argumento, ang eksaktong `requestState`,
   at `inputResponses.connect`. Tinatanggap ng server ang selyadong estado, na
   iniuugnay nito sa tumatawag at mga argumento, at kinukumpleto ito.
5. **Tanggihan ang hindi kilalang `resultType`.** Ginagawa ito ng SDK, gaya ng
   `test_unknown_result_type_is_invalid_not_complete` ipinapakita. Ang kawalan ng
   `resultType` ay kilalang puwang, na inilalarawan sa susunod.
6. **I-print ang kaparehong mga linya ng kliyente sa Python.** Inihahambing ng apat na pagsubok sa transcript ang
   buong output, kasama ang mga linyang `complete:` at `error: decline:` .

## Mga ginagawa at hindi ginagawa rito ng Java SDK

- **Ginagawa ba:** `ToolSpec.callOnce()` nagbabalik ng alinman sa `CallToolResult` o
  `InputRequiredResult`, kaya ang kliyente mismo ang nagpapatakbo sa mga round at nagpi-print ng bawat
  `input_required` linya, gaya ng kliyente sa Python. `call()` ang magpapatakbo ng mga round
  para sa iyo sa pamamagitan ng nakarehistrong handler; tingnan ang
  [Ikaw Mismo ang Magpatakbo sa mga Round](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Ginagawa ba:** Bawat request ay nagdedeklara lamang ng mga mode ng elicitation na may
  handler. URL mode lamang ang idinedeklara ng kliyenteng ito. Parehong form
  at URL ang idinedeklara ng kliyente sa Python, dahil ina-anunsiyo ng SDK nito ang dalawa para sa iisang callback.
- **Hindi ginagawa:** Tanggihan ang kawalan ng `resultType`. Mula 2026-07-28, may taglay na
  ang resulta, at itinuturing ng kliyente ang nawawalang value bilang `resultType`lamang `complete` para sa mga server na gumagamit ng mas naunang rebisyon. Itinatakda ng Java SDK 2.2.0 ang nawawalang value bilang
  para sa lahat ng server, at hindi isinasaad sa mga na-decode na record kung
  `complete` wala ito, kaya hindi maidaragdag ng kliyenteng ito ang pagsusuri.
  tinatanggihan ito. `url_client.py` tinatanggihan ito.
- **Magkaiba ayon sa disenyo:** Itinuturing na `cancel`.
  ng Python client ang pagtatapos ng input sa terminal; humihinto ito nang may `EOFError`.
- **Magkaiba ayon sa disenyo:** Sinusuri ng kliyente ang mga URL gamit ang `java.net.URI`, na
  mas mahigpit kaysa sa `urlsplit`ng Python. Kinakansela nito ang URL na `URI` hindi masuri.
  Kinukuha nito ang host mula sa raw authority, kaya natatanggap pa rin ng mga host na hindi ASCII ang babala tungkol sa
  Punycode.
- **HINDI BERIPIKADO:** Pagbubukas ng totoong browser gamit ang `Desktop.browse`. Ginagamit ng mga awtomatikong
  pagsusuri ang `--no-browser`, kaya walang browser na bubukas.
- **Hindi saklaw:** Java URL-mode server, form mode, Tasks, at iba pang
  extension.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->