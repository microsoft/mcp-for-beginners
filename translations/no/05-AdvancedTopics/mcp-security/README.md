# Sikre en avansert MCP-applikasjon

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-eksemplene bruker **3.13.17** og `mcp` **2.3.0**. Det beskyttede Java-eksempelet
bruker Java **25.0.5.1+2**, Spring AI **2.1.0**, og MCP Java SDK **2.2.0**.
Se [Python-versjonene](../../../../05-AdvancedTopics/requirements.txt) og
[OAuth-eksempelet](../mcp-oauth2-demo/README.md) for fullstendig oppsett.

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør først [sikkerhet i modul 02](../../02-Security/README.md),
[enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md),
og [OAuth-](../mcp-oauth2-demo/README.md) og
[Entra ID-](../mcp-security-entra/README.md) leksjonene i trinn 3.

En autorisasjonsbeslutning avgjør om en autentisert anroper har tillatelse til å utføre
en operasjon. Samtykke registrerer tillatelse fra en person; det erstatter ikke
serverens autorisasjonssjekk. Forespørselsforfalskning på tvers av servere (SSRF) oppstår
når en angriper får en server til å hente fra en utilsiktet nettverksdestinasjon.
Forespørselsforfalskning på tvers av nettsteder (CSRF) lurer en nettleser til å sende en uønsket
forespørsel med brukerens eksisterende påloggingsinformasjon.
En forespørsel med flere rundreiser (MRTR) lar en server be om inndata før klienten
prøver operasjonen på nytt med et svar.

## Læringsmål

- Skill mellom autentisering, autorisasjon, samtykke og modellsikkerhet.
- Bruk gjeldende OAuth-oppdagelse og krav til ressurstilpassede token.
- Forhindre forvirret stedfortreder-atferd, videresending av token, SSRF og misbruk av håndtak.
- Sett grenser for verktøykjøring, og behandle hentede instruksjoner som ikke-klarerte data.
- Planlegg operasjonell overvåking og kontroller av forsyningskjeden uten å overdrive dekningen.

## Identifiser tillitsgrensene

En MCP-vert inneholder klientkomponenter som kommuniserer med servere. En modell kan
foreslå et verktøykall, men verten og serveren er fortsatt ansvarlige for retningslinjene.
Verktøybeskrivelser, ledetekster og utdatamerknader er ikke autorisasjon.
Autentiser anroperen, kontroller tillatelsene for operasjonen, valider
argumentene, innhent nødvendig samtykke, og utfør den først deretter.

For stdio starter verten en lokal prosess og gir den legitimasjon gjennom
miljøet eller en hemmelighetsmekanisme. HTTP OAuth-flyter er ikke
autentiseringsmekanismen for stdio. En lokal prosess trenger fortsatt filsystemisolering,
minste privilegium og en gjennomgått startkonfigurasjon.

## Sjekkliste for HTTP-autorisasjon

