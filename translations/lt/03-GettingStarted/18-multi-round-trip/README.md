# Kelių užklausų ciklas su naudotojo įvestimi

Šioje pamokoje nagrinėjama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paprašykite naudotojo pasirinkti pastabos stilių, neatverdami pradinės įrankio užklausos
atviros. Serveris grąžina `input_required`; klientas gauna pasirinkimą ir
pakartoja užklausą su nauju užklausos ID. Įrankis tik peržiūri tekstą: jis nekviečia
modelio, nesaugo failo ir neatlieka jokių veiksmų realiame pasaulyje.

## Mokymosi tikslai

- Kiekvienos užklausos kliento galimybėse nurodyti formos duomenų rinkimo palaikymą.
- Atpažinti `input_required`, `inputRequests`, taip pat apsaugotą `requestState`.
- Nepakeistą būseną grąžinti kartu su `inputResponses` ir nauju JSON-RPC ID.
- Apdoroti sutikimą, atsisakymą, atšaukimą, netinkamus atsakymus ir pasibaigusią būsenos galiojimo trukmę.
- Susieti tęsinį su jo iškvietėju ir argumentais, neteigiant, kad užkertamas kelias pakartotiniam naudojimui
  arba kad naudotojo įvestis laikoma autorizacija.
- Atmesti `resultType` kurio jūsų klientas neatpažįsta, užuot laikę jį
  užbaigtu.
- Surinkti slaptą informaciją naudojant URL režimo duomenų rinkimą: parodyti tikslų adresą, paprašyti sutikimo, niekada iš anksto jo neatsiųsti ir pakartoti pradinę užklausą rezultatui gauti.
  ir pakartoti pradinę užklausą rezultatui gauti.

## Būtinosios žinios

Užbaikite [kliento pamoką](../02-client/README.md) ir
[būsenos neturinčias užklausas](../17-stateless-core/README.md). Pasirinkite įgyvendinimą:

