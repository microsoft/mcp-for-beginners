# Sikkerhed og multitenancy

Denne lektion sigter mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Læs de aktuelle [autorisationskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [bedste praksis for sikkerhed](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
sammen med den [kørbare app](../solution/README.md).
Afsæt 45–90 minutter, eksklusive opsætning og downloads. Læs
[arkitekturlaboratoriet](../01-Architecture/README.md) først; den aktive isoleringstest
kræver også den dedikerede database fra [laboratorium 04](../04-Database/README.md).

## Læringsmål

- Implementér og verificér RLS for datasegregering mellem lejere.
- Design autentificering og autorisation med Microsoft Entra ID.
- Konfigurér revisionslogning med passende databeskyttelse.
- Anvend forsvar i dybden på tværs af applikationen og databasen.
- Validér kontroller gennem systematiske tests.
- Overvåg sikkerhedshændelser, og fastlæg en procedure for hændelseshåndtering.

## Fastlæg tillidsgrænsen

Den leverede app er **kun til stdio**. Den betroede lokale operatør angiver
`DATABASE_URL` og `ALLOWED_STORES`. Værktøjsargumenter, eliciteringssvar,
klientmetadata og hentet produkttekst er ikke betroede. Ingen af disse kan tilføje en butik
til principalens tilladelsesliste. Brug en separat proces og en begrænset databaselegitimationsoplysning
for hver lokal sikkerhedsgrænse.

`Principal.authorize` køres før hver værktøjshandling og før database/udbyder
adgang. MRTR indhenter kun et manglende valg af butik; det giver aldrig adgang.
Den kaldende part kan sende et vilkårligt eliciteringssvar, så autorisationen køres
igen efter valget. Intet tidligere værktøjskald, opdagelsessvar, forbindelse
eller uigennemsigtig fortsættelsestilstand beviser en identitet.

## Lagdel databasekontrollerne

Gennemgå [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) og
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Brug et kørselslogin, der hverken er ejer eller superbruger, og som arver `mcp_reader`,
   har ingen `BYPASSRLS`, og som ikke har skrive- eller rettigheder til at oprette skemaer.
1. Aktivér og gennemtving RLS på alle lejerejede tabeller, herunder indlejringer
   og ordrelinjer. Sammensatte fremmednøgler omfatter lejernøglen.
1. Brug SELECT-politikker med en fejlsikker standard, hvis den manglende/indstilling for butik er tom.
1. Åbn en skrivebeskyttet transaktion, før konteksten indstilles med
   `set_config('app.store_id', $1, true)`.
1. Bind alle forespørgselsværdier. Eksponér navngivne handlinger, ikke SQL fra den kaldende part eller vilkårlige
   tabel-/og kolonneidentifikatorer.
1. Begræns datointerval, antal resultater, puljestørrelse og køretid.

En brugerdefineret PostgreSQL-indstilling er **ikke en autentificeringsmekanisme**. Enhver indehaver
af databaseloginoplysningerne kan muligvis indstille den. Applikationen skal holde sine
databaselegitimationsoplysninger hemmelige, afvise uautoriserede butikker og ikke eksponere nogen vilkårlig
SQL-rute. Brug separate lejerspecifikke legitimationsoplysninger
for stærkere beskyttelse mod en kompromitteret applikation/databaser eller en databasehåndhævet identitetstilknytning.

`FORCE ROW LEVEL SECURITY` begrænser ikke superbrugere eller `BYPASSRLS` roller.
Klargøring og indlæsning bruger separate operatørrettigheder. Læg aldrig disse
legitimationsoplysninger i MCP-værtskonfigurationen. Eksemplet læser kun syntetiske kundenavne; tilføjelse af personoplysninger kræver en gennemgang af dataklassificering og opbevaring.
En logmeddelelse er kun dokumentation til undersøgelse,

## Design en fjern grænse for HTTP-autorisation

Den lokale principal er ikke tilstrækkelig til Azure Container Apps eller en delt HTTP
server. OAuth delegerer adgang ved hjælp af tokens; en **udsteder** opretter et token, og
dets **målgruppe** angiver den tilsigtede modtager. Proof Key for Code
Exchange (PKCE) binder en autorisationskode til den klient, der anmodede om den.
Forfalskning af anmodninger på tværs af websteder (CSRF) snyder en browser til at foretage en uønsket anmodning;
forfalskning af anmodninger på serversiden (SSRF) snyder en server til at hente en uønsket
destination. DNS-rebinding ændrer resultaterne af navneopslag for at omdirigere en
anmodning til en utilsigtet adresse. Transport Layer Security (TLS) beskytter
netværkstrafik. Gennemfør disse kontroller, før et slutpunkt eksponeres:

| Område | Påkrævet design |
| --- | --- |
| Opdagelse af beskyttede ressourcer | Publicér metadata i henhold til RFC 9728 og en brugbar `WWW-Authenticate` udfordring; klienter finder metadata om betroede autorisationsservere via RFC 8414 eller OpenID Connect-opdagelse. |
| Autorisationens kodeflow | Brug OAuth 2.1, PKCE med S256, nøjagtig matchning af omdirigerings-URI, CSRF-beskyttelse og kortlivet tilstand, der kun kan bruges én gang. |
| Ressourceindikatorer | Medtag RFC 8707 `resource` i både autorisations- og tokenanmodninger, og angiv den kanoniske URI for MCP-serveren. |
| Tokenverificering | Validér signatur/algoritme, betroet udsteder, målgruppe for MCP-serveren, udløbstidspunkt/not-before og handlingsspecifikke scopes for hver anmodning; tilknyt den verificerede identitet til butikker på serversiden. |
| Validering af udstederens svar | Registrér den validerede forventede udsteder sammen med PKCE-anmodningen. Sammenlign enhver foreliggende `iss` værdi nøjagtigt, også i fejlsvar, før koden sendes til et tokenendepunkt. Afvis manglende `iss` hvis metadataene annoncerer `authorization_response_iss_parameter_supported=true`; hvis det ikke annonceres og mangler, tillader specifikationen, at processen fortsætter. Normalisér ikke udstederstrengen. |
| Klientregistrering | Foretræk Client ID Metadata Documents (CIMD) eller forhåndsregistrering, hvor det understøttes. Dynamisk klientregistrering er udfaset, ikke standarden for det nye eksempel. Behandl hentede metadata som ikke-betroede, og beskyt mod SSRF og DNS-rebinding. |
| Legitimationsoplysninger til nedstrømssystemer | Videregiv aldrig klientens MCP-adgangstoken til PostgreSQL eller Foundry. Hent et separat nedstrømstoken med passende afgrænsning/af legitimationsoplysninger. |
| Netværksgrænse | Brug TLS, validér Host og Origin mod eksplicitte tilladelseslister, afvis ugyldige oprindelser, beskyt DNS-opslag, og begræns lokale lyttere til loopback. Manglende Origin er ikke autentificering. |
| Samtykke og scope | Anmod om mindst mulige rettigheder, og kræv kun yderligere rettigheder til den aktuelle handling. En proxy kræver brugersamtykke pr. klient, før tredjepartsautorisation. |

Brug SDK'ets aktuelle understøttelse af tilstandsløs Streamable HTTP og klienter, der bruger den aktuelle protokol
Klienter, der sender rå HTTP-anmodninger, skal medtage matchende routingheadere (`Mcp-Method`,
og `Mcp-Name` for navngivne handlinger), versionsmetadata og Authorization på
hver anmodning. Genindfør ikke et håndtryk, et sessions-id, et ældre SSE-slutpunkt
eller en vedvarende `logging/setLevel` indstilling.

Denne lektion beskriver den eksterne grænse; appen indeholder ikke en token
verifikator eller et cloud-slutpunkt. Test interoperabilitet med autorisationsserver, gateway og Entra
i en faktisk udrulning, herunder negative tests.

## Revidér og validér

Behold revisionshændelser for operatører med afslag på autorisation, værktøjsresultat, varighed
og en korrelationsidentifikator, der ikke indeholder følsomme oplysninger. Begræns adgang og opbevaring.
Log ikke bearer-tokens, forbindelsesstrenge, komplette argumenter, produkt
indlejringer eller kundedata. En logmeddelelse er dokumentation til undersøgelse,
ikke et bevis på, at PostgreSQL afviste adgang.

Kør [offline-testene](../solution/README.md#run-without-external-services)
for afviste butikker og annullering af MRTR. Kør
[den aktive databasetest](../solution/README.md#verify-real-postgresql-isolation)
for faktisk RLS, genbrug af puljer, rollback og skrivebeskyttede rettigheder. Mocks tester kun applikationskontrakten; SQL-parsertests tester kun syntaks.
Opret

## Gennemgå

Opret en trusseltabel med en ikke-betroet værktøjskaldende part, en kompromitteret vært, en ondsindet
produktbeskrivelse, lækkede databaselegitimationsoplysninger og en forkert operatørrolle.
Identificér for hvert scenarie forebyggelse, detektion, resterende risiko og en ansvarlig.

Ved fjern autorisation skal der tilføjes negative testplaner for forkert målgruppe, udløbet
token, forkert udsteder, en foreliggende, men uoverensstemmende `iss`, manglende annonceret `iss`,
ikke-betroet Origin, tilbagekaldt butikadgang og genbrug af handles på tværs af lejere. Registrér
den forventede HTTP-/protokolfejl, og bekræft, at intet kald til nedstrømssystemer blev foretaget.

Kontrollér trusseltabellen: Et lækket kørselslogin til databasen udgør en resterende
risiko, fordi en databaseindstilling alene ikke autentificerer en butik. Et afvist
værktøjskald bør ikke nå repository eller udbyder.

Ved en hændelse skal du begrænse adgangen, bevare renset dokumentation, tilbagekalde berørte
legitimationsoplysninger/og handles via den godkendte proces, verificere lejergrænser
og følge repositoryets [sikkerhedspolitik](../../SECURITY.md). Offentliggør ikke
oplysninger om ikke-offentliggjorte sårbarheder offentligt.

## Det har du lært

Autentificering fastslår, hvem der kalder; autorisation begrænser handlinger;
RLS udgør en yderligere databasekontrol.
[Forrige: arkitektur](../01-Architecture/README.md) |
[Næste: opsætning af miljøet](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->