# Viacnásobná výmena požiadaviek používateľa

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Požiadajte používateľa o výber štýlu poznámky bez toho, aby ste ponechali pôvodnú požiadavku nástroja
otvorenú. Server vráti `input_required`; klient získa rozhodnutie a
odošle novú požiadavku s novým ID. Nástroj iba zobrazí ukážku textu: nezavolá
model, neuloží súbor ani nevykoná žiadnu akciu v reálnom svete.

## Ciele vzdelávania

- Oznamte podporu vyžiadania údajov vo formulári v možnostiach klienta pri každej požiadavke.
- Rozpoznajte `input_required`, `inputRequests`, ako aj chránený `requestState`.
- Vráťte stav bez zmien pomocou `inputResponses` a nového ID JSON-RPC.
- Spracujte prijatie, odmietnutie, zrušenie, chybné odpovede a stav po vypršaní platnosti.
- Naviažte pokračovanie na volajúceho a argumenty bez tvrdenia, že sa tým zabraňuje
  opakovaniu požiadavky, ani bez toho, aby sa vstup používateľa považoval za oprávnenie.
- Odmietnite hodnotu `resultType` ktorú váš klient nerozpozná, namiesto toho, aby ste ju považovali
  za dokončenú.
- Získajte tajný údaj pomocou vyžiadania cez URL: zobrazte presnú adresu, požiadajte
  o súhlas, nikdy ju vopred nenačítavajte a zopakujte pôvodnú požiadavku, aby ste zistili výsledok.

## Predpoklady

Dokončite [lekciu pre klienta](../02-client/README.md) a
[bezstavové požiadavky](../17-stateless-core/README.md). Vyberte implementáciu:

| Jazyk | Prostredie | Pripnutá súprava SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v jazyku Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulárne balíky 2.4.0; adaptér Node 2.1.2 | [Riešenie v jazyku TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` a integrácia ASP.NET Core 2.4.1 | [Riešenie v jazyku C# riešenie](solution/dotnet/README.md) |

Nevyžadujú sa cloudové zdroje ani prihlasovacie údaje k modelu. Ide o verzie
cieľových závislostí v repozitári, nie o najstaršie podporované vydania; pozrite si
[tabuľku minimálnych podporovaných verzií](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java má iba klienta pre režim URL; pozrite si
[Cvičenie na dosiahnutie rovnakej funkčnosti (Java)](#parity-exercise-java). Rust tu nie je implementovaný;
jeho neprítomnosť neznamená, že súprava SDK danú funkciu nepodporuje.

## Spustenie a sledovanie výmeny

Postupujte podľa súboru README pre svoj jazyk. Klient predvolene spúšťa skutočný server STDIO.
V prípade HTTP spustite server pomocou `--http`, potom odovzdajte
`--url http://127.0.0.1:8018/mcp` klientovi.

| Fáza | Skutočné správanie |
| --- | --- |
| Pred vstupom | Klient zavolá `preview_note` s `topic: "MCP"` metadátami možností vyžiadania údajov vo formulári. |
| Vyžaduje sa vstup | Server dokončí danú požiadavku pomocou `resultType: "input_required"`, teda `style` požiadavky na vstup, ktorej metóda je `elicitation/create`, a chráneného stavu pokračovania. |
| Rozhodnutie používateľa | Klient požiada o `brief`, `detailed`, `decline`, alebo `cancel`. Nerozpoznaný vstup neznamená súhlas. Server neodosiela požiadavku klientovi. |
| Opakovanie | Klient zavolá ten istý nástroj s rovnakými argumentmi, novým ID JSON-RPC, presným `requestState`a `inputResponses.style`. Všetky povinné metadáta sa odošlú znova. |
| Dokončenie | Server overí stav a odpoveď, potom vráti `resultType: "complete"`. Prijatím `brief` vznikne `brief note about MCP`; odmietnutie/a zrušenie vrátia chybový výsledok bez poznámky. |

Python a TypeScript výslovne zobrazujú obe volania. C# používa obslužnú rutinu svojej súpravy SDK pre
vyžiadanie údajov a automatické opakovanie; testy prenosu overujú nové ID,
nezmenený stav, argumenty a odpoveď so vstupom, namiesto toho, aby ich predpokladali.

Požiadavka na vstup z formulára bez príslušnej možnosti vráti `-32021`. Python a C#
ju výslovne kontrolujú pri každom volaní nástroja. Pomocná funkcia TypeScriptu na vyžiadanie údajov ju kontroluje
pri vrátení požiadavky na vstup, a to aj pri opätovnom vyžiadaní po chýbajúcej odpovedi.
Nevyžaduje vyžiadanie údajov, ak sa vracia už dokončená ukážka. Všetci traja
klienti súprav SDK naďalej oznamujú podporu formulárov aj pri opakovaných požiadavkách.

### Overte `resultType` pred vykonaním akcie

V [základnom protokole](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
platia pre výsledky tri pravidlá:

- Výsledok **MUSÍ** obsahovať `resultType`. Server používajúci revíziu 2026-07-28,
  ktorý ho vynechá, odoslal neplatný výsledok.
- Hodnota `resultType` ktorú klient nerozpozná, **SA MUSÍ** považovať za
  neplatnú. Podporovaná množina zahŕňa základné hodnoty, `complete` a
  `input_required`, ako aj hodnoty z rozšírení oznámených prostredníctvom
  možností. Tento klient žiadne neoznamuje.
- Klienti **MUSIA** považovať chýbajúce `resultType` za `complete` platné iba kvôli
  spätnej kompatibilite so servermi používajúcimi staršie revízie protokolu, ktoré
  toto pole neodosielajú.

Súprava SDK Python odmietne výsledok nástroja bez `resultType` pri pripojení k serveru s verziou 2026-07-28,
ale prijme neznámy reťazec, napríklad `"mystery"`. Klienti v jazyku Python
túto medzeru odstraňujú jednoduchou `known()` kontrolou, ktorá vyvolá chybu
namiesto zobrazenia výsledku. `test_result_type.py` overuje oba prípady voči
skutočnému serveru.

## Chráňte stav pokračovania

> [!WARNING]
> Režim HTTP používa verejné identifikátory určené na výučbu `Bearer local-alice` a
> `Bearer local-bob`. Nejde o produkčné overovanie totožnosti: iný miestny
> používateľ sa môže vydávať za ktoréhokoľvek z nich. Servery počúvajú iba na rozhraní loopback, obmedzujú hlavičku Host
> a odmietajú hlavičky Origin prehliadača. Nevystavujte ich ani netunelujte.

Server odvodzuje totožnosť na tejto miestnej hranici, nikdy nie z `clientInfo`
ani z argumentu nástroja. STDIO využíva hranicu procesu a `local-process`.
Produkčné nasadenia vyžadujú nezávisle overené prihlasovacie údaje a autorizáciu
pri každom volaní.

| Implementácia | Ochrana stavu |
| --- | --- |
| Python | `RequestStateSecurity` s náhodným kľúčom platným iba počas procesu, uplynutím platnosti, väzbou na požiadavku súpravy SDK a spätným volaním na naviazanie volajúceho. |
| TypeScript | `createRequestStateCodec` s náhodným kľúčom a uplynutím platnosti; podpísané naviazanie na volajúceho a metódu/a chránené hodnoty témy nástroja sa kontrolujú pri opakovaní. Token je podpísaný,/nie zašifrovaný. **nie je šifrovaný**. |
| C# | Dočasná ochrana údajov ASP.NET Core s časovým obmedzením; chránený volajúci, metóda, nástroj a téma sa kontrolujú pri opakovaní. Kľúče sa do profilu používateľa neukladajú. |

Platnosť stavu vyprší po desiatich minútach. Testy nastavia `SAMPLE_STATE_TTL_SECONDS=1` na
a overia uplynutie platnosti bez dlhého čakania. Všetky implementácie po
reštarte stratia svoje kľúče. Skutočné nasadenie s viacerými inštanciami vyžaduje bezpečne zdieľané kľúče a
jednotnú hranicu identity.

Tokeny ponechajte pre klientov nepriehľadné a nevkladajte do nich tajné údaje. Integrita a
uplynutie platnosti neznamenajú, že token možno použiť iba raz. Test zámerne
zopakuje platné pokračovanie a dostane rovnakú neškodnú ukážku. Nástroj, ktorý mení stav, by
potreboval trvalú idempotenciu viazanú na volajúceho alebo transakčné spotrebovanie jednorazového nonce.
Overenie vstupu a súhlas používateľa nenahrádzajú autorizáciu.

## Overte správanie

Každý jazyk spúšťa rovnakých päť testov voči skutočnému serveru svojej súpravy SDK. Testy pokrývajú
oba prenosy, skutočných klientov súprav SDK, deklarované možnosti, prijatie,/odmietnutie,/
zrušenie, neplatné štýly, chýbajúce odpovede, neoprávnené zmeny, zmeny volajúceho/a témy,
uplynutie platnosti a bezpečné opakovanie. Presmerovávací záznamník HTTP kontroluje nové ID pri opakovaní zo strany klienta súpravy SDK a presné vrátenie stavu. Testy poskytujú deterministické odpovede iba
klientovi spustenému testom; bežný klient čaká na výber používateľa.
Použite Inspector 2.18.0 v modernom režime na nájdenie každého servera a zobrazenie zoznamu

Zaznamenaná kontrola Inspector 2.17.0 pokrývala `preview_note`.
vyhľadanie nástrojov, **nie však interaktívne dokončenie MRTR;**, na úplnú výmenu vstupov použite klienta súpravy SDK alebo testy.
Testy HTTP sa spúšťajú až po tom, čo server odpovie na skutočnú

požiadavku. Zdieľaná `server/discover`
pomocná funkcia opakuje požiadavku s oneskorením až 20 `readiness.py` sekúnd a potom zlyhá s poslednou chybou, takže pomalý počítač nespôsobí
falošné zlyhanie. Servery začnú počúvať ešte pred vypísaním svojej adresy URL.
Požiadajte v prehliadači bez odhalenia prihlasovacích údajov

## Formulár je ako odpoveď na otázku recepčného nahlas: recepčný

počuje vašu odpoveď a odovzdá ju ďalej. Režim URL je ako situácia, keď vás recepčný nasmeruje
do súkromnej kabínky banky. Zadatím PIN-u do
kabínky zabezpečíte, že ho recepčný nikdy nepočuje. Keď sa vrátite,
recepčný sa znova opýta banky a banka oznámi, či ste skončili.
V tomto laboratórnom cvičení je recepčným klient MCP, kabínkou je malá stránka, ktorú

server hostuje na adrese
, a opätovné opýtanie je opakovanie pôvodného volania `127.0.0.1`nástroja. Nástroj
potrebuje vymyslený kľúč API, aby vrátil `demo_forecast` vymyslenú predpoveď počasia. Kľúč sa nikdy nedostane ku klientovi, do jeho záznamov ani k modelu.
Táto časť je implementovaná iba v jazyku Python.
Výber režimu formulára alebo URL

### Režim formulára

| | Režim URL (`preview_note`) | Server odošle (`demo_forecast`) |
| --- | --- | --- |
| , a | `mode: "form"`, `message`, a `requestedSchema` | `mode: "url"`, `message`; bez polí `url`Používateľ odpovie |
| vo vlastnom rozhraní klienta | na stránke servera v prehliadači | Klient vráti |
| s | `accept` , alebo `content`, `decline`, iba súhlas `cancel` | `accept` (, alebo), `decline`; bez obsahu `cancel`Kto vidí odpoveď |
| Najprv klient, potom server | Iba server | Použitie |
| Nedôverné voľby, napríklad štýl poznámky | Heslá, kľúče API, prístupové tokeny, platobné údaje | Vyžaduje súhlas klienta |
| prázdny | `elicitation.form` (objekt znamená aj formulár `elicitation` Servery) | `elicitation.url` |

> [!IMPORTANT]
> NESMÚ **používať režim formulára na vyžiadanie hesiel, kľúčov API, prístupových** tokenov ani platobných údajov a
> MUSIA **pre ne použiť režim URL** Vyžiadanie údajov: model interakcie s používateľom
> ([Do formulára nikdy nepridávajte pole pre heslo, ani v ukážke.](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Postup výmeny

### Vyjadrite súhlas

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

1. **Klient deklaruje.** v možnostiach každej požiadavky
   `{"elicitation": {"form": {}, "url": {}}}` . Servery
   `_meta["io.modelcontextprotocol/clientCapabilities"]`NESMÚ **odoslať režim, ktorý klient nepodporuje**
   možnosti
   ([Bez](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   server vráti chybu `url`a nevytvorí odkaz. Neexistuje náhradný formulár, `-32021` pretože tajný údaj nemožno zadávať cez formulár. Súprava SDK Python oznamuje oba režimy
   `data.requiredCapabilities` vždy, keď odovzdáte ľubovoľné
   , takže
   ruší `elicitation_callback`požiadavky na formulár, ktoré nedokáže zobraziť. `url_client.py` Nepriehľadne prepojte požiadavku
   Odkaz sa končí náhodným 32-znakovým ID. Neobsahuje
2. **používateľské meno, mesto ani kľúč. Server si vo vlastnej pamäti uchováva vlastníka a čas uplynutia platnosti a vloží rovnaké ID do.** , ktoré
   ho zapečatí, takže
   klient ho nemôže prečítať ani zmeniť. `requestState`Požiadajte o súhlas `MCPServer` Klient zobrazí, ktorý server žiada o zadanie, dôvod,
   celú URL a zvýrazneného hostiteľa spolu s upozorneniami na Punycode, text
3. **pred.** a stránky, ktoré nepoužívajú HTTPS. Iba
   otvorí prehliadač; každá iná
   odpoveď znamená zrušenie. Klient nikdy nenačítava URL ani jej metadáta. `@`Dokončite proces mimo pásma `open` Stránka prijme kľúč iba od tej istej osoby,
   ktorá začala požiadavku, iba z vlastného pôvodu a iba raz.
4. **Opakujte požiadavku, aby ste zistili výsledok.** znamená „Súhlasím“, nie „Dokončil/a som“.
   Klient zopakuje pôvodné
5. **s novým ID JSON-RPC,.** `accept` rovnakými argumentmi, presným
   a `tools/call` Server skontroluje vlastné úložisko. Ak proces na stránke nie je dokončený, server
   vráti ďalšie `requestState`s rovnakým odkazom a klient znova `inputResponses.connect`.
   nepožiada o súhlas
   Požiadavky v režime URL `input_required` Revízia 2026-07-28 odstránila
   a pole
   ([. Klient zistí výsledok opakovaním pôvodnej](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

požiadavky a servery, ktoré potrebujú spájať opakované požiadavky, vkladajú vlastný identifikátor do `notifications/elicitation/complete` položky 11 denníka zmien
`elicitationId` Nečakajte na oznámenie o dokončení.
Požiadajte v prehliadači bez odhalenia prihlasovacích údajov
`requestState` ([položka 11 denníka zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nečakajte na oznámenie o dokončení.

### Spustite laboratórne cvičenie režimu URL

V `solution/python`, s prostredím z
[Riešenie v Pythone](solution/python/README.md) aktívnym:

```powershell
python -W error url_client.py
```

Zadajte `open`. Predvolený prehliadač otvorí stránku. Prihláste sa ako `local-process`,
zadajte vymyslený kľúč, napríklad `demo-key-12345` (8 až 64 písmen, číslic, pomlčiek alebo
podčiarkovníkov)a vyberte **Pripojiť**. Vráťte sa do terminálu a stlačte Enter.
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
Spustite znova a zadajte `decline` aby ste videli jasný neúspešný výsledok:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Použite `--no-browser` na vypísanie URL namiesto otvorenia prehliadača. Pre HTTP
spustite `python -W error url_server.py --http` v jednom termináli a
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` v inom.
Klient odošle `Bearer local-alice`, preto sa na stránke prihláste ako `local-alice`.
Tieto prihlasovacie údaje na ukážku sú verejné; skutočná stránka používa vlastné prihlásenie, napríklad
reláciu OpenID Connect.

### Ako laboratórne cvičenie spĺňa bezpečnostné pravidlá

Všetky pravidlá pochádzajú zo
[stránky elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ak nie je uvedené inak.

| Pravidlo | Úroveň | V tomto cvičení |
| --- | --- | --- |
| Zobraziť, ktorý server požaduje informácie | Klient **MUSÍ** | Výzva uvádza názov servera a jeho transport. |
| Ponúknuť jasné možnosti odmietnutia a zrušenia | Klient **MUSÍ** | `decline` a `cancel` pri výzve; `cancel` počas čakania. |
| Nenačítavať vopred URL ani jej metadáta | Klient **NESMIE** | Klient sa nikdy nepripája k stránke; testy počítajú každú požiadavku na stránku. |
| Neotvárať URL bez výslovného súhlasu | Klient **NESMIE** | Iba `open` spustí prehliadač. |
| Zobraziť celú URL pred súhlasom | Klient **MUSÍ** | `Full URL:` riadok, v ktorom sú znaky mimo ASCII zakódované. |
| Zvýrazniť doménu; upozorniť na Punycode | Klient **MAL BY** | `Destination: >>> host <<<` a upozornenia. |
| Otvoriť URL tak, aby klient ani model nevideli obsah ani vstup | Klient **MUSÍ** | Otvorí ju systémový prehliadač; klient stránku nikdy nečíta. |
| V URL nesmú byť údaje koncového používateľa ani predautentifikovaný prístup | Server **NESMIE** | Odkaz obsahuje iba náhodné ID; stránka stále vyžaduje prihlásenie. |
| Používateľ, ktorý dokončí krok, je ten istý, ktorý ho začal | Server **MUSÍ** | Prihlásenie na stránke sa musí zhodovať s volajúcim, ktorý vytvoril odkaz. |
| Naviazať elicitation na identitu klienta a používateľa | Server **MUSÍ** | Odkaz a zapečatené `requestState` sú naviazané na volajúceho. |
| Prihlasovacie údaje neprechádzajú cez klienta; server ich klientovi neodosiela | **MUSÍ** ([časť o tokoch OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Výsledok nástroja uvádza iba to, že kľúč zostal na serveri. |
| Spracovať odmietnutie a zrušenie | Server **MUSÍ** | Server zahodí odkaz a vráti chybový výsledok. |
| Mimo vývoja používať HTTPS | Server **MAL BY** | Loopback HTTP je určené iba pre toto cvičenie. |

Tieto voľby sú praktické cvičenia, nie pravidlá protokolu: každý odkaz funguje raz a
po desiatich minútach vyprší spolu so stavom požiadavky a stránka kontroluje `Host`
a `Origin` a odosiela `no-store` a reštriktívnu zásadu zabezpečenia obsahu.
Režim URL sa pripája k službe tretej strany; nejde o prihlásenie na server MCP.
Servery **NESMÚ** spoliehať sa na režim URL pri autorizácii používateľov pre vlastné potreby.

### Overenie režimu URL

V `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Očakávajte `Ran 27 tests` a `OK`. Testy odpovedajú za používateľa prostredníctvom vložených
spätných volaní a fungujú ako prehliadač pomocou lokálneho HTTP klienta, takže sa neotvorí
žiadny skutočný prehliadač.

| Čo je overené | Testy v `test_url_mode.py` ak nie je uvedené inak |
| --- | --- |
| Miestne povolenie | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Presný cieľ a súhlas | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Žiadne predbežné načítanie | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Nepriehľadná korelácia | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Tajomstvo zostáva mimo klienta | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Opakovanie pre výsledok; bez `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulár verzus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Odmietnutie je jasný neúspešný výsledok | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Ten istý používateľ začne aj dokončí | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Neznámy `resultType` je neplatný | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Cvičenie parity (Java)

Preneste klienta režimu URL do moderného API Java SDK
(`io.modelcontextprotocol.modern`). Vypracované riešenie nájdete v
[Klient Java režimu URL](solution/java/README.md). Je to iba klient; komunikuje
s Pythonom `url_server.py`.

1. Inzerujte `elicitation.url` v možnostiach klienta pri každej požiadavke.
2. Keď nástroj vráti `input_required` s požiadavkou režimu URL, vypíšte
   názov servera, celú URL a hostiteľa, potom si prečítajte `open`, `decline`, alebo
   `cancel`.
3. URL otvorte až po `open`, pomocou `java.awt.Desktop.browse` alebo jej vypísaním. Klient jej nesmie odoslať žiadnu požiadavku HTTP.
   Zopakujte pôvodnú
4. s novým ID požiadavky, rovnakými `tools/call` argumentmi, presným
   , a `requestState`Odmietnite každé `inputResponses.connect`.
5. iné než `resultType` alebo `complete` Nasmerujte ho na `input_required`.
6. a overte, že vypíše rovnaké `url_server.py --http` a
   `complete:` riadky ako klient Pythonu. `error: decline:` Vypracované riešenie obsahuje 4 testy JUnit a

spúšťa 6 scenárov `parity_check.py` ktoré porovnávajú prepisy Javy a Pythonu riadok po riadku. Zostáva jedna medzera:
Java SDK 2.2.0 prijíma výsledok bez
ako `resultType` , dokonca aj zo servera `complete`z 2026-07-28, a test parity to zaznamenáva. Otvorenie skutočného prehliadača je
NEOVERENÉ
**automatizované kontroly používajú**; Čo toto nahrádza `--no-browser`.

## Elicitation používa aktuálny

vzor MRTR
[Nepremieňa zastarané payloady Sampling alebo Roots na odporúčané API.](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Na generovanie modelu použite existujúcich
klientov priamych poskytovateľov
[alebo](../03-llm-client/README.md) zavolajte model priamo
[Pre kontext použite (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
argumenty dokumentov zo zoznamu povolených [Pozrite si](../17-stateless-core/README.md).
kde lekcia 3.14 presunula [a](../14-sampling/README.md) zastaraný register
[Pôvod zdrojov](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## a

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  Sprievodca MRTR `src/mcp/server/mcpserver/tools/base.py`;
  [a](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  zdroj `packages/server/src/server/requestStateCodec.ts`
  ([a](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  zdroj `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([Režim URL používa nainštalované](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- typy `mcp==2.3.0` a `ElicitRequestURLParams` . Možnosť klienta pochádza
  `InputRequiredResult` (`mcp_types/_types.py`)z
  , ktorý deklaruje režimy formulára a URL spoločne vždy, keď je `ClientSession` (`mcp/client/session.py`)nastavené.
  Špecifikácia: `elicitation_callback` elicitation
- viacnásobné spiatočné požiadavky [SEP-2322](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [pravidlá (a)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  Zaznamenané spustenia a obmedzenia sú uvedené v [správe o migrácii](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Vráťte sa na [vzdelávaciu cestu modulu](../../working/mcp-2026-07-28-migration.md).
Zdrojové informácie [materiály modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->