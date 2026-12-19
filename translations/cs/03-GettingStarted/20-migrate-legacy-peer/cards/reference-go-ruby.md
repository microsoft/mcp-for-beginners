# Referenční poznámky k Go a Ruby

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto jsou referenční poznámky, nikoli výuková cesta. Kurz nemá řešení pro Go ani Ruby
takže tu není nic, co by se dalo ověřit proti společnému přepisu. Každá
poznámka odpovídá na jednu otázku, kterou si migrační tým obvykle klade, a odkazuje na vydání,
které na ni odpovídá.

> [!NOTE]
> **NEOVĚŘENO:** Pro tuto praktickou úlohu nebylo nainstalováno ani spuštěno Go ani Ruby. Každé
> níže uvedené tvrzení je citováno nebo parafrázováno z označeného zdrojového kódu a poznámek k vydání,
> na které odkazuje.

## Go 1.9.0: stavový HTTP tiše sjedná nižší verzi

Go SDK 1.9.0 je vydání zaměřené na opravy a zvýšení odolnosti. Jeho
[poznámky k vydání](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
uvádějí, že „nepřidává žádnou novou revizi protokolu: `2026-07-28` nejnovější verzí zůstává
verze, kterou SDK sjednává“. Podpora verze 2026-07-28 byla přidána ve verzi
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
a toto vydání uvádí, jaké nastavení je třeba zkontrolovat:

> Transport Streamable HTTP přijímá požadavky s verzí protokolu
> `2026-07-28` pouze tehdy, když `StreamableHTTPOptions.Stateless = true`. Pokud chcete
> zpřístupnit nový protokol přes HTTP, nastavte `Stateless = true`; pokud chcete
> zachovat stavové relace, vaši klienti sjednají nižší verzi, a to `2025-11-25`.

Pole `Stateless bool` v `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 ve v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Jeho komentář ho spojuje s MCP bez relací
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Ve
bezstavovém režimu obslužná rutina přijímá pouze `POST`, a `GET` a `DELETE` získají
`405 Method Not Allowed` (L157, L414-423).

**Proč je to důležité pro tuto praktickou úlohu.** Stavový server Go moderního klienta neodmítne.
Odpoví a klient se ocitne na verzi 2025-11-25. Dokonce i Python SDK 2.3.0
má komentář k tomuto případu: server odpoví, `server/discover` ale
neuvádí žádnou moderní verzi („výchozí stavový režim streamable v go-sdk dělá
totéž“) a použije se `initialize` náhradní verze (`mcp/client/_probe.py` L104-111). To je
tiché snížení verze, které zachytí `require_modern()` kontrola v této praktické úloze. Pokud
migrujete HTTP server v Go, nastavte `Stateless = true` a zkontrolujte trasu, nejen
sestavení.

## Ruby 1.13.0: sběrnice odběrů pro více než jeden proces

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
přidává vyměnitelnou sběrnici odběrů
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Řeší
problém se škálováním: `subscriptions/listen` stream žije v
procesu, který ho přijal, takže změna publikovaná jiným workerem nebo
replikou se k němu nikdy nedostala. PR to označuje za „poslední zbývající část
stavu sdíleného mezi procesy v moderním životním cyklu“.

- Předejte sběrnici transportu Streamable HTTP pomocí klíčového slova `subscription_bus:`
  parametru
  ([`streamable_http_transport.rb` L262 ve v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Musí podporovat metody `publish` a `subscribe`jinak transport vyvolá výjimku
  `ArgumentError` (L380-382).
- Výchozí varianta `MCP::Server::SubscriptionBus` je v rámci jednoho procesu
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Průvodce [odběry](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  nastiňuje použití sběrnice založené na Redis. SDK neobsahuje žádný adaptér zprostředkovatele zpráv.

**Srovnejte to s Pythonem.** Lekce o
[odběrech](../../19-subscriptions/README.md) používá v Pythonu
`InMemorySubscriptionBus` a uvádí, že repliky za nástrojem pro vyvažování zátěže potřebují
sběrnici `SubscriptionBus` založenou na sdílené službě publish-subscribe. PR pro Ruby
uvádí, že přenáší stejné rozhraní jako v Pythonu `SubscriptionBus` a TypeScriptu
`ServerEventBus`. Návrhová otázka je ve všech třech případech stejná: který
proces drží stream a jak se k němu dostane změna provedená jinde?

## Úrovně podpory nejsou příslibem funkcí

V [seznamu SDK](https://modelcontextprotocol.io/docs/sdk)patří Go i Ruby do
úrovně 1. Stránka s [úrovněmi SDK](https://modelcontextprotocol.io/community/sdk-tiers)
uvádí, že rozšíření protokolu, jako jsou Tasks, „nejsou povinná pro žádnou úroveň“. Ověřte si
v poznámkách k jednotlivým vydáním, zda obsahují potřebnou funkci.

Zpět na [přehled lekcí](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->