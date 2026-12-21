# Bezstavové jadro v Jave

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte sa vyhľadávanie, metadáta pre každú požiadavku, explicitné handly a autorizáciu naprieč replikami
pomocou oficiálneho Java SDK pre MCP. Prečítajte si
[lekciu a upozornenie o identite používanej iba v lokálnom prostredí](../../README.md) pred spustením režimu HTTP
režimu.

Tento port používa iba moderné API SDK, `io.modelcontextprotocol.modern`. Nepoužíva
zastarané `io.modelcontextprotocol.server` a
`io.modelcontextprotocol.client` balíky ani Spring. Správa sa ako riešenia v jazykoch Python,
TypeScript a C# a prechádza rovnakými jazykovo neutrálnymi testami.

## Predpoklady a nastavenie

Použite Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x a Python 3.13.17 pre
štandardné testovacie nástroje zo štandardnej knižnice. V tomto adresári:

```powershell
mvn -B -ntp clean verify
```

Toto sa skompiluje pomocou `--release 25`, spustí tri testy JUnit a vytvorí dva
spustiteľné súbory JAR: `target\server.jar` a `target\client.jar`. Pri kompilácii sa
upozornenia považujú za chyby.

Použité verzie sú:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus mapovač JSON Jackson 3
  mapovač).
- `tomcat-embed-core` 11.0.29, kontajner servletov, v ktorom beží SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ktorý zapisuje do stderr, aby STDIO zostalo čisté.
- JUnit 6.1.3.

Samotné SDK prináša `reactor-core` 3.9.0-RC1, čo je verzia
`mcp-core` deklarovaná vo verzii 2.2.0. Táto ukážka ju neprepisuje.

Zdrojové súbory sa nachádzajú v `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` obsahuje dva nástroje a zdieľané úložisko košíkov:
  handly vydané serverom a viazané na volajúceho, s platnosťou 300 sekúnd a
  limitom 100 košíkov.
- `StatelessServer.java` spúšťa jedno SDK `McpServer` cez STDIO alebo pomocou `--http`
  spúšťa dve repliky Tomcatu za bránou.
- `LocalBoundary.java` je filter servletu s kontrolami Origin, Host a
  kontrolou výučbového tokenu. Volajúceho odovzdáva SDK prostredníctvom kontextu
  transportu.
- `Gateway.java` je HTTP brána s cyklickým rozdeľovaním požiadaviek, ktorá pridáva `X-Replica` hlavičku
  ku každej odpovedi.
- `StatelessClient.java` je klient SDK: vyhľadávanie, sonda nepodporovanej verzie, nápovedy vyrovnávacej pamäte a handle, ktorý pokračuje na inej replike.
  je klient SDK: vyhľadávanie, sonda nepodporovanej verzie, nápovedy vyrovnávacej pamäte a handle, ktorý pokračuje na inej replike.

## Spustenie

```powershell
java -jar target\client.jar
```

Klient spúšťa `target\server.jar` cez STDIO a vypíše:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klient pripne revíziu a vykoná skutočné vyhľadávanie bez záložného
postupu pre staršie verzie.

Pri použití HTTP nechajte tento server spustený:

```powershell
java -jar target\server.jar --http
```

Vypíše `{"url":"http://127.0.0.1:8017/mcp"}`. Použite `--port 0` na výber
voľného portu. V ďalšom termináli:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Očakávajte `Created on A; continued on B` (alebo `B` a potom `A`) a
`Documents: guide`. Server zastavte stlačením Ctrl+C.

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
- **Test protokolu:** päť úspešných testov.
- **Test prepisu:** jeden úspešný test, ktorý prehrá všetkých deväť krokov
  zdieľaného prepisu komunikácie.
- **Inspector:** dva uvedené nástroje v tomto poradí: `create_basket` potom
  `add_document`.

