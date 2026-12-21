# Migračná karta pre Java

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Túto kartu použite na prechod Java peeru MCP z revízie 2025-11-25 na
2026-07-28. Pokrýva iba paritu základných funkcií a neobsahuje cvičenia s rozšíreniami.

## Vyberte si knižnicu

- **Oficiálna SDK.** Použite MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  Rozhranie API 2026-07-28 sa nachádza v `io.modelcontextprotocol.modern.server` (vstupnom
  bode `McpServer`) a `io.modelcontextprotocol.modern.client` (vstupný bod
  `McpClient`). Staršie `io.modelcontextprotocol.server` a
  `io.modelcontextprotocol.client` balíky sa nezmenili a naďalej podporujú
  staršie revízie. Protokol si vyberáte výberom balíka. Pozrite si
  [poznámky k vydaniu 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  a
  [modernú príručku k serveru](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Explicitne vyberte moderný protokol. Bez nastavenia
  server alebo pripojenie zostane používať starší protokol:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Pozrite si
    [MCP 2026-07-28 („Modern“) Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: nastavte `protocol: MODERN` pre každú
    `spring.ai.mcp.client.streamable-http.connections.<name>` vstupnú položku. Pozrite si
    [MCP 2026-07-28 („Modern“) Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nie je oficiálna MCP SDK. Zoznam
  [SDK](https://modelcontextprotocol.io/docs/sdk) uvádza
  `modelcontextprotocol/java-sdk` pre Java. Ukážka LangChain4j nepreukazuje
  zhodu so špecifikáciou 2026-07-28.

## Bezstavový starší protokol nie je júlový bezstavový protokol

Bezstavový server staršej verzie SDK (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) podporuje revíziu 2025-11-25 a staršie
revízie. To, že ho spustíte bez relácií, z neho nerobí server 2026-07-28.
V poznámkach k vydaniu 2.2.0 sa uvádza, že nový protokol dostal vlastný balík „aby sa
odlíšil tento „moderný, bezstavový“ protokol od „staršej, bezstavovej“
implementácie“.

## Čo sa mení

- Nie je k dispozícii `initialize` podanie rúk. Moderný server odmietne `initialize`
  s chybou nepodporovanej verzie. Klienti volajú `server/discover`, prípadne odošlú
  požiadavku priamo.
- Každá požiadavka obsahuje verziu protokolu, schopnosti klienta a informácie
  o klientovi v `_meta`. Ak obálka chýba, vráti sa chyba Invalid Params (`-32602`), a pri
  nepodporovanej verzii sa vráti `-32022`.
- Nie je k dispozícii `Mcp-Session-Id` hlavička. Stav sa uchováva v identifikátoroch vydaných serverom,
  ktoré sú viazané na volajúceho.
- Klienti HTTP odosielajú `Mcp-Method` a `Mcp-Name`, pričom server ich kontroluje
  voči telu požiadavky (`-32020` a pri nezhode).
- Požiadavky iniciované serverom nahrádzajú požiadavky s viacerými kolami:
  server vráti výsledok s `resultType: "input_required"`. Roots,
  vzorkovanie a zaznamenávanie udalostí sú
  [zastarané](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Pozrite si
  [protokol zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Úrovne a rozšírenia

Java je na úrovni 2 v [zozname SDK](https://modelcontextprotocol.io/docs/sdk).
Na [stránke úrovní SDK](https://modelcontextprotocol.io/community/sdk-tiers) sa uvádza, že
SDK úrovne 2 „sú aktívne udržiavané a smerujú k plnej podpore špecifikácie“.
Úroveň nikdy nezaručuje podporu rozšírení: na tej istej stránke sa uvádza, že
rozšírenia protokolu, ako napríklad Tasks, „nie sú povinné na žiadnej úrovni“. Java SDK
2.2.0 uvádza Tasks v časti „Zatiaľ nepodporované“ pre
[server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
a v časti „Rozšírenia vrátane Tasks“ pre
[klienta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Na základe tejto karty netvrďte, že Java podporuje rozšírenia.

## Spustite kontrolu parity

Port lekcie o bezstavovom jadre pre Java
[lekcie o bezstavovom jadre](../../17-stateless-core/solution/java/README.md) spúšťa
rovnaké jazykovo nezávislé testy ako riešenia v jazykoch Python, TypeScript a C.# riešenia.
Použite Temurin JDK 25.0.5.1+2, Maven 3.9.x a Python 3.13.17. V adresári
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Očakávané výsledky:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokolu:** `Ran 5 tests` a `OK`.
- **Test prepisu:** `Ran 1 test` a `OK`. Test prehrá všetkých deväť krokov
  spoločného prenosového prepisu.

Tieto kontroly pokrývajú zisťovanie, obálku pre každú požiadavku a chyby verzie,
náznaky vyrovnávacej pamäte s pevným poradím nástrojov a identifikátor viazaný na volajúceho naprieč
dvoma replikami. Nepokrývajú požiadavky s viacerými kolami,
`subscriptions/listen`, zdroje ani žiadne rozšírenie.

## Spustite cvičenie so starým peerom

Cvičenie [so starým peerom pre Java](../solution/java/README.md) pripája moderných a starších klientov SDK 2.2.0 k tým istým zmrazeným peerom v jazyku Python ako riešenie v jazyku Python
a kontroluje prenos. Použite rovnaké JDK a Maven a Python 3.10 alebo
novší ako
použite `python`. V adresári
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Očakávané výsledky `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testy
zistili o SDK 2.2.0 toto:

- **Neexistuje automatický návrat k staršej verzii.** Moderný klient nikdy neodosiela
  `initialize`, zatiaľ čo starší klient vždy. Výber balíka znamená
  výber obdobia, takže riešenie prejde na staršiu verziu iba vtedy, ak to výslovne zvolíte.
- **Moderný klient sám od seba neskúša dostupnosť protokolu.** Najprv zavolajte `discover()` .
  Bez toho `tools/call` požiadavka voči peeru 2025-11-25 uspeje bez chyby,
  pretože klient považuje chýbajúce `resultType` za úplné. Zachytí to iba
  kontrola trasovania.
- **Moderný klient neoveruje `structuredContent`** voči
  `outputSchema`. Riešenie overuje pomocou
  `JsonSchemaValidator`. Starší klient overuje iba vtedy, keď zavoláte
  `enableCallToolSchemaCaching(true)`.
- **Odpovede HTTP 401 a 403 prichádzajú ako `McpHttpStatusException`** so stavovým kódom,
  hlavičkami a telom, takže výzva zostane zachovaná. Riešenie `WWW-Authenticate` ju zachová.
  Riešenie po nich nikdy neodosiela `initialize` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->