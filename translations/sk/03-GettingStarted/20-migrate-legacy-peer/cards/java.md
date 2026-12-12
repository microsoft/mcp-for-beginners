# Migračná karta pre Javu

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite túto kartu na prechod Java MCP peeru z revízie 2025-11-25 na
2026-07-28. Pokrýva iba paritu základných funkcií a neobsahuje cvičenia s rozšíreniami.

## Vyberte knižnicu

- **Oficiálne SDK.** Použite MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API 2026-07-28 sa nachádza v `io.modelcontextprotocol.modern.server` (vstupnom
  bode `McpServer`) a `io.modelcontextprotocol.modern.client` (vstupnom bode
  `McpClient`). Staršie `io.modelcontextprotocol.server` a
  `io.modelcontextprotocol.client` balíky
  podporujú staršie revízie. Protokol vyberiete výberom balíka. Pozrite si
  [poznámky k vydaniu 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  a
  [príručku pre moderný server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Vyberte moderný protokol explicitne. Bez
  tohto nastavenia zostane server alebo pripojenie na staršom protokole:
  - Server: `spring.ai.mcp.server.protocol=MODERN`Pozrite si
    [MCP 2026-07-28 („Moderný“) servery](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: nastavte `protocol: MODERN` pri každom
    `spring.ai.mcp.client.streamable-http.connections.<name>` vstupe. Pozrite si
    [MCP 2026-07-28 („Moderné“) pripojenia](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** nie je oficiálne MCP SDK. Zoznam
  [SDK](https://modelcontextprotocol.io/docs/sdk) uvádza
  `modelcontextprotocol/java-sdk` pre Javu. Ukážka LangChain4j nedokazuje
  súlad s MCP 2026-07-28.

## Starý bezstavový režim nie je júlový bezstavový režim

Starý bezstavový server SDK (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) podporuje verziu 2025-11-25 a staršie
revízie. Spustením bez relácií sa z neho nestane server verzie 2026-07-28.
Poznámky k vydaniu 2.2.0 uvádzajú, že nový protokol je v samostatnom balíku „na
odlíšenie tohto „moderného, bezstavového“ protokolu od „staršej, bezstavovej“
implementácie“.

## Čo sa mení

- Neexistuje `initialize` handshake. Moderný server odmieta `initialize`
  s chybou nepodporovanej verzie. Klienti volajú `server/discover`, alebo odošlú
  požiadavku priamo.
- Každá požiadavka obsahuje verziu protokolu, schopnosti klienta a informácie o klientovi
  v `_meta`. Ak obálka chýba, vráti sa chyba Invalid Params (`-32602`), a pri
  nepodporovanej verzii sa vráti chyba `-32022`.
- Neexistuje `Mcp-Session-Id` hlavička. Stav sa uchováva v identifikátoroch vydaných serverom,
  ktoré sú naviazané na volajúceho.
- Klienti HTTP odosielajú `Mcp-Method` a `Mcp-Name`a server ich kontroluje
  voči telu požiadavky (`-32020` pri nesúlade).
- Požiadavky iniciované serverom sa nahrádzajú požiadavkami s viacerými výmenami: server
  vráti výsledok s `resultType: "input_required"`. Zdroje
  vzorkovanie a protokolovanie sú
  [zastarané](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Pozrite si
  [zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Úroveň a rozšírenia

Java je na úrovni 2 v [zozname SDK](https://modelcontextprotocol.io/docs/sdk).
Stránka [úrovní SDK](https://modelcontextprotocol.io/community/sdk-tiers) uvádza
SDK úrovne 2 „sú aktívne udržiavané a pracujú na plnej podpore špecifikácie“
Úroveň nikdy nezaručuje podporu rozšírení: tá istá stránka uvádza, že
rozšírenia protokolu, ako napríklad Tasks, „nie sú povinné pre žiadnu úroveň“. Java SDK
2.2.0 uvádza Tasks v časti „Zatiaľ nepodporované“ pre
[server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
a uvádza „Rozšírenia vrátane Tasks“ pre
[klienta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Na základe tejto karty netvrďte, že Java podporuje rozšírenia.

## Spustite kontrolu parity

Java port
[lekcie o bezstavovom jadre](../../17-stateless-core/solution/java/README.md) spúšťa
rovnaké jazykovo nezávislé testy ako riešenia v Pythone, TypeScripte a C# riešenia.
Použite Temurin JDK 25.0.5.1+2, Maven 3.9.x a Python 3.13.17. Spustite z
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Očakávané:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokolu:** `Ran 5 tests` a `OK`.
- **Test prepisu:** `Ran 1 test` a `OK`. Test prehrá všetkých deväť krokov
  spoločného prenosového prepisu.

Tieto kontroly pokrývajú zisťovanie, obálku každej požiadavky a chyby verzie,
rady pre vyrovnávaciu pamäť s pevným poradím nástrojov a identifikátor naviazaný na volajúceho naprieč
dvoma replikami. Nepokrývajú požiadavky s viacerými výmenami,
`subscriptions/listen`zdroje ani žiadne rozšírenie.

## Spustite cvičenie so starým peerom

Cvičenie so starým peerom pre [Javu](../solution/java/README.md) pripája moderných a starších klientov SDK 2.2.0 k tým istým nemenným Python peerom ako
riešenie v Pythone a kontroluje prenos. Použite rovnaké JDK a Maven a Python 3.10 alebo
novší, ako
uvedené `python`. Spustite z
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Očakávané `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testy
zistili o SDK 2.2.0 toto:

- **Neexistuje automatické prepnutie na záložnú možnosť.** Moderný klient nikdy neodosiela
  `initialize`a starší klient ho odosiela vždy. Výber balíka znamená
  výber éry, takže riešenie prepne na záložnú možnosť iba vtedy, keď to výslovne povolíte.
- **Moderný klient sám nič neskúša.** Najprv zavolajte `discover()` .
  Bez toho `tools/call` požiadavka voči peeru verzie 2025-11-25 uspeje bez chyby,
  pretože klient považuje chýbajúci `resultType` za úplný. Zachytí to iba
  kontrola trasovania.
- **Moderný klient nekontroluje `structuredContent`** voči
  `outputSchema`. Riešenie vykonáva kontrolu pomocou
  `JsonSchemaValidator`. Starší klient vykonáva kontrolu iba vtedy, keď zavoláte
  `enableCallToolSchemaCaching(true)`.
- **Odpovede HTTP 401 a 403 prichádzajú ako `McpHttpStatusException`** so stavom,
  hlavičkami a telom, takže výzva `WWW-Authenticate` zostane zachovaná. Riešenie
  po nich nikdy neodosiela `initialize` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->