# Klijent za elicitation u načinu rada URL u Javi

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo je Java inačica `url_client.py`, klijent iz lekcije
[laboratorijske vježbe za način rada URL](../../README.md#run-the-url-mode-lab). Koristi samo suvremeni
API (`io.modelcontextprotocol.modern`) službenog
[MCP Java SDK-a 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
i komunicira s Python `url_server.py`. Za ovu vježbu nema Java poslužitelja.

Klijent prikazuje naziv poslužitelja, puni URL i odredišni host, a zatim
traži potvrdu prije nego što išta otvori. Nikad ne šalje zahtjev samom URL-u, a
ishod saznaje tek ponovnim pokušajem izvornog `tools/call`.

## Preduvjeti

- Temurin JDK 25 (provjereno s 25.0.5.1+2) i Maven 3.9.x.
- Okruženje [rješenja za Python](../python/README.md) , koje pokreće
  `url_server.py` i provjeru usklađenosti.

## Izgradnja i testiranje

U `solution/java`:

```powershell
mvn -B -ntp verify
```

Očekujte `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` i
`BUILD SUCCESS`. Izgradnja zapisuje `target/url-client.jar`.

## Pokretanje

Putem STDIO-a, klijent pokreće `../python/url_server.py` s `python` iz
vašeg `PATH`. Aktivirajte Python okruženje, a zatim u `solution/java`:

```powershell
java -jar target/url-client.jar
```

Dodajte `--python <path>` da biste koristili drugi interpreter, `--no-browser` da biste ispisali
URL umjesto otvaranja preglednika ili `--city` da biste promijenili grad.

Upišite `open`. Otvorit će se zadani preglednik. Prijavite se kao `local-process`,
unesite izmišljeni ključ, primjerice `demo-key-12345`, i odaberite **Poveži**. Vratite se na
terminal i pritisnite Enter.

Za HTTP pokrenite poslužitelj u `solution/python` s aktivnim okruženjem:

```powershell
python -W error url_server.py --http
```

Zatim, u drugom terminalu u `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klijent šalje `Bearer local-alice`, zato se prijavite na stranicu kao `local-alice`.
Ovo je pokrenuto s `--no-browser`, a Enter je pritisnut jednom prije nego što je korak preglednika
dovršen. Port i ID veze razlikuju se pri svakom pokretanju:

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

Ponovno pokrenite poslužitelj, pokrenite klijent i upišite `decline` da biste vidjeli jasno
neuspješan rezultat:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Provjera usklađenosti s Python klijentom

Kad je Python okruženje aktivno, u `solution/java`, nakon izgradnje:

```powershell
python -W error parity_check.py
```

Očekujte `Ran 6 tests` i `OK`. Svaki scenarij pokreće novi `url_server.py`,
jer poslužitelj pamti povezani ključ. Skripta unosi odgovore osobe
i djeluje kao preglednik: učitava stranicu, a zatim šalje obrazac s
vlastitim `Origin`. Ne otvara se stvarni preglednik. Testovi dokazuju:

- `test_http_open_connect_and_retry`: kad se portovi i ID-ovi veza zamaskiraju,
  transkripti Jave i Pythona identični su. Oba prikazuju pristanak, rani
  ponovni pokušaj, korak preglednika, a zatim `complete:`.
- `test_http_decline`: identični transkripti koji završavaju s `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identični transkripti;
  neprepoznat odgovor otkazuje postupak i nikad ne otvara preglednik.
- `test_stdio_open_connect_and_retry`: identični transkripti putem STDIO-a, uz
  prijavu `local-process` .
- `test_unknown_result_type_is_invalid_not_complete`: proxy mijenja završni
  rezultat `resultType` u `mystery`, a Java klijent ne uspijeva umjesto da
  ispiše rezultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy uklanja završni
  rezultat `resultType`, a Java klijent prihvaća rezultat kao potpun.
  Pogledajte [Što Java SDK ovdje radi, a što ne](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit testovi u `UrlClientTest` obuhvaćaju pregled URL-ova, escapiranje kontrolnih
i sličnih znakova, pristanak te provjeru da se veza ne otvara dvaput.

## Koraci vježbe i dokazi

Ovo je šest koraka Java vježbe za provjeru usklađenosti iz lekcije.

1. **Oglašavanje `elicitation.url` pri svakom zahtjevu.** Klijent registrira samo
   rukovatelj za URL s `ToolSpec.urlElicitation`, a SDK sastavlja mogućnosti klijenta za svaki
   zahtjev na temelju registriranih rukovatelja. `url_server.py`
   odbija zahtjev bez `elicitation.url` uz `-32021` prije nego što stvori
   vezu, pa prvi poziv i rani ponovni pokušaj to i dokazuju.
2. **Prikazati poslužitelj, puni URL i host, a zatim zatražiti potvrdu.** Pogledajte
   `UrlModeUser.consent`; transkripti se podudaraju s onima Python klijenta.
3. **Otvaranje tek nakon `open`.** Samo `open` poziva `java.awt.Desktop.browse` (ili
   ispisuje URL s `--no-browser`). Klijent nema putanju koda koja šalje
   zahtjev URL-u. `onlyOpenStartsTheBrowser` provodi pravilo pristanka.
4. **Ponovni pokušaj izvornog poziva.** Svaki `callOnce()` šalje novi JSON-RPC zahtjev
   s novim ID-om. Ponovni pokušaj zadržava iste argumente, točan `requestState`,
   i `inputResponses.connect`. Poslužitelj prihvaća zapečaćeno stanje, koje
   povezuje s pozivateljem i argumentima te dovršava zahtjev.
5. **Odbijanje nepoznatog `resultType`.** SDK to čini, kao što
   `test_unknown_result_type_is_invalid_not_complete` pokazuje. Nepostojeći
   `resultType` poznati je nedostatak, opisan u nastavku.
6. **Ispis istih redaka kao u Python klijentu.** Četiri testa transkripta
   uspoređuju cijeli izlaz, uključujući retke `complete:` i `error: decline:` .

## Što Java SDK ovdje radi, a što ne

- **Da:** `ToolSpec.callOnce()` vraća ili `CallToolResult` ili
  `InputRequiredResult`, pa klijent sam izvodi runde i ispisuje svaki
  `input_required` redak, kao Python klijent. `call()` izvodio bi runde
  umjesto vas putem registriranog rukovatelja; pogledajte
  [Samostalno izvođenje rundi](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Da:** Svaki zahtjev deklarira samo načine elicitationa za koje ima
  rukovatelja. Ovaj klijent deklarira samo način rada URL. Python klijent deklarira način rada obrasca
  i URL zajedno jer njegov SDK oglašava oba načina za jedan povratni poziv.
- **Ne:** Odbija nepostojeći `resultType`. Od 2026-07-28 rezultat
  uključuje `resultType`, a klijent izostalu vrijednost smatra `complete` samo
  za poslužitelje s ranijim revizijama. Java SDK 2.2.0 dekodira izostalu vrijednost kao
  `complete` za svaki poslužitelj, a iz dekodiranih zapisa nije vidljivo je li
  bila izostavljena, pa ovaj klijent ne može dodati tu provjeru. `url_client.py` odbacuje je.
- **Namjerno drukčije:** Kraj unosa u terminalu računa se kao `cancel`.
  Python klijent prekida s `EOFError`.
- **Namjerno drukčije:** Klijent analizira URL-ove pomoću `java.net.URI`, koji je
  stroži od Pythonova `urlsplit`. Otkazuje URL koji `URI` se ne može parsirati.
  Čita host iz sirovog autoriteta, pa i dalje prikazuje upozorenje o
  Punycodeu za hostove s ne-ASCII znakovima.
- **NEPROVJERENO:** Otvaranje stvarnog preglednika pomoću `Desktop.browse`. Automatizirane
  provjere koriste `--no-browser`, pa se preglednik ne pokreće.
- **Nije obuhvaćeno:** Java poslužitelj u načinu rada URL, način rada obrasca, Tasks i druga
  proširenja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->