# MCP-ordlista

Använd den här ordlistan om du stöter på ett obekant begrepp och gå sedan tillbaka till
[studiehandledningen](../study_guide.md) eller [introduktionen](./README.md).
Definitionerna beskriver MCP, inte gränssnittet i någon enskild värdapplikation.
De tre sista posterna är namn på Microsoft Foundry-produkter och ett kursmönster.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Protokollreferenserna nedan kontrollerades den 3 december 2026.

## Hitta ett begrepp

[MCP](#model-context-protocol-mcp), [Värd](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Verktyg](#tool), [Resurs](#resource), [Prompt](#prompt),
[Kontext](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Identifiering](#discovery), [Funktion](#capability),
[Begärans metadata](#request-metadata), [Resultattyp](#result-type),
[Tillståndslös](#stateless), [Begäran om indata](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Tillägg](#extension),
[Uppgift](#task), [Autentisering](#authentication),
[Auktorisering](#authorization), [OAuth](#oauth), [Token](#access-token),
[Omfång](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Promptinjektion](#prompt-injection), [Verktygsannotering](#tool-annotation),
[Sidindelning](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Inbäddning](#embedding), [Rötter](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-brygga](#mcp-bridge)

## Model Context Protocol (MCP)

Ett öppet protokoll för att utbyta kontext och anropa funktioner mellan
applikationer och servrar. MCP standardiserar gränsen mellan klient och/server, inte det
API som används för att anropa en modell. Börja med [introduktionen](./README.md).

## Värd

Applikationen som samordnar användargränssnittet, modellåtkomsten, behörigheterna
och MCP-klienterna. En redigerare kan till exempel vara en värd. Värden avgör om
ett verktygsanrop som föreslagits av en modell ska skickas; modellen är inte själv MCP-klienten.

## Klient

En protokollkomponent som en värd skapar för att kommunicera med en MCP-server.
En värd kan hantera flera klienter, som var och en är kopplad till en annan server.
Läs om skillnaden i [grundläggande begrepp](../01-CoreConcepts/README.md).

## Server

En lokal process eller fjärrtjänst som tillhandahåller MCP-funktioner, till exempel verktyg,
resurser och promptar. En kalkylatorsserver kan tillhandahålla ett `add` verktyg utan att
köra en LLM. Prova [den första servern](../03-GettingStarted/01-first-server/README.md).

## Stor språkmodell (LLM)

En modell som bearbetar och genererar språk. En applikation kan ge en LLM
verktygsbeskrivningar och be den föreslå anrop. Applikationen styr fortfarande
körningen och vilka resultat som delas med modellen.

## Agent

Ett arbetsflöde i en applikation som använder en modell för att hjälpa till att välja åtgärder för att nå ett mål.
En agent kan använda MCP-verktyg, men MCP definierar inte agentens planeringsloop och
ger den inte automatiskt behörighet att agera.

## Verktyg

En namngiven åtgärd som en klient kan anropa med strukturerade argument, till exempel
`add(a, b)` eller en dokumentsökning. Verktyg kan ha sidoeffekter. Ett indataschema
beskriver giltiga argument; det ger inte behörighet att köra dem.

## Resurs

Data som en server tillhandahåller via en URI, till exempel ett dokument eller ett databasschema.
En resursmall beskriver en grupp URI:er med parametrar. Att känna till en
resurs-URI ger inte åtkomst till dess innehåll.

## Prompt

Vid vanlig AI-användning: indata eller instruktioner som ges till en modell. En **MCP-prompt**
är en återanvändbar meddelandemall som tillhandahålls av en server och som en klient kan hämta,
eventuellt med argument. Att hämta en prompt anropar inte i sig en modell.
Jämför [verktyg, resurser och promptar](../04-PracticalImplementation/README.md).

## Kontext

Information som tillhandahålls för att hjälpa en modell eller applikation att utföra en uppgift, till exempel ett
dokumentutdrag eller ett verktygsresultat. Kontext är inte automatiskt tillförlitlig och
åsidosätter inte behörigheter. Utforska
[explicit kontext](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mekanismen som förmedlar protokollmeddelanden. MCP definierar bindningarna stdio och Streamable
HTTP; båda använder samma grundläggande meddelandesemantik. Se den officiella
[transportöversikten](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardindata och standardutdata används för att utbyta meddelanden med en
underprocess som startats av klienten. Skicka diagnostikloggar till standardfelutdata, (`stderr`),
inte till protokollets standardutdata (`stdout`). Prova
[stdio-lektionen](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP:s standardtransport över HTTP. Varje meddelande är en HTTP POST till en MCP-
slutpunkt; ett svar kan vara JSON eller en SSE-ström som är knuten till begäran. Den
kräver inte en MCP-protokollsession. Prova
[HTTP-strömning](../03-GettingStarted/06-http-streaming/README.md).

## Server-Sent Events (SSE)

Ett HTTP-svarsformat för att strömma händelser från en server. Streamable HTTP
kan använda SSE-inramning; det är inte samma sak som den föråldrade HTTP+SSE-transporten.
Ett SSE-svar bevisar inte att en modell strömmar genererad text.

## JSON-RPC

Ett strukturerat meddelandeformat för begäranden, svar, fel och aviseringar.
MCP använder JSON-RPC 2.0. En begäran har ett ID så att svaret kan kopplas till den; en
avisering begär inget svar.

## Schema

En maskinläsbar beskrivning av en datastruktur. Indatascheman för verktyg använder
JSON Schema för att beskriva argument, till exempel obligatoriska egenskaper och nummertyper.
Validering kontrollerar strukturen, inte om en åtgärd är auktoriserad.

## Programvaruutvecklingskit (SDK)

Ett bibliotek och tillhörande verktyg för att implementera en klient eller server i ett
programmeringsspråk. SDK-paketversioner och revideringar av MCP-specifikationen
är olika identifierare. Kontrollera exemplets beroenden och den protokollrevision som stöds
separat i [Kom igång](../03-GettingStarted/README.md).

## Identifiering

Att hitta vilka versioner och funktioner en server annonserar via
`server/discover`. Identifiering är inte autentisering, och annonserat stöd innebär inte
behörighet att anropa ett verktyg. Se
[serveridentifiering](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Funktion

En deklaration om att en klient eller server stöder en funktion. Klienter anger sina
funktioner i varje begäran; servrar annonserar sina genom identifiering.
En valfri funktion kräver tillämpligt stöd på båda sidor.
Se den officiella [arkitekturen](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Begärans metadata

Protokollinformation som skickas med i en begärans `_meta` fält, däribland dess
version och klientfunktioner. Streamable HTTP speglar även utvalda fält
i headers. Metadata är inget bevis på anroparens identitet.

## Resultattyp

Det `resultType` fält som anger vilken typ av lyckat protokollresultat det rör sig om,
till exempel `complete` eller `input_required`. Ett JSON-RPC-fel är ett separat felsvar,
inte ett lyckat resultat. Läs mer i
[lektionen om protokollfunktioner](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tillståndslös

Varje protokollbegäran är fristående i stället för att förlita sig på en tidigare
initieringshandskakning eller protokollsession. Applikationer kan fortfarande hantera
tillstånd uttryckligen, till exempel via auktoriserade referenser. Tillståndslös betyder inte
att varje åtgärd kan upprepas eller är säker att försöka igen.

## Begäran om indata

Ett sätt för en server att begära ytterligare indata från användaren som en del av ett svar.
Värden visar begäran och samlar in godkända indata. I det aktuella
protokollet används MRTR-mönstret, inte en oombedd återuppringning från servern.

## Begäranden med flera tur- och returresor (MRTR)

Ett mönster där en server returnerar `input_required`, klienten hämtar de
begärda indata och klienten försöker igen med indatasvar
och ogenomskinligt begärandetillstånd. Den nya begäran måste fortfarande auktoriseras.
Se den officiella [MRTR-definitionen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Tillägg

Ett tillvalstillägg till MCP som kräver uttryckligt stöd för funktionen.
Tillägg är inte automatiskt tillgängliga i alla värdar eller servrar.
Exempel är Tasks och MCP Apps; se
[specifikationsöversikten](https://modelcontextprotocol.io/specification/2026-07-28).

## Uppgift

I det valfria Tasks-tillägget: en långvarig åtgärd som representeras av en
referens som en klient kan använda för att kontrollera förloppet och hämta resultatet.
Detta är inte samma sak som ett vanligt verktygsanrop eller en kursövning.
Läs [grundläggande begrepp](../01-CoreConcepts/README.md) innan du använder tillägget.

## Autentisering

Att fastställa vem eller vad som gör en begäran. Validering av en autentiseringsuppgift
kan till exempel fastställa anroparens identitet. Detta skiljer sig från att avgöra
vilken specifik åtgärd den identiteten får utföra.

## Auktorisering

Att avgöra vad en autentiserad anropare får komma åt eller göra. Tillämpa detta på varje
åtgärd och begärd resurs, inte bara vid anslutningstillfället.
Börja med [MCP-säkerhet](../02-Security/README.md).

## OAuth

Ett ramverk för delegerad åtkomst med åtkomsttoken. I MCP:s HTTP-
auktoriseringsflöde är MCP-servern en skyddad resursserver och MCP-
klienten hämtar token från en auktoriseringsserver. OAuth är inte i sig ett protokoll för
inloggning; OpenID Connect lägger till ett identitetslager.
Se [MCP-auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [OAuth-övningen](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Åtkomsttoken

En autentiseringsuppgift som skickas till en skyddad tjänst. En server måste validera
token, inklusive utfärdare, avsedd målgrupp, utgångstid och tillämpliga
behörigheter. Logga aldrig token och vidarebefordra inte en token avsedd för en tjänst till
en annan tjänst som genväg.

## Omfång

En namngiven behörighet som begärs eller beviljas genom ett auktoriseringsflöde.
Ett omfång begränsar åtkomsten; det ersätter inte kontroller av specifika data eller
åtgärder. Begär endast de behörigheter som behövs.

## Bevisnyckel för kodutbyte (PKCE)

Ett OAuth-skydd som knyter ett auktoriseringskodutbyte till en
hemlighet som genereras av klienten och kallas kodverifierare. Auktoriseringsbegäran skickar
en härledd utmaning; tokenbegäran bevisar att klienten känner till verifieraren.
MCP-auktorisering använder utmaningsmetoden S256.

## JSON Web Token (JWT)

Ett format för att representera anspråk, som ofta används för åtkomsttoken. En signerad JWT
är inte tillförlitlig bara för att den kan avkodas: verifiera dess signatur, utfärdare,
målgrupp, utgångstid och tillämpliga behörigheter innan du godtar den.
Se [enkel autentisering](../03-GettingStarted/11-simple-auth/README.md).

## Client ID Metadata Document (CIMD)

Ett OAuth-klientmetadatadokument som hämtas med en HTTPS-URL som klient-ID.
Auktoriseringsservern validerar dokumentet och dess registrerade omdirigerings
adresser. Dokumentet beskriver en klient; det ger inte åtkomst till data.
Se [MCP-auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamisk klientregistrering (DCR)

En OAuth-mekanism för att registrera en klient programmatiskt. DCR är föråldrat
i MCP 2026-07-28; nya integrationer bör använda Client ID Metadata Documents
eller förhandsregistrering, beroende på vad som passar. Det
[jämförande exemplet](../02-Security/samples/cimd-dcr-auth/README.md)
behåller en äldre väg i lärandesyfte, inte som standard för nytt arbete.

## Promptinjektion

Otillförlitligt innehåll som försöker styra bort en modell eller applikation från
dess avsedda instruktioner. En hämtad sida eller ett verktygsresultat kan innehålla sådant
innehåll. Behandla extern text som data och upprätthåll behörigheter utanför modellen.
Utforska [säkerhetskontroller](../02-Security/mcp-security-controls.md).

## Verktygsannotering

Metadatavägledning om ett verktyg, till exempel `readOnlyHint`, `destructiveHint`, eller
`idempotentHint`. Vägledningen hjälper en klient att förklara eller hantera anrop; den är inte
säkerhetskontroll och bevisar inte att ett verktyg är säkert.

## Sidindelning

Att returnera en begränsad del av en lista med en markör för nästa sida.
Det begränsar svarsstorleken och gör det möjligt för klienter att hämta resten medvetet.
Prova [sidnumrering](../04-PracticalImplementation/pagination/README.md).

## Generering med förstärkt informationshämtning (RAG)

Ett applikationsmönster som hämtar relevant information och förser
en modell med den innan ett svar genereras. MCP kan tillhandahålla verktyg eller data för informationshämtning,
men definierar eller garanterar inte kvaliteten på en RAG-pipeline.
Utforska [laborationerna om databaser och RAG](../11-MCPServerHandsOnLabs/README.md).

## Inbäddning

En numerisk representation av innehåll som används för åtgärder som likhetssökning.
Likhet är inget bevis på att ett resultat är korrekt eller att du har behörighet att komma åt det.
Prova [semantisk sökning](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Rötter

En föråldrad MCP-funktion för att beskriva relevanta filsystemsplatser.
Rötter var informativa, inte en gräns för åtkomstkontroll. För nytt arbete ska du skicka
godkända sökvägar via verktygsargument, resurs-URI:er eller serverkonfiguration
och upprätthålla åtkomstkontrollen separat.

## Sampling

En föråldrad MCP-funktion som gjorde det möjligt för en server att begära modellgenerering
från en klient. Det innebär inte att vanlig modellgenerering är föråldrad.
För nya integrationer på serversidan ska du använda ett uttryckligen auktoriserat API
från en modellleverantör; se [direkt generering från leverantören](../05-AdvancedTopics/mcp-sampling/README.md).
Det officiella [registret över föråldrade funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
skiljer mellan föråldrade och borttagna funktioner.

## Foundry Toolkit

Microsoft Foundry Toolkit för Visual Studio Code: ett tillägg för att skapa
och testa agenter, modeller och MCP-servrar i kodredigeraren. Det är ett
utvecklingsverktyg, inte en MCP-slutpunkt, även om det kan skapa startkod
för en [Foundry Toolbox](#foundry-toolbox). Det är inte en [MCP-brygga](#mcp-bridge).
Prova [lektionen om Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
eller läs [översikten på Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

En hanterad MCP-slutpunkt i ett Microsoft Foundry-projekt. Den ger agenter en
slutpunkt för många verktyg, till exempel MCP-servrar, OpenAPI, A2A och webbsökning,
och kräver Azure- (resurser som kostar pengar). En verktygsmarkering `require_approval=always`
hindrar inte `tools/call`; agentens kod måste först fråga användaren.
Kompatibiliteten med MCP 2026-07-28 har inte testats
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Jämför [Foundry Toolkit](#foundry-toolkit) och [MCP-bryggan](#mcp-bridge), eller
läs [översikten över Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-brygga

I den här kursen innebär det värdkod som erbjuder en MCP-servers verktyg till en Foundry-agent
som funktionsverktyg. Värden kontrollerar en tillåtelselista, ber dig godkänna varje
anrop, kör det med en MCP-klient och returnerar resultatet. Det är ett kursmönster,
inte en Microsoft-produkt, och skiljer sig från
[Foundry Toolbox](#foundry-toolbox) och [Foundry Toolkit](#foundry-toolkit).
Se [lektion 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
och [Foundry-funktionsanrop](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Fortsätt lära dig

Gå tillbaka till [inlärningsvägen i fem steg](../study_guide.md#five-stage-learning-path)
eller [grundläggande begrepp](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->