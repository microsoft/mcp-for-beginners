# Referentne bilješke za Go i Ruby

> Ova lekcija cilja na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo su referentne bilješke, a ne nastavni modul. Tečaj nema Go ni Ruby
rješenje, pa ovdje nema ničega što bi se moglo pokrenuti u odnosu na zajednički transkript. Svaka
bilješka odgovara na jedno pitanje koje migracijski tim obično postavi i sadrži poveznicu na
izdanje koje daje odgovor.

> [!NOTE]
> **NEPROVJERENO:** Ni Go ni Ruby nisu instalirani ni pokrenuti za ovaj laboratorij. Svaka
> tvrdnja u nastavku citirana je ili parafrazirana iz označenog izvornog koda i povezanih
> napomena o izdanju.

## Go 1.9.0: HTTP sa stanjem neprimjetno pregovara o nižoj verziji

Go SDK 1.9.0 izdanje je koje donosi ispravke i poboljšanja robusnosti. Njegove
[napomene o izdanju](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
kažu: „ne dodaje novu reviziju protokola: `2026-07-28` ostaje najnovija verzija
o kojoj SDK pregovara”. Podrška za 2026-07-28 stigla je u
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
tom izdanju, koje navodi postavku koju treba provjeriti:

> Transport streamable HTTP prihvaća zahtjeve s verzijom protokola
> `2026-07-28` samo kada `StreamableHTTPOptions.Stateless = true`. Ako želite
> izložiti novi protokol putem HTTP-a, postavite `Stateless = true`; ako želite
> zadržati sesije sa stanjem, klijenti će pregovarati o nižoj verziji, sve do `2025-11-25`.

Polje je `Stateless bool` na `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 u v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Njegov komentar povezuje ga s MCP-om bez stanja
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). U
načinu rada bez stanja rukovatelj prihvaća samo `POST`, a `GET` i `DELETE` dobivaju
`405 Method Not Allowed` (L157, L414-423).

**Zašto je to važno za ovaj laboratorij.** Go poslužitelj sa stanjem ne uzrokuje pogrešku kod modernog
klijenta. Odgovara, a klijent koristi verziju 2025-11-25. Python SDK 2.3.0 čak
ima komentar za ovaj slučaj: poslužitelj koji odgovara `server/discover` ali
ne oglašava nijednu modernu verziju („zadani streamable način rada Go SDK-a sa stanjem radi
to”) dobiva `initialize` rezervnu verziju (`mcp/client/_probe.py` L104-111). To je
neprimjetno vraćanje na stariju verziju koje hvata zaštitna provjera ovog laboratorija. Ako `require_modern()` migrirate Go HTTP poslužitelj, postavite
i provjerite trag, a ne samo `Stateless = true` izgradnju.
izgradnju.

## Ruby 1.13.0: sabirnica pretplata za više od jednog procesa

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
dodaje priključivu sabirnicu pretplata
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)).
Problem koji rješava odnosi se na skaliranje: tok `subscriptions/listen` živi u
procesu koji ga je prihvatio, pa promjena koju objavi drugi radnik ili
replika nikad ne stigne do njega. PR to naziva „posljednjim preostalim dijelom
stanja među procesima u suvremenom životnom ciklusu”.

- Proslijedite sabirnicu transportu Streamable HTTP pomoću `subscription_bus:`
  ključne riječi
  ([`streamable_http_transport.rb` L262 u v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Mora podržavati `publish` i `subscribe`, inače transport izbacuje
  `ArgumentError` (L380-382).
- Zadana `MCP::Server::SubscriptionBus` je unutar procesa
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- U [vodiču za pretplate](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  prikazana je sabirnica povezana s Redisom. SDK ne isporučuje adapter za posrednika.

**Usporedite s Pythonom.** Lekcija o
[pretplatama](../../19-subscriptions/README.md) koristi Pythonov
`InMemorySubscriptionBus` i napominje da replikama iza balansera opterećenja treba
nešto `SubscriptionBus` potpomognuto uslugom zajedničke objave i pretplate. Ruby PR
kaže da prenosi isti priključni dio kao Pythonov `SubscriptionBus` i TypeScriptov
`ServerEventBus`. Dizajnersko je pitanje u sva tri slučaja isto: koji
proces održava tok i kako do njega stiže promjena nastala drugdje?

## Razine nisu obećanja o značajkama

Na [popisu SDK-ova](https://modelcontextprotocol.io/docs/sdk), Go i Ruby su
oboje razine 1. Stranica [o razinama SDK-ova](https://modelcontextprotocol.io/community/sdk-tiers)
kaže da proširenja protokola kao što su Tasks „nisu obavezna ni za jednu razinu”. Provjerite
napomene uz svako izdanje za značajku koja vam treba.

Povratak na [pregled lekcije](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->