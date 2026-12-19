# Distribusjonsstrategier

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Dette trinnet pakker [den delte lokale appen](../solution/README.md), og
definerer deretter en separat godkjenningsøvelse for ekstern distribusjon.
Beregn 45–90 minutter, utenom oppsett og klargjøring. Les
[testing](../08-Testing/README.md) først. Bygging av det valgfrie imaget krever
Docker; tilgang til en ekte database krever lab 04. Ekstern distribusjon er en designøvelse
som krever ytterligere implementering og godkjente Azure-ressurser.

## Læringsmål

- Pakk serveren med et containerbygg i flere trinn.
- Planlegg distribusjon til Azure Container Apps med sikkert nettverk.
- Konfigurer PostgreSQL-tilgjengelighet og gjenoppretting.
- Utform distribusjonsrørledninger og godkjenningsporter for utrulling.
- Skaler ut fra målte ressursgrenser.
- Overvåk distribusjoner og øv på tilbakerulling.

## Pakk stdio-appen

Les [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) og
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Bygget bruker CPython 3.13.17,
installerer fastlåste direkte avhengigheter i et virtuelt miljø i byggestadiet,
og kopierer bare kildekoden som trengs ved kjøring, til et endelig image som ikke kjører som root. Det utelater `.env`,
testfiler, hurtigbuffere og det lokale virtuelle miljøet.

Fra `solution`, på en maskin der du har valgt å installere Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Den andre kommandoen er en stdio-prosess som venter på en MCP-klient. Den
åpner ingen port eller oppretter noen HTTP-tjeneste. La en kompatibel vert starte den
`docker run --rm --interactive` med videresending av miljøvariabler, eller send den forespørsler
via en testklient. Ikke bruk en pseudo-TTY, som kan ødelegge innrammingen av stdio.

Databaseruten må være tilgjengelig **fra containeren**; containeren
`localhost` er ikke vertens PostgreSQL-lytter. Bruk en godkjent privat
tilkobling og riktig TLS-konfigurasjon. Ikke eksponer en delt database på
alle grensesnitt bare for å få eksempelet til å koble til.

Salgs-/skjemaets/helseverktøy trenger ikke legitimasjon fra en leverandør. Container-
søk krever i tillegg en godkjent ikke-interaktiv Entra-legitimasjon eller en
administrert identitet på en egnet vert. En utviklers Azure CLI-innlogging på vertsmaskinen
er ikke automatisk tilgjengelig i imaget. Legg aldri legitimasjon inn i lag.

Bygg, kjør og skann containeren i miljøet ditt. En syntaktisk gyldig
Dockerfile beviser ikke at basisimaget, binærhjulene eller containernettverket
fungerer på alle plattformer.

## Utform en ekstern distribusjon til Container Apps

Azure Container Apps forventer en arbeidsbelastning med en lytter for innkommende trafikk; en/stdio-prosess
er ikke en nettverksserver. Ikke distribuer dette imaget bak offentlig innkommende trafikk og
kall det et fungerende MCP-endepunkt. **Innkommende trafikk** er ruten nettverks-
forespørsler bruker for å nå en tjeneste; en **lytter** tar imot disse forespørslene på en port.

