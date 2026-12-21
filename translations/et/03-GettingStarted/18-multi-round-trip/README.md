# Mitme edasi-tagasi vooruga kasutajasisend

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paluge kasutajal valida märkme stiil, ilma et algne tööriistapäring oleks
avatud. Server tagastab `input_required`; klient saab otsuse ja
proovib uuesti uue päringu-ID-ga. Tööriist kuvab ainult teksti eelvaadet: see ei kutsu
mudelit, salvesta faili ega tee midagi päriselus.

## Õpieesmärgid

- Teatage vormi kaudu kasutajalt teabe küsimise võimalusest iga päringu kliendi võimekustes.
- Tundke ära `input_required`, `inputRequests`ja kaitstud `requestState`.
- Kajastage olek muutmata kujul koos `inputResponses` ja uue JSON-RPC ID-ga.
- Käsitlege nõustumist, keeldumist, tühistamist, vigaseid vastuseid ja aegunud olekut.
- Siduge jätkamine päringu esitaja ja argumentidega, väitmata, et see takistab korduskasutust
  või käsitleb kasutajasisendit autoriseerimisena.
- Lükake tagasi `resultType` mida teie klient ei tunne, selle asemel et käsitleda seda
  lõplikuna.
- Küsige saladust URL-režiimis: näidake täpset sihtkohta, küsige nõusolekut, ärge kunagi eellaadige ning proovige tulemuse saamiseks algset päringut uuesti.
  ja proovige tulemuse saamiseks algset päringut uuesti.

## Eeltingimused

Läbige [kliendi õppetund](../02-client/README.md) ja
[olekuta päringud](../17-stateless-core/README.md). Valige teostus:

