# Viackolový vstup od používateľa

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Požiadajte používateľa, aby si vybral štýl poznámky, pričom pôvodná požiadavka nástroja zostane
otvorená. Server vráti `input_required`; klient získa rozhodnutie a
odošle novú požiadavku s novým ID. Nástroj iba zobrazí ukážku textu: nevolá
model, neukladá súbor ani nevykonáva žiadnu akciu v reálnom svete.

## Ciele výučby

- V možnostiach klienta pre každú požiadavku deklarujte podporu vyžiadania vstupu vo formulári.
- Rozpoznajte `input_required`, `inputRequests`a chránený `requestState`.
- Vráťte stav bez zmien pomocou `inputResponses` a nového ID JSON-RPC.
- Spracujte prijatie, odmietnutie, zrušenie, chybné odpovede a stav po uplynutí platnosti.
- Naviažte pokračovanie na volajúceho a argumenty bez tvrdenia, že sa tým zabraňuje
  opakovaniu alebo že sa vstup používateľa považuje za autorizáciu.
- Odmietnite hodnotu `resultType` ktorú váš klient nerozpozná, namiesto toho, aby ju považoval
  za dokončenú.
- Získajte tajný údaj pomocou vyžiadania vstupu v režime URL: zobrazte presnú cieľovú adresu, požiadajte
  o súhlas, nikdy ju nenačítavajte vopred a zopakujte pôvodnú požiadavku, aby ste zistili výsledok.

## Predpoklady

Dokončite [lekciu o klientoch](../02-client/README.md) a
[bezstavové požiadavky](../17-stateless-core/README.md). Vyberte si implementáciu:

