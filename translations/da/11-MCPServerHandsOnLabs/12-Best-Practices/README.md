# Bedste praksis og optimering

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfri Inspector **2.18.0**.
Fuldfør [den fælles løsning](../solution/README.md) før afslutningsopgaven.
Afsæt 45–90 minutter, eksklusive opsætning og klargøring. Gennemgå de foregående
øvelser først. Opgaverne med live-hentning, database, pakning og cloud kræver
de respektive valgfrie afhængigheder.

## Læringsmål

- Anvend målte ydeevneoptimeringer.
- Styrk grænserne for applikation, identitet, netværk og database.
- Design skalerbare implementeringsmønstre.
- Etabler procedurer for overvågning, vedligeholdelse og gendannelse.
- Kontrollér omkostningerne uden at skjule fejl.
- Bidrag med reproducerbare forbedringer til MCP-fællesskabet.

## Optimér ud fra dokumentation

Bevar grænserne for navngivne forespørgsler og lejere under finjusteringen. Begynd med
forespørgselsplaner, ventetid i forbindelsespuljen og udbyderens latenstid på et kendt datasæt. Bevar præcise
resultater og isolering af lejere, når du sammenligner et indeks, en cache eller en rangeringsændring.

Deaktivér ikke sekventielle scanninger globalt, angiv ikke privilegerede serverindstillinger ved
almindelige udtag fra forbindelsespuljen, og udvid ikke puljegrænser alene ud fra CPU-antallet. Medregn
hver replika, indlæsningsproces, vedligeholdelsesopgave og nedstrømskvote.
Timeout og annullering skal rulle tilbage og frigive forbindelser.

Caching skaber en ny datagrænse. Nøgleresultater efter lejer, autorisationsrelevant
identitet/politikversion, forespørgselsargumenter og model/korpusversion, hvor det er relevant.
Begræns cachens størrelse og levetid. Tilbagekaldelse og dataopdateringer kræver ugyldiggørelse.
Undervisningsappen undgår bevidst en procesglobal resultat-/embedding-cache,
så ingen skjult cache kan lække resultater fra ét datalager til et andet.

## Bevar sikkerhedsmodellen

Gennemgå [sikkerhedsøvelsen](../02-Security/README.md) før du eksponerer et netværks-
slutpunkt. En tjekliste til produktion omfatter aktuelle OAuth-metadata/PKCE/ressource-
indikatorer, præcis validering af udstederens svar, målgruppekontroller, ingen
Host-/Origin-/DNS-beskyttelse, mindst mulige rettigheder, parametriseret SQL,
lejerbeskyttede nøgler og reelle negative RLS-tests.

Intet model-/eller værktøjsargument giver adgang til datalageret. Et fortsættelseshåndtag skal være
eksplicit, bundet til den kaldende part, afgrænset, tidsbegrænset og kunne tilbagekaldes, og autorisationen skal
kontrolleres igen ved hver brug. Gør aldrig requestState, discovery, en databaseindstilling
eller en vedvarende forbindelse til en identitetsoplysning.

Hold identiteter til runtime, indlæsning, migrering, sikkerhedskopiering og implementering adskilt.
Rotér legitimationsoplysninger ved hjælp af den godkendte arbejdsgang for operatører, og kontrollér, at gamle
legitimationsoplysninger og/håndtag ikke længere virker. Rotér ikke rigtige legitimationsoplysninger, og svækk ikke
sikkerhedsindstillinger som en del af en tutorials standardtestkommando.

## Planlæg pålidelig drift

Udrul uforanderlige artefakter sammen med deres kilderevision, afhængighedsafklaring,
udførte testdokumentation og kendte mangler. Kontrollér protokoladfærden igen efter SDK-
opgraderinger: discovery, påkrævede resultattyper, versionsfejl, MRTR og anmodnings-
metadata er observerbar adfærd, ikke blot et flueben ved pakkeversionen.

Vedligehold en afprøvet vejledning til sikkerhedskopiering og/gendannelse, en failoverplan, et artefakt til tilbagerulning,
en ansvarlig på vagt, en opbevaringspolitik og en begrænset politik for gentagne forsøg. Budgettér til logfiler,
databaselagring,/indekser, embeddings, netværk og ubrugt kapacitet. En udbyder-
fejl giver ikke tilladelse til at returnere opdigtede embeddings eller hævde, at et tomt resultat er
vellykket.

Cloudimplementering, interoperabilitet med værter og servicemål kræver
kontroller i det tilsvarende miljø.

## Afsluttende vurdering

| Opgave | Dokumentation for godkendelse |
| --- | --- |
| Start den officielle klient | Aktuel discovery samt en struktureret rapport med forventede seed-totaler |
| Demonstrér MRTR | Spørgerunde uden databasearbejde; acceptér og annullér udfald |
| Afvis et uautoriseret datalager | Ingen kald til repository-/udbyderen og en eksplicit fejl |
| Kontrollér SQL-bindingens/kontekst | Offline-kontrakttests samt en reel RLS-test med en forbindelsespulje på én forbindelse |
| Sammenlign hentning | Autoriserede semantiske/hybridresultater og et målt relevanssæt med reelle embeddings |
| Finjustér en forespørgsel | Før-/og efterplaner, samme korrekthed og realistiske latenstidsdata |
| Pak appen | Gennemgået indhold af image, ikke-root-runtime og ingen indlejrede legitimationsoplysninger |
| Design ekstern implementering | Afprøvet token-/Origin-/og lejergrænse før eksponering for ingress |
| Øv driften | Gendannelsesresultat, kriterier for tilbagerulning, alarmansvarlig og redigeret telemetri |

Gennemfør alle relevante kontroller, før du betragter afslutningsopgaven som fuldført.
At offline-testpakken består, dokumenterer ikke i sig selv live-database-/eller cloudadfærd
eller produktionsparathed.

## Bidrag ansvarligt

Indsend ændringer med en minimal reproduktion, den aktuelle SDK-/specifikationsrevision, eksplicitte
testkommandoer og kilden til hvert eksempel. Brug repositoryets
[bidragsvejledning](../../CONTRIBUTING.md) og
[sikkerhedspolitik](../../SECURITY.md) til at finde den rette kanal til indberetning.

Som videre arbejde kan du tilføje én afgrænset forretningsrapport eller evaluere en anden
hentningsstrategi. Udvid ikke serveren til vilkårlig SQL blot for at gøre
demonstrationen mere fleksibel.

## Det har du lært

Den samlede løsning kombinerer aktuelle MCP-mekanismer, eksplicit autoritet, en sammenhængende
databasemodel, reelle adaptere til hentning og evidensbaseret drift.
[Forrige: overvågning](../11-Monitoring/README.md) |
[Næste: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->