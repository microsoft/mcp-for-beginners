# Referensanteckningar för Go och Ruby

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är referensanteckningar, inte en kursdel. Kursen har ingen Go- eller Ruby-
lösning, så det finns inget här att jämföra med den gemensamma transkriptionen. Varje
anteckning besvarar en fråga som ett migreringsteam brukar ställa, med en länk till den
version som ger svaret.

> [!NOTE]
> **OBEKRÄFTAT:** Varken Go eller Ruby installerades eller kördes för det här labbet. Alla
> påståenden nedan är citat eller parafraser från den taggade källkoden och de versionsanteckningar
> som de länkar till.

## Go 1.9.0: tillståndsbaserad HTTP förhandlar tyst nedåt

Go SDK 1.9.0 är en version med korrigeringar och förstärkningar. Dess
[versionsanteckningar](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
säger att den ”inte lägger till någon ny protokollrevision: `2026-07-28` är fortfarande den senaste versionen
som SDK:n förhandlar fram”. Stöd för 2026-07-28 kom i
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
och den versionen anger vilken inställning du ska kontrollera:

> Den strömmande HTTP-transporten godtar förfrågningar med protokollversion
> `2026-07-28` endast när `StreamableHTTPOptions.Stateless = true`. Om du vill
> exponera det nya protokollet över HTTP ställer du in `Stateless = true`; om du vill
> behålla tillståndsbaserade sessioner kommer dina klienter att förhandla ned till `2025-11-25`.

Fältet är `Stateless bool` på `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 i v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Kommentaren kopplar det till tillståndslös MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). I
tillståndslöst läge godtar hanteraren endast `POST`, och `GET` och `DELETE` får
`405 Method Not Allowed` (L157, L414-423).

**Varför det spelar roll för det här labbet.** En tillståndsbaserad Go-server avvisar inte en modern
klient. Den svarar, och klienten hamnar på 2025-11-25. Python SDK 2.3.0 har till och med
en kommentar om det här fallet: en server som svarar `server/discover` men
inte annonserar någon modern version (”go-sdk:s tillståndsbaserade standard för streamable gör
detta”) får `initialize` reservlösningen (`mcp/client/_probe.py` L104-111). Det är
den tysta nedgradering som labbets `require_modern()` skydd fångar upp. Om du
migrerar en Go-HTTP-server ställer du in `Stateless = true` och kontrollerar en spårning, inte bara
bygget.

## Ruby 1.13.0: en prenumerationsbuss för fler än en process

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
lägger till en konfigurerbar prenumerationsbuss
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problemet
som den löser handlar om skalning: en `subscriptions/listen` ström finns i
processen som tog emot den, så en ändring som publiceras av en annan arbetare eller
replik nådde den aldrig. PR:en kallar detta ”den sista återstående delen av
tillstånd mellan processer i den moderna livscykeln”.

- Skicka med en buss till Streamable HTTP-transporten med nyckelordet `subscription_bus:`
  nyckelord
  ([`streamable_http_transport.rb` L262 i v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Den måste svara på `publish` och `subscribe`, annars utlöser transporten
  `ArgumentError` (L380-382).
- Standardalternativet `MCP::Server::SubscriptionBus` är inom processen
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- I [prenumerationsguiden](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  beskrivs en Redis-baserad buss. SDK:n levereras inte med någon brokeradapter.

**Jämför med Python.** I
[lektionen om prenumerationer](../../19-subscriptions/README.md) används Pythons
`InMemorySubscriptionBus` och det står att repliker bakom en lastbalanserare behöver
en `SubscriptionBus` som bygger på en delad publicerings- och prenumerationstjänst. Ruby PR:en
säger att den överför samma gränssnitt som Pythons `SubscriptionBus` och TypeScripts
`ServerEventBus`. Designfrågan är densamma i alla tre: vilken
process håller strömmen, och hur når en ändring som görs någon annanstans den?

## Nivåer är inga löften om funktioner

På [SDK-listan](https://modelcontextprotocol.io/docs/sdk)är Go och Ruby
båda på nivå 1. Sidan om [SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers)
säger att protokollutökningar som Tasks ”inte krävs för någon nivå”. Kontrollera
versionsanteckningarna för varje version för att se om den har den funktion du behöver.

Gå tillbaka till [lektionsöversikten](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->