| Jazyk | Prostredie | Pripnutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v jazyku Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulárne balíky 2.4.0; adaptér Node 2.1.2 | [Riešenie v jazyku TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` a integrácia ASP.NET Core 2.4.1 | [Riešenie v jazyku C# riešenie](solution/dotnet/README.md) |

Nevyžadujú sa cloudové prostriedky ani poverenia k modelu. Ide o verzie
pripnuté pre toto úložisko, nie o najstaršie podporované vydania; pozrite si
[tabuľku minimálnych podporovaných verzií](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java má iba klienta v režime URL; pozrite si
[cvičenie na dosiahnutie parity (v jazyku Java)](#parity-exercise-java). Rust tu nie je implementovaný;
jeho absencia nedokazuje obmedzenie funkcií SDK.

## Spustenie a sledovanie výmeny

Postupujte podľa súboru README pre svoj jazyk. Klient v predvolenom nastavení spustí skutočný server STDIO.
Pre HTTP spustite server pomocou `--http`a potom odovzdajte
`--url http://127.0.0.1:8018/mcp` klientovi.

| Fáza | Skutočné správanie |
| --- | --- |
| Pred vstupom | Klient zavolá `preview_note` s `topic: "MCP"` a metadátami možností vyžiadania vstupu vo formulári. |
| Vyžaduje sa vstup | Server dokončí túto požiadavku pomocou `resultType: "input_required"`, čo je `style` požiadavka na vstup s metódou `elicitation/create`a chráneným stavom pokračovania. |
| Rozhodnutie používateľa | Klient požiada o `brief`, `detailed`, `decline`, prípadne o `cancel`. Nerozpoznaný vstup neznamená súhlas. Server neodosiela požiadavku klientovi. |
| Opakovanie | Klient zavolá ten istý nástroj s rovnakými argumentmi, novým ID JSON-RPC, presným `requestState`a `inputResponses.style`. Všetky povinné metadáta sa odošlú znova. |
| Dokončenie | Server overí stav a odpoveď a potom vráti `resultType: "complete"`. Prijatie `brief` vygeneruje `brief note about MCP`; odmietnutie/alebo zrušenie vygeneruje výsledok s chybou a bez poznámky. |

Python a TypeScript výslovne zobrazujú obe volania. C# používa obslužnú rutinu vyžiadania vstupu svojho SDK
a automatické opakovanie; testy prenosu overujú nové ID,
nezmenený stav, argumenty a odpoveď na vstup, namiesto toho, aby ich predpokladali.

Požiadavka na vstup vo formulári bez tejto možnosti vráti `-32021`. Python a C#
to výslovne kontrolujú pri každom volaní nástroja. Pomocná funkcia vyžiadania vstupu v TypeScripte kontroluje
aj pri vracaní požiadavky na vstup vrátane opätovnej výzvy po chýbajúcej odpovedi.
Nevyžaduje vyžiadanie vstupu, ak vracia už dokončenú ukážku. Všetci traja
klienti SDK naďalej deklarujú podporu formulárov aj pri opakovaných požiadavkách.

### Skontrolujte `resultType` skôr, než budete konať

V [základnom protokole](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
platia pre výsledky tri pravidlá:

- Výsledok **MUSÍ** obsahovať `resultType`. Server používajúci revíziu 2026-07-28,
  ktorý túto hodnotu vynechá, odoslal neplatný výsledok.
- Hodnota `resultType` ktorú klient nerozpozná, **SA MUSÍ** považovať za
  neplatnú. Podporovaná množina zahŕňa základné hodnoty, `complete` a
  `input_required`, ako aj hodnoty z rozšírení deklarovaných prostredníctvom
  možností. Tento klient žiadne nedeklaruje.
- Klienti **MUSIA** považovať chýbajúcu hodnotu `resultType` za `complete` iba v prípade
  spätnej kompatibility so servermi používajúcimi staršie revízie protokolu, ktoré
  toto pole neposielajú.

SDK jazyka Python odmietne výsledok nástroja bez `resultType` pri pripojení k verzii 2026-07-28,
ale prijme neznámy reťazec, napríklad `"mystery"`. Klienti Python túto
medzeru dopĺňajú jednoduchou `known()` kontrolou, ktorá vyvolá chybu
namiesto vypísania výsledku. `test_result_type.py` overuje oba prípady oproti
skutočnému serveru.

## Chráňte stav pokračovania

> [!WARNING]
> Režim HTTP používa verejné testovacie identity `Bearer local-alice` a
> `Bearer local-bob`. Nejde o produkčné overovanie totožnosti: iný miestny
> používateľ sa môže vydávať za ktorúkoľvek z nich. Servery počúvajú iba na loopback rozhraní, obmedzujú hlavičku Host
> a odmietajú hlavičky Origin prehliadača. Nevystavujte ich ani netunelujte.

Server odvodzuje identitu na tejto miestnej hranici, nikdy nie z `clientInfo`
ani z argumentu nástroja. STDIO využíva hranicu procesu a `local-process`.
Produkčné nasadenia vyžadujú nezávisle overené poverenia a autorizáciu pri každom volaní.
a autorizáciu pri každom volaní.

| Implementácia | Ochrana stavu |
| --- | --- |
| Python | `RequestStateSecurity` s náhodným kľúčom platným iba počas procesu, expiráciou, väzbou požiadavky SDK a spätným volaním na väzbu volajúceho. |
| TypeScript | `createRequestStateCodec` s náhodným kľúčom a expiráciou; podpísané viazanie metódy/na volajúceho a chránené hodnoty témy nástroja/sa kontrolujú pri opakovaní. Token je podpísaný, **nie zašifrovaný**. |
| C# | Dočasná ochrana údajov ASP.NET Core s časovým obmedzením; pri opakovaní sa kontroluje chránený volajúci, metóda, nástroj a téma. Kľúče sa neukladajú do profilu používateľa. |

Platnosť stavu vyprší po desiatich minútach. Testy nastavujú `SAMPLE_STATE_TTL_SECONDS=1` na
na overenie expirácie bez dlhého čakania. Všetky implementácie po
reštarte stratia kľúče. Skutočné nasadenie s viacerými inštanciami vyžaduje bezpečne zdieľané kľúče a
konzistentnú hranicu identity.

Tokeny nechajte pre klientov nepriehľadné a nevkladajte do nich tajné údaje. Integrita a
expirácia neznamenajú, že token možno použiť iba raz. Test zámerne opakuje platné
pokračovanie a dostáva tú istú neškodnú ukážku. Meniteľný nástroj by
potreboval trvalú idempotenciu viazanú na volajúceho alebo transakčné spotrebovanie nonce.
Overenie vstupu a súhlas používateľa nenahrádzajú autorizáciu.

## Overte správanie

Každý jazyk spúšťa rovnakých päť testov oproti skutočnému serveru SDK. Testy pokrývajú
oba prenosy, skutočných klientov SDK, deklarované možnosti, prijatie/odmietnutie/
zrušenie, neplatné štýly, chýbajúce odpovede, falšovanie, zmeny volajúceho/a témy,
expiráciu a bezpečné opakovanie. Sprostredkujúci záznamník HTTP kontroluje nové ID opakovanej požiadavky klienta SDK a presné vrátenie stavu. Testy odovzdávajú predvídateľné odpovede iba
klientovi spustenému testom; bežný klient čaká na rozhodnutie používateľa.
klient čaká na rozhodnutie používateľa.

Pomocou Inspector 2.18.0 v modernom režime vyhľadajte každý server a vypíšte `preview_note`.
Zaznamenaná kontrola Inspector 2.17.0 overovala **vyhľadanie nástrojov,**, nie dokončenie interaktívneho MRTR;
na úplnú výmenu vstupu použite klienta SDK alebo testy.

Testy HTTP sa spúšťajú až po tom, čo server odpovie na skutočnú `server/discover`
požiadavku. Zdieľaná `readiness.py` pomocná funkcia opakuje pokusy s exponenciálnym čakaním až 20
sekúnd a potom zlyhá s poslednou chybou, takže pomalý počítač nespôsobí
falošné zlyhanie. Servery začnú počúvať ešte pred vypísaním svojej adresy URL.

## Požiadajte v prehliadači bez odhalenia poverení

Formulár je ako odpoveď na otázku recepčného nahlas: recepčný
počuje vašu odpoveď a odovzdá ju ďalej. Režim URL je ako situácia, keď vás recepčný nasmeruje
do súkromnej kabínky banky. V kabínke zadáte PIN
a recepčný ho nikdy nepočuje. Keď sa vrátite,
recepčný sa znova opýta banky a banka oznámi, či ste dokončili úlohu.

V tomto laboratórnom cvičení je recepčným klient MCP a kabínkou malá stránka, ktorú
server hostuje na `127.0.0.1`, pričom opätovné opýtanie predstavuje opakovanie pôvodného volania
nástroja. Nástroj `demo_forecast` vyžaduje vymyslený kľúč API, aby vrátil
vymyslenú predpoveď. Kľúč sa nikdy nedostane ku klientovi, do jeho záznamov ani k modelu.
Táto časť je implementovaná iba v jazyku Python.

### Výber režimu formulára alebo URL

| | Režim formulára (`preview_note`) | Režim URL (`demo_forecast`) |
| --- | --- | --- |
| Server odošle | `mode: "form"`, `message`a `requestedSchema` | `mode: "url"`, `message`a `url`; bez polí |
| Používateľ odpovie | vo vlastnom rozhraní klienta | na stránke servera v prehliadači |
| Klient vráti | `accept` s `content`, `decline`, alebo `cancel` | `accept` (iba súhlas), `decline`, alebo `cancel`; bez obsahu |
| Kto vidí odpoveď | Klient a potom server | Iba server |
| Použitie | Nedôverné voľby, napríklad štýl poznámky | Heslá, kľúče API, prístupové tokeny a platobné údaje |
| Výslovný súhlas klienta | `elicitation.form` (aj prázdny `elicitation` objekt znamená režim formulára) | `elicitation.url` |

> [!IMPORTANT]
> Servery **NESMÚ** používať režim formulára na vyžiadanie hesiel, kľúčov API, prístupových
> tokenov ani platobných údajov a **MUSIA** pre ne používať režim URL
> ([Vyžiadanie vstupu: model interakcie s používateľom](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nikdy nepridávajte do formulára pole na heslo, ani v ukážke.

### Postup výmeny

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

1. **Vyjadrite súhlas.** Klient deklaruje
   `{"elicitation": {"form": {}, "url": {}}}` v možnostiach každej požiadavky
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servery **NESMÚ**
   odosielať režim, ktorý klient nepodporuje
   ([možnosti](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Bez `url`server vráti chybu `-32021` s
   `data.requiredCapabilities` a nevytvorí odkaz. Neexistuje náhradný formulár,
   pretože tajný údaj nemožno posielať v režime formulára. SDK jazyka Python deklaruje oba režimy
   vždy, keď odovzdáte ľubovoľné `elicitation_callback`, takže `url_client.py` zruší
   požiadavky formulára, ktoré nezobrazuje.
2. **Korelujte nepriehľadne.** Odkaz končí náhodným 32-znakovým ID. Neobsahuje
   žiadne používateľské meno, mesto ani kľúč. Server uchováva vlastníka a čas vypršania platnosti vo vlastnej
   pamäti a vloží rovnaké ID do `requestState`, ktoré `MCPServer` zapečatí, takže
   klient ho nemôže prečítať ani zmeniť.
3. **Požiadajte o súhlas.** Klient zobrazí, ktorý server žiada o vstup a prečo,
   celú URL adresu a zvýraznenú doménu, ako aj upozornenia na Punycode, text
   pred `@`a stránky bez HTTPS. Prehliadač otvorí iba `open` ; akákoľvek iná
   odpoveď znamená zrušenie. Klient nikdy nenačíta URL ani jej metadáta.
4. **Dokončite úlohu mimo pásma.** Stránka prijíma kľúč iba od tej istej osoby,
   ktorá začala požiadavku, iba z vlastného zdroja a iba raz.
5. **Opakujte požiadavku, aby ste zistili výsledok.** `accept` znamená „Súhlasil som“, nie „Dokončil som“.
   Klient zopakuje pôvodné `tools/call` s novým ID JSON-RPC,
   rovnakými argumentmi, presným `requestState`a `inputResponses.connect`.
   Server skontroluje svoje vlastné úložisko. Ak stránka nie je dokončená, server
   vráti ďalšie `input_required` s rovnakým odkazom a klient už
   znovu nežiada o súhlas
   ([požiadavky v režime URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revízia 2026-07-28 odstránila `notifications/elicitation/complete` a pole
`elicitationId` . Klient zistí výsledok opakovaním pôvodnej
požiadavky a servery, ktoré potrebujú korelovať opakované pokusy, vložia vlastný identifikátor do
`requestState` ([položky 11 v zozname zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nečakajte na oznámenie o dokončení.

### Spustite laboratórne cvičenie s režimom URL

V `solution/python`, s prostredím z
[riešenie v jazyku Python](solution/python/README.md) aktívnym:

```powershell
python -W error url_client.py
```

Zadajte `open`. V predvolenom prehliadači sa otvorí stránka. Prihláste sa ako `local-process`,
zadajte vymyslený kľúč, napríklad `demo-key-12345` (8 až 64 písmen, číslic, spojovníkov alebo
podčiarkovníkov), a vyberte **Pripojiť**. Vráťte sa do terminálu a stlačte Enter.
Port a ID odkazu sa pri každom spustení líšia:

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

Ak stlačíte Enter skôr, než dokončíte, zobrazí sa druhý
`input_required` riadok a `The server says the browser step isn't finished yet.`
Spustite znova a zadajte `decline` a zobrazí sa jasný neúspešný výsledok:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Použite `--no-browser` na vypísanie URL namiesto otvorenia prehliadača. Pri HTTP
spustite `python -W error url_server.py --http` v jednom termináli a
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` v druhom.
Klient odošle `Bearer local-alice`, takže sa na stránke prihláste ako `local-alice`.
Tieto prihlasovacie údaje na výučbu sú verejné; skutočná stránka používa vlastné prihlásenie, napríklad
reláciu OpenID Connect.

### Ako laboratórne cvičenie spĺňa bezpečnostné pravidlá

Všetky pravidlá pochádzajú zo stránky
[s požiadavkami](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ak nie je uvedené inak.

| Pravidlo | Sila požiadavky | V tomto laboratórnom cvičení |
| --- | --- | --- |
| Uviesť, ktorý server žiada o informácie | Klient **MUST** | Výzva uvádza názov servera a jeho prenosový protokol. |
| Ponúknuť jasné možnosti odmietnutia a zrušenia | Klient **MUST** | `decline` a `cancel` vo výzve; `cancel` počas čakania. |
| Nevykonávať predbežné načítanie URL ani jej metadát | Klient **MUST NOT** | Klient sa nikdy nepripojí k stránke; testy počítajú každú požiadavku na stránku. |
| Neotvárať URL bez výslovného súhlasu | Klient **MUST NOT** | Iba `open` spustí prehliadač. |
| Zobraziť celú URL pred získaním súhlasu | Klient **MUST** | `Full URL:` riadok, v ktorom sú neznaky ASCII zapísané ako escape sekvencie. |
| Zvýrazniť doménu; upozorniť na Punycode | Klient **SHOULD** | `Destination: >>> host <<<` a upozornenia. |
| Otvoriť URL tak, aby klient ani model nevideli obsah alebo vstup | Klient **MUST** | Otvorí sa systémový prehliadač; klient nikdy nečíta stránku. |
| V URL nesmú byť údaje koncového používateľa ani predautentifikovaný prístup | Server **MUST NOT** | Odkaz obsahuje iba náhodné ID; stránka stále vyžaduje prihlásenie. |
| Používateľ, ktorý dokončí krok, je ten istý používateľ, ktorý ho začal | Server **MUST** | Prihlásený používateľ stránky musí byť totožný s volajúcim, ktorý vytvoril odkaz. |
| Naviazať vyžiadanie na identitu klienta a používateľa | Server **MUST** | Odkaz a zapečatený objekt `requestState` sú naviazané na volajúceho. |
| Poverenia neprechádzajú cez klienta; server ich klientovi neodosiela | **MUST** ([časť o tokoch OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Výsledok nástroja oznamuje iba to, že kľúč zostal na serveri. |
| Spracovať odmietnutie a zrušenie | Server **MUST** | Server zahodí odkaz a vráti chybový výsledok. |
| Mimo vývojového prostredia používať HTTPS | Server **SHOULD** | HTTP na adrese loopback je určené iba pre toto laboratórne cvičenie. |

Tieto voľby slúžia na precvičenie, nejde o pravidlá protokolu: každý odkaz funguje iba raz a
vyprší spolu so stavom požiadavky po desiatich minútach a stránka kontroluje `Host`
a `Origin` a odosiela `no-store` a používa reštriktívnu politiku zabezpečenia obsahu (CSP).
Režim URL sa pripája k službe tretej strany; nejde o prihlásenie k serveru MCP.
Servery **MUST NOT** sa nesmú spoliehať na režim URL pri autorizácii používateľov.

### Overenie režimu URL

V `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Očakávajte `Ran 27 tests` a `OK`. Testy odpovedajú za používateľa prostredníctvom vložených spätných volaní a simulujú prehliadač pomocou lokálneho HTTP klienta, takže sa neotvorí žiadny skutočný prehliadač.
a simulujú prehliadač pomocou lokálneho HTTP klienta, takže sa neotvorí žiadny skutočný prehliadač.
otvorí.

| Čo sa overuje | Testy v `test_url_mode.py` ak nie je uvedené inak |
| --- | --- |
| Miestne povolenie používateľa | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Presná cieľová adresa a súhlas | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Žiadne predbežné načítanie | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Nepriehľadná korelácia | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Tajný údaj zostáva mimo klienta | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Opakovanie pri zisťovaní výsledku; bez `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulár verzus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Odmietnutie je jasne neúspešným výsledkom | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Ten istý používateľ začína a dokončuje | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Neznámy `resultType` je neplatný | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Cvičenie na dosiahnutie rovnocennosti (Java)

Preneste klient režimu URL na moderné API Java SDK
(`io.modelcontextprotocol.modern`). Vzorové riešenie nájdete v
[klientovi režimu URL v jazyku Java](solution/java/README.md). Je to iba klient; komunikuje
s Pythonovým `url_server.py`.

1. Oznamte `elicitation.url` v možnostiach klienta pri každej požiadavke.
2. Keď nástroj vráti `input_required` s požiadavkou v režime URL, vypíšte
   názov servera, celú URL a hostiteľa, potom načítajte `open`, `decline`, alebo
   `cancel`.
3. URL otvorte až po `open`, pričom `java.awt.Desktop.browse` alebo tak, že ju
   vypíšete. Z klienta na ňu neposielajte žiadne HTTP požiadavky.
4. Zopakujte pôvodnú `tools/call` s novým ID požiadavky, rovnakými
   argumentmi, presným `requestState`, a `inputResponses.connect`.
5. Odmietnite každé `resultType` iné ako `complete` alebo `input_required`.
6. Nasmerujte ho na `url_server.py --http` a overte, že vypíše rovnaké riadky
   `complete:` a `error: decline:` ako klient v jazyku Python.

Vzorové riešenie obsahuje 4 testy JUnit a `parity_check.py` spúšťa 6 scenárov
ktoré porovnávajú výpisy Java a Python po jednotlivých riadkoch. Zostáva jeden nedostatok:
Java SDK 2.2.0 prijíma výsledok bez `resultType` ako `complete`, a to aj zo servera
z 2026-07-28, a test rovnocennosti to zaznamenáva. Otvorenie skutočného prehliadača je
**NEOVERENÉ**; automatické kontroly používajú `--no-browser`.

## Čo toto nahrádza

Vyžiadanie používa aktuálny vzor
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Tým sa zastarané dátové časti Sampling ani Roots nestávajú odporúčanými API.
Na generovanie modelu použite existujúceho
[klientov s priamym poskytovateľom](../03-llm-client/README.md) alebo
[zavolajte model priamo (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Na poskytnutie kontextu použite [argumenty dokumentov zo zoznamu povolených](../17-stateless-core/README.md).
Pozrite si [kde bola presunutá lekcia 3.14](../14-sampling/README.md) a
[zastaraný register](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Pôvod zdrojov

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  a `src/mcp/server/mcpserver/tools/base.py`;
  [príručku MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  a `packages/server/src/server/requestStateCodec.ts`
  ([zdroj](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  a `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([zdroj](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Režim URL používa nainštalované `mcp==2.3.0` typy `ElicitRequestURLParams` a
  `InputRequiredResult` (`mcp_types/_types.py`). Možnosť klienta pochádza
  z `ClientSession` (`mcp/client/session.py`), ktorá deklaruje režimy formulára a URL spoločne vždy, keď je nastavené
  je nastavené. `elicitation_callback` je nastavené.
- Špecifikácia: [vyžiadanie](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [požiadavky s viacerými spiatočnými cestami (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` pravidlá](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  a [záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Zaznamenané spustenia a obmedzenia sú uvedené v [správe o migrácii](../../working/mcp-2026-07-28-migration.md).
Vráťte sa na [výučbovú cestu modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->