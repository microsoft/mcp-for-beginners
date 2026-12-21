# Bezstavové jádro v Javě

> Tato lekce odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se zjišťování, metadata pro jednotlivé požadavky, explicitní handly a autorizaci napříč replikami
pomocí oficiálního Java SDK MCP. Přečtěte si
[lekci a upozornění na identitu pouze pro místní použití](../../README.md) před spuštěním režimu HTTP
.

Tento port používá pouze moderní API SDK, `io.modelcontextprotocol.modern`. Nepoužívá
nepoužívá zastaralé `io.modelcontextprotocol.server` ani
`io.modelcontextprotocol.client` balíčky ani Spring. Chová se jako řešení v jazycích Python,
TypeScript a C# a prochází stejnými jazykově nezávislými testy.

## Předpoklady a nastavení

Použijte Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x a Python 3.13.17 pro
standardní testovací nástroje z knihovny Pythonu. V tomto adresáři:

```powershell
mvn -B -ntp clean verify
```

Tím se zkompiluje `--release 25`, spustí tři testy JUnit a sestaví dva
spustitelné soubory JAR: `target\server.jar` a `target\client.jar`. Kompilace považuje
varování za chyby.

Použité verze jsou:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` a navíc JSON
  mapovač Jackson 3).
- `tomcat-embed-core` 11.0.29, kontejner servletů, ve kterém běží SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, který zapisuje do stderr, aby STDIO zůstalo čisté.
- JUnit 6.1.3.

Samotné SDK přináší `reactor-core` 3.9.0-RC1, což je verze
`mcp-core` kterou deklaruje 2.2.0. Tento příklad ji nepřepisuje.

Zdrojové soubory jsou v `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` obsahuje dva nástroje a sdílené úložiště košíků:
  handly vydané serverem a svázané s volajícím, 300sekundovou platnost a
  limit 100 košíků.
- `StatelessServer.java` spouští jednu instanci SDK `McpServer` přes STDIO nebo s `--http`
  spouští dvě repliky Tomcat za bránou.
- `LocalBoundary.java` je servletový filtr s kontrolami Origin, Host a
  výukových tokenů. Předává volajícího SDK prostřednictvím transportního
  kontextu.
- `Gateway.java` je HTTP brána s rotací požadavků, která přidává `X-Replica` hlavičku
  ke každé odpovědi.
- `StatelessClient.java` je klient SDK: zjišťování, sonda nepodporované verze,
  nápovědy mezipaměti a handle, který pokračuje na jiné replice.

## Spuštění

```powershell
java -jar target\client.jar
```

Klient spustí `target\server.jar` přes STDIO a vypíše:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klient připne revizi a provede skutečné zjišťování bez záložního
postupu pro zastaralé API.

Pro HTTP nechte tento server spuštěný:

```powershell
java -jar target\server.jar --http
```

Vypíše `{"url":"http://127.0.0.1:8017/mcp"}`. Použijte `--port 0` k výběru
volného portu. V jiném terminálu:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Očekávejte `Created on A; continued on B` (nebo `B` poté `A`) a
`Documents: guide`. Server zastavte pomocí Ctrl+C.

## Ověření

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

Očekává se:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokolu:** pět úspěšných testů.
- **Test přepisu:** jeden úspěšný test, který přehrává všech devět kroků
  sdíleného přepisu komunikace.
- **Inspektor:** dva vypsané nástroje v tomto pořadí: `create_basket` poté
  `add_document`.

Testy spouštějí a zastavují vlastní servery. Původ API a omezení
důkazů jsou uvedeny v [lekci](../../README.md#inspector-and-source-provenance).

## Co Java SDK v tomto případě dělá a nedělá

SDK zajišťuje jádro protokolu. Tento příklad se na něj spoléhá v těchto oblastech:

- `server/discover` a obálku pro jednotlivé požadavky `_meta` Obálku. Požadavek bez
  `_meta` vede k chybě Invalid Params (`-32602`). Nepodporovaná verze vede k chybě
  `-32022`, přičemž podporované verze jsou uvedeny v `data.supported`.
- Nápovědy mezipaměti. `ToolsFeature.ofSync` má ve výchozím nastavení hodnotu `tools/list` na `ttlMs=0` a
  `cacheScope=private`. Repozitář vrací nástroje v pevném pořadí.
- Kontrolu, zda `Mcp-Method` a `Mcp-Name` hlavičky odpovídají tělu, s chybou
  `-32020` při neshodě.
- Ověřování argumentů nástrojů a strukturovaných výsledků podle vstupních
  a výstupních schémat každého nástroje.
- Kontroly hlavičky Host prostřednictvím `DefaultServerTransportSecurityValidator`.
- Přes HTTP se nepoužívá hlavička relace. Každý požadavek se zpracovává samostatně, takže
  brána jej může odeslat na kteroukoli repliku.

Ukázka některé věci doplňuje sama a některé části nejsou implementovány:

- **Ověření Origin.** Lekce přijímá pouze `http` Origin pro
  `localhost` nebo `127.0.0.1`; prázdné Origin a Originy mimo loopback vracejí 403.
- **Identita volajícího.** Mapování bearer tokenu na volajícího je ukázkový kód a
  přijímá pouze dva zdokumentované místní výukové tokeny. SDK poskytuje
  `contextExtractor` hook, který předává volajícího nástrojům. Přes STDIO nejsou
  k dispozici žádné hlavičky, takže volající je `local-process`.
- **Sonda nepodporované verze.** Klient SDK vždy odesílá vlastní verzi protokolu
  Klient ručně sestaví obálku `1900-01-01` požadavku a
  odešle ji pomocí metody `exchange` transportu SDK.
- **Repliky a brána.** Obě repliky běží v jedné JVM a sdílejí úložiště košíků
  a klíč, kterým se zapeče stav požadavku s více koly. Farma
  samostatných procesů by potřebovala databázi a nakonfigurovaný sdílený klíč.
  Brána je ukázkový kód, nikoli součást SDK.
- **Není testováno.** Požadavky s více koly (`input_required`),
  `subscriptions/listen`a zdroje SDK podporuje, ale nepoužívá
  v této lekci, takže je testy nekontrolují.
- **Není podporováno.** Rozšíření Tasks není podporováno v Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klient](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Tato ukázka netvrdí, že rozšíření podporuje.
- **Stabilita API.** Moderní API se může v dílčích verzích měnit až do verze 3.0.
- **Dočasné adresáře.** Tomcat vytváří prázdné dočasné adresáře pod
  `%TEMP%\mcp-for-beginners-17-java`. Po spuštění je můžete odstranit.

## Rozdíly při migraci

Toto jsou změny oproti serveru Java napsanému pro revizi 2025-11-25.
Zdroje:
[poznámky k vydání Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[Server MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[Klient MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
a [historie změn specifikace](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Změny API v řadě 2.x najdete v souboru
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Volba API.** Server z období revize 2025-11-25 používá zastaralé
  `io.modelcontextprotocol.server.McpServer`. Tento server používá
  `io.modelcontextprotocol.modern.server.McpServer`. Protokol zvolíte
  výběrem balíčku; nic se nepřepíná automaticky.
- **Navázání spojení.** Výměna `initialize` a `notifications/initialized` je
  pryč. Moderní server odmítá `initialize` chybou nepodporované verze.
  Klienti volají `server/discover`nebo odešlou požadavek přímo.
- **Možnosti a verze.** Tyto údaje se vyjednávaly jednou při každém spojení. Nyní
  je nese každý požadavek v `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`a
  `clientInfo`).
- **Relace.** Neexistuje `Mcp-Session-Id` hlavička ani stav pro jednotlivé relace.
  Server neodesílá hlavičku relace. Stav je uložen v handliech vydaných serverem,
  svázaných s volajícím.
- **Hlavičky HTTP.** Klienti odesílají `Mcp-Method` a `Mcp-Name`, server
  je kontroluje proti tělu.
- **Katalogy.** Specifikace registrované na serveru nahrazují
  repozitáře, které implementujete, například `McpSyncToolRepository`, s nápovědami
  mezipaměti.
- **Požadavky serveru vůči klientovi.** Vzorkování, elicitation, kořeny a ping jsou
  nahrazeny `input_required` výsledky. Kořeny, vzorkování a protokolování jsou
  zastaralé.

Zastaralá bezstavová volba (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) není protokol z 2026-07-28. Stále
podporuje revizi 2025-11-25 a starší. Poznámky k vydání 2.2.0 uvádějí, že moderní
balíček existuje „proto, aby odlišil tento ‚moderní bezstavový‘ protokol od
implementace ‚zastaralé bezstavové‘. Pokud používáte Spring AI 2.1.0, vyberte
`MODERN` režim výslovně; výchozí zastaralý režim nezajistí, že server bude vyhovovat
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->