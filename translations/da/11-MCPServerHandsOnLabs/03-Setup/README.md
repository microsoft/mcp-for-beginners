# Opsætning af miljø

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Den [opsætning af løsningen](../solution/README.md) er den autoritative kørselsvejledning.
Afsæt 45–90 minutter til øvelsen, eksklusive downloads og klargøring af cloudressourcer.
Læs [sikkerheden](../02-Security/README.md) først, og sørg for at have Python, Git og en
editor klar. En database og Azure er valgfrit til offlineøvelsen.

## Læringsmål

- Installér og konfigurér udviklingsværktøjer.
- Klargør de Azure-ressourcer, der er nødvendige til valgfrie udbyderøvelser.
- Konfigurér PostgreSQL og valgfrie containere.
- Validér forbindelsen, før du bruger MCP.
- Fejlfind konfigurations- og afhængighedsfejl.
- Forstå filstrukturen og udviklingsarbejdsgangen.

## Start offline

Installér den understøttede CPython-version fra
[Python-downloads](https://www.python.org/downloads/release/python-31317/).
Brug Git og en editor. Kør følgende fra rodmappen for repositoriet i PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Bekræft, at fortolkeren viser `3.13.17`. Offline-testpakken bruger kun
eksterne afhængigheder sammen med det faktiske MCP SDK. Den kræver ikke database/cloud
legitimationsoplysninger. Det er forventet, at en live RLS-test springes over, hvis
`TEST_DATABASE_URL`; det er ikke en bestået RLS-test.

På macOS/Linux skal du bruge de samme kommandoer med `.venv/bin/python` i stedet for
Windows-stien til den eksekverbare fil og din shells syntaks for mapper/miljøvariabler.
Deaktivér ikke certifikatbekræftelse for at løse problemer med en pakkehentning.

## Konfigurér en rigtig database

Brug en **dedikeret database, der kan kasseres** med PostgreSQL og pgvector installeret.
Tilgængeligheden af PostgreSQL- og pgvector-versioner varierer mellem udbydere og
installationer. Brug
[databaseøvelsen](../04-Database/README.md) til at oprette skemaet, indsætte testdata og
oprette et begrænset login. Transport Layer Security (TLS) beskytter netværks
trafikken mellem appen og en databasetjeneste.

Kopiér `.env.example` til `.env` som reference til din egen konfiguration. Python
indlæser ikke automatisk denne fil. Angiv værdierne via skallen eller din
værts miljøvariabel-/mekanisme til hemmeligheder. `.env` ignoreres af Git og udelukkes fra
containerens build-kontekst. En miljøvariabel er en navngiven værdi, der gives
til en proces; et datakildenavn (DSN) er en forbindelsesstreng, der identificerer
databasen og loginoplysningerne.

Angiv `DATABASE_URL` til runtime-brugerens DSN med begrænsede rettigheder, og angiv
`ALLOWED_STORES=seattle` i en betroet proceskonfiguration. Læg ikke adgangskoder
i kommandohistorikken eller i en versionsstyret fil. I VS Code skal du bruge den promptbaserede
konfiguration i [lab 09](../09-VS-Code/README.md).

## Tilføj kun Microsoft Foundry, når det er nødvendigt

Salgs/skema/sundhedsværktøjerne kræver ikke en embedding-implementering. Søgning og
dataindlæsning gør. Følg organisationens godkendte klargøringsproces:

1. Vælg det ønskede Azure-abonnement, område, ressourcegruppe og budget.
1. Klargør en Azure OpenAI-ressource i Microsoft Foundry, og implementér en
   embedding-model, der understøtter eksemplets ønskede dimensionstal på 1536.
1. Tildel runtime-/identiteten til dataindlæsning de mindst mulige rettigheder, f.eks.
   `Cognitive Services OpenAI User`, afgrænset til den pågældende ressource.
1. Angiv `AZURE_OPENAI_ENDPOINT` til ressourcens endpoint og
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` til **navnet på din implementering**.
1. Log ind lokalt med din godkendte Azure CLI-identitet, eller brug administreret
   identitet i et godkendt Azure-miljø.

Ressourcens endpoint er ikke en Foundry-projekt-URL. Gæt ikke på en models
implementeringsnavn, tilgængelighed, tokenbegrænsninger eller pris ud fra et eksempel.
Følg [den aktuelle vejledning om embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Klargøring af cloudressourcer og fakturerbare kald er valgfrie øvelser og indgår ikke i
standardkommandoen til test.

## Valgfri containerarbejdsgang

Brug [den medfølgende Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) som en lokal øvelse i stdio-
pakning. Læs [begrænsningerne for implementering](../10-Deployment/README.md)
før du kører den. Det er ikke nødvendigt at installere Docker, aktivere virtualisering eller implementere
cloudinfrastruktur for at følge offlineforløbet.

## Fejlfind ét lag ad gangen

| Symptom | Kontrollér |
| --- | --- |
| SDK-importfejl | Bekræft den valgte fortolker og `mcp==2.3.0` i det pågældende miljø. |
| Manglende miljøvariabel | Angiv betroede `DATABASE_URL` og `ALLOWED_STORES`; tilføj ikke tilladelige standardværdier. |
| Databaseadgang mislykkes | Kontrollér adgangskode, TLS, netværksrute, rolletilknytning, skema og pgvector-installation hver for sig. |
| Tom rapport | Kontrollér syntetiske testdata, datoer og det autoriserede lager. Deaktivér ikke RLS. |
| Udbyder 401/403 | Kontrollér den separate målgruppe for udbyderens token og identitetens ressourcetildelte rolle. |
| Udbyder 404 | Kontrollér ressourcens endpoint og det faktiske implementeringsnavn. |
| Fejl i vektordimension | Sørg for, at skema, indlæsning, forespørgselsvektorer og implementeringskonfiguration stemmer overens. Indlæs data igen efter et modelsift. |
| Værten bruger en gammel protokol | Opdatér værten, eller brug den officielle klient; skift ikke dette eksempel tilbage til et handshake. |

## Øvelse

Kør offlineforløbet i et nyt virtuelt miljø. Notér fortolkeren,
SDK-versionen, resultatet af kommandoen og eventuelle eksplicitte overspringelser. Vælg derefter, om du vil
klargøre eksterne tjenester; hold disse resultater adskilt fra offlinebeviserne.

Kontrollér dit resultat: pytest bør afslutte uden fejl. Uden
`TEST_DATABASE_URL`, springes live-databasetesten over; dette overspring beviser ikke
at PostgreSQL-isolering fungerer.

## Det har du lært

En nyttig opsætning begynder med en reproducerbar lokal kontrol, ikke en cloudimplementering.
[Forrige: sikkerhed](../02-Security/README.md) |
[Næste: databasedesign](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->