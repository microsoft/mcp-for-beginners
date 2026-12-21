# Mteja wa elicitation ya hali ya URL katika Java

> Somo hili linalenga [Maalum ya MCP ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Huu ni uhamishaji wa Java wa `url_client.py`, mteja kutoka somo la
[maabara ya hali ya URL](../../README.md#run-the-url-mode-lab). Hutumia tu
API (`io.modelcontextprotocol.modern`) rasmi ya
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
na huwasiliana na `url_server.py`. Hakuna seva ya Java ya maabara hii.

Mteja huonyesha jina la seva, URL kamili na seva pangishi lengwa, kisha
huuliza kabla ya kufungua chochote. Hautumi ombi kwa URL yenyewe kamwe, na
hujua matokeo tu kwa kujaribu tena `tools/call`.

## Mahitaji ya awali

- Temurin JDK 25 (imehakikiwa kwa 25.0.5.1+2) na Maven 3.9.x.
- Mazingira ya [suluhisho la Python](../python/README.md) , ambayo huendesha
  `url_server.py` na ukaguzi wa ulinganifu.

## Jenga na ujaribu

Katika `solution/java`:

```powershell
mvn -B -ntp verify
```

Tarajia `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` na
`BUILD SUCCESS`. Mchakato wa ujenzi huandika `target/url-client.jar`.

## Endesha

Kupitia STDIO, mteja huanzisha `../python/url_server.py` kwa kutumia `python` kutoka
yako `PATH`. Washa mazingira ya Python, kisha katika `solution/java`:

```powershell
java -jar target/url-client.jar
```

Ongeza `--python <path>` ili kutumia mfasiri mwingine, `--no-browser` ili kuchapisha
URL badala ya kufungua kivinjari, au `--city` ili kubadilisha jiji.

Andika `open`. Kivinjari chako chaguomsingi hufungua ukurasa. Ingia kama `local-process`,
weka ufunguo wa kubuniwa kama `demo-key-12345`, kisha uchague **Unganisha**. Rudi kwenye
kituo na ubonyeze Enter.

Kwa HTTP, anzisha seva katika `solution/python` mazingira yake yakiwa yamewashwa:

```powershell
python -W error url_server.py --http
```

Kisha, katika kituo kingine ndani ya `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Mteja hutuma `Bearer local-alice`, kwa hivyo ingia kwenye ukurasa kama `local-alice`.
Uendeshaji huu ulitumia `--no-browser`, na Enter ilibonyezwa mara moja kabla hatua ya
kivinjari haijakamilika. Porti na kitambulisho cha kiungo hutofautiana kila uendeshaji:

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

Anzisha upya seva, endesha mteja tena, na uandike `decline` ili kuona
isiyo ya mafanikio:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Thibitisha ulinganifu na mteja wa Python

Mazingira ya Python yakiwa yamewashwa, katika `solution/java`, baada ya ujenzi:

```powershell
python -W error parity_check.py
```

Tarajia `Ran 6 tests` na `OK`. Kila hali huanzisha `url_server.py`,
mpya kwa sababu seva hukumbuka ufunguo uliounganishwa. Hati huandika majibu ya mtu
na kufanya kama kivinjari: hupakia ukurasa, kisha hutuma fomu ikiwa na
yake ya ukurasa `Origin`. Hakuna kivinjari halisi kinachofunguliwa. Majaribio yanathibitisha:

- `test_http_open_connect_and_retry`: baada ya kuficha porti na vitambulisho vya viungo,
  maandishi ya Java na Python yanafanana. Yote mawili huonyesha idhini, jaribio la
  mapema, hatua ya kivinjari, kisha `complete:`.
- `test_http_decline`: maandishi yanayofanana na kuishia kwa `error: decline:`.
- `test_http_unrecognized_answer_cancels`: maandishi yanayofanana; jibu
  lisilotambuliwa hughairi na halifungui kivinjari.
- `test_stdio_open_connect_and_retry`: maandishi yanayofanana kupitia STDIO, huku
  ya `local-process` kuingia.
- `test_unknown_result_type_is_invalid_not_complete`: seva mbadala hubadilisha
  ya mwisho `resultType` kuwa `mystery`, na mteja wa Java hushindwa badala ya
  kuchapisha matokeo.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: seva mbadala huondoa
  ya mwisho `resultType`, na mteja wa Java hukubali matokeo kuwa yamekamilika.
  Tazama [Kile Java SDK hufanya na kisichofanya hapa](#what-the-java-sdk-does-and-doesnt-do-here).

Majaribio ya JUnit katika `UrlClientTest` hushughulikia ukaguzi wa URL, uheushaji wa herufi za udhibiti
na herufi zinazofanana nazo, idhini, na kutofungua kiungo mara mbili.

## Hatua za zoezi na ushahidi

Hizi ndizo hatua sita za zoezi la ulinganifu wa Java la somo.

1. **Tangaza `elicitation.url` kwa kila ombi.** Mteja husajili tu
   kishughulikiaji cha URL kwa kutumia `ToolSpec.urlElicitation`, na SDK huunda uwezo wa mteja kwa kila
   ombi kutokana na vishughulikiaji vilivyosajiliwa. `url_server.py`
   hukataa ombi lisilo na `elicitation.url` pamoja na `-32021` kabla haijaumba
   kiungo, kwa hivyo mwito wa kwanza na jaribio la mapema huthibitisha hilo.
2. **Onyesha seva, URL kamili na seva pangishi, kisha uombe idhini.** Tazama
   `UrlModeUser.consent`; maandishi yanafanana na ya mteja wa Python.
3. **Fungua tu baada ya `open`.** Ni `open` zinazoita `java.awt.Desktop.browse` (au
   zinazochapisha URL kwa kutumia `--no-browser`). Mteja hana njia ya msimbo inayotuma
   ombi kwa URL. `onlyOpenStartsTheBrowser` hukagua kanuni ya idhini.
4. **Jaribu tena mwito wa awali.** Kila `callOnce()` hutuma ombi jipya la JSON-RPC
   lenye kitambulisho kipya. Jaribio tena huhifadhi hoja zilezile, `requestState`,
   sahihi na `inputResponses.connect`. Seva hukubali hali iliyotiwa muhuri, ambayo
   huihusisha na mpigaji na hoja, kisha hukamilisha.
5. **Kataa `resultType`.** SDK hufanya hivi, kama
   `test_unknown_result_type_is_invalid_not_complete` inavyoonyesha. Kukosekana kwa
   `resultType` ni pengo linalojulikana, lililoelezwa hapa chini.
6. **Chapisha mistari ileile kama mteja wa Python.** Majaribio manne ya maandishi
   hulinganisha matokeo yote, yakiwemo mistari ya `complete:` na `error: decline:` .

## Kile Java SDK hufanya na kisichofanya hapa

- **Hufanya:** `ToolSpec.callOnce()` hurejesha ama `CallToolResult` au
  `InputRequiredResult`, kwa hivyo mteja huendesha raundi wenyewe na kuchapisha kila
  `input_required` mstari, kama mteja wa Python. `call()` ungeendesha raundi
  kwa ajili yako kupitia kishughulikiaji kilichosajiliwa; tazama
  [Kuendesha Raundi Mwenyewe](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Hufanya:** Kila ombi hutangaza hali za elicitation tu ambazo zina
  kishughulikiaji. Mteja huyu hutangaza hali ya URL pekee. Mteja wa Python hutangaza hali za fomu
  na URL kwa pamoja, kwa sababu SDK yake hutangaza zote mbili kwa callback moja.
- **Haifanyi:** Kataa thamani ya `resultType`isiyokuwepo. Kuanzia 2026-07-28, matokeo
  hujumuisha `resultType`, na mteja huchukulia thamani isiyokuwepo kuwa `complete` tu
  kwa seva zinazotumia matoleo ya awali. Java SDK 2.2.0 husimbua thamani isiyokuwepo kuwa
  `complete` kwa kila seva, na rekodi zilizofumbuliwa hazionyeshi kama thamani hiyo
  haikuwepo, kwa hivyo mteja huyu hawezi kuongeza ukaguzi huo. `url_client.py` huiikataa.
- **Tofauti ya kimakusudi:** Kumalizika kwa ingizo kwenye kituo huhesabiwa kama `cancel`.
  Mteja wa Python husimama kwa `EOFError`.
- **Tofauti ya kimakusudi:** Mteja huchanganua URL kwa kutumia `java.net.URI`, ambayo
  ni kali zaidi kuliko `urlsplit`ya Python. Hughairi URL ambayo `URI` haiwezi kuchanganuliwa.
  Husoma seva pangishi kutoka kwa mamlaka ghafi, kwa hivyo seva pangishi zisizo za ASCII bado hupata onyo la
  Punycode.
- **HAIJATHIBITISHWA:** Kufungua kivinjari halisi kwa kutumia `Desktop.browse`. Majaribio ya kiotomatiki
  hutumia `--no-browser`, kwa hivyo hakuna kivinjari kinachoanzishwa.
- **Haijashughulikiwa:** Seva ya Java ya hali ya URL, hali ya fomu, Tasks na viendelezi vingine
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->