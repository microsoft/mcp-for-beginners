# Sikkerhet og flerleietakerstøtte

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Les de gjeldende [autorisasjonskravene](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [anbefalte sikkerhetspraksiser](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
sammen med den [kjørbare appen](../solution/README.md).
Beregn 45–90 minutter, uten oppsett og nedlastinger. Les
[arkitekturlaboratoriet](../01-Architecture/README.md) først; den aktive isolasjonstesten
krever også den dedikerte databasen fra [laboratorium 04](../04-Database/README.md).

## Læringsmål

- Implementer og verifiser RLS for isolering av flerleietakerdata.
- Utform autentisering og autorisasjon med Microsoft Entra ID.
- Konfigurer revisjonslogging med passende databeskyttelse.
- Bruk dybdeforsvar på tvers av applikasjonen og databasen.
- Valider kontrollene med systematiske tester.
- Overvåk sikkerhetshendelser og definer en responsprosedyre.

## Etabler tillitsgrensen

Den medfølgende appen bruker **bare stdio**. Den betrodde lokale operatøren oppgir
`DATABASE_URL` og `ALLOWED_STORES`. Verktøyargumenter, svar på forespørsler om tilleggsinformasjon,
klientmetadata og hentet produkttekst er ikke betrodde. Ingen av dem kan legge til en butikk
i hovedpersonens tillatelsesliste. Bruk en separat prosess og begrenset databaselegitimasjon
for hver lokale sikkerhetsgrense.

`Principal.authorize` kjøres for hver verktøyoperasjon før database-/leverandør
tilgang. MRTR innhenter bare et manglende butikkvalg; det gir aldri tilgang.
Anroperen kan sende et vilkårlig svar på forespørselen om tilleggsinformasjon, så autorisasjonen kjøres
på nytt etter valget. Ingen tidligere verktøykall, oppdagingsrespons, tilkobling
eller ugjennomsiktig fortsettelsestilstand beviser identitet.

## Lag flere lag med databasekontroller

Se gjennom [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) og
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Bruk en kjøretidsinnlogging som ikke er eier eller superbruker, og som arver `mcp_reader`,
   har ingen `BYPASSRLS`, og ikke har skrive- eller skjemarettigheter.
1. Aktiver og håndhev RLS på alle tabeller som eies av en leietaker, inkludert embedding-er
   og linjeelementer. Sammensatte fremmednøkler inkluderer leietakernøkkelen.
1. Bruk SELECT-policyer med en sikker standardnektelse når/butikkinnstillingen mangler eller er tom.
1. Åpne en skrivebeskyttet transaksjon før du angir konteksten med
   `set_config('app.store_id', $1, true)`.
1. Bind alle spørringsverdier. Eksponer navngitte operasjoner, ikke SQL fra anroperen eller vilkårlige
   tabell-/kolonneidentifikatorer.
1. Sett grenser for datointervall, antall resultater, samlingsstørrelse og kjøretid.

En egendefinert PostgreSQL-innstilling er **ikke en autentiseringsmekanisme**. Alle som har
databasetilgangen, kan kanskje angi den. Applikasjonen må holde databaselegitimasjonen
hemmelig, avvise uautoriserte butikker og ikke eksponere noen vilkårlig
SQL-rute. For sterkere beskyttelse mot en kompromittert applikasjon bør du bruke
separat leietakerlegitimasjon/databaser eller en identitetskobling håndhevet av databasen.

`FORCE ROW LEVEL SECURITY` begrenser ikke superbrukere eller `BYPASSRLS` roller.
Klargjøring og innlasting bruker separate operatørrettigheter. Legg aldri disse
legitimasjonene i MCP-vertens konfigurasjon. Eksemplet leser bare syntetiske kundenavn;
hvis du legger til PII, må du gjennomgå dataklassifisering og oppbevaring.

## Utform en autorisasjonsgrense for ekstern HTTP

Den lokale hovedpersonen er ikke tilstrekkelig for Azure Container Apps eller en delt HTTP-
server. OAuth delegerer tilgang ved hjelp av tokener; en **utsteder** oppretter et token, og
dets **målgruppe** identifiserer den tiltenkte mottakeren. Proof Key for Code
Exchange (PKCE) knytter en autorisasjonskode til klienten som ba om den.
Forfalskning av forespørsler på tvers av nettsteder (CSRF) lurer en nettleser til å sende en uønsket forespørsel;
forfalskning av forespørsler på serversiden (SSRF) lurer en server til å hente en uønsket
destinasjon. DNS-rebinding endrer navneoppslag for å omdirigere en
forespørsel til en utilsiktet adresse. Transport Layer Security (TLS) beskytter
nettverkstrafikken. Implementer disse kontrollene før et endepunkt eksponeres:

| Område | Påkrevd utforming |
| --- | --- |
| Oppdagelse av beskyttede ressurser | Publiser metadata i henhold til RFC 9728 og en nyttig `WWW-Authenticate` utfordring; klienter oppdager metadata for betrodde autorisasjonsservere via RFC 8414 eller OpenID Connect-oppdagelse. |
| Autorisasjonskodeflyt | Bruk OAuth 2.1, PKCE med S256, nøyaktig samsvar mellom omdirigerings-URI-er, CSRF-beskyttelse og kortvarig tilstand som bare kan brukes én gang. |
| Ressursindikatorer | Inkluder RFC 8707 `resource` i både autorisasjons- og tokenforespørsler, med den kanoniske URI-en til MCP-serveren som identifikator. |
| Tokenverifisering | Valider signaturen på hver forespørsel/algoritme, betrodd utsteder, målgruppe for MCP-serveren, utløpstid/tidspunktet før tokenet er gyldig, og operasjonsspesifikke omfang; knytt verifisert identitet til butikker på serversiden. |
| Validering av utstederrespons | Registrer den validerte forventede utstederen sammen med PKCE-forespørselen. Sammenlign eventuelle oppgitte verdier `iss` nøyaktig, også i feilsvar, før koden sendes til et tokenendepunkt. Avvis en manglende verdi `iss` hvis metadataene oppgir den `authorization_response_iss_parameter_supported=true`; hvis den ikke er oppgitt og mangler, tillater spesifikasjonen at prosessen fortsetter. Ikke normaliser utstederstrengen. |
| Klientregistrering | Foretrekk Client ID Metadata Documents (CIMD) eller forhåndsregistrering, der dette støttes. Dynamic Client Registration er avskrevet og er ikke standarden i det nye eksemplet. Behandle hentede metadata som ikke-betrodd, og beskytt mot SSRF og DNS-rebinding. |
| Nedstrømslegitimasjon | Ikke send klientens MCP-tilgangstoken videre til PostgreSQL eller Foundry. Skaff et separat, passende begrenset nedstrømstoken/eller legitimasjon. |
| Nettverksgrense | Bruk TLS, valider Host og Origin mot eksplisitte tillatelseslister, avvis ugyldige opphav, beskytt DNS-oppslag og la lokale lyttere bare bruke loopback. Manglende Origin er ikke autentisering. |
| Samtykke og omfang | Be om minst mulige rettigheter, og øk dem bare for den gjeldende operasjonen. En proxy trenger samtykke fra hver enkelt klientbruker før tredjepartsautorisasjon. |

Bruk SDK-ens gjeldende støtte for tilstandsløs Streamable HTTP og klienter for den gjeldende protokollen
klienter. Rå HTTP-forespørsler krever samsvarende rutingshoder (`Mcp-Method`,
og `Mcp-Name` for navngitte operasjoner), versjonsmetadata og Authorization på
hver forespørsel. Ikke gjeninnfør et håndtrykk, en økt-ID, et eldre SSE-endepunkt
eller en vedvarende `logging/setLevel` innstilling.

Denne leksjonen beskriver den eksterne grensen; appen inkluderer ikke en token-
verifikator eller et skyendepunkt. Test interoperabilitet mellom autorisasjonsserver, gateway og Entra
i en faktisk distribusjon, inkludert negative tester.

## Revider og valider

Oppbevar revisjonshendelser for operatører som omfatter avslag på autorisasjon, verktøyresultat, varighet
og en korrelasjonsidentifikator uten sensitive data. Begrens tilgang og oppbevaring.
Ikke logg bearer-tokener, tilkoblingsstrenger, fullstendige argumenter, produkt-
embedding-er eller kundedata. En loggmelding er bevismateriale for etterforskning,
ikke et bevis på at PostgreSQL avslo tilgangen.

Kjør [frakoblede tester](../solution/README.md#run-without-external-services)
for avviste butikker og avbrudd i MRTR. Kjør
[testen mot den aktive databasen](../solution/README.md#verify-real-postgresql-isolation)
for faktisk RLS, gjenbruk av tilkoblingssamlinger, tilbakeføring og skrivebeskyttede rettigheter. Mock-er tester bare
applikasjonskontrakten; tester av SQL-parsing kontrollerer bare syntaks.

## Prøv

å lage en trusseltabell med en ikke-betrodd verktøyanroper, en kompromittert vert, en ondsinnet
produktbeskrivelse, lekket databasetilgang og en operatørrolle som er tildelt ved en feil.
Identifiser for hvert tilfelle forebygging, oppdagelse, gjenværende risiko og en ansvarlig eier.

For ekstern autorisasjon kan du legge til planer for negative tester av feil målgruppe, utløpt
token, feil utsteder, oppgitt utsteder som ikke samsvarer `iss`, manglende utsteder når den er annonsert `iss`,
ikke-betrodd Origin, tilbakekalt butikktibgang og gjenbruk av håndtak på tvers av leietakere. Noter
forventet HTTP-/protokollfeil, og bekreft at ingen nedstrømskall ble utført.

Kontroller trusseltabellen: lekket databasetilgang for kjøretid er en gjenværende
risiko fordi en databaseinnstilling alene ikke autentiserer en butikk. Et avvist
verktøykall skal ikke nå repositoriet eller leverandøren.

Ved en hendelse begrenser du tilgangen, sikrer renset bevismateriale, tilbakekaller berørte
legitimasjoner/og håndtak gjennom den godkjente prosessen, verifiserer leietakergrensene
og følger repositoriets [sikkerhetspolicy](../../SECURITY.md). Ikke publiser
detaljer om ikke-offentliggjorte sårbarheter.

## Dette har du lært

Autentisering fastslår hvem som ringer; autorisasjon begrenser operasjoner;
RLS gir en ekstra databasekontroll.
[Forrige: arkitektur](../01-Architecture/README.md) |
[Neste: miljøoppsett](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->