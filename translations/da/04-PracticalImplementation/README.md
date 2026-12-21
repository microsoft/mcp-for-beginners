# Praktisk implementering

[![Byg, test og udrul MCP-applikationer](../../../translated_images/da/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Brug den versionsstyrede kildekode nedenfor, når videoen viser ældre SDK-syntaks.

Dette kapitel omsætter MCP-begreber til fungerende værktøjer, ressourcer, prompts og
klienter. Start med et lokalt eksempel, afprøv dets protokoladfærd, og overvej derefter
de yderligere sikkerhedsforanstaltninger, der kræves til en fjernudrulning.

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Anslået øvelsestid:** 60–120 minutter,
eksklusive opsætning, downloads og klargøring af cloudressourcer.

## Før du går i gang

Gennemfør først lektionerne om [test](../03-GettingStarted/08-testing/README.md) og
[udrulning](../03-GettingStarted/09-deployment/README.md) .
Du bør kunne køre en lokal server, bruge en klient til at kalde et værktøj og
forklare, hvorfor fjernadgang kræver autentificering og autorisation. Vælg
ét sprog, du kan læse; du behøver ikke installere alle kørselsmiljøer.

Et **SDK** ((softwareudviklingskit)) er et sæt biblioteker til udvikling af
software. **stdio** (standard input/output) lader en klient udveksle beskeder
med en proces, den starter. En **cache** gemmer et resultat, så det eventuelt kan genbruges;
cachemetadata fortæller en klient, om og hvor længe den må genbruge det. En
**gateway** står mellem en klient og en server og kan kontrollere eller dirigere netværks
anmodninger.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Implementere MCP-funktioner med et officielt SDK.
- Fejlfinde og teste faktiske klient-server-interaktioner.
- Bygge genanvendelige værktøjer, ressourcer og prompts.
- Designe et workflow, der kombinerer flere værktøjer.
- Forklare sideinddeling, fejlhåndtering og grænserne for fjernudrulning.

## Øvelse: Vælg ét eksempel

1. Vælg en række, og følg dens vejledning til opsætning og test. Python er et
   godt sted at starte, hvis du vil se en server og en klient i samspil.
2. Find et registreret værktøj, og følg dets input gennem klientkaldet
   og resultatet. Find derefter en ressource eller prompt, hvis eksemplet indeholder en.
3. Kør en test med ugyldigt input i eksemplets tests. Find ud af, om
   fejlen skyldes validering, et værktøj eller et forbindelsesproblem.
4. Vend tilbage hertil for at lave øvelsen og besvare vidensprøven nedenfor.

Eksemplernes README-filer bruger PowerShell-kommandoer; kør dem fra de angivne
mapper. Opsætning og afhængigheder varierer efter sprog.

| Eksempel | SDK-mål | Kørselsmiljø | Fokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP-server og lokal Aspire-orkestrering |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-integration og udbydergrænser |
| [JavaScript](samples/javascript/README.md) | Modulær server/klient `2.4.0` | Node.js `26.14.0` | Fuldførelsesværktøj, ressourcetemplate, hændelser |
| [TypeScript](samples/typescript/README.md) | Modulær server/klient `2.4.0` | Node.js `26.14.0` | Typet modstykke og fælles protokoltests |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Værktøjer, ressourcer, prompts, komplet klient |
| [Sideinddeling](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Begrænsede katalogsider og validerede markører |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` og `cacheScope` tip, cachetilstande, delte lagre |

Dette er valideringsmål, ikke en garanti for, at alle eksterne værter eller
tjenester understøtter denne revision. SDK-udgivelser og protokolrevisioner har
forskellige versionsnumre. Følg hvert eksempels egen opsætning og dokumentation.

Fuldførelsesværktøjerne i Node og Python bruger `demo-model` og simulerede svar.
De kalder ikke en udbyder og dokumenterer ikke reel modelkvalitet, svartid eller tokenforbrug.
Tests indsætter udbydergrænser, hvor det er relevant; livekald til cloudtjenester
er separate kontroller.

Officielle referencer:

- [SDK-oversigt](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuel specifikation](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementér serverens grundfunktioner

**Ressourcer** stiller kontekst til rådighed via URI'er. Vis ressourcer eller ressourcetemplates,
og læs derefter en bestemt URI. Python-eksemplet stiller `models://` og en
`greeting://{name}` template til rådighed. Ressourceadgang kræver stadig autorisation, når
dataene ikke er offentlige.

**Prompts** leverer genanvendelige beskeder, som en applikation kan præsentere for en
model. Python- `review_code` prompten indsætter den angivne kode i en anmodning om kodegennemgang;
den kører ikke koden og udfører ikke selv gennemgangen.

**Værktøjer** stiller operationer til rådighed, som kan kaldes, med inputskemaer. En model kan foreslå et
kald, men værten styrer udførelsen, brugerens godkendelse og adgangen. Valider
argumenter, autorisér den ønskede operation, og returnér en synlig fejl ved
fejl. Skemavalidering alene giver ikke tilladelse til en handling.

Læs den tilknyttede kildekode i stedet for at kopiere ældre `.tool(...)`, initialisering eller
fragmenter med tilbagekald fra server til klient. Node-eksemplerne bruger modulær SDK-
registrering og det moderne `serveStdio` indgangspunkt. Python-klienten fastlåser
revisionen og sender eksplicit en opdagelsesanmodning, så den undgår SDK'ets syntetiske
cache til fastlåst opdagelse.

## Test protokoladfærden

Den moderne protokol bruger ikke `initialize`,
`notifications/initialized`, eller `Mcp-Session-Id`. Hver anmodning indeholder dens
version og klientmetadata. Servere implementerer `server/discover`, returnerer
servermetadata og afviser ikke-understøttede revisioner.

Testene starter rigtige klienter og servere. Nogle udveksler beskeder mellem
processer via stdio; andre sender HTTP-anmodninger til en loopbackadresse, som
forbliver på din egen maskine. Nogle tests undersøger også de oprindelige beskeder,
herunder resultattypen og cachemetadataene, i stedet for kun Inspectors
formaterede visning.

Den fælles Node-suite installerer begge sprogvarianter, bygger TypeScript
og køres én gang fra JavaScript. Python-suiten starter også programmerne til sideinddeling
og caching. Følg README-filerne for præcise kommandoer.

Hold logfiler væk fra stdout for stdio-servere. Undersøg en fejl, før du prøver igen;
gentagelse af en skrivning uden en applikationsoperationsnøgle og afstemning kan
gentage dens bivirkning. En operationsnøgle er en identifikator, som applikationen
bruger til at genkende gentagelser af den samme skrivning; serveren skal kontrollere og registrere
den, for at denne beskyttelse virker. Afstemning betyder, at man undersøger, om
skrivningen allerede er trådt i kraft, før man beslutter, hvad man skal gøre. Ved større
lister kan du følge øvelsen om [sideinddeling](pagination/README.md).

## Opsætning af Inspector CLI

Inspector er et valgfrit værktøj til at sende anmodninger til en MCP-server;
eksempeltests kræver det ikke. Følg [vejledningen til at bygge fra kildekoden](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for at bygge Inspector `2.18.0`, og angiv derefter CLI-stien i PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Gå tilbage til mappen med det valgte eksempel, og kør de dokumenterede CLI-kommandoer.
Angiv altid `--protocol-era modern`: ad hoc-kommandoer bruger ellers som standard
legacy. `--connect-timeout 15000` angives i millisekunder. Brug én variadisk
`--tool-arg` indstilling til flere `key=value` argumenter.

Dette bygger CLI'en, ikke den interaktive webapplikation. Brug kun
ufølsomme eksempeldata, og gennemgå afhængighederne, før du bruger private data.

## Sikr en fjernudrulning

Lokale stdio-eksempler er afhængige af, at processer startes på en betroet måde. At placere en
netværkslytter foran en server tilføjer ikke automatisk autentificering eller autorisation.
Ved Streamable HTTP skal hver anmodning have de tilhørende `Mcp-Method` og, hvor
det kræves, `Mcp-Name` headere. En gateway skal bevare brødteksten og de påkrævede
metadata, validere eller videresende den relevante autentificeringsudfordring og
undgå at genindføre det fjernede sessions-id eller det ældre `/sse` flow.

Azure API Management er et eksempel på en gateway. Den kan anvende politikker og
begrænse anmodningshastigheden, men serveren skal stadig kontrollere, at et token er udstedt
til den, og at den kaldende part må udføre den ønskede operation. Videresend ikke et
token, der er tiltænkt en anden ressource, direkte til en downstream-tjeneste.
Fjern legitimationsoplysninger og følsomme anmodningsdata fra logfiler.

Brug denne udrulningsøvelse, når det lokale eksempel består:

1. Vælg HTTP-eksemplet, og dokumentér dets faktiske port, endpoint og kørselsmiljø.
2. Pak den aktuelle kildekode, ikke en forældet ekstern skabelon, som antages at være
   protokolkompatibel. Opbevar hemmeligheder i platformens hemmelighedslager.
3. Konfigurér HTTPS og autorisation, før du åbner for offentlig adgang. Kontrollér, at
   tokenet er tiltænkt denne server og kun giver de tilladelser, som den
   kaldende part har brug for.
4. Konfigurér gatewayens håndtering af anmodnings/headere og begrænsning af anmodningsstørrelser,
   udførelsestid og anmodningshastigheder.
5. Brug en rigtig SDK-klient til at kontrollere opdagelse og en tilladt operation gennem
   gatewayen. Kontrollér også, at manglende tokens, forkerte målgrupper, utilstrækkelige
   tilladelser og modstridende/metodenavneheadere medfører fejl.
6. Afprøv oprydning, rotation af legitimationsoplysninger og overvågning uden at logge
   tokens eller råt privat indhold.

De lokale eksempler konfigurerer ikke en fjernudrulning, en identitetsudbyder
eller en gatewaypolitik. Kontrollér hver del separat, før en tjeneste eksponeres.
Klargøring af ressourcer kan medføre omkostninger; brug et testabonnement, og ryd op i
ressourcerne bagefter.

Se [autorisationens specifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [lektionerne om sikkerhed](../02-Security/README.md) før udrulning.

## Øvelse

Design et workflow til et problem inden for dit fagområde:

1. Identificér tre eller fire nyttige operationer og de nødvendige tilladelser.
2. Tegn, hvordan værten, modeludbyderen, MCP-klienten og serveren interagerer.
3. Implementér én operation ved hjælp af det faktiske SDK-mønster fra et kørbart eksempel.
4. Tilføj en prompt, der beskriver, hvordan den bruges, uden at give yderligere beføjelser.
5. Test vellykket udførelse, ugyldigt input, afvisning og en gentaget anmodning.
6. Afgør, hvilken tilstand der kræver et eksplicit håndtag, en udløbstid eller en operationsnøgle.

## Test din forståelse

1. Hvad er forskellen på et værktøj, en ressource og en prompt?
2. Hvorfor giver skemavalidering alene ikke tilladelse til et værktøjskald?
3. Hvad skal en klient gøre med en sideinddelingsmarkør?

**Kontrol:** Et værktøj udfører en operation, en ressource leverer kontekst, og en
prompt leverer genanvendelige beskeder. Autorisation afgør særskilt, om
den kaldende part må udføre operationen. Send markøren uændret tilbage, indtil
serveren ikke returnerer nogen næste markør.

## Opsummering og næste trin

Du har fulgt en lokal MCP-operation og overvejet, hvad der ændres ved en netværks
grænse. Fortsæt med [sideinddeling](pagination/README.md) og
[caching](caching/README.md) for fokuserede, valgfrie øvelser, og anvend derefter det,
du har lært, i
[bedste praksis](../08-BestPractices/README.md) og
[casestudier](../09-CaseStudy/README.md). Hvis du ønsker en dybere, valgfri fordybelse, kan du se
[avancerede emner](../05-AdvancedTopics/README.md).

**Forrige lektion:** [Udrulning af MCP-servere](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->