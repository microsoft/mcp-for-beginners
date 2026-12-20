# Referenčne opombe za Go in Ruby

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To so referenčne opombe, ne učna pot. Tečaj nima rešitve za Go ali Ruby
rešitve, zato tukaj ni ničesar, kar bi lahko zagnali ob skupnem prepisu. Vsaka
opomba odgovarja na eno vprašanje, ki si ga migracijska ekipa običajno zastavi, in vsebuje povezavo do
izdaje, ki nanj odgovarja.

> [!NOTE]
> **NEPREVERJENO:** Niti Go niti Ruby nista bila nameščena ali zagnana za ta laboratorij. Vsaka
> spodnja trditev je navedek ali povzetek iz označene izvorne kode in opomb ob izdaji,
> na katere kažejo povezave.

## Go 1.9.0: pogajanje o stanju HTTP se tiho zniža na starejšo različico

Go SDK 1.9.0 je izdaja s popravki in okrepljeno varnostjo. Njene
[opombe ob izdaji](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
pravijo, da »ne dodaja nove revizije protokola: `2026-07-28` ostaja najnovejša različica
za katero se pogaja SDK«. Podpora za 2026-07-28 je bila dodana v
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
in ta izdaja navaja nastavitev, ki jo je treba preveriti:

> Prenos HTTP, ki podpira pretočno izmenjavo, sprejema zahteve z različico protokola
> `2026-07-28` samo, kadar je `StreamableHTTPOptions.Stateless = true`. Če želite
> prek HTTP omogočiti novi protokol, nastavite `Stateless = true`; če pa želite
> ohraniti seje s stanjem, se bodo vaše stranke pogajale za nižjo različico, in sicer `2025-11-25`.

Polje je `Stateless bool` vključeno v `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 v v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Njegov komentar ga povezuje z MCP brez sej
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). V
načinu brez stanja upravljalnik sprejema samo `POST`, medtem ko `GET` in `DELETE` dobita
`405 Method Not Allowed` (L157, L414-423).

**Zakaj je to pomembno za ta laboratorij.** Strežnik Go s stanjem ne odpove pri sodobni
stranki. Odgovori ji, stranka pa uporabi različico 2025-11-25. Python SDK 2.3.0 ima celo
komentar za ta primer: strežnik, ki odgovori, `server/discover` vendar
ne oglašuje nobene sodobne različice (»privzeti streamable način z ohranjanjem stanja v go-sdkju tega ne počne
«) preide na `initialize` nadomestno različico (`mcp/client/_probe.py` L104-111). To je
tiha vrnitev na starejšo različico, ki jo zazna varovalo `require_modern()` tega laboratorija. Če
selite strežnik Go HTTP, nastavite `Stateless = true` in preverite sled, ne le uspešne gradnje.
tega laboratorija.

## Ruby 1.13.0: vodilo naročnin za več kot en proces

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
doda priključno vodilo naročnin
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Rešuje
težavo pri skaliranju: `subscriptions/listen` tok je v
procesu, ki ga je sprejel, zato ga sprememba, objavljena v drugem delavcu ali
repliki, nikoli ne doseže. V PR je to opisano kot »zadnji preostali del
stanja med procesi v sodobnem življenjskem ciklu«.

- Vodilu posredujte prenosu HTTP s pretočno izmenjavo prek `subscription_bus:`
  ključnega argumenta
  ([`streamable_http_transport.rb` L262 v v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Odzivati se mora na `publish` in `subscribe`, sicer prenos sproži napako
  `ArgumentError` (L380-382).
- Privzeto vodilo `MCP::Server::SubscriptionBus` deluje znotraj posameznega procesa
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- V [vodniku za naročnine](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  je prikazano vodilo, podprto z Redisom. SDK ne vključuje nobenega adapterja za posrednika.

**Primerjajte to s Pythonom.** V
[lekciji o naročninah](../../19-subscriptions/README.md) je uporabljen
`InMemorySubscriptionBus` in navedeno, da replike za izravnalnikom obremenitve potrebujejo
vodilo, `SubscriptionBus` podprto s skupno storitvijo za objavljanje in naročanje. Ruby PR
pravi, da prenaša isto razmejitev kot Pythonov `SubscriptionBus` in TypeScriptov
`ServerEventBus`. Vprašanje zasnove je pri vseh treh enako: kateri
proces hrani tok in kako sprememba, opravljena drugje, pride do njega?

## Stopnje ne obljubljajo funkcionalnosti

Na [seznamu SDK-jev](https://modelcontextprotocol.io/docs/sdk)sta Go in Ruby
oba uvrščena v 1. stopnjo. Stran o [stopnjah SDK-jev](https://modelcontextprotocol.io/community/sdk-tiers)
pravi, da razširitve protokola, kot so Tasks, »niso zahtevane za nobeno stopnjo«. V opombah
ob vsaki izdaji preverite, ali je na voljo funkcionalnost, ki jo potrebujete.

Nazaj na [pregled lekcije](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->