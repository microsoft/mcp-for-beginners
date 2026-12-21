# Klient elicitation v režime URL v jazyku Java

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ide o portovanie do Javy `url_client.py`, klienta z lekcie
[laboratória v režime URL](../../README.md#run-the-url-mode-lab). Používa iba moderné
API (`io.modelcontextprotocol.modern`) oficiálneho
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
a komunikuje s Python `url_server.py`. Pre toto laboratórium neexistuje server v Jave.

Klient zobrazí názov servera, úplnú URL a cieľového hostiteľa, potom
sa pred otvorením čohokoľvek opýta. Nikdy neodošle požiadavku na samotnú URL a
výsledok zistí až opakovaním pôvodného volania `tools/call`.

## Predpoklady

- Temurin JDK 25 (overené s verziou 25.0.5.1+2) a Maven 3.9.x.
- Riešenie [riešenie v jazyku Python](../python/README.md) prostredie, v ktorom sa spúšťa
  `url_server.py` a kontrola zhody.

## Zostavenie a testovanie

V `solution/java`:

```powershell
mvn -B -ntp verify
```

Očakávajte `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` a
`BUILD SUCCESS`. Zostavenie vytvorí `target/url-client.jar`.

## Spustenie

Cez STDIO klient spustí `../python/url_server.py` s `python` z
vášho `PATH`. Aktivujte prostredie Pythonu a potom v `solution/java`:

```powershell
java -jar target/url-client.jar
```

Pridajte `--python <path>` na použitie iného interpretera, `--no-browser` na vypísanie
URL namiesto otvorenia prehliadača alebo `--city` na zmenu mesta.

Zadajte `open`. Stránka sa otvorí v predvolenom prehliadači. Prihláste sa ako `local-process`,
a zadajte vymyslený kľúč, napríklad `demo-key-12345`, a vyberte **Pripojiť**. Vráťte sa na
terminál a stlačte Enter.

Pre HTTP spustite server v `solution/python` s aktivovaným prostredím:

```powershell
python -W error url_server.py --http
```

Potom v inom termináli v `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klient odošle `Bearer local-alice`, preto sa na stránke prihláste ako `local-alice`.
Toto spustenie použilo `--no-browser`a Enter sa stlačil raz pred dokončením kroku prehliadača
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

Reštartujte server, znova spustite klienta a zadajte `decline` aby ste videli zreteľný
neúspešný výsledok:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Overenie zhody s klientom Python

S aktívnym prostredím Pythonu v `solution/java`, po zostavení:

```powershell
python -W error parity_check.py
```

Očakávajte `Ran 6 tests` a `OK`. Každý scenár spustí nový `url_server.py`,
, pretože server si pamätá pripojený kľúč. Skript zadáva odpovede osoby
a koná ako prehliadač: načíta stránku a potom odošle formulár s
vlastným `Origin`. Neskutočný prehliadač sa neotvorí. Testy dokazujú:

- `test_http_open_connect_and_retry`: po zamaskovaní portov a ID odkazov sú
  prepisy v Jave a Pythone totožné. Oba zobrazujú súhlas, skorý
  opakovaný pokus, krok prehliadača a potom `complete:`.
- `test_http_decline`: totožné prepisy končiace na `error: decline:`.
- `test_http_unrecognized_answer_cancels`: totožné prepisy;
  neznáma odpoveď zruší operáciu a prehliadač sa nikdy neotvorí.
- `test_stdio_open_connect_and_retry`: totožné prepisy cez STDIO s
  týmto `local-process` prihlásením.
- `test_unknown_result_type_is_invalid_not_complete`: proxy zmení
  konečný `resultType` na `mystery`, a klient v Jave zlyhá namiesto
  vypísania výsledku.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy odstráni
  konečný `resultType`, a klient v Jave prijme výsledok ako dokončený.
  Pozrite si [Čo Java SDK v tomto prípade robí a nerobí](#what-the-java-sdk-does-and-doesnt-do-here).

Testy JUnit v `UrlClientTest` pokrývajú kontrolu URL, escapovanie riadiacich
a podobných znakov, súhlas a neotvorenie odkazu dvakrát.

## Kroky cvičenia a dôkazy

Toto je šesť krokov cvičenia zhody klienta v Jave z tejto lekcie.

1. **Oznamovať `elicitation.url` pri každej požiadavke.** Klient registruje iba
   obslužnú funkciu URL s `ToolSpec.urlElicitation`, pričom SDK vytvára schopnosti klienta pre každú
   požiadavku z registrovaných obslužných funkcií. `url_server.py`
   odmieta požiadavku bez `elicitation.url` pomocou `-32021` ešte pred vytvorením
   odkazu, takže to dokazujú prvé volanie aj skorý opakovaný pokus.
2. **Zobraziť server, úplnú URL a hostiteľa a potom požiadať o súhlas.** Pozrite si
   `UrlModeUser.consent`; prepisy sa zhodujú s prepisom klienta Python.
3. **Otvoriť až po `open`.** Iba `open` volá `java.awt.Desktop.browse` (alebo
   vypíše URL s `--no-browser`). Klient nemá žiadnu cestu v kóde, ktorá by odosielala
   požiadavku na URL. `onlyOpenStartsTheBrowser` kontroluje pravidlo súhlasu.
4. **Zopakovať pôvodné volanie.** Každý `callOnce()` odošle novú požiadavku JSON-RPC
   s novým ID. Opakovanie zachováva rovnaké argumenty, presné `requestState`,
   a `inputResponses.connect`. Server prijme zapečatený stav, ktorý
   viaže na volajúceho a argumenty, a dokončí požiadavku.
5. **Odmietnuť neznámy `resultType`.** SDK to robí, ako
   `test_unknown_result_type_is_invalid_not_complete` ukazuje. Chýbajúca hodnota
   `resultType` je známa medzera, opísaná ďalej.
6. **Vypísať rovnaké riadky ako klient Python.** Štyri testy prepisu
   porovnávajú celý výstup vrátane riadkov `complete:` a `error: decline:` .

## Čo Java SDK v tomto prípade robí a nerobí

- **Robí:** `ToolSpec.callOnce()` vracia buď `CallToolResult` alebo
  `InputRequiredResult`, takže klient vykonáva jednotlivé kolá sám a vypisuje každý
  `input_required` riadok, rovnako ako klient Python. `call()` vykonalo jednotlivé kolá
  za vás prostredníctvom registrovanej obslužnej funkcie; pozrite si
  [Vykonávanie kôl vlastnými silami](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Robí:** Každá požiadavka deklaruje iba režimy elicitation, ktoré majú
  obslužnú funkciu. Tento klient deklaruje iba režim URL. Klient Python deklaruje režim formulára
  aj režim URL, pretože jeho SDK oznamuje oba režimy pre jednu spätnú funkciu.
- **Nerobí:** Odmietnuť chýbajúcu hodnotu `resultType`. Od 2026-07-28 výsledok
  obsahuje `resultType`, a klient považuje chýbajúcu hodnotu za `complete` iba
  pre servery so staršími revíziami. Java SDK 2.2.0 dekóduje chýbajúcu hodnotu ako
  `complete` pre každý server a dekódované záznamy neuvádzajú, či táto hodnota
  chýbala, takže tento klient nemôže pridať túto kontrolu. `url_client.py` ju odmieta.
- **Zámerne odlišné:** Koniec vstupu v termináli sa považuje za `cancel`.
  Klient Python skončí s `EOFError`.
- **Zámerne odlišné:** Klient analyzuje URL pomocou `java.net.URI`, ktorá
  je prísnejšia než `urlsplit`. Zruší URL, ktorú `URI` nemožno analyzovať.
  Hostiteľa získava z nespracovanej autority, takže aj hostitelia s neznakovými ASCII znakmi zobrazia varovanie
  Punycode.
- **NEOVERENÉ:** Otvorenie skutočného prehliadača pomocou `Desktop.browse`. Automatizované
  kontroly používajú `--no-browser`, takže sa nespustí žiadny prehliadač.
- **Nepokryté:** Server v Jave v režime URL, režim formulára, Tasks a ďalšie
  rozšírenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->