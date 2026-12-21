# Referansenotater for Go og Ruby

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er referansenotater, ikke et spor. Kurset har ingen Go- eller Ruby-
løsning, så det finnes ingenting her å kjøre mot det delte transkriptet. Hvert
notat besvarer ett spørsmål et migreringsteam gjerne stiller, med en lenke til
versjonen som besvarer det.

> [!NOTE]
> **IKKE VERIFISERT:** Verken Go eller Ruby ble installert eller kjørt for dette laboratoriearbeidet. Hver
> påstand nedenfor er sitert eller parafrasert fra den merkede kildekoden og versjons-
> notatene den lenker til.

## Go 1.9.0: tilstandsbevisst HTTP forhandler i det stille ned

Go SDK 1.9.0 er en utgivelse med feilrettinger og herding. Dens
[versjonsnotater](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
sier at den «ikke legger til noen ny protokollrevisjon: `2026-07-28` forblir den nyeste versjonen
som SDK-et forhandler om». Støtte for 2026-07-28 kom i
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
og den utgivelsen angir innstillingen som må kontrolleres:

> Den strømmebaserte HTTP-transporten godtar forespørsler med protokollversjonen
> `2026-07-28` bare når `StreamableHTTPOptions.Stateless = true`. Hvis du vil
> eksponere den nye protokollen over HTTP, angir du `Stateless = true`; hvis du vil
> beholde tilstandsbevisste økter, vil klientene dine forhandle seg ned til `2025-11-25`.

Feltet er `Stateless bool` på `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 i v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Kommentaren knytter det til tilstandsløs MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). I
tilstandsløs modus godtar behandleren bare `POST`, og `GET` og `DELETE` får
`405 Method Not Allowed` (L157, L414-423).

**Hvorfor dette er viktig for dette laboratoriearbeidet.** En tilstandsbevisst Go-server får ikke en moderne
klient til å feile. Den svarer, og klienten ender på 2025-11-25. Python SDK 2.3.0 har til og med
en kommentar for dette tilfellet: en server som svarer `server/discover` men
ikke annonserer noen moderne versjon («go-sdk sin tilstandsbevisste standard gjør
dette») får den `initialize` reserveversjonen (`mcp/client/_probe.py` L104-111). Det er
den stille nedgraderingen som dette laboratoriearbeidets `require_modern()` kontroll fanger opp. Hvis du
migrerer en Go HTTP-server, angir du `Stateless = true` og kontrollerer et spor, ikke bare
byggingen.

## Ruby 1.13.0: en abonnementsbuss for mer enn én prosess

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
legger til en pluggbar abonnementsbuss
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problemet
den løser, handler om skalering: en `subscriptions/listen` strøm lever i
prosessen som godtok den, så en endring publisert av en annen arbeider eller
replika nådde den aldri. PR-en kaller dette «det siste gjenværende stykket av
tilstand på tvers av prosesser i den moderne livssyklusen».

- Gi den strømmebaserte HTTP-transporten en buss med `subscription_bus:`
  nøkkelordet
  ([`streamable_http_transport.rb` L262 i v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Den må svare på `publish` og `subscribe`, ellers utløser transporten
  `ArgumentError` (L380-382).
- Standardinnstillingen `MCP::Server::SubscriptionBus` er prosessintern
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Den [abonnementsveiledningen](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  skisserer en Redis-basert buss. SDK-et leveres ikke med noen broker-adapter.

**Sammenlign med Python.** Den
[leksjonen om abonnementer](../../19-subscriptions/README.md) bruker Pythons
`InMemorySubscriptionBus` og bemerker at replikaer bak en lastbalanserer trenger
en `SubscriptionBus` støttet av en delt publiserings-/abonnementstjeneste. Ruby-PR-en
sier at den overfører det samme grensesnittet som Pythons `SubscriptionBus` og TypeScripts
`ServerEventBus`. Designspørsmålet er det samme i alle tre: hvilken
prosess holder strømmen, og hvordan når en endring gjort et annet sted fram til den?

## Nivåer er ingen løfter om funksjoner

På [SDK-listen](https://modelcontextprotocol.io/docs/sdk), er Go og Ruby
begge Tier 1. Siden om [SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers)
sier at protokollutvidelser som Tasks «ikke er påkrevd for noe nivå». Sjekk
versjonsnotatene for hver utgivelse for funksjonen du trenger.

Gå tilbake til [leksjonsoversikten](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->