# Praktisk implementering

[![Bygg, test og distribuer MCP-applikasjoner](../../../translated_images/no/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Bruk den versjonerte kilden nedenfor når videoen viser eldre SDK-syntaks.

Dette kapitlet omsetter MCP-konsepter til fungerende verktøy, ressurser, ledetekster og
klienter. Begynn med et lokalt eksempel, prøv ut protokollatferden, og vurder deretter
de ekstra kontrollene som kreves for en ekstern distribusjon.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Beregnet øvingstid:** 60–120 minutter,
utenom oppsett, nedlastinger og klargjøring av skytjenester.

## Før du begynner

Fullfør leksjonene om [testing](../03-GettingStarted/08-testing/README.md) og
[distribusjon](../03-GettingStarted/09-deployment/README.md) først.
Du bør kunne kjøre en lokal server, bruke en klient til å kalle et verktøy og
forklare hvorfor ekstern tilgang krever autentisering og autorisasjon. Velg
ett språk du kan lese; du trenger ikke installere alle kjøremiljøene.

Et **SDK** (programvareutviklingssett) er et sett med biblioteker for å bygge
programvare. **stdio** (standard inn/ut) gjør det mulig for en klient å utveksle meldinger
med en prosess den starter. En **buffer** lagrer et resultat for mulig gjenbruk;
buffermetadata forteller en klient om og hvor lenge den kan gjenbruke det. En
**gateway** befinner seg mellom en klient og en server, og kan kontrollere eller rute nettverks-
forespørsler.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Implementere MCP-funksjoner med et offisielt SDK.
- Feilsøke og teste faktiske samhandlinger mellom klient og server.
- Bygge gjenbrukbare verktøy, ressurser og ledetekster.
- Utforme en arbeidsflyt som kombinerer flere verktøy.
- Forklare paginering, feilhåndtering og grensene for ekstern distribusjon.

## Øving: velg ett eksempel

1. Velg én rad og følg oppsett- og testinstruksjonene. Python er et
   nyttig utgangspunkt hvis du vil se en server og klient sammen.
2. Finn ett registrert verktøy og følg inndataene gjennom klientkallet
   og resultatet. Finn deretter en ressurs eller ledetekst hvis eksemplet har en.
3. Kjør en test med ugyldige inndata i testene til eksemplet. Finn ut om
   feilen skyldes validering, et verktøy eller et tilkoblingsproblem.
4. Gå tilbake hit for øvelsen og kunnskapstesten nedenfor.

README-filene for eksemplene bruker PowerShell-kommandoer; kjør dem fra de angitte
katalogene. Oppsett og avhengigheter varierer mellom språkene.

| Eksempel | SDK-mål | Mål for kjøremiljø | Fokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP-server og lokal Aspire-orkestrering |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-integrasjon og leverandørgrenser |
| [JavaScript](samples/javascript/README.md) | Modulær server/klient `2.4.0` | Node.js `26.14.0` | Fullføringsverktøy, ressursmal, hendelser |
| [TypeScript](samples/typescript/README.md) | Modulær server/klient `2.4.0` | Node.js `26.14.0` | Typet motstykke og delte protokolltester |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Verktøy, ressurser, ledetekster, fullstendig klient |
| [Paginering](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Begrensede katalogsider og validerte markører |
| [Bufring](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` og `cacheScope` hint, buffermoduser, delte lagre |

Dette er valideringsmål, ikke et løfte om at alle eksterne verter eller
tjenester støtter denne revisjonen. SDK-utgivelser og protokollrevisjoner har
ulike versjonsnumre. Følg oppsettet og dokumentasjonen for hvert eksempel.

Fullføringsverktøyene for Node og Python bruker `demo-model` og simulerte svar.
De kaller ikke en leverandør og dokumenterer ikke faktisk modellkvalitet, forsinkelse eller token-
bruk. Tester setter inn leverandørgrenser der det er relevant; direkte skykall
kontrolleres separat.

Offisielle referanser:

- [SDK-oversikt](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Gjeldende spesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementer serverens grunnprimitiver

**Ressurser** gir tilgang til kontekst via URI-er. List opp ressurser eller ressursmaler,
og les deretter en bestemt URI. Python-eksemplet eksponerer `models://` og en
`greeting://{name}` mal. Tilgang til ressurser krever fortsatt autorisasjon når
dataene ikke er offentlige.

**Ledetekster** gir gjenbrukbare meldinger som en applikasjon kan presentere for en
modell. Python- `review_code` ledeteksten setter inn den oppgitte koden i en forespørsel om
gjennomgang; den kjører ikke koden eller utfører selve gjennomgangen.

**Verktøy** eksponerer operasjoner som kan kalles, med inndataskjemaer. En modell kan foreslå et
kall, men verten styrer kjøringen, brukergodkjenningen og tilgangen. Valider
argumenter, autoriser den forespurte operasjonen, og returner en synlig feil ved
feil. Skjemavalidering alene gir ikke tillatelse til å utføre en handling.

Les den tilknyttede kildekoden i stedet for å kopiere eldre fragmenter for `.tool(...)`, initialisering,
eller tilbakeringing fra server til klient. Node-eksemplene bruker modulær SDK-
registrering og det moderne `serveStdio` inngangspunktet. Python-klienten låser
revisjonen og sender eksplisitt oppdagingsforespørsler, slik at den unngår SDK-ens syntetiske
buffer for låst oppdagelse.

## Test protokollatferd

Den moderne protokollen bruker ikke `initialize`,
`notifications/initialized`, eller `Mcp-Session-Id`. Hver forespørsel inneholder sin
versjon og klientmetadata. Servere implementerer `server/discover`, returnerer
servermetadata og avviser revisjoner som ikke støttes.

Testene starter faktiske klienter og servere. Noen utveksler meldinger mellom
prosesser via stdio; andre sender HTTP-forespørsler til en loopback-adresse, som
forblir på din egen maskin. Noen tester undersøker også de opprinnelige meldingene,
inkludert resultattype og buffermetadata, i stedet for bare Inspectors
formaterte visning.

Den delte Node-testserien installerer begge språkvariantene, bygger TypeScript
og kjøres én gang fra JavaScript. Python-testserien starter også paginerings-
og bufringsprogrammene. Følg README-filene for nøyaktige kommandoer.

Hold logger borte fra stdout for stdio-servere. Undersøk en feil før du prøver på nytt;
gjentatte skriveforsøk uten en operasjonsnøkkel for applikasjonen og avstemming kan
gjenta bivirkningen. En operasjonsnøkkel er en identifikator applikasjonen
bruker til å gjenkjenne nye forsøk på samme skriving; serveren må kontrollere og lagre
den for at beskyttelsen skal fungere. Avstemming betyr å kontrollere om
skrivingen allerede har trådt i kraft før du avgjør hva du skal gjøre videre. For større
oppføringer kan du følge [pagineringøvelsen](pagination/README.md).

## Oppsett av Inspector CLI

Inspector er et valgfritt verktøy for å sende forespørsler til en MCP-server;
eksempelkodens tester krever det ikke. Følg [instruksjonene for bygging fra kildekode](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for å bygge Inspector `2.18.0`, og angi deretter CLI-banen i PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Gå tilbake til katalogen for det valgte eksemplet og kjør de dokumenterte CLI-kommandoene.
Angi alltid `--protocol-era modern`: ad hoc-kommandoer bruker ellers
eldre som standard. `--connect-timeout 15000` tar millisekunder. Bruk ett variadisk
`--tool-arg` alternativ for flere `key=value` argumenter.

Dette bygger CLI-en, ikke den interaktive nettapplikasjonen. Bruk bare
ufølsomme eksempeldata, og gjennomgå avhengighetene før du bruker private data.

## Sikre en ekstern distribusjon

Lokale stdio-eksempler baserer seg på oppstart av betrodde prosesser. Hvis du flytter et eksempel bak en
nettverkslytter, får det ikke automatisk autentisering eller autorisasjon.
For Streamable HTTP må hver forespørsel ha samsvarende `Mcp-Method` og, der
det kreves, `Mcp-Name` headere. En gateway må bevare brødteksten og nødvendig
metadata, validere eller videresende riktig autentiseringsutfordring og
unngå å innføre den fjernede økt-ID-en eller den eldre `/sse` flyten på nytt.

Azure API Management er et eksempel på en gateway. Den kan håndheve policyer og
begrense forespørselsraten, men serveren må fortsatt kontrollere at et token er utstedt
for den, og at innringeren har lov til å utføre den forespurte operasjonen. Ikke send et
token som er ment for en annen ressurs, direkte videre til en nedstrøms tjeneste.
Fjern legitimasjon og sensitive forespørselsbrødtekster fra logger.

Bruk denne distribusjonsøvelsen når det lokale eksemplet fungerer:

1. Velg HTTP-eksemplet og dokumenter den faktiske porten, endepunktet og kjøremiljøet.
2. Pakk den gjeldende kildekoden, ikke en eldre ekstern mal som antas å være
   kompatibel med protokollen. Oppbevar hemmeligheter i plattformens hemmelighetslager.
3. Konfigurer HTTPS og autorisasjon før du åpner for offentlig tilgang. Kontroller at
   tokenet er ment for denne serveren og bare gir tillatelsene
   innringeren trenger.
4. Konfigurer håndtering av forespørselsheadere i gatewayen og begrens/størrelsen på forespørslene,
   kjøretiden og frekvensen.
5. Bekreft oppdagelse og en tillatt operasjon gjennom gatewayen fra
   en ekte SDK-klient. Bekreft også at manglende token, feil målgruppe, utilstrekkelige
   tillatelser og motstridende metode-/navneheadere fører til feil.
6. Test opprydding, rotering av legitimasjon og observerbarhet uten å logge
   token eller rått privat innhold.

De lokale eksemplene konfigurerer ikke en ekstern distribusjon, identitetsleverandør
eller gateway-policy. Kontroller hver del separat før du eksponerer en tjeneste.
Klargjøring av ressurser kan medføre kostnader; bruk et testabonnement og rydd opp
i ressursene.

Se [autorisasjonsspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [leksjonene om sikkerhet](../02-Security/README.md) før distribusjon.

## Øvelse

Utform en arbeidsflyt for et problem innen ditt fagområde:

1. Identifiser tre eller fire nyttige operasjoner og de nødvendige tillatelsene.
2. Tegn hvordan verten, modelltilbyderen, MCP-klienten og serveren samhandler.
3. Implementer én operasjon med det faktiske SDK-mønsteret i et kjørbart eksempel.
4. Legg til en ledetekst som beskriver hvordan den skal brukes, uten å gi ekstra myndighet.
5. Test vellykket kjøring, ugyldige inndata, avslag og en gjentatt forespørsel.
6. Avgjør hvilken tilstand som trenger en eksplisitt referanse, utløpstid eller operasjonsnøkkel.

## Test forståelsen din

1. Hva er forskjellen mellom et verktøy, en ressurs og en ledetekst?
2. Hvorfor gir ikke skjemavalidering alene tillatelse til å kalle et verktøy?
3. Hva må en klient gjøre med en pagineringsmarkør?

**Fasit:** Et verktøy utfører en operasjon, en ressurs gir kontekst, og en
ledetekst gir gjenbrukbare meldinger. Autorisasjon avgjør separat om
innringeren kan utføre operasjonen. Send markøren uendret tilbake helt til
serveren ikke returnerer noen neste markør.

## Sammendrag og neste steg

Du har fulgt en lokal MCP-operasjon og vurdert hva som endres ved en nettverks-
grense. Fortsett med [paginering](pagination/README.md) og
[bufring](caching/README.md) for valgfrie fordypningsøvelser, og bruk deretter det du
har lært i
[anbefalte fremgangsmåter](../08-BestPractices/README.md) og
[kasusstudier](../09-CaseStudy/README.md). Du kan også gå videre med det valgfrie fordypningstemaet
[avanserte emner](../05-AdvancedTopics/README.md).

**Forrige leksjon:** [Distribuere MCP-servere](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->