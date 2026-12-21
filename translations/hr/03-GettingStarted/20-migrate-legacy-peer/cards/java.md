# Java migracijska kartica

> Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite ovu karticu za prelazak Java MCP sugovornika s revizije 2025-11-25 na
2026-07-28. Obuhvaća samo paritet osnovnih značajki i ne sadrži vježbe s proširenjima.

## Odaberite biblioteku

- **Službeni SDK.** Upotrijebite MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API za 2026-07-28 nalazi se u `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) i `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). Naslijeđeni `io.modelcontextprotocol.server` i
  `io.modelcontextprotocol.client` paketi su nepromijenjeni i još uvijek podržavaju
  starije revizije. Protokol odabirete odabirom paketa. Pogledajte
  [napomene uz izdanje 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  i
  [vodič za moderni poslužitelj](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Izričito odaberite moderni protokol. Bez postavke
  poslužitelj ili veza ostaje na naslijeđenom protokolu:
  - Poslužitelj: `spring.ai.mcp.server.protocol=MODERN`. Pogledajte
    [MCP 2026-07-28 („Moderni”) poslužitelji](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klijent: postavite `protocol: MODERN` za svaki
    `spring.ai.mcp.client.streamable-http.connections.<name>` entry. Pogledajte
    [MCP 2026-07-28 („Moderne”) veze](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nije službeni MCP SDK. Na
  [popisu SDK-ova](https://modelcontextprotocol.io/docs/sdk) naveden je
  `modelcontextprotocol/java-sdk` za Javu. Primjer za LangChain4j ne pokazuje usklađenost s
  2026-07-28.

## Naslijeđeni protokol bez stanja nije srpanjski protokol bez stanja

Naslijeđeni poslužitelj SDK-a bez stanja (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) govori protokolima 2025-11-25 i starijima
revizijama. Ako ga pokrenete bez sesija, ne postaje poslužitelj za 2026-07-28.
U napomenama uz izdanje 2.2.0 navodi se da je novi protokol smješten u zaseban paket „kako bi se
razlikovao ovaj protokol ‘moderni, bez stanja’ od implementacije ‘naslijeđeni, bez stanja’
.”

## Što se mijenja

- Nema `initialize` rukovanja uspostavom veze. Moderni poslužitelj odbacuje `initialize`
  uz pogrešku nepodržane verzije. Klijenti šalju `server/discover`, ili izravno šalju
  zahtjev.
- Svaki zahtjev sadrži verziju protokola, mogućnosti klijenta i podatke o klijentu
  u `_meta`. Ako omotnica nedostaje, vraća se Invalid Params (`-32602`), a
  nepodržana verzija vraća `-32022`.
- Nema `Mcp-Session-Id` zaglavlja. Stanje se pohranjuje u ručkama koje izdaje poslužitelj
  i koje su vezane uz pozivatelja.
- HTTP klijenti šalju `Mcp-Method` i `Mcp-Name`, a poslužitelj ih provjerava
  u odnosu na tijelo (`-32020` u slučaju nepodudaranja).
- Zahtjevi koje pokreće poslužitelj zamjenjuju se zahtjevima s više uzastopnih razmjena:
  poslužitelj vraća rezultat s `resultType: "input_required"`. Korijeni,
  uzorkovanje i zapisivanje u dnevnik su
  [zastarjeli](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Pogledajte
  [dnevnik promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Razina i proširenja

Java je na razini 2 na [popisu SDK-ova](https://modelcontextprotocol.io/docs/sdk).
Stranica [s razinama SDK-ova](https://modelcontextprotocol.io/community/sdk-tiers) navodi da
SDK-ovi razine 2 „aktivno se održavaju i rade na punoj podršci specifikacije”.
Razina nikad ne jamči podršku za proširenja: na istoj stranici piše da
proširenja protokola kao što su Tasks „nisu obvezna ni za jednu razinu”. Java SDK
2.2.0 navodi Tasks pod stavkom „Još nije podržano” za
[poslužitelj](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
i navodi „Proširenja, uključujući Tasks” za
[klijent](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Nemojte na temelju ove kartice tvrditi da Java podržava proširenja.

## Pokrenite provjeru pariteta

Java inačica lekcije o
[jezgri protokola bez stanja](../../17-stateless-core/solution/java/README.md) pokreće
iste jezično neovisne testove kao rješenja za Python, TypeScript i C# .
Upotrijebite Temurin JDK 25.0.5.1+2, Maven 3.9.x i Python 3.13.17. Iz
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Očekivani rezultat:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokola:** `Ran 5 tests` i `OK`.
- **test prijepisa:** `Ran 1 test` i `OK`. Test ponovno izvodi svih devet koraka
  zajedničkog prijepisa komunikacije.

Ove provjere obuhvaćaju otkrivanje, omotnicu po zahtjevu i pogreške verzije,
savjete za predmemoriju s fiksnim redoslijedom alata te ručku vezanu uz pozivatelja na
dvjema replikama. Ne obuhvaćaju zahtjeve s više uzastopnih razmjena,
`subscriptions/listen`resurse ni bilo kakva proširenja.

## Pokrenite vježbu sa starim peerom

Vježba [sa starim peerom u Javi](../solution/java/README.md) povezuje moderne i naslijeđene klijente SDK-a 2.2.0
s istim zamrznutim Python peerovima kao rješenje za Python i provjerava komunikaciju. Upotrijebite isti JDK i Maven te Python 3.10 ili
noviji, kao
što je potrebno za `python`. Iz
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Očekivani rezultat `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testovi
zabilježili su sljedeće za SDK 2.2.0:

- **Nema automatskog povratka na staru verziju.** Moderni klijent nikad ne šalje
  `initialize`, a naslijeđeni klijent uvijek ga šalje. Odabrati paket znači
  odabrati razdoblje, pa se rješenje vraća na staru verziju samo ako to izričito odaberete.
- **Moderni klijent ne provjerava podršku samostalno.** Najprije pozovite `discover()` .
  Bez toga `tools/call` s peerom 2025-11-25 uspijeva bez pogreške,
  jer klijent smatra da je odsutni `resultType` potpun. To otkriva samo zaštita
  traga.
- **Moderni klijent ne provjerava valjanost `structuredContent`** u odnosu na
  `outputSchema`. Rješenje provjerava valjanost pomoću SDK-ova
  `JsonSchemaValidator`. Naslijeđeni klijent provjerava valjanost samo ako pozovete
  `enableCallToolSchemaCaching(true)`.
- **Odgovori HTTP 401 i 403 stižu kao `McpHttpStatusException`** sa statusom,
  zaglavljima i tijelom, pa se izazov `WWW-Authenticate` zadržava. Rješenje
  nikad ne šalje `initialize` nakon tih odgovora.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->