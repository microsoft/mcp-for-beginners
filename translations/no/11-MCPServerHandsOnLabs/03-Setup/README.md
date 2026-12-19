# Oppsett av miljøet

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Den [oppsettveiledningen for løsningen](../solution/README.md) er den autoritative kjøreveiledningen.
Beregn 45–90 minutter til øvelsen, utenom nedlastinger og klargjøring av skytjenester.
Les [sikkerheten](../02-Security/README.md) først, og ha Python, Git og en
redigerer tilgjengelig. Database og Azure er valgfritt for den frakoblede øvelsen.

## Læringsmål

- Installer og konfigurer utviklingsverktøy.
- Klargjør Azure-ressursene som trengs for valgfrie leverandørøvelser.
- Sett opp PostgreSQL og valgfrie containere.
- Valider tilkoblingen før du bruker MCP.
- Feilsøk konfigurasjons- og avhengighetsproblemer.
- Forstå filstrukturen og utviklingsarbeidsflyten.

## Start frakoblet

Installer den støttede CPython-versjonen fra
[Python-nedlastinger](https://www.python.org/downloads/release/python-31317/).
Bruk Git og en redigerer. Kjør dette fra rotmappen til repositoriet i PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Bekreft at tolken rapporterer `3.13.17`. Den frakoblede testpakken bruker testavhengigheter
eksterne sammen med den faktiske MCP SDK-en. Den trenger ikke database/sky
legitimasjon. Det er forventet at en direkte RLS-test eksplisitt hoppes over når
`TEST_DATABASE_URL`mangler; dette betyr ikke at RLS bestod testen.

På macOS/Linux bruker du de samme kommandoene med `.venv/bin/python` i stedet for
banen til den kjørbare Windows-filen / katalogen i/miljøsyntaksen til skallet ditt.
Ikke deaktiver sertifikatverifisering for å løse problemer med en pakkenedlasting.

## Konfigurer en ekte database

Bruk en **egen, midlertidig** PostgreSQL-database med pgvector installert.
Tilgjengeligheten av PostgreSQL- og pgvector-versjoner varierer mellom leverandører og
installasjoner. Bruk
[databaseøvelsen](../04-Database/README.md) for å opprette skjemaet, legge inn eksempeldata og
opprette en begrenset pålogging. Transport Layer Security (TLS) beskytter nettverkstrafikken
mellom appen og en databasetjeneste.

Kopier `.env.example` til `.env` som referanse for din egen konfigurasjon. Python
laster ikke inn denne filen automatisk. Angi verdiene via skallet eller
vertens miljøbaserte/mekanisme for hemmeligheter. `.env` ignoreres av Git og utelates fra
containerens byggekontekst. En miljøvariabel er en navngitt verdi som gis
til en prosess; et datakildenavn (DSN) er en tilkoblingsstreng som identifiserer
databasen og påloggingen.

Angi `DATABASE_URL` til DSN-en for den begrensede kjøretidspåloggingen, og angi
`ALLOWED_STORES=seattle` i en betrodd prosesskonfigurasjon. Ikke legg passord
i kommandohistorikken eller i en fil som spores av versjonskontroll. I VS Code bruker du den promptbaserte
konfigurasjonen i [øvelse 09](../09-VS-Code/README.md).

## Legg bare til Microsoft Foundry når det trengs

Salgs-/skjemaets/helseverktøy trenger ikke en embedding-distribusjon. Søk og
innlasting gjør det. Bruk organisasjonens godkjente klargjøringsprosess:

1. Velg ønsket Azure-abonnement, region, ressursgruppe og budsjett.
1. Klargjør en Azure OpenAI-ressurs i Microsoft Foundry, og distribuer en
   embedding-modell som støtter eksempelets ønskede dimensjon på 1536.
1. Gi kjøretids-/identiteten for innlasting minst mulig nødvendige rettigheter, for eksempel
   `Cognitive Services OpenAI User`, begrenset til den ressursen.
1. Angi `AZURE_OPENAI_ENDPOINT` til ressursens endepunkt og
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` til **navnet på distribusjonen din**.
1. Logg på lokalt med den godkjente Azure CLI-identiteten din, eller bruk administrert
   identitet i et godkjent Azure-miljø.

Ressursens endepunkt er ikke en Foundry-prosjektadresse. Ikke gjett deg til navnet på en modell-
distribusjon, tilgjengelighet, tokenbegrensninger eller kostnader ut fra et eksempel.
Følg [den gjeldende veiledningen for embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Klargjøring av skytjenester og fakturerbare kall er valgfrie øvelser, ikke en del av
standardkommandoen for testing.

## Valgfri arbeidsflyt med containere

Bruk [den medfølgende Dockerfile-filen](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) som en lokal øvelse i pakking med stdio. Les
begrensningene for distribusjon [før du kjører den. Det er ikke nødvendig å installere Docker, aktivere virtualisering eller distribuere](../10-Deployment/README.md)
skyinfrastruktur for den frakoblede løsningen.
Feilsøk ett lag om gangen

## Symptom

| Kontroller | Feil ved import av SDK |
| --- | --- |
| Bekreft hvilken tolk som er valgt, og | i det miljøet. `mcp==2.3.0` Manglende miljøvariabel |
| Angi betrodde verdier for | og `DATABASE_URL` ; ikke legg til tillatende standardverdier. `ALLOWED_STORES`Databasetilgang mislykkes |
| Kontroller passord, TLS, nettverksrute, rolletilhørighet, skjema og pgvector-installasjon hver for seg. | Tom rapport |
| Kontroller syntetiske eksempeldata, datoer og autorisert butikk. Ikke deaktiver RLS. | 401 fra leverandør |
| Kontroller leverandørens separate tokenmålgruppe og identitetens ressursavgrensede rolle./403 | 404 fra leverandør |
| Kontroller ressursens endepunkt og det faktiske distribusjonsnavnet. | Feil dimensjon på vektoren |
| Sørg for samsvar mellom skjema, innlasting, spørringsvektorer og distribusjonskonfigurasjon. Last inn dataene på nytt etter modellendring. | Verten bruker en gammel protokoll |
| Oppdater verten eller bruk den offisielle klienten; ikke bytt dette eksempelet tilbake til en håndtrykkprotokoll. | Øvelse |

## Kjør den frakoblede løsningen i et nytt virtuelt miljø. Noter tolken,

SDK-versjonen, resultatet av kommandoen og eksplisitte overhoppede tester. Velg deretter om du vil
klargjøre eksterne tjenester; hold disse resultatene atskilt fra dokumentasjonen for frakoblet testing.
Kontroller resultatet: pytest skal fullføres uten feil. Uten

hoppes databasetesten som krever direkte tilkobling over; dette beviser ikke
`TEST_DATABASE_URL`at PostgreSQL-isolering fungerer.
Dette har du lært

## Et nyttig oppsett starter med en reproduserbar lokal kontroll, ikke en sky-distribusjon.

Forrige: sikkerhet
[Neste: databasedesign](../02-Security/README.md) |
[.](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->