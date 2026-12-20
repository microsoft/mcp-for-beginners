# Uporabniški vnos z večkratnim povratnim klicem

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabnika prosite, naj izbere slog opombe, ne da bi zadržali prvotno zahtevo orodja
odprto. Strežnik vrne `input_required`; odjemalec pridobi odločitev in
ponovi zahtevo z novim ID-jem zahteve. Orodje samo prikaže predogled besedila: ne pokliče
modela, ne shrani datoteke in ne izvede dejanja v resničnem svetu.

## Cilji učenja

- V zmožnostih odjemalca pri vsaki zahtevi oglašujte izbiranje prek obrazca.
- Prepoznajte `input_required`, `inputRequests`in zaščiteno `requestState`.
- Nespremenjeno odmevajte stanje z `inputResponses` in novim ID-jem JSON-RPC.
- Obravnavajte sprejem, zavrnitev, preklic, nepravilne odgovore in poteklo stanje.
- Nadaljevanje povežite s klicateljem in argumenti, ne da bi trdili, da preprečujete ponovitev
  ali uporabniški vnos obravnavali kot pooblastilo.
- Zavrnite `resultType` ki ga vaš odjemalec ne prepozna, namesto da bi ga obravnavali
  kot dokončanega.
- Zberite skrivnost z izbiranjem v načinu URL: prikažite točen cilj, prosite
  za soglasje, nikoli vnaprej ne pošiljajte zahtev in za rezultat ponovite prvotno zahtevo.

## Predpogoji

Dokončajte [lekcijo o odjemalcu](../02-client/README.md) in
[zahteve brez stanja](../17-stateless-core/README.md). Izberite izvedbo:

