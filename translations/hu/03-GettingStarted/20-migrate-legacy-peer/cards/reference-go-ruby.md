# Go- és Ruby-referenciák

> Ez a lecke a következőre vonatkozik: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezek referenciajegyzetek, nem tanulási útvonal. A kurzusnak nincs Go- vagy Ruby-
megoldása, ezért nincs mit futtatni a közös átirattal. Minden
jegyzet egy olyan kérdésre válaszol, amelyet egy migrációs csapat gyakran feltesz, és hivatkozik arra a
kiadásra, amely választ ad rá.

> [!NOTE]
> **NEM ELLENŐRZÖTT:** Ehhez a laborhoz sem a Go, sem a Ruby nem volt telepítve vagy futtatva. Minden
> alábbi állítás a hivatkozott, címkézett forrásból és a hozzá tartozó kiadási megjegyzésekből vett idézet vagy parafrázis.
> a megjegyzésekből vett idézet vagy parafrázis.

## Go 1.9.0: az állapottartó HTTP csendben visszaalkudik

A Go SDK 1.9.0 javításokat és megerősítéseket tartalmazó kiadás. A
[kiadási megjegyzések](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
szerint „nem ad hozzá új protokollverziót: `2026-07-28` továbbra is ez a legújabb verzió
egyezteti az SDK”. A 2026-07-28-as verzió támogatása a
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
kiadásban jelent meg, amely megnevezi az ellenőrizendő beállítást:

> A streamelhető HTTP-átvitel csak a következő protokollverziójú kéréseket fogadja el:
> `2026-07-28` csak akkor, `StreamableHTTPOptions.Stateless = true`Ha szeretnéd
> az új protokollt HTTP-n keresztül elérhetővé tenni, állítsd be a `Stateless = true`; ha pedig szeretnéd
> megtartani az állapottartó munkameneteket, az ügyfeleid visszaalkudják a verziót erre: `2025-11-25`.

A mező `Stateless bool` értéke `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0, L146–163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
A megjegyzése az MCP állapot nélküli módjához köti
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Az
állapot nélküli módban a kezelő csak a `POST`verziót fogadja el, és `GET` és `DELETE` értéke
`405 Method Not Allowed` (L157, L414–423).

**Miért fontos ez ehhez a laborhoz.** Egy állapottartó Go-kiszolgáló nem hibázik egy modern
ügyfél esetén. Válaszol, az ügyfél pedig a 2025-11-25-ös verzióra jut. A Python SDK 2.3.0 még
megjegyzést is tartalmaz erre az esetre: egy kiszolgáló, amely `server/discover` értéket ad vissza, de
nem hirdet meg modern verziót, („a go-sdk állapottartó streamable alapértelmezése ezt teszi”
ezt) az `initialize` tartalékverziót (`mcp/client/_probe.py` L104–111). Ez
az a csendes visszaminősítés, amelyet a labor `require_modern()` ellenőrzője észlel. Ha
Go HTTP-kiszolgálót migrálsz, állítsd be a `Stateless = true` értéket, és ellenőrizz egy nyomkövetést, ne csak
a buildet.

## Ruby 1.13.0: előfizetési busz több folyamat számára

A Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
bővíthető előfizetési buszt ad hozzá
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). A
megoldandó probléma a skálázódás: egy `subscriptions/listen` adatfolyam abban
a folyamatban él, amely elfogadta, ezért egy másik worker vagy replika által közzétett változás
soha nem jutott el hozzá. A PR ezt nevezi „a modern életciklus egyetlen megmaradt, folyamatok közötti
állapotának”.

- Adj át egy buszt a Streamable HTTP-átvitelnek a `subscription_bus:`
  kulcsszóargumentummal
  ([`streamable_http_transport.rb` v1.13.0, L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Ennek válaszolnia kell a `publish` és a `subscribe`metódusokra, különben az átvitel
  `ArgumentError` (L380–382).
- Az alapértelmezett `MCP::Server::SubscriptionBus` folyamaton belüli
  ([`subscription_bus.rb` L30–50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Az [előfizetési útmutató](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  egy Redis-alapú buszt vázol fel. Az SDK nem tartalmaz brókeradaptert.

**Összehasonlítás a Pythonnal.** Az
[előfizetési lecke](../../19-subscriptions/README.md) a Python
`InMemorySubscriptionBus` megoldását használja, és megjegyzi, hogy a terheléselosztó mögötti replikáknak szükségük van
egy `SubscriptionBus` közös közzététel-feliratkozás szolgáltatásra épülő megoldásra. A Ruby PR
azt mondja, hogy ugyanazt a kapcsolódási pontot portolja át, mint a Python `SubscriptionBus` és a TypeScript
`ServerEventBus`megoldása. Mindháromnál ugyanaz a tervezési kérdés: melyik
folyamat tartja nyitva az adatfolyamot, és hogyan jut el hozzá egy máshol végrehajtott változtatás?

## A szintek nem jelentenek funkcióígéreteket

Az [SDK-listán](https://modelcontextprotocol.io/docs/sdk)a Go és a Ruby
egyaránt Tier 1 besorolású. Az [SDK-szintek oldala](https://modelcontextprotocol.io/community/sdk-tiers)
azt mondja, hogy az olyan protokollbővítmények, mint a Tasks, „egyik szinthez sem kötelezőek”. Ellenőrizd
az egyes kiadások megjegyzéseit a szükséges funkcióhoz.

Vissza a [lecke áttekintéséhez](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->