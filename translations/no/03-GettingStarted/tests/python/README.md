# Bekreft Python-eksemplene i modul 03

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk CPython **3.13.17** og MCP Python SDK **2.3.0**.

## Dette lærer du

Bruk denne valgfrie referansen på mellomnivå sammen med
[Testing og feilsøking](../../08-testing/README.md).
Den inngår i leksjonens anslåtte varighet på 45–90 minutter, utenom oppsett.
Du kjører testene for Python-eksemplene og skiller ekte MCP-trafikk fra
simulerte providersvar.

## Forutsetninger

Fullfør [Første Python-server](../../01-first-server/solution/python/README.md)
og les [Modul 02](../../../02-Security/README.md) før autorisasjons
eksemplene. Hvis du vil friske opp kunnskapen om klienter, verktøy og transporter, kan du se
[Grunnleggende konsepter](../../../01-CoreConcepts/README.md). Start i rotkatalogen i repositoriet
med det virtuelle miljøet fra leksjonen om den første serveren aktivert. Kjør
`python --version` for å bekrefte tolken.

## Slik fungerer testene

En *testfixture* klargjør en test og rydder opp etterpå. Disse fixture-ene starter
servere på den lokale maskinen og genererer midlertidige signeringsnøkler. Modell
provideren er simulert; forespørslene til MCP-serverne er ekte. Du trenger ikke
en skykonto eller et tilgangstoken.

## Kjør testpakken

### Trinn 1: Installer testpakkene

Kjør følgende i det aktive miljøet:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Trinn 2: Kjør begge testsettene

Send begge katalogene til pytest for å teste eksemplene og kalkulatoren:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

En vellykket kjøring avsluttes med pytests `passed` antall tester og ingen feil. Hvis
pytest ikke kan importere en pakke, bruker du `python -m pip --version` for å kontrollere
miljøet før du gjentar trinn 1. Hvis en test mislykkes, kjører du trinn 2 på nytt med
`-x` for å stoppe ved den første feilen og se navnet på den.

## Dekning etter eksemplets rotkatalog

Alle stiene nedenfor er relative til `03-GettingStarted`. Når det gjelder tokenbegreper
(JWT og de offentlige nøklene som brukes til å verifisere et)token
[kan du se](../../11-simple-auth/README.md).
MRTR står for [forespørsel med flere rundreiser][mrtr]:
serveren kan be klienten sin om mer informasjon.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Eksemplets rotkatalog | Dekning |
| --- | --- |
| `01-first-server/solution/python` | Oppdagelse, begge verktøyene og en mal |
| `02-client/solution/python` | Klient startet utenfor sin egen katalog; valgfritt kodeoppslag via stdio |
| `03-llm-client/solution/python` | Verktøyresultat returnert til en simulert modell |
| `05-stdio-server/solution/python` | Fire verktøy og ugyldige argumenter |
| `06-http-streaming/solution/python` | Fremdrift, ruting og HTTP-headere |
| `10-advanced/code/python` | Verktøydefinisjoner, validering og klient |
| `11-simple-auth/code/basic/python` | Tokenverifisering og `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokensignering; ingen MCP-server |
| `11-simple-auth/solution/python` | Tokenverifisering og `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer-header, verktøyoppføring og godkjenningsmetadata mot en lokal erstatning; ingen Azure |
| `samples/python` | Kalkulatorverktøy, divisjon med null og klient |

Noen eksempler deler hjelpefunksjoner: De to autentiseringseksemplene bruker de samme
tokenkontrollene.
Kjør begge stiene i trinn 2, slik at du tester den delte koden så vel som
kalkulatoren. Testpakken kompilerer også utvalgte Python-kodebiter fra leksjonene
og kjører testeksemplet og Toolkit-kalkulatoren uten nett.

## Protokoll- og sikkerhetskontroller

Oppdagelse spør en server om hva den støtter. Klienter låser seg til `mode="2026-07-28"`,
sender en faktisk `server/discover` med
`client.session.send_discover("2026-07-28")`, validerer `DiscoverResult`, og
tar den i bruk. I dette SDK-et returnerer `session.discover()` alene det syntetiske
bufrede resultatet som låsemodusen installerte. Automatisk tilbakefall til eldre funksjonalitet og et
syntetisk resultat er ikke bevis på moderne støtte.
Andre tester undersøker meldingene direkte. De kontrollerer resultattypen,
om resultater kan brukes på nytt, om gjentatte verktøylister beholder samme
rekkefølge, og om en versjon som ikke støttes, returnerer `-32022`.
Testene prøver verktøyene, ressursene og ressursmalene. Disse
serverne tilbyr ikke ledetekster.

HTTP-kontrollene krever POST-forespørsler med samsvarende versjon,/metodenavnmetadata og ingen/metadata for eldre initialisering, sesjonsheadere eller frittstående GET-strøm.
initialisering med eldre funksjonalitet, sesjonsheadere eller frittstående GET-strøm.
Autorisasjonstestene skiller mellom manglende eller ugyldig legitimasjon (401)
og legitimasjon uten tillatelse til å utføre operasjonen (403). De
kontrollerer også signaturer, utløpstidspunkt samt tokenets utsteder og tiltenkte mottaker.
MRTR-testene bruker [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), en
server for forespørsler om brukertillatelser, i stedet for de fjernede Sampling-eksemplene. De tester
ekte stdio- og HTTP-kall, godkjenning,/avslag,/avbrytelse, manipulering, utløpstidspunkt,
endrede argumenter, avvisning av videreføring på tvers av verktøy og kallere, og
identisk avspilling. Testen av autentisert subjekt bruker fortsatt den ekte JWT
verifikatoren fra autentiseringsløsningen.

## Begrensninger

Testpakken kontrollerer ikke en ekte modellprovider, pålogging eller utrulling.
Testfixture-en lagrer oppføringer i minnet; en omstart sletter disse dataene.
Forseglet tilstand hindrer ikke at identisk avspilling oppretter en ny
oppføring. Endringer i produksjon krever varig idempotens knyttet til kalleren og
autorisasjon for hver operasjon. Fixture-en er ikke et eksempel på utrulling.

Videre lesning: [offisiell SDK-testing](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
og [autorisasjon](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kontroller forståelsen din

Hvis en test av modellklienten består, hvilken bane kontrollerte den? Den simulerte modellen
kan be om et verktøy og motta resultatet gjennom en ekte MCP-klient og
server. Den testet ikke den aktive providerkontoen din.

## Oppsummering og neste trinn

Du kan bruke de lokale kontrollene til å teste verktøy, transporter og autorisasjon
uten å sende data til en provider. Gå tilbake til
[Testing og feilsøking](../../08-testing/README.md) for å utforme din egen kontroll.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->