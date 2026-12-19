# MCP-verktøy

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Siste trinn: Gå videre

**Forrige:** [MCP-database- og RAG-laboratorier](../11-MCPServerHandsOnLabs/README.md)

**Nivå:** Middels. **Tid:** 20–40 minutter til å utforske denne oversikten og
ressursene, utenom installasjon, nedlastinger og klargjøring av skytjenester.

Bruk dette valgfrie siste trinnet etter database- og RAG-laboratoriene for å koble MCP
servere til et vertsprogram:
programmet som gjør serververktøy tilgjengelige for en AI-agent. Du trenger ikke
en Azure-distribusjon eller en database som kjører for øvelsene her.

Du bør allerede forstå klienter, servere, verktøy og trygg bruk av verktøy fra
[grunnleggende konsepter](../01-CoreConcepts/README.md) og
[sikkerhet](../02-Security/README.md). Hvis noen av disse begrepene er ukjente,
bør du gå gjennom disse modulene først.

## Velg neste steg

1. Følg veiledningen [Bruke MCP-servere i GitHub Copilot-appen](./01-copilot-app/README.md)
   for å koble til en offentlig dokumentasjonsserver og en lokal kalkulator, og undersøk deretter
   et faktisk verktøyresultat. Gjennomgangen tar 45–90 minutter, utenom oppsett.
2. Sammenlign oppførselen til verten og serveren med den gjeldende spesifikasjonen. Et
   vellykket verktøykall alene beviser ikke hvilken protokollversjon som ble brukt.
3. Bruk ressursene nedenfor for å utforske en server som er relevant for arbeidet ditt. Gå gjennom
   utgiveren, tillatelsene og sikkerhetsveiledningen før du kobler den til.

## Sjekk hva du har forstått

Før du fortsetter, forklar forskjellen mellom et AI-svar og et verktøyresultat.
Et svar kan bli generert uten at en server kalles opp; et verktøyresultat
viser et serverkall og dataene det returnerte.

## Offisielle MCP-ressurser

- 📘 [MCP-dokumentasjon](https://modelcontextprotocol.io/) –
  Detaljerte veiledninger og brukerhåndbøker
- 📜 [MCP-spesifikasjon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokollarkitektur og tekniske referanser
- 🧑‍💻 [MCP-organisasjonen på GitHub](https://github.com/modelcontextprotocol) –
  Åpen kildekode-SDK-er, verktøy og kodeeksempler
- 🌐 [MCP-fellesskapet](https://modelcontextprotocol.io/community/communication) –
  Delta i diskusjoner og bidra til fellesskapet
- 🔒 [MCP-sikkerhetsveiledning for Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Beste praksis for sikkerhet og risikoreduserende tiltak

## Fellesskap og støtte

### Få hjelp

- **Azure AI Discord**: [Bli med for å få støtte fra eksperter](https://discord.com/invite/ByRwuEEgH4)
- **MCP-fellesskapet**: [Bli med i bredere MCP-diskusjoner](https://modelcontextprotocol.io/community/communication)

## Fullfør reisen

Etter gjennomgangen velger du en oppgave du vil forbedre med MCP, og identifiserer
hvilke verktøy og data som er minimum nødvendig. Gå gjennom tillatelsene før du kobler til
en server. Gå tilbake til [kursets startside](../README.md) for å gå gjennom et emne på nytt eller
dele det du har lært med fellesskapet ovenfor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->