| Keel | Käituskeskkond | Fikseeritud SDK versioon | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulaarsed paketid 2.4.0; Node'i adapter 2.1.2 | [TypeScripti lahendus](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ja ASP.NET Core'i integratsioon 2.4.1 | [C# lahendus](solution/dotnet/README.md) |

Pilveressursse ega mudeli mandaate pole vaja. Need on hoidla sihtversioonid,
mitte varaseimad toetatud versioonid; vaadake
[toe alampiiride tabelit](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java jaoks on olemas ainult URL-režiimi klient; vaadake
[pariteediharjutust (Java)](#parity-exercise-java). Rusti siin ei rakendata;
selle puudumine ei tõenda, et SDK-l oleks funktsioonipiirang.

## Käivitage ja jälgige suhtlust

Järgige oma keele README-faili. Vaikimisi käivitab klient päris STDIO-serveri.
HTTP kasutamiseks käivitage server käsuga `--http`ning edastage kliendile
`--url http://127.0.0.1:8018/mcp` .

| Etapp | Tegelik käitumine |
| --- | --- |
| Enne sisendit | Klient kutsub `preview_note` koos `topic: "MCP"` ja vormipõhise teabe küsimise võimekuse metaandmetega. |
| Sisend on vajalik | Server lõpetab selle päringu, tagastades `resultType: "input_required"`, mis on `style` sisendipäring meetodiga `elicitation/create`ja kaitstud jätkuolekuga. |
| Kasutaja otsus | Klient küsib `brief`, `detailed`, `decline`või `cancel`. Tundmatu sisend ei tähenda nõustumist. Server ei saada kliendile päringut. |
| Uuesti proovimine | Klient kutsub sama tööriista samade argumentidega, kasutades uut JSON-RPC ID-d, täpset `requestState`ja `inputResponses.style`. Kogu nõutav metaandmestik saadetakse uuesti. |
| Lõpetamine | Server valideerib oleku ja vastuse ning tagastab `resultType: "complete"`. Nõustumise korral `brief` saadakse `brief note about MCP`; keeldumise või/tühistamise korral tagastatakse veatulemus ilma märkmeta. |

Python ja TypeScript näitavad mõlemat kutset selgesõnaliselt. C# kasutab oma SDK
teabe küsimise töötlejat ja automaatset korduskatset; juhtmetaseme testid kontrollivad uut ID-d,
muutmata olekut, argumente ja sisendivastust, mitte ei eelda neid.

Sisendi küsimine ilma selle võimekuseta tagastab `-32021`. Python ja C#
kontrollivad seda selgesõnaliselt igal tööriistakutsel. TypeScripti teabe küsimise abifunktsioon kontrollib seda
sisendipäringu tagastamisel, sealhulgas uue küsimise korral, kui vastus puudub.
See ei nõua teabe küsimist juba valmis eelvaate tagastamiseks. Kõik kolm
SDK klienti annavad korduspäringutes jätkuvalt teada vormi kasutamise võimekusest.

### Kontrollige `resultType` enne tegutsemist

Põhiline [protokoll](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
kehtestab tulemustele kolm reeglit:

- Tulemus **PEAB** sisaldama välja `resultType`. 2026-07-28 protokolliversiooni kasutav server,
  mis selle välja välja jätab, on saatnud vigase tulemuse.
- Väärtus, `resultType` mida klient ei tunne, **TULEB** lugeda
  kehtetuks. Toetatud väärtuste hulka kuuluvad põhiväärtused, `complete` ja
  `input_required`, ning väärtused laiendustest, millest on teada antud
  võimekuste kaudu. See klient ei anna neist teada.
- Kliendid **PEAVAD** puuduvat välja käsitlema `resultType` väärtusena `complete` ainult
  tagasiühilduvuse huvides varasemate protokolliversioonide serveritega, mis
  seda välja ei saada.

Pythoni SDK lükkab tagasi tööriista tulemuse, milles puudub `resultType` 2026-07-28 ühenduse korral, kuid aktsepteerib tundmatut stringi, näiteks
. Pythoni `"mystery"`kliendid kõrvaldavad selle puudujäägi väikese
kontrolliga, mis tekitab vea `known()` selle asemel et tulemus kuvada.
tõendab mõlemat juhtu `test_result_type.py` päris serveri vastu.
Päris server.

## Kaitske jätkuolekut

> [!WARNING]
> HTTP-režiim kasutab õppetööks mõeldud avalikke identiteete `Bearer local-alice` ja
> `Bearer local-bob`. Need ei ole tootmiskeskkonna autentimine: teine kohalik
> kasutaja võib esineda kummana tahes. Kuularid seotakse loopback-aadressiga, Host-päist piiratakse
> ja brauseri Origin-päised lükatakse tagasi. Ärge tehke neid avalikult kättesaadavaks ega tunneldage.

Server tuletab identiteedi sellest kohalikust piirist, mitte kunagi väärtusest `clientInfo`
ega tööriista argumendist. STDIO kasutab protsessipiiri ja `local-process`.
Tootmiskeskkonna juurutused vajavad sõltumatult valideeritud mandaate ning kutsepõhist
autoriseerimist.

| Teostus | Olekukaitse |
| --- | --- |
| Python | `RequestStateSecurity` juhusliku protsessipõhise võtme, aegumise, SDK päringu sidumise ja päringu esitaja sidumise tagasihelistusfunktsiooniga. |
| TypeScript | `createRequestStateCodec` juhusliku võtme ja aegumisega; allkirjastatud meetodi/päringu esitaja sidumise ning kaitstud tööriista/teemaväärtused, mida korduskatsel kontrollitakse. Luba on allkirjastatud, **mitte krüptitud**. |
| C# | ASP.NET Core'i ajutine, aegumistähtajaga andmekaitse; kaitstud päringu esitaja, meetod, tööriist ja teema kontrollitakse korduskatsel. Võtmeid ei kirjutata kasutaja profiili. |

Olek aegub kümne minuti pärast. Testid määravad `SAMPLE_STATE_TTL_SECONDS=1` väärtuseks
et aegumist pika ootamiseta katsetada. Kõik teostused kaotavad taaskäivitamisel oma võtmed.
Päris mitme eksemplariga juurutus vajab turvaliselt jagatud võtmeid ja
ühtset identiteedipiiri.

Hoidke tokenid klientide eest läbipaistmatuna ja ärge lisage neisse saladusi. Tervikluse kontrollimine ja
aegumine ei muuda tokenit ühekordseks. Test kordab tahtlikult kehtivat
jätku ning saab sama kahjutu eelvaate. Muutev tööriist vajaks
püsivat päringu esitaja põhist idempotentsust või tehingulist nonce'i tarbimist.
Sisendi valideerimine ja kasutaja nõusolek ei asenda autoriseerimist.

## Kontrollige käitumist

Iga keel käivitab oma päris SDK serveri vastu samad viis testi. Need hõlmavad
mõlemat transpordikihti, tegelikke SDK kliente, deklareeritud võimekusi ning nõustumist,/keeldumist,/
tühistamist, vigaseid stiile, puuduvaid vastuseid, võltsimist, päringu esitaja/teemamuutusi,
aegumist ja turvalist kordamist. HTTP-päringuid edastav salvestaja kontrollib SDK kliendi
uut korduspäringu ID-d ja oleku täpset kajastamist. Testid annavad deterministlikud vastused ainult
testi käivitatud kliendile; tavaklient ootab kasutaja valikut.

Kasutage Inspector 2.18.0 tänapäevases režiimis iga serveri avastamiseks ja loetlege `preview_note`.
Salvestatud Inspector 2.17.0 kontroll hõlmas **tööriistade avastamist,**, mitte interaktiivse MRTR-i
lõpetamist; täieliku sisendivahetuse jaoks kasutage SDK klienti või teste.

HTTP-testid käivituvad alles pärast seda, kui server vastab päris `server/discover`
päringule. Ühine `readiness.py` abifunktsioon proovib kuni 20
sekundi jooksul viivitusega uuesti ja annab seejärel viimase veaga märku, nii et aeglane masin ei põhjusta
valehäiret. Serverid hakkavad kuulama ka enne URL-i väljastamist.

## Küsige brauseris, mandaate paljastamata

Vormi täitmine on nagu vastuvõtulauas töötaja küsimusele valjusti vastamine: töötaja
kuuleb teie vastust ja annab selle edasi. URL-režiim on nagu vastuvõtulauas töötaja, kes juhatab
teid panga privaatsesse kabiini. Sisestate PIN-koodi
kabiinis ja vastuvõtulauas töötaja seda ei kuule. Tagasi tulles
küsib töötaja uuesti pangalt ja pank ütleb, kas lõpetasite.

Selles laboris on vastuvõtulauas töötaja MCP klient, kabiin on väike leht, mida
server majutab aadressil `127.0.0.1`, ja uuesti küsimine tähendab algse tööriista
kutse kordamist. Tööriist `demo_forecast` vajab väljamõeldud API-võtit, enne kui tagastab
väljamõeldud ilmaprognoosi. Võti ei jõua kunagi kliendi, selle logide ega mudelini.
See osa on rakendatud ainult Pythonis.

### Valige vormirežiim või URL-režiim

| | Vormirežiim (`preview_note`) | URL-režiim (`demo_forecast`) |
| --- | --- | --- |
| Server saadab | `mode: "form"`, `message`ja `requestedSchema` | `mode: "url"`, `message`ja `url`; välju pole |
| Inimene vastab | Kliendi enda kasutajaliideses | Serveri lehel brauseris |
| Klient tagastab | `accept` koos `content`, `decline`või `cancel` | `accept` (ainult nõusoleku), `decline`või `cancel`; sisu pole |
| Kes vastust näeb | Klient ja seejärel server | Ainult server |
| Kasutage seda | mittetundlike valikute jaoks, näiteks märkme stiili valimiseks | paroolide, API-võtmete, pääsutokenite ja makseandmete jaoks |
| Kliendi loobumine | `elicitation.form` (tühi `elicitation` objekt tähendab samuti vormirežiimi) | `elicitation.url` |

> [!IMPORTANT]
> Serverid **EI TOHI** kasutada vormirežiimi paroolide, API-võtmete, pääsu
> tokenite ega makseandmete küsimiseks ning **PEAVAD** nende jaoks kasutama URL-režiimi
> ([Teabe küsimine: kasutaja suhtlusmudel](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Ärge lisage vormile paroolivälja, isegi mitte demos.

### Järgige suhtlusvoogu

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

1. **Lubage kasutamine.** Klient deklareerib
   `{"elicitation": {"form": {}, "url": {}}}` iga päringu
   `_meta["io.modelcontextprotocol/clientCapabilities"]`võimekustes. Serverid **EI TOHI**
   saata režiimi, mida klient ei toeta
   ([võimekustes](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Ilma `url`-ta tagastab server vea `-32021` koos
   `data.requiredCapabilities` ega loo linki. Vormirežiimile ei minda üle,
   sest saladuse küsimiseks ei saa vormirežiimi kasutada. Pythoni SDK annab mõlemast režiimist teada
   alati, kui edastate mis tahes `elicitation_callback`, nii et `url_client.py` tühistab
   vormipäringud, mida see ei kuva.
2. **Seostage läbipaistmatult.** Link lõpeb juhusliku 32-märgilise ID-ga. See ei sisalda
   kasutajanime, linna ega võtit. Server salvestab omaniku ja aegumise oma
   mällu ning lisab sama ID väärtusse `requestState`, mis `MCPServer` pitseerib selle nii, et
   klient ei saa seda lugeda ega muuta.
3. **Küsige nõusolekut.** Klient näitab, milline server küsib ja mis põhjusel,
   täielikku URL-i ning esiletõstetud hosti, samuti hoiatusi Punycode'i ja teksti puhul
   enne `@`, ning mitte-HTTPS-lehtede puhul. Brauseri avab ainult `open` ; iga muu
   vastus tähendab tühistamist. Klient ei laadi URL-i ega selle metaandmeid kunagi alla.
4. **Lõpetage väljaspool klienti.** Leht aktsepteerib võtit ainult samalt inimeselt,
   kes päringu alustas, ainult oma päritolust ja ainult üks kord.
5. **Proovige tulemuse saamiseks uuesti.** `accept` tähendab „nõustusin“, mitte „lõpetasin“.
   Klient proovib algset `tools/call` päringut uuesti uue JSON-RPC ID-ga, kasutades
   samu argumente, täpset `requestState`ja `inputResponses.connect`.
   Server kontrollib oma andmesalvestit. Kui leht pole lõpetanud,
   tagastab server uuesti `input_required` sama lingiga ning klient ei
   küsi uuesti nõusolekut
   ([URL-režiimi päringute jaoks](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Versioonis 2026-07-28 eemaldati `notifications/elicitation/complete` ja väli
`elicitationId` . Klient saab tulemuse teada, proovides algset
päringut uuesti; serverid, mis peavad korduspäringuid seostama, lisavad oma tunnuse
`requestState` ([muudatuste logi punktis 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Ärge oodake lõpetamise teatist.

### Käivita URL-režiimi labor

Käsus `solution/python`, kasutades aktiivset keskkonda, mis pärineb failist
[Pythoni lahendus](solution/python/README.md) :

```powershell
python -W error url_client.py
```

Sisesta `open`. Vaikimisi brauser avab lehe. Logi sisse kasutajana `local-process`,
sisesta väljamõeldud võti, näiteks `demo-key-12345` (8–64 tähte, numbrit, sidekriipsu või
allkriipsu)ja vali **Ühenda**. Mine tagasi terminali ja vajuta sisestusklahvi.
Port ja lingi ID on igal käivitamisel erinevad:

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

Kui vajutad sisestusklahvi enne lõpetamist, kuvatakse teine
`input_required` rida ja `The server says the browser step isn't finished yet.`
Käivita uuesti ja sisesta `decline` et näha selgelt ebaõnnestunud tulemust:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Kasuta `--no-browser` URL-i printimiseks brauseri avamise asemel. HTTP jaoks
käivita `python -W error url_server.py --http` ühes terminalis ja
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` teises.
Klient saadab `Bearer local-alice`, seega logi lehele sisse kasutajana `local-alice`.
Need õppetööks mõeldud sisselogimised on avalikud; päris lehel kasutatakse selle enda sisselogimist, näiteks
OpenID Connecti seanssi.

### Kuidas labor vastab turvareeglitele

Kõik reeglid pärinevad
[elitseerimislehelt](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
kui pole märgitud teisiti.

| Reegel | Tugevus | Selles laboris |
| --- | --- | --- |
| Näita, milline server küsib teavet | Klient **PEAB** | Küsimuses nimetatakse server ja selle transpordiviis. |
| Paku selgeid keeldumis- ja tühistamisvalikuid | Klient **PEAB** | `decline` ja `cancel` küsimuse juures; `cancel` ootamise ajal. |
| Ära laadi URL-i ega selle metaandmeid eellaadimisega | Klient **EI TOHI** | Klient ei loo lehega kunagi ühendust; testid loendavad kõik lehepäringud. |
| Ära ava URL-i ilma selgesõnalise nõusolekuta | Klient **EI TOHI** | Ainult `open` avab brauseri. |
| Näita enne nõusoleku küsimist kogu URL-i | Klient **PEAB** | `Full URL:` rida, milles mitte-ASCII-märgid on paomärgistatud. |
| Tõsta domeen esile; hoiata Punycode'i eest | Klient **PEAKS** | `Destination: >>> host <<<` ja hoiatused. |
| Ava URL nii, et klient ega mudel ei näeks sisu ega sisestatut | Klient **PEAB** | Süsteemibrauser avab selle; klient ei loe lehte kunagi. |
| URL-is pole lõppkasutaja andmeid ega eelautenditud juurdepääsu | Server **EI TOHI** | Link sisaldab ainult juhuslikku ID-d; leht nõuab endiselt sisselogimist. |
| Sammu lõpetav kasutaja on sama, kes selle alustas | Server **PEAB** | Lehe sisselogimine peab vastama lingi loonud kutsujale. |
| Seo elitseerimine kliendi ja kasutaja identiteediga | Server **PEAB** | Link ja pitseeritud `requestState` on seotud kutsujaga. |
| Volitustõendid ei läbi klienti; server ei saada neid kliendile | **PEAB** ([OAuthi voogude jaotis](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Tööriista tulemus ütleb ainult, et võti jäi serverisse. |
| Käsitle keeldumist ja tühistamist | Server **PEAB** | Server viskab lingi ära ja tagastab veatulemuse. |
| Kasuta väljaspool arenduskeskkonda HTTPS-i | Server **PEAKS** | Silmusaadressi HTTP on mõeldud ainult selle labori jaoks. |

Need valikud on harjutamiseks, mitte protokollireeglid: iga link töötab ühe korra ja
aegub koos päringuolekuga kümne minuti pärast ning leht kontrollib `Host`
ja `Origin` ning saadab `no-store` ja piiravat sisuturbe poliitikat.
URL-režiim loob ühenduse kolmanda osapoole teenusega; see pole MCP-serverisse sisselogimine.
Serverid **EI TOHI** kasutada URL-režiimi enda kasutajate autoriseerimiseks.

### URL-režiimi kontrollimine

Jaotises `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Oota `Ran 27 tests` ja `OK`. Testid vastavad inimese nimel sisestatud
tagasikutsete kaudu ja jäljendavad brauserit kohaliku HTTP-kliendiga, seega päris brauserit
ei avata.

| Mida on tõestatud | Testid jaotises `test_url_mode.py` kui pole märgitud teisiti |
| --- | --- |
| Kohalik nõusolekupõhine lubamine | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Täpne sihtkoht ja nõusolek | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Eellaadimist ei toimu | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Läbipaistmatu korrelatsioon | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Saladus jääb kliendist eemale | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Tulemuse saamiseks proovi uuesti; puudub `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Vorm versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Keeldumine annab selgelt ebaõnnestunud tulemuse | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Sama kasutaja alustab ja lõpetab | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Tundmatu `resultType` on kehtetu | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Pariteediharjutus (Java)

Teisalda URL-režiimi klient Java SDK tänapäevasele API-le
(`io.modelcontextprotocol.modern`). Läbitöötatud lahenduse leiad failist
[Java URL-režiimi klient](solution/java/README.md). See on ainult klient; see suhtleb
Pythoniga `url_server.py`.

1. Kuuluta `elicitation.url` iga päringu kliendivõimalustes.
2. Kui tööriist tagastab `input_required` URL-režiimi päringuga, prindi
   serveri nimi, täielik URL ja host ning seejärel loe `open`, `decline`, või
   `cancel`.
3. Ava URL alles pärast `open`, kasutades `java.awt.Desktop.browse` või prindi see
   . Ära saada kliendist sellele ühtegi HTTP-päringut.
4. Proovi algset `tools/call` uuesti, kasutades uut päringu ID-d, samu
   argumente, täpset `requestState`ja `inputResponses.connect`.
5. Lükka tagasi kõik `resultType` muud kui `complete` või `input_required`.
6. Suuna see aadressile `url_server.py --http` ja kontrolli, et see prindib samad
   `complete:` ja `error: decline:` read nagu Pythoni klient.

Läbitöötatud lahenduses on 4 JUniti testi ja `parity_check.py` käivitab 6 stsenaariumi
mis võrdlevad Java ja Pythoni transkripte rida-realt. Üks lünk jääb:
Java SDK 2.2.0 aktsepteerib tulemust, milles puudub `resultType` kui `complete`, isegi
2026-07-28 serverist, ja pariteeditest salvestab selle. Päris brauseri avamine on
**KONTROLLIMATA**; automatiseeritud kontrollides kasutatakse `--no-browser`.

## Mida see asendab

Elitseerimine kasutab praegust
[MRTR-mustrit](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
See ei muuda aegunud Samplingu ega Roots-payload'e soovitatavateks API-deks.
Mudeli genereerimiseks kasuta olemasolevaid
[otse teenusepakkujaga suhtlevaid kliente](../03-llm-client/README.md) või
[kutsu mudelit otse (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Konteksti jaoks kasuta [lubatud loendi dokumentargumente](../17-stateless-core/README.md).
Vaata [kus 3. õppetükk teisaldati](../14-sampling/README.md) ja
[aegunud registrit](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Allikate päritolu

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  ja `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-i juhend](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  ja `packages/server/src/server/requestStateCodec.ts`
  ([allikas](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  ja `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([allikas](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL-režiim kasutab installitud `mcp==2.3.0` tüüpe `ElicitRequestURLParams` ja
  `InputRequiredResult` (`mcp_types/_types.py`). Kliendi võimekus pärineb
  failist `ClientSession` (`mcp/client/session.py`), mis määratleb vormi- ja URL-režiimid koos, kui on määratud
  režiim. `elicitation_callback` Spetsifikatsioon:
- Spetsifikatsioon: [elitseerimine](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [mitme edasi-tagasi päringuga taotlused (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` reeglid](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  ja [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Salvestatud käivitused ja piirangud on kirjas dokumendis [migratsiooniaruanne](../../working/mcp-2026-07-28-migration.md).
Naase [mooduli õpiteekonnale](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->