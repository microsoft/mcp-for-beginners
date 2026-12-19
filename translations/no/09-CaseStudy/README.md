# MCP i praksis: eksempler fra virkeligheten

[![MCP i praksis: eksempler fra virkeligheten](../../../translated_images/no/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

Model Context Protocol (MCP) endrer hvordan AI-applikasjoner samhandler med data, verktøy og tjenester. Denne delen presenterer eksempler fra virkeligheten som viser praktisk bruk av MCP i ulike virksomhetsscenarioer.

## Oversikt

Denne delen viser konkrete eksempler på MCP-implementeringer og fremhever hvordan organisasjoner bruker protokollen til å løse komplekse forretningsutfordringer. Ved å se nærmere på disse eksemplene får du innsikt i MCPs allsidighet, skalerbarhet og praktiske fordeler i virkelige scenarioer.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Eksterne servere kan støtte en annen revisjon; kontroller kompatibiliteten
før du kobler til. Dokumentasjonseksemplet lokalt støtter målrevisjonen.

## Slik går du gjennom eksemplene

Etter [modul 8](../08-BestPractices/README.md), begynn med
[dokumentasjonseksemplet](./docs-mcp/README.md): den frakoblede øvelsen krever Python
men ingen skykonto. Velg deretter et eksempel som interesserer deg. De andre eksemplene
er primært designundersøkelser; de valgfrie arbeidsflytene i sanntid krever
eksterne tjenester og kan medføre kostnader.

| Eksempel | Dette får du øve på | Nivå og tid |
|---|---|---|
| [Henting av dokumentasjon](./docs-mcp/README.md) | Kjør en lokal klient og sammenlign frakoblede resultater med dokumentasjon i sanntid. | Middels, 45–90 minutter |
| [Reiseagenter](./travelagentsample.md) | Følg en forespørsel gjennom en applikasjon og MCP-verktøy. | Middels, 20–40 minutter |
| [Azure DevOps og YouTube](./UpdateADOItemsFromYT.md) | Utform en godkjent oppdatering med kontrollert revisjon. | Middels, 20–40 minutter |
| [API Management](./apimsample.md) | Eksponer en REST-operasjon som et verktøy, og vurder tilgangskontroller. | Middels, 20–40 minutter |
| [Publisering i sosiale medier](./publora-social-publishing.md) | Utform sikkerhetstiltak for et verktøy som endrer eksterne data. | Middels, 20–40 minutter |
| [GitHub MCP-katalog](#7-github-mcp-registry--accelerating-agentic-integration) | Vurder en integrasjon før du stoler på den. | Middels, 20–40 minutter |

Estimatene inkluderer ikke installasjon, nedlastinger, kontooppsett eller
klargjøring av skytjenester. Oversikten er ment for navigering, ikke som en ekstra tidsberegnet leksjon.
Før du begynner, fullfør de grunnleggende øvelsene for server og klient i
[modul 3](../03-GettingStarted/README.md) og gå gjennom
[sikkerhet](../02-Security/README.md). En MCP- *vert* er applikasjonen som
bruker en MCP-klient til å kommunisere med en server; et *verktøy* er en operasjon som
serveren eksponerer. Se [grunnleggende konsepter](../01-CoreConcepts/README.md) for en oppfriskning.

## Viktige læringsmål

Når du utforsker disse eksemplene, vil du:

- Forstå hvordan MCP kan brukes til å løse konkrete forretningsproblemer
- Lære om ulike integrasjonsmønstre og arkitektoniske tilnærminger
- Gjenkjenne anbefalte fremgangsmåter for implementering av MCP i virksomheter
- Få innsikt i utfordringene og løsningene man møter ved implementering i virkelige miljøer
- Identifisere muligheter for å bruke lignende mønstre i egne prosjekter

## Utvalgte eksempler

### 1. [Azure AI-reiseagenter – referanseimplementering](./travelagentsample.md)

Følg en reiseforspørsel gjennom en applikasjonsorkestrator og MCP-verktøy som
driftes uavhengig. Orkestratoren koordinerer agenter; MCP utgjør
grensen mellom klient og server for verktøyene.

### 2. [Oppdatere Azure DevOps-elementer med YouTube-data](./UpdateADOItemsFromYT.md)

Planlegg en godkjent oppdatering av et arbeidselement i Azure DevOps ved hjelp av et visningstall fra YouTube
Se gjennom kilden, antallet, tidsstempelet og elementets revisjon før du skriver noe.

### 3. [Henting av dokumentasjon i sanntid med MCP](./docs-mcp/README.md)

Kjør en Python-klient mot en lokal, kuratert dokumentasjonsserver. Du kan eventuelt
sammenligne resultatet med et direkte Microsoft Learn-søk ved hjelp av eksplisitt
bakoverkompatibilitet.

### 4. [Interaktiv generator for studieplaner med MCP](./docs-mcp/README.md)

I det samme dokumentasjonseksemplet angir du et emne og en varighet for å lage ukentlige
bolker basert på søkeresultater. Resultatet er ikke et LLM-generert svar eller en
verifisert pensumplan for sertifisering.

### 5. [Dokumentasjon i redigeringsprogrammet med MCP-server i VS Code](./docs-mcp/README.md)

Det samme dokumentasjonseksemplet inneholder en valgfri gjennomgang av VS Code. Konfigurer
den eksterne serveren, be om et skrivebeskyttet søk, og kontroller kildene.

### 6. [Opprettelse av APIM MCP-server](./apimsample.md)

Velg en API-operasjon som skal eksponeres som et verktøy, og vurder tilgangskontroller.
En valgfri gjennomgang bruker Azure API Management (APIM), som kan medføre kostnader.

### 7. [GitHub MCP Registry — raskere agentbasert integrasjon](https://github.com/mcp)

GitHub MCP-katalogen hjelper deg med å finne serverintegrasjoner.

#### Oversikt
Servere kobler applikasjoner til eksterne verktøy og data. En katalog kan hjelpe
deg med å finne kandidater, men fastslår ikke at de er trygge eller kompatible.

#### Problemstilling
Servere varierer når det gjelder utgiver, tillatelser, kvalitet og støttet protokollversjon.
En ukjent integrasjon bør vurderes før du kobler den til.

#### Løsningsarkitektur
Undersøk oppføringen, utgiverens kilde og konfigurasjonsinstruksjoner. Kontroller
forespurte tillatelser og kompatibilitet med klienten før du kobler til.

#### Mulige fordeler
Oppføringer kan gjøre konfigurasjonsdetaljer lettere å finne. De er utgangspunkt
for evaluering, ikke anbefalinger.

#### Strategisk verdi
Registrer versjonen og tillatelsene du har gjennomgått, slik at en annen person kan
gjenta evalueringen.

#### Prøv det: Vurder en oppføring

Åpne [GitHub MCP-katalogen](https://github.com/mcp), velg én oppføring,
og noter utgiveren, kodelageret til kilden, forespurte tillatelser og
dokumentert protokollversjon. Ikke installer den i denne øvelsen. Hvis noen av
disse opplysningene mangler, markerer du dem som ukjente og undersøker utgiverens
dokumentasjon før du kobler til. En katalogoppføring hjelper deg med å finne frem, men er ikke
bevis på at en server er trygg eller støtter en bestemt protokollrevisjon.

### 8. [Publisering i sosiale nettverk fra en agent](./publora-social-publishing.md)

Dette eksemplet utforsker en **ekstern MCP-server som kan skrive** – en server med verktøy
som kan utføre eksterne handlinger – ved å bruke publisering i sosiale medier som et gjennomarbeidet eksempel. Det
ser på et utkast, menneskelig godkjenning og planlegging uten å kreve et faktisk innlegg.

Vurder autorisering, menneskelig godkjenning, trygge nye forsøk og isolert testing.
Merknader om verktøy er veiledende, ikke håndheving av tillatelser.

## Konklusjon

Disse eksemplene viser ulike bruksområder for MCP: lese dokumentasjon, koble til
eksisterende API-er og koordinere arbeid som kan endre eksterne data. Bruk
mønstrene som utgangspunkt, ikke som sertifiseringer for produksjonsklarhet.
Bekreft den valgte protokollrevisjonen, SDK-en, leverandørens virkemåte og autoriseringen
i miljøet der du har tenkt å kjøre hver integrasjon.

## Flere ressurser

- [GitHub-kodelageret for Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP-verktøy](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP-verktøy](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP-server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — raskere agentbasert integrasjon](https://github.com/mcp)
- [MCP-eksempler fra fellesskapet](https://github.com/microsoft/mcp)

## Sjekk hva du har lært

Velg ett eksempel og forklar hvilken applikasjon som koordinerer arbeidet, hvilken
operasjon som er et MCP-verktøy, og hvilken tillatelse verktøyet trenger. For eksempel, i
dokumentasjonseksemplet kaller Python-klienten et skrivebeskyttet søkeverktøy;
serveren koordinerer ikke en studieplan.

## Hva er neste steg?

- Forrige: [Modul 8: Anbefalte fremgangsmåter](../08-BestPractices/README.md)
- Start: [Henting av dokumentasjon](./docs-mcp/README.md)
- Etter eksemplene: [Modul 5: Avanserte emner](../05-AdvancedTopics/README.md)
- Valgfri senere øvelse: [Modul 10: AI-arbeidsflyter](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->