# Klient pro elicitation v režimu URL v Javě

> Tato lekce vychází z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto je port klienta z lekce do Javy `url_client.py`, klienta z lekce
[laboratoře režimu URL](../../README.md#run-the-url-mode-lab). Používá pouze moderní
API (`io.modelcontextprotocol.modern`) oficiálního
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
a komunikuje s Python `url_server.py`. Pro tuto laboratoř neexistuje Java server.

Klient zobrazí název serveru, úplnou URL a cílového hostitele a poté
se zeptá, než cokoli otevře. Nikdy neodesílá požadavek na samotnou URL a
výsledek zjistí až opakováním původního `tools/call`.

## Předpoklady

- Temurin JDK 25 (ověřeno s verzí 25.0.5.1+2) a Maven 3.9.x.
- Prostředí [řešení v Pythonu](../python/README.md) , které spouští
  `url_server.py` a kontrolu parity.

## Sestavení a testování

V `solution/java`:

```powershell
mvn -B -ntp verify
```

Očekávejte `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` a
`BUILD SUCCESS`. Sestavení zapisuje `target/url-client.jar`.

## Spuštění

Přes STDIO klient spustí `../python/url_server.py` s `python` z
vašeho `PATH`. Aktivujte prostředí Pythonu a poté v `solution/java`:

```powershell
java -jar target/url-client.jar
```

Přidejte `--python <path>` pro použití jiného interpretu, `--no-browser` pro vypsání
URL místo otevření prohlížeče nebo `--city` pro změnu města.

Zadejte `open`. Otevře se výchozí prohlížeč. Přihlaste se jako `local-process`,
a zadejte smyšlený klíč, například `demo-key-12345`a vyberte **Connect**. Vraťte se do
terminálu a stiskněte Enter.

Pro HTTP spusťte server v `solution/python` s aktivním prostředím:

```powershell
python -W error url_server.py --http
```

Potom v jiném terminálu v `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klient odešle `Bearer local-alice`, takže se na stránce přihlaste jako `local-alice`.
Toto spuštění použilo `--no-browser`, a Enter byl jednou stisknut předtím, než byl krok v prohlížeči
dokončen. Port a ID odkazu se při každém spuštění liší:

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

Restartujte server, spusťte klienta znovu a zadejte `decline` abyste viděli jasný
neúspěch:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Ověření parity s klientem v Pythonu

S aktivním prostředím Pythonu v `solution/java`, po sestavení:

```powershell
python -W error parity_check.py
```

Očekávejte `Ran 6 tests` a `OK`. Každý scénář spustí nový `url_server.py`,
protože server si pamatuje připojený klíč. Skript zadává odpovědi osoby
a jedná jako prohlížeč: načte stránku a poté odešle formulář s
vlastním `Origin`. Neotevře se žádný skutečný prohlížeč. Testy prokazují:

- `test_http_open_connect_and_retry`: po zamaskování portů a ID odkazů jsou přepisy
  v Javě a Pythonu totožné. Oba zobrazují souhlas, časné
  opakování, krok v prohlížeči a poté `complete:`.
- `test_http_decline`: totožné přepisy končící `error: decline:`.
- `test_http_unrecognized_answer_cancels`: totožné přepisy;
  neznámá odpověď zruší akci a nikdy neotevře prohlížeč.
- `test_stdio_open_connect_and_retry`: totožné přepisy přes STDIO s
  přihlášením přes `local-process` formulář.
- `test_unknown_result_type_is_invalid_not_complete`: proxy změní
  závěrečné `resultType` na `mystery`a Java klient selže, místo aby
  vypsal výsledek.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy odstraní
  závěrečné `resultType`a Java klient přijme výsledek jako úplný.
  Viz [Co Java SDK v tomto případě dělá a nedělá](#what-the-java-sdk-does-and-doesnt-do-here).

Testy JUnit v `UrlClientTest` pokrývají kontrolu URL, escapování řídicích
a podobně vypadajících znaků, souhlas a zabránění opakovanému otevření odkazu.

## Kroky cvičení a důkazy

Toto je šest kroků cvičení parity klienta v Javě z této lekce.

1. **Oznamovat `elicitation.url` při každém požadavku.** Klient registruje pouze
   obslužnou rutinu URL pomocí `ToolSpec.urlElicitation`a SDK sestavuje možnosti klienta pro každý
   požadavek z registrovaných obslužných rutin. `url_server.py`
   odmítá požadavek bez `elicitation.url` s `-32021` než vytvoří
   odkaz, takže to potvrzuje první volání i časné opakování.
2. **Zobrazit server, úplnou URL a hostitele a poté požádat.** Viz
   `UrlModeUser.consent`; přepisy odpovídají přepisům klienta v Pythonu.
3. **Otevřít až po `open`.** Pouze `open` volá `java.awt.Desktop.browse` (nebo
   vypíše URL s `--no-browser`). Klient nemá žádnou cestu v kódu, která by odeslala
   požadavek na URL. `onlyOpenStartsTheBrowser` ověřuje pravidlo souhlasu.
4. **Opakovat původní volání.** Každé `callOnce()` odešle nový požadavek JSON-RPC
   s novým ID. Při opakování zůstávají stejné argumenty, přesné `requestState`,
   a `inputResponses.connect`. Server přijme zapečetěný stav, který
   sváže s volajícím a argumenty, a dokončí požadavek.
5. **Odmítnout neznámé `resultType`.** SDK to dělá, jak
   `test_unknown_result_type_is_invalid_not_complete` ukazuje. Chybějící
   `resultType` je známou mezerou popsanou dále.
6. **Vypsat stejné řádky jako klient v Pythonu.** Čtyři testy přepisů
   porovnávají celý výstup včetně řádků `complete:` a `error: decline:` .

## Co Java SDK v tomto případě dělá a nedělá

- **Dělá:** `ToolSpec.callOnce()` vrací buď `CallToolResult` nebo
  `InputRequiredResult`, takže klient provádí jednotlivá kola sám a vypisuje každý
  `input_required` řádek stejně jako klient v Pythonu. `call()` by za vás provedlo jednotlivá kola
  prostřednictvím registrované obslužné rutiny; viz
  [Provádění kol vlastními silami](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Dělá:** Každý požadavek deklaruje pouze režimy elicitation, pro které má
  obslužnou rutinu. Tento klient deklaruje pouze režim URL. Klient v Pythonu deklaruje režim formuláře
  i URL, protože jeho SDK oznamuje oba režimy pro jedno zpětné volání.
- **Nedělá:** Neodmítá chybějící `resultType`. Od 2026-07-28 výsledek
  obsahuje `resultType`a klient považuje chybějící hodnotu za `complete` pouze
  u serverů se staršími revizemi. Java SDK 2.2.0 dekóduje chybějící hodnotu jako
  `complete` u každého serveru a z dekódovaných záznamů není zřejmé, zda
  chyběla, takže tento klient nemůže tuto kontrolu doplnit. `url_client.py` ji odmítá.
- **Záměrně odlišné:** Konec vstupu v terminálu se počítá jako `cancel`.
  Klient v Pythonu skončí s `EOFError`.
- **Záměrně odlišné:** Klient parsuje URL pomocí `java.net.URI`, který
  je přísnější než `urlsplit`parser URL v Pythonu. Zruší URL, kterou `URI` nelze parsovat.
  Hostitele načítá z nezpracované autority, takže se i u hostitelů s neASCII znaky zobrazí upozornění na
  Punycode.
- **NEOVĚŘENO:** Otevření skutečného prohlížeče pomocí `Desktop.browse`. Automatické
  testy používají `--no-browser`, takže se žádný prohlížeč nespustí.
- **Nepokryto:** Java server pro režim URL, režim formuláře, Tasks a další
  rozšíření.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->