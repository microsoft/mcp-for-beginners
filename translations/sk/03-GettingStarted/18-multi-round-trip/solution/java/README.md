# Klient na vyžiadanie v režime URL v jazyku Java

> Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ide o port do Javy pre `url_client.py`, klienta z lekcie
[laboratória v režime URL](../../README.md#run-the-url-mode-lab). Používa iba moderné
rozhranie API (`io.modelcontextprotocol.modern`) oficiálneho
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
a komunikuje s Python `url_server.py`. Pre toto laboratórium neexistuje Java server.

Klient zobrazuje názov servera, celú URL a cieľového hostiteľa a potom
pred otvorením čohokoľvek požiada o súhlas. Nikdy neposiela požiadavku na samotnú URL a
výsledok zistí až opakovaním pôvodného `tools/call`.

## Predpoklady

- Temurin JDK 25 (overené s verziou 25.0.5.1+2) a Maven 3.9.x.
- Prostredie [riešenia v jazyku Python](../python/README.md) , v ktorom sa spúšťa
  `url_server.py` a kontrola parity.

## Zostavenie a testovanie

V `solution/java`:

```powershell
mvn -B -ntp verify
```

Očakávajte `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` a
`BUILD SUCCESS`. Zostavenie vytvorí `target/url-client.jar`.

## Spustenie

Cez STDIO klient spustí `../python/url_server.py` pomocou `python` z
vášho `PATH`. Aktivujte prostredie Pythonu a potom v `solution/java`:

```powershell
java -jar target/url-client.jar
```

Pridajte `--python <path>` na použitie iného interpretera, `--no-browser` na vypísanie
URL namiesto otvorenia prehliadača alebo `--city` na zmenu mesta.

Zadajte `open`. V predvolenom prehliadači sa otvorí stránka. Prihláste sa ako `local-process`,
zadajte vymyslený kľúč, napríklad `demo-key-12345`, a vyberte **Pripojiť**. Vráťte sa do
terminálu a stlačte Enter.

V prípade HTTP spustite server v `solution/python` s aktívnym prostredím:

```powershell
python -W error url_server.py --http
```

Potom v inom termináli v `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klient odošle `Bearer local-alice`, takže sa na stránke prihláste ako `local-alice`.
Toto spustenie použilo `--no-browser`, a pred dokončením kroku v prehliadači sa raz stlačilo Enter
. Port a ID odkazu sa pri každom spustení líšia:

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

Reštartujte server, znova spustite klienta a zadajte `decline` aby ste videli jasný
neúspech:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Overenie parity s klientom Python

Keď je prostredie Pythonu aktívne, v `solution/java`, po zostavení:

```powershell
python -W error parity_check.py
```

Očakávajte `Ran 6 tests` a `OK`. Každý scenár spustí nový `url_server.py`,
pretože server si pamätá pripojený kľúč. Skript zadáva odpovede osoby
a zastupuje prehliadač: načíta stránku a potom odošle formulár s použitím
vlastnej stránky `Origin`. Nespustí sa skutočný prehliadač. Testy dokazujú:

- `test_http_open_connect_and_retry`: po skrytí portov a ID odkazov sú prepisy
  Javy a Pythonu totožné. V oboch sa zobrazí súhlas, skoré
  opakovanie, krok v prehliadači a potom `complete:`.
- `test_http_decline`: totožné prepisy končiace `error: decline:`.
- `test_http_unrecognized_answer_cancels`: totožné prepisy;
  neznáma odpoveď zruší operáciu a nikdy neotvorí prehliadač.
- `test_stdio_open_connect_and_retry`: totožné prepisy cez STDIO s
  krokom `local-process` prihlásenia.
- `test_unknown_result_type_is_invalid_not_complete`: proxy zmení
  konečné `resultType` na `mystery`, a klient Java zlyhá namiesto vypísania
  výsledku.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy odstráni
  konečné `resultType`, a klient Java prijme výsledok ako dokončený.
  Pozrite si [Čo Java SDK v tomto prípade robí a nerobí](#what-the-java-sdk-does-and-doesnt-do-here).

Testy JUnit v `UrlClientTest` pokrývajú kontrolu URL, escapovanie riadiacich
a podobne vyzerajúcich znakov, súhlas a zabránenie dvojitému otvoreniu odkazu.

## Kroky cvičenia a dôkazy

Toto je šesť krokov cvičenia parity klienta Java z tejto lekcie.

1. **Oznamovať `elicitation.url` pri každej požiadavke.** Klient registruje iba
   obslužnú funkciu URL pomocou `ToolSpec.urlElicitation`, a SDK vytvára možnosti klienta pre každú
   požiadavku z registrovaných obslužných funkcií. `url_server.py`
   odmieta požiadavku bez `elicitation.url` pomocou `-32021` pred vytvorením
   odkazu, takže to dokazujú prvé volanie aj skoré opakovanie.
2. **Zobraziť server, celú URL a hostiteľa a potom požiadať.** Pozri
   `UrlModeUser.consent`; prepisy sa zhodujú s prepisom klienta Python.
3. **Otvoriť až po `open`.** Iba `open` volania `java.awt.Desktop.browse` (alebo
   vypíše URL pomocou `--no-browser`). Klient nemá žiadnu cestu v kóde, ktorá by odoslala
   požiadavku na URL. `onlyOpenStartsTheBrowser` kontroluje pravidlo súhlasu.
4. **Zopakovať pôvodné volanie.** Každé `callOnce()` odošle novú požiadavku JSON-RPC
   s novým ID. Pri opakovaní sa zachovajú tie isté argumenty, presné `requestState`,
   a `inputResponses.connect`. Server prijme zapečatený stav, ktorý
   naviaže na volajúceho a argumenty, a dokončí operáciu.
5. **Neznáme `resultType`.** SDK to rieši, ako
   `test_unknown_result_type_is_invalid_not_complete` ukazuje. Chýbajúca hodnota
   `resultType` je známy nedostatok, ktorý je opísaný ďalej.
6. **Vypísať rovnaké riadky ako klient Python.** Štyri testy prepisov
   porovnávajú celý výstup vrátane riadkov `complete:` a `error: decline:` .

## Čo Java SDK v tomto prípade robí a nerobí

- **Dokáže:** `ToolSpec.callOnce()` vracia buď `CallToolResult` alebo
  `InputRequiredResult`, takže klient vykonáva jednotlivé kolá sám a vypisuje každý
  `input_required` riadok, podobne ako klient Python. `call()` vykonal jednotlivé kolá
  za vás prostredníctvom registrovanej obslužnej funkcie; pozrite si
  [Vykonávanie jednotlivých kôl svojpomocne](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Dokáže:** Každá požiadavka deklaruje iba režimy elicitation, pre ktoré existuje
  obslužná funkcia. Tento klient deklaruje iba režim URL. Klient Python deklaruje režim formulára
  aj URL, pretože jeho SDK oznamuje oba režimy pre jedno spätné volanie.
- **Nedokáže:** odmietnuť chýbajúcu hodnotu `resultType`. Od 2026-07-28 výsledok
  obsahuje `resultType`, a klient považuje chýbajúcu hodnotu za `complete` iba
  v prípade serverov so staršími revíziami. Java SDK 2.2.0 dekóduje chýbajúcu hodnotu ako
  `complete` pre každý server a dekódované záznamy neuvádzajú, či hodnota
  chýbala, takže tento klient nemôže pridať túto kontrolu. `url_client.py` ju odmieta.
- **Odlišné zámerne:** Koniec vstupu v termináli sa považuje za `cancel`.
  Klient Python sa zastaví pri `EOFError`.
- **Odlišné zámerne:** Klient analyzuje URL pomocou `java.net.URI`, čo
  je prísnejšie než `urlsplit`. Zruší URL, ktorú `URI` nedokáže analyzovať.
  Hostiteľa číta zo surovej autority, takže pri hostiteľoch s ne-ASCII znakmi sa stále zobrazí upozornenie na
  Punycode.
- **NEOVERENÉ:** Otvorenie skutočného prehliadača pomocou `Desktop.browse`. Automatizované
  kontroly používajú `--no-browser`, takže sa nespustí žiadny prehliadač.
- **Nepokryté:** Java server v režime URL, režim formulára, Tasks a ďalšie
  rozšírenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->