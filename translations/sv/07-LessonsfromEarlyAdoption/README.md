# Lärdomar från tidiga användare

[![Video som introducerar lärdomar från tidiga MCP-användare](../../../translated_images/sv/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Använd den versionshanterade källkoden nedan om videon visar äldre SDK-syntax.

MCP standardiserar åtkomst till verktyg, resurser och promptar. Det väljer inte en
modell, säkerställer inte efterlevnad av branschregler och gör inte i sig ett verktygs åtgärder säkra.
Den här modulen skiljer mellan **illustrativa utbildningsscenarier** och **dokumenterade
externa projekt**, och omvandlar sedan scenarierna till en körbar lokal applikation.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medelsvår, med vägledning för nybörjare. **Tid:** 20–40 minuter
för huvudlektionen och den lokala övningen, exklusive installation och nedladdningar. De
valfria projekten tar längre tid.

## Innan du börjar

Fortsätt från [Modul 06: Gemenskap och bidrag](../06-CommunityContributions/README.md).
Repetera begreppen och se till att du vet hur en värd, klient, server, ett verktyg, en resurs och en
prompt hänger ihop.
Om de här begreppen är obekanta kan du gå tillbaka till [Grundläggande begrepp](../01-CoreConcepts/README.md).
Den lokala övningen kräver Python och en terminal; dess
[installationsanvisningar](samples/python/README.md) anger versionerna. Inget moln-
konto eller verkliga kunddata behövs.

I den här lektionen är en **testfixtur** fast testdata, **modellroutning** innebär
att välja vilken modellleverantör som hanterar en begäran, och **auktorisering** innebär
att kontrollera om en identitet har rätt att utföra en åtgärd.
Ett **SDK** är ett programvaruutvecklingspaket, ett **schema** beskriver strukturen för
data, och en **transport** överför meddelanden mellan en klient och en server.
**JSON-RPC** är meddelandeformatet som MCP använder för förfrågningar, svar och
aviseringar; **metadata** är ytterligare information som är kopplad till ett meddelande.
En **cache** lagrar tillfälligt resultat för återanvändning; en **hyresgäst** är en
organisation eller annan isolerad kund.

Följ den här vägen: kör den lokala klienten, läs de tre scenarierna, kontrollera din
förståelse och välj sedan om du vill utforska
[Microsofts serverguide](microsoft-mcp-servers.md). Guiden är en valfri
avstickare innan du fortsätter till [Modul 10: Skapa MCP-arbetsflöden](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Lärandemål

När du har slutfört modulen kan du:

- Analysera krav för integrationer inom kundsupport, hälso- och sjukvård samt finans.
- Bygga och testa en MCP-applikation med verktyg, resurser och promptar.
- Skilja protokollfunktioner från värd-, leverantörs- och auktoriseringspolicyer.
- Utvärdera en extern implementation med hjälp av källor och körbara belägg.
- Utforma experiment för routning, promptadministration och granskad generering.

## Kör utbildningsapplikationen

Börja med [Python-exemplet](samples/python/README.md). Det använder det officiella
`mcp==2.3.0` SDK:t och enbart syntetiska data. Inget konto, API-nyckel, modellnedladdning,
patientjournal, databas eller betaltjänst behövs.

Servern [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) exponerar tre skrivskyddade verktyg, en resurs
och en prompt. Klienten [klient](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) startar servern via
standardinmatning och standardutmatning (stdio), upptäcker dess funktioner och anropar varje
funktion. Följ exempelprojektets README för att köra det en gång och ha sedan JSON-utdata
öppen medan du läser scenarierna nedan. Om upptäckten överskrider tidsgränsen kan du läsa
felsökningsavsnittet i exempelprojektet och använda de angivna förväntade värdena för att följa
begreppen medan du undersöker felet.

Ett körbart språk gör domänlektionerna jämförbara. För andra språk kan du
studera de fungerande implementationerna i den versionshanterade
[C# exempelkoden](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
och [Java-exemplet](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Det här är separata artefakter från modul 04, inte C-#/Java-implementationer av
scenarierna i modul 07.

### Vad som ändrades i protokollet

Ändringsloggen för [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
beskriver ändringarna som är relevanta för de här exemplen. SDK:t hanterar protokoll-
meddelanden så att applikationskoden kan fokusera på verktyg och data.

- Moderna förfrågningar är fristående; de kräver ingen
  `initialize`/`notifications/initialized` handskakning eller session på protokollnivå.
- `server/discover` annonserar versioner och funktioner som stöds.
- Varje förfrågan innehåller protokollversion och klientfunktioner i `_meta`.
  Resultat innehåller `resultType` för att ange deras typ. För resultat som kan cachas
  `ttlMs` anger färskhetstiden i millisekunder och `cacheScope` anger
  om ett svar är avsett att vara offentligt eller privat.
- Resurser som saknas ger JSON-RPC- `-32602`; revisioner som inte stöds ger `-32022`.
- Streamable HTTP-förfrågningar kräver `Mcp-Method` och, där det är tillämpligt, `Mcp-Name`.
  Det här exemplet använder stdio och **testar inte HTTP-rubriker eller fjärrauktorisering**.
- Nya applikationer bör inte använda de föråldrade Roots, Sampling eller Logging.
  Låt modellleverantörsanrop hanteras av applikationen och stdio-diagnostik skrivas till stderr.

SDK:t hanterar meddelandeomslagen. Python `Client(mode="2026-07-28")` i sig är inte
ett belägg för upptäckt: det läget skapar ett lokalt upptäcktsresultat. Exemplet
skickar uttryckligen en upptäcktsbegäran till underprocessen och använder det validerade svaret.
SDK:t kan även ha stöd för äldre klienter; detta är inte ett exempel på avvisning av äldre versioner.

## Tre illustrativa scenarier

Det här är **påhittade utbildningsscenarier**, inte berättelser om namngivna eller anonyma
kunder. De ligger inte bakom några uppmätta kostnadsminskningar, kliniska förbättringar,
förbättringar av driftsättningstiden eller efterlevnadscertifieringar.

### Scenario 1: Kundsupport för företag

**Problem:** Olika supportteam vill ge enhetliga svar samtidigt som de provar
olika modellleverantörer. Delad kunskap bör inte vara beroende av en modells
träningsdata eller ge modellen behörighet att uppdatera kundkonton.

**Applikationsdesign:** Gör godkända supportartiklar tillgängliga via ett skrivskyddat verktyg,
synliggör deras revisioner och exponera en återanvändbar granskningsprompt. Värden
väljer modellen och visar det föreslagna svaret för en granskare. Ett separat
verktyg för att skriva ärenden, om det läggs till senare, behöver en egen auktoriserings- och bekräftelsepolicy;
en prompt som ber om godkännande är inte en mekanism för att upprätthålla regler.

**Prova själv:** Hitta `support`i klientens utdata. Klienten anropar
`lookup_support_article` med `topic="billing"`.
Resultatet innehåller artikel- `KB-DEMO-001`och dess revision, fasta riktlinjer samt
`requires_human_review=true`. `account_access` Ämnet varnar för att be om
lösenord eller åtkomsttoken. Okända ämnen ger uttryckliga verktygsfel.

Prompten `review_support_response` innehåller den valda artikeln och revisionen.
Att hämta en prompt kör inte en modell och skickar inte ett kundsvar. Resursen
`training://scenarios` beskriver den fasta datamängden och datagränsen.

**Lärdom:** MCP standardiserar gränssnittet för godkänt sammanhang. Modellroutning,
lagring av autentiseringsuppgifter, cacheisolering, upprätthållande av granskning och behörigheter i ärendesystemet
förblir applikationens ansvar. Verktygsannoteringar är ledtrådar,
inte åtkomstkontroller.

**Designövning:** Föreslå en cache-nyckel som innehåller hyresgäst, artikelrevision,
auktoriseringskontext och modellkonfiguration. Förklara hur återkallad åtkomst
gör cachade svar ogiltiga. Cacha inte kundtext bara för att två
förfrågningar ser likadana ut.

**Mät innan du hävdar förbättringar:** Använd samma syntetiska frågor och
granskningskriterier för varje leverantör. Registrera svarens korrekthet, källhänvisningar,
fördröjning, token och faktiska prisunderlag separat. Exemplet anropar inga modeller,
så det ger inga belägg för modellkostnad eller svarskvalitet.

### Scenario 2: Hälsovårdsreferenser och mänsklig granskning

**Problem:** Ett kliniskt team vill öva på att granska AI-genererade sammanfattningar
utan att exponera patientdata eller förväxla hämtning av referenser med diagnos.

**Applikationsdesign:** Börja med ett fast fiktivt fall och tydlig proveniens.
En verklig driftsättning skulle kräva identitetsverifiering, auktorisering på journalnivå,
åtkomst enligt principen om minsta möjliga behörighet, regler för lagringstid och lämpligt skyddade gransknings-
händelser. En vårdorganisation måste självständigt bedöma tillämpliga juridiska,
kliniska och avtalsmässiga krav; en SDK-inställning kan inte intyga HIPAA-
efterlevnad.

**Prova själv:** Hitta `healthcare` i klientens utdata. Klienten anropar
`get_training_case` med `case_id="DEMO-001"` och returnerar ett
fiktivt arbetsflöde och tre granskningssteg: bekräfta testfixturen, jämför med
en godkänd källa och ta hjälp av kvalificerad klinisk granskning vid tolkning.
Det accepterar inte symtom, sjukdomshistorik, patientidentifierare eller godtyckliga frågor.
Andra fall-ID:n och saknade obligatoriska argument avvisas.

**Lärdom:** Definiera datagränsen innan du lägger till en anslutning till ett elektroniskt patientjournalsystem
(EHR) . Det här exemplet hämtar en utbildningsreferens; det
ställer inte diagnoser, rekommenderar inte behandling, integreras inte med ett EHR-system och visar inte klinisk
effektivitet.

**Designövning:** Rita upp auktoriseringsgränsen mellan värden, MCP-
servern och EHR-datalagret. Bestäm var den begärande vårdpersonalens
åtkomst ska verifieras vid **varje förfrågan**. Beskriv användbara granskningshändelser utan att placera
patienttext i diagnostikloggar.

**Mät innan du hävdar förbättringar:** Utvärdera källtrogenhet och utelämnad information med syntetiska
testfixturer som godkänts av kliniker. Exemplet fastställer inte klinisk säkerhet,
effekt i verkligheten eller juridisk efterlevnad: ingen klinisk studie, verklig
driftsättning eller efterlevnadsbedömning har genomförts.

### Scenario 3: Finansiell riskberäkning

**Problem:** Flera avdelningar behöver en reproducerbar beräkning med tydliga
indata och en spårbar formel, snarare än ogranskade tal som genererats av en modell.

**Applikationsdesign:** Låt deterministiska beräkningar utföras i applikationskod.
Exponera avgränsade indata och strukturerade utdata via MCP. Versionshantera formeln
oberoende av protokollet och bevara tillräcklig proveniens för granskning.

**Prova själv:** Hitta `finance` i klientens utdata. Klienten anropar
`estimate_demo_expected_loss` med dessa strängargument:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Demonstrationsformeln är exponering multiplicerat med sannolikheten för fallissemang,
multiplicerat med ett minus återvinningsgraden. Den förväntade förlusten är `"12.00"` USD.
Utdata innehåller indatasträngarna, `formula_version="demo-el-v1"`,
`synthetic=true`, och en begränsning som anger att detta inte är en kalibrerad risk
modell eller finansiell rådgivning.

Belopp anges som decimalsträngar från noll till `999999999.99`, med högst två
decimaler. Sannolikheter och återvinningsgrader ligger mellan noll och ett, med
högst fyra decimaler. Vetenskaplig notation, icke-ändliga värden och värden
utanför intervallet avvisas. `Decimal` aritmetik undviker fel från binär
flyttalsavrundning; slutbeloppet avrundas med metoden halva uppåt till cent.

**Lärdom:** En reproducerbar formel fastställer inte modellkalibrering,
rättvisa, myndighetsgodkännande eller lämplighet för utlåning eller investeringar.
Sådant kräver oberoende belägg och styrning.

**Designövning:** Lägg till en andra formelversion med syntetiska testfixturer.
Kräv uttryckligt val av version och regressionstester för avrundningsgränser.
Förklara hur en revisor skulle skilja en ändrad formel från ändrade indata.

**Mät innan du hävdar förbättringar:** Kontrollera kända utdata, gränsfall
och avvisningsbeteende. Testerna verifierar aritmetik och transportbeteende,
inte prediktiv riskprecision, bedrägeridetektion eller regelefterlevnad.

## Lär av dokumenterade externa projekt

Läs [Microsofts guide till MCP-servrar](microsoft-mcp-servers.md) för källor,
installationsbegränsningar och kompatibilitetsstatus för varje server. Ett offentligt kodarkiv
eller en webbsida som går att nå bevisar inte `2026-07-28` kompatibilitet på protokollnivå.

### Webbläsarautomatisering med Playwright MCP

Källkoden för [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beskriver webbläsarverktyg som använder strukturerade tillgänglighetsögonblicksbilder.
En tillgänglighetsögonblicksbild återger sidans tillgängliga element och
deras relationer som strukturerade data.
Använd utgivarens implementation i stället för att återskapa den med ett
påhittat `createServer` API.

Använd en isolerad webbläsarprofil och en tillfällig lokal sida för ett utbildningsexperiment.
Be först om navigering och inspektion, och jämför sedan eventuella genererade
tester med uttryckliga kontroller. Behandla sidinnehåll som opålitlig indata.
Webbläsaråtkomst kan exponera autentiseringsuppgifter och utföra skrivningar; MCP i sig isolerar inte
en webbläsare eller gör varje interaktion granskningsbar.

Innan du förlitar dig på Playwright MCP bör du kontrollera vilka protokollrevisioner och
webbläsarbeteenden som stöds i den version du använder; mät produktivitetseffekter
separat.

### Azure MCP och drift är olika frågor

Filen [Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beskriver verktyg för Azure-tjänster och separata alternativ för fjärrvärdskap.
Azure MCP Server är inte synonymt med hanterad drift av godtyckliga MCP-
applikationer. Använd dokumenterade distributionsmallar om du väljer att driftsätta;
det finns ingen körbar `mcp.microsoft.com/v1` anpassad resurs i den här lektionen.

Identifiera en skrivskyddad åtgärd och den minsta privilegierade
rollen som krävs innan du ansluter ett konto. Aktivera inte skrivåtgärder
bara för att utforska katalogen.

Kontrollera åtkomst till Azure-tjänster, driftsättning, identitetskonfiguration, molnets
behörighetsgränser och protokollrevisioner för din egen miljö.

### NLWeb och Foundry

Filen [NLWeb README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
beskriver konversationsbaserade webbplatsgränssnitt som använder strukturerat webbinnehåll och
en MCP-riktad `ask` funktion. Den presenterar proof of concept-implementationer,
inte någon allmän garanti för varje driftsättning.

Det [gamla experimentella Foundry-arkivet](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
hänvisar nu användare till en förhandsversion av en fjärrbaserad Foundry MCP Server. Följ inte
de gamla experimentella startinstruktionerna som om de gällde den aktuella tjänsten.

Kontrollera protokollstöd och produktionsberedskap för en specifik driftsättning;
anta inte att något av projekten har uppmätta kundresultat.

## Praktiska projekt

Det här är utökningsuppgifter, inte ytterligare färdiga eller testade exempel.
Börja lokalt med syntetiska testfixturer och simulerade leverantörer.

### Projekt 1: Skapa routning mellan flera modellleverantörer

**Mål:** Behåll ett MCP-gränssnitt samtidigt som du jämför tre modelladaptrar.

Implementera en routningspolicy på värdsidan med explicita leverantörs- och modell-ID:n.
Börja med tre deterministiska lokala stubbar och testa sedan otillgängliga leverantörer,
tidsgränser och olika svarsformat. Håll leverantörsuppgifter utanför
promptar och källkodshantering. Lägg till en tenantmedveten cache först när dess
ogiltigförklaringsregler har specificerats. Rapportera routningsbeslut, latens och fel utan att
logga känsliga begärandetexter.

**Acceptansunderlag:** Kör samma testfixturuppsättning genom varje adapter och visa
vilken leverantör som hanterade varje begäran, testa vidarebefordran av tidsgränser och visa
att en cachepost inte kan passera mellan tenanter eller behörighetsgränser. En instrumentpanel
är bara användbar om den återspeglar dessa mätningar snarare än påhittade besparingar.

### Projekt 2: Hantera godkända promptversioner

**Mål:** Versionshantera, granska och hämta promptar via ett enhetligt API.

Utöka supportscenariot med ett versionshanterat promptarkiv. Separera utkast och
godkända versioner, tillämpa godkännande i applikationskod och auktorisera läsningar
och ändringar oberoende av varandra. Inkludera promptversionen i utvärderingsposter.
För modern MCP ska verktygskatalogen inte vara beroende av en anslutnings tidigare
begäranden; åtkomst till skyddade data ska tillämpas vid körning.

**Acceptansunderlag:** Visa att en obehörig ändring misslyckas, att en icke godkänd
version inte kan levereras som godkänd och att en utvärdering kan återskapas
mot en angiven version. Använd endast ett lokalt testarkiv.

### Projekt 3: Generera innehåll med granskning

**Mål:** Bygg ett genereringsarbetsflöde med granskning, återkoppling och proveniens.

Använd supportverktyget och prompten för att förbereda kontext för en lokal modellstub.
Håll hämtat innehåll åtskilt från betrodda instruktioner. Lagra källans
revision, modellkonfiguration och granskarens beslut tillsammans med varje utkast.
Gör publicering till en separat, uttryckligen auktoriserad åtgärd; lägg inte till faktiska
e-post-, ärende- eller inläggsskrivningar för den här övningen.

**Acceptansunderlag:** Demonstrera generering av utkast, avvisade och godkända
granskningsvägar samt en indata som innehåller vilseledande inbäddade instruktioner.
Mät faktisk överensstämmelse med de fasta artiklarna, inte bara utdataflyt.

## Framtida inriktningar och forskning

Behandla dessa som frågor att undersöka, inte som implementerade protokollgarantier:

- Hur bör auktorisering och cacheaktualitet samverka mellan organisationer?
- Vilka multimodala arbetsflöden gynnas av MCP-resurser snarare än verktygsindata?
- Hur kan en värd jämföra schema-, behörighets- och versionsändringar innan en uppgraderad server
  aktiveras?
- Vilka belägg bör ett register kräva utöver en utgivares beskrivning?
- Hur bör en edge-driftsättning väga resursbegränsningar mot svarslatens?

Jämför förslag med den
[aktuella specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/)
och [tilläggen](https://modelcontextprotocol.io/extensions/overview).
Beskriv inte ett föreslaget efterlevnadstillägg eller en certifieringsprocess som en
funktion som redan finns.

## Kontrollera din förståelse

1. I klientutdata, vilket fält visar att sjukvårdsfallet är
   syntetiskt? Varför visar inte det resultatet klinisk effektivitet?
2. Kontrollera att `finance.expected_loss_usd` är `"12.00"`. Beräkna
   1,000 × 0.02 × (1 − 0.40) och jämför det med resultatet.
3. Om en prompt ber om mänskligt godkännande, vad mer måste applikationen göra
   innan ett svar publiceras?

**Kontrollera:** Sjukvårdsobjektets `synthetic` fält är `true`; en fiktiv
testfixtur är inte en klinisk studie. Beräkningen är 12 USD. Applikationen
måste själv tillämpa granskning och auktorisering: enbart prompttext
förhindrar inte en skrivning.

## Ytterligare övningar

1. Ersätt applikationens policy i ett scenario men behåll dess MCP-gränssnitt.
   Identifiera vilka tester som bör ändras och vilka som bör förbli oförändrade.
2. Skriv en teknisk specifikation för ett praktiskt projekt, inklusive datagränser,
   felbeteende och körbara acceptanskriterier.
3. Välj en extern server från den kompletterande guiden. Anteckna dess exakta version,
   värdversion, transport, upptäcktssvar och resultatet från ett skrivskyddat verktyg.
   Anteckna alla steg du inte kan köra och förklara varför.
4. Föreslå ett experiment inom en annan bransch. Skilj illustrativa mål från
   uppmätta resultat och ange vad som skulle motbevisa din hypotes.

## Ytterligare resurser

- [Officiellt Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Livscykel, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Auktorisering, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsofts MCP-projektkatalog](https://github.com/microsoft/mcp)

## Sammanfattning och nästa steg

Exemplet använder MCP för att exponera syntetiska referenser och deterministisk
aritmetik. Applikationen ansvarar fortfarande för behörigheter, granskning och eventuella modell-
anrop. Källbeskrivningar av externa servrar fastställer inte kompatibilitet
eller säkerhet.

Utforska eventuellt [Microsofts serverguide](microsoft-mcp-servers.md), eller
fortsätt den guidade resan till [Modul 10: Bygg MCP-arbetsflöden](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->