Bruk den normative
[autorisasjonsspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
sammen med
[sikkerhetsanbefalingene](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Grense | Påkrevd implementeringsatferd |
| --- | --- |
| Ressursoppdagelse | RFC 9728-metadata og en offentlig 401-utfordring |
| Oppdaging av utsteder | Valider RFC 8414-/metadata for OpenID Connect-utsteder |
| Nettleserflyt | PKCE S256, state og nøyaktige registrerte omdirigerings-URI-er |
| Tokenmålretting | RFC 8707 `resource` for den kanoniske MCP-ressursen |
| Autorisasjonssvar | Knytt forventet utsteder til transaksjonen; valider hvis den finnes `iss` |
| Annonsert `iss` støtte | Avvis manglende `iss` når støtte er annonsert |
| Tokenvalidering | Signatur, utsteder, målgruppe, utløp, omfang eller roller |
| Lagring av legitimasjon | Isoler legitimasjon etter autorisasjonsserverens utsteder |
| Klientregistrering | CIMD eller forhåndsregistrering; DCR er foreldet |

Bruk autorisasjonskodeflyten med PKCE S256 for interaktive klienter. Send
RFC 8707 `resource` i både autorisasjons- og tokenforespørsler. Registrer den
forventede utstederen sammen med PKCE-transaksjonen, og sammenlign alle svarverdier som finnes
`iss` med en eksakt strengsammenligning før koden innløses. Hvis metadata angir
`authorization_response_iss_parameter_supported: true`, må en manglende verdi også avvises.
`iss` Valider tokenet og tillatelsene for den aktuelle operasjonen ved hver
ressursforespørsel, ikke bare under oppdagelse.

Foretrekk klient-ID-metadatadokumenter (CIMD) der det støttes, eller
forhåndsregistrering. Ikke bruk klientlegitimasjon på nytt etter et bytte av utsteder.

CIMD gjør ikke vilkårlige HTTPS-metadata trygge. Begrens hentevolum og tidsbruk,
valider omdirigeringer, slå opp og valider måladresser på nytt, og blokker
private adresser, loopback-adresser, link-local-adresser og mål for skymetadata med mindre det er uttrykkelig
godkjent av en separat policy for lokal utvikling. Bruk de samme SSRF-
kontrollene på ressursmetadata, utstedermetadata og verktøystyrte URL-hentinger.

Offentlige klienter kan ikke holde en klienthemmelighet hemmelig. Konfidensielle klienter må beskytte
legitimasjonen sin, helst gjennom administrert identitet eller et sikkert lager for
legitimasjon. Ikke bruk modellens evne til å gjenta en hemmelighet som autentisering.

## Ingen videresending av token

MCP-serveren må avvise token som ikke er utstedt for dens egen ressursmålgruppe.
Ikke godta et token beregnet på Microsoft Graph eller Foundry og videresend det
uendret. Skaff en separat nedstrøms legitimasjon gjennom en uttrykkelig
autorisert utveksling, delegert flyt eller arbeidsbelastningsidentitet. Håndhev både
autorisasjonen for MCP-operasjonen og autorisasjonen for det nedstrøms API-et.

Når du fungerer som en OAuth-proxy, innhent **samtykke per klient før du** starter
den oppstrøms flyten. Knytt samtykket til brukeren, klient-ID-en, omfangene og den nøyaktige
omdirigerings-URI-en. En eksisterende samtykkinformasjonskapsel fra en oppstrøms leverandør autoriserer ikke
en nyregistrert MCP-klient. Bruk CSRF-beskyttelse, engangstilstand, sikre
informasjonskapsler og beskyttelse mot innramming ved samtykke i nettleseren.

## Tilstandsløs betyr ikke uten tillatelser

Det finnes ingen protokolløkt eller initialiseringshåndtrykk i den gjeldende kjernen.
Hver forespørsel inneholder versjon og funksjoner i `_meta`; HTTP-ruting bruker
`Mcp-Method` og `Mcp-Name` der det kreves. Disse feltene er ikke-klarerte metadata,
ikke identitet. Autoriser aldri basert på klientnavn, en tilkoblings-ID eller en lagret
økt.

Den [konteksteksemplet](../../../../05-AdvancedTopics/samples/advanced_server.py) viser eksplisitte
håndtak opprettet av serveren, med utløp, tilbakekalling og eiersjekker. Kobling til OS-bruker
gjelder bare lokal stdio. En ekstern server må knytte håndtak til den
validerte identiteten og autorisere hver bruk på nytt mot et delt lager. Motstandsdyktighet mot gjetting
er ikke i seg selv autorisasjon.

MRTR `requestState` er kontrollert av angriperen når det returneres av klienten.
Beskytt tilstand som påvirker forretningslogikk, med integritets-, identitets-, operasjons-,
parameter- og utløpskobling. Legg til håndheving på serversiden av engangsbruk for
engangshandlinger. Ikke tolk skjemainnhenting som en erstatning for
autentisering eller godkjenning av en bivirkning.

## Kontroller for lokal transport

Den [HTTP-fixtureserveren](../../../../05-AdvancedTopics/samples/http_server.py) binder til `127.0.0.1`
og aktiverer eksplisitte tillatelseslister for Host og Origin. Den eksponerer bare aritmetikk
og er **ikke** et sikret produksjonssluttpunkt. Kontroller av loopback og Origin
reduserer DNS-rebinding; de erstatter ikke autentisering.

Bruk [OAuth-hilsenen](../mcp-oauth2-demo/README.md) for den beskyttede lokale
maskin-til-maskin-flyten. Testene bruker reell tokenutstedelse, avvisning av feil
ressurs, kontroller av utsteder og målgruppe samt verktøykall fra den offisielle SDK-en.
Dette er ikke en produksjonsautorisasjonsserver eller en implementering av nettleserpålogging.

## Modell- og verktøysikkerhet

Behandle søkeutdrag, dokumenter, verktøyutdata og agentargumenter som
ikke-klarerte data. Hold instruksjoner adskilt, bevar opprinnelsen, tillat bare
godkjente verktøy og mål, og krev uttrykkelig godkjenning for sensitive handlinger.
Sett grenser for inndata, utdata, samtidighet, kjøretid og leverandørkostnader.
Bruk prosess-/og beholderisolering for kjørbare arbeidsbelastninger; ikke eksponer et
ubegrenset skall eller et verktøy for filskriving som eksempel for nybegynnere.

Microsoft Prompt Shields og Azure AI Content Safety kan legge til deteksjons-
signaler; de er ikke bevis på beskyttelse mot prompt-injeksjon eller en
autorisasjonsgrense. Test falske positive, falske negative, avbrudd og krav til dataoppbevaring
før du aktiverer dem. Ingen aktiv integrasjon med Content Safety
hevdes her.

## Overvåking og forsyningskjede

Skriv stdio-logger til stderr, og bruk OpenTelemetry eller den godkjente telemetri-
pipelinen for distribusjoner. Sladd token, API-nøkler i spørringsstrenger, personlig
innhold og rå unntak fra leverandører. Registrer operasjonsnavn, trygge status-
koder, varigheter, korrelasjonsidentifikatorer og policybeslutninger. Begrens
tilgangen til telemetri, og fastsett oppbevaringstiden bevisst.

Fest avhengigheter til bestemte versjoner, gjennomgå oppstrømsutgivelser, kjør skanning av opprinnelige avhengigheter,
og behold testede låsefiler når økosystemet bruker dem. En bestått enhetstest
fastslår ikke hvor godt en avhengighetsskanning dekker. Gjennomgå innrapporterte
sikkerhetsfunn via prosjektarkivets private sikkerhetsprosess.

## Testing og dokumentasjon

Kjør `05-AdvancedTopics`:

```powershell
python -m pytest tests -q
```

Undersøk de målrettede testene for feil eier,/utløpte håndtak, ugyldig Host og
Origin, protokollversjonsfeil, leverandørfeil og uttrykkelig Foundry
godkjenning. Kjør de separate testene for Java-eksemplet fra katalogen slik det er dokumentert.
Dette er atferdskontroller, ikke en penetrasjonstest eller sikkerhetsgodkjenning.
Disse kontrollene tester ikke aktive Entra-, eksterne OAuth-, Azure-distribusjons- eller
sikkerhetstjenestekall; dette krever konfigurerte ressurser og legitimasjon.

## Kontroller og oppsummer

Er et OAuth-token for et annet API nok til å kalle denne MCP-ressursen? Nei.
Valider tokenets tiltenkte målgruppe og tillatelsen for hver operasjon.
Oppdagelsesmetadata og et håndtak levert av klienten er ikke bevis på identitet.

## Hva nå

**Forrige:** [skalering](../mcp-scaling/README.md) ·
**Neste:** [nettsøk](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->