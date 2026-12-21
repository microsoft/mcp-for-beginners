# Migrační karta pro Javu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tuto kartu použijte k migraci peeru MCP v Javě z revize 2025-11-25 na
2026-07-28. Pokrývá pouze paritu základních funkcí a neobsahuje cvičení k rozšířením.

## Vyberte knihovnu

- **Oficiální SDK.** Použijte MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API pro 2026-07-28 je v `io.modelcontextprotocol.modern.server` (vstupním
  bodě `McpServer`) a `io.modelcontextprotocol.modern.client` (vstupním bodě
  `McpClient`). Starší `io.modelcontextprotocol.server` a
  `io.modelcontextprotocol.client` balíčky zůstávají beze změny a stále podporují
  starší revize. Protokol zvolíte výběrem balíčku. Viz
  [poznámky k vydání 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  a
  [průvodce moderním serverem](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Moderní protokol zvolte explicitně. Bez
  tohoto nastavení zůstane server nebo připojení u staršího protokolu:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Viz
    [MCP 2026-07-28 („Moderní“) Servery](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klient: nastavte `protocol: MODERN` u každého
    `spring.ai.mcp.client.streamable-http.connections.<name>` vstupního bodu. Viz
    [MCP 2026-07-28 („Moderní“) Připojení](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** není oficiální SDK MCP. Seznam
  [SDK](https://modelcontextprotocol.io/docs/sdk) uvádí
  `modelcontextprotocol/java-sdk` pro Javu. Ukázka LangChain4j nedokládá
  shodu s verzí 2026-07-28.

## Bezustavový režim staršího protokolu není bezstavový režim z července

Bezstavový server SDK pro starší protokol (`McpStatelessSyncServer` s
`HttpServletStatelessServerTransport`) podporuje protokol 2025-11-25 a starší
revize. Jeho spuštění bez relací z něj nedělá server pro 2026-07-28.
Poznámky k vydání 2.2.0 uvádějí, že nový protokol je ve vlastním balíčku „aby
se odlišil tento „moderní, bezstavový“ protokol od „starší bezstavové“
implementace“.

## Co se mění

- Není potřeba `initialize` handshake. Moderní server odmítne `initialize`
  s chybou nepodporované verze. Klienti volají `server/discover`, nebo přímo odešlou
  požadavek.
- Každý požadavek obsahuje verzi protokolu, schopnosti klienta a informace o klientovi
  v `_meta`. Chybějící obálka vyvolá chybu Invalid Params (`-32602`)a
  nepodporovaná verze vyvolá `-32022`.
- Není potřeba `Mcp-Session-Id` hlavička. Stav je uložen v úchytech vydaných serverem
  které jsou vázané na volajícího.
- Klienti HTTP posílají `Mcp-Method` a `Mcp-Name`a server je ověřuje
  vůči tělu požadavku (`-32020` při neshodě).
- Požadavky iniciované serverem nahrazují vícekrokové požadavky: server vrátí výsledek s
  . Kořeny, `resultType: "input_required"`vzorkování
  a protokolování jsou
  [zastaralé](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Viz
  [protokol změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Úroveň a rozšíření

Java je na úrovni 2 v [seznamu SDK](https://modelcontextprotocol.io/docs/sdk).
Stránka [úrovní SDK](https://modelcontextprotocol.io/community/sdk-tiers) uvádí, že
SDK úrovně 2 „jsou aktivně udržována a pracuje se na plné podpoře specifikace“. Úroveň nikdy nezaručuje podporu rozšíření: tatáž stránka uvádí, že
rozšíření protokolu, jako jsou Tasks,
„nejsou vyžadována na žádné úrovni“. Java SDK
2.2.0 uvádí Tasks v části „Zatím nepodporováno“ pro
[server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
a uvádí „Rozšíření, včetně Tasks“ pro
[klienta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Na základě této karty netvrďte, že Java podporuje rozšíření.

## Proveďte kontrolu parity

Port lekce
[bezstavového jádra](../../17-stateless-core/solution/java/README.md) spouští
stejné jazykově nezávislé testy jako řešení v Pythonu, TypeScriptu a C# řešeních.
Použijte Temurin JDK 25.0.5.1+2, Maven 3.9.x a Python 3.13.17. Z kořenového adresáře spusťte:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Očekávejte:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test protokolu:** `Ran 5 tests` a `OK`.
- **Test přepisu:** `Ran 1 test` a `OK`. Test znovu přehrává všech devět kroků
  sdíleného přepisu komunikace.

Tyto kontroly pokrývají zjišťování, obálku pro každý požadavek a chyby verzí,
nápovědy mezipaměti s pevným pořadím nástrojů a úchyt vázaný na volajícího napříč
dvěma replikami. Nepokrývají vícekrokové požadavky,
`subscriptions/listen`, prostředky ani žádná rozšíření.

## Spusťte cvičení se starým peerem

Cvičení [Java se starým peerem](../solution/java/README.md) připojuje moderní a starší klienty SDK 2.2.0 ke stejným zmrazeným peerům v Pythonu jako řešení
v Pythonu a ověřuje komunikaci. Použijte stejný JDK a Maven a Python 3.10 nebo
novější, stejně jako
v `python`. Spusťte z
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Očekávejte `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testy
u SDK 2.2.0 zaznamenaly toto:

- **K automatickému přechodu na záložní režim nedochází.** Moderní klient nikdy neodesílá
  `initialize`a starší klient jej odesílá vždy. Volba balíčku znamená
  volbu éry, takže řešení přejde na starší režim pouze tehdy, když to výslovně povolíte.
- **Moderní klient sám neprovádí zjišťování.** Nejprve zavolejte `discover()` .
  Bez toho `tools/call` požadavek k peeru s protokolem 2025-11-25 uspěje bez chyby,
  protože klient považuje chybějící `resultType` za úplnou. Zachytí to pouze kontrola
  trasování.
- **Moderní klient neověřuje `structuredContent`** vůči
  `outputSchema`. Řešení ověřuje pomocí SDK
  `JsonSchemaValidator`. Starší klient ověřuje pouze tehdy, když zavoláte
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 a 403 se vracejí jako `McpHttpStatusException`** s kódem stavu,
  hlavičkami a tělem, takže `WWW-Authenticate` výzva zůstane zachována. Řešení
  po nich nikdy neodesílá `initialize` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->