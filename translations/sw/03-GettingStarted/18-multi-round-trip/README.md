# Ingizo la mtumiaji la safari nyingi

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mwombe mtumiaji achague mtindo wa dokezo bila kuweka ombi la awali la zana
likiwa `input_required`; mteja hupata uamuzi na
hujaribu tena kwa kitambulisho kipya cha ombi. Zana huonyesha tu hakikisho la maandishi: haiiti
modeli, haihifadhi faili, wala kutekeleza kitendo halisi.

## Malengo ya kujifunza

- Tangaza uwezo wa kuomba ingizo kwa fomu katika uwezo wa mteja wa kila ombi.
- Tambua `input_required`, `inputRequests`, na zilizolindwa `requestState`.
- Rudisha hali bila mabadiliko ukitumia `inputResponses` na kitambulisho kipya cha JSON-RPC.
- Shughulikia kukubali, kukataa, kughairi, majibu yasiyo sahihi, na hali iliyoisha muda wake.
- Funga mwendelezo kwa mpigaji na hoja zake bila kudai kuzuia
  kurudiwa au kuchukulia ingizo la mtumiaji kama idhini.
- Kataa `resultType` ambayo mteja wako haitambui badala ya kuichukulia
  kuwa imekamilika.
- Pata siri kwa kutumia ombi la ingizo la hali ya URL: onyesha anwani halisi, omba
  ridhaa, usiwahi kuipakia mapema, na ujaribu tena ombi la awali ili kupata matokeo.

## Mahitaji ya awali

Kamilisha [somo la mteja](../02-client/README.md) na
[maombi yasiyo na hali](../17-stateless-core/README.md). Chagua utekelezaji:

| Lugha | Mazingira ya utekelezaji | Toleo mahususi la SDK | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Vifurushi vya moduli 2.4.0; adapta ya Node 2.1.2 | [Suluhisho la TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` na muunganisho wa ASP.NET Core 2.4.1 | [C# suluhisho](solution/dotnet/README.md) |

Hakuna rasilimali za wingu au vitambulisho vya modeli vinavyohitajika. Hizi ni matoleo
lengwa yaliyowekwa kwenye hazina, si matoleo ya awali kabisa yanayounga mkono; tazama
[jedwali la viwango vya chini vya usaidizi](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java ina mteja wa hali ya URL pekee; tazama
[Zoezi la ulinganifu (Java)](#parity-exercise-java). Rust haijatekelezwa hapa;
kutokuwepo kwake hakumaanishi kuwa SDK haina kipengele hicho.

## Endesha na uangalie ubadilishanaji

Fuata README ya lugha yako. Kwa chaguomsingi, mteja huanzisha seva halisi ya STDIO.
Kwa HTTP, anzisha seva kwa kutumia `--http`, kisha mpitishe
`--url http://127.0.0.1:8018/mcp` kwa mteja.

| Hatua | Tabia halisi |
| --- | --- |
| Kabla ya ingizo | Mteja huita `preview_note` kwa kutumia `topic: "MCP"` na metadata ya uwezo wa kuomba ingizo kwa fomu. |
| Ingizo linahitajika | Seva hukamilisha ombi hilo kwa `resultType: "input_required"`, ombi la `style` ingizo ambalo mbinu yake ni `elicitation/create`, na hali ya mwendelezo iliyolindwa. |
| Uamuzi wa mtumiaji | Mteja huuliza kuhusu `brief`, `detailed`, `decline`, au `cancel`. Ingizo lisilotambuliwa si idhini. Hakuna ombi linalotumwa kutoka seva kwenda kwa mteja. |
| Jaribu tena | Mteja huita zana ileile kwa hoja zilezile, kitambulisho kipya cha JSON-RPC, `requestState`halisi, na `inputResponses.style`. Metadata yote inayohitajika hutumwa tena. |
| Ukamilishaji | Seva huthibitisha hali na jibu, kisha hurejesha `resultType: "complete"`. Kukubali `brief` hutoa `brief note about MCP`; kukataa/au kughairi hutoa matokeo ya hitilafu bila dokezo. |

Python na TypeScript huonyesha miito hiyo miwili wazi. C# hutumia
kishikio cha ombi la ingizo cha SDK yake na jaribio tena la kiotomatiki; majaribio ya waya huthibitisha kitambulisho chake kipya,
hali isiyobadilika, hoja, na jibu la ingizo badala ya kuvichukulia kuwa vipo.

Kuomba ingizo la fomu bila uwezo huo hurejesha `-32021`. Python na C#
hukikagua wazi katika kila mwito wa zana. Kisaidizi cha ombi la ingizo cha TypeScript hukikagua
kinaporejesha ombi la ingizo, pamoja na kuuliza tena baada ya jibu kukosekana.
Hakihitaji ombi la ingizo ili kurejesha hakikisho ambalo tayari limekamilika. Wateja wote watatu wa
SDK huendelea kutangaza uwezo wa fomu kwenye majaribio yao mapya.

### Kagua `resultType` kabla ya kutenda

Itifaki ya [msingi](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
inaweka kanuni tatu za matokeo:

- Matokeo **LAZIMA** yawe na `resultType`. Seva inayotumia marekebisho ya 2026-07-28
  ambayo haijumuishi kipengele hiki imetuma matokeo yasiyo halali.
- Thamani `resultType` ambayo mteja haitambui **LAZIMA** ichukuliwe kuwa
  si halali. Seti inayoungwa mkono ni thamani kuu, `complete` na
  `input_required`, pamoja na thamani kutoka kwa viendelezi vilivyotangazwa kupitia
  uwezo. Mteja huyu hautangazi chochote.
- Wateja **LAZIMA** wachukulie kutokuwepo kwa `resultType` kuwa `complete` kunakokubalika kwa
  uana-kazi wa nyuma na seva zinazotumia marekebisho ya awali ya itifaki, ambazo
  hazitumii sehemu hii.

SDK ya Python hukataa matokeo ya zana yasiyo na `resultType` kwenye muunganisho wa 2026-07-28,
lakini hukubali mfuatano usiojulikana kama `"mystery"`. Wateja wa Python
huziba pengo hilo kwa `known()` ukaguzi mdogo unaotoa hitilafu
badala ya kuchapisha matokeo. `test_result_type.py` huthibitisha hali zote mbili dhidi ya
seva halisi.

## Linda hali ya mwendelezo

> [!WARNING]
> Hali ya HTTP hutumia utambulisho wa mafunzo unaoweza kufikiwa na umma `Bearer local-alice` na
> `Bearer local-bob`. Hizi si njia za uthibitishaji za uzalishaji: mtumiaji mwingine wa ndani
> anaweza kuiga mojawapo. Wasikilizaji hufungamana na loopback, huzuia Host,
> na hukataa vichwa vya Origin vya kivinjari. Usivifichue wala kuvipitisha kupitia handaki.

Seva hupata utambulisho kwenye mpaka huu wa ndani, kamwe si kutoka kwa `clientInfo`
au hoja ya zana. STDIO hutumia mpaka wa mchakato na `local-process`.
Matumizi ya uzalishaji yanahitaji vitambulisho vilivyothibitishwa kivyake na
uidhinishaji kwa kila mwito.

| Utekelezaji | Ulinzi wa hali |
| --- | --- |
| Python | `RequestStateSecurity` hutumia ufunguo nasibu wa ndani ya mchakato, muda wa kuisha, uunganishaji wa ombi wa SDK, na chaguo la kukokotoa la kufunga mpigaji. |
| TypeScript | `createRequestStateCodec` hutumia ufunguo nasibu na muda wa kuisha; saini hufunga mbinu/na mpigaji pamoja na thamani za mada za zana zilizolindwa/zinazokaguliwa wakati wa kujaribu tena. Tokeni imesainiwa, **haijasimbwa kwa njia fiche**. |
| C# | hutumia ulinzi wa data wa muda wa ASP.NET Core; mpigaji, mbinu, zana na mada zilizolindwa hukaguliwa wakati wa kujaribu tena. Hakuna funguo zinazoandikwa kwenye wasifu wa mtumiaji. |

Hali huisha baada ya dakika kumi. Majaribio huweka `SAMPLE_STATE_TTL_SECONDS=1` kuwa
ili kujaribu kuisha kwa muda bila kusubiri muda mrefu. Utekelezaji wote hupoteza funguo zake unapowashwa upya.
Utekelezaji halisi wa seva nyingi unahitaji funguo zinazoshirikiwa kwa usalama na
mpaka thabiti wa utambulisho.

Weka tokeni zisizoeleweka kwa wateja na usiweke siri ndani yake. Uadilifu na
kuisha kwa muda havifanyi tokeni itumike mara moja tu. Jaribio hurudia mwendelezo halali kwa makusudi
na kupata hakikisho lilelile lisilo na madhara. Zana inayobadilisha hali ingehitaji
utaratibu endelevu wa kuzuia marudio unaofungwa kwa mpigaji au matumizi ya nonce ya shughuli moja.
Uthibitishaji wa ingizo na ridhaa ya mtumiaji havichukui nafasi ya uidhinishaji.

## Thibitisha tabia

Kila lugha huendesha majaribio yale yale matano dhidi ya seva yake halisi ya SDK. Yanahusu
vyombo vyote viwili vya usafirishaji, wateja halisi wa SDK, uwezo uliotangazwa, kukubali/kukataa/
kughairi, mitindo batili, majibu yaliyokosekana, kuchezea data, mabadiliko ya mpigaji/na mada,
kuisha kwa muda, na kurudia kwa usalama. Rekoda ya HTTP inayopitisha maombi hukagua
kitambulisho kipya cha jaribio la mteja la SDK na mwangwi halisi wa hali. Majaribio hutoa majibu bainifu
kwa mteja aliyeanzishwa na jaribio pekee; mteja wa kawaida husubiri chaguo la mtumiaji.

Tumia Inspector 2.18.0 katika hali ya kisasa ili kugundua kila seva na kuorodhesha `preview_note`.
Ukaguzi uliorekodiwa wa Inspector 2.17.0 ulihusu **ugunduzi wa zana**, si ukamilishaji wa MRTR unaoingiliana
; tumia mteja wa SDK au majaribio kwa ubadilishanaji kamili wa ingizo.

Majaribio ya HTTP huanza tu baada ya seva kujibu `server/discover`
ombi halisi. Kisaidizi cha pamoja `readiness.py` hujaribu tena kwa vipindi vinavyoongezeka kwa hadi sekunde 20
kisha hushindwa kwa hitilafu ya mwisho, ili mashine ya polepole isisababishe
hitilafu ya uongo. Seva pia huanza kusikiliza kabla ya kuchapisha URL yake.

## Uliza kwenye kivinjari bila kufichua vitambulisho

Fomu ni kama kumjibu mhudumu wa mapokezi kwa sauti: mhudumu
husikia jibu lako na kulipeleka. Hali ya URL ni kama mhudumu kukuonyesha
kibanda cha faragha cha benki. Unaandika PIN yako ndani ya
kibanda hicho, na mhudumu haisikii kamwe. Unaporudi,
mhudumu huiuliza benki tena, nayo benki husema kama umemaliza.

Katika maabara hii, mhudumu ni mteja wa MCP, kibanda ni ukurasa mdogo ambao
seva huandaa kwenye `127.0.0.1`, na kuuliza tena ni kujaribu upya mwito wa zana
wa awali. Zana `demo_forecast` inahitaji ufunguo bandia wa API kabla ya kurejesha
utabiri bandia. Ufunguo haufiki kwa mteja, kumbukumbu zake, wala modeli.
Sehemu hii imetekelezwa kwa Python pekee.

### Chagua hali ya fomu au hali ya URL

| | Hali ya fomu (`preview_note`) | Hali ya URL (`demo_forecast`) |
| --- | --- | --- |
| Seva hutuma | `mode: "form"`, `message`, na `requestedSchema` | `mode: "url"`, `message`, na `url`; hakuna sehemu za kujaza |
| Mtu hujibu | Katika kiolesura cha mteja | Kwenye ukurasa wa seva, katika kivinjari |
| Mteja hurudisha | `accept` pamoja na `content`, `decline`, au `cancel` | `accept` (ridhaa pekee), `decline`, au `cancel`; hakuna maudhui |
| Nani huona jibu | Mteja, kisha seva | Seva pekee |
| Tumia kwa | Chaguo zisizo nyeti, kama mtindo wa dokezo | Nenosiri, funguo za API, tokeni za ufikiaji, vitambulisho vya malipo |
| Kukubali kwa mteja | `elicitation.form` (kitu tupu `elicitation` pia humaanisha fomu) | `elicitation.url` |

> [!IMPORTANT]
> Seva **HAZIRUHUSIWI** kutumia hali ya fomu kuomba nywila, funguo za API, tokeni za ufikiaji,
> au vitambulisho vya malipo, na **LAZIMA** zitumie hali ya URL kwa ajili yake
> ([Uombaji wa ingizo: muundo wa mwingiliano wa mtumiaji](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Usiwahi kuongeza sehemu ya nenosiri kwenye fomu, hata kwa onyesho.

### Fuata ubadilishanaji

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

1. **Kubali kushiriki uwezo.** Mteja hutangaza
   `{"elicitation": {"form": {}, "url": {}}}` katika
   `_meta["io.modelcontextprotocol/clientCapabilities"]`ya kila ombi. Seva **HAZIRUHUSIWI**
   kutuma hali ambayo mteja haiungi mkono
   ([uwezo](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Bila `url`, seva hurejesha hitilafu `-32021` yenye
   `data.requiredCapabilities` na haiundi kiungo. Hakuna mbadala wa fomu,
   kwa sababu siri haiwezi kutumia hali ya fomu. SDK ya Python hutangaza hali zote mbili
   unapopitisha `elicitation_callback`yoyote, kwa hiyo `url_client.py` hughairi maombi ya fomu
   ambayo haiwezi kuonyesha.
2. **Unganisha bila kufichua taarifa.** Kiungo huishia kwa kitambulisho cha nasibu chenye vibambo 32. Hakina
   jina la mtumiaji, jiji, wala ufunguo. Seva huhifadhi mmiliki na muda wa kuisha kwenye kumbukumbu yake
   na huweka kitambulisho hicho hicho ndani ya `requestState`, ambayo `MCPServer` hukifunga kwa usalama ili
   mteja asiweze kukisoma au kukibadilisha.
3. **Omba ridhaa.** Mteja huonyesha seva inayoomba, sababu,
   URL kamili, na mwenyeji aliyeangaziwa, pamoja na maonyo kuhusu Punycode, maandishi
   kabla ya `@`, na kurasa zisizo za HTTPS. Ni `open` pekee hufungua kivinjari; jibu lingine lolote
   huashiria kughairi. Mteja haipakii URL wala metadata yake kamwe.
4. **Kamilisha nje ya mfumo.** Ukurasa hukubali ufunguo kutoka kwa mtu yuleyule tu
   aliyeanzisha ombi, kutoka kwenye asili yake pekee, na mara moja tu.
5. **Jaribu tena ili kupata matokeo.** `accept` humaanisha “Nimeridhia,” si “Nimemaliza.”
   Mteja hujaribu tena `tools/call` ya awali kwa kitambulisho kipya cha JSON-RPC,
   hoja zilezile, `requestState`halisi, na `inputResponses.connect`.
   Seva hukagua hifadhi yake yenyewe. Ikiwa ukurasa haujakamilika, seva
   hurejesha ombi jingine la `input_required` lenye kiungo kilekile, na mteja
   hauombi tena ridhaa
   ([Maombi ya hali ya URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Marekebisho ya 2026-07-28 yaliondoa `notifications/elicitation/complete` na sehemu ya
`elicitationId` . Mteja hujua matokeo kwa kujaribu tena ombi la awali
, na seva zinazohitaji kuoanisha majaribio huweka kitambulisho chao wenyewe ndani ya
`requestState` ([kipengee cha 11 cha kumbukumbu ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Usisubiri arifa ya kukamilika.

### Endesha maabara ya hali ya URL

Katika `solution/python`, mazingira kutoka kwenye
[suluhisho la Python](solution/python/README.md) yakiwa hai:

```powershell
python -W error url_client.py
```

Andika `open`. Kivinjari chako chaguomsingi kitafungua ukurasa. Ingia kama `local-process`,
weka ufunguo wa kubuni, kama vile `demo-key-12345` (herufi, tarakimu, vistari, au
mistari ya chini), kisha uchague **Unganisha**. Rudi kwenye terminali na ubonyeze Enter.
Nambari ya porti na kitambulisho cha kiungo hubadilika kila unapoiendesha:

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

Ukibonyeza Enter kabla hujamaliza, utaona mstari wa pili
`input_required` na `The server says the browser step isn't finished yet.`
Iendeshe tena na uandike `decline` ili uone matokeo yasiyo ya mafanikio yaliyo wazi:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Tumia `--no-browser` kuchapisha URL badala ya kufungua kivinjari. Kwa HTTP,
endesha `python -W error url_server.py --http` kwenye terminali moja na
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` kwenye nyingine.
Mteja hutuma `Bearer local-alice`, kwa hiyo ingia kwenye ukurasa kama `local-alice`.
Kuingia huku kwa mafunzo ni kwa umma; ukurasa halisi hutumia njia yake ya kuingia, kama vile
kipindi cha OpenID Connect.

### Jinsi maabara inavyotimiza kanuni za usalama

Kanuni zote zinatoka kwenye
[ukurasa wa uchunguzi wa mahitaji](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
isipokuwa pale ilipoelezwa vinginevyo.

| Kanuni | Nguvu | Katika maabara hii |
| --- | --- | --- |
| Onyesha ni seva ipi inayoomba taarifa | Mteja **MUST** | Kidokezo kinataja seva na usafirishaji wake. |
| Toa chaguo zilizo wazi za kukataa na kughairi | Mteja **MUST** | `decline` na `cancel` kwenye kidokezo; `cancel` wakati wa kusubiri. |
| Usitafute URL au metadata yake mapema | Mteja **MUST NOT** | Mteja hauunganishi kamwe kwenye ukurasa; majaribio huhesabu kila ombi la ukurasa. |
| Usifungue URL bila idhini ya wazi | Mteja **MUST NOT** | Ni `open` pekee inayofungua kivinjari. |
| Onyesha URL kamili kabla ya kupata idhini | Mteja **MUST** | `Full URL:` mstari, ukiwa na herufi zisizo za ASCII zilizowasilishwa kwa misimbo. |
| Angazia kikoa; onya kuhusu Punycode | Mteja **SHOULD** | `Destination: >>> host <<<` na maonyo. |
| Fungua URL ili mteja na modeli wasione maudhui au ingizo | Mteja **MUST** | Kivinjari cha mfumo ndicho kinachoifungua; mteja hausomi kamwe ukurasa. |
| Usiweke data ya mtumiaji wa mwisho au ufikiaji ulioidhinishwa awali kwenye URL | Seva **MUST NOT** | Kiungo kina kitambulisho nasibu pekee; bado ukurasa unahitaji kuingia. |
| Mtumiaji anayekamilisha hatua ndiye aliyeianzisha | Seva **MUST** | Kuingia kwa ukurasa lazima kuendane na mpigaji aliyeunda kiungo. |
| Funga elicitation kwenye utambulisho wa mteja na mtumiaji | Seva **MUST** | Kiungo na `requestState` iliyofungwa vimefungamanishwa na mpigaji. |
| Vitambulisho havipiti kupitia kwa mteja; seva haivitumii kwa mteja | **MUST** ([sehemu ya mtiririko wa OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Matokeo ya zana husema tu kwamba ufunguo ulibaki kwenye seva. |
| Shughulikia kukataa na kughairi | Seva **MUST** | Seva hutupa kiungo na kurudisha matokeo ya hitilafu. |
| Tumia HTTPS nje ya mazingira ya usanidi | Seva **SHOULD** | HTTP ya loopback ni ya maabara hii pekee. |

Chaguo hizi ni mazoezi, si kanuni za itifaki: kila kiungo hufanya kazi mara moja na
huisha pamoja na hali ya ombi baada ya dakika kumi, na ukurasa hukagua `Host`
na `Origin` na hutuma `no-store` pamoja na Sera ya Usalama wa Maudhui yenye vizuizi.
Hali ya URL huunganisha huduma ya mhusika mwingine; si kuingia kwenye seva ya MCP.
Seva **MUST NOT** kutegemea hali ya URL ili kuwaidhinisha watumiaji kwa niaba yake yenyewe.

### Thibitisha hali ya URL

Katika `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Tarajia `Ran 27 tests` na `OK`. Majaribio hujibu kwa niaba ya mtu kupitia callbacks zilizodungwa
na hufanya kazi kama kivinjari kwa kutumia mteja wa HTTP wa ndani, kwa hiyo hakuna kivinjari halisi
kinachofunguka.

| Kilichothibitishwa | Majaribio katika `test_url_mode.py` isipokuwa pale ilipoelezwa vinginevyo |
| --- | --- |
| Kuwasha kwa hiari katika mazingira ya ndani | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Mahali hususa pa kwenda na idhini | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Hakuna utafutaji wa mapema | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Ulinganishaji fiche | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Siri hubaki nje ya mteja | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Jaribu tena ili kupata matokeo; hakuna `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Fomu dhidi ya URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Kukataa kunatoa matokeo yaliyo wazi yasiyo ya mafanikio | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Mtumiaji yuleyule ndiye anayeanza na kumaliza | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Isiyojulikana `resultType` si halali | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Zoezi la ulinganifu (Java)

Hamisha mteja wa hali ya URL kwenye API ya kisasa ya SDK ya Java
(`io.modelcontextprotocol.modern`). Jibu lililofanyiwa kazi limo kwenye
[mteja wa hali ya URL wa Java](solution/java/README.md). Ni mteja pekee; huwasiliana
na Python `url_server.py`.

1. Tangaza `elicitation.url` katika uwezo wa mteja wa kila ombi.
2. Zana inaporudisha `input_required` pamoja na ombi la hali ya URL, chapisha
   jina la seva, URL kamili na hosti, kisha usome `open`, `decline`, au
   `cancel`.
3. Fungua URL tu baada ya `open`, kwa kutumia `java.awt.Desktop.browse` au kwa
   kuichapisha. Usitume ombi lolote la HTTP kwake kutoka kwa mteja.
4. Jaribu tena `tools/call` ya awali kwa kitambulisho kipya cha ombi,
   hoja zilezile, na ileile `requestState`, na `inputResponses.connect`.
5. Kataa yoyote `resultType` isiyo `complete` au `input_required`.
6. Elekeza kwenye `url_server.py --http` na uhakikishe kwamba inachapisha zilezile
   `complete:` na `error: decline:` mistari kama mteja wa Python.

Jibu lililofanyiwa kazi lina majaribio 4 ya JUnit, na `parity_check.py` huendesha hali 6
zinazolinganisha nakala za mazungumzo za Java na Python mstari kwa mstari. Pengo moja limesalia:
Java SDK 2.2.0 hukubali matokeo yasiyo na `resultType` kama `complete`, hata kutoka kwa seva ya
ya tarehe 2026-07-28, na jaribio la ulinganifu hurekodi hilo. Kufungua kivinjari halisi
**HAKUTHIBITISHWA**; ukaguzi wa kiotomatiki hutumia `--no-browser`.

## Kinachobadilishwa na hili

Elicitation hutumia ya sasa
[muundo wa MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Haibadilishi payload za Sampling au Roots zilizopitwa na wakati kuwa API zinazopendekezwa.
Kwa uzalishaji wa modeli, tumia zilizopo
[mifumo ya moja kwa moja ya watoa huduma](../03-llm-client/README.md) au
[ita modeli moja kwa moja (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Kwa muktadha, tumia [hoja za hati zilizoorodheshwa kuruhusiwa](../17-stateless-core/README.md).
Tazama [ambapo somo la 3.14 lilihamisha](../14-sampling/README.md) na
[sajili iliyopitwa na wakati](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Asili ya vyanzo

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  na `src/mcp/server/mcpserver/tools/base.py`;
  [mwongozo wa MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  na `packages/server/src/server/requestStateCodec.ts`
  ([chanzo](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  na `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([chanzo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Hali ya URL hutumia `mcp==2.3.0` aina `ElicitRequestURLParams` zilizosakinishwa
  `InputRequiredResult` (`mcp_types/_types.py`). Uwezo wa mteja unatoka
  kwenye `ClientSession` (`mcp/client/session.py`), ambayo hutangaza hali za fomu na URL kwa pamoja wakati wowote
  ikiwa `elicitation_callback` imewekwa.
- Vipimo: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [maombi ya mizunguko mingi (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` kanuni](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  na [rekodi ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Uendeshaji uliorekodiwa na vizuizi vimeelezwa katika [ripoti ya uhamishaji](../../working/mcp-2026-07-28-migration.md).
Rudi kwenye [mkondo wa kujifunza wa moduli](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->