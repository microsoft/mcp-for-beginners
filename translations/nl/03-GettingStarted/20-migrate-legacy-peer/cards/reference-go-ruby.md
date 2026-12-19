# Referentienotities voor Go en Ruby

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit zijn referentienotities, geen leertraject. De cursus heeft geen
Go- of Ruby-oplossing, dus er is niets om met het gedeelde transcript te vergelijken. Elke
notitie beantwoordt een vraag die een migratieteam doorgaans stelt, met een link naar de
release die het antwoord geeft.

> [!NOTE]
> **NIET GECONTROLEERD:** Go noch Ruby is voor dit practicum geïnstalleerd of uitgevoerd. Elke
> uitspraak hieronder is geciteerd uit of geparafraseerd naar de getagde bron en de
> release-opmerkingen waarnaar wordt gelinkt.

## Go 1.9.0: stateful HTTP onderhandelt ongemerkt terug

Go SDK 1.9.0 is een release met fixes en hardening. De
[release-opmerkingen](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
zeggen dat deze "geen nieuwe protocolversie toevoegt: `2026-07-28` blijft de nieuwste versie
waarmee de SDK onderhandelt". Ondersteuning voor 2026-07-28 verscheen in
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
en die release noemt de instelling die je moet controleren:

> Het streamable HTTP-transport accepteert verzoeken met protocolversie
> `2026-07-28` alleen wanneer `StreamableHTTPOptions.Stateless = true`. Als je
> het nieuwe protocol via HTTP beschikbaar wilt maken, stel je `Stateless = true`in; als je
> stateful sessies wilt behouden, onderhandelen je clients terug naar `2025-11-25`.

Het veld is `Stateless bool` op `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 in v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
De opmerking koppelt dit aan MCP zonder sessies
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). In
stateless modus accepteert de handler alleen `POST`, en `GET` en `DELETE` krijgen
`405 Method Not Allowed` (L157, L414-423).

**Waarom dit belangrijk is voor dit practicum.** Een stateful Go-server laat een moderne
client niet mislukken. Hij antwoordt, en de client komt uit op 2025-11-25. Zelfs Python SDK 2.3.0
bevat een opmerking over dit geval: een server die antwoordt `server/discover` maar
geen moderne versie aankondigt ("de stateful streamable standaard van go-sdk doet
dit") krijgt de `initialize` terugvalversie (`mcp/client/_probe.py` L104-111). Dat is
de ongemerkte terugvalversie die de controle van dit practicum `require_modern()` onderschept. Als je een
Go HTTP-server migreert, stel je `Stateless = true` in en controleer je een trace, niet alleen
de build.

## Ruby 1.13.0: een abonnementsbus voor meerdere processen

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
voegt een configureerbare abonnementsbus toe
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Het
probleem dat hiermee wordt opgelost, heeft te maken met schalen: een `subscriptions/listen` stream bevindt zich in
het proces dat de stream heeft geaccepteerd, waardoor een wijziging die door een andere worker of
replica is gepubliceerd de stream nooit bereikte. De PR noemt dit "het laatste overgebleven stukje
status tussen processen in de moderne levenscyclus".

- Geef het Streamable HTTP-transport een bus mee met het `subscription_bus:`
  sleutelwoord
  ([`streamable_http_transport.rb` L262 in v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Deze moet reageren op `publish` en `subscribe`, anders werpt het transport
  `ArgumentError` (L380-382).
- De standaard `MCP::Server::SubscriptionBus` is procesintern
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- De [handleiding voor abonnementen](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  schetst een bus op basis van Redis. De SDK wordt niet geleverd met een brokeradapter.

**Vergelijk dit met Python.** De
[les over abonnementen](../../19-subscriptions/README.md) gebruikt Python's
`InMemorySubscriptionBus` en merkt op dat replica's achter een load balancer
een `SubscriptionBus` nodig hebben die wordt ondersteund door een gedeelde publish-subscribe-service. De Ruby-PR
zegt dat deze dezelfde uitbreidingsmogelijkheid overneemt als Python's `SubscriptionBus` en die van TypeScript
`ServerEventBus`. In alle drie gevallen is de ontwerpvraag hetzelfde: welk
proces beheert de stream, en hoe bereikt een wijziging die elders is aangebracht de stream?

## Tiers zijn geen beloften over functies

Op de [SDK-lijst](https://modelcontextprotocol.io/docs/sdk)vallen Go en Ruby
beide onder Tier 1. De [pagina over SDK-tiers](https://modelcontextprotocol.io/community/sdk-tiers)
zegt dat protocoluitbreidingen zoals Tasks "voor geen enkele tier vereist zijn". Controleer
de release-opmerkingen voor elke functie die je nodig hebt.

Terug naar het [lesoverzicht](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->