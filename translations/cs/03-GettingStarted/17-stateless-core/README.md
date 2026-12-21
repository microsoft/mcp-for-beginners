# Bezstavové požadavky a explicitní handly

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvořte košík na serveru A a pak přidejte dokument na serveru B. Prostý
round-robin gateway střídá požadavky, aniž by zachovávala směrování na stejný server. Košík jsou
aplikační data, nikoli protokolová relace.

## Výukové cíle

- Objevte server přes STDIO a vyberte podporovanou revizi protokolu.
- Odesílejte nezávislá metadata požadavků a odpovídající směrovací hlavičky HTTP.
- Předávejte handle vytvořený serverem mezi voláními a každé použití autorizujte.
- Nahraďte Roots argumentem dokumentu ze seznamu povolených.
- Sledujte `resultType`, soukromé nápovědy mezipaměti a chyby verzí na drátě.

## Předpoklady

Dokončete [svůj první server](../01-first-server/README.md) a
[svého prvního klienta](../02-client/README.md). Vyberte jednu místní implementaci:

| Jazyk | Runtime | Připnutá verze SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Řešení v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulární balíčky 2.4.0; adaptér Node 2.1.2 | [Řešení v TypeScriptu](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` a integrace ASP.NET Core 2.4.1 | [Řešení v# jazyce C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderní API) | [Řešení v Javě](solution/java/README.md) |
| Rust | Rust 1.100.1, edice 2024 | `rmcp` 3.12.1 | [Řešení v Rustu](solution/rust/README.md) |

Nejsou potřeba žádné cloudové zdroje, API modelu ani soukromé přihlašovací údaje. První
stabilní vydání podpůrných SDK jsou uvedena v
[tabulce minimálních podporovaných verzí](../../working/mcp-2026-07-28-migration.md#sdk-support).
Tyto ukázky používají připnuté novější cílové verze repozitářů, nikoli návrat k těmto
minimálním verzím. Všech pět serverů projde stejnými kontrolami `test_protocol.py` a
`test_transcript.py` na úrovni drátu. Porty v Javě a Rustu pokrývají pouze základní
výměnu: objevování, metadata pro jednotlivé požadavky `_meta`, `-32022`, uspořádané `tools/list`,
a handle košíku. V souborech README jsou uvedeny nepokryté oblasti.

## Spuštění cvičení

Ve složce vybraného řešení postupujte podle příkazů pro jeho nastavení. Nejprve spusťte klienta:
spustí skutečný server STDIO a ověří objevování, místo aby předpokládal, že připnutá
verze balíčku zaručuje kompatibilitu. V režimu HTTP spusťte server v jednom terminálu
a klienta spusťte pomocí `--url http://127.0.0.1:8017/mcp` v druhém.

Program HTTP spustí dva nezávislé naslouchající procesy MCP a gateway v jednom
procesu. Oba naslouchající procesy sdílejí omezené aplikační úložiště. Program vypíše:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klient vytvoří košík a předá jeho nepředvídatelný `basket_id` do
`add_document` s `document: "guide"`. Výstup obsahuje `guide`; Python navíc
vypíše `Created on A; continued on B` (pořadí volání lze obrátit).
Testy protokolu ověřují, že vytvoření i pokračování v každém jazyce dorazí na různé
repliky.

Každý požadavek HTTP obsahuje `Mcp-Method`, `MCP-Protocol-Version`, a v případě
`tools/call`, `Mcp-Name`. Gateway tyto hlavičky zachová; SDK je porovnává
s obálkou JSON-RPC. Metadata obsahují verzi protokolu, schopnosti klienta
a informace o klientovi při **každém** volání.

## Důležité hranice

> [!WARNING]
> Veřejné řetězce `Bearer local-alice` a `Bearer local-bob` jsou výukové
> identity, nikoli ověřování pro produkční prostředí. Každý místní uživatel, který je zná, se může
> vydávat za kteroukoli z těchto identit. Všechny naslouchající procesy se vážou pouze na loopback, omezují Host
> a přijímají pouze hlavičky `http` Origin pro `localhost` nebo `127.0.0.1`.
> . Prázdné, chybně formátované i jiné hodnoty Origin jsou odmítnuty. Tyto koncové body
> nezpřístupňujte ani netunelujte.

Hranice procesu STDIO poskytuje pevnou identitu `local-process`.
Ani `clientInfo` ani argument nástroje neurčuje identitu. Neznámé
výukové přihlašovací údaje HTTP jsou odmítnuty ještě před obslužnou rutinou SDK.

Košík patří svému tvůrci, po pěti minutách vyprší a obsahuje pouze
klíče dokumentů ze seznamu povolených. Jiná identita jej nemůže použít. Berte
`basket_id` jako lístek s nárokem, nikoli jako klíč ke košíku někoho jiného: říká
serveru, který košík máte na mysli, ale nedokazuje, že jej smíte použít. Server
při každém volání ověřuje identitu volajícího vůči vlastníkovi košíku.
`../private.txt`
není cestou k otevření souboru: jde o neznámý klíč. Opakované přidání nevytvoří
duplikáty. Úložiště pojme nejvýše 100 aktivních košíků a po restartu zmizí.

Toto **není** příklad distribuovaného trvalého úložiště: samostatné procesy by
potřebovaly sdílenou databázi s atomickou autorizací a aktualizacemi. Vytvoření handle
není idempotentní; po nejisté odpovědi jej bez rozmyslu neopakujte.

## Sledování kompatibility, ukládání do mezipaměti a chyb

Běžné výsledky obsahují `resultType: "complete"`. Výsledky zjišťování/seznamů odhalují
nápovědy mezipaměti SDK; toto cvičení ponechává seznamy nástrojů na `ttlMs: 0`,
`cacheScope: "private"`. Neimplementuje mezipaměť ani netvrdí, že jsou přístupy do ní
izolované. Nikdy nesdílejte data z mezipaměti specifická pro volajícího jen proto, že se
shoduje název metody.

Testy v novém procesu STDIO odešlou nepodporovanou revizi a očekávají
`-32022`, poté předvedou platný požadavek HTTP po odmítnutí verze.
Klient Pythonu navíc přímo předvede toto obnovení po chybě pouze pro čtení.
Automatické vyjednávání v TypeScriptu povoluje pouze `2026-07-28`; C# připíná tuto revizi.
Žádná implementace potichu nepřejde na starší navazování spojení.

Stejné testy kontrolují stabilní pořadí nástrojů, chybějící metadata (`-32602`),
a neshodující se pojmenované hlavičky (`-32020`), soukromé vlastnictví, nepovolené klíče
dokumentů, opakovaná přidání a metadata HTTP skutečných klientů SDK. Průhledný
záznamník testů předává požadavky skutečným serverům SDK; nenahrazuje
server MCP maketou. Samostatné požadavky rozdělené do bloků procházejí přímo
gateway bez záznamníku. Při ukládání požadavku do vyrovnávací paměti gateway
v TypeScriptu odstraní příchozí hlavičky rámování, aby `fetch` rámovala další skok.

## Inspector a původ zdrojů

Použijte příkazy Inspector 2.18.0 uvedené v souboru README daného jazyka. Výslovně vyberte moderní režim
: výchozí režim Inspectoru je starší. `tools/list` by mělo zobrazit
`create_basket` a `add_document`; `tools/call create_basket` vrátí handle.
Příkaz Inspectoru spouští nový proces STDIO, takže handle mezi samostatnými vyvoláními CLI nepřetrvá. Pro tento tok použijte klienta SDK nebo testy.
Použijte pro tento postup klienta SDK nebo testy.

Zdroje API, na kterých je ukázka založena:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` a
  `src/mcp/server/mcpserver/server.py`
  ([vydání](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([zdrojový kód](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([zdrojový kód](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Viz [pravidla verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
a [registr zastaralých funkcí](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Zaznamenaná spuštění a omezení najdete ve [zprávě o migraci](../../working/mcp-2026-07-28-migration.md).

## Co dál

Pokračujte tématem [uživatelský vstup s více koly](../18-multi-round-trip/README.md),
, vraťte se na [studijní cestu modulem](../README.md#your-learning-path), nebo si prostudujte
[klienty připojující se přímo k poskytovateli](../03-llm-client/README.md) pro integraci modelu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->