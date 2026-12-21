# Vícekolový vstup uživatele

Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Požádejte uživatele, aby zvolil styl poznámky, aniž byste ponechali původní požadavek nástroje
otevřený. Server vrátí `input_required`; klient získá rozhodnutí a
opakuje požadavek s novým ID. Nástroj pouze zobrazí náhled textu: nevolá
model, neukládá soubor ani neprovádí akci v reálném světě.

## Cíle výuky

- Oznamte vyžádání vstupu z formuláře v možnostech klienta u každého požadavku.
- Rozpoznávejte `input_required`, `inputRequests`a chráněný `requestState`.
- Beze změny zopakujte stav pomocí `inputResponses` a nového ID JSON-RPC.
- Zpracujte přijetí, odmítnutí, zrušení, chybné odpovědi a stav po vypršení platnosti.
- Propojte pokračování s volajícím a argumenty, ale netvrďte, že tím bráníte opakovanému přehrání
  ani nepovažujte vstup uživatele za oprávnění.
- Odmítněte `resultType` kterému váš klient nerozumí, místo abyste jej považovali
  za dokončený.
- Získejte tajný údaj pomocí vyžádání vstupu v režimu URL: zobrazte přesnou adresu, požádejte
  o souhlas, nikdy ji nenačítejte předem a pro zjištění výsledku zopakujte původní požadavek.

## Předpoklady

Dokončete [lekci pro klienta](../02-client/README.md) a
[bezstavové požadavky](../17-stateless-core/README.md). Zvolte implementaci:

| Jazyk | Běhové prostředí | Připnutá sada SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Řešení v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulární balíčky 2.4.0; adaptér Node 2.1.2 | [Řešení v TypeScriptu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` a integrace ASP.NET Core 2.4.1 | [Řešení v# jazyce C](solution/dotnet/README.md) |

Nejsou potřeba cloudové prostředky ani přihlašovací údaje k modelu. Jde o verze
připnuté pro repozitář, nikoli o nejstarší podporované verze; viz
[tabulka minimálních podporovaných verzí](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java má pouze klienta pro režim URL; viz
[Cvičení parity (Java)](#parity-exercise-java). Rust zde není implementován;
jeho absence nedokládá omezení funkcí sady SDK.

## Spuštění a sledování výměny

Postupujte podle souboru README svého jazyka. Klient ve výchozím nastavení spustí skutečný server STDIO.
Pro HTTP spusťte server pomocí `--http`a pak předejte
`--url http://127.0.0.1:8018/mcp` klientovi.

| Fáze | Skutečné chování |
| --- | --- |
| Před zadáním vstupu | Klient zavolá `preview_note` s `topic: "MCP"` a metadaty možností vyžádání vstupu z formuláře. |
| Je vyžadován vstup | Server dokončí tento požadavek pomocí `resultType: "input_required"`, což je `style` požadavek na vstup s metodou `elicitation/create`a chráněným stavem pokračování. |
| Rozhodnutí uživatele | Klient požádá o `brief`, `detailed`, `decline`nebo `cancel`. Nerozpoznaný vstup neznamená souhlas. Server neodesílá žádný požadavek klientovi. |
| Opakování | Klient zavolá stejný nástroj se stejnými argumenty, novým ID JSON-RPC, přesně stejným `requestState`a `inputResponses.style`. Všechna povinná metadata se odešlou znovu. |
| Dokončení | Server ověří stav a odpověď a poté vrátí `resultType: "complete"`. Přijetí `brief` vede k výsledku `brief note about MCP`; odmítnutí/a zrušení vedou k chybovému výsledku bez poznámky. |

Python a TypeScript zobrazují oba požadavky výslovně. C# používá obslužnou rutinu vyžádání vstupu své sady SDK
a automatické opakování; testy komunikace ověřují nové ID,
nezměněný stav, argumenty a odpověď se vstupem, místo aby je pouze předpokládaly.

Požadavek na vstup z formuláře bez této možnosti vrátí `-32021`. Python a C#
ji výslovně kontrolují při každém volání nástroje. Pomocná funkce vyžádání vstupu v TypeScriptu kontroluje
při vracení požadavku na vstup, včetně opakované výzvy při chybějící odpovědi.
Nevyžaduje vyžádání vstupu, pokud vrací již dokončený náhled. Všichni tři
klienti sad SDK i při opakovaných požadavcích nadále oznamují podporu formulářů.

### Ověřte `resultType` než začnete jednat

Základní [protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
stanoví pro výsledky tři pravidla:

- Výsledek **MUSÍ** obsahovat `resultType`. Server používající revizi 2026-07-28,
  který tuto položku vynechá, odeslal neplatný výsledek.
- Hodnota `resultType` kterou klient nerozpozná, **MUSÍ** být považována za
  neplatnou. Podporovaná množina zahrnuje základní hodnoty, `complete` a
  `input_required`, a také hodnoty z rozšíření oznámených prostřednictvím
  možností. Tento klient žádné neoznamuje.
- Klienti **MUSÍ** považovat chybějící `resultType` za `complete` platné pouze
  kvůli zpětné kompatibilitě se servery používajícími starší revize protokolu, které
  toto pole neposílají.

Sada SDK pro Python odmítá výsledek nástroje bez `resultType` při připojení podle verze 2026-07-28,
ale přijme neznámý řetězec, například `"mystery"`. Klienti v Pythonu
tuto mezeru řeší jednoduchou `known()` kontrolou, která vyvolá chybu
místo vypsání výsledku. `test_result_type.py` ověřuje oba případy vůči
skutečnému serveru.

## Chraňte stav pokračování

> [!WARNING]
> Režim HTTP používá veřejné výukové identity `Bearer local-alice` a
> `Bearer local-bob`. Nejde o ověřování vhodné pro produkční prostředí: jiný místní
> uživatel se může vydávat za kteroukoli z nich. Naslouchající servery se vážou na loopback, omezují Host
> a odmítají hlavičky Origin z prohlížeče. Nevystavujte je ani netunelujte.

Server odvozuje identitu na této místní hranici, nikdy z `clientInfo`
ani z argumentu nástroje. STDIO využívá hranici procesu a `local-process`.
Produkční nasazení vyžadují nezávisle ověřené přihlašovací údaje a autorizaci
pro každé volání.

| Implementace | Ochrana stavu |
| --- | --- |
| Python | `RequestStateSecurity` s náhodným klíčem platným jen po dobu procesu, expirací, vazbou na požadavek sady SDK a zpětným voláním pro vazbu na volajícího. |
| TypeScript | `createRequestStateCodec` s náhodným klíčem a expirací; podepsané vázání metody/na volajícího spolu s chráněnými hodnotami nástroje/a tématu, které se kontrolují při opakování. Token je podepsán, **nikoli zašifrován**. |
| C# | Dočasná ochrana dat ASP.NET Core s časovým limitem; chráněný volající, metoda, nástroj a téma se ověřují při opakování. Do profilu uživatele se nezapisují žádné klíče. |

Platnost stavu vyprší po deseti minutách. Testy nastavují `SAMPLE_STATE_TTL_SECONDS=1` na
a ověřují tak expiraci bez dlouhého čekání. Všechny implementace po
restartu přijdou o klíče. Skutečné nasazení na více instancích vyžaduje bezpečně sdílené klíče a
jednotnou hranici identity.

Tokeny ponechte pro klienty neprůhledné a nevkládejte do nich tajné údaje. Integrita a
expirace neznamenají, že lze token použít jen jednou. Test záměrně znovu přehraje platné
pokračování a obdrží stejný neškodný náhled. Měnily-li by se data, nástroj by
potřeboval trvalou idempotenci vázanou na volajícího nebo transakční spotřebování nonce.
Ověřování vstupu a souhlas uživatele nenahrazují autorizaci.

## Ověření chování

Každý jazyk spouští stejných pět testů proti skutečnému serveru sady SDK. Testy pokrývají
oba přenosy, skutečné klienty sady SDK, deklarované možnosti, přijetí/odmítnutí/
zrušení, neplatné styly, chybějící odpovědi, neoprávněnou změnu, změnu volajícího/nebo tématu,
expiraci a bezpečné opakované přehrání. Předávací záznamník HTTP kontroluje nové ID opakovaného požadavku klienta sady SDK a přesnou kopii stavu. Testy poskytují deterministické odpovědi pouze
klientovi spuštěnému testem; běžný klient čeká na volbu uživatele.
spuštěnému testem; běžný klient čeká na volbu uživatele.

Pomocí Inspector 2.18.0 v moderním režimu vyhledejte jednotlivé servery a vypište `preview_note`.
Zaznamenaná kontrola Inspector 2.17.0 ověřila **vyhledání nástrojů,**, nikoli interaktivní dokončení MRTR;
pro celý cyklus zadávání vstupu použijte klienta sady SDK nebo testy.

Testy HTTP se spouštějí až poté, co server odpoví na skutečný `server/discover`
požadavek. Sdílená `readiness.py` pomocná funkce opakuje požadavek s prodlevami po dobu až 20
sekund a poté skončí s poslední chybou, takže pomalejší počítač nezpůsobí
falešné selhání. Servery také začnou naslouchat ještě před vypsáním své adresy URL.

## Požádejte v prohlížeči, aniž byste odhalili přihlašovací údaje

Formulář je jako odpovědět nahlas na otázku recepčního: recepční
slyší vaši odpověď a předá ji dál. Režim URL je jako když vás recepční nasměruje
do soukromé kabinky banky. Zadáte PIN v
kabince a recepční ho nikdy neuslyší. Až se vrátíte,
recepční se znovu zeptá banky a banka sdělí, zda jste skončili.

V této laboratoři je recepční klient MCP, kabinka je malá stránka, kterou
server hostuje na `127.0.0.1`, a opětovné dotázání je opakováním původního volání
nástroje. Tento `demo_forecast` nástroj potřebuje smyšlený klíč API, aby vrátil
smyšlenou předpověď počasí. Klíč se nikdy nedostane ke klientovi, do jeho protokolů ani k modelu.
Tato část je implementována pouze v Pythonu.

### Zvolte režim formuláře nebo URL

| | Režim formuláře (`preview_note`) | Režim URL (`demo_forecast`) |
| --- | --- | --- |
| Server odešle | `mode: "form"`, `message`a `requestedSchema` | `mode: "url"`, `message`a `url`; žádná pole |
| Odpověď uživatele | Ve vlastním uživatelském rozhraní klienta | Na stránce serveru v prohlížeči |
| Klient vrátí | `accept` s `content`, `decline`nebo `cancel` | `accept` (pouze souhlas), `decline`nebo `cancel`; žádný obsah |
| Kdo odpověď uvidí | Klient a poté server | Pouze server |
| Použijte pro | Necitlivé volby, například styl poznámky | Hesla, klíče API, přístupové tokeny a platební údaje |
| Výslovný souhlas klienta | `elicitation.form` (prázdný `elicitation` objekt také znamená režim formuláře) | `elicitation.url` |

> [!IMPORTANT]
> Servery **NESMÍ** používat režim formuláře k vyžádání hesel, klíčů API, přístupových
> tokenů ani platebních údajů a **MUSÍ** pro ně použít režim URL
> ([Vyžádání vstupu: model interakce s uživatelem](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nikdy do formuláře nepřidávejte pole pro heslo, a to ani v ukázce.

### Postup výměnou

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

1. **Přihlaste se k odběru.** Klient deklaruje
   `{"elicitation": {"form": {}, "url": {}}}` v každém požadavku
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servery **NESMÍ**
   odeslat režim, který klient nepodporuje
   ([možností](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Bez `url`server vrátí chybu `-32021` s
   `data.requiredCapabilities` a nevytvoří žádný odkaz. Neexistuje záložní možnost formuláře,
   protože tajný údaj nelze zadávat prostřednictvím formuláře. Sada SDK pro Python oznamuje oba režimy
   vždy, když předáte jakékoli `elicitation_callback`, takže `url_client.py` ruší
   požadavky s formulářem, které nevykresluje.
2. **Zachovávejte neprůhlednou korelaci.** Odkaz končí náhodným ID o délce 32 znaků. Neobsahuje
   žádné jméno uživatele, město ani klíč. Server uchovává vlastníka a dobu platnosti ve své
   paměti a stejné ID vkládá do `requestState`, což `MCPServer` zapečetí, takže
   klient je nemůže přečíst ani změnit.
3. **Požádejte o souhlas.** Klient zobrazí, který server žádá o souhlas, důvod,
   celou adresu URL a zvýrazněného hostitele spolu s upozorněními na Punycode, text
   před `@`a stránky bez HTTPS. Pouze `open` otevře prohlížeč; jakákoli jiná
   odpověď znamená zrušení. Klient nikdy nenačítá adresu URL ani její metadata.
4. **Dokončete proces mimo pásmo.** Stránka přijme klíč pouze od stejné osoby,
   která zahájila požadavek, pouze ze svého vlastního zdroje a pouze jednou.
5. **Opakujte požadavek, abyste zjistili výsledek.** `accept` znamená „souhlasím“, nikoli „dokončil jsem“.
   Klient zopakuje původní `tools/call` s novým ID JSON-RPC,
   stejnými argumenty, přesně stejným `requestState`a `inputResponses.connect`.
   Server zkontroluje vlastní úložiště. Pokud stránka není dokončena, server
   vrátí další `input_required` se stejným odkazem a klient znovu
   nepožádá o souhlas
   ([požadavky v režimu URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revize 2026-07-28 odstranila `notifications/elicitation/complete` a pole
`elicitationId` . Klient zjistí výsledek opakováním původního
požadavku a servery, které potřebují propojit opakované požadavky, vkládají vlastní identifikátor do
`requestState` ([položky 11 changelogu](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nečekejte na oznámení o dokončení.

### Spustit laboratoř režimu URL

V `solution/python`, s prostředím z
[Řešení v Pythonu](solution/python/README.md) aktivním:

```powershell
python -W error url_client.py
```

Zadejte `open`. Výchozí prohlížeč otevře stránku. Přihlaste se jako `local-process`,
zadejte smyšlený klíč, například `demo-key-12345` (8–64 písmen, číslic, pomlček nebo
podtržítek)a vyberte **Připojit**. Vraťte se do terminálu a stiskněte Enter.
Port a ID odkazu se při každém spuštění liší:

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

Pokud stisknete Enter dřív, než skončíte, zobrazí se druhý
`input_required` řádek a `The server says the browser step isn't finished yet.`
Spusťte znovu a zadejte `decline` abyste viděli jasný neúspěšný výsledek:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Použijte `--no-browser` k vypsání URL místo otevření prohlížeče. Pro HTTP
spusťte `python -W error url_server.py --http` v jednom terminálu a
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` v druhém.
Klient odešle `Bearer local-alice`, takže se na stránce přihlaste jako `local-alice`.
Tyto přihlašovací údaje pro výuku jsou veřejné; skutečná stránka používá vlastní přihlášení, například
relaci OpenID Connect.

### Jak laboratoř splňuje bezpečnostní pravidla

Všechna pravidla pocházejí ze stránky
[elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
pokud není uvedeno jinak.

| Pravidlo | Úroveň | V této laboratoři |
| --- | --- | --- |
| Zobrazit, který server požaduje informace | Klient **MUSÍ** | Výzva uvádí název serveru a jeho přenosový protokol. |
| Nabídnout jasné možnosti odmítnutí a zrušení | Klient **MUSÍ** | `decline` a `cancel` ve výzvě; `cancel` během čekání. |
| Předem nenačítat URL ani její metadata | Klient **NESMÍ** | Klient se ke stránce nikdy nepřipojí; testy počítají každý požadavek na stránku. |
| Neotevírat URL bez výslovného souhlasu | Klient **NESMÍ** | Pouze `open` spustí prohlížeč. |
| Před udělením souhlasu zobrazit celou URL | Klient **MUSÍ** | `Full URL:` řádek, v němž jsou znaky mimo ASCII escapované. |
| Zvýraznit doménu; upozornit na Punycode | Klient **MĚL BY** | `Destination: >>> host <<<` a upozornění. |
| Otevřít URL tak, aby klient ani model neviděly obsah nebo vstup | Klient **MUSÍ** | Otevře ji systémový prohlížeč; klient stránku nikdy nečte. |
| V URL nesmějí být žádná data koncového uživatele ani předem ověřený přístup | Server **NESMÍ** | Odkaz obsahuje pouze náhodné ID; stránka přesto vyžaduje přihlášení. |
| Krok dokončí tentýž uživatel, který jej zahájil | Server **MUSÍ** | Přihlášený uživatel stránky musí odpovídat volajícímu, který vytvořil odkaz. |
| Navázat elicitation na identitu klienta a uživatele | Server **MUSÍ** | Odkaz a zapečetěné `requestState` jsou navázány na volajícího. |
| Pověřovací údaje neprocházejí přes klienta; server je klientovi neposílá | **MUSÍ** ([část o tocích OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Výsledek nástroje uvádí pouze, že klíč zůstal na serveru. |
| Zpracovat odmítnutí a zrušení | Server **MUSÍ** | Server zahodí odkaz a vrátí chybový výsledek. |
| Mimo vývoj používat HTTPS | Server **MĚL BY** | HTTP na loopbacku je určeno pouze pro tuto laboratoř. |

Tato rozhodnutí jsou praktická cvičení, nikoli pravidla protokolu: každý odkaz lze použít jednou a
po deseti minutách vyprší spolu se stavem požadavku; stránka ověřuje `Host`
a `Origin` a odesílá `no-store` a restriktivní zásady zabezpečení obsahu (Content Security Policy).
Režim URL se připojuje ke službě třetí strany; nejde o přihlášení k serveru MCP.
Servery **NESMÍ** spoléhat na režim URL při autorizaci vlastních uživatelů.

### Ověření režimu URL

V `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Očekávejte `Ran 27 tests` a `OK`. Testy odpovídají za danou osobu prostřednictvím vložených
zpětných volání a vystupují jako prohlížeč s místním HTTP klientem, takže se neotevře
žádný skutečný prohlížeč.

| Co je ověřeno | Testy v `test_url_mode.py` pokud není uvedeno jinak |
| --- | --- |
| Místní výslovné povolení | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Přesná cílová adresa a souhlas | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Žádné předběžné načítání | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Neprůhledná korelace | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Tajemství zůstává mimo klienta | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Opakování pokusu o výsledek; žádné `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulář versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Odmítnutí znamená jasný neúspěšný výsledek | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Tentýž uživatel zahajuje i dokončuje | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Neznámé `resultType` je neplatné | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Cvičení parity (Java)

Přeneste klienta režimu URL do moderního API Java SDK
(`io.modelcontextprotocol.modern`). Vypracované řešení najdete v
[klientovi režimu URL pro Javu](solution/java/README.md). Jde pouze o klienta; komunikuje
s Pythonem `url_server.py`.

1. Oznamte `elicitation.url` v možnostech klienta pro každý požadavek.
2. Když nástroj vrátí `input_required` s požadavkem režimu URL, vypište
   název serveru, úplnou URL a hostitele, potom přečtěte `open`, `decline`, nebo
   `cancel`.
3. URL otevřete až po `open`, buď jejím `java.awt.Desktop.browse` vypsáním, nebo
   vypište ji. Z klienta na ni neposílejte žádný požadavek HTTP.
4. Opakujte původní `tools/call` s novým ID požadavku, stejnými
   argumenty, přesným `requestState`a `inputResponses.connect`.
5. Odmítněte jakýkoli `resultType` jiný než `complete` nebo `input_required`.
6. Nasměrujte jej na `url_server.py --http` a zkontrolujte, zda vypíše stejné řádky
   `complete:` a `error: decline:` jako klient Pythonu.

Vypracované řešení obsahuje 4 testy JUnit a `parity_check.py` spouští 6 scénářů
které porovnávají přepisy v Javě a Pythonu řádek po řádku. Zbývá jedna mezera:
Java SDK 2.2.0 přijímá výsledek bez `resultType` jako `complete`, a to i od serveru
2026-07-28; zaznamenává to test parity. Otevření skutečného prohlížeče je
**NEOVĚŘENO**; automatické kontroly používají `--no-browser`.

## Co tato možnost nahrazuje

Elicitation používá aktuální vzor
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Nemění zastaralé payloady Sampling ani Roots na doporučená API.
Pro generování modelu použijte stávající
[klienty přímého poskytovatele](../03-llm-client/README.md) nebo
[volejte model přímo (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Pro kontext použijte [argumenty dokumentů ze seznamu povolených](../17-stateless-core/README.md).
Viz [kam byla přesunuta lekce 3.14](../14-sampling/README.md) a
[zastaralý registr](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Původ zdrojů

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  a `src/mcp/server/mcpserver/tools/base.py`;
  [průvodce MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  a `packages/server/src/server/requestStateCodec.ts`
  ([zdroj](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  a `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([zdroj](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Režim URL používá nainstalované `mcp==2.3.0` typy `ElicitRequestURLParams` a
  `InputRequiredResult` (`mcp_types/_types.py`). Možnosti klienta pocházejí
  z `ClientSession` (`mcp/client/session.py`), která při nastavení
  deklaruje společně režimy formuláře a URL. `elicitation_callback` je nastaveno.
- Specifikace: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [požadavky s více koly komunikace (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` pravidla](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  a [záznam změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Zaznamenaná spuštění a omezení jsou uvedena ve [zprávě o migraci](../../working/mcp-2026-07-28-migration.md).
Vraťte se na [studijní cestu modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->