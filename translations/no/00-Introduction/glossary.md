# MCP-ordliste

Bruk denne ordlisten når et begrep er ukjent, og gå deretter tilbake til
[studieveiledningen](../study_guide.md) eller [introduksjonen](./README.md).
Definisjonene beskriver MCP, ikke grensesnittet til én bestemt vertsapp.
De tre siste oppføringene viser til Microsoft Foundry-produkter og et kursmønster.

Denne leksjonen gjelder [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Protokollreferansene nedenfor ble kontrollert 3. desember 2026.

## Finn et begrep

[MCP](#model-context-protocol-mcp), [Vert](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Verktøy](#tool), [Ressurs](#resource), [Ledetekst](#prompt),
[Kontekst](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Skjema](#schema), [SDK](#software-development-kit-sdk),
[Oppdagelse](#discovery), [Funksjonalitet](#capability),
[Forespørselsmetadata](#request-metadata), [Resultattype](#result-type),
[Tilstandsløs](#stateless), [Innhenting av brukerinput](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Utvidelse](#extension),
[Oppgave](#task), [Autentisering](#authentication),
[Autorisasjon](#authorization), [OAuth](#oauth), [Token](#access-token),
[Omfang](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Ledetekstinjeksjon](#prompt-injection), [Verktøyannotasjon](#tool-annotation),
[Paginering](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Røtter](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-bro](#mcp-bridge)

## Model Context Protocol (MCP)

En åpen protokoll for utveksling av kontekst og bruk av funksjonalitet mellom
applikasjoner og servere. MCP standardiserer grensen mellom klient og/server, ikke
API-et som brukes til å kalle en modell. Begynn med [introduksjonen](./README.md).

## Vert

Applikasjonen som koordinerer brukergrensesnittet, modelltilgangen, tillatelsene
og MCP-klientene. En editor kan for eksempel være en vert. Verten avgjør om
et verktøykall foreslått av modellen skal sendes; modellen er ikke selv MCP-klienten.

## Klient

En protokollkomponent som opprettes av en vert for å kommunisere med én MCP-server.
En vert kan administrere flere klienter, som hver er knyttet til en egen server.
Lær forskjellen i [grunnleggende konsepter](../01-CoreConcepts/README.md).

## Server

En lokal prosess eller ekstern tjeneste som tilbyr MCP-funksjonalitet, for eksempel verktøy,
ressurser og ledetekster. En kalkulatorsserver kan tilby et `add` verktøy uten å
kjøre en LLM. Prøv [den første serveren](../03-GettingStarted/01-first-server/README.md).

## Stor språkmodell (LLM)

En modell som behandler og genererer språk. En applikasjon kan gi en LLM
verktøybeskrivelser og be den foreslå kall. Applikasjonen styrer fortsatt
kjøringen og hvilke resultater som deles med modellen.

## Agent

En arbeidsflyt i en applikasjon som bruker en modell til å velge handlinger for å nå et mål.
En agent kan bruke MCP-verktøy, men MCP definerer ikke planleggingssløyfen eller
gir den automatisk tillatelse til å handle.

## Verktøy

En navngitt operasjon som en klient kan kalle med strukturerte argumenter, for eksempel
`add(a, b)` eller et dokumentsøk. Verktøy kan ha bivirkninger. Et inndataskjema
beskriver gyldige argumenter; det fastslår ikke at det er tillatt å utføre dem.

## Ressurs

Data som en server eksponerer via en URI, for eksempel et dokument eller et databaseskjema.
En ressursmal beskriver en gruppe URI-er med parametere. Det å kjenne til en
ressurs-URI gir ikke tilgang til innholdet.

## Ledetekst

I vanlig AI-bruk: inndata eller instruksjoner som gis til en modell. En **MCP-ledetekst**
er en gjenbrukbar meldingsmal som tilbys av en server, og som en klient kan hente,
eventuelt med argumenter. Å hente en ledetekst kaller ikke i seg selv en modell.
Sammenlign [verktøy, ressurser og ledetekster](../04-PracticalImplementation/README.md).

## Kontekst

Informasjon som gis for å hjelpe en modell eller applikasjon med å utføre en oppgave, for eksempel et
utdrag fra et dokument eller et verktøyresultat. Kontekst er ikke automatisk pålitelig og
overstyrer ikke tillatelser. Utforsk
[eksplisitt kontekst](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mekanismen som overfører protokollmeldinger. MCP definerer bindinger for stdio og Streamable
HTTP; begge bruker samme grunnleggende meldingssemantikk. Se den offisielle
[oversikten over transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standard input og standard output, brukt til å utveksle meldinger med en
underprosess startet av klienten. Send diagnostikklogger til standard error, (`stderr`),
ikke til protokollens standard output (`stdout`). Prøv
[stdio-leksjonen](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Standard HTTP-transport for MCP. Hver melding er en HTTP POST til et MCP-
endepunkt; et svar kan være JSON eller en SSE-strøm knyttet til forespørselen. Det
krever ikke en MCP-protokolløkt. Prøv
[HTTP-strømming](../03-GettingStarted/06-http-streaming/README.md).

## Server-sendte hendelser (SSE)

Et HTTP-svarformat for strømming av hendelser fra en server. Streamable HTTP
kan bruke SSE-innramming; det er ikke det samme som den utdaterte HTTP+SSE-transporten.
Et SSE-svar beviser ikke at en modell strømmer generert tekst.

## JSON-RPC

Et strukturert meldingsformat for forespørsler, svar, feil og varsler.
MCP bruker JSON-RPC 2.0. En forespørsel har en ID, slik at svaret kan knyttes til den; et
varsel ber ikke om et svar.

## Skjema

En maskinlesbar beskrivelse av en datastruktur. Skjemaer for verktøyinndata bruker
JSON Schema til å beskrive argumenter, for eksempel obligatoriske egenskaper og talltyper.
Validering kontrollerer strukturen, ikke om en operasjon er autorisert.

## Programvareutviklingssett (SDK)

Et bibliotek og tilhørende verktøy for å implementere en klient eller server i et
programmeringsspråk. SDK-pakkeversjoner og revisjoner av MCP-spesifikasjonen
er ulike identifikatorer. Kontroller eksempelets avhengigheter og støttede
protokollrevisjon separat i [Kom i gang](../03-GettingStarted/README.md).

## Oppdagelse

Finne versjonene og funksjonaliteten en server oppgir at den støtter, via
`server/discover`. Oppdagelse er ikke autentisering, og oppgitt støtte er ikke
tillatelse til å kalle et verktøy. Se
[serveroppdagelse](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Funksjonalitet

En erklæring om at en klient eller server støtter en funksjon. Klienter oppgir sin
funksjonalitet i hver forespørsel; servere annonserer sin via oppdagelse.
En valgfri funksjon krever relevant støtte på begge sider.
Se den offisielle [arkitekturen](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Forespørselsmetadata

Protokollinformasjon som sendes med i en forespørsels `_meta` felter, inkludert dens
versjon og klientfunksjonalitet. Streamable HTTP gjenspeiler også utvalgte felter
i headere. Metadata er ikke bevis på innringerens identitet.

## Resultattype

Feltet `resultType` som angir typen vellykket protokollresultat,
for eksempel `complete` eller `input_required`. En JSON-RPC-feil er en separat feil
respons, ikke et vellykket resultat. Les mer i
[leksjonen om protokollfunksjoner](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tilstandsløs

Hver protokollforespørsel er selvstendig og er ikke avhengig av et tidligere
initialiseringshåndtrykk eller en protokolløkt. Applikasjoner kan fortsatt håndtere
tilstand eksplisitt, for eksempel via autoriserte håndtak. Tilstandsløs betyr ikke
at alle operasjoner kan gjentas eller trygt prøves på nytt.

## Innhenting av brukerinput

En måte for en server å be om ytterligere brukerinndata som del av et svar.
Verten viser forespørselen og samler inn godkjente inndata. I den gjeldende
protokollen brukes MRTR-mønsteret, ikke et uoppfordret tilbakeringingskall fra serveren.

## Forespørsler med flere rundreiser (MRTR)

Et mønster der en server returnerer `input_required`, klienten innhenter den
forespurte inndataen, og klienten prøver operasjonen på nytt med inndatasvar
og ugjennomsiktig forespørselstilstand. Den nye forespørselen må fortsatt autoriseres.
Se den offisielle [MRTR-definisjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Utvidelse

Et tillegg til MCP som krever uttrykkelig støtte gjennom funksjonalitetserklæringer.
Utvidelser er ikke automatisk tilgjengelige i alle verter eller servere.
Eksempler omfatter Tasks og MCP Apps; se
[spesifikasjonsoversikten](https://modelcontextprotocol.io/specification/2026-07-28).

## Oppgave

I den valgfrie Tasks-utvidelsen: en langvarig operasjon representert ved et
håndtak som en klient kan bruke til å kontrollere fremdriften og hente resultatet.
Dette er ikke det samme som et vanlig verktøykall eller en kursoppgave.
Les [grunnleggende konsepter](../01-CoreConcepts/README.md) før du bruker utvidelsen.

## Autentisering

Å fastslå hvem eller hva som sender en forespørsel. Validering av en legitimasjon kan for eksempel
fastslå innringerens identitet. Dette er forskjellig fra å avgjøre hvilke
bestemte operasjoner denne identiteten kan utføre.

## Autorisasjon

Å avgjøre hva en autentisert innringer har tilgang til eller kan gjøre. Bruk dette på hver
operasjon og forespurte ressurs, ikke bare ved tilkobling.
Begynn med [MCP-sikkerhet](../02-Security/README.md).

## OAuth

Et rammeverk for delegert tilgang ved bruk av tilgangstokener. I MCPs HTTP-
autorisasjonsflyt er MCP-serveren en beskyttet ressursserver, og MCP-
klienten henter tokener fra en autorisasjonsserver. OAuth alene er ikke en protokoll for
innlogging; OpenID Connect legger til et identitetslag.
Se [MCP-autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [OAuth-øvelsen](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Tilgangstoken

En legitimasjon som presenteres for en beskyttet tjeneste. En server må validere
tokenet, inkludert utsteder, tiltenkt målgruppe, utløpstidspunkt og gjeldende
tillatelser. Logg aldri tokener, og videresend aldri et token som er ment for én tjeneste til
en annen tjeneste som en snarvei.

## Omfang

En navngitt tillatelse som forespørres eller gis gjennom en autorisasjonsflyt.
Et omfang begrenser tilgangen; det erstatter ikke kontroller av bestemte data eller
operasjoner. Be bare om nødvendige tillatelser.

## Bevisnøkkel for kodeutveksling (PKCE)

En OAuth-beskyttelse som knytter en utveksling av autorisasjonskode til en
klientgenerert hemmelighet kalt en kodeverifikator. Autorisasjonsforespørselen sender
en avledet utfordring; tokenforespørselen beviser kjennskap til verifikatoren.
MCP-autorisasjon bruker S256-utfordringsmetoden.

## JSON Web Token (JWT)

Et format for representasjon av krav, ofte brukt for tilgangstokener. En signert JWT
er ikke pålitelig bare fordi den kan dekodes: Kontroller signaturen, utstederen,
målgruppen, utløpstidspunktet og gjeldende tillatelser før den godtas.
Se [enkel autentisering](../03-GettingStarted/11-simple-auth/README.md).

## Klient-ID-metadatadokument (CIMD)

Et OAuth-klientmetadatadokument som hentes via en HTTPS-URL brukt som klient-ID.
Autorisasjonsserveren validerer dokumentet og dets registrerte omdirigeringsadresser.
Dokumentet beskriver en klient; det gir ikke tilgang til data.
Se [MCP-autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamisk klientregistrering (DCR)

En OAuth-mekanisme for programmatisk registrering av en klient. DCR er avviklet
i MCP 2026-07-28; nye integrasjoner bør bruke klient-ID-metadatadokumenter
eller forhåndsregistrering etter behov. Eksempelet for
[sammenligning](../02-Security/samples/cimd-dcr-auth/README.md)
beholder en eldre løsning for læringsformål, ikke som standard for nytt arbeid.

## Ledetekstinjeksjon

Ikke-betrodd innhold som forsøker å lede en modell eller applikasjon bort fra
de tiltenkte instruksjonene. En hentet side eller et verktøyresultat kan inneholde slikt
innhold. Behandle ekstern tekst som data, og håndhev tillatelser utenfor modellen.
Utforsk [sikkerhetskontroller](../02-Security/mcp-security-controls.md).

## Verktøyannotasjon

Metadatahint om et verktøy, for eksempel `readOnlyHint`, `destructiveHint`, eller
`idempotentHint`. Hint hjelper en klient med å forklare eller håndtere kall; de er ikke
sikkerhetshåndheving eller bevis på at et verktøy er trygt.

## Paginering

Å returnere en avgrenset del av en liste med en markør for neste side.
Dette begrenser svarstørrelsen og lar klienter hente resten på en kontrollert måte.
Prøv [paginering](../04-PracticalImplementation/pagination/README.md).

## Hentingstilleggsgenerering (RAG)

Et applikasjonsmønster som henter relevant informasjon og gir den til
en modell før den genererer et svar. MCP kan eksponere verktøy eller data for informasjonsinnhenting,
men definerer eller garanterer ikke kvaliteten på en RAG-pipeline.
Utforsk [database- og RAG-laboratoriene](../11-MCPServerHandsOnLabs/README.md).

## Vektorrepresentasjon

En numerisk representasjon av innhold som brukes til operasjoner som likhetssøk.
Likhet er ikke et bevis på at et resultat er korrekt eller at du har tillatelse til å få tilgang til det.
Prøv [semantisk søk](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

En avviklet MCP-funksjon for å beskrive relevante filsystemplasseringer.
Roots var informative, ikke en grense for tilgangskontroll. For nytt arbeid bør du sende
godkjente baner via verktøyargumenter, ressurs-URI-er eller serverkonfigurasjon,
og håndheve tilgang uavhengig.

## Sampling

En avviklet MCP-funksjon der en server kunne be en klient om å generere
tekst fra en modell. Det betyr ikke at vanlig modellgenerering er avviklet.
For nye integrasjoner på serversiden bør du bruke et uttrykkelig autorisert
API fra en modelltilbyder; se [direkte generering fra en tilbyder](../05-AdvancedTopics/mcp-sampling/README.md).
Det offisielle [registeret over avviklinger](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
skiller mellom avviklede funksjoner og funksjoner som er fjernet.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code: en utvidelse for å bygge
og teste agenter, modeller og MCP-servere i redigeringsprogrammet. Det er et
utviklingsverktøy, ikke et MCP-endepunkt, selv om det kan opprette startkode
for en [Foundry Toolbox](#foundry-toolbox). Det er ikke en [MCP-bro](#mcp-bridge).
Prøv [leksjonen om Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
eller les [oversikten i Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Et administrert MCP-endepunkt i et Microsoft Foundry-prosjekt. Det gir agenter ett
endepunkt for mange verktøy, for eksempel MCP-servere, OpenAPI, A2A og nettsøk,
og krever betalte (Azure-ressurser). Et verktøy merket `require_approval=always`
blokkerer ikke `tools/call`; agentens kode må be brukeren om tillatelse først.
Kompatibiliteten med MCP 2026-07-28 er ikke testet
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Sammenlign [Foundry Toolkit](#foundry-toolkit) og [MCP-bro](#mcp-bridge), eller
les [oversikten over Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-bro

I dette kurset er vertskode kode som tilbyr verktøyene fra en MCP-server til en Foundry-agent som funksjonsverktøy.
Verten kontrollerer en tillatelsesliste, ber deg godkjenne hvert kall,
kjører det med en MCP-klient og returnerer resultatet. Dette er et kursmønster,
ikke et Microsoft-produkt, og det skiller seg fra
[Foundry Toolbox](#foundry-toolbox) og [Foundry Toolkit](#foundry-toolkit).
Se [leksjon 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
og [funksjonskall i Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Fortsett læringen

Gå tilbake til [læringsløpet i fem trinn](../study_guide.md#five-stage-learning-path)
eller [kjernebegrepene](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->