| Jezik | Izvajalno okolje | Zaklenjena različica SDK-ja | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rešitev v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modularni paketi 2.4.0; adapter Node 2.1.2 | [Rešitev v TypeScriptu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` in integracija ASP.NET Core 2.4.1 | [Rešitev za C# rešitev](solution/dotnet/README.md) |

Oblačni viri ali poverilnice modela niso potrebni. To so ciljne različice v
repozitoriju, ne najzgodnejše različice s podporo; glejte
[tabelo najnižjih podprtih različic](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java ima samo odjemalca za način URL; glejte
[Vajo za primerljivost (Java)](#parity-exercise-java). Rust tukaj ni implementiran;
njegova odsotnost ne pomeni, da funkcija v SDK-ju ni podprta.

## Zaženite izmenjavo in jo opazujte

Upoštevajte README za svoj jezik. Odjemalec privzeto zažene pravi strežnik STDIO.
Za HTTP zaženite strežnik z `--http`, nato odjemalcu posredujte
`--url http://127.0.0.1:8018/mcp` .

| Faza | Dejansko vedenje |
| --- | --- |
| Pred vnosom | Odjemalec pokliče `preview_note` z `topic: "MCP"` in metapodatki o zmožnosti izbiranja prek obrazca. |
| Potreben je vnos | Strežnik zaključi to zahtevo z `resultType: "input_required"`, to je `style` zahteva za vnos z metodo `elicitation/create`, in zaščitenim stanjem nadaljevanja. |
| Uporabnikova odločitev | Odjemalec vpraša za `brief`, `detailed`, `decline`, ali `cancel`. Neprepoznan vnos ne pomeni odobritve. Strežnik ne pošlje nobene zahteve odjemalcu. |
| Ponovni poskus | Odjemalec pokliče isto orodje z enakimi argumenti, novim ID-jem JSON-RPC, točnim `requestState`, in `inputResponses.style`. Vsi zahtevani metapodatki se pošljejo znova. |
| Dokončanje | Strežnik preveri stanje in odgovor, nato vrne `resultType: "complete"`. Sprejem `brief` vrne `brief note about MCP`; zavrnitev/in preklic vrneta rezultat z napako brez opombe. |

Python in TypeScript izrecno prikažeta oba klica. C# uporablja obravnavo izbiranja v svojem SDK-ju
in samodejni ponovni poskus; testi na ravni prenosa preverijo novi ID,
nespremenjeno stanje, argumente in odgovor za vnos, namesto da bi jih zgolj predpostavljali.

Zahteva za vnos prek obrazca brez te zmožnosti vrne `-32021`. Python in C#
to izrecno preverita pri vsakem klicu orodja. Pomožna funkcija za izbiranje v TypeScriptu to preveri
pri vračanju zahteve za vnos, vključno s ponovnim pozivom po manjkajočem odgovoru.
Za vrnitev že dokončanega predogleda ne zahteva izbiranja. Vsi trije
odjemalci SDK-ja tudi pri ponovnih poskusih še naprej oglašujejo zmožnost obrazca.

### Preverite `resultType` preden ukrepate

Osnovni [protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
določa tri pravila za rezultate:

- Rezultat **MORA** vsebovati `resultType`. Strežnik z revizijo 2026-07-28,
  ki tega ne vsebuje, je poslal neveljaven rezultat.
- Vrednost, `resultType` ki je odjemalec ne prepozna, **MORA** biti obravnavana kot
  neveljavna. Podprti nabor vključuje osnovne vrednosti, `complete` in
  `input_required`, ter vrednosti iz razširitev, oglaševanih prek
  zmožnosti. Ta odjemalec ne oglašuje nobene.
- Odjemalci **MORAJO** manjkajoči `resultType` obravnavati `complete` samo zaradi
  združljivosti za nazaj s strežniki starejših različic protokola, ki
  tega polja ne pošiljajo.

SDK za Python zavrne rezultat orodja brez `resultType` pri povezavi z različico 2026-07-28, vendar sprejme neznani niz, kot je
. Odjemalci Python `"mystery"`to vrzel odpravijo z majhnim
preverjanjem, ki sproži napako `known()` namesto da bi izpisali rezultat.
dokazuje oba primera pri `test_result_type.py` pravem strežniku.
Zaščitite stanje nadaljevanja

## Način HTTP uporablja javne identitete za učenje

> [!WARNING]
> in `Bearer local-alice` . To nista poverilnici za produkcijo: drug lokalni
> `Bearer local-bob`uporabnik se lahko izdaja za katero koli od njiju. Poslušalniki so vezani na povratno zanko, omejujejo Host
> in zavračajo glave brskalnika Origin. Ne izpostavljajte jih in ne vzpostavljajte tunela do njih.
> Strežnik izpelje identiteto na tej lokalni meji, nikoli iz

ali argumenta orodja. STDIO uporablja mejo procesa, `clientInfo`
produkcijske uvedbe pa potrebujejo neodvisno preverjene poverilnice in pooblastitev za vsak klic. `local-process`.
Izvedba
Zaščita stanja

| Python | z naključnim ključem, veljavnim samo za proces, potekom veljavnosti, vezavo na zahtevo SDK-ja in povratnim klicem za vezavo na klicatelja. |
| --- | --- |
| TypeScript | `RequestStateSecurity` z naključnim ključem in potekom veljavnosti; vezava klicatelja, metode in orodja je podpisana, vrednosti teme pa so zaščitene |
| ter preverjene ob ponovnem poskusu. Žeton je podpisan, | `createRequestStateCodec` ne pa šifriran/C/Zaščita podatkov ASP.NET Core, začasna in časovno omejena; zaščiteni klicatelj, metoda, orodje in tema se preverijo ob ponovnem poskusu. Ključi se ne shranijo v uporabniški profil. **Stanje poteče po desetih minutah. Testi nastavijo**. |
| na# | za preverjanje poteka brez dolgega čakanja. Vse izvedbe ob ponovnem zagonu izgubijo ključe. Resnična uvedba z več instancami potrebuje varno skupno rabo ključev in dosledno mejo identitete. |

Žetoni naj ostanejo za odjemalce neprosojni in vanje ne vstavljajte skrivnosti. Celovitost in `SAMPLE_STATE_TTL_SECONDS=1` potek veljavnosti ne zagotavljata, da je žeton mogoče uporabiti samo enkrat. Test namerno znova predvaja veljavno
nadaljevanje in prejme isti neškodljiv predogled. Orodje, ki spreminja stanje, bi
potrebovalo trajno idempotentnost, vezano na klicatelja, ali transakcijsko porabo enkratnega žetona.
Preverjanje vnosa in soglasje uporabnika ne nadomestita pooblastitve.

Preverite delovanje
V vsakem jeziku se izvede istih pet testov pri resničnem strežniku SDK-ja. Pokrivajo
oba prenosa, dejanske odjemalce SDK-ja, deklarirane zmožnosti, sprejem,
zavrnitev, preklic, neveljavne sloge, manjkajoče odgovore, nedovoljeno spreminjanje, spremembo klicatelja in teme,
potek veljavnosti ter varno ponovno predvajanje. Posredovalni zapisovalnik HTTP preveri novi ID ponovnega poskusa odjemalca SDK-ja in natančno odmevano stanje. Testi posredujejo določene odgovore samo odjemalcu, zagnanemu za test; običajni odjemalec čaka na uporabnikovo izbiro.

## Z Inspector 2.18.0 v sodobnem načinu odkrijte vsak strežnik in navedite

. Preverjanje z zabeleženo različico Inspector 2.17.0 je zajemalo
odkrivanje orodij,/ne pa interaktivnega dokončanja MRTR/
; za celotno izmenjavo vnosa uporabite odjemalca SDK-ja ali teste./Testi HTTP se začnejo šele, ko strežnik odgovori na resnično
zahtevo. Skupni
pomožni program do 20
sekund ponovno poskuša z naraščajočim čakanjem, nato pa odpove z zadnjo napako, zato počasnejši računalnik ne povzroči lažnega neuspeha. Strežniki začnejo poslušati tudi pred izpisom svojega URL-ja.

Vprašajte v brskalniku, ne da bi razkrili poverilnice `preview_note`.
Obrazec je podoben glasnemu odgovarjanju na vprašanje receptorja: receptor **sliši vaš odgovor in ga posreduje naprej. Način URL je podoben temu, da vas receptor napoti**, v zasebno kabino, ki pripada banki. PIN vnesete v kabini, receptor pa ga
nikoli ne sliši. Ko se vrnete, receptor znova vpraša banko, banka pa sporoči, ali ste končali.

V tem laboratoriju je receptor odjemalec MCP, kabina majhna stran, ki jo strežnik gosti na `server/discover`
, ponovni poziv pa pomeni ponovitev prvotnega klica `readiness.py` orodja. Orodje pred vrnitvijo izmišljenega
vremena potrebuje izmišljen ključ API-ja. Ključ nikoli ne doseže odjemalca, njegovih dnevnikov ali modela.
Ta del je implementiran samo v Pythonu.

## Izberite način obrazca ali URL

Način obrazca
Način URL
Strežnik pošlje
in
, polja pa ni

Oseba odgovori
V uporabniškem vmesniku odjemalca `127.0.0.1`Na strani strežnika v brskalniku
Odjemalec vrne `demo_forecast` z
, ali
samo soglasje

### , ali

| | ; vsebine ni (`preview_note`) | Kdo vidi odgovor (`demo_forecast`) |
| --- | --- | --- |
| Odjemalec, nato strežnik | `mode: "form"`, `message`Samo strežnik `requestedSchema` | `mode: "url"`, `message`Uporabite za `url`Neobčutljive izbire, na primer slog opombe |
| Gesla, ključe API, žetone za dostop, plačilne poverilnice | Izrecna privolitev odjemalca | prazen |
| objekt pomeni tudi obrazec | `accept` Strežniki `content`, `decline`NE SMEJO `cancel` | `accept` (uporabljati načina obrazca za zahtevanje gesel, ključev API, poverilnic za dostop,), `decline`žetonov ali plačilnih poverilnic, in `cancel`MORAJO |
| zanje uporabiti način URL | Izbiranje: model interakcije z uporabnikom | Obrazcu nikoli ne dodajte polja za geslo, niti za predstavitev. |
| Sledite izmenjavi | Izrecno omogočite | Odjemalec v vsaki zahtevi navede |
| v | `elicitation.form` (. Strežniki `elicitation` NE SMEJO) | `elicitation.url` |

> [!IMPORTANT]
> pošiljati načina, ki ga odjemalec ne podpira **zmožnostih** Brez
> , strežnik vrne napako **z** in ne ustvari povezave. Nadomestnega obrazca ni,
> ([ker skrivnosti ni dovoljeno zahtevati z načinom obrazca. SDK za Python oglašuje oba načina](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> vsakič, ko posredujete kateri koli

### , zato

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

1. **prekliče zahteve za obrazec, ki jih ne prikaže..** Neprosojno povežite zahtevo
   `{"elicitation": {"form": {}, "url": {}}}` Povezava se konča z naključnim 32-mestnim ID-jem. Ne vsebuje
   `_meta["io.modelcontextprotocol/clientCapabilities"]`uporabniškega imena, mesta ali ključa. Strežnik v svojem pomnilniku hrani lastnika in čas poteka ter vstavi isti ID v **, ki**
   ga zapečati, tako da ga
   ([odjemalec ne more prebrati ali spremeniti.](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Prosite za soglasje `url`Odjemalec prikaže, kateri strežnik sprašuje, razlog, `-32021` celoten URL in poudarjeno ime gostitelja, poleg tega pa opozorila za Punycode, besedilo
   `data.requiredCapabilities` pred
   in strani brez HTTPS. Samo
   odpre brskalnik; vsak drug `elicitation_callback`odgovor pomeni preklic. Odjemalec nikoli ne pridobi URL-ja ali njegovih metapodatkov. `url_client.py` Dokončajte zunaj sistema
   Stran sprejme ključ samo od iste osebe,
2. **ki je začela zahtevo, samo z lastnega izvora in samo enkrat..** Ponovite zahtevo, da dobite rezultat
   pomeni »soglašal sem«, ne pa »končal sem«.
   Odjemalec ponovi prvotni `requestState`z novim ID-jem JSON-RPC, `MCPServer` enakimi argumenti, natančnim
   in
3. **. Strežnik preveri svojo shrambo. Če stran še ni dokončana,.** strežnik vrne še en
   z isto povezavo, odjemalec pa ne
   prosi znova za soglasje `@`Zahteve v načinu URL `open` Revizija 2026-07-28 je odstranila
   in
4. **polje. Odjemalec izve rezultat tako, da ponovi prvotno.** zahtevo; strežniki, ki morajo povezati ponovne poskuse, vstavijo svoj identifikator v
   11. element dnevnika sprememb
5. **Ne čakajte na obvestilo o dokončanju..** `accept` za rezultat
   Uporabite Inspector 2.18.0 v sodobnem načinu za odkrivanje vsakega strežnika in izpis orodij `tools/call` Zabeleženo preverjanje Inspector 2.17.0 je zajemalo
   odkrivanje orodij `requestState`ne pa interaktivnega dokončanja MRTR; za celotno izmenjavo vnosa uporabite odjemalca SDK-ja ali teste. `inputResponses.connect`.
   pri resnični
   zahtevi. Skupni `input_required` pomožni program do 20 sekund
   ponovno poskuša z naraščajočim čakanjem in nato odpove z zadnjo napako, zato počasnejši računalnik ne povzroči lažnega neuspeha. Strežniki začnejo poslušati še pred izpisom svojega URL-ja.
   ([Vprašajte v brskalniku, ne da bi razkrili poverilnice](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Obrazec je kot odgovor receptorju na glas: receptor sliši vaš odgovor in ga posreduje naprej. Način URL pa je kot napotitev receptorja v zasebno kabino banke. PIN vnesete v kabini, receptor pa ga nikoli ne sliši. Ko se vrnete, receptor znova vpraša banko, banka pa sporoči, ali ste končali. `notifications/elicitation/complete` V tem laboratoriju je receptor odjemalec MCP, kabina majhna stran, ki jo strežnik gosti na
`elicitationId` , ponovni poziv pa pomeni ponovitev prvotnega klica orodja. Orodje pred vrnitvijo izmišljenega
vremena potrebuje izmišljeni ključ API-ja. Ključ nikoli ne doseže odjemalca, njegovih dnevnikov ali modela.
`requestState` ([Ta del je implementiran samo v Pythonu.](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Izberite način obrazca ali URL

### Zaženite laboratorijsko vajo z načinom URL

V `solution/python`, z okoljem iz
[rešitve v Pythonu](solution/python/README.md) aktivnim:

```powershell
python -W error url_client.py
```

Vnesite `open`. V privzetem brskalniku se odpre stran. Prijavite se kot `local-process`,
vnesite izmišljeni ključ, na primer `demo-key-12345` (8–64 črk, števk, vezajev ali
podčrtajev), in izberite **Poveži**. Vrnite se v terminal in pritisnite Enter.
Vrata in ID povezave se ob vsakem zagonu razlikujeta:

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

Če pritisnete Enter, preden končate, se prikaže druga
`input_required` vrstica in `The server says the browser step isn't finished yet.`
Znova zaženite in vnesite `decline` za prikaz jasnega neuspeha:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Uporabite `--no-browser` za izpis URL-ja namesto odprtja brskalnika. Za HTTP
zaženite `python -W error url_server.py --http` v enem terminalu in
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` v drugem.
Odjemalec pošlje `Bearer local-alice`, zato se na strani prijavite kot `local-alice`.
Te prijave za učenje so javne; prava stran uporablja lastno prijavo, na primer
sejo OpenID Connect.

### Kako laboratorijska vaja izpolnjuje varnostna pravila

Vsa pravila izhajajo s
[strani za pridobivanje podatkov](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
razen če je navedeno drugače.

| Pravilo | Moč | V tej laboratorijski vaji |
| --- | --- | --- |
| Prikažite, kateri strežnik zahteva informacije | Odjemalec **MUST** | Poziv poimenuje strežnik in njegov transport. |
| Ponudite jasni možnosti za zavrnitev in preklic | Odjemalec **MUST** | `decline` in `cancel` v pozivu; `cancel` med čakanjem. |
| Ne pridobivajte vnaprej URL-ja ali njegovih metapodatkov | Odjemalec **MUST NOT** | Odjemalec se nikoli ne poveže s stranjo; testi štejejo vse zahteve do strani. |
| URL-ja ne odpirajte brez izrecnega soglasja | Odjemalec **MUST NOT** | Samo `open` odpre brskalnik. |
| Pred soglasjem prikažite celoten URL | Odjemalec **MUST** | `Full URL:` vrstica z ubežnimi ne-ASCII znaki. |
| Poudarite domeno; opozorite na Punycode | Odjemalec **SHOULD** | `Destination: >>> host <<<` in opozorila. |
| Odprite URL, da odjemalec in model ne moreta videti vsebine ali vnosa | Odjemalec **MUST** | Odpre ga sistemski brskalnik; odjemalec strani nikoli ne prebere. |
| V URL-ju ne sme biti podatkov končnega uporabnika ali vnaprej overjenega dostopa | Strežnik **MUST NOT** | Povezava vsebuje samo naključni ID; stran še vedno zahteva prijavo. |
| Uporabnik, ki dokonča korak, je isti uporabnik, ki ga je začel | Strežnik **MUST** | Prijava na strani se mora ujemati s klicateljem, ki je ustvaril povezavo. |
| Povežite pridobivanje podatkov z identiteto odjemalca in uporabnika | Strežnik **MUST** | Povezava in zapečateni `requestState` sta povezana s klicateljem. |
| Poverilnice ne potujejo prek odjemalca; strežnik jih odjemalcu ne pošlje | **MUST** ([razdelek o potekih OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Rezultat orodja pove samo, da je ključ ostal na strežniku. |
| Obravnavajte zavrnitev in preklic | Strežnik **MUST** | Strežnik zavrže povezavo in vrne rezultat z napako. |
| Zunaj razvojnega okolja uporabljajte HTTPS | Strežnik **SHOULD** | HTTP z zanko povratne zanke je namenjen samo tej laboratorijski vaji. |

Te odločitve so vaja, ne pravila protokola: vsaka povezava deluje enkrat in
poteče skupaj s stanjem zahteve po desetih minutah, stran pa preveri `Host`
in `Origin` ter pošlje `no-store` in restriktivni pravilnik Content Security Policy.
Način URL vzpostavi povezavo s storitvijo tretje osebe; ne gre za prijavo v strežnik MCP.
Strežniki **MUST NOT** se pri avtorizaciji uporabnikov ne smejo zanašati na način URL.

### Preverjanje načina URL

V `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Pričakujte `Ran 27 tests` in `OK`. Testi odgovor pridobijo od osebe prek vstavljenih
povratnih klicev in se obnašajo kot brskalnik z lokalnim odjemalcem HTTP, zato se
ne odpre pravi brskalnik.

| Kaj je dokazano | Testi v `test_url_mode.py` razen kjer je navedeno drugače |
| --- | --- |
| Lokalna privolitev | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Natančen cilj in soglasje | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Brez vnaprejšnjega pridobivanja | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Neprosojno povezovanje | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Skrivnost ostane zunaj odjemalca | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Ponovni poskus za izid; brez `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Obrazec ali URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Zavrnitev pomeni jasen neuspeh | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Isti uporabnik začne in dokonča | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Neznani `resultType` ni veljaven | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Vaja za enakovrednost (Java)

Prenesite odjemalca z načinom URL v sodobni API SDK-ja za Javo
(`io.modelcontextprotocol.modern`). Rešitev s primerom je v
[odjemalcu za način URL v Javi](solution/java/README.md). Gre samo za odjemalca; komunicira
s Pythonom `url_server.py`.

1. V vsaki zahtevi oglašujte `elicitation.url` v zmožnostih odjemalca.
2. Ko orodje vrne `input_required` z zahtevo za način URL, izpišite
   ime strežnika, celoten URL in gostitelja, nato preberite `open`, `decline`, ali
   `cancel`.
3. URL odprite šele po `open`, tako da ga `java.awt.Desktop.browse` ali pa ga
   izpišete. Odjemalec mu ne sme poslati nobene zahteve HTTP.
4. Ponovite prvotni `tools/call` z novim ID-jem zahteve, enakimi
   argumenti, natančnim `requestState`, in `inputResponses.connect`.
5. Zavrnite vse `resultType` razen `complete` ali `input_required`.
6. Usmerite ga na `url_server.py --http` in preverite, ali izpiše enake vrstice
   `complete:` in `error: decline:` kot odjemalec v Pythonu.

Rešitev s primerom vsebuje 4 teste JUnit, `parity_check.py` pa izvede 6 scenarijev
ki vrstico za vrstico primerjajo prepise v Javi in Pythonu. Ostaja ena vrzel:
Java SDK 2.2.0 sprejme rezultat brez `resultType` kot `complete`, tudi s strežnika
2026-07-28, in test enakovrednosti to zabeleži. Odpiranje pravega brskalnika je
**NEPREVERJENO**; samodejni pregledi uporabljajo `--no-browser`.

## Kaj to nadomešča

Pridobivanje podatkov uporablja trenutni vzorec
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Zastarelih vsebin Sampling ali Roots ne spremeni v priporočene API-je.
Za generiranje modela uporabite obstoječe
[odjemalce neposrednih ponudnikov](../03-llm-client/README.md) ali
[neposredno pokličite model (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Za kontekst uporabite [argumente dokumentov z dovoljenim seznamom](../17-stateless-core/README.md).
Glejte [kamor se je preselila lekcija 3.14](../14-sampling/README.md) in
[zastareli register](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Izvor virov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  in `src/mcp/server/mcpserver/tools/base.py`;
  [vodnik MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  in `packages/server/src/server/requestStateCodec.ts`
  ([vir](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  in `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([vir](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Način URL uporablja nameščene `mcp==2.3.0` tipe `ElicitRequestURLParams` in
  `InputRequiredResult` (`mcp_types/_types.py`). Zmožnost odjemalca izvira
  iz `ClientSession` (`mcp/client/session.py`), ki skupaj določata načina obrazca in URL
  vsakič, ko je nastavljena `elicitation_callback` .
- Specifikacija: [pridobivanje podatkov](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [zahteve z več povratnimi potovanji (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` pravila](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  in [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Zabeleženi zagoni in omejitve so v [poročilu o migraciji](../../working/mcp-2026-07-28-migration.md).
Vrnite se na [učno pot modula](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->