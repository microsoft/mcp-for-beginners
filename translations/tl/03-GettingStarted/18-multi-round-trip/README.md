# Input ng user na may maraming round trip

Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hilingin sa user na pumili ng estilo ng tala nang hindi pinananatiling bukas ang orihinal na kahilingan sa tool
bukas. Ibabalik ng server ang `input_required`; kukuha ang client ng desisyon at
muling susubok gamit ang bagong request ID. Nagbibigay lang ng preview ng teksto ang tool: hindi ito tumatawag sa
modelo, nagse-save ng file, o nagsasagawa ng totoong aksyon.

## Mga layunin sa pagkatuto

- Ihayag ang kakayahang mag-elicitation ng form sa mga kakayahan ng client sa bawat kahilingan.
- Kilalanin ang `input_required`, `inputRequests`, at ang pinoprotektahang `requestState`.
- Ibalik ang state nang hindi ito binabago gamit ang `inputResponses` at bagong JSON-RPC ID.
- Pangasiwaan ang pagtanggap, pagtanggi, pagkansela, mga maling sagot, at nag-expire na state.
- Itali ang pagpapatuloy sa tumawag dito at sa mga argumento nito nang hindi sinasabing pinipigilan ang muling paglalaro
  o itinuturing na awtorisasyon ang input ng user.
- Tanggihan ang `resultType` na hindi kinikilala ng iyong client sa halip na ituring itong
  kumpleto.
- Mangolekta ng lihim gamit ang URL-mode elicitation: ipakita ang eksaktong destinasyon, humingi ng pahintulot, huwag kailanman kumuha nang maaga, at muling subukan ang orihinal na kahilingan para malaman ang resulta.
  para sa resulta.

## Mga kinakailangan

