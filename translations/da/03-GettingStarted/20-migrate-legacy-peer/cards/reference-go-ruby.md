# Referencenoter til Go og Ruby

> Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er referencenoter, ikke et undervisningsforløb. Kurset har ingen Go- eller Ruby-
løsning, så der er intet her at teste mod den fælles transskription. Hver
note besvarer et spørgsmål, som et migreringsteam typisk stiller, med et link til
den udgivelse, der besvarer det.

> [!NOTE]
> **IKKE VERIFICERET:** Hverken Go eller Ruby blev installeret eller kørt i dette laboratorium. Alle
> udsagn nedenfor er citeret fra eller parafraseret efter de taggede kilder og udgivelsesnoter,
> som der linkes til.

## Go 1.9.0: tilstandsfuld HTTP forhandler lydløst ned

Go SDK 1.9.0 er en udgivelse med fejlrettelser og hærdning. Dens
[udgivelsesnoter](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
siger, at den "ikke tilføjer nogen ny protokolrevision: `2026-07-28` er fortsat den nyeste version
forhandler SDK'et". Understøttelse af 2026-07-28 kom i
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
og den udgivelse angiver, hvilken indstilling der skal kontrolleres:

> Den streambare HTTP-transport accepterer anmodninger med protokolversion
> `2026-07-28` kun når `StreamableHTTPOptions.Stateless = true`. Hvis du vil
> eksponere den nye protokol over HTTP, skal du angive `Stateless = true`; hvis du vil
> bevare tilstandsfulde sessioner, vil dine klienter forhandle ned til `2025-11-25`.

Feltet er `Stateless bool` på `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 i v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Kommentaren knytter det til MCP uden sessioner
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). I
tilstandsløs tilstand accepterer handleren kun `POST`, og `GET` og `DELETE` får
`405 Method Not Allowed` (L157, L414-423).

**Hvorfor det er vigtigt for dette laboratorium.** En tilstandsfuld Go-server fejler ikke over for en moderne
klient. Den svarer, og klienten ender på 2025-11-25. Python SDK 2.3.0 har endda
en kommentar til dette tilfælde: en server, der svarer `server/discover` men
ikke annoncerer nogen moderne version ("Go-SDK'ets standardindstilling for tilstandsfuld streambar transport gør
dette") får `initialize` tilbagefaldet (`mcp/client/_probe.py` L104-111). Det er
den lydløse nedgradering, som dette laboratoriums `require_modern()` kontrol fanger. Hvis du
migrerer en Go HTTP-server, skal du angive `Stateless = true` og kontrollere et spor, ikke kun
bygningen.

## Ruby 1.13.0: en abonnementsbus til flere processer

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
tilføjer en tilslutningsbar abonnementsbus
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Det
problem, den løser, handler om skalering: en `subscriptions/listen` stream lever i
den proces, der accepterede den, så en ændring, der offentliggøres af en anden worker eller
replika, nåede den aldrig. PR'en kalder dette "det sidste tilbageværende stykke
tilstand på tværs af processer i den moderne livscyklus".

- Giv den streambare HTTP-transport en bus med nøgleordet `subscription_bus:`
  argument
  ([`streamable_http_transport.rb` L262 i v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Den skal svare på `publish` og `subscribe`, ellers rejser transporten
  `ArgumentError` (L380-382).
- Standardindstillingen `MCP::Server::SubscriptionBus` er procesintern
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Den [abonnementsvejledning](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  skitserer en Redis-baseret bus. SDK'et leveres ikke med nogen brokeradapter.

**Sammenlign med Python.** Den
[lektion om abonnementer](../../19-subscriptions/README.md) bruger Pythons
`InMemorySubscriptionBus` og bemærker, at replikaer bag en loadbalancer har brug for
en `SubscriptionBus` understøttet af en delt publicerings-/abonnementstjeneste. Ruby-PR'en
siger, at den overfører den samme grænseflade som Pythons `SubscriptionBus` og TypeScripts
`ServerEventBus`. Designspørgsmålet er det samme i alle tre: hvilken
proces holder streamen, og hvordan når en ændring, der foretages et andet sted, frem til den?

## Niveauer er ikke løfter om funktioner

På [SDK-listen](https://modelcontextprotocol.io/docs/sdk)er Go og Ruby
begge på niveau 1. Siden om [SDK-niveauer](https://modelcontextprotocol.io/community/sdk-tiers)
siger, at protokoludvidelser som Tasks "ikke er påkrævet for noget niveau". Kontrollér
hver udgivelses noter for den funktion, du har brug for.

Gå tilbage til [lektionsoversigten](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->