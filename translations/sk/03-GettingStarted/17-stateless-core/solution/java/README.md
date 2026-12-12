# Bezstavové jadro v Jave

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa zisťovanie, metadáta pre každú požiadavku, explicitné identifikátory a autorizáciu medzi replikami
pomocou oficiálneho Java SDK MCP. Prečítajte si
[lekciu a upozornenie týkajúce sa identity používanej iba lokálne](../../README.md) pred spustením HTTP
režimu.

Tento port používa iba moderné API SDK, `io.modelcontextprotocol.modern`. Nepoužíva
zastarané `io.modelcontextprotocol.server` ani
`io.modelcontextprotocol.client` balíky, ani Spring. Správa sa rovnako ako riešenia v jazykoch Python,
TypeScript a C# a prechádza rovnakými jazykovo nezávislými testami.

## Požiadavky a nastavenie

Použite Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x a Python 3.13.17 pre
štandardné testovacie spúšťače zo štandardnej knižnice. V tomto adresári:

```powershell
mvn -B -ntp clean verify
```

Toto sa skompiluje pomocou `--release 25`, spustí tri testy JUnit a vytvorí dva
spustiteľné súbory JAR: `target\server.jar` a `target\client.jar`. Kompilácia považuje
upozornenia za chyby.

Použité verzie sú:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` a mapper JSON Jackson 3
  pre mapovanie).
- `tomcat-embed-core` 11.0.29, kontajner servletov, v ktorom beží SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ktorý zapisuje do stderr, aby výstup STDIO zostal čistý.
- JUnit 6.1.3.

Samotné SDK prináša závislosť na `reactor-core` 3.9.0-RC1, čo je verzia, ktorú
`mcp-core` deklaruje 2.2.0. Táto ukážka ju neprepisuje.

Zdrojové súbory sa nachádzajú v `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` obsahuje dva nástroje a zdieľané úložisko košíkov:
  identifikátory vydané serverom a naviazané na volajúceho, platnosť 300 sekúnd a
  limit 100 košíkov.
- `StatelessServer.java` spúšťa jedno SDK `McpServer` cez STDIO alebo pomocou `--http`
  spúšťa dve repliky Tomcatu za bránou.
- `LocalBoundary.java` je filter servletu s kontrolami Origin, Host a
  výukového tokenu. Volajúceho odovzdáva SDK prostredníctvom kontextu
  transportu.
- `Gateway.java` je HTTP brána s algoritmom round-robin, ktorá pridáva `X-Replica` hlavičku
  ku každej odpovedi.
- `StatelessClient.java` je klient SDK: zisťovanie, test nepodporovanej verzie,
  náznaky vyrovnávacej pamäte a identifikátor, ktorý možno použiť aj na inej replike.

## Spustenie

```powershell
java -jar target\client.jar
```

Klient spustí `target\server.jar` cez STDIO a vypíše:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klient nastaví verziu revízie a vykoná skutočné zisťovanie bez záložného
riešenia pre zastarané API.

Pre HTTP nechajte tento server spustený:

```powershell
java -jar target\server.jar --http
```

Vypíše `{"url":"http://127.0.0.1:8017/mcp"}`. Pomocou `--port 0` vyberte
voľný port. V ďalšom termináli:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Očakávajte `Created on A; continued on B` (alebo `B` a potom `A`) a
`Documents: guide`. Server zastavte kombináciou Ctrl+C.

## Overenie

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

Očakávajte:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokolu:** päť úspešne vykonaných testov.
- **Test prepisu:** jeden úspešný test, ktorý prehrá všetkých deväť krokov
  zdieľaného prenosového prepisu.
- **Inšpektor:** dva nástroje uvedené v tomto poradí: `create_basket` potom
  `add_document`.

Testy spúšťajú a zastavujú vlastné servery. Pôvod API a limity dôkazov
sú uvedené v [lekcii](../../README.md#inspector-and-source-provenance).

## Čo Java SDK v tomto prípade robí a čo nie

SDK zabezpečuje jadro protokolu. Táto ukážka sa spolieha naň pri:

- `server/discover` a obálke pre každú požiadavku `_meta` . Požiadavka bez
  `_meta` vráti chybu Invalid Params (`-32602`). Nepodporovaná verzia vráti
  `-32022`, pričom podporované verzie sú uvedené v `data.supported`.
- Náznaky vyrovnávacej pamäte. `ToolsFeature.ofSync` predvolene používa `tools/list` hodnotu `ttlMs=0` a
  `cacheScope=private`. Úložisko vracia nástroje v pevnom poradí.
- Kontrola, či sa hlavičky `Mcp-Method` a `Mcp-Name` zhodujú s telom, pričom pri nezhode sa vráti
  `-32020` .
- Overovanie argumentov nástrojov a štruktúrovaných výsledkov podľa vstupných
  a výstupných schém jednotlivých nástrojov.
- Kontroly hlavičky Host prostredníctvom `DefaultServerTransportSecurityValidator`.
- Pri komunikácii cez HTTP sa nepoužíva hlavička relácie. Každá požiadavka sa spracúva samostatne, takže
  brána ju môže smerovať na ľubovoľnú repliku.

Niektoré veci dopĺňa samotná ukážka a niektoré časti nie sú implementované:

- **Overovanie Origin.** Lekcia povoľuje iba `http` Origin z
  `localhost` alebo `127.0.0.1`; prázdne adresy Origin a adresy mimo loopbacku dostanú odpoveď 403.
- **Identita volajúceho.** Mapovanie tokenu bearer na volajúceho je ukážkový kód a
  akceptuje iba dva zdokumentované lokálne výukové tokeny. SDK poskytuje
  `contextExtractor` háčik, ktorý odovzdáva volajúceho nástrojom. Pri použití STDIO nie sú k dispozícii
  žiadne hlavičky, takže volajúci je `local-process`.
- **Test nepodporovanej verzie.** Klient SDK vždy odosiela vlastnú verziu protokolu
  . Klient ručne zostaví obálku `1900-01-01` požiadavky a
  odošle ju prostredníctvom metódy `exchange` transportu SDK.
- **Repliky a brána.** Obe repliky bežia v jednej JVM a zdieľajú úložisko košíkov
  a kľúč, ktorým sa podpisuje stav požiadavky pri viacerých kolách komunikácie. Skupina
  samostatných procesov by potrebovala databázu a nakonfigurovaný zdieľaný kľúč. Táto
  brána je ukážkový kód, nie súčasť SDK.
- **Nevyskúšané.** Požiadavky s viacerými kolami komunikácie (`input_required`),
  `subscriptions/listen`, ako aj zdroje, SDK podporuje, ale v tejto lekcii sa nepoužívajú
  a testy ich preto nekontrolujú.
- **Nepodporované.** Rozšírenie Tasks Java SDK 2.2.0 nepodporuje
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Táto ukážka netvrdí, že podporuje toto rozšírenie.
- **Stabilita API.** Moderné API sa môže v minoritných vydaniach meniť až do verzie 3.0.
- **Dočasné adresáre.** Tomcat vytvára prázdne dočasné adresáre v
  `%TEMP%\mcp-for-beginners-17-java`. Po spustení ich môžete odstrániť.

## Rozdiely pri migrácii

Toto sú zmeny oproti serveru v Jave napísanému pre revíziu 2025-11-25.
Zdroje:
[poznámky k vydaniu Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
a [záznam zmien špecifikácie](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Zmeny API v rámci radu 2.x nájdete v súbore
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Výber API.** Server z obdobia revízie 2025-11-25 používa zastaraný
  `io.modelcontextprotocol.server.McpServer`. Tento server používa
  `io.modelcontextprotocol.modern.server.McpServer`. Protokol si zvolíte
  výberom balíka; nič sa neprepína automaticky.
- **Nadviazanie spojenia.** Výmena `initialize` a `notifications/initialized` je zrušená. Moderný server odmieta
  s chybou nepodporovanej verzie. `initialize` Klienti dostanú chybu
  alebo odošlú požiadavku priamo. `server/discover`.
- **Možnosti a verzia.** Tieto údaje sa dojednávali raz na každé pripojenie. Teraz
  ich obsahuje každá požiadavka v `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, a
  `clientInfo`).
- **Relácie.** Neexistuje `Mcp-Session-Id` hlavička ani stav viazaný na reláciu.
  Server neodosiela hlavičku relácie. Stav sa uchováva v identifikátoroch vydaných serverom
  a naviazaných na volajúceho.
- **Hlavičky HTTP.** Klienti odosielajú `Mcp-Method` a `Mcp-Name`, pričom server
  ich kontroluje voči telu.
- **Katalógy.** Špecifikácie zaregistrované na serveri nahrádzajú
  úložiská, ktoré implementujete, napríklad `McpSyncToolRepository`, s náznakmi
  vyrovnávacej pamäte.
- **Požiadavky zo servera na klienta.** Vzorkovanie, vyžiadanie údajov, korene a ping nahrádzajú
  výsledky `input_required` . Korene, vzorkovanie a zaznamenávanie udalostí sú zastarané.
  Zastaraná bezstavová možnosť

s (`McpStatelessSyncServer` nepredstavuje protokol 2026-07-28. Stále
`HttpServletStatelessServerTransport`) používa revíziu 2025-11-25 a staršie revízie.
Poznámky k vydaniu 2.2.0 uvádzajú, že moderný balík
existuje „na odlíšenie tohto ‚moderného, bezstavového‘ protokolu od
‚zastavanej, bezstavovej‘ implementácie“. Ak používate Spring AI 2.1.0, vyberte
`MODERN` režim explicitne; predvolené zastarané nastavenie neznamená, že server vyhovuje špecifikácii
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->