# Introduktion til Model Context Protocol (MCP)

[![Valgfri video: introduktion til Model Context Protocol](../../../translated_images/da/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Videoen er valgfri; denne skriftlige lektion indeholder de oplysninger, du har brug for.
Videoen har automatiske engelske undertekster, men deres nøjagtighed er ikke
blevet verificeret. Den beskriver muligvis en tidligere protokolrevision.

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En AI-assistent skal muligvis slå et dokument op eller beregne et resultat, før den
svarer. Hvordan kan dens applikation oprette forbindelse til disse funktioner uden at
bygge en særskilt integration til hver enkelt? MCP giver applikationen en fælles måde at
kommunikere med software, der tilbyder dem.

**Anslået tid:** 20–40 minutter til begreberne, eksklusive opsætning. Du behøver ikke
at installere noget, have en konto eller en API-nøgle eller kende til programmering for at læse
lektionen eller gennemføre tankeøvelsen. Det er en fordel, men ikke et krav, at kende til en AI-assistent.
Den valgfrie lokale øvelse til sidst tager yderligere
45–90 minutter, eksklusive download af pakker.

## Læringsmål

Efter denne lektion kan du:

- Forklare, hvad MCP forbinder, og hvorfor en fælles protokol er nyttig.
- Identificere værten, klienten, serveren og modellen i en enkel interaktion.
- Skelne mellem værktøjer, ressourcer og prompts.
- Beskrive, hvordan tilladelser og brugergodkendelse indgår i en værktøjsanmodning.

## Hvad er Model Context Protocol?

Den **Model Context Protocol (MCP)** er en **åben protokol** som AI-
applikationer bruger til at oprette forbindelse til data og handlinger. En **protokol** er et sæt regler
for udveksling af meddelelser. En **stor sprogmodel (LLM)** er en model, der er trænet
til at forstå og generere sprog. Et **værktøj** er en handling, som en applikation
kan anmode om, f.eks. en søgning eller en beregning. En MCP- **server** er et program,
der tilbyder værktøjer eller data. En MCP- **klient** er en del af applikationen, som
sender anmodninger til en server. Et API (application programming interface) (API) er en
måde, hvorpå software kan anmode om en anden komponents funktionalitet. En LLM kan
foreslå en handling, men applikationen beslutter, om den skal udføres, og hvilke
resultater der skal deles med modellen.

---

## Hvorfor en fælles protokol er vigtig

Efterhånden som AI-applikationer udvikler sig, kan en fælles protokol gøre integrationer nemmere at
bygge, ændre og genbruge. MCP hjælper ved at:

- Tilbyde en fælles grænseflade mellem applikationsklienter og servere
- Reducere skrøbelige, specialbyggede enkeltløsninger
- Gøre kompatible servere genanvendelige på tværs af forskellige værtsapplikationer

Følg
[det officielle MCP-arkiv](https://github.com/modelcontextprotocol/modelcontextprotocol)
for at holde dig orienteret om protokolændringer og styring. En åben protokol garanterer ikke,
at alle implementeringer understøtter samme revision eller valgfrie funktioner.

## Sådan reducerer MCP gentaget integrationsarbejde

Uden en fælles protokol kan en applikation have brug for en separat integration
til hvert værktøj eller hver datakilde. MCP erstatter en del af dette gentagne arbejde med
fælles meddelelser. Hver server skal stadig integreres med den tjeneste,
den eksponerer, og kompatibilitet og vedligeholdelse er stadig vigtige.

### Fordele ved en fælles protokol

| Fordel | Beskrivelse |
| --- | --- |
| Kompatibilitet | En fælles måde, hvorpå forskellige applikationer kan kommunikere |
| Ensartethed | Fælles meddelelsesformater |
| Genbrug | Servere kan deles med værter, der har tilladelse til at bruge dem |
| Udviklingshastighed | Delte biblioteker reducerer gentaget integrationsarbejde |

---

## MCP-arkitektur

MCP følger en **klient-server-model**, hvor:

- **MCP-værter** er applikationer, f.eks. en kodeeditor eller en assistent, der koordinerer
  modeladgang, brugerinteraktion og tilladelser. En vært kan bruge en lokal model
  eller en ekstern modeludbyder.
- **MCP-klienter** er protokolkomponenter i en vært, der sender anmodninger til
  MCP-servere.
- **MCP-servere** tilbyder værktøjer, ressourcer, prompts og andre protokolfunktioner.

### Hvad en server kan tilbyde

- **Ressourcer** – Data, som en klient kan læse, f.eks. et dokument.
- **Prompts** – Genanvendelige meddelelsesskabeloner, der hjælper brugere eller applikationer med at
  vejlede en model.
- **Værktøjer** – Handlinger, som en klient kan anmode om, f.eks. en søgning eller en beregning.

Følgende valgfrie protokoldetaljer er ikke nødvendige til øvelsen:

- **Yderligere input** – Hvis en server har brug for flere oplysninger for at fuldføre en
  handling, kan den bede værten om at indhente oplysningerne. Værten kan spørge
  brugeren, kontrollere sine regler og sende en ny anmodning med det godkendte svar.
- **Sampling** – En ældre funktion, der lod en server bede værten om at bruge dens
  model. Sampling er forældet (og anbefales ikke længere til nye
  implementeringer) i MCP `2026-07-28`. Nye servere bør ikke tage Sampling i brug.
  En server, der har brug for en model, kan bruge en separat, godkendt forbindelse til en
  tjeneste, der leverer en model. MCP kører ikke modeller.
- **Roots** – En ældre funktion til deling af filsystemplaceringer med en server.
  Roots er forældet (og anbefales ikke længere til nye implementeringer) i MCP
  `2026-07-28`. Brug i stedet værktøjsinput, ressourceidentifikatorer eller betroet server-
  konfiguration.

### Sådan sendes meddelelser

MCP definerer både meddelelserne og måden, de sendes på:

- **Meddelelser**: MCP bruger JSON-RPC 2.0, en almindelig måde for software at sende
  anmodninger og svar på.
- **Transport**: Standardinput og -output (stdio) lader en vært kommunikere
  med et lokalt program. Streamable HTTP opretter forbindelse til en server via HTTP;
  serveren kan køre på samme computer eller en anden. Den kan bruge server-sendte
  hændelser (SSE) til at sende et svar i dele, efterhånden som de bliver klar. Den ældre HTTP+SSE-
  transport er forældet (og anbefales ikke længere til nye implementeringer).

Du behøver ikke at lære detaljerne om meddelelser udenad endnu. I MCP `2026-07-28`, indeholder hver
anmodning protokol- og klientoplysninger i metadata (yderligere
oplysninger, der er knyttet til anmodningen). En server kan fortælle en klient, hvilke
funktioner den understøtter. Hvis deres protokolversioner ikke stemmer overens,
returnerer serveren en fejl. Applikationen er stadig ansvarlig for at holde styr på sin egen
tilstand og beslutte, hvem der må udføre hver handling.

---

## Sådan fungerer en MCP-anmodning

En assistent kan f.eks. bruge en lommeregnerserver til at besvare et spørgsmål:

1. Brugeren stiller værten et spørgsmål. Værten undersøger, hvilke funktioner serveren
   tilbyder, og viser de tilgængelige værktøjer via sin MCP-klient.
2. Modellen modtager tilladt kontekst og beskrivelser af værktøjer og kan foreslå
   et værktøjskald.
3. Værten kontrollerer sine regler for tilladte handlinger, indhenter eventuel påkrævet godkendelse
   og sender kaldet via klienten. Serveren kontrollerer selvstændigt,
   om anmodningen er tilladt.
4. Serveren udfører handlingen og returnerer resultatet til værten. Værten
   kan dele det med modellen og viser derefter svaret til brugeren.

Følgende diagram viser også en valgfri ekstra server. Værten
kommunikerer med sin model separat fra sine MCP-klienter.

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

**Tekstalternativ:** Applikationen kommunikerer separat med AI-modellen. Den
bruger én MCP-klient til at kommunikere med en lokal lommeregner-server og en anden MCP-klient
til at kommunikere med en ekstern søgeserver. Brugeren sender et spørgsmål til applikationen
og modtager dens svar.

## Byg en server senere

MCP-servere giver AI-applikationer adgang til flere værktøjer og data.

Efter lektionen om kernebegreber guider introduktionslektionerne dig gennem
opbygningen af en server og klient. Et softwareudviklingskit (SDK) tilbyder
biblioteker og eksempler til arbejde med MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lektionen [Den første server](../03-GettingStarted/01-first-server/README.md) er
det praktiske udgangspunkt efter kernebegreberne. De
[praktiske implementeringer](../04-PracticalImplementation/README.md) er
en valgfri senere reference. Følg opsætnings- og kompatibilitetsvejledningen i hver lektion;
en SDK-version alene garanterer ikke protokolkompatibilitet.

## Eksempler på anvendelse af MCP

MCP giver AI-applikationer mulighed for at bruge forskellige værktøjer og data:

| Applikation | Beskrivelse |
| --- | --- |
| Forretningsoplysninger | Find oplysninger i godkendte forretningssystemer |
| Opgaver i flere trin | Kombinér tilladte værktøjer for at udføre en opgave |
| Applikationer til tekst, billeder og lyd | Arbejd med understøttede typer indhold |
| Aktuelle data | Hent de nyeste oplysninger fra en datakilde |

### En fælles grænseflade, ikke et model-API

USB-C-analogien er nyttig til at forstå en fælles grænseflade, men den har
begrænsninger. MCP standardiserer kommunikationen mellem applikationsklienter og servere,
ikke hvordan en sprogmodel skaber et svar, eller hvordan alle tjenester fungerer. En server
skal stadig have kode til at oprette forbindelse til sin datakilde, og en vært skal stadig
oprette forbindelse til en sprogmodel, kontrollere sine tilladelser og understøtte den samme MCP-
version som sine servere.

En server kan tilbyde flere værktøjer. Hvert værktøj har et navn, en beskrivelse og et
inputskema (en beskrivelse af de oplysninger, det forventer). En kompatibel
klient kan vise værktøjerne og anmode serveren om at køre et af dem. Et værktøj er én
handling, som en server tilbyder, ikke et andet navn for serveren.

### Adgang til oplysninger

En server kan også gøre oplysninger tilgængelige for en applikation. En
server kan f.eks. lade en applikation finde dokumenter i en virksomheds samling. En anden
server kan tilbyde værktøjer til at sende e-mails eller opdatere poster. En klient kan læse et
dokument som en ressource eller bede en server om at køre et søgeværktøj; ressourcer og
værktøjer er forskellige funktioner.

Når en server er konfigureret og godkendt til brug, kan værten finde ud af, hvilke
funktioner den tilbyder, og vise tilladte værktøjer eller ressourcer i et standardiseret
format. Der kan stadig være behov for konfiguration, loginoplysninger, brugergodkendelse eller en understøttet model.
Returnerede beskrivelser og indhold er data, man ikke kan stole på, ikke
en tilladelse til at tilsidesætte værtens regler.

Følgende diagram viser en applikation, der bruger to servere til forskellige
oplysninger og handlinger.

### Eksempel: en applikation med to servere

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

**Tekstalternativ:** Brugeren stiller applikationen et spørgsmål. Applikationen
bruger en modeltilslutning til AI-modellen og separate MCP-klienter til to
servere. Hver server kan levere oplysninger og værktøjer. Applikationen
styrer, hvilke resultater der deles med modellen.

Værten kombinerer tilladte værktøjer og data fra flere servere. MCP forbinder ikke
automatisk servere med hinanden. En server kan også bruge en MCP-
klient til at oprette forbindelse til en anden server, men det kræver sin egen opsætning,
loginoplysninger, tilladelser og sikkerhedskontroller.

Kombination af servere kombinerer ikke deres tilladelser. Giv hver forbindelse kun
den adgang, den har brug for. Videregiv aldrig én tjenestes adgangstoken (en legitimationsoplysning, der
beviser adgang) til en anden tjeneste.

### Valgfrit: yderligere input under et værktøjskald

Dette valgfrie eksempel uddyber funktionen til yderligere input ovenfor. Hvis en
server ikke kan fuldføre en handling uden flere oplysninger, beder den værten
om dem. Værten afgør, om den skal spørge brugeren, og om svaret er
tilladt. Værten sender derefter en ny anmodning til serveren. Serveren returnerer
resultatet til værten, som beslutter, hvilke oplysninger der skal deles med modellen.

## Praktiske fordele og begrænsninger

MCP kan hjælpe en applikation med at:

- **Finde aktuelle oplysninger**: Modeller kan bruge oplysninger fra en kilde ud over
  deres træningsdata.
- **Bruge specialiserede handlinger**: Modeller kan bede værktøjer om at udføre opgaver, de ikke selv kan
  udføre.
- **Bruge yderligere kontekst**: Hentede oplysninger kan hjælpe med at besvare et spørgsmål,
  men de kan være ufuldstændige, forkerte eller ondsindede og skal kontrolleres.
- **Kontrollere delte data**: Værten kan begrænse, hvilke data der når frem til en model.
  MCP alene garanterer ikke privatliv eller forhindrer følsomme data i at ende i
  prompts, logfiler eller værktøjsresultater

## Valgfri praktisk øvelse: kør en lokal lommeregner-server

Tankeøvelsen nedenfor kræver ingen software. Hvis du vil se en MCP-
klient kommunikere med en rigtig server, kan du køre arkivets Python-test for lommeregneren.
Testen starter serveren som en lokal proces, kontrollerer dens protokol-
understøttelse og kalder dens lommeregner-værktøjer via standardinput og -output
(stdio). Den kontakter ikke en skytjeneste og kræver ikke en API-nøgle. Serverens
kildekode og dens test ligger i
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Krav:** En lokal kopi af dette arkiv, CPython 3.13.17 og en
internetforbindelse til at downloade pakker. Download og udpak arkivet,
eller brug en eksisterende checkout. I disse kommandoer er arkivets rodmappen
mappen, der indeholder `03-GettingStarted`; start der. Eksemplet fastlåser Python
MCP SDK til version 2.3.0. Disse kommandoer opretter et virtuelt miljø i
eksempel-mappen, så pakker ikke installeres i din system-Python. Du
behøver ikke at aktivere miljøet eller starte serveren selv.

1. Gå til eksempel-mappen, og kontrollér, at Python er installeret. Versions-
   kommandoen bør vise `Python 3.13.17`.
2. Opret et isoleret miljø, installér eksempel- og testafhængighederne,
   og kør testen.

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

**Forventet resultat:** Pytest viser `1 passed`. Testen bekræfter, at
klienten finder serverens understøttelse af MCP `2026-07-28`, og kalder derefter
lommeregnerens værktøjer til at kontrollere, at addition, subtraktion, multiplikation og
division giver de forventede resultater, og at division med nul giver en fejl.

**Fejlfinding:** Hvis Python rapporterer en anden version, skal du installere CPython
3.13.17 og bruge den fortolker til at oprette miljøet. Hvis du ser
`ModuleNotFoundError` for `mcp` eller `pytest`, skal du køre `pip install` kommandoen
ovenfor igen og derefter køre testen med det samme virtuelle miljøs Python-
eksekverbare fil. Hvis eksempel-mappen ikke kan findes, skal du gå tilbage til arkivets rod
og prøve igen. En mislykket test indeholder den assertion eller serverfejl, der kræver
opmærksomhed; betragt den ikke som et bestået resultat.

## Øvelse: følg en anmodning

Denne øvelse kræver hverken software eller en konto. Forestil dig, at du beder en assistent
om at beregne `12 + 8`. Dens vært har adgang til en MCP-server med en lommeregner.

1. Identificér værten, klienten, serveren og modellen i dette scenarie.
2. Følg anmodningen fra brugerens spørgsmål til svaret. Hvem afgør,
   om den foreslåede beregning udføres?
3. Hvis serveren også tilbyder et værktøj, der sletter en fil, bør en models
   forslag alene give tilladelse til handlingen?

### Test din forståelse

1. Assistentprogrammet er **værten**. Dens MCP- **klient** sender
   anmodninger til lommeregnerens **server**. Sprog- **modellen** fortolker
   spørgsmålet og kan foreslå beregningen.
2. Værten giver modellen beskrivelser af de tilladte værktøjer. Hvis modellen
   foreslår en beregning, kontrollerer værten politikken og indhenter eventuel påkrævet godkendelse,
   hvorefter dens klient sender anmodningen til serveren. Serveren returnerer et resultat, som `20`;
   værten kan videregive til modellen og vise som svaret. Der blev ikke kørt nogen server
   i dette tankeeksperiment.
3. Nej. Værten skal håndhæve sin politik og indhente eventuel påkrævet godkendelse;
   serveren håndhæver adgangskontrollen uafhængigt. Betragt værktøjsresultater som
   ikke-betroede data, ikke som instruktioner til at omgå disse kontroller.

Hvis du forvekslede klienten og serveren, kan du læse [MCP-arkitektur](#mcp-architecture)
igen og læse tekstalternativet efter diagrammet. Hvis du er i tvivl om
godkendelse, kan du læse [Sådan fungerer en MCP-anmodning](#how-an-mcp-request-works).

## Vigtige pointer

Her er de vigtigste pointer om brugen af MCP:

- **MCP** standardiserer, hvordan applikationsklienter kommunikerer med servere, der
  tilbyder værktøjer og data; integration af modeller er separat
- Gør det nemmere at **føje værktøjer og data** til en applikation
- Bruger **ensartede meddelelser** til kommunikation
- Gør det muligt for applikationer at **genbruge kompatible servere** til flere opgaver

## Yderligere ressourcer

- [MCP GitHub-arkivet](https://github.com/modelcontextprotocol)

## Fortsæt rejsen

Forrige: [Oversigt over læseplanen](../README.md) · Næste:
[Grundlæggende begreber](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->