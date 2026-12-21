# Java migracijska kartica

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To kartico uporabite za prenos Java MCP vmesnika z revizije 2025-11-25 na
2026-07-28. Zajema samo enakovrednost osnovnih funkcij in ne vključuje vaj za razširitve.

## Izberite knjižnico

- **Uradni SDK.** Uporabite MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API za 2026-07-28 je v `io.modelcontextprotocol.modern.server` (vstopni
  točki `McpServer`) in `io.modelcontextprotocol.modern.client` (vstopni točki
  `McpClient`). Stari `io.modelcontextprotocol.server` in
  `io.modelcontextprotocol.client` paketi so nespremenjeni in še vedno uporabljajo
  starejše revizije. Protokol izberete z izbiro paketa. Oglejte si
  [opombe ob izdaji 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  in
  [sodobni vodnik za strežnik](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Izrecno izberite sodobni protokol. Brez
  nastavitve strežnik ali povezava ostane pri starem protokolu:
  - Strežnik: `spring.ai.mcp.server.protocol=MODERN`. Oglejte si
    [MCP 2026-07-28 (»Sodobni«) strežniki](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Odjemalec: nastavite `protocol: MODERN` pri vsakem
    `spring.ai.mcp.client.streamable-http.connections.<name>` vstopu. Oglejte si
    [MCP 2026-07-28 (»Sodobne«) povezave](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ni uradni MCP SDK. Na
  [seznamu SDK-jev](https://modelcontextprotocol.io/docs/sdk) je naveden
  `modelcontextprotocol/java-sdk` za Javo. Primer LangChain4j ne dokazuje
  skladnosti z različico 2026-07-28.

## Stara brezstanjska različica ni julijska brezstanjska različica

Stari brezstanjski strežnik SDK-ja (`McpStatelessSyncServer` z
`HttpServletStatelessServerTransport`) uporablja različico 2025-11-25 in starejše
revizije. Če ga zaženete brez sej, to še ne pomeni, da gre za strežnik različice 2026-07-28.
Opombe ob izdaji 2.2.0 navajajo, da je novi protokol v ločenem paketu, »da bi
razlikovali ta »sodobni, brezstanjski« protokol od »stare, brezstanjske«
izvedbe«.

## Kaj se spreminja

- Ni `initialize` rokovanja. Sodobni strežnik zavrne `initialize`
  z napako nepodprte različice. Odjemalci kličejo `server/discover`, ali pa neposredno pošljejo
  zahtevo.
- Vsaka zahteva vsebuje različico protokola, zmožnosti odjemalca in podatke
  o odjemalcu v `_meta`Manjkajoči ovoj povzroči napako Invalid Params (`-32602`), medtem ko
  nepodprta različica povzroči `-32022`.
- Ni `Mcp-Session-Id` glave. Stanje je shranjeno v ročajih, ki jih izda strežnik,
  vezanih na klicatelja.
- Odjemalci HTTP pošljejo `Mcp-Method` in `Mcp-Name`strežnik pa ju preveri
  glede na telo (`-32020` ob neujemanja).
- Zahteve, ki jih sproži strežnik, nadomestijo večkrožne zahteve: strežnik vrne rezultat z
  . Korenine, `resultType: "input_required"`vzorčenje
  in beleženje so
  [opuščeni](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Oglejte si
  [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Stopnja in razširitve

Java je na 2. stopnji na [seznamu SDK-jev](https://modelcontextprotocol.io/docs/sdk).
Stran [o stopnjah SDK-jev](https://modelcontextprotocol.io/community/sdk-tiers) pravi, da
SDK-ji 2. stopnje »se aktivno vzdržujejo in si prizadevajo za popolno podporo specifikaciji«.
Stopnja nikoli ne zagotavlja podpore za razširitve: na isti strani piše, da
protokolarne razširitve, kot je Tasks, »niso zahtevane za nobeno stopnjo«. Java SDK
navaja Tasks pod »Še ni podprto« za
[strežnik](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
in navaja »Razširitve, vključno s Tasks« za
[odjemalca](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Na podlagi te kartice ne trdite, da Java podpira razširitve.

## Izvedite preverjanje enakovrednosti

Prenos lekcije o
[osnovni brezstanjski različici](../../17-stateless-core/solution/java/README.md) za Javo izvaja
enake jezikovno neodvisne teste kot rešitve v Pythonu, TypeScriptu in C.# rešitve.
Uporabite Temurin JDK 25.0.5.1+2, Maven 3.9.x in Python 3.13.17. V imeniku
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Pričakovani rezultati:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolarni test:** `Ran 5 tests` in `OK`.
- **test prepisa:** `Ran 1 test` in `OK`. Test predvaja vseh devet korakov
  skupnega prepisa komunikacije.

Ta preverjanja zajemajo odkrivanje, ovoj za posamezno zahtevo in napake različice,
namige predpomnilnika s fiksnim vrstnim redom orodij ter ročaj, vezan na klicatelja, prek
dveh replik. Ne zajemajo večkrožnih zahtev,
`subscriptions/listen`, virov ali katere koli razširitve.

## Zaženite vajo s starim odjemalcem

Vaja [s starim odjemalcem za Javo](../solution/java/README.md) poveže sodobne in stare odjemalce SDK-ja 2.2.0 z istimi zamrznjenimi vrstniki v Pythonu kot rešitev v Pythonu ter preveri komunikacijo. Uporabite isti JDK in Maven ter Python 3.10 ali
novejši. Uporabite
isti JDK in Maven ter Python 3.10 ali
novejši, kot je `python`. V imeniku
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Pričakujte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testi
so za SDK 2.2.0 pokazali naslednje:

- **Ni samodejnega preklopa na starejši protokol.** Sodobni odjemalec nikoli ne pošlje
  `initialize`, stari odjemalec pa ga vedno. Izbira paketa pomeni
  izbiro obdobja, zato rešitev uporabi starejši protokol samo, če to izrecno izberete.
- **Sodobni odjemalec sam ne preveri različice.** Najprej pokličite `discover()` najprej.
  Brez tega `tools/call` se zahteva vrstniku z različico 2025-11-25 uspešno izvede brez napake,
  ker odjemalec odsotnost `resultType` obravnava kot dokončano. To zazna samo sled
  .
- **Sodobni odjemalec ne preverja `structuredContent`** glede na
  `outputSchema`. Rešitev preverja s SDK-jevim
  `JsonSchemaValidator`. Stari odjemalec preverja samo, ko pokličete
  `enableCallToolSchemaCaching(true)`.
- **Odgovori HTTP 401 in 403 prispejo kot `McpHttpStatusException`** skupaj s statusom,
  glavami in telesom, zato `WWW-Authenticate` izziv ostane. Rešitev
  nikoli ne pošlje `initialize` za njimi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->