For øvelsen med den eksterne utvidelsen må du først implementere og teste
[HTTP-autorisasjonsgrensen](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Bruk SDK-ens offisielle, oppdaterte tilstandsløse Streamable HTTP-app med identitet knyttet til hver forespørsel. Hold autorisasjonsmetadata offentlig som påkrevd, beskytt verktøyrutene,
og valider Host
Origin på riktig lag. Ikke bruk tilkoblingstilknytning, en øktinformasjonskapsel/eller en instansglobal leietaker til å overføre autoritet.
Ved hjelp av godkjente Azure-verktøy og en gjennomgått infrastrukturmal:

Bruk godkjente Azure-verktøy og en gjennomgått infrastrukturmal:

1. Velg det tiltenkte abonnementet/ressursgruppen, regionen, det private nettverket,
   registeret og budsjettet. Gå gjennom de foreslåtte endringene før du oppretter ressurser.
1. Bygg/og skann et image for den autentiserte HTTP-utvidelsen; registrer den uforanderlige
   sammendragshashen, avhengighetsoppløsningen, kildekoderevisjonen og protokollbevisene.
1. Klargjør PostgreSQL Flexible Server med privat tilkobling og TLS,
   aktiver en godkjent versjon av pgvector-utvidelsen, og skill mellom identiteter for klargjøring,
   innlasting og skrivebeskyttet kjøretid.
1. Konfigurer administrert identitet for tilgang til Azure OpenAI og referanser til hemmeligheter for
   eventuelle gjenværende legitimasjoner. Ikke lagre tilkoblingsstrenger i kildekontroll.
1. Konfigurer Container Apps-lytteren/målporten, eksplisitt policy for innkommende trafikk,
   tidsavbrudd for forespørsler, ressursgrenser og metadata for autorisasjonsserveren.
1. Distribuer til et begrenset testmiljø, og kjør tester for protokoll, token,
   Origin/Host, leietakerisolering, avbryting og avhengighetsfeil.
1. Rull ut videre først når disse kontrollene er bestått; behold den forrige image-/konfigurasjonen
   for tilbakerulling. Fjern ubrukte øvelsesressurser med den godkjente prosessen.

Dette er operatørstyrte oppgaver, ikke kommandoer som utfører klargjøring eller en
infrastrukturmal som er klar for produksjon. Standardtestene i laben oppretter
ingen Azure-ressurser eller fakturerbar distribusjon.

## Begrens skalering og sørg for tilgjengelighet

Beregn totalt mulig antall tilkoblinger som **antall replikaer multiplisert med maksimal størrelse på tilkoblingspoolen**,
og sett av kapasitet til administrasjon, migreringer og innlasting. Skaler basert
på målt samtidig arbeid, ventetid i tilkoblingspoolen, latenstid og leverandørkvoter, ikke bare
CPU-antall. Unngå stormer av nye forsøk etter begrensning fra leverandøren eller databasefailover.

Aktiver organisasjonens påkrevde høye tilgjengelighet for PostgreSQL (HA),
gjenoppretting til et bestemt tidspunkt,
vedlikeholdsvindu og oppbevaring av sikkerhetskopier. Test gjenoppretting og failover på
det faktiske tjenestenivået; HA-tilgjengelighet garanterer ikke at applikasjonen
fungerer korrekt. Skrivebeskyttede applikasjonstransaksjoner trenger fortsatt trygge regler for nye forsøk og
avbryting.

## Definer en distribusjonsrørledning

Bruk CI til å installere/og teste appen, analysere SQL-/konfigurasjonen, bygge og skanne
imaget og publisere en uforanderlig artefakt. Hold distribusjonen i et beskyttet trinn
med eksplisitt miljøgodkjenning, avgrenset identitet og kriterier for tilbakerulling.
Ikke gi beskyttede hemmeligheter til jobber som kjører kode du ikke stoler på.

Etter distribusjon overvåker du feilraten for verktøy, p95-latenstid, ventetid i databasepoolen,
begrensning fra leverandøren og avslag på grunn av lagerisolering. Kontroller protokollversjonen
på nytt ved den faktiske inngangen; en lokal SDK-test beviser ikke at gatewayen oppfører seg som forventet.

## Øvelse

Skriv en godkjenningsrapport for en testmiljødistribusjon: kildekoderevisjon, image-
sammendragshash, tjenesteinnstillinger, autentiseringsutsteder,/målgruppe,/omfang, databas rolle, replika-
og tilkoblingsgrenser, utførte negative tester, bevis på gjenoppretting og ansvarlig for tilbakerulling. Ikke beskriv distribusjonen som produksjonsklar før de påkrevde
kontrollene er fullført.
Sjekk forståelsen din: Det medfølgende imaget bruker stdio og har ingen HTTP-lytter. Offentlig

innkommende trafikk kan ikke i seg selv gjøre det om til en autentisert MCP-server.
Valgfritt: Kjør det samme kallet på to ekte replikaer

## Valgfritt: Kjør det samme kallet på to ekte replikaer

[Kjør det samme kallet på to ekte replikaer](two-replicas/README.md) (45–60 min)
starter to separate serverprosesser bak en proxy med runddelt lastfordeling og ett
delt lager. Du starter en replika på nytt midt i sekvensen, prøver trygt på nytt med en
operasjonsnøkkel, følger én W3C-sporing på tvers av begge replikaene og gjør målte
antall om til kostnadsgrunnlag. Azure Container Apps-malen er valgfri og
har et fastsatt budsjett; kontrollene som vurderes, kjøres lokalt.

## Dette har du lært

Pakking, nettverkstjenester, autentisering og drift i skyen er forskjellige
oppgaver. [Forrige: VS Code-integrasjon](../09-VS-Code/README.md) |
[Neste: overvåking](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->