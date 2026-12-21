# Odjemalec za pridobivanje v načinu URL v Javi

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To je različica v Javi za `url_client.py`, odjemalca iz lekcije za
[laboratorijsko vajo za način URL](../../README.md#run-the-url-mode-lab). Uporablja samo sodobni
API (`io.modelcontextprotocol.modern`) uradnega
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
in komunicira s Pythonovim `url_server.py`. Za to laboratorijsko vajo ni strežnika v Javi.

Odjemalec prikaže ime strežnika, celoten URL in ciljni gostitelj, nato
pred odpiranjem česar koli vpraša za dovoljenje. Nikoli ne pošlje zahteve na sam URL in
izid izve šele s ponovnim poskusom izvirnega `tools/call`.

## Predpogoji

- Temurin JDK 25 (preverjeno z različico 25.0.5.1+2) in Maven 3.9.x.
- rešitev [Pythonova rešitev](../python/README.md) okolje, v katerem se izvajata
  `url_server.py` in preverjanje enakovrednosti.

## Gradnja in preizkus

V `solution/java`:

```powershell
mvn -B -ntp verify
```

Pričakujte `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` in
`BUILD SUCCESS`. Gradnja zapiše `target/url-client.jar`.

## Zagon

Pri uporabi STDIO odjemalec zažene `../python/url_server.py` z `python` iz
svojega `PATH`. Aktivirajte Pythonovo okolje, nato v `solution/java`:

```powershell
java -jar target/url-client.jar
```

Dodajte `--python <path>` če želite uporabiti drug tolmač, `--no-browser` za izpis
URL namesto odpiranja brskalnika ali `--city` za spremembo mesta.

Vnesite `open`. Odpre se stran v privzetem brskalniku. Prijavite se kot `local-process`,
in vnesite izmišljeni ključ, na primer `demo-key-12345`, ter izberite **Connect**. Vrnite se v
terminal in pritisnite Enter.

Za HTTP zaženite strežnik v `solution/python` z aktiviranim okoljem:

```powershell
python -W error url_server.py --http
```

Nato v drugem terminalu v `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Odjemalec pošlje `Bearer local-alice`, zato se na strani prijavite kot `local-alice`.
Ta zagon je uporabil `--no-browser`, tipka Enter pa je bila pritisnjena enkrat, preden je bil korak v brskalniku
končan. Vrata in ID povezave se pri vsakem zagonu razlikujejo:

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

Znova zaženite strežnik, ponovno zaženite odjemalca in vnesite `decline` za prikaz jasnega
neuspešnega izida:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Preverjanje enakovrednosti s Pythonovim odjemalcem

Ko je Pythonovo okolje aktivno, v `solution/java`, po gradnji:

```powershell
python -W error parity_check.py
```

Pričakujte `Ran 6 tests` in `OK`. Vsak scenarij zažene nov `url_server.py`,
ker si strežnik zapomni povezani ključ. Skript vnese uporabnikove
odgovore in deluje kot brskalnik: naloži stran, nato pošlje obrazec z
lastnim `Origin`. Pravi brskalnik se ne odpre. Preizkusi dokazujejo:

- `test_http_open_connect_and_retry`: ko so vrata in ID-ji povezav zakriti, sta prepisa
  v Javi in Pythonu enaka. Oba prikažeta soglasje, zgodnji
  ponovni poskus, korak v brskalniku in nato `complete:`.
- `test_http_decline`: enaka prepisa, ki se končata z `error: decline:`.
- `test_http_unrecognized_answer_cancels`: enaka prepisa;
  neprepoznan odgovor prekliče postopek in brskalnik se nikoli ne odpre.
- `test_stdio_open_connect_and_retry`: enaka prepisa prek STDIO, z
  postopkom `local-process` prijave.
- `test_unknown_result_type_is_invalid_not_complete`: posredniški strežnik spremeni
  končni `resultType` v `mystery`, odjemalec v Javi pa odpove, namesto da bi
  izpisal rezultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: posredniški strežnik odstrani
  končni `resultType`, odjemalec v Javi pa rezultat sprejme kot dokončan.
  Glejte [Kaj Java SDK tukaj podpira in česa ne](#what-the-java-sdk-does-and-doesnt-do-here).

Preizkusi JUnit v `UrlClientTest` zajemajo pregled URL-ja, ubežanje kontrolnih
in podobnih znakov, soglasje ter preprečevanje dvakratnega odpiranja povezave.

## Koraki vaje in dokazi

To je šest korakov vaje za enakovrednost različice lekcije v Javi.

1. **Oglašuje `elicitation.url` pri vsaki zahtevi.** Odjemalec registrira samo
   obravnavo URL-jev z `ToolSpec.urlElicitation`, SDK pa izdela zmožnosti odjemalca za vsako
   zahtevo na podlagi registriranih obravnavalnikov. `url_server.py`
   zavrne zahtevo brez `elicitation.url` z `-32021` preden ustvari
   povezavo, zato to potrjujeta tako prvi klic kot zgodnji ponovni poskus.
2. **Prikaže strežnik, celoten URL in gostitelja, nato pa zaprosi za dovoljenje.** Glejte
   `UrlModeUser.consent`; prepisi se ujemajo s prepisom Pythonovega odjemalca.
3. **Odpre šele po `open`.** Samo `open` pokliče `java.awt.Desktop.browse` (ali
   izpiše URL z `--no-browser`). Odjemalec nima poti kode, ki bi poslala
   zahtevo na URL. `onlyOpenStartsTheBrowser` preveri pravilo glede soglasja.
4. **Ponovno poskusi izvirni klic.** Vsak `callOnce()` pošlje novo zahtevo JSON-RPC
   z novim ID-jem. Ponovni poskus ohrani enake argumente, natančno `requestState`,
   in `inputResponses.connect`. Strežnik sprejme zapečateno stanje, ki ga
   poveže s klicateljem in argumenti, ter dokonča postopek.
5. **Zavrne neznani `resultType`.** To naredi SDK, kot
   `test_unknown_result_type_is_invalid_not_complete` prikazuje. Manjkajoči
   `resultType` je znana pomanjkljivost, opisana v nadaljevanju.
6. **Izpiše enake vrstice kot Pythonov odjemalec.** Štirje preizkusi prepisov
   primerjajo celoten izpis, vključno z vrsticama `complete:` in `error: decline:` .

## Kaj Java SDK tukaj podpira in česa ne

- **Ali:** `ToolSpec.callOnce()` vrne bodisi `CallToolResult` ali
  `InputRequiredResult`, zato odjemalec sam izvede kroge in izpiše vsako
  `input_required` vrstico, tako kot Pythonov odjemalec. `call()` bi kroge izvedel
  namesto vas prek registriranega obravnavalnika; glejte
  [Samostojno izvajanje krogov](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Ali:** Vsaka zahteva navede samo načine pridobivanja, za katere obstaja
  obravnavalnik. Ta odjemalec navaja samo način URL. Pythonov odjemalec navaja načina obrazca
  in URL skupaj, ker njegov SDK za en povratni klic oglašuje oba.
- **Ne:** zavrne manjkajočega `resultType`. Od 2026-07-28 rezultat
  vključuje `resultType`, odjemalec pa manjkajočo vrednost obravnava kot `complete` samo
  za strežnike iz starejših revizij. Java SDK 2.2.0 dekodira manjkajočo vrednost kot
  `complete` za vse strežnike, dekodirani zapisi pa ne povedo, ali je bila
  odsotna, zato odjemalec tega preverjanja ne more dodati. `url_client.py` jo zavrne.
- **Razlika po zasnovi:** Konec vnosa v terminalu šteje kot `cancel`.
  Pythonov odjemalec se ustavi z `EOFError`.
- **Razlika po zasnovi:** Odjemalec razčleni URL-je z `java.net.URI`, ki je
  strožji od Pythonovega `urlsplit`. Prekliče URL, ki ga `URI` ni mogoče razčleniti.
  Gostitelja prebere iz neobdelanega dela authority, zato so tudi gostitelji z znaki, ki niso ASCII, deležni opozorila glede
  Punycode.
- **NI PREVERJENO:** odpiranje pravega brskalnika z `Desktop.browse`. Avtomatizirani
  preizkusi uporabljajo `--no-browser`, zato se brskalnik ne zažene.
- **Ni zajeto:** strežnik za način URL v Javi, način obrazca, Tasks in druge
  razširitve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->