| Kalba | Vykdymo aplinka | Fiksuota SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Moduliniai paketai 2.4.0; Node adapteris 2.1.2 | [TypeScript sprendimas](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ir ASP.NET Core integracija 2.4.1 | [C# sprendimas](solution/dotnet/README.md) |

Debesijos išteklių ar modelio prisijungimo duomenų nereikia. Tai yra saugyklos
tikslinės versijos, o ne ankstyviausios palaikomos versijos; žr.
[palaikymo minimalių versijų lentelę](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java turi tik URL režimo klientą; žr.
[atitikties užduotį (Java)](#parity-exercise-java). Rust čia neįgyvendinta;
tai nereiškia, kad ši SDK funkcija nepalaikoma.

## Paleiskite ir stebėkite sąveiką

Vadovaukitės savo kalbos README failu. Pagal numatytuosius nustatymus klientas paleidžia tikrą STDIO serverį.
Jei naudojate HTTP, paleiskite serverį su `--http`, tada perduokite
`--url http://127.0.0.1:8018/mcp` klientui.

| Etapas | Faktinis elgesys |
| --- | --- |
| Prieš įvestį | Klientas iškviečia `preview_note` su `topic: "MCP"` ir formos duomenų rinkimo galimybės metaduomenimis. |
| Reikia įvesties | Serveris užbaigia tą užklausą su `resultType: "input_required"`, t. y. `style` įvesties užklausa, kurios metodas yra `elicitation/create`, ir apsaugota tęsinio būsena. |
| Naudotojo pasirinkimas | Klientas prašo `brief`, `detailed`, `decline`arba `cancel`. Neatpažinta įvestis nelaikoma patvirtinimu. Serveris neinicijuoja užklausos klientui. |
| Pakartojimas | Klientas iškviečia tą patį įrankį su tais pačiais argumentais, nauju JSON-RPC ID, tikslia `requestState`ir `inputResponses.style`. Visi būtini metaduomenys siunčiami dar kartą. |
| Užbaigimas | Serveris patikrina būseną ir atsakymą, tada grąžina `resultType: "complete"`. Sutikus gaunama `brief` yra `brief note about MCP`; atsisakius arba/atšaukus, grąžinamas klaidos rezultatas be pastabos. |

Python ir TypeScript aiškiai parodo abu iškvietimus. C# naudoja savo SDK
duomenų rinkimo apdorojimo funkciją ir automatinį pakartojimą; perdavimo lygmens testai patikrina naują ID,
nepakeistą būseną, argumentus ir įvesties atsakymą, o ne daro prielaidas apie juos.

Prašant formos įvesties neturint šios galimybės, grąžinama `-32021`. Python ir C#
kiekvieno įrankio iškvietimo metu ją tikrina aiškiai. TypeScript duomenų rinkimo pagalbinė funkcija tai patikrina
grąžindama įvesties užklausą, įskaitant pakartotinį raginimą, kai atsakymo nėra.
Jai nereikia duomenų rinkimo funkcijos, kad būtų grąžinta jau paruošta peržiūra. Visi trys
SDK klientai pakartotinėse užklausose ir toliau nurodo formos galimybę.

### Patikrinkite `resultType` prieš imdamiesi veiksmų

Pagrindinis [protokolas](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
nustato tris rezultatų taisykles:

- Rezultate **PRIVALO** būti `resultType`. Serveris, naudojantis 2026-07-28 redakciją,
  kuris šio lauko nenurodo, pateikė netinkamą rezultatą.
- Reikšmė, `resultType` kurios klientas neatpažįsta, **PRIVALO** būti laikoma
  netinkama. Palaikomą rinkinį sudaro pagrindinės reikšmės, `complete` ir
  `input_required`, taip pat reikšmės iš per plėtinius, nurodytus
  galimybėse, paskelbtų plėtinių. Šis klientas tokių galimybių nenurodo.
- Klientai **PRIVALO** trūkstamą `resultType` laikyti `complete` tik
  atgalinio suderinamumo su serveriais, naudojančiais ankstesnes protokolo redakcijas, tikslais; tie serveriai
  šio lauko nesiunčia.

Python SDK atmeta įrankio rezultatą be `resultType` prisijungus prie 2026-07-28
ryšio, tačiau priima nežinomą eilutę, pavyzdžiui, `"mystery"`. Python
klientai šią spragą užpildo nedideliu `known()` patikrinimu, kuris pateikia klaidą
užuot išvedęs rezultatą. `test_result_type.py` abi situacijas patikrina su
tikru serveriu.

## Apsaugokite tęsinio būseną

> [!WARNING]
> HTTP režime naudojamos viešos mokomosios tapatybės `Bearer local-alice` ir
> `Bearer local-bob`. Tai nėra gamybinio lygio autentifikavimas: kitas vietinis
> naudotojas gali apsimesti bet kuriuo iš jų. Klausytojai susiejami su vietine sąsaja, ribojama Host antraštė,
> o naršyklės Origin antraštės atmetamos. Neatskleiskite jų ir netuneliuokite.

Serveris nustato tapatybę šioje vietinėje riboje, niekada nepasikliaudamas `clientInfo`
ar įrankio argumentu. STDIO naudoja proceso ribą, o `local-process`.
gamybinėms diegimo aplinkoms reikia nepriklausomai patikrintų prisijungimo duomenų ir kiekvieno iškvietimo
autorizavimo.

| Įgyvendinimas | Būsenos apsauga |
| --- | --- |
| Python | `RequestStateSecurity` naudoja atsitiktinį tik proceso metu galiojantį raktą, galiojimo terminą, SDK užklausos susiejimą ir iškvietėjo susiejimo atgalinę iškvietą. |
| TypeScript | `createRequestStateCodec` naudoja atsitiktinį raktą ir galiojimo terminą; pasirašyto metodo/iškvietėjo susiejimą bei apsaugotas įrankio/temos reikšmes, tikrinamas pakartotinai pateikus užklausą. Žetonas pasirašomas, **bet nešifruojamas**. |
| C# | ASP.NET Core laikinoji, ribotą laiką galiojanti duomenų apsauga; pakartotinai pateikus užklausą tikrinamas apsaugotas iškvietėjas, metodas, įrankis ir tema. Raktai neįrašomi į naudotojo profilį. |

Būsenos galiojimas baigiasi po dešimties minučių. Testai nustato `SAMPLE_STATE_TTL_SECONDS=1` į
kad galiojimo pabaigą būtų galima patikrinti ilgai nelaukiant. Visuose įgyvendinimuose paleidus iš naujo raktai prarandami.
Tikrai kelių egzempliorių diegimo aplinkai reikia saugiai bendrinamų raktų ir
nuoseklios tapatybės ribos.

Klientams žetonai turi būti nepermatomi, juose nedėkite slaptos informacijos. Vientisumas ir
galiojimo terminas nepadaro žetono vienkartinio. Testas tyčia pakartotinai panaudoja galiojantį
tęsinį ir gauna tą pačią nepavojingą peržiūrą. Keičiančiam duomenis įrankiui
reikėtų patvaraus, su iškvietėju susieto idempotentiškumo mechanizmo arba transakcinio vienkartinio rakto sunaudojimo.
Įvesties tikrinimas ir naudotojo sutikimas nepakeičia autorizavimo.

## Patikrinkite veikimą

Kiekviena kalba atlieka tuos pačius penkis testus su tikruoju SDK serveriu. Jie apima
abu transporto būdus, tikrus SDK klientus, nurodytas galimybes, sutikimą,/atsisakymą,/
atšaukimą, netinkamus stilius, trūkstamus atsakymus, klastojimą, iškvietėjo/temos pakeitimus,
galiojimo pabaigą ir saugų pakartotinį naudojimą. HTTP persiuntimo įrašymo priemonė tikrina naują SDK kliento
pakartotinės užklausos ID ir tiksliai grąžintą būseną. Testai pateikia deterministinius atsakymus tik testų paleistam klientui; įprastas klientas laukia naudotojo pasirinkimo.
įprastas klientas laukia naudotojo pasirinkimo.

Naudokite Inspector 2.18.0 šiuolaikiniu režimu, kad aptiktumėte kiekvieną serverį ir išvardytumėte `preview_note`.
Įrašytoje Inspector 2.17.0 versijos patikroje buvo tikrinamas **įrankių aptikimas,**, o ne interaktyvus MRTR
užbaigimas; visai įvesties sąveikai naudokite SDK klientą arba testus.

HTTP testai paleidžiami tik serveriui atsakius į tikrą `server/discover`
užklausą. Bendrai naudojama `readiness.py` pagalbinė funkcija pakartotinai bando su delsos didinimu iki 20
sekundžių, o tada nepavyksta pateikdama paskutinę klaidą, todėl lėtesnis kompiuteris nesukelia
klaidingo testo nepavykimo. Serveriai taip pat pradeda klausytis dar prieš išspausdindami savo URL.

## Prašykite per naršyklę neatskleisdami prisijungimo duomenų

Forma panaši į atsakymą į registratūros darbuotojo klausimą balsu: darbuotojas
išgirsta jūsų atsakymą ir perduoda jį toliau. URL režimas panašus į situaciją, kai darbuotojas parodo
jums privatų, bankui priklausantį kambarį. Kambaryje įvedate PIN kodą, o darbuotojas jo
niekada neišgirsta. Grįžus darbuotojas vėl kreipiasi į banką, o bankas pasako, ar baigėte.
o bankas pasako, ar baigėte.

Šioje laboratorinėje užduotyje registratūros darbuotojas yra MCP klientas, kambarys – nedidelis serverio talpinamas puslapis
adresu `127.0.0.1`, o pakartotinis klausimas – pradinio įrankio
iškvietimo pakartojimas. Įrankiui `demo_forecast` reikia išgalvoto API rakto, kad jis grąžintų
išgalvotą prognozę. Raktas niekada nepasiekia kliento, jo žurnalų ar modelio.
Ši dalis įgyvendinta tik Python kalba.

### Pasirinkite formos arba URL režimą

| | Formos režimas (`preview_note`) | URL režimas (`demo_forecast`) |
| --- | --- | --- |
| Serveris siunčia | `mode: "form"`, `message`, ir `requestedSchema` | `mode: "url"`, `message`, ir `url`; laukų nėra |
| Asmuo atsako | Pačioje kliento sąsajoje | Serverio puslapyje, naršyklėje |
| Klientas grąžina | `accept` su `content`, `decline`, arba `cancel` | `accept` (tik sutikimas), `decline`, arba `cancel`; turinio nėra |
| Kas mato atsakymą | Klientas, tada serveris | Tik serveris |
| Naudokite | neslaptam pasirinkimui, pavyzdžiui, pastabos stiliui | Slaptažodžiams, API raktams, prieigos žetonams ir mokėjimo duomenims |
| Kliento pasirinkimas | `elicitation.form` (tuščias `elicitation` objektas taip pat reiškia formos režimą) | `elicitation.url` |

> [!IMPORTANT]
> Serveriai **NEGALI** naudoti formos režimo slaptažodžiams, API raktams, prieigos
> žetonams ar mokėjimo duomenims prašyti, o **PRIVALO** jiems naudoti URL režimą
> ([Duomenų rinkimas: naudotojo sąveikos modelis](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Niekada nedėkite slaptažodžio lauko į formą, net ir demonstracinėje versijoje.

### Sekite sąveikos eigą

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

1. **Suteikite galimybę.** Klientas kiekvienoje užklausoje nurodo
   `{"elicitation": {"form": {}, "url": {}}}` savo
   `_meta["io.modelcontextprotocol/clientCapabilities"]`galimybėse. Serveriai **NEGALI**
   siųsti režimo, kurio klientas nepalaiko
   ([galimybių](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Jei nėra `url`, serveris grąžina klaidą `-32021` su
   `data.requiredCapabilities` ir nesukuria nuorodos. Formos režimo atsarginės parinkties nėra,
   nes slaptai informacijai negalima naudoti formos režimo. Python SDK nurodo abu režimus
   kai tik perduodate bet kokį `elicitation_callback`, todėl `url_client.py` atšaukia
   formos užklausas, kurių nerodo.
2. **Nepermatomai susiekite.** Nuorodos pabaigoje yra atsitiktinis 32 simbolių ID. Jame nėra
   naudotojo vardo, miesto ar rakto. Serveris savo atmintyje saugo savininką ir galiojimo terminą, o tą patį ID įdeda į
   , kurį `requestState`užantspauduoja, kad `MCPServer` klientas negalėtų jo perskaityti ar pakeisti.
   Paprašykite sutikimo
3. **Klientas parodo, kuris serveris prašo, nurodo priežastį,.** visą URL ir išryškintą pagrindinio kompiuterio vardą, taip pat pateikia įspėjimus apie Punycode, tekstą
   prieš
   , ir ne HTTPS puslapius. Tik `@`atidaro naršyklę; bet koks kitas `open` atsakymas reiškia atšaukimą. Klientas niekada neatsiunčia URL ar jo metaduomenų.
   Užbaikite ne šiame kanale
4. **Puslapis priima raktą tik iš to paties asmens,.** kuris pradėjo užklausą, tik iš savo kilmės vietos ir tik vieną kartą.
   Pakartokite užklausą rezultatui gauti
5. **reiškia „sutikau“, o ne „baigiau“..** `accept` Klientas pakartoja pradinę
   užklausą su nauju JSON-RPC ID, `tools/call` tais pačiais argumentais, tikslia
   ir `requestState`. Serveris patikrina savo duomenų saugyklą. Jei puslapis dar nebaigtas, serveris `inputResponses.connect`.
   grąžina kitą
   su ta pačia nuoroda, o klientas neprašo sutikimo dar kartą `input_required` Užklausos URL režimu
   2026-07-28 redakcijoje pašalinti
   ([ir](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

laukas. Klientas rezultatą sužino pakartodamas pradinę `notifications/elicitation/complete` užklausą, o serveriai, kuriems reikia susieti pakartotines užklausas, įdeda savo identifikatorių į
`elicitationId` pakeitimų žurnalo 11 punktą
Nelaukite užbaigimo pranešimo.
`requestState` ([pakeitimų žurnalo 11 punktą](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nelaukite užbaigimo pranešimo.

### Paleiskite URL režimo laboratorinį darbą

Paleiskite `solution/python`, kai aktyvi
[Python sprendimo](solution/python/README.md) aplinka:

```powershell
python -W error url_client.py
```

Įveskite `open`. Atidaromas numatytasis naršyklės puslapis. Prisijunkite kaip `local-process`,
įveskite išgalvotą raktą, pvz., `demo-key-12345` (8–64 raides, skaitmenis, brūkšnelius arba
pabraukimo brūkšnius), ir pasirinkite **Prisijungti**. Grįžkite į terminalą ir paspauskite Enter.
Prievadas ir nuorodos ID skiriasi kiekvieną kartą paleidus:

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

Jei paspausite Enter dar nebaigę, pamatysite antrą
`input_required` eilutę ir `The server says the browser step isn't finished yet.`
Paleiskite dar kartą ir įveskite `decline` kad pamatytumėte aiškų nesėkmės rezultatą:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Naudokite `--no-browser` URL spausdinimui, o ne naršyklės atidarymui. HTTP atveju
paleiskite `python -W error url_server.py --http` viename terminale, o
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` kitame.
Klientas siunčia `Bearer local-alice`, todėl prisijunkite prie puslapio kaip `local-alice`.
Šie mokomieji prisijungimai yra vieši; tikrame puslapyje naudojamas atskiras prisijungimas, pavyzdžiui,
OpenID Connect seansas.

### Kaip laboratorinis darbas atitinka saugos taisykles

Visos taisyklės paimtos iš
[elicitation puslapio](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
jei nenurodyta kitaip.

| Taisyklė | Privalomumas | Šiame laboratoriniame darbe |
| --- | --- | --- |
| Nurodyti, kuris serveris prašo informacijos | Klientas **TURI** | Raginime nurodomas serveris ir jo transportas. |
| Pateikti aiškias atsisakymo ir atšaukimo parinktis | Klientas **TURI** | `decline` ir `cancel` raginime; `cancel` laukiant. |
| Iš anksto neįkelti URL ar jo metaduomenų | Klientas **NEGALI** | Klientas niekada neprisijungia prie puslapio; testai skaičiuoja kiekvieną puslapio užklausą. |
| Neatidaryti URL be aiškaus sutikimo | Klientas **NEGALI** | Tik `open` atidaro naršyklę. |
| Prieš sutikimą parodyti visą URL | Klientas **TURI** | `Full URL:` eilutę, ne ASCII simbolius pateikiant escape forma. |
| Paryškinti domeną; įspėti apie Punycode | Klientas **REKOMENDUOJAMA** | `Destination: >>> host <<<` ir įspėjimai. |
| Atidaryti URL taip, kad klientas ir modelis negalėtų matyti turinio ar įvesties | Klientas **TURI** | Jį atidaro sistemos naršyklė; klientas niekada neskaito puslapio. |
| URL nenaudoti galutinio naudotojo duomenų ar iš anksto autentifikuotos prieigos | Serveris **NEGALI** | Nuorodoje yra tik atsitiktinis ID; puslapyje vis tiek reikia prisijungti. |
| Žingsnį užbaigiantis naudotojas yra tas pats, kuris jį pradėjo | Serveris **TURI** | Puslapio prisijungimas turi atitikti skambinantįjį, kuris sukūrė nuorodą. |
| Susieti elicitation su kliento ir naudotojo tapatybe | Serveris **TURI** | Nuoroda ir užantspauduotas `requestState` yra susieti su skambinančiuoju. |
| Kredencialai nekeliauja per klientą; serveris jų klientui nesiunčia | **TURI** ([OAuth srautų skyrius](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Įrankio rezultatas tik nurodo, kad raktas liko serveryje. |
| Apdoroti atsisakymą ir atšaukimą | Serveris **TURI** | Serveris atmeta nuorodą ir pateikia klaidos rezultatą. |
| Naudoti HTTPS ne kūrimo aplinkoje | Serveris **REKOMENDUOJAMA** | Šioje laboratorijoje naudojamas tik loopback HTTP. |

Šie pasirinkimai yra praktika, o ne protokolo taisyklės: kiekviena nuoroda veikia vieną kartą ir
nustoja galioti kartu su užklausos būsena po dešimties minučių, o puslapis tikrina `Host`
ir `Origin` ir siunčia `no-store` bei taiko ribojančią turinio saugos politiką.
URL režimas jungiasi prie trečiosios šalies paslaugos; tai nėra prisijungimas prie MCP serverio.
Serveriai **NEGALI** pasikliauti URL režimu, kad patys autorizuotų naudotojus.

### URL režimo tikrinimas

Skiltyje `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Tikėkitės `Ran 27 tests` ir `OK`. Testai atsako už naudotoją, naudodami įterptas
atgalines iškvietas ir veikia kaip naršyklė su vietiniu HTTP klientu, todėl tikra naršyklė
neatidaroma.

| Kas patvirtinta | Testai aplanke `test_url_mode.py` jei nenurodyta kitaip |
| --- | --- |
| Vietinis aiškus pasirinkimas | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Tiksli paskirties vieta ir sutikimas | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Išankstinis įkėlimas nevykdomas | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Nepermatomas koreliavimo identifikatorius | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Paslaptis lieka už kliento ribų | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Pakartotinis bandymas rezultatui; be `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Forma ar URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Atsisakymas yra aiškus nesėkmės rezultatas | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Tas pats naudotojas pradeda ir užbaigia | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Nežinomas `resultType` yra netinkamas | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Lygiavertiškumo užduotis (Java)

Perkelkite URL režimo klientą į šiuolaikinę Java SDK API
(`io.modelcontextprotocol.modern`). Išsamus pavyzdinis sprendimas pateiktas
[Java URL režimo kliente](solution/java/README.md). Tai tik klientas; jis bendrauja
su Python `url_server.py`.

1. Skelbkite `elicitation.url` kiekvienos užklausos kliento galimybėse.
2. Kai įrankis grąžina `input_required` su URL režimo užklausa, išspausdinkite
   serverio pavadinimą, visą URL ir pagrindinį kompiuterį, tada perskaitykite `open`, `decline`, arba
   `cancel`.
3. Atidarykite URL tik po `open`, naudodami `java.awt.Desktop.browse` arba
   jį išspausdindami. Nesiųskite iš kliento jokių HTTP užklausų į tą URL.
4. Pakartokite pradinį `tools/call` su nauju užklausos ID, tais pačiais
   argumentais, tiksliu `requestState`ir `inputResponses.connect`.
5. Atmeskite bet kokį `resultType` kitokį nei `complete` arba `input_required`.
6. Nurodykite `url_server.py --http` ir patikrinkite, ar išspausdinamos tos pačios
   `complete:` ir `error: decline:` eilutės kaip Python kliente.

Pavyzdiniame sprendime yra 4 JUnit testai, o `parity_check.py` vykdo 6 scenarijus
kurie lygina Java ir Python transkriptus eilutė po eilutės. Lieka vienas trūkumas:
Java SDK 2.2.0 priima rezultatą be `resultType` kaip `complete`, net iš
2026-07-28 serverio, ir lygiavertiškumo testas tai užfiksuoja. Tikros naršyklės atidarymas yra
**NEPATIKRINTA**; automatizuotuose patikrinimuose naudojama `--no-browser`.

## Ką tai pakeičia

Elicitation naudoja dabartinį
[MRTR šabloną](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Tai nepaverčia nebenaudojamų Sampling ar Roots duomenų į rekomenduojamas API.
Modelio generavimui naudokite esamus
[tiesioginio teikėjo klientus](../03-llm-client/README.md) arba
[tiesiogiai iškvieskite modelį (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Kontekstui naudokite [leidžiamų dokumentų argumentus](../17-stateless-core/README.md).
Žr. [kur perkelta 3.14 pamoka](../14-sampling/README.md) ir
[nebenaudojamą registrą](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Šaltinio kilmė

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  ir `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR vadovas](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  ir `packages/server/src/server/requestStateCodec.ts`
  ([šaltinis](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  ir `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([šaltinis](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL režimas naudoja įdiegtus `mcp==2.3.0` tipus `ElicitRequestURLParams` ir
  `InputRequiredResult` (`mcp_types/_types.py`). Kliento galimybė gaunama
  iš `ClientSession` (`mcp/client/session.py`), kuris kartu deklaruoja formos ir URL
  režimus, kai tik nustatytas `elicitation_callback` .
- Specifikacija: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [kelių apėjimų užklausos (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` taisyklės](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  ir [pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Užregistruoti paleidimai ir apribojimai pateikti [perkėlimo ataskaitoje](../../working/mcp-2026-07-28-migration.md).
Grįžkite į [modulio mokymosi kelią](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->