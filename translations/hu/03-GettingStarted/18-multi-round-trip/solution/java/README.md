# URL-módú elicitation kliens Java nyelven

> Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a lecke Java-portja a `url_client.py`, a lecke
[URL-módú laborjának](../../README.md#run-the-url-mode-lab). Kizárólag a hivatalos
API-ját (`io.modelcontextprotocol.modern`) használja, amely a
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
modern változata, és a Python `url_server.py`klienssel kommunikál. Ehhez a laborhoz nincs Java-szerver.

A kliens megjeleníti a szerver nevét, a teljes URL-t és a célállomás gazdagépét, majd
megerősítést kér, mielőtt bármit megnyitna. Magának az URL-nek soha nem küld kérést, és
az eredményről csak az eredeti újrapróbálásával értesül `tools/call`.

## Előfeltételek

- Temurin JDK 25 (a tesztelés 25.0.5.1+2 verzióval történt) és Maven 3.9.x.
- A [Python-megoldás](../python/README.md) környezetét, amely futtatja a
  `url_server.py` és az egyezőség-ellenőrzést.

## Build és tesztelés

A `solution/java`:

```powershell
mvn -B -ntp verify
```

A következőre számíts: `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` és
`BUILD SUCCESS`. A build ide írja ki `target/url-client.jar`.

## Futtatás

STDIO-n keresztül a kliens a következővel indul: `../python/url_server.py` a `python` a következőből:
saját `PATH`. Aktiváld a Python-környezetet, majd a `solution/java`:

```powershell
java -jar target/url-client.jar
```

Add hozzá a `--python <path>` értéket egy másik interpreter használatához, `--no-browser` az URL kiírásához
böngésző megnyitása helyett, illetve `--city` a város módosításához.

Írd be `open`értékét. Megnyílik az alapértelmezett böngésződ. Jelentkezz be így: `local-process`,
adj meg egy kitalált kulcsot, például `demo-key-12345`értékét, majd válaszd a **Csatlakozás**. Térj vissza
a terminálhoz, és nyomd meg az Entert.

HTTP esetén indítsd el a szervert a `solution/python` könyvtárban, aktivált környezetben:

```powershell
python -W error url_server.py --http
```

Ezután egy másik terminálban, a `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

a kliens a következőt küldi: `Bearer local-alice`, ezért jelentkezz be az oldalon így: `local-alice`.
Ez a futtatás a következőket használta: `--no-browser`, és egyszer megnyomtuk az Entert, mielőtt a böngészőben végrehajtott
lépés befejeződött. A port és a hivatkozásazonosító futtatásonként eltér:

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

Indítsd újra a szervert, futtasd ismét a klienst, és írd be `decline` értékét, hogy egyértelműen lásd a
sikertelenséget:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Az egyezőség ellenőrzése a Python-klienssel

Aktivált Python-környezettel, a `solution/java`könyvtárban, a build után:

```powershell
python -W error parity_check.py
```

A következőre számíts: `Ran 6 tests` és `OK`. Minden forgatókönyv egy új `url_server.py`,
példányt indít, mert a szerver megjegyzi a csatlakoztatott kulcsot. A szkript beírja az illető
válaszait, és böngészőként működik: betölti az oldalt, majd elküldi az űrlapot a
oldal saját `Origin`értékével. Valódi böngésző nem nyílik meg. A tesztek bizonyítják, hogy:

- `test_http_open_connect_and_retry`: a portok és a hivatkozásazonosítók kitakarása után a
  Java- és Python-átiratok azonosak. Mindkettőben szerepel a hozzájárulás, egy korai
  újrapróbálás, a böngészős lépés, majd a `complete:`.
- `test_http_decline`: azonos átiratok, amelyek a következővel végződnek: `error: decline:`.
- `test_http_unrecognized_answer_cancels`: azonos átiratok; egy
  fel nem ismert válasz megszakítja a folyamatot, és soha nem nyitja meg a böngészőt.
- `test_stdio_open_connect_and_retry`: azonos átiratok STDIO-n keresztül, a
  bejelentkezéssel. `local-process` bejelentkezés.
- `test_unknown_result_type_is_invalid_not_complete`: egy proxy módosítja a
  végső `resultType` értéket erre: `mystery`értékre, ezért a Java-kliens az eredmény
  kiírása helyett hibát jelez.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: egy proxy eltávolítja a
  végső `resultType`értéket, ezért a Java-kliens teljesnek fogadja el az eredményt.
  Lásd: [Mit tesz és mit nem tesz itt a Java SDK](#what-the-java-sdk-does-and-doesnt-do-here).

A JUnit-tesztek a következőben: `UrlClientTest` az URL-ek ellenőrzését, a vezérlőkarakterek és az azokra hasonlító karakterek escape-elését, a hozzájárulást, valamint azt vizsgálják, hogy egy hivatkozás ne nyíljon meg kétszer.
és a hasonló karaktereket, a hozzájárulást, valamint azt, hogy egy hivatkozás ne nyíljon meg kétszer.

## A gyakorlat lépései és bizonyítékai

Ez a lecke Java-egyezőségi gyakorlatának hat lépése.

1. **Hirdesd meg a `elicitation.url` értéket minden kérésben.** A kliens kizárólag
   URL-kezelőt regisztrál a `ToolSpec.urlElicitation`értékkel, az SDK pedig az egyes kérések kliensképességeit a regisztrált kezelők alapján állítja össze.
   Képességek regisztrált kezelők alapján. `url_server.py`
   elutasítja az olyan kérést, amely nem tartalmaz `elicitation.url` értéket, a `-32021` értékkel, mielőtt létrehozna
   egy hivatkozást; így ezt az első hívás és a korai újrapróbálás is bizonyítja.
2. **Jelenítse meg a szervert, a teljes URL-t és a gazdagépet, majd kérjen megerősítést.** Lásd
   `UrlModeUser.consent`; az átiratok megegyeznek a Python-kliensével.
3. **Csak a `open`.** után nyissa meg `open` kéri `java.awt.Desktop.browse` (vagy
   kiírja az URL-t a `--no-browser`)értékkel. A kliens kódjában nincs olyan útvonal, amely
   kérést küldene az URL-re. `onlyOpenStartsTheBrowser` ellenőrzi a hozzájárulási szabályt.
4. **Próbálja újra az eredeti hívást.** minden alkalommal `callOnce()` új JSON-RPC-kérést küld
   új azonosítóval. Az újrapróbálás ugyanazokat az argumentumokat, valamint a pontos `requestState`,
   értéket és `inputResponses.connect`értéket használja. A szerver elfogadja a lezárt állapotot, amelyet
   a hívóhoz és az argumentumokhoz köt, majd befejezi a folyamatot.
5. **Ismeretlen `resultType`.** elutasítása
   `test_unknown_result_type_is_invalid_not_complete` Az SDK ezt teszi, ahogy a
   `resultType` bemutatja. A hiányzó
6. **kezelése ismert hiányosság, amelyről a következő rész szól..** Ugyanazoknak a soroknak a kiírása, mint a Python-kliensben
   A négy átiratteszt `complete:` a teljes kimenetet hasonlítja össze, beleértve a `error: decline:` és a

## sorokat is.

- **Mit tesz és mit nem tesz itt a Java SDK:** `ToolSpec.callOnce()` Igen `CallToolResult` Egy-egy kérés eredménye vagy
  `InputRequiredResult`vagy
  `input_required` lehet, ezért a kliens maga futtatja a köröket, és kiír minden `call()` sort, akárcsak a Python-kliens. Az SDK a regisztrált kezelőn keresztül maga futtatná a köröket; lásd:
  A körök önálló futtatása
  [A körök önálló futtatása](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Igen:** Minden kérés csak azokat az elicitation módokat deklarálja, amelyekhez tartozik
  kezelő. Ez a kliens csak az URL-módot deklarálja. A Python-kliens az űrlap- és az URL-módot is deklarálja,
  mert az SDK-ja mindkettőt meghirdeti egyetlen visszahíváshoz.
- **Nem:** Utasítja el a hiányzó `resultType`értéket. 2026-07-28-tól egy eredmény
  tartalmazza a `resultType`mezőt, és a kliens a hiányzó értéket `complete` értékként kezeli, de csak a korábbi verziójú szerverek esetén.
  A Java SDK 2.2.0 minden szervernél
  `complete` értékként dekódolja a hiányzó értéket, és a dekódolt rekordokból nem derül ki, hogy az
  hiányzott-e, ezért ez a kliens nem tudja elvégezni az ellenőrzést. `url_client.py` elutasítja azt.
- **Szándékosan eltérő:** A terminális bemenet végének elérése `cancel`.
  megszakítást jelent. A Python-kliens egy `EOFError`.
- **értékkel áll le.:** Szándékosan eltérő `java.net.URI`A kliens az URL-ek feldolgozására a
  osztályt használja, amely szigorúbb a Python `urlsplit`megoldásánál. Megszakítja azt az URL-t, amelyet `URI` nem tud feldolgozni.
  A gazdagépet a nyers authority részből olvassa ki, ezért a nem ASCII gazdagépek esetében is megjelenik a
  Punycode-ra figyelmeztető üzenet.
- **NINCS ELLENŐRIZVE:** Valódi böngésző megnyitása a `Desktop.browse`segítségével. Az automatizált
  ellenőrzések a `--no-browser`értéket használják, ezért nem indul böngésző.
- **Nem tárgyalja:** A Java URL-módú szerver, az űrlapmód, a Tasks és más
  bővítmények.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->