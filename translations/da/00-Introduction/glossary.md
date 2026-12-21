# MCP-ordliste

Brug denne ordliste, når et begreb er ukendt, og vend derefter tilbage til
[studievejledningen](../study_guide.md) eller [introduktionen](./README.md).
Definitionerne beskriver MCP, ikke brugergrænsefladen i en bestemt værtsapplikation.
De sidste tre poster er navne på Microsoft Foundry-produkter og et kursusmønster.

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Protokolreferencerne nedenfor blev kontrolleret den 3. december 2026.

## Find et begreb

[MCP](#model-context-protocol-mcp), [Vært](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Værktøj](#tool), [Ressource](#resource), [Prompt](#prompt),
[Kontekst](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Skema](#schema), [SDK](#software-development-kit-sdk),
[Opdagelse](#discovery), [Funktion](#capability),
[Anmodningsmetadata](#request-metadata), [Resultattype](#result-type),
[Tilstandsløs](#stateless), [Indhentning af input](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Udvidelse](#extension),
[Opgave](#task), [Godkendelse](#authentication),
[Autorisation](#authorization), [OAuth](#oauth), [Token](#access-token),
[Omfang](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Prompt-injektion](#prompt-injection), [Værktøjsannotering](#tool-annotation),
[Sideinddeling](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Rødder](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-bro](#mcp-bridge)

## Model Context Protocol (MCP)

En åben protokol til udveksling af kontekst og aktivering af funktioner mellem
applikationer og servere. MCP standardiserer grænsen mellem klient og/server, ikke
det API, der bruges til at kalde en model. Begynd med [introduktionen](./README.md).

## Vært

Applikationen, der koordinerer brugergrænsefladen, modeladgangen, tilladelserne
og MCP-klienterne. En editor kan for eksempel være en vært. Værten afgør, om
et værktøjskald foreslået af modellen skal sendes; modellen er ikke selv MCP-klienten.

## Klient

En protokolkomponent, som en vært opretter for at kommunikere med én MCP-server.
En vært kan administrere flere klienter, der hver er knyttet til en forskellig server.
Læs om forskellen i [grundlæggende begreber](../01-CoreConcepts/README.md).

## Server

En lokal proces eller ekstern tjeneste, der stiller MCP-funktioner til rådighed, f.eks. værktøjer,
ressourcer og prompts. En lommeregnerserver kan tilbyde et `add` værktøj uden
at køre en LLM. Prøv [den første server](../03-GettingStarted/01-first-server/README.md).

## Stor sprogmodel (LLM)

En model, der behandler og genererer sprog. En applikation kan give en LLM
beskrivelser af værktøjer og bede den foreslå kald. Applikationen styrer stadig
udførelsen og hvilke resultater der deles med modellen.

## Agent

Et applikationsforløb, der bruger en model til at vælge handlinger, der fører mod et mål.
En agent kan bruge MCP-værktøjer, men MCP definerer ikke dens planlægningsforløb eller
giver den automatisk tilladelse til at handle.

## Værktøj

En navngiven handling, som en klient kan kalde med strukturerede argumenter, f.eks.
`add(a, b)` eller en dokumentsøgning. Værktøjer kan have sideeffekter. Et inputskema
beskriver gyldige argumenter; det giver ikke tilladelse til at udføre dem.

## Ressource

Data, som en server stiller til rådighed via en URI, f.eks. et dokument eller et databaseskema.
En ressourceskabelon beskriver en gruppe URI'er med parametre. Kendskab til en
ressource-URI giver ikke adgang til dens indhold.

## Prompt

Ved almindelig brug af AI: input eller instruktioner, der gives til en model. En **MCP-prompt**
er en genbrugelig meddelelsesskabelon, som serveren stiller til rådighed, og som en klient kan hente,
eventuelt med argumenter. At hente en prompt kalder ikke i sig selv en model.
Sammenlign [værktøjer, ressourcer og prompts](../04-PracticalImplementation/README.md).

## Kontekst

Information, der gives for at hjælpe en model eller applikation med at udføre en opgave, f.eks. et
dokumentuddrag eller et værktøjsresultat. Kontekst er ikke automatisk troværdig og
tilsidesætter ikke tilladelser. Udforsk
[eksplicit kontekst](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mekanismen, der overfører protokolmeddelelser. MCP definerer bindinger for stdio og Streamable
HTTP; begge bruger den samme semantik for kernemeddelelser. Se den officielle
[transportoversigt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardinput og standardoutput, der bruges til at udveksle meddelelser med en
underproces, som klienten starter. Send diagnostiske logfiler til standardfejl (`stderr`),
og ikke til protokollens standardoutput (`stdout`). Prøv
[stdio-lektionen](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Den almindelige HTTP-transport til MCP. Hver meddelelse er en HTTP POST til et MCP-
slutpunkt; et svar kan være JSON eller en SSE-strøm, der er knyttet til anmodningen. Den
kræver ikke en MCP-protokolsession. Prøv
[HTTP-streaming](../03-GettingStarted/06-http-streaming/README.md).

## Server-Sent Events (SSE)

Et HTTP-svarformat til streaming af hændelser fra en server. Streamable HTTP
kan bruge SSE-indramning; det er ikke det samme som den forældede HTTP+SSE-transport.
Et SSE-svar beviser ikke, at en model streamer genereret tekst.

## JSON-RPC

Et struktureret meddelelsesformat til anmodninger, svar, fejl og notifikationer.
MCP bruger JSON-RPC 2.0. En anmodning har et id, så svaret kan matches; en
notifikation beder ikke om et svar.

## Skema

En maskinlæsbar beskrivelse af en datastruktur. Værktøjers inputskemaer bruger
JSON Schema til at beskrive argumenter, f.eks. obligatoriske egenskaber og taltyper.
Validering kontrollerer strukturen, ikke om en handling er autoriseret.

## Softwareudviklingssæt (SDK)

Et bibliotek og tilhørende værktøjer til implementering af en klient eller server i et
programmeringssprog. SDK-pakkeversioner og revisioner af MCP-specifikationen
er forskellige identifikatorer. Kontrollér eksemplets afhængigheder og understøttede
protokolrevision separat i [Kom godt i gang](../03-GettingStarted/README.md).

## Opdagelse

At finde de versioner og funktioner, som en server annoncerer via
`server/discover`. Opdagelse er ikke godkendelse, og annonceret understøttelse er ikke
en tilladelse til at kalde et værktøj. Se
[serveropdagelse](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Funktion

En erklæring om, at en klient eller server understøtter en funktion. Klienter angiver deres
funktioner i hver anmodning; servere annoncerer deres via opdagelse.
En valgfri funktion kræver relevant understøttelse på begge sider.
Se den officielle [arkitektur](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Anmodningsmetadata

Protokoloplysninger, der sendes i en anmodnings `_meta` felter, herunder dens
version og klientfunktioner. Streamable HTTP afspejler også udvalgte felter
i headere. Metadata beviser ikke den kaldendes identitet.

## Resultattype

Det `resultType` felt, der angiver typen af et vellykket protokolresultat,
f.eks. `complete` eller `input_required`. En JSON-RPC-fejl er et separat fejl
svar, ikke et vellykket resultat. Læs mere i
[lektionen om protokolfunktioner](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tilstandsløs

Hver protokolanmodning er selvstændig i stedet for at afhænge af et tidligere
initialiseringshåndtryk eller en protokolsession. Applikationer kan stadig administrere
tilstand eksplicit, f.eks. via autoriserede handles. Tilstandsløs betyder ikke, at enhver
handling kan gentages eller uden risiko forsøges igen.

## Indhentning af input

En måde, hvorpå en server kan anmode om yderligere brugerinput som del af et svar.
Værten viser anmodningen og indsamler godkendt input. I den aktuelle
protokol bruger dette MRTR-mønsteret, ikke et uopfordret server-callback.

## Anmodninger med flere rundrejser (MRTR)

Et mønster, hvor en server returnerer `input_required`, klienten indhenter det
anmodede input, og klienten prøver handlingen igen med inputsvar
og en uigennemsigtig anmodningstilstand. Den nye anmodning skal stadig autoriseres.
Se den officielle [MRTR-definition](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Udvidelse

En tilvalgsudvidelse af MCP, der kræver eksplicit understøttelse af funktionen.
Udvidelser er ikke automatisk tilgængelige i alle værter eller servere.
Eksempler omfatter Tasks og MCP Apps; se
[oversigten over specifikationen](https://modelcontextprotocol.io/specification/2026-07-28).

## Opgave

I den valgfrie Tasks-udvidelse: en langvarig handling, der repræsenteres af et
handle, som en klient kan bruge til at kontrollere status og hente resultatet.
Dette er ikke det samme som et almindeligt værktøjskald eller en kursusøvelse.
Læs [grundlæggende begreber](../01-CoreConcepts/README.md) før du bruger udvidelsen.

## Godkendelse

At fastslå, hvem eller hvad der foretager en anmodning. Validering af en legitimationsoplysning
kan f.eks. fastslå den kaldendes identitet. Dette er forskelligt fra at afgøre, hvilken
bestemt handling identiteten må udføre.

## Autorisation

At afgøre, hvad en godkendt kaldende har adgang til eller må gøre. Anvend den på hver
handling og anmodede ressource, ikke kun ved forbindelsestidspunktet.
Begynd med [MCP-sikkerhed](../02-Security/README.md).

## OAuth

Et rammeværk til delegeret adgang ved hjælp af adgangstokener. I MCP's HTTP-
autoriseringsflow er MCP-serveren en beskyttet ressourceserver, og MCP-
klienten henter tokener fra en autorisationsserver. OAuth alene er ikke en protokol til
brugerlogin; OpenID Connect tilføjer et identitetslag.
Se [MCP-autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [OAuth-øvelsen](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Adgangstoken

En legitimationsoplysning, der præsenteres for en beskyttet tjeneste. En server skal validere
tokenet, herunder dets udsteder, tilsigtede målgruppe, udløbstidspunkt og relevante
tilladelser. Log aldrig tokener, og videresend ikke et token, der er beregnet til én tjeneste, til
en anden tjeneste som en genvej.

## Omfang

En navngiven tilladelse, der anmodes om eller gives via et autoriseringsflow.
Et omfang begrænser adgangen; det erstatter ikke kontrol af de konkrete data eller
handlingen. Anmod kun om de nødvendige tilladelser.

## Bevisnøgle til kodeudveksling (PKCE)

En OAuth-beskyttelse, der knytter en udveksling af en autorisationskode til en
hemmelighed, som klienten genererer, kaldet en kodeverifikator. Autorisationsanmodningen sender
en afledt udfordring; tokenanmodningen beviser kendskab til verifikatoren.
MCP-autorisation bruger S256-udfordringsmetoden.

## JSON Web Token (JWT)

Et format til repræsentation af claims, der ofte bruges til adgangstokener. Et signeret JWT
er ikke troværdigt, blot fordi det kan afkodes: Kontrollér dets signatur, udsteder,
målgruppe, udløbstidspunkt og relevante tilladelser, før du accepterer det.
Se [enkel godkendelse](../03-GettingStarted/11-simple-auth/README.md).

## Client ID-metadata-dokument (CIMD)

Et OAuth-klientmetadata-dokument, der hentes ved hjælp af en HTTPS-URL som klient-id.
Autorisationsserveren validerer dokumentet og dets registrerede omdirigerings
placeringer. Dokumentet beskriver en klient; det giver ikke adgang til data.
Se [MCP-autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamisk klientregistrering (DCR)

En OAuth-mekanisme til programmatisk registrering af en klient. DCR er forældet
i MCP 2026-07-28; nye integrationer bør bruge Client ID Metadata Documents
eller forhåndsregistrering efter behov. Den
[sammenlignende eksempel](../02-Security/samples/cimd-dcr-auth/README.md)
beholder en ældre løsning til læring, ikke som standard for nyt arbejde.

## Prompt-injektion

Ikke-betroet indhold, der forsøger at aflede en model eller applikation fra
dens tilsigtede instruktioner. En hentet side eller et værktøjsresultat kan indeholde sådant
indhold. Behandl ekstern tekst som data, og håndhæv tilladelser uden for modellen.
Udforsk [sikkerhedskontroller](../02-Security/mcp-security-controls.md).

## Værktøjsannotering

Metadatahint om et værktøj, f.eks. `readOnlyHint`, `destructiveHint`, eller
`idempotentHint`. Hint hjælper en klient med at forklare eller håndtere kald; de er ikke
sikkerhedshåndhævelse eller bevis på, at et værktøj er sikkert.

## Sideinddeling

At returnere en afgrænset del af en liste med en cursor til den efterfølgende side.
Det begrænser svarstørrelsen og lader klienter hente resten efter behov.
Prøv [sideinddeling](../04-PracticalImplementation/pagination/README.md).

## Hentningsforstærket generering (RAG)

Et applikationsmønster, der henter relevant information og giver den til
en model, før den genererer et svar. MCP kan eksponere hentningsværktøjer eller data,
men det definerer eller garanterer ikke kvaliteten af en RAG-pipeline.
Udforsk [database- og RAG-laboratorierne](../11-MCPServerHandsOnLabs/README.md).

## Indlejring

En numerisk repræsentation af indhold, der bruges til operationer såsom ligheds-
søgning. Lighed er ikke et bevis på korrekthed eller tilladelse til at få adgang til et resultat.
Prøv [semantisk søgning](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

En udfaset MCP-funktion til at beskrive relevante filsystemplaceringer.
Roots var kun til information, ikke en grænse for adgangskontrol. Ved nyt arbejde skal du videregive
godkendte stier via værktøjsargumenter, ressource-URI'er eller serverkonfiguration,
og håndhæve adgang uafhængigt.

## Sampling

En udfaset MCP-funktion, hvor en server kunne anmode en klient om modelgenerering
fra en klient. Det betyder ikke, at almindelig modelgenerering er udfaset.
Til nye integrationer på serversiden skal du bruge en eksplicit autoriseret modeludbyder-
API; se [direkte generering via udbyder](../05-AdvancedTopics/mcp-sampling/README.md).
Det officielle [register over udfasninger](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
skelner mellem udfasede funktioner og fjernede funktioner.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code: en udvidelse til at bygge
og teste agenter, modeller og MCP-servere i din editor. Det er et
udviklingsværktøj, ikke et MCP-slutpunkt, selvom det kan generere skeletkode
til en [Foundry Toolbox](#foundry-toolbox)Det er ikke en [MCP-bro](#mcp-bridge).
Prøv [lektionen om Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
eller læs [introduktionen til Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Et administreret MCP-slutpunkt i et Microsoft Foundry-projekt. Det giver agenter ét
slutpunkt til mange værktøjer, såsom MCP-servere, OpenAPI, A2A og websøgning,
og kræver Azure (betalte ressourcer)Et værktøj markeret `require_approval=always`
blokerer ikke `tools/call`; agentens kode skal først spørge brugeren.
Kompatibilitet med MCP 2026-07-28 er ikke blevet testet
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Sammenlign [Foundry Toolkit](#foundry-toolkit) og [MCP-bro](#mcp-bridge), eller
læs [introduktionen til Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-bro

I dette kursus betyder det værtskode, der stiller værktøjerne fra en MCP-server til rådighed for en Foundry-agent
som funktionsværktøjer. Værten kontrollerer en tilladelsesliste, beder dig godkende hvert
kald, kører det med en MCP-klient og returnerer resultatet. Det er et kursus-
mønster, ikke et Microsoft-produkt, og adskiller sig fra
[Foundry Toolbox](#foundry-toolbox) og [Foundry Toolkit](#foundry-toolkit).
Se [lektion 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
og [funktionskald i Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Fortsæt med at lære

Vend tilbage til [læringsforløbet i fem trin](../study_guide.md#five-stage-learning-path)
eller [grundlæggende begreber](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->