# Udrulningsstrategier

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Dette trin pakker [den delte lokale app](../solution/README.md), og
definerer en separat acceptøvelse for ekstern udrulning.
Afsæt 45–90 minutter, eksklusive opsætning og klargøring. Læs
[testvejledningen](../08-Testing/README.md) først. Opbygning af det valgfrie image kræver
Docker; adgang til en reel database kræver lab 04. Ekstern udrulning er en design-
øvelse, der kræver yderligere implementering og godkendte Azure-ressourcer.

## Læringsmål

- Pak serveren med et container-build i flere trin.
- Planlæg udrulning til Azure Container Apps med sikker netværkskonfiguration.
- Konfigurer PostgreSQL-tilgængelighed og gendannelse.
- Design udrulningspipelines og godkendelsesporte.
- Skalér ud fra målte ressourcegrænser.
- Overvåg udrulninger, og øv tilbagerulning.

## Pak stdio-appen

Læs [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) og
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Buildet bruger CPython 3.13.17,
installerer fastlåste direkte afhængigheder i et virtuelt miljø i build-trinnet,
og kopierer kun runtime-kildekode til et endeligt image, der ikke køres som root. Det udelader `.env`,
testfiler, caches og det lokale virtuelle miljø.

Fra `solution`, på en maskine, hvor du har valgt at installere Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Den anden kommando er en stdio-proces, der venter på en MCP-klient. Den
eksponerer ikke en port og opretter ikke en HTTP-tjeneste. Få en kompatibel vært til at starte
`docker run --rm --interactive` den med videresendelse af miljøvariabler, eller send den forespørgsler
via en testklient. Brug ikke en pseudo-TTY, da den kan ødelægge stdio-indramningen.

Databaseruten skal være tilgængelig **fra containeren**; containeren
`localhost` er ikke værtens PostgreSQL-lytter. Brug en godkendt privat
forbindelse og korrekt TLS-konfiguration. Eksponér ikke en delt database på
alle grænseflader, blot for at få eksemplet til at oprette forbindelse.

Salgs-/skemaets/sundhedsværktøjer kræver ikke legitimationsoplysninger fra udbyderen. Container-
søgning kræver desuden en godkendt ikke-interaktiv Entra-legitimationsoplysning eller en
administreret identitet på en egnet vært. En udviklers Azure CLI-login på værten
findes ikke automatisk i imaget. Indlejr aldrig legitimationsoplysninger i lag.

Byg, kør og scan containeren i dit miljø. En syntaktisk gyldig
Dockerfile beviser ikke, at basis-imaget, binære wheels eller containernetværket
fungerer på alle platforme.

## Design en ekstern udrulning til Container Apps

Azure Container Apps forventer en ingress-/arbejdsbelastning, der lytter; en stdio-proces
er ikke en netværksserver. Udrul ikke dette image bag offentlig ingress, og
kald det ikke et fungerende MCP-endepunkt. **Ingress** er den rute, hvorigennem netværks-
anmodninger kommer ind i en tjeneste; en **lytter** accepterer disse anmodninger på en port.

For den eksterne udvidelsesøvelse skal du først implementere og teste
[HTTP-autoriseringsgrænsen](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Brug det aktuelle, tilstandsløse Streamable HTTP-program fra det officielle SDK med identitet, der er afgrænset til hver anmodning. Gør autoriseringsmetadata offentlige som krævet, beskyt værktøjsruter,
og valider Host
og/Origin i det rette lag. Brug ikke forbindelsesaffinitet, en sessionscookie eller en instansglobal lejer til at overføre autoritet.
(

Ved hjælp af godkendte Azure-værktøjer og en gennemgået infrastrukturskabelon:

1. Vælg det ønskede abonnement/ressourcegruppe, region, privat netværk,
   containerregister og budget. Gennemgå de foreslåede ændringer, før ressourcer oprettes.
1. Byg/og scan et image til den godkendte HTTP-udvidelse; registrer dets uforanderlige
   digest, afhængighedsopløsning, kildekoderevision og protokolbevis.
1. Klargør PostgreSQL Flexible Server med privat forbindelse og TLS,
   aktivér en godkendt version af pgvector-udvidelsen, og adskil identiteter til klargøring,
   dataindlæsning og skrivebeskyttet runtime.
1. Konfigurer administreret identitet til Azure OpenAI-adgang og hemmelighedsreferencer for
   eventuelle resterende legitimationsoplysninger. Gem ikke forbindelsesstrenge i kildekontrol.
1. Konfigurer Container Apps-lytteren/målport, eksplicit ingress-politik,
   anmodningstimeouts, ressourcegrænser og metadata for autorisationsserveren.
1. Udrul til et begrænset stagingmiljø, og udfør protokol-, token-,
   Origin-/Host-, lejerisolations-, annullerings- og afhængighedsfejltests.
1. Promovér kun, når disse kontroller er bestået; behold det forrige image/og konfiguration
   til tilbagerulning. Fjern ubrugte øvelsesressourcer ved hjælp af den godkendte proces.

Dette er operatørvejledte opgaver, ikke kommandoer til klargøring, der udføres, eller en
produktionsklar infrastrukturskabelon. Der oprettes ingen Azure-ressource eller fakturerbar
udrulning af standardlabtestene.

## Afgræns skalering og tilgængelighed

Beregn det samlede potentielle antal forbindelser som **antal replikaer gange poolens maksimum**,
med plads til administration, migreringer og dataindlæsning. Skalér ud fra
målt samtidig arbejde, ventetid i poolen, latenstid og udbyderkvote, ikke
alene CPU-forbrug. Undgå retry-storme efter begrænsning fra udbyderen eller databasefailover.

Aktivér organisationens krævede PostgreSQL-højtilgængelighed (HA),
gendannelse til et bestemt tidspunkt,
vedligeholdelsesvindue og opbevaring af sikkerhedskopier. Test gendannelse og failover mod
det faktiske serviceniveau; HA-tilgængelighed er ikke en garanti for applikationens
korrekthed. Skrivebeskyttede applikationstransaktioner kræver stadig sikre retry- og
annulleringspolitikker.

## Definer en udrulningspipeline

Brug CI til at installere/og teste appen, parse SQL-/konfiguration, bygge og scanne
imaget og udgive et uforanderligt artefakt. Hold udrulning i et beskyttet trin
med eksplicit miljøgodkendelse, afgrænset identitet og kriterier for tilbagerulning.
Videregiv ikke beskyttede hemmeligheder til jobs, der kører ikke-betroet kode.

Efter udrulning skal du overvåge fejlraten for værktøjer, p95-latenstid, ventetid i databasepoolen,
begrænsning fra udbyderen og afvisninger af lagerisolering. Bekræft protokolrevisionen
igen ved den faktiske ingress; en lokal SDK-test beviser ikke gatewayadfærd.

## Øvelse

Skriv en acceptregistrering for en staging-udrulning: kildekoderevision, image-
digest, tjenesteindstillinger, udsteder for autentificering/målgruppe/scopes, databaserolle, replika-
og forbindelsesgrænser, udførte negative tests, dokumentation for gendannelse og ansvarlig for
tilbagerulning. Beskriv ikke udrulningen som produktionsklar, før de krævede
kontroller er gennemført.

Test din forståelse: Det medfølgende image bruger stdio og har ingen HTTP-
lytter. En offentlig ingress alene kan ikke gøre det til en autentificeret MCP-server.

## Valgfrit: kør samme kald på to reelle replikaer

[Kør samme kald på to reelle replikaer](two-replicas/README.md) (45-60 min)
starter to separate serverprocesser bag en round-robin-proxy med ét
delt lager. Du genstarter en replika midt i sekvensen, prøver sikkert igen med en
operationsnøgle, følger ét W3C-spor på tværs af begge replikaer og omsætter målte
antal til omkostningsinput. Azure Container Apps-skabelonen er valgfri og
budgetbegrænset; de evaluerede kontroller køres lokalt.

## Det, du har lært

Pakning, netværksbetjening, autentificering og cloud-drift er forskellige
opgaver. [Forrige: VS Code-integration](../09-VS-Code/README.md) |
[Næste: overvågning](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->