Kumpletuhin ang [aralin para sa client](../02-client/README.md) at ang
[mga stateless na kahilingan](../17-stateless-core/README.md). Pumili ng implementasyon:

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Mga modular package 2.4.0; Node adapter 2.1.2 | [Solusyon sa TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` at integrasyon ng ASP.NET Core 2.4.1 | [Solusyon sa# C](solution/dotnet/README.md) |

Hindi kailangan ang mga cloud resource o kredensyal ng modelo. Mga naka-pin na target ito ng repository
, hindi ang pinakamaagang release na sumusuporta rito; tingnan ang
[talahanayan ng pinakamababang bersyong sinusuportahan](../../working/mcp-2026-07-28-migration.md#sdk-support).
Client lang para sa URL mode ang Java; tingnan ang
[Pagsasanay sa parity (Java)](#parity-exercise-java). Hindi ipinatupad dito ang Rust;
ang kawalan nito ay hindi patunay na may limitasyon ang feature ng SDK.

## Patakbuhin at obserbahan ang palitan

Sundin ang README para sa iyong wika. Bilang default, maglulunsad ang client ng totoong STDIO server.
Para sa HTTP, ilunsad ang server gamit ang `--http`, pagkatapos ay ipasa ang
`--url http://127.0.0.1:8018/mcp` sa client.

| Yugto | Aktuwal na gawi |
| --- | --- |
| Bago ang input | Tumatawag ang client sa `preview_note` gamit ang `topic: "MCP"` at metadata ng kakayahang mag-elicitation ng form. |
| Kailangan ng input | Kinukumpleto ng server ang kahilingang iyon sa pamamagitan ng `resultType: "input_required"`, isang `style` kahilingan sa input na ang method ay `elicitation/create`, at pinoprotektahang continuation state. |
| Desisyon ng user | Humihingi ang client ng `brief`, `detailed`, `decline`, o `cancel`. Hindi nangangahulugan ng pag-apruba ang input na hindi kinikilala. Walang ipinupush na kahilingan mula server papuntang client. |
| Muling subok | Tinatawag ng client ang parehong tool gamit ang parehong mga argumento, bagong JSON-RPC ID, eksaktong `requestState`, at `inputResponses.style`. Ipinapadalang muli ang lahat ng kinakailangang metadata. |
| Pagkumpleto | Sinusuri ng server ang state at sagot, saka ibinabalik ang `resultType: "complete"`. Ang pagtanggap ay `brief` nagbubunga ng `brief note about MCP`; ang pagtanggi o/pagkansela ay nagbubunga ng error result na walang tala. |

Tahasan na ipinapakita ng Python at TypeScript ang dalawang tawag. Ginagamit ng C# ang
elicitation handler ng SDK nito at awtomatikong muling pagsubok; bineberipika ng mga wire test ang bagong ID nito,
hindi nagbagong state, mga argumento, at tugon sa input sa halip na ipagpalagay ang mga ito.

Ang paghiling ng input ng form nang walang kakayahang iyon ay nagbabalik ng `-32021`. Tahasang sinusuri ito ng Python at C#
sa bawat tawag sa tool. Sinusuri ng elicitation helper ng TypeScript ang kakayahan
kapag nagbabalik ng kahilingan sa input, kabilang ang muling pag-prompt kapag walang sagot.
Hindi nito hinihingi ang elicitation para magbalik ng preview na kumpleto na. Patuloy na
ipinapahayag ng tatlong SDK client ang kakayahan ng form sa mga muling pagsubok.

### Suriin ang `resultType` bago kumilos

Itinatakda ng [pangunahing protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ang tatlong tuntunin para sa mga resulta:

- Ang isang resulta **AY DAPAT** maglaman ng `resultType`. Ang server na gumagamit ng revision 2026-07-28
  at nag-aalis nito ay nagpadala ng di-wastong resulta.
- Ang `resultType` halagang hindi kinikilala ng client **AY DAPAT** ituring na
  di-wasto. Kabilang sa mga sinusuportahang value ang mga pangunahing value, `complete` at
  `input_required`, pati ang mga value mula sa mga extension na ipinahayag sa pamamagitan ng
  mga kakayahan. Walang ipinahahayag ang client na ito.
- Ang mga client **AY DAPAT** ituring na `resultType` wala `complete` lamang para sa
  pabalik na pagkakatugma sa mga server na gumagamit ng mas lumang revision ng protocol, na
  hindi nagpapadala ng field na ito.

Tinatanggihan ng Python SDK ang resulta ng tool na walang `resultType` sa koneksiyong gumagamit ng 2026-07-28
, pero tinatanggap nito ang hindi kilalang string gaya ng `"mystery"`. Tinatakpan ng mga Python
client ang kakulangang ito sa pamamagitan ng maliit na `known()` pagsusuri na nagbubunga ng error
sa halip na mag-print ng resulta. `test_result_type.py` pinatutunayan ang dalawang kasong ito sa totoong server.
ang totoong server.

## Protektahan ang continuation state

> [!WARNING]
> Gumagamit ang HTTP mode ng mga pampublikong teaching identity `Bearer local-alice` at
> `Bearer local-bob`. Hindi ito pangproduksiyong pagpapatotoo: maaaring magpanggap na alinman sa mga ito ang ibang lokal
> na user. Nakatali sa loopback ang mga listener, nililimitahan ang Host,
> at tinatanggihan ang mga header ng browser na Origin. Huwag ilantad o i-tunnel ang mga ito.

Kinukuha ng server ang identity sa lokal na hangganang ito, hindi kailanman mula sa `clientInfo`
o argumento ng tool. Ginagamit ng STDIO ang hangganan ng proseso at `local-process`.
Kailangan sa mga produksiyong deployment ang mga kredensyal na hiwalay na bineberipika at awtorisasyon sa bawat tawag.
awtorisasyon.

| Implementasyon | Proteksiyon ng state |
| --- | --- |
| Python | `RequestStateSecurity` gamit ang random na key na lokal sa proseso, pag-expire, pag-uugnay ng SDK sa kahilingan, at callback na nag-uugnay sa tumawag. |
| TypeScript | `createRequestStateCodec` gamit ang random na key at pag-expire; nilagdaang method/pag-uugnay sa tumawag pati mga pinoprotektahang tool/topic value na sinusuri sa muling pagsubok. Nilagdaan ang token, **hindi naka-encrypt**. |
| C# | Proteksiyon ng data ng ASP.NET Core na panandalian at may takdang oras; sinusuri sa muling pagsubok ang pinoprotektahang tumawag, method, tool, at topic. Walang isinusulat na key sa profile ng user. |

Nag-e-expire ang state pagkalipas ng sampung minuto. Itinatakda ng mga test ang `SAMPLE_STATE_TTL_SECONDS=1` sa
upang subukan ang pag-expire nang hindi naghihintay nang matagal. Nawawala ang mga key ng lahat ng implementasyon kapag nag-restart.
Kailangan ng totoong deployment na may maraming instance ang mga key na ligtas na pinagsasaluhan at isang
pare-parehong hangganan ng identity.

Panatilihing opaque sa mga client ang mga token at huwag maglagay ng mga lihim sa mga ito. Hindi ginagawang minsanan lamang ang token ng integridad at pag-expire.
Sinasadyang muling gamitin ng test ang wastong continuation at ibinabalik ang parehong hindi mapanganib na preview. Kakailanganin ng nagbabagong tool ang
matibay na idempotency na nakatali sa tumawag o transactional na paggamit ng nonce.
Hindi kapalit ng awtorisasyon ang pag-validate ng input at pahintulot ng user.
ang awtorisasyon.

## Beripikahin ang gawi

Pinapatakbo ng bawat wika ang parehong limang test laban sa totoong SDK server nito. Saklaw ng mga ito ang
parehong transport, aktuwal na SDK client, ipinahayag na kakayahan, pagtanggap/pagtanggi/
pagkansela, mga di-wastong estilo, nawawalang sagot, pakikialam, pagbabago sa tumawag/at topic,
pag-expire, at ligtas na muling paggamit. Sinusuri ng HTTP recorder na nagpapasa ng mga kahilingan ang bagong ID ng muling pagsubok ng SDK client at ang eksaktong pagbabalik ng state.
Nagbibigay lang ang mga test ng tiyak na sagot sa client na inilunsad ng test; naghihintay ang karaniwang client sa pagpili ng user.
sa pagpili ng user.

Gamitin ang Inspector 2.18.0 sa modern mode para tuklasin ang bawat server at ilista ang `preview_note`.
Sinaklaw ng naitalang pagsusuri gamit ang Inspector 2.17.0 ang **pagtuklas ng tool**, hindi ang interaktibong pagkumpleto ng MRTR
; gamitin ang SDK client o mga test para sa buong palitan ng input.

Magsisimula lang ang mga HTTP test pagkatapos sumagot ang server sa totoong `server/discover`
kahilingan. Muling sumusubok ang nakabahaging `readiness.py` helper nang may backoff sa loob ng hanggang 20
segundo, at pagkatapos ay bumibigay kasama ang huling error, kaya hindi nagdudulot ng maling pagkabigo ang mabagal na makina.
Nagsisimulang makinig din ang mga server bago nila ilimbag ang URL nila.

## Magtanong sa browser nang hindi inilalantad ang mga kredensyal

Parang pagsagot nang malakas sa tanong ng receptionist ang isang form:
naririnig ng receptionist ang sagot mo at ipinapasa ito. Parang itinuturo naman ng receptionist ang isang pribadong booth ng bangko ang URL mode. Itinatype mo ang PIN mo sa
booth, at hindi ito naririnig ng receptionist. Pagbalik mo,
muling magtatanong ang receptionist sa bangko kung tapos ka na.
Sasabihin ng bangko kung natapos mo na.

Sa pagsasanay na ito, ang receptionist ang MCP client, ang booth ay isang maliit na pahinang
iniho-host ng server sa `127.0.0.1`, at ang muling pagtatanong ay muling pagsubok sa orihinal na tawag sa tool. Kailangan ng
tool ng gawa-gawang API key bago ito magbalik ng `demo_forecast` gawa-gawang taya ng panahon. Hindi kailanman nakakarating ang key sa client, mga log nito, o modelo.
sa modelo.
Python lang ang implementasyon ng bahaging ito.

### Pumili ng form mode o URL mode

| | Form mode (`preview_note`) | URL mode (`demo_forecast`) |
| --- | --- | --- |
| Nagpapadala ang server ng | `mode: "form"`, `message`, at `requestedSchema` | `mode: "url"`, `message`, at `url`; walang field |
| Sumasagot ang tao | Sa sariling UI ng client | Sa pahina ng server, sa browser |
| Ibinabalik ng client ang | `accept` gamit ang `content`, `decline`, o `cancel` | `accept` (pahintulot lang), `decline`, o `cancel`; walang nilalaman |
| Sino ang nakakakita sa sagot | Client, pagkatapos ay server | Server lang |
| Gamitin ito para sa | Mga pagpiling hindi sensitibo, gaya ng estilo ng tala | Mga password, API key, access token, at kredensyal sa pagbabayad |
| Pag-opt in ng client | `elicitation.form` (walang laman na `elicitation` object ay nangangahulugan din ng form) | `elicitation.url` |

> [!IMPORTANT]
> ANG MGA SERVER **AY HINDI DAPAT** gumamit ng form mode para humingi ng mga password, API key, access
> token, o kredensyal sa pagbabayad, at **AY DAPAT** gumamit ng URL mode para sa mga ito
> ([Elicitation: modelo ng interaksiyon ng user](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Huwag magdagdag ng field ng password sa isang form, kahit para lang sa demo.

### Sundin ang palitan

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Mag-opt in.** Ipinapahayag ng client ang
   `{"elicitation": {"form": {}, "url": {}}}` sa mga kakayahan nito sa bawat kahilingan.
   `_meta["io.modelcontextprotocol/clientCapabilities"]`Hindi dapat magpadala ang mga server ng **AY HINDI DAPAT**
   mode na hindi sinusuportahan ng client
   ([mga kakayahan](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Kung wala ang `url`, nagbabalik ang server ng error `-32021` gamit ang
   `data.requiredCapabilities` at hindi gumagawa ng link. Walang fallback sa form,
   dahil hindi maaaring gumamit ng form mode ang isang lihim. Ipinapahayag ng Python SDK ang parehong mode
   sa tuwing magpapasa ka ng anumang `elicitation_callback`, kaya `url_client.py` kinakansela nito ang mga
   kahilingan sa form na hindi nito ipinapakita.
2. **Iugnay nang opaque.** Nagtatapos ang link sa random na ID na may 32 karakter. Wala itong
   pangalan ng user, lungsod, o key. Iniingatan ng server sa sarili nitong memory ang may-ari at pag-expire, at inilalagay ang parehong ID sa
   , na `requestState`nagbubuklod sa ID upang `MCPServer` hindi ito mabasa o mabago ng client.
   ng client.
3. **Humingi ng pahintulot.** Ipinapakita ng client kung aling server ang nagtatanong, ang dahilan,
   ang buong URL, at ang binigyang-diin na host, pati mga babala para sa Punycode, text
   bago ang `@`, at mga pahinang hindi HTTPS. Tanging `open` ang nagbubukas ng browser; pagkansela ang anumang ibang
   sagot. Hindi kailanman kinukuha ng client ang URL o metadata nito.
4. **Kumpletuhin sa labas ng banda.** Tinatanggap lang ng pahina ang key mula sa mismong taong
   nagsimula ng kahilingan, mula lang sa sarili nitong origin, at minsan lang.
5. **Muling subukan para malaman ang resulta.** `accept` nangangahulugang “pumayag ako,” hindi “natapos ko na.”
   Muling sinusubukan ng client ang orihinal na `tools/call` gamit ang bagong JSON-RPC ID, ang
   parehong mga argumento, ang eksaktong `requestState`, at `inputResponses.connect`.
   Sinusuri ng server ang sarili nitong store. Kung hindi pa tapos ang pahina,
   nagbabalik ang server ng isa pang `input_required` na may parehong link, at hindi
   na muling humihingi ng pahintulot ang client
   ([Mga kahilingan sa URL mode](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Inalis sa revision 2026-07-28 ang `notifications/elicitation/complete` at ang
`elicitationId` field. Inaalam ng client ang resulta sa pamamagitan ng muling pagsubok sa orihinal na
kahilingan; kailangang ilagay ng mga server na kailangang mag-ugnay ng mga muling pagsubok ang sarili nilang identifier sa
`requestState` ([item 11 ng changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Huwag maghintay ng abiso ng pagkumpleto.

### Patakbuhin ang lab para sa URL mode

Sa `solution/python`, gamit ang environment mula sa
[solusyong Python](solution/python/README.md) na aktibo:

```powershell
python -W error url_client.py
```

I-type `open`. Bubuksan ng default mong browser ang page. Mag-sign in bilang `local-process`,
maglagay ng gawa-gawang key gaya ng `demo-key-12345` (8–64 na letra, digit, gitling, o
underscore), at piliin ang **Kumonekta**. Bumalik sa terminal at pindutin ang Enter.
Nag-iiba ang port at link ID sa bawat pagtakbo:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Kung pipindutin mo ang Enter bago ka matapos, makakakita ka ng pangalawang
`input_required` linya at `The server says the browser step isn't finished yet.`
Patakbuhin muli at i-type ang `decline` para makakita ng malinaw na hindi matagumpay na resulta:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Gamitin ang `--no-browser` para i-print ang URL sa halip na magbukas ng browser. Para sa HTTP,
patakbuhin ang `python -W error url_server.py --http` sa isang terminal at
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` sa isa pa.
Ipinapadala ng client ang `Bearer local-alice`, kaya mag-sign in sa page bilang `local-alice`.
Pampubliko ang mga pang-sign-in na ito para sa pagtuturo; gumagamit ang totoong page ng sarili nitong pang-sign-in, gaya ng
session ng OpenID Connect.

### Paano sumusunod ang lab sa mga panuntunang pangseguridad

Lahat ng panuntunan ay mula sa
[pahina ng elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
maliban kung may binanggit na iba.

| Panuntunan | Lakas ng kinakailangan | Sa lab na ito |
| --- | --- | --- |
| Ipakita kung aling server ang humihiling ng impormasyon | Client **DAPAT** | Binabanggit sa prompt ang server at transport nito. |
| Magbigay ng malinaw na opsyong tanggihan at kanselahin | Client **DAPAT** | `decline` at `cancel` sa prompt; `cancel` habang naghihintay. |
| Huwag kunin nang maaga ang URL o metadata nito | Client **HINDI DAPAT** | Hindi kailanman kumokonekta ang client sa page; binibilang ng mga test ang bawat kahilingan sa page. |
| Huwag buksan ang URL nang walang tahasang pahintulot | Client **HINDI DAPAT** | Tanging ang `open` ang nagbubukas ng browser. |
| Ipakita ang buong URL bago hingin ang pahintulot | Client **DAPAT** | `Full URL:` linya, kung saan naka-escape ang mga hindi ASCII na character. |
| I-highlight ang domain; magbabala tungkol sa Punycode | Client **DAPAT** | `Destination: >>> host <<<` at mga babala. |
| Buksan ang URL para hindi makita ng client at modelo ang nilalaman o input | Client **DAPAT** | Binubuksan ito ng system browser; hindi kailanman binabasa ng client ang page. |
| Walang data ng end-user o paunang napatunayang access sa URL | Server **HINDI DAPAT** | Random na ID lamang ang laman ng link; kailangan pa ring mag-sign in sa page. |
| Ang user na kumukumpleto sa hakbang ay dapat siyang user na nagsimula nito | Server **DAPAT** | Dapat tumugma ang pag-sign in sa page sa caller na gumawa ng link. |
| Iugnay ang elicitation sa pagkakakilanlan ng client at user | Server **DAPAT** | Nakatali sa caller ang link at ang selyadong `requestState` nito. |
| Hindi dumaraan sa client ang mga kredensyal; hindi ipinapadala ng server ang mga ito sa client | **DAPAT** ([seksyon tungkol sa mga OAuth flow](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Sinasabi lang ng resulta ng tool na nanatili sa server ang key. |
| Pamahalaan ang pagtanggi at pagkansela | Server **DAPAT** | Itinatapon ng server ang link at nagbabalik ng resultang may error. |
| Gumamit ng HTTPS sa labas ng development | Server **DAPAT** | Para lang sa lab na ito ang loopback HTTP. |

Mga pagsasanay ang mga pagpiling ito, hindi mga panuntunan ng protocol: isang beses lang gumagana ang bawat link at
mag-e-expire kasama ng estado ng kahilingan pagkalipas ng sampung minuto, at sinusuri ng page ang `Host`
at `Origin` at nagpapadala ng `no-store` at mahigpit na Content Security Policy.
Kumokonekta ang URL mode sa isang third-party na serbisyo; hindi ito pag-sign in sa MCP server.
HINDI DAPAT **umasa ang mga server sa URL mode para pahintulutan ang mga user para sa sarili nila.** ang URL mode para pahintulutan ang mga user para sa sarili nila.

### Beripikahin ang URL mode

Sa `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Asahan ang `Ran 27 tests` at `OK`. Sumasagot ang mga test para sa tao sa pamamagitan ng mga ini-inject na
callback at kumikilos bilang browser gamit ang lokal na HTTP client, kaya walang totoong browser na
nagbubukas.

| Ano ang napatunayan | Mga test sa `test_url_mode.py` maliban kung may binanggit na iba |
| --- | --- |
| Lokal na pagpayag | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Eksaktong destinasyon at pahintulot | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Walang paunang pagkuha | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Malabong ugnayan | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Hindi umaalis sa client ang lihim | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Muling subukan para makuha ang resulta; walang `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Form laban sa URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Malinaw na hindi matagumpay ang pagtanggi | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Iisang user ang nagsisimula at nagtatapos | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Hindi kilala `resultType` ay hindi wasto | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Pagsasanay sa pagkakapantay (Java)

I-port ang URL-mode client sa modernong API ng Java SDK
(`io.modelcontextprotocol.modern`). May kumpletong halimbawang sagot sa
[Java URL-mode client](solution/java/README.md). Client lang ito; nakikipag-ugnayan ito
sa Python `url_server.py`.

1. I-anunsyo ang `elicitation.url` sa mga kakayahan ng client sa bawat kahilingan.
2. Kapag nagbalik ang isang tool ng `input_required` kasama ang kahilingan sa URL mode, i-print ang
   pangalan ng server, ang buong URL, at ang host, pagkatapos ay basahin ang `open`, `decline`, o
   `cancel`.
3. Buksan lang ang URL pagkatapos ng `open`, gamit ang `java.awt.Desktop.browse` o sa pamamagitan ng
   pag-print nito. Huwag magpadala ng anumang HTTP request dito mula sa client.
4. Ulitin ang orihinal na `tools/call` gamit ang bagong request ID, kaparehong
   mga argumento, eksaktong `requestState`, at `inputResponses.connect`.
5. Tanggihan ang anumang `resultType` na iba sa `complete` o `input_required`.
6. Ituro ito sa `url_server.py --http` at tiyaking pareho ang ini-print nitong
   `complete:` at `error: decline:` mga linya gaya ng Python client.

May 4 na JUnit test ang kumpletong halimbawang sagot, at `parity_check.py` nagpapatakbo ng 6 na senaryo
na naghahambing ng mga transcript ng Java at Python, linya por linya. May natitira pang isang puwang:
tinatanggap ng Java SDK 2.2.0 ang resultang walang `resultType` bilang `complete`, kahit mula ito sa isang
server noong 2026-07-28, at itinatala iyon ng isang parity test. Ang pagbubukas ng totoong browser ay
**HINDI PA NAPATUTUNAYAN**; gumagamit ang mga awtomatikong pagsusuri ng `--no-browser`.

## Ano ang pinapalitan nito

Gumagamit ang elicitation ng kasalukuyang
[pattern ng MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Hindi nito ginagawang inirerekomendang API ang mga hindi na ginagamit na payload ng Sampling o Roots.
Para sa pagbuo ng modelo, gamitin ang umiiral na
[mga direct-provider client](../03-llm-client/README.md) o
[direktang tumawag sa isang modelo (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Para sa konteksto, gamitin ang [mga argumentong dokumentong nasa allowlist](../17-stateless-core/README.md).
Tingnan ang [kung saan inilipat ang aralin 3.14](../14-sampling/README.md) at ang
[deprecated na registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Pinagmulan

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  at `src/mcp/server/mcpserver/tools/base.py`;
  [gabay ng MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  at `packages/server/src/server/requestStateCodec.ts`
  ([pinagmulan](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  at `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([pinagmulan](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Gumagamit ang URL mode ng mga naka-install na `mcp==2.3.0` uri `ElicitRequestURLParams` at
  `InputRequiredResult` (`mcp_types/_types.py`). Nagmumula ang kakayahan ng client sa
  mula sa `ClientSession` (`mcp/client/session.py`), na nagtatakda ng mga mode ng form at URL nang magkasama tuwing may itinakdang
  mode. `elicitation_callback` ay nakatakda.
- Espesipikasyon: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [mga kahilingang multi round-trip (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` mga panuntunan](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  at [talaan ng mga pagbabago](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Nasa [ulat ng migration](../../working/mcp-2026-07-28-migration.md).
Bumalik sa [landas ng pag-aaral ng module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->