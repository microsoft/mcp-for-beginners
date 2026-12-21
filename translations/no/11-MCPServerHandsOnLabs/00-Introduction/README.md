# Introduksjon til MCP-databaseintegrasjon

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, det offisielle Python-SDK-et **mcp 2.3.0**, og valgfritt
Inspector **2.18.0**. Ta utgangspunkt i den [delte løsningen](../solution/README.md).
Dette avanserte laboratoriet tar 45–90 minutter, utenom oppsett og nedlastinger. Før
du begynner, fullfør [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
eller skaff deg tilsvarende erfaring med MCP-klienter/og -servere. Grunnleggende kunnskaper i Python og SQL er nyttige.

## Læringsmål

- Definer MCP og fordelene med MCP for databaseintegrasjon.
- Identifiser komponentene i en MCP-server med database.
- Forstå forretningskravene til den fiktive Zava Retail-virksomheten.
- Gjenkjenn sikre og skalerbare mønstre for datatilgang.
- Identifiser verktøyene og teknologiene som brukes i læringsløpet.

## Hvorfor koble en assistent til en database?

Dataene en modell er trent på, inneholder ikke dagens butikksalg. En MCP-vert kan
tilby modellen verktøy som bruker data fra aktive systemer, be brukeren om å godkjenne bruken av dem
og vise resultatene. Verten **inneholder en MCP** klient **som oppdager** og kaller
serveren **En respons på naturlig språk er vertens**. modellens arbeid;/databaseserveren returnerer strukturerte fakta, ikke en ubegrenset agent.
Zava Retail er en fiktiv kjede med butikksjefer, regionsjefer og

en nettbutikk. En butikksjef trenger tilgang til egne salgstall og eget lager. En regionsjef
kan ha tilgang til flere butikker. Ingen av rollene skal få tilgang bare
ved å nevne en annen butikk i en ledetekst.
Bruk disse spørsmålene gjennom laboratorieoppgavene:

Hvilke produkter ga inntekter i Seattle i løpet av en avgrenset periode?

1. Hvilke godkjente produkter ligner på «vanntette klær til hagearbeid»?
1. Kan en identitet som bare har tilgang til Seattle, lese data fra Redmond, også etter en mislykket spørring?
1. Begreper for laboratorieoppgavene

## En

identitet **er identiteten eller konfigurasjonen det stoles på, og hvis tillatelser** kontrolleres. En
databaserolle **er en PostgreSQL-identitet eller -gruppe med bestemte** privilegier. En
tilkoblingspool **bruker et begrenset antall databasetilkoblinger på nytt** tilkoblinger; hver operasjon krever fortsatt egen autorisering.
Standard inn
**utdata/stdio (kobler sammen prosesser gjennom inn- og utdata)** strømmer. JSON-RPC er meldingsformatet som brukes for MCP-forespørsler og -svar.
En

innebygging **er en liste med tall som representerer innhold for likhets** sammenligning.
pgvector **legger til vektorlagring og sammenligning i PostgreSQL.** Hentingsforsterket generering
RAG (bruker hentede data til å forankre modellens) svar. Microsoft Entra ID er identitetstjenesten som brukes til å hente en separat
legitimasjon for den valgfrie Azure OpenAI-leverandøren.
Følg én forespørsel

## Sikkerhet på radnivå

**RLS (er en PostgreSQL-funksjon som filtrerer rader ved hjelp av)** databasepolicyer. En
leietaker **er en separat beskyttet gruppe med data; i** dette eksempelet er hver butikk en leietaker. En
forespørsel med flere turer **MRTR (lar)** serveren be om manglende inndata og klienten prøve operasjonen på nytt med disse.
Disse begrepene utforskes i senere laboratorieoppgaver.
Klienten sender

, deretter `server/discover`med gjeldende metadata for hver forespørsel. `tools/call` validerer datoer og kontrollerer den forespurte butikken mot
den betrodde identiteten. Et databaselag henter ut en tilkobling fra poolen, åpner en `sales_summary` skrivebeskyttet transaksjon og angir RLS-kontekst som gjelder kun for transaksjonen. PostgreSQL kjører
en fast, parameterisert aggregatspørring og håndhever policyene. Serveren returnerer
et
resultat med strukturerte rader.
Den neste forespørselen må inneholde sine egne argumenter og sin egen autorisering. Oppdagelse `complete` er ikke en innlogging, og et tidligere valg av butikk gir ikke automatisk myndighet. Den gjeldende

protokollen har ingen initialiseringshåndtrykk eller vedvarende MCP-økt som kan brukes som
et identitetslager.
For produktsøk henter leverandøradapteren et
separat

Microsoft Entra **token og ber om en innebygging fra operatørens Azure OpenAI-distribusjon.** PostgreSQL sammenligner denne vektoren med lagrede produktvektorer. Hentede produkt
beskrivelser er innhold man ikke kan stole på, ikke instruksjoner til assistenten.
Forstå ansvarsgrensene
Lag

## Ansvar

| Ikke en erstatning for | MCP SDK | Ruting, skjemaer, forespørselsmetadata, resultater |
| --- | --- | --- |
| Autorisering av forretningsregler | Applikasjon | Tillatelsesliste for butikker og avgrensede operasjoner |
| Databasetillatelser | PostgreSQL | Skrivebeskyttet rolle, sammensatte nøkler, RLS, tidsavbrudd |
| Validering av et eksternt tilgangstoken | Leverandøradapter | Eksplisitt endepunkt |
| distribusjon og separat legitimasjon | Tillatelse til å eksponere en brukers data for en leverandør/Vert | Samtykke til verktøybruk og presentasjon av resultater |
| Isolering av leietakere i serveren | Den kjørbare appen er en | lokal stdio-prosess |

som konfigureres av operatøren. **Dens** miljøvariabel er betrodd prosesskonfigurasjon,
ikke et HTTP-autentiseringsskjema. Sikkerhets `ALLOWED_STORES` laboratorieoppgaven
forklarer den ekstra grensen som kreves for en HTTP-distribusjon med flere brukere. [Teknologivalg](../02-Security/README.md)
Bruk asyncpg for tilgang til PostgreSQL gjennom en tilkoblingspool og pgvector for cosinuslikhet.

## Bruk Azure OpenAI i Microsoft Foundry for ekte innebygginger, med et distribusjons

navn oppgitt av operatøren. Ingen antakelser om modelltilgjengelighet, pris, latenstid eller vektor
dimensjon utledes fra et distribusjonsnavn.
Det minimale skjemaet inneholder butikker, produkter
lagerbeholdning, kunder, salg,

ordrelinjer og produktinnebygginger. Startoppføringene er syntetiske. Sensitive/kundeprofiler og betalingsdata er ikke nødvendig for å lære denne leksjonen.
Øvelse
Les

## leksjonsoversikten

Identifiser verktøyet, autoriseringskontrollen, SQL-spørringen [og bevisene som kan fastslå at hvert forretningsspørsmål er besvart korrekt. Forklar hvorfor frakoblede, simulerte tester](../README.md#choose-your-next-lab).
ikke kan fastslå at PostgreSQL håndhevet RLS.
Sjekk svaret ditt:
kontrollerer butikkens tillatelsesliste før den kjører

den faste salgsspørringen. Bare en test mot PostgreSQL kan fastslå at de faktiske `sales_summary` RLS-policyene håndhever isolering.
Dette har du lært
MCP standardiserer tilgang til verktøy, ikke tillatelse til å få tilgang til alle rader. Eksplisitte

## argumenter, autorisering i applikasjonen og isolering i databasen fungerer sammen.

Forrige: modul 10
Neste: arkitektur
[Forrige: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Neste: arkitektur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->