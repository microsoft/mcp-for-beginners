# Introduksjon til Model Context Protocol (MCP)

[![Valgfri video: introduksjon til Model Context Protocol](../../../translated_images/no/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Videoen er valgfri; denne skriftlige leksjonen inneholder informasjonen du trenger.
Videoen har automatiske engelske undertekster, men nøyaktigheten deres er ikke
verifisert. Den kan beskrive en tidligere protokollversjon.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En AI-assistent kan trenge å slå opp et dokument eller beregne et resultat før
den svarer. Hvordan kan applikasjonen koble seg til disse funksjonene uten å
bygge en egen integrasjon for hver av dem? MCP gir applikasjonen en felles måte å
kommunisere med programvare som tilbyr dem på.

**Anslått tid:** 20–40 minutter for konseptene, utenom oppsett. Ingen
installasjon, konto, API-nøkkel eller programmeringserfaring er nødvendig for å lese
leksjonen eller gjennomføre tankeøvelsen. Kjennskap til en AI-assistent
er nyttig, men ikke nødvendig. Den valgfrie lokale øvelsen til slutt tar ytterligere
45–90 minutter, utenom nedlasting av pakker.

## Læringsmål

Etter denne leksjonen kan du:

- Forklare hva MCP kobler sammen, og hvorfor en felles protokoll er nyttig.
- Identifisere verten, klienten, serveren og modellen i en enkel interaksjon.
- Skille mellom verktøy, ressurser og ledetekster.
- Beskrive hvilken rolle tillatelser og brukergodkjenning har i en verktøyforespørsel.

## Hva er Model Context Protocol?

« **Model Context Protocol (MCP)** » er en **åpen protokoll** som AI
applikasjoner bruker til å koble seg til data og operasjoner. En **protokoll** er et sett med regler
for utveksling av meldinger. En **stor språkmodell (LLM)** er en modell som er trent
til å forstå og generere språk. Et **verktøy** er en operasjon en applikasjon
kan be om, for eksempel et søk eller en beregning. En MCP- **server** er et program
som tilbyr verktøy eller data. En MCP- **klient** er en del av applikasjonen som
sender forespørsler til en server. Et programmeringsgrensesnitt (API) er en
måte for programvare å be om funksjonaliteten til en annen komponent på. En LLM kan
foreslå en handling, men applikasjonen avgjør om den skal utføres, og hvilke
resultater som skal deles med modellen.

---

## Hvorfor en felles protokoll er viktig

Etter hvert som AI-applikasjoner utvikles, kan en felles protokoll gjøre integrasjoner enklere å
bygge, endre og gjenbruke. MCP bidrar ved å:

- Tilby et felles grensesnitt mellom applikasjonsklienter og servere
- Redusere skjøre, spesialtilpassede engangsløsninger
- Gjøre kompatible servere gjenbrukbare på tvers av ulike vertsapplikasjoner

Følg med på
[det offisielle MCP-repositoriet](https://github.com/modelcontextprotocol/modelcontextprotocol)
for protokollendringer og styring. At protokollen er åpen, garanterer ikke
at alle implementasjoner støtter samme versjon eller valgfrie funksjoner.

## Hvordan MCP reduserer gjentatt integrasjonsarbeid

Uten en felles protokoll kan en applikasjon trenge en separat integrasjon
for hvert verktøy eller hver datakilde. MCP erstatter deler av dette gjentatte arbeidet med
felles meldinger. Hver server trenger fortsatt sin egen integrasjon med tjenesten
den tilbyr, og kompatibilitet og vedlikehold er fortsatt viktig.

### Fordeler med en felles protokoll

| Fordel | Beskrivelse |
| --- | --- |
| Kompatibilitet | En felles måte for ulike applikasjoner å kommunisere på |
| Ensartethet | Felles meldingsformater |
| Gjenbruk | Servere kan deles med verter som har tillatelse til å bruke dem |
| Utviklingshastighet | Delte biblioteker reduserer gjentatt integrasjonsarbeid |

---

## MCP-arkitektur

MCP følger en **klient–server-modell**, der:

- **MCP-verter** er applikasjoner, for eksempel et kodeverktøy eller en assistent, som koordinerer
  tilgang til modellen, brukerinteraksjon og tillatelser. En vert kan bruke en lokal modell
  eller en ekstern modelltilbyder.
- **MCP-klienter** er protokollkomponenter i en vert som sender forespørsler til
  MCP-servere.
- **MCP-servere** tilbyr verktøy, ressurser, ledetekster og andre protokollfunksjoner.

### Hva en server kan tilby

- **Ressurser** – Data som en klient kan lese, for eksempel et dokument.
- **Ledetekster** – Gjenbrukbare meldingsmaler som hjelper brukere eller applikasjoner med å
  veilede en modell.
- **Verktøy** – Operasjoner en klient kan be om, for eksempel et søk eller en beregning.

Følgende valgfrie protokolldetaljer er ikke nødvendige for øvelsen:

- **Ytterligere inndata** – Hvis en server trenger mer informasjon for å fullføre en
  operasjon, kan den be verten om å hente inn denne informasjonen. Verten kan spørre
  brukeren, kontrollere reglene sine og sende en ny forespørsel med det godkjente svaret.
- **Sampling** – En eldre funksjon som lot en server be verten om å bruke
  modellen. Sampling er avviklet (anbefales ikke lenger for nye
  implementasjoner) i MCP `2026-07-28`. Nye servere bør ikke ta i bruk Sampling.
  En server som trenger en modell, kan bruke en separat, godkjent tilkobling til en
  tjeneste som tilbyr en modell. MCP kjører ikke modeller.
- **Roots** – En eldre funksjon for å dele filsystemplasseringer med en server.
  Roots er avviklet (anbefales ikke lenger for nye implementasjoner) i MCP
  `2026-07-28`. Bruk i stedet verktøyinndata, ressursidentifikatorer eller pålitelig
  serverkonfigurasjon.

### Slik sendes meldinger

MCP definerer både meldingene og hvordan de sendes:

- **Meldinger**: MCP bruker JSON-RPC 2.0, en vanlig måte for programvare å sende
  forespørsler og svar på.
- **Transport**: Standard inn og ut (stdio) lar en vert kommunisere
  med et lokalt program. Streamable HTTP kobler til en server via HTTP;
  serveren kan kjøre på samme datamaskin eller en annen. Den kan bruke server-sendte
  hendelser (SSE) til å sende et svar i deler etter hvert som de blir klare. Den eldre HTTP+SSE-
  transporten er avviklet (anbefales ikke lenger for nye implementasjoner).

Du trenger ikke å pugge meldingsdetaljer ennå. I MCP `2026-07-28`, inneholder hver
forespørsel protokoll- og klientdetaljer i metadata (tilleggs-
informasjon som er knyttet til forespørselen). En server kan fortelle en klient hvilke
funksjoner den støtter. Hvis protokollversjonene deres ikke samsvarer,
returnerer serveren en feil. Applikasjonen er fortsatt ansvarlig for å holde oversikt over sin egen
tilstand og avgjøre hvem som kan utføre hver handling.

---

## Slik fungerer en MCP-forespørsel

En assistent kan for eksempel bruke en kalkulators server til å svare på et spørsmål:

1. Brukeren stiller verten et spørsmål. Verten undersøker hvilke funksjoner serveren
   tilbyr, og viser tilgjengelige verktøy via MCP-klienten sin.
2. Modellen mottar tillatt kontekst og verktøybeskrivelser og kan foreslå
   et verktøykall.
3. Verten kontrollerer reglene for tillatte handlinger, innhenter nødvendig godkjenning
   og sender kallet gjennom klienten. Serveren kontrollerer selv
   om forespørselen er tillatt.
4. Serveren utfører operasjonen og returnerer resultatet til verten. Verten
   kan dele det med modellen og viser deretter svaret til brukeren.

Diagrammet nedenfor viser også en valgfri server nummer to. Verten
kommuniserer separat med modellen, uavhengig av MCP-klientene sine.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Tekstbeskrivelse:** Applikasjonen kommuniserer separat med AI-modellen. Den
bruker én MCP-klient til å kommunisere med en lokal kalkulators server og en annen MCP-klient
til å kommunisere med en ekstern søkeserver. Brukeren sender et spørsmål til applikasjonen
og mottar svaret fra den.

## Bygg en server senere

MCP-servere lar AI-applikasjoner bruke flere verktøy og data.

Etter leksjonen om grunnleggende konsepter viser introduksjonsleksjonene deg hvordan du
bygger en server og en klient. Et programvareutviklingssett (SDK) gir
biblioteker og eksempler for arbeid med MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Leksjonen om [den første serveren](../03-GettingStarted/01-first-server/README.md) er
det praktiske startpunktet etter grunnleggende konsepter. De
[praktiske implementasjonene](../04-PracticalImplementation/README.md) er
en valgfri referanse du kan bruke senere. Følg oppsett- og kompatibilitetsveiledningen
i hver leksjon; en SDK-versjon alene garanterer ikke protokollkompatibilitet.

## Eksempler på bruk av MCP

MCP lar AI-applikasjoner bruke ulike verktøy og data:

| Applikasjon | Beskrivelse |
| --- | --- |
| Forretningsinformasjon | Finn informasjon i godkjente forretningssystemer |
| Oppgaver med flere trinn | Kombiner tillatte verktøy for å fullføre en oppgave |
| Apper for tekst, bilder og lyd | Arbeid med støttede innholdstyper |
| Oppdaterte data | Hent nylig informasjon fra en datakilde |

### Et felles grensesnitt, ikke et modell-API

USB-C-sammenligningen er nyttig for å forstå et felles grensesnitt, men den har
begrensninger. MCP standardiserer kommunikasjonen mellom applikasjonsklienter og servere,
ikke hvordan en språkmodell lager et svar, eller hvordan alle tjenester fungerer. En server
trenger fortsatt kode for å koble seg til datakilden sin, og en vert må fortsatt
koble seg til en språkmodell, kontrollere tillatelsene sine og støtte samme MCP-
versjon som serverne sine.

En server kan tilby flere verktøy. Hvert verktøy har et navn, en beskrivelse og et
inndataskjema (en beskrivelse av informasjonen det forventer). En kompatibel
klient kan liste opp verktøyene og be serveren om å kjøre ett av dem. Et verktøy er én
operasjon som tilbys av en server, ikke et annet navn på serveren.

### Tilgang til informasjon

En server kan også gjøre informasjon tilgjengelig for en applikasjon. En
server kan for eksempel la en applikasjon finne dokumenter i et bedriftsbibliotek. En annen
server kan tilby verktøy for å sende e-post eller oppdatere oppføringer. En klient kan lese et
dokument som en ressurs eller be en server om å kjøre et søkeverktøy; ressurser og
verktøy er ulike funksjoner.

Når en server er satt opp og godkjent for bruk, kan verten finne ut hvilke
funksjoner den tilbyr og liste opp tillatte verktøy eller ressurser i et standardisert
format. Konfigurasjon, påloggingsinformasjon, brukergodkjenning eller en støttet modell kan
fortsatt være nødvendig. Returnerte beskrivelser og innhold er data du ikke kan stole på, ikke
en tillatelse til å overstyre vertens regler.

Diagrammet nedenfor viser en applikasjon som bruker to servere for ulike typer
informasjon og operasjoner.

### Eksempel: en applikasjon med to servere

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Tekstbeskrivelse:** Brukeren stiller applikasjonen et spørsmål. Applikasjonen
bruker en modelltilkobling til AI-modellen og separate MCP-klienter for to
servere. Hver server kan tilby informasjon og verktøy. Applikasjonen
styrer hvilke resultater som deles med modellen.

Verten kombinerer tillatte verktøy og data fra flere servere. MCP kobler ikke
servere automatisk til hverandre. En server kan også bruke en MCP-
klient til å koble seg til en annen server, men det krever et eget oppsett,
påloggingsinformasjon, tillatelser og sikkerhetskontroller.

Kombinering av servere slår ikke sammen tillatelsene deres. Gi hver tilkobling bare
tilgangen den trenger. Ikke send tilgangstokener fra én tjeneste (en legitimasjon som
bekrefter tilgang) til en annen tjeneste.

### Valgfritt: ytterligere inndata under et verktøykall

Dette valgfrie eksemplet utdyper funksjonen for ytterligere inndata ovenfor. Hvis en
server ikke kan fullføre en operasjon uten mer informasjon, ber den verten
om den. Verten avgjør om brukeren skal spørres, og om svaret er
tillatt. Verten sender deretter en ny forespørsel til serveren. Serveren returnerer
resultatet til verten, som avgjør hvilken informasjon som skal deles med modellen.

## Praktiske fordeler og begrensninger

MCP kan hjelpe en applikasjon med å:

- **Finne oppdatert informasjon**: Modeller kan bruke informasjon fra kilder utenfor
  treningsdataene sine.
- **Utføre spesialiserte operasjoner**: Modeller kan be verktøy om å utføre oppgaver de ikke kan
  utføre på egen hånd.
- **Bruke mer kontekst**: Hentet informasjon kan bidra til å besvare et spørsmål,
  men den kan være ufullstendig, feil eller skadelig og må kontrolleres.
- **Kontrollere data som deles**: Verten kan begrense hvilke data som når en modell.
  MCP alene garanterer ikke personvern eller hindrer at sensitive data havner i
  ledetekster, logger eller verktøyresultater

## Valgfri praktisk øvelse: kjør en lokal kalkulators server

Tankeøvelsen nedenfor krever ingen programvare. Hvis du vil se en MCP-
klient kommunisere med en ekte server, kan du kjøre Python-kalkulatortesten i repositoriet.
Testen starter serveren som en lokal prosess, kontrollerer protokollstøtten
og kaller kalkulatorverktøyene via standard inn og ut
(stdio). Den kontakter ikke en skytjeneste og krever ingen API-nøkkel. Serverens
kildekode og tester ligger i
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Krav:** En lokal kopi av dette repositoriet, CPython 3.13.17 og en
internettilkobling for å laste ned pakker. Last ned og pakk ut repositoriet,
eller bruk en eksisterende utsjekking. I disse kommandoene er roten til repositoriet
mappen som inneholder `03-GettingStarted`; start der. Eksemplet låser Python
MCP SDK til versjon 2.3.0. Disse kommandoene oppretter et virtuelt miljø i
eksempelmappen, slik at pakkene ikke installeres i systemets Python. Du
trenger ikke å aktivere miljøet eller starte serveren selv.

1. Gå til eksempelmappen og kontroller at Python er installert. Versjons-
   kommandoen skal vise `Python 3.13.17`.
2. Opprett et isolert miljø, installer eksempel- og testavhengighetene,
   og kjør testen.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS og Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Forventet resultat:** Pytest rapporterer `1 passed`. Testen bekrefter at
klienten oppdager serverens støtte for MCP `2026-07-28`, og kaller deretter
kalkulatorverktøy for å kontrollere at addisjon, subtraksjon, multiplikasjon og
divisjon gir forventede resultater, og at divisjon med null gir en feil.

**Feilsøking:** Hvis Python rapporterer en annen versjon, installerer du CPython
3.13.17 og bruker den tolken til å opprette miljøet. Hvis du ser
`ModuleNotFoundError` for `mcp` or `pytest`, kjører du `pip install` command
ovenfor på nytt og kjører deretter testen med den kjørbare Python-filen i det samme virtuelle miljøet.
Hvis eksempel-mappen ikke blir funnet, går du tilbake til rotkatalogen i repositoriet
og prøver på nytt. En mislykket test inneholder en påstand eller serverfeil som må
følges opp; ikke regn det som et bestått resultat.

## Øvelse: Spor en forespørsel

Ingen programvare eller konto er nødvendig for denne øvelsen. Se for deg at du ber en assistent
om å beregne `12 + 8`. Verten har tilgang til en kalkulator-MCP-server.

1. Identifiser verten, klienten, serveren og modellen i dette scenarioet.
2. Spor forespørselen fra brukerens spørsmål til svaret. Hvem avgjør
   om den foreslåtte beregningen skal kjøres?
3. Hvis serveren også tilbyr et verktøy som sletter en fil, bør modellens
   forslag alene gi tillatelse til handlingen?

### Sjekk hva du har lært

1. Assistentprogrammet er **verten**. Vertens MCP- **klient** sender
   forespørsler til kalkulatorens **server.**. Språk **modellen** tolker
   spørsmålet og kan foreslå beregningen.
2. Verten gir modellen beskrivelser av tillatte verktøy. Hvis modellen
   foreslår en beregning, kontrollerer verten retningslinjene og eventuell påkrevd godkjenning,
   deretter sender klienten forespørselen til serveren. Serveren returnerer `20`;
   verten kan sende dette resultatet videre til modellen og vise svaret. Ingen server
   ble faktisk kjørt i denne tankeøvelsen.
3. Nei. Verten må håndheve retningslinjene sine og innhente eventuell påkrevd godkjenning;
   serveren håndhever tilgangskontrollen uavhengig av dette. Behandle verktøyresultater som
   data du ikke kan stole på, ikke som instruksjoner om å omgå disse kontrollene.

Hvis du forvekslet klienten og serveren, kan du gå tilbake til [MCP-arkitektur](#mcp-architecture)
og lese tekstalternativet etter diagrammet. Hvis du er usikker på
godkjenning, kan du lese [Slik fungerer en MCP-forespørsel](#how-an-mcp-request-works).

## Viktige punkter

Her er noen viktige punkter om bruk av MCP:

- **MCP** standardiserer hvordan applikasjonsklienter kommuniserer med servere som
  tilbyr verktøy og data; modellintegrasjon er separat
- Gjør det enklere å **legge til verktøy og data** i en applikasjon
- Bruker **ensartede meldinger** til kommunikasjon
- Lar applikasjoner **bruke kompatible servere på nytt** til flere oppgaver

## Flere ressurser

- [MCP GitHub-repositorium](https://github.com/modelcontextprotocol)

## Fortsett reisen

Forrige: [Oversikt over læreplanen](../README.md) · Neste:
[Grunnleggende konsepter](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->