Testy spúšťajú a zastavujú vlastné servery. Pôvod API a obmedzenia dôkazov
sú uvedené v [lekcii](../../README.md#inspector-and-source-provenance).

## Čo Java SDK v tomto prípade robí a nerobí

SDK obsluhuje jadro protokolu. Táto ukážka sa spolieha na SDK pri:

- `server/discover` a obálke `_meta` pre každú požiadavku. Požiadavka bez
  `_meta` vedie k chybe Invalid Params (`-32602`). Nepodporovaná verzia vyvolá chybu
  `-32022`, pričom podporované verzie sú uvedené v `data.supported`.
- Nápovedy vyrovnávacej pamäte. `ToolsFeature.ofSync` Predvolené hodnoty `tools/list` sú `ttlMs=0` a
  `cacheScope=private`. Úložisko vracia nástroje v pevnom poradí.
- Kontrola, či sa hlavičky `Mcp-Method` a `Mcp-Name` zhodujú s telom, pričom pri
  `-32020` nezhode sa vracia chyba.
- Overovanie argumentov nástrojov a štruktúrovaných výsledkov podľa vstupných
  a výstupných schém jednotlivých nástrojov.
- Kontroly hlavičky Host prostredníctvom `DefaultServerTransportSecurityValidator`.
- Pri HTTP sa nepoužíva hlavička relácie. Každá požiadavka sa spracúva samostatne, takže
  brána ju môže odoslať ktorejkoľvek replike.

Ukážka niektoré veci dopĺňa sama a niektoré časti nie sú implementované:

- **Overovanie Origin.** Lekcia povoľuje iba `http` originy pre
  `localhost` alebo `127.0.0.1`; prázdne originy a originy mimo loopback dostanú odpoveď 403.
- **Identita volajúceho.** Mapovanie bearer tokenu na volajúceho je ukážkový kód a
  akceptuje iba dva zdokumentované lokálne výučbové tokeny. SDK poskytuje
  `contextExtractor` háčik, ktorý odovzdáva volajúceho nástrojom. Pri STDIO nie sú k dispozícii
  hlavičky, takže volajúci je `local-process`.
- **Sonda nepodporovanej verzie.** Klient SDK vždy odosiela vlastnú verziu protokolu
  Klient ručne zostaví obálku `1900-01-01` požiadavky a
  odošle ju pomocou metódy `exchange` transportu SDK.
- **Repliky a brána.** Obe repliky bežia v jednej JVM a zdieľajú úložisko košíkov
  a kľúč, ktorým sa zapečatí stav požiadavky pri viacerých spiatočných cestách. Farma
  samostatných procesov by potrebovala databázu a nakonfigurovaný zdieľaný kľúč. Brána
  je ukážkový kód, nie súčasť SDK.
- **Netestované.** Požiadavky s viacerými spiatočnými cestami (`input_required`),
  `subscriptions/listen`, ako aj zdroje SDK podporuje, ale v tejto lekcii sa nepoužívajú
  v tejto lekcii, takže ich testy nekontrolujú.
- **Nepodporované.** Rozšírenie Tasks nie je podporované v Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Táto ukážka netvrdí, že podporuje rozšírenie.
- **Stabilita API.** Moderné API sa môže meniť v rámci minor verzií až do verzie 3.0.
- **Dočasné adresáre.** Tomcat vytvára prázdne dočasné adresáre v
  `%TEMP%\mcp-for-beginners-17-java`. Po spustení ich môžete odstrániť.

## Rozdiely pri migrácii

Toto sú zmeny oproti serveru v Jave napísanému pre revíziu 2025-11-25.
Zdroje:
[poznámky k vydaniu Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[Server MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[Klient MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
a [zoznam zmien špecifikácie](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Zmeny API v rámci radu 2.x nájdete v súbore
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Výber API.** Server z obdobia revízie 2025-11-25 používa zastarané API
  `io.modelcontextprotocol.server.McpServer`. Tento server používa
  `io.modelcontextprotocol.modern.server.McpServer`. Protokol vyberáte
  výberom balíka; nič sa neprepína automaticky.
- **Nadviazanie spojenia.** Výmena `initialize` a `notifications/initialized` sa už nepoužíva. Moderný server odmieta
  s chybou nepodporovanej verzie. Klienti volajú `initialize` , alebo odosielajú požiadavku priamo.
  Verzia a možnosti `server/discover`Verzia a možnosti
- **Možnosti a verzia.** Kedysi sa dohadovali raz na jedno pripojenie. Teraz
  ich obsahuje každá požiadavka v `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, a
  `clientInfo`).
- **Relácie.** Neexistuje `Mcp-Session-Id` hlavička ani stav pre jednotlivé relácie.
  Server neodosiela hlavičku relácie. Stav sa uchováva v handloch vydaných serverom
  a viazaných na volajúceho.
- **Hlavičky HTTP.** Klienti odosielajú `Mcp-Method` a `Mcp-Name`, pričom server
  ich kontroluje oproti telu.
- **Katalógy.** Špecifikácie zaregistrované na serveri nahrádzajú
  repozitáre, ktoré implementujete, napríklad `McpSyncToolRepository`, s nápovedami
  vyrovnávacej pamäte.
- **Požiadavky zo servera na klienta.** Vzorkovanie, elicitation, roots a ping sú
  nahradené `input_required` výsledkami. Roots, vzorkovanie a zaznamenávanie sú
  zastarané.

Zastaraná bezstavová možnosť (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) nie je protokolom 2026-07-28. Stále
komunikuje pomocou revízie 2025-11-25 a starších verzií. Poznámky k vydaniu 2.2.0 uvádzajú, že moderný
balík existuje „na rozlíšenie tohto ‚moderného, bezstavového‘ protokolu od
implementácie ‚zastaraného, bezstavového‘ protokolu“. Ak používate Spring AI 2.1.0, vyberte režim
`MODERN` výslovne; predvolené nastavenie pre staršiu verziu neznamená, že server vyhovuje
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->