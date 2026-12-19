# Fællesskab og bidrag

Denne lektion er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Anslået tid:** 20–40 minutter, eksklusive opsætning.
Den valgfrie [praktiske CSV-øvelse](samples/python/README.md) tager anslået
45–90 minutter, eksklusive opsætning.

**Før du begynder:** Gennemfør [Modul 05: avancerede emner](../05-AdvancedTopics/README.md),
eller gennemgå lektionerne efter behov. Du bør vide, hvordan en MCP-klient kalder et værktøj på en
server, og være fortrolig med at læse Python-funktioner og JSON. Til den
valgfrie øvelse skal du også bruge en terminal og Python; eksemplets README
indeholder opsætningsvejledning.

[![Sådan bidrager du til MCP: værktøjer, dokumentation, kode og mere](../../../translated_images/da/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Vælg billedet for at se lektionen. Brug den versionsbestemte kilde nedenfor, når
videoen viser ældre SDK-syntaks eller bidragsprocedurer.

## Oversigt

Bidrag til Model Context Protocol (MCP) gennem dokumentation, fejlrapporter,
softwareudviklingskit (SDK) rettelser og uafhængigt vedligeholdte
servere. Denne lektion kombinerer vejledning om fællesskabet med et værktøj, der kan køres, til
kommaseparerede værdier (CSV), et tekstformat til tabeldata.

Et SDK er et bibliotek, der hjælper dig med at implementere protokollen. Eksemplet bruger
Python SDK `mcp==2.3.0` og CPython `3.13.17`. Dets pakkeversion og
protokolrevision er forskellige identifikatorer.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Finde det rette MCP-fællesskab og den rette bidragskanal.
- Skelne mellem ændringer i specifikationen og bidrag til SDK'er og servere.
- Køre og udforske et brugerdefineret MCP-værktøj.
- Forberede et afgrænset bidrag med reproducerbar dokumentation.
- Forklare, hvordan man deler en server uden at opfinde en pakke-API på protokolniveau.

## MCP-fællesskabets økosystem

Protokolvedligeholdere, SDK-vedligeholdere, serverforfattere, integrationsudbydere
og brugere bidrager i forskellige repositories. Start med projektets
bidragsvejledning i stedet for at antage, at én proces gælder overalt.
En **issue** beskriver et problem eller et forslag; en **pull request (PR)** foreslår
en specifik ændring, som andre kan gennemgå. En server stiller operationer til rådighed, der kaldes
**værktøjer**, og en klient anmoder om disse operationer på vegne af sin vært.

### Officielle kanaler og ressourcer

- [MCP's GitHub-organisation](https://github.com/modelcontextprotocol)
- [MCP-dokumentation](https://modelcontextprotocol.io/)
- [MCP-specifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP-kommunikationskanaler](https://modelcontextprotocol.io/community/communication)
- [Arbejds- og interessegrupper](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referencesservere](https://github.com/modelcontextprotocol/servers)
- [Oversigt over officielle SDK'er](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Fællesskabsressourcer

Kataloger, der vedligeholdes af fællesskabet, såsom
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) og
[PulseMCP](https://www.pulsemcp.com/) hjælper dig med at finde projekter. De er ikke
dokumentation for, at en server er sikker, vedligeholdt eller kompatibel med din vært.
Gennemgå dens kildekode, udgivelseshistorik, anmodede tilladelser og testdokumentation.
Brug den officielle kommunikationsside til at finde aktuelle diskussionskanaler
i stedet for at stole på en ubekræftet invitation eller et tag.

## Bidrag til MCP

### Vælg det rette bidrag

Et **skema** beskriver datastrukturen. En **regressionstest** fanger et
tidligere observeret problem, hvis det opstår igen.

| Bidrag | Dokumentation, der bør medfølge |
| --- | --- |
| Specifikation eller skema | Problem, revision, gruppediskussion, prototype |
| Fejlrettelse i SDK | Præcis udgivelse, reproduktion, fejlslagen regressionstest |
| Dokumentation | Kildeunderbygget rettelse, links, eksempler, der kan køres |
| Nyt værktøj eller ny server | Versioner, skemaer, begrænsninger, test, installation |
| Support i fællesskabet | Reproduktionsoplysninger uden private data |

Brug vejledningen til bidrag til specifikationen ved protokolændringer, den berørte
SDK's issue-tracker ved SDK-fejl og dokumentationsrepositoryets vejledning
ved rettelser i dokumentationen. Nye servere kan ligge i deres egne repositories.

Dokumentation, triagering af issues, test, mentorordninger og forbedringer af tilgængelighed
er også værdifulde bidrag. Følg hvert repositories adfærdskodeks,
licens, bidragskrav og politik for oplysning om AI-assistance.

### Proces for bidrag til specifikationen

Den [officielle bidragsvejledning](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
kræver konkret implementeringsdokumentation og henviser forslag til
[processen for forslag til forbedringer af specifikationen (SEP) processen](https://modelcontextprotocol.io/community/sep-guidelines).
Drøft et forslag med den relevante arbejdsgruppe, før du skriver det, og
få en sponsor, før du markerer en SEP-pull request som klar til gennemgang.

På den kontrollerede dato kan kun medlemmer af `modelcontextprotocol` GitHub
organisationen åbne pull requests til specifikationsrepositoryet.
Ikke-medlemmer bør bruge dets issue-skabeloner eller arbejdsgrupper for at få en ændring
taget i betragtning. Denne begrænsning gælder ikke generelt for SDK'er eller uafhængige
serverrepositories; læs deres egne vejledninger.

### Konfigurer målrepositoryet

Følg den aktuelle
[opsætningsvejledning](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Brug dens `.nvmrc` (Node-version) og lockfilens (afhængighedsversioner), ikke
runtimekravene for et uvedkommende SDK. Scriptnavnene nedenfor blev kontrolleret mod
[`package.json` på `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Opgave | Upstream-script |
| --- | --- |
| Valider TypeScript-skemaets kildekode | `npm run check:schema:ts` |
| Generér skemaartefakter igen | `npm run generate:schema` |
| Kontrollér dokumentationen | `npm run check:docs` |
| Formatér kildekode og dokumentation | `npm run format` |
| Forhåndsvis dokumentationen | `npm run serve:docs` |

Den lokale CSV-øvelse kører ikke disse upstream-kommandoer. Nogle kræver en
POSIX-kompatibel shell, såsom Bash; se upstream-vejledningen for dit
miljø. Redigér ikke genererede skemaartefakter manuelt.

## Bidragsøvelse: en lokal CSV-server

Et MCP-værktøj er en operation, som en server stiller til rådighed, ikke en underklasse fra et
protokoldefineret "standardbibliotek". Dette undervisningseksempel bruger
det officielle Python SDK's `MCPServer` og `@mcp.tool()` API'er.

Åbn [eksemplet, der kan køres, og opsætningsvejledningen](samples/python/README.md).
Øvelsen er valgfri: Du kan læse vejledningen om bidrag og fortsætte
til modul 07 uden at installere noget. Den kommunikerer via standard
input og output (stdio), en lokal kanal mellem processer.
De komplette kilder er:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): opsummér CSV, filtrér rækker efter en
  bogstavelig delstreng, eller konvertér rækker til JSON-kompatible poster.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): start serveren via stdio, send
  forespørgsler om funktioner, find værktøjet, og afprøv hver operation.
- [Test](../../../06-CommunityContributions/samples/python/test_csv_server.py): verificér CSV-adfærd, begrænsede
  input, synlige fejl og faktiske protokolanmodninger.

Øvelsen accepterer kun CSV-tekst. Den henter ikke URL'er, læser ikke lokale filer,
indlæser ikke modeller og kræver ikke pandas. Input er begrænset til 16.384 byte UTF-8,
(en tegnkodning), 100 datarækker og 32 kolonner. Den afviser
dublerede eller tomme overskrifter og rækker med uens bredde. CSV-værdier forbliver
strenge: konvertering udleder ikke
numeriske typer, udfører ikke formler og ændrer ikke filer.

### Bidrag med en fejlrettelse

Forestil dig, at et CSV-filter fejlagtigt behandler brugerens søgeværdi som et regulært
udtryk. Et bogstaveligt `.` ville så matche næsten hver række i stedet for et
punktum. Eksemplets
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) viser den tilsigtede
adfærd med et faktisk værktøjskald. Dette er en undervisningsøvelse, ikke en påstand
om, at et officielt SDK indeholder denne fejl.

Når du bidrager til et eksisterende projekt:

1. Genskab den rapporterede adfærd med en præcis udgivelse.
2. Tilføj en afgrænset regressionstest, der fejler før rettelsen.
3. Foretag den mindst mulige rettelse, og kør projektets foreskrevne kontroller.
4. Beskriv årsagen, den forventede adfærd og de observerede resultater i din PR.

### Udvid værktøjet

Vælg én forbedring, for eksempel at vælge et udsnit af kolonner. Definér
input-/og outputkontrakten, bevar de eksisterende begrænsninger, afvis ukendte kolonner,
og tilføj en faktisk klienttest, før du ændrer implementeringen. Returnér ikke
en succesmeddelelse for en operation, der ikke er implementeret.

Serveren implementerer allerede opsummering, filtrering og konvertering. En transformering
annonceres bevidst ikke som en operation; at tilføje den er en udvidelsesopgave,
ikke en ufærdig funktion skjult bag et vellykket svar.

### Forstå den aktuelle protokoladfærd

MCP `2026-07-28` medsender version, identitet og funktioner i hver anmodning;
den bruger ikke et initialiseringshåndtryk eller et MCP-sessions-id. Se
[versionering og kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Eksemplets klient anmoder om `server/discover` for at spørge serveren, hvilke protokolversioner
og funktioner den understøtter. Den validerer svaret og vælger målrevisionen.
Den fastlåste Python-klient kan ellers bruge et lokalt oprettet
resultat af funktionsregistreringen, så den eksplicitte anmodning kontrollerer den faktiske server. Derefter
oplister den værktøjet og foretager faktiske stdio-kald.

SDK'et genererer og validerer værktøjets inputskema (en beskrivelse af
accepterede argumenter) ud fra den annoterede funktionssignatur. Applikationens
validering håndhæver stadig grænser for UTF-8-byte og rækker.
Ugyldig CSV giver et værktøjsresultat med en fejl, ikke opdigtede data eller et vellykket
tomt svar. Testene kontrollerer også, at en ikke-understøttet protokolrevision afvises.

## Opret og del MCP-servere

### Brug et officielt SDK

SDK- [oversigten](https://modelcontextprotocol.io/docs/sdk) indeholder links til sprogenes
implementeringer og deres supportniveauer. Hvis du bruger et andet sprog, så begynd med
dets aktuelle eksempler og pakkemanifester i stedet for at oversætte Python-
klassenavne til API'er, du gætter dig til.

Dette moduls kørbare eksempel er i Python. Hvis du bruger et andet sprog, skal du følge dets
SDK-bidragsvejledning og kontrollere den valgte udgivelse før offentliggørelse.

### Del kode og installationsvejledning

Del et serverrepository med en licens, fastlåste afhængigheder, eksekverbar
kildekode, test og en README. Dokumentér dens transport, understøttede protokol
revisioner, input-/og outputskemaer, fejlsituationer, tilladelser og ressourcebegrænsninger.
Skeln mellem en lokal stdio-proces og en ekstern tjeneste.

Hvis du distribuerer en Python-pakke, skal du følge
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Brug dens aktuelle `pyproject.toml` arbejdsgang, og test installationen af den byggede
artefakt i et rent miljø. Antag ikke, at import af en fiktiv
`mcp_tools` eller `mcp_server` pakke implementerer MCP SDK'et. Den officielle SDK-
afhængighed, der bruges her, er `mcp`.

Denne øvelse udgiver ikke en pakke, indsender ikke en registry-registrering og udruller ikke
en ekstern tjeneste. Udgivelse kræver din egen pakkeidentitet, legitimationsoplysninger
og gennemgang af udgivelsen. Læg aldrig legitimationsoplysninger i kildekode eller logfiler.

### Brug det eksisterende MCP Registry

Det [officielle MCP Registry](https://modelcontextprotocol.io/registry/about)
tilbyder allerede opdagelse af servermetadata. Det henviser til pakker eller eksterne
servere; det er ikke en pakkevært eller et register over individuelle værktøjskald.
Det er i øjeblikket dokumenteret som en forhåndsvisning, så kontrollér det aktuelle skema og
[vejledningen til offentliggørelse](https://modelcontextprotocol.io/registry/quickstart)
før du indsender metadata.

Overvej for et fællesskabsprojekt at forbedre dokumentationen eller opbygge et
skrivebeskyttet katalog baseret på dets dokumenterede API. Forveksl ikke en CRUD-demo i hukommelsen
med et produktionsklart registry. Offentliggørelse og sletning kræver identitets-
verifikation, autorisation, varig lagring, misbrugsbeskyttelse og en
driftsansvarlig. En registry-registrering erstatter ikke en gennemgang af serveren.

### Laboratorieøvelse: opdagelse er ikke det samme som tillid

[Opdagelse er ikke det samme som tillid](discover-vs-trust/README.md) (45–60 min.,
plus en valgfri øvelse på 15 minutter) sammenligner en Registry-registrering, et Server
Card, `server/discover`, og `tools/list`. Du validerer en lokal `server.json`
mod et fastlåst skema og dets pakkemetadata, fastlåser værktøjsdefinitioner, så en
ændret beskrivelse kræver ny godkendelse, og holder opdagelse adskilt fra
tilladelser. Sammenligningen af [udvidelser](discover-vs-trust/extensions-comparison.md)
angiver Skills, Server Cards og Events med deres offentliggjorte livscyklusfase.
Intet offentliggøres i et reelt registry.

## Samarbejde og bedste praksis for deling

Hold pull requests fokuserede, og reager konstruktivt på gennemgang. En nyttig
gennemgang kontrollerer:

- **Tydelighed:** Kan en anden bidragyder installere og forstå eksemplet?
- **Korrekthed:** Dækker testene faktisk protokoladfærd og fejlsituationer?
- **Kompatibilitet:** Er SDK, runtime og protokolrevision tydeligt angivet?
- **Tilladelser:** Er dataadgang, eksterne kald og bivirkninger tydelige?
- **Fuldstændighed:** Er afhængigheder, begrænsninger og kommandoer dokumenteret?

Indberet sikkerhedsproblemer privat i henhold til målprojektets
sikkerhedspolitik. Læg ikke ikke-offentliggjorte oplysninger, tokens, private CSV-data eller følsomme
reproduktionslogfiler i et offentligt issue eller en PR.

## Vigtigste pointer

- Vælg det rette repository, og følg dets aktuelle bidragsproces.
- Brug officielle SDK-API'er, og vær ærlig om undervisningseksempler.
- Test både vellykkede operationer og fejl via den faktiske transport.
- Del reproducerbar dokumentation, ikke påstande om, at ikke-afprøvede eksempler virker.
- Skeln mellem pakkedistribution, serveropdagelse og værktøjskald.

## Kontrollér din forståelse

1. En server returnerer de forkerte rækker for et bogstaveligt filter. Hvor ville du indberette
   problemet, og hvilke oplysninger ville hjælpe en vedligeholder med at reproducere det?
2. Hvorfor er en fortegnelse i et register ikke bevis på, at en server er sikker at køre?
3. Hvorfor anmoder eksemplet udtrykkeligt om `server/discover`?

<details>
<summary>Forslag til svar</summary>

1. Brug serverens problemsporing, og medtag dens version, et lille, ufølsomt
   input, det forventede resultat, det faktiske resultat og trinnene til at reproducere problemet.
2. En fortegnelse beskriver en server; den validerer ikke uafhængigt dens kode,
   tilladelser, vedligeholdelse eller kompatibilitet.
3. Anmodningen kontrollerer den faktiske servers annoncerede versioner og funktioner
   i stedet for at stole på klientens lokalt oprettede opdagelsesresultat.

</details>

Som øvelse kan du køre den [valgfri CSV-øvelse](samples/python/README.md), og derefter
prøve forbedringen i [Udvid værktøjet](#extend-the-tool). Hvis du deler en
ændring, skal du følge målprojektets retningslinjer for bidrag.

## Flere ressourcer

- [Python SDK `v2.3.0` kilde](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK's bidragsvejledning](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP-fællesskabsprojekter](https://github.com/topics/model-context-protocol)

## Hvad nu?

Forrige: [Avancerede emner](../05-AdvancedTopics/README.md) |
Valgfri øvelse: [Lokalt CSV-eksempel](samples/python/README.md) |
Næste: [Erfaringer fra den tidlige indførelse](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->