# Brezstanjedrno jedro z Javo

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spoznajte odkrivanje, metapodatke za posamezno zahtevo, eksplicitne ročaje in avtorizacijo med replikami
z uradnim kompletom SDK MCP za Javo. Preberite
[lekcijo in opozorilo glede identitete, ki velja samo lokalno](../../README.md) pred zagonom v načinu HTTP
.

Ta prenos uporablja samo sodobni API kompleta SDK, `io.modelcontextprotocol.modern`. Ne uporablja
zastarelih paketov `io.modelcontextprotocol.server` in
`io.modelcontextprotocol.client` paketov ali Spring. Obnaša se kot rešitve za Python,
TypeScript in C# ter uspešno prestane iste jezikovno neodvisne teste.

## Predpogoji in nastavitev

Uporabite Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x in Python 3.13.17 za
standardne testne izvajalnike iz standardne knjižnice. V tem imeniku:

```powershell
mvn -B -ntp clean verify
```

To se prevede z `--release 25`, zažene tri teste JUnit in sestavi dva
izvedljiva arhiva JAR: `target\server.jar` in `target\client.jar`. Opozorila pri prevajanju se obravnavajo kot napake.
Opozorila pri prevajanju se obravnavajo kot napake.

Zaklenjene različice so:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` ter Jackson 3 za preslikavo JSON
  preslikovalnik).
- `tomcat-embed-core` 11.0.29, vsebnik servletov, ki poganja SDK-jeve
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ki beleži na stderr, da STDIO ostane čist.
- JUnit 6.1.3.

Sam SDK vključuje `reactor-core` 3.9.0-RC1, kar je različica, ki jo
`mcp-core` določa 2.2.0. Ta primer je ne prepiše.

Izvorne datoteke so v `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` vsebuje dve orodji in skupno shrambo košaric:
  ročaje, ki jih izda strežnik in so vezani na klicatelja, 300-sekundni rok veljavnosti ter
  omejitev 100 košaric.
- `StatelessServer.java` poganja enega SDK `McpServer` prek STDIO, ali pa z `--http`
  poganja dve Tomcatovi repliki za prehodom.
- `LocalBoundary.java` je filter servletov s preverjanji Origin, Host in
  učnega žetona. Klicatelja posreduje SDK-ju prek konteksta
  prenosa.
- `Gateway.java` je izmenični prehod HTTP, ki vsakemu odgovoru doda glavo `X-Replica` glavo
  v vsak odgovor.
- `StatelessClient.java` je odjemalec SDK: odkrivanje, preverjanje nepodprte različice, namigi za predpomnilnik in ročaj, ki deluje tudi na drugi repliki.
  je odjemalec SDK: odkrivanje, preverjanje nepodprte različice, namigi za predpomnilnik in ročaj, ki deluje tudi na drugi repliki.

## Zagon

```powershell
java -jar target\client.jar
```

Odjemalec zažene `target\server.jar` prek STDIO in izpiše:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Odjemalec zaklene revizijo in izvede pravo odkrivanje brez nadomestne možnosti za zastareli protokol.
nadomestne možnosti.

Za HTTP naj ta strežnik ostane zagnan:

```powershell
java -jar target\server.jar --http
```

Izpiše `{"url":"http://127.0.0.1:8017/mcp"}`. Uporabite `--port 0` za izbiro
proste vrat. V drugem terminalu:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Pričakujte `Created on A; continued on B` (ali `B` nato `A`) in
`Documents: guide`. Strežnik ustavite s Ctrl+C.

## Preverjanje

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Pričakujte:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokola:** pet uspešnih testov.
- **Test prepisa:** en uspešen test, ki predvaja vseh devet korakov
  skupnega prepisa komunikacije.
- **Inšpektor:** dve orodji na seznamu, v tem vrstnem redu: `create_basket` nato
  `add_document`.

Testi sami zaženejo in ustavijo svoje strežnike. Izvor API-ja in omejitve dokazov
so opisani v [lekciji](../../README.md#inspector-and-source-provenance).

## Kaj javanski SDK tukaj počne in česa ne

SDK skrbi za jedro protokola. Ta primer ga uporablja za:

- `server/discover` in ovojnico za vsako zahtevo. `_meta` Zahteva brez
  `_meta` povzroči napako Invalid Params (`-32602`). Nepodprta različica povzroči
  `-32022`, pri čemer so podprte različice navedene v `data.supported`.
- Namigi za predpomnilnik. `ToolsFeature.ofSync` privzeto `tools/list` na `ttlMs=0` in
  `cacheScope=private`. Repozitorij vrne orodja v nespremenljivem vrstnem redu.
- Preverjanje, ali se `Mcp-Method` in `Mcp-Name` glave ujemajo z vsebino telesa, pri čemer se ob neujemanje uporabi
  `-32020` ob neujemanjih.
- Preverjanje argumentov orodij in strukturiranih rezultatov glede na vhodne
  in izhodne sheme posameznega orodja.
- Preverjanje glave Host prek `DefaultServerTransportSecurityValidator`.
- Pri HTTP ni glave seje. Vsaka zahteva se obravnava samostojno, zato lahko
  prehod zahtevo pošlje kateri koli repliki.

Primer nekatere stvari doda sam, nekatere funkcije pa niso implementirane:

- **Preverjanje izvora.** Lekcija sprejema samo `http` izvore za
  `localhost` ali `127.0.0.1`; prazni izvori in izvori, ki niso povratne zanke, prejmejo 403.
- **Identiteta klicatelja.** Preslikava žetona bearer v klicatelja je vzorčna koda in
  sprejema samo dva dokumentirana lokalna učna žetona. SDK zagotavlja
  `contextExtractor` priklopno točko, ki klicatelja posreduje orodjem. Pri STDIO ni
  glav, zato je klicatelj `local-process`.
- **Preverjanje nepodprte različice.** Odjemalec SDK vedno pošlje lastno različico protokola
  zahtevo `1900-01-01` ročno sestavi ovojnico zahteve in jo
  pošlje prek metode `exchange` transporta SDK-ja.
- **Replike in prehod.** Obe repliki se izvajata v enem JVM in si delita shrambo košaric
  ter ključ, ki zapečati stanje zahteve z več krogi. Skupina
  ločnih procesov bi potrebovala podatkovno zbirko in nastavljen skupni ključ. Prehod
  je vzorčna koda, ne del SDK-ja.
- **Ni preizkušeno.** Zahteve z več krogi (`input_required`),
  `subscriptions/listen`, SDK pa podpira tudi vire
  ki jih ta lekcija ne uporablja, zato jih testi ne preverjajo.
- **Ni podprto.** Razširitev Tasks v Java SDK 2.2.0 ni podprta
  ([strežnik](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [odjemalec](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Ta primer ne trdi, da podpira razširitev.
- **Stabilnost API-ja.** Sodobni API se lahko spreminja v manjših izdajah do različice 3.0.
- **Začasni imeniki.** Tomcat ustvari prazne začasne imenike pod
  `%TEMP%\mcp-for-beginners-17-java`. Po zagonu jih lahko izbrišete.

## Razlike pri selitvi

To so spremembe glede na javanski strežnik, napisan za revizijo z dne 2025-11-25.
Viri:
[opombe ob izdaji Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[DNEVNIK SPREMEMB](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[strežnika MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[odjemalca MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
in [dnevnik sprememb specifikacije](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Za spremembe API-ja znotraj različice 2.x glejte
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Izbira API-ja.** Strežnik iz obdobja 2025-11-25 uporablja zastareli
  `io.modelcontextprotocol.server.McpServer`. Ta strežnik uporablja
  `io.modelcontextprotocol.modern.server.McpServer`. Protokol izberete tako, da
  izberete paket; nič se ne preklopi samodejno.
- **Rokovanje.** Izmenjava `initialize` in `notifications/initialized` je odpravljena. Sodobni strežnik zavrne
  z napako nepodprte različice. Odjemalci pokličejo `initialize` z napako nepodprte različice. Odjemalci pokličejo
  , ali pa neposredno pošljejo zahtevo. `server/discover`, ali pa neposredno pošljejo zahtevo.
- **Zmogljivosti in različica.** Te so bile dogovorjene enkrat na povezavo. Zdaj
  jih vsebuje vsaka zahteva v `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, in
  `clientInfo`).
- **Seje.** Ni glave `Mcp-Session-Id` in ni stanja posamezne seje.
  Strežnik ne pošlje glave seje. Stanje je shranjeno v ročajih, ki jih izda strežnik
  in so vezani na klicatelja.
- **Glave HTTP.** Odjemalci pošljejo `Mcp-Method` in `Mcp-Name`, strežnik pa
  ju preveri glede na vsebino telesa.
- **Katalogi.** Specifikacije, registrirane na strežniku, so nadomeščene z
  repozitoriji, ki jih implementirate, na primer `McpSyncToolRepository`, skupaj z namigi za
  predpomnilnik.
- **Zahteve od strežnika do odjemalca.** Vzorčenje, pridobivanje podatkov, korenske poti in ping so
  nadomeščeni z `input_required` rezultati. Korenske poti, vzorčenje in beleženje so
  zastareli.

Zastarela možnost brez stanja (`McpStatelessSyncServer` z
`HttpServletStatelessServerTransport`) ni protokol iz 2026-07-28. Še vedno
uporablja 2025-11-25 in starejše revizije. Opombe ob izdaji 2.2.0 pravijo, da sodobni
paket obstaja »za razlikovanje tega 'sodobnega protokola brez stanja' od
'zastarele implementacije brez stanja'«. Če uporabljate Spring AI 2.1.0, izrecno izberite način
`MODERN` ; privzeta zastarela možnost ne pomeni, da je strežnik skladen s
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->