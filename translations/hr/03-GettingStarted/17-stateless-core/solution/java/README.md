# Bezstanjna jezgra s Javom

> Ova lekcija obuhvaća [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite otkrivanje, metapodatke po zahtjevu, eksplicitne ručke i autorizaciju među replikama
uz službeni MCP Java SDK. Pročitajte
[lekciju i upozorenje o identitetu samo za lokalnu upotrebu](../../README.md) prije pokretanja HTTP
načina rada.

Ovaj port koristi samo moderni API SDK-a, `io.modelcontextprotocol.modern`. On
ne koristi naslijeđeni `io.modelcontextprotocol.server` ni
`io.modelcontextprotocol.client` pakete ni Spring. Ponaša se poput rješenja za Python,
TypeScript i C# i prolazi iste jezično neovisne testove.

## Preduvjeti i postavljanje

Koristite Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x i Python 3.13.17 za
standardne testne programe iz standardne biblioteke. U ovom direktoriju:

```powershell
mvn -B -ntp clean verify
```

Ovo se kompajlira pomoću `--release 25`, pokreće tri JUnit testa i izrađuje dvije
izvršive JAR datoteke: `target\server.jar` i `target\client.jar`. Kompilacija tretira
upozorenja kao pogreške.

Verzije su fiksirane na:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` uz Jackson 3 JSON
  preslikavač).
- `tomcat-embed-core` 11.0.29, servletni spremnik koji pokreće SDK-ov
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, koji zapisuje u stderr kako bi STDIO ostao čist.
- JUnit 6.1.3.

Sam SDK uključuje `reactor-core` 3.9.0-RC1, što je verzija koju
`mcp-core` 2.2.0 deklarira. Ovaj primjer je ne nadjačava.

Izvorne datoteke nalaze se u `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` sadrži dva alata i zajedničko spremište košarica:
  ručke koje izdaje poslužitelj i koje su vezane uz pozivatelja, istek nakon 300 sekundi te
  ograničenje od 100 košarica.
- `StatelessServer.java` pokreće jedan SDK `McpServer` putem STDIO-a ili, uz `--http`
  pokreće dvije Tomcat replike iza pristupnika.
- `LocalBoundary.java` je servletni filtar s provjerama Origin, Host i
  provjerama nastavka
  konteksta transporta.
- `Gateway.java` je HTTP pristupnik koji raspoređuje zahtjeve kružno i dodaje `X-Replica` zaglavlje
  svakom odgovoru.
- `StatelessClient.java` je SDK klijent: otkrivanje, provjera nepodržane verzije
  savjeti za predmemoriranje i ručka koja nastavlja rad na drugoj replici.

## Pokretanje

```powershell
java -jar target\client.jar
```

Klijent pokreće `target\server.jar` putem STDIO-a i ispisuje:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klijent fiksira reviziju i provodi stvarno otkrivanje, bez rezervnog rješenja za naslijeđeni
protokol.

Za HTTP ostavite ovaj poslužitelj pokrenut:

```powershell
java -jar target\server.jar --http
```

Ispisuje `{"url":"http://127.0.0.1:8017/mcp"}`. Upotrijebite `--port 0` za odabir
slobodnog porta. U drugom terminalu:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Očekujte `Created on A; continued on B` (ili `B` zatim `A`) i
`Documents: guide`. Zaustavite poslužitelj pomoću Ctrl+C.

## Provjera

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

Očekujte:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokola:** pet uspješnih testova.
- **Test transkripta:** jedan uspješan test koji ponovno izvodi svih devet koraka
  zajedničkog transkripta protokola.
- **Inspektor:** dva navedena alata, ovim redoslijedom: `create_basket` zatim
  `add_document`.

Testovi sami pokreću i zaustavljaju svoje poslužitelje. Podrijetlo API-ja i ograničenja dokaza
nalaze se u [lekciji](../../README.md#inspector-and-source-provenance).

## Što Java SDK ovdje radi, a što ne

SDK obrađuje jezgru protokola. Ovaj se primjer oslanja na njega za:

- `server/discover` i omotnicu po zahtjevu. `_meta` Zahtjev bez
  `_meta` daje pogrešku Invalid Params (`-32602`). Nepodržana verzija daje pogrešku
  `-32022`, a podržane verzije navedene su u `data.supported`.
- Savjete za predmemoriranje. `ToolsFeature.ofSync` zadano postavlja `tools/list` na `ttlMs=0` i
  `cacheScope=private`. Repozitorij vraća alate fiksnim redoslijedom.
- Provjeru podudaraju li se `Mcp-Method` i `Mcp-Name` zaglavlja s tijelom, uz
  `-32020` u slučaju nepodudaranja.
- Provjeru argumenata alata i strukturiranih rezultata prema ulaznim
  i izlaznim shemama svakog alata.
- Provjere zaglavlja Host putem `DefaultServerTransportSecurityValidator`.
- Za HTTP se ne koristi zaglavlje sesije. Svaki se zahtjev obrađuje zasebno, pa
  pristupnik može usmjeriti zahtjev na bilo koju repliku.

Uzorak neke stvari dodaje sam, a neke nisu implementirane:

- **Provjera Origin.** Lekcija prihvaća samo `http` izvore za
  `localhost` ili `127.0.0.1`; prazni izvori i izvori koji nisu s lokalnog računala dobivaju odgovor 403.
- **Identitet pozivatelja.** Preslikavanje nositelja tokena u pozivatelja dio je oglednog koda i
  prihvaća samo dva dokumentirana lokalna tokena za podučavanje. SDK pruža
  `contextExtractor` priključnu točku koja prosljeđuje pozivatelja alatima. Putem STDIO-a
  nema zaglavlja pa je pozivatelj `local-process`.
- **Provjera nepodržane verzije.** SDK klijent uvijek šalje vlastitu verziju
  protokola. Klijent ručno sastavlja omotnicu `1900-01-01` zahtjeva i
  šalje je putem metode `exchange` transporta SDK-a.
- **Replike i pristupnik.** Obje replike rade u jednom JVM-u i dijele spremište košarica
  te ključ kojim se štiti stanje zahtjeva s više krugova. Flota od
  zasebnih procesa trebala bi bazu podataka i konfigurirani zajednički ključ. Taj
  je pristupnik ogledni kod, a ne dio SDK-a.
- **Nije obuhvaćeno testovima.** Zahtjevi s više krugova (`input_required`),
  `subscriptions/listen`, a SDK podržava resurse, no oni se ne koriste
  u ovoj lekciji pa ih testovi ne provjeravaju.
- **Nije podržano.** Java SDK 2.2.0 ne podržava proširenje Tasks
  ([poslužitelja](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klijenta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Ovaj primjer ne tvrdi da podržava proširenja.
- **Stabilnost API-ja.** Moderni API može se mijenjati u manjim izdanjima do verzije 3.0.
- **Privremeni direktoriji.** Tomcat stvara prazne privremene direktorije u
  `%TEMP%\mcp-for-beginners-17-java`. Možete ih izbrisati nakon pokretanja.

## Razlike pri migraciji

Ovo su promjene u odnosu na Java poslužitelj napisan za reviziju 2025-11-25.
Izvori:
[napomene o izdanju Java SDK-a 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP poslužitelj (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP klijent (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
i [zapisnik promjena specifikacije](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Promjene API-ja unutar linije 2.x potražite u dokumentu
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Odabir API-ja.** Poslužitelj iz razdoblja revizije 2025-11-25 koristi naslijeđeni
  `io.modelcontextprotocol.server.McpServer`Ovaj poslužitelj koristi
  `io.modelcontextprotocol.modern.server.McpServer`Protokol odabirete tako da
  odaberete paket; ništa se ne prebacuje automatski.
- **Rukovanje uspostavom veze.** Razmjena `initialize` i `notifications/initialized` je uklonjena. Moderni poslužitelj odbija
  s pogreškom nepodržane verzije. `initialize` pogrešku. Klijenti pozivaju
  , ili izravno šalju zahtjev. `server/discover`ili izravno šalju zahtjev.
- **Mogućnosti i verzija.** Dogovarale su se jednom po vezi. Sada
  ih svaki zahtjev sadrži u `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`i
  `clientInfo`).
- **Sesije.** Nema `Mcp-Session-Id` zaglavlja ni stanja po sesiji.
  Poslužitelj ne šalje zaglavlje sesije. Stanje je pohranjeno u ručkama koje izdaje poslužitelj
  i koje su vezane uz pozivatelja.
- **HTTP zaglavlja.** Klijenti šalju `Mcp-Method` i `Mcp-Name`, a poslužitelj ih
  provjerava u odnosu na tijelo.
- **Katalozi.** Specifikacije registrirane na poslužitelju zamijenjene su
  repozitorijima koje implementirate, kao što je `McpSyncToolRepository`, uz savjete za
  predmemoriranje.
- **Zahtjevi od poslužitelja prema klijentu.** Uzororkovanje, eliciranje, korijeni i ping
  zamijenjeni su `input_required` rezultatima. Korijeni, uzorkovanje i bilježenje zapisnika
  zastarjeli su.

Zastarjela bezstanjna opcija (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) nije protokol iz 2026-07-28. I dalje
podržava 2025-11-25 i ranije revizije. U napomenama o izdanju 2.2.0 piše da moderni
paket postoji „kako bi se razlikovao ovaj ‘moderni protokol bez stanja’ od
implementacije ‘naslijeđenog protokola bez stanja’”. Ako koristite Spring AI 2.1.0, izričito odaberite
`MODERN` način rada; zadana naslijeđena postavka ne čini poslužitelj sukladnim protokolu iz
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->