# Többfordulós felhasználói bevitel

Ez a lecke az [MCP 2026-07-28-as specifikációját](https://modelcontextprotocol.io/specification/2026-07-28).

Kérje meg a felhasználót, hogy válasszon jegyzetstílust anélkül, hogy nyitva tartaná az eredeti eszközkérést
Kérje meg. A szerver ezt adja vissza: `input_required`; a kliens bekéri a döntést, majd
új kérést küld új kérésazonosítóval. Az eszköz csak előnézetet készít a szövegről: nem hív meg
modellt, nem ment fájlt, és nem hajt végre valós műveletet.

## Tanulási célok

- Hirdesse meg az űrlapos adatbekérést minden kérés kliensképességei között.
- Ismerje fel a `input_required`, `inputRequests`értéket és a védett `requestState`.
- Változatlanul visszhangozza az állapotot az `inputResponses` értékkel és új JSON-RPC-azonosítóval.
- Kezelje az elfogadást, az elutasítást, a megszakítást, a hibás válaszokat és a lejárt állapotot.
- Kapcsolja a folytatást a hívóhoz és az argumentumokhoz anélkül, hogy visszajátszás elleni védelmet állítana
  vagy a felhasználói bevitelt jogosultságként kezelné.
- Utasítsa el az olyan `resultType` értéket, amelyet a kliens nem ismer fel, ahelyett, hogy
  befejezettként kezelné.
- Kérjen be titkot URL-módú adatbekéréssel: mutassa meg a pontos célcímet, kérjen
  hozzájárulást, soha ne kérje le előre, és az eredményért küldje újra az eredeti kérést.

## Előfeltételek

Végezze el [a kliensleckét](../02-client/README.md) és a
[állapot nélküli kérésekről szóló leckét](../17-stateless-core/README.md). Válasszon megvalósítást:

| Nyelv | Futtatókörnyezet | Rögzített SDK-verzió | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Moduláris csomagok 2.4.0; Node-adapter 2.1.2 | [TypeScript-megoldás](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` és ASP.NET Core-integráció 2.4.1 | [C# megoldás](solution/dotnet/README.md) |

Nincs szükség felhőerőforrásokra vagy modellhitelesítő adatokra. Ezek a tárház
célverziói, nem a támogatást elsőként biztosító kiadások; lásd a
[támogatási alsó korlátokat tartalmazó táblázatot](../../working/mcp-2026-07-28-migration.md#sdk-support).
A Java csak URL-módú klienst tartalmaz; lásd a
[paritási gyakorlatot (Java)](#parity-exercise-java)részt. Rust-megvalósítás nincs;
ennek hiánya nem bizonyítja, hogy az SDK funkciói korlátozottak lennének.

## A folyamat futtatása és megfigyelése

Kövesse a nyelvhez tartozó README-fájlt. Alapértelmezés szerint a kliens valódi STDIO-szervert indít.
HTTP esetén indítsa el a szervert ezzel: `--http`, majd adja át ezt
`--url http://127.0.0.1:8018/mcp` a kliensnek.

| Szakasz | Tényleges működés |
| --- | --- |
| Bevitel előtt | A kliens meghívja a `preview_note` metódust ezzel: `topic: "MCP"` és űrlapos adatbekérési képességet jelző metaadatokkal. |
| Bevitel szükséges | A szerver ezzel fejezi be a kérést: `resultType: "input_required"`, egy `style` beviteli kéréssel, amelynek metódusa `elicitation/create`, valamint védett folytatási állapottal. |
| Felhasználói döntés | A kliens ezt kéri: `brief`, `detailed`, `decline`, vagy `cancel`. Az ismeretlen bevitel nem jelent jóváhagyást. A szerver nem küld kéretlen kérést a kliensnek. |
| Újrapróbálkozás | A kliens ugyanazt az eszközt hívja meg ugyanazokkal az argumentumokkal, új JSON-RPC-azonosítóval, a pontos `requestState`értékkel és `inputResponses.style`értékkel. Minden kötelező metaadatot ismét elküld. |
| Befejezés | A szerver ellenőrzi az állapotot és a választ, majd ezt adja vissza: `resultType: "complete"`. Az elfogadás `brief` eredménye `brief note about MCP`; az elutasítás és a/megszakítás jegyzet nélküli hibás eredményt ad. |

A Python és a TypeScript kifejezetten bemutatja a két hívást. A C# az SDK
adatbekérési kezelőjét és automatikus újrapróbálkozását használja; a vezetékprotokoll-tesztek ellenőrzik az új azonosítót,
a változatlan állapotot és argumentumokat, valamint a beviteli választ, nem csupán feltételezik ezeket.

Ha a rendszer ilyen képesség nélkül kér űrlapos bevitelt, ezt adja vissza: `-32021`. A Python és a C#
minden eszközhívásnál kifejezetten ellenőrzi ezt. A TypeScript adatbekérési segédfüggvénye ellenőrzi
azt is, amikor beviteli kérést küld vissza, beleértve az ismételt bekérést hiányzó válasz esetén.
A már kész előnézet visszaadásához nem követeli meg az adatbekérést. Mindhárom
SDK-kliens az újrapróbálkozások során is jelzi az űrlapos képességet.

### Ellenőrizze a `resultType` művelet előtt

Az [alapprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
három szabályt ír elő az eredményekre:

- Az eredménynek **KÖTELEZŐ** tartalmaznia az `resultType`mezőt. A 2026-07-28-as protokollverziót használó szerver,
  ha kihagyja ezt a mezőt, érvénytelen eredményt küld.
- Az olyan `resultType` értéket, amelyet a kliens nem ismer fel, **KÖTELEZŐ** érvénytelennek
  tekinteni. A támogatott értékek a törzsértékek, `complete` valamint
  `input_required`a képességek között meghirdetett bővítmények értékei. Ez a kliens egyiket sem hirdeti meg.
  Egyik sincs meghirdetve.
- A klienseknek **KÖTELEZŐ** hiányzó `resultType` mezőt `complete` kizárólag
  a korábbi protokollverziókat használó szerverekkel való visszafelé kompatibilitás miatt
  elfogadniuk, mivel ezek nem küldik el a mezőt.

A Python SDK elutasítja az olyan eszközeredményt, amelyből hiányzik az `resultType` érték egy 2026-07-28-as
kapcsolaton, de elfogad egy ismeretlen karakterláncot, például ezt: `"mystery"`. A Python
kliensek ezt a hiányosságot egy egyszerű `known()` ellenőrzéssel küszöbölik ki, amely hibaüzenetet ad
az eredmény kiírása helyett. `test_result_type.py` Mindkét esetet ellenőrzi a
valódi szerveren.

## A folytatási állapot védelme

> [!WARNING]
> A HTTP-mód nyilvános, oktatási célú azonosítókat használ: `Bearer local-alice` és
> `Bearer local-bob`. Ezek nem jelentenek éles hitelesítést: egy másik helyi
> felhasználó megszemélyesítheti bármelyiket. A figyelők csak a loopback interfészhez kapcsolódnak, korlátozzák a Host fejlécet,
> és elutasítják a böngésző Origin fejléceit. Ne tegye őket elérhetővé, és ne továbbítsa a forgalmukat.

A szerver ezen a helyi határon állapítja meg az identitást, soha nem a `clientInfo`
mezőből vagy egy eszközargumentumból. Az STDIO a folyamat határát használja, a `local-process`.
éles üzemű telepítésekhez pedig külön ellenőrzött hitelesítő adatok és hívásonkénti
jogosultság-ellenőrzés szükséges.

| Megvalósítás | Állapotvédelem |
| --- | --- |
| Python | `RequestStateSecurity` véletlenszerű, csak a folyamaton belüli kulccsal, lejárattal, SDK-kéréshez kötöttséggel és hívóhoz kötő visszahívással. |
| TypeScript | `createRequestStateCodec` véletlenszerű kulccsal és lejárattal; az aláírt metódus-/hívóhoz kötése, valamint a védett eszköz-/és témakörértékek újrapróbálkozáskori ellenőrzése. A token aláírt, **de nincs titkosítva**. |
| C# | ASP.NET Core átmeneti, időkorlátos adatvédelme; védett hívó, metódus, eszköz és témakör ellenőrzése újrapróbálkozáskor. A rendszer nem ír kulcsokat a felhasználó profiljába. |

Az állapot tíz perc után lejár. A tesztek ezt állítják be: `SAMPLE_STATE_TTL_SECONDS=1` értékre, hogy
hosszú várakozás nélkül ellenőrizzék a lejáratot. Újraindításkor minden megvalósítás elveszíti a kulcsait.
Egy valódi, több példányos üzembe helyezéshez biztonságosan megosztott kulcsok és
következetes identitáshatár szükséges.

A tokeneket tartsa átlátszatlanul a kliensek számára, és ne tegyen beléjük titkokat. Az integritás és a
lejárat nem teszi egyszer használatossá a tokent. A teszt szándékosan újra felhasznál egy érvényes
folytatást, és ugyanazt az ártalmatlan előnézetet kapja vissza. Egy módosító eszköznek
tartós, hívóhoz kötött idempotenciára vagy tranzakciós nonce-felhasználásra lenne szüksége.
A bemenet ellenőrzése és a felhasználói hozzájárulás nem helyettesíti a jogosultság-ellenőrzést.

## A működés ellenőrzése

Minden nyelv ugyanazt az öt tesztet futtatja a valódi SDK-szerverével. Ezek lefedik
mindkét átviteli módot, a tényleges SDK-klienseket, a megadott képességeket, az elfogadást,/az elutasítást,/
a megszakítást, az érvénytelen stílusokat, a hiányzó válaszokat, a hamisítást, a hívó/és a témakör változását,
a lejáratot és a biztonságos visszajátszást. Egy továbbító HTTP-rögzítő ellenőrzi az SDK-kliens
újrapróbálkozásának friss azonosítóját és a pontos állapot-visszhangot. A tesztek csak
a teszt által elindított kliensnek adnak determinisztikus válaszokat; a normál kliens a felhasználó választására vár.

Az Inspector 2.18.0-t modern módban használva derítse fel az egyes szervereket, és listázza ki az `preview_note`.
eszközöket. A rögzített Inspector 2.17.0-s ellenőrzés **az eszközök felderítését,**, nem az interaktív MRTR
folyamat befejezését fedte le; a teljes adatbekérési folyamathoz az SDK-klienst vagy a teszteket használja.

A HTTP-tesztek csak azt követően indulnak, hogy a szerver válaszolt egy valódi `server/discover`
kérésre. A közös `readiness.py` segédfüggvény legfeljebb 20
másodpercig, várakozási időt növelve próbálkozik újra, majd az utolsó hibával leáll; így egy lassú gép nem okoz
téves hibát. A szerverek ráadásul már az URL kiírása előtt figyelni kezdenek.

## Kérdezzen a böngészőben hitelesítő adatok felfedése nélkül

Az űrlap olyan, mintha hangosan válaszolna a recepciós kérdésére: a recepciós
meghallja a választ, majd továbbítja. Az URL-mód olyan, mintha a recepciós egy
bankhoz tartozó privát fülkéhez irányítaná. A fülkében adja meg a PIN-kódját,
a recepciós pedig nem hallja meg. Amikor visszatér, a recepciós újra megkérdezi a
bankot, a bank pedig jelzi, hogy befejezte-e a műveletet.

Ebben a laborban a recepciós az MCP-kliens, a fülke egy kis oldal, amelyet a
szerver üzemeltet a `127.0.0.1`címen, az ismételt kérdezés pedig az eredeti eszközhívás
újrapróbálása. Az `demo_forecast` eszköznek egy kitalált API-kulcsra van szüksége, mielőtt visszaadja a
kitalált időjárás-előrejelzést. A kulcs soha nem jut el a klienshez, a naplóihoz vagy egy modellhez.
Ez a rész csak Pythonban készült el.

### Űrlapos vagy URL-mód választása

| | Űrlapmód (`preview_note`) | URL-mód (`demo_forecast`) |
| --- | --- | --- |
| A szerver ezt küldi: | `mode: "form"`, `message`, valamint `requestedSchema` | `mode: "url"`, `message`, valamint `url`; mezők nélkül |
| A felhasználó válasza | A kliens saját felületén | A szerver oldalán, egy böngészőben |
| A kliens ezt küldi vissza: | `accept` a következővel: `content`, `decline`, vagy `cancel` | `accept` (csak a hozzájárulás), `decline`, vagy `cancel`; tartalom nélkül |
| Ki látja a választ? | A kliens, majd a szerver | Csak a szerver |
| Mire használja? | Nem érzékeny választásokra, például a jegyzet stílusára | Jelszavakra, API-kulcsokra, hozzáférési tokenekre, fizetési adatokra |
| Kliens általi engedélyezés | `elicitation.form` (egy üres `elicitation` objektum is űrlapos módot jelent) | `elicitation.url` |

> [!IMPORTANT]
> A szervereknek **TILOS** űrlapos móddal jelszót, API-kulcsot, hozzáférési
> tokent vagy fizetési adatot kérniük, és **KÖTELEZŐ** ezekhez URL-módot használniuk
> ([Adatbekérés: a felhasználói interakció modellje](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Bemutató kedvéért se adjon jelszómezőt az űrlaphoz.

### A folyamat követése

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

1. **Engedélyezés.** A kliens minden kérésében megadja az
   `{"elicitation": {"form": {}, "url": {}}}` értéket a
   `_meta["io.modelcontextprotocol/clientCapabilities"]`mezőben. A szervereknek **TILOS**
   olyan módot küldeniük, amelyet a kliens nem támogat
   ([képességei között](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Ha nincs `url`, a szerver ezt a hibát adja vissza: `-32021` a következővel:
   `data.requiredCapabilities` , és nem hoz létre hivatkozást. Nincs űrlapos tartalékmegoldás,
   mert titkot nem szabad űrlapos módban kérni. A Python SDK mindkét módot meghirdeti,
   ha bármilyen `elicitation_callback`értéket átad neki, így a `url_client.py` megszakítja
   az általa nem megjelenített űrlapmódú kéréseket.
2. **Átlátszatlan összerendelés.** A hivatkozás végén egy véletlenszerű, 32 karakteres azonosító áll. Nem tartalmaz
   felhasználónevet, várost vagy kulcsot. A szerver a tulajdonost és a lejáratot a saját
   memóriájában tárolja, és ugyanezt az azonosítót helyezi el a `requestState`mezőben, amelyet a `MCPServer` lezár, így
   a kliens nem tudja elolvasni vagy módosítani.
3. **Hozzájárulás kérése.** A kliens megmutatja, melyik szerver kérdez és miért,
   valamint a teljes URL-t és kiemelt gazdagépnevet, továbbá figyelmeztet a Punycode-ra, a szöveg
   előtti, `@`illetve nem HTTPS-es oldalakra. Csak a `open` nyitja meg a böngészőt; minden más
   válasz megszakítást jelent. A kliens soha nem kéri le az URL-t vagy annak metaadatait.
4. **Befejezés a sávon kívül.** Az oldal csak attól a személytől fogadja el a kulcsot,
   aki elindította a kérést, csak a saját eredetéről, és csak egyszer.
5. **Újrapróbálkozás az eredményért.** `accept` azt jelenti: „Hozzájárultam”, nem azt, hogy „Befejeztem”.
   A kliens újra elküldi az eredeti `tools/call` kérést új JSON-RPC-azonosítóval,
   ugyanazokkal az argumentumokkal, a pontos `requestState`értékkel és `inputResponses.connect`.
   a szerver a saját tárában ellenőrzi az állapotot. Ha az oldal még nem készült el, a szerver
   újabb `input_required` értéket küld vissza ugyanazzal a hivatkozással, a kliens pedig nem
   kéri újra a hozzájárulást
   ([URL-módú kérések](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

A 2026-07-28-as verzió eltávolította a `notifications/elicitation/complete` és az
`elicitationId` mezőt. A kliens az eredeti
kérés újrapróbálásával tudja meg az eredményt; az újrapróbálkozások összerendeléséhez a szerverek a saját azonosítójukat helyezik el a
`requestState` ([11. változásnapló-bejegyzésben](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Ne várjon befejezési értesítésre.

### Futtasd az URL-módú labort

A(z) `solution/python`használatakor, a(z)
[Python-megoldás](solution/python/README.md) környezetével:

```powershell
python -W error url_client.py
```

Írd be `open`. Megnyílik az alapértelmezett böngésződben az oldal. Jelentkezz be úgy, mint `local-process`,
adj meg egy kitalált kulcsot, például `demo-key-12345` (8–64 betűt, számjegyet, kötőjelet vagy
aláhúzásjelet), majd válaszd a **Csatlakozás**. lehetőséget. Térj vissza a terminálhoz, és nyomd meg az Entert.
A port és a hivatkozásazonosító futtatásonként eltér:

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

Ha azelőtt nyomod meg az Entert, hogy befejeznéd, egy második
`input_required` sort látsz, és `The server says the browser step isn't finished yet.`
Futtasd újra, és írd be ezt: `decline` hogy egyértelműen sikertelen eredményt láss:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Használd ezt: `--no-browser` az URL kiírásához a böngésző megnyitása helyett. HTTP használatakor
futtasd ezt: `python -W error url_server.py --http` az egyik terminálban, ezt pedig
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` egy másikban.
A kliens ezt küldi: `Bearer local-alice`, ezért az oldalon úgy jelentkezz be, mint `local-alice`.
Ezek a bemutató célú bejelentkezések nyilvánosak; egy valódi oldal saját bejelentkezést használ, például
OpenID Connect-munkamenetet.

### Hogyan felel meg a labor a biztonsági szabályoknak

Minden szabály az
[elicitation oldalról](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
származik, ha nincs másként jelezve.

| Szabály | Erősség | Ebben a laborban |
| --- | --- | --- |
| Jelenítse meg, melyik szerver kér információt | Kliens **KÖTELEZŐ** | A kérés megnevezi a szervert és az átviteli módját. |
| Kínáljon egyértelmű elutasítási és megszakítási lehetőségeket | Kliens **KÖTELEZŐ** | `decline` és `cancel` a kérésnél; `cancel` várakozás közben. |
| Ne kérje le előre az URL-t vagy annak metaadatait | Kliens **TILOS** | A kliens soha nem csatlakozik az oldalhoz; a tesztek minden oldalkérést számolnak. |
| Ne nyissa meg az URL-t kifejezett beleegyezés nélkül | Kliens **TILOS** | Csak a `open` indítja el a böngészőt. |
| A beleegyezés előtt jelenítse meg a teljes URL-t | Kliens **KÖTELEZŐ** | `Full URL:` sor, az ASCII-n kívüli karakterek escape-elve. |
| Emelje ki a domaint; figyelmeztessen a Punycode-ra | Kliens **AJÁNLOTT** | `Destination: >>> host <<<` és figyelmeztetések. |
| Úgy nyissa meg az URL-t, hogy a kliens és a modell ne láthassa a tartalmat vagy a beírt adatokat | Kliens **KÖTELEZŐ** | A rendszer böngészője nyitja meg; a kliens soha nem olvassa be az oldalt. |
| Ne legyen végfelhasználói adat vagy előzetesen hitelesített hozzáférés az URL-ben | Szerver **TILOS** | A hivatkozás csak egy véletlenszerű azonosítót tartalmaz; az oldal továbbra is bejelentkezést kér. |
| A lépést befejező felhasználó legyen az, aki elindította | Szerver **KÖTELEZŐ** | Az oldal bejelentkezésének egyeznie kell a hivatkozást létrehozó hívó féllel. |
| Az elicitationt kösse a kliens- és felhasználói identitáshoz | Szerver **KÖTELEZŐ** | A hivatkozás és a lezárt `requestState` a hívó félhez van kötve. |
| A hitelesítő adatok nem haladnak át a kliensen; a szerver nem küldi el őket a kliensnek | **KÖTELEZŐ** ([OAuth-folyamatok szakasz](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Az eszköz eredménye csak azt jelzi, hogy a kulcs a szerveren maradt. |
| Kezelje az elutasítást és a megszakítást | Szerver **KÖTELEZŐ** | A szerver elveti a hivatkozást, és hibát jelző eredményt ad vissza. |
| Fejlesztésen kívül használjon HTTPS-t | Szerver **AJÁNLOTT** | A loopback HTTP csak ehhez a laborhoz való. |

Ezek gyakorlati megoldások, nem protokollszabályok: minden hivatkozás egyszer használható, és
tíz perc elteltével lejár a kérés állapotával együtt; az oldal ellenőrzi a `Host`
és a `Origin` értékét, valamint küld `no-store` és szigorú Content Security Policy-t.
Az URL-mód harmadik fél szolgáltatásához csatlakozik; nem az MCP-szerverbe való bejelentkezés.
A szerverek **NEM HASZNÁLHATJÁK** az URL-módot arra, hogy saját maguk számára felhasználókat hitelesítsenek.

### Az URL-mód ellenőrzése

A(z) `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

A következőkre számíts: `Ran 27 tests` és `OK`. A tesztek injektált visszahívásokon keresztül a felhasználó nevében válaszolnak,
és helyi HTTP-klienssel böngészőként működnek, ezért valódi böngésző
nem nyílik meg.

| Mit igazolnak | Tesztelés itt: `test_url_mode.py` ha nincs másként jelezve |
| --- | --- |
| Helyi, kifejezett engedélyezés | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Pontos cél és beleegyezés | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Nincs előzetes lekérés | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Átláthatatlan korreláció | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| A titok nem jut el a klienshez | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Újrapróbálkozás az eredményért; nincs `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Űrlap vagy URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Az elutasítás egyértelműen sikertelen eredmény | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Ugyanaz a felhasználó kezdi és fejezi be | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Ismeretlen `resultType` érvénytelen | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Megfelelőségi gyakorlat (Java)

Portold át az URL-módú klienst a Java SDK modern API-jára
(`io.modelcontextprotocol.modern`). Kidolgozott megoldás található itt:
[Java URL-módú kliens](solution/java/README.md). Ez csak kliens; a Python
részével kommunikál `url_server.py`.

1. Hirdesd meg a `elicitation.url` értéket minden kérés kliensképességei között.
2. Amikor egy eszköz ezt adja vissza: `input_required` URL-módú kéréssel, írd ki a
   szerver nevét, a teljes URL-t és az állomásnevet, majd olvasd be a `open`, `decline`értéket, vagy a
   `cancel`.
3. Csak azután nyisd meg az URL-t, hogy `open`megkaptad, mégpedig `java.awt.Desktop.browse` vagy úgy, hogy
   kiírod. Ne küldj HTTP-kérést az URL-re a kliensből.
4. Próbáld újra az eredeti `tools/call` értéket új kérésazonosítóval, ugyanazokkal az
   argumentumokkal, pontosan ugyanazzal a `requestState`értékkel és `inputResponses.connect`.
5. Utasíts el minden olyan `resultType` értéket, amely nem `complete` vagy `input_required`.
6. Irányítsd erre: `url_server.py --http` és ellenőrizd, hogy ugyanazokat a
   `complete:` és `error: decline:` sorokat írja ki, mint a Python-kliens.

A kidolgozott megoldásban 4 JUnit-teszt van, és `parity_check.py` 6 forgatókönyvet futtat
amelyek soronként összehasonlítják a Java- és Python-átiratokat. Egy hiányosság megmarad:
a Java SDK 2.2.0 elfogadja az olyan eredményt, amelyből hiányzik a `resultType` érték `complete`esetén is, még egy
2026-07-28-as szervertől is; ezt egy megfelelőségi teszt rögzíti. Valódi böngésző megnyitása
**NINCS ELLENŐRIZVE**; az automatizált ellenőrzések a következőt használják: `--no-browser`.

## Mit vált ki ez

Az elicitation a jelenlegi
[MRTR-mintát használja](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Nem teszi a Sampling vagy a Roots elavult adatcsomagjait ajánlott API-kká.
Modellgeneráláshoz használd a meglévő
[közvetlen szolgáltatói klienseket](../03-llm-client/README.md) vagy
[hívj meg közvetlenül egy modellt (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Kontextushoz használd az [engedélyezőlistán szereplő dokumentumargumentumokat](../17-stateless-core/README.md).
Lásd: [ahová a 3.14-es lecke áthelyezte a](../14-sampling/README.md) és az
[elavult regisztert](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Források eredete

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  és `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-útmutató](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  és `packages/server/src/server/requestStateCodec.ts`
  ([forrás](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  és `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([forrás](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Az URL-mód a telepített `mcp==2.3.0` típusokat `ElicitRequestURLParams` használja, és
  `InputRequiredResult` (`mcp_types/_types.py`). A kliensképesség forrása
  a `ClientSession` (`mcp/client/session.py`), amely együtt deklarálja az űrlap- és URL-
  módokat, valahányszor egy `elicitation_callback` be van állítva.
- Specifikáció: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [többfordulós kérés (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` szabályai](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  és a [változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

A rögzített futások és a korlátozások itt találhatók: [migrációs jelentés](../../working/mcp-2026-07-28-migration.md).
Vissza a [modul tanulási útvonalához](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->