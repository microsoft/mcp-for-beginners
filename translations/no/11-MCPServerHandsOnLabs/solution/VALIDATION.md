# Valideringsbevis

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valideringsdato: **2026-12-03 UTC**. Miljø: Windows x64, isolert
**CPython 3.13.17** virtuelt miljø, offisiell **mcp 2.3.0**.

## Gjenskap kontrollene

Fra `11-MCPServerHandsOnLabs/solution`, bruk:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Det virtuelle miljøet ble opprettet med den valgte CPython 3.13.17
tolken. Avhengighetene ble installert uten problemer med vanlig pip og
sertifikatverifisering etter at TLS-håndtrykket for pakkenedlasting med uv mislyktes.
Ingen globale pakker eller flagg for å omgå TLS ble brukt.

## Observerte bevis

| Kontroll | Resultat og avgrensning |
| --- | --- |
| Gjenoppretting av avhengigheter | BESTÅTT i et nytt isolert miljø med de låste kravene |
| Standard pytest-testserie | BESTÅTT: **39 bestått, 1 hoppet over**, med advarsler behandlet som feil (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); ingen advarsler om SDK-utdaterthet gjenstår |
| Konsistens for avhengigheter | BESTÅTT: `python -m pip check` rapporterer ingen ødelagte krav |
| Python-kompilering | BESTÅTT: kjøretidskildekode og tester kompileres |
| Markdown-linting | BESTÅTT: markdownlint-cli2 0.24.2, 17 Markdown-filer, ingen problemer; lange tabell-/kode-linjer er unntatt av modulens avgrensede konfigurasjon |
| PowerShell-eksempler | BESTÅTT: alle PowerShell-kodeblokker ble analysert med den opprinnelige PowerShell-parseren; eksterne kommandoer ble ikke kjørt bare fordi de kan analyseres |
| Verktøyruting med offisiell SDK | BESTÅTT for alle fem verktøyene, begge søkemodusene, validering, avviste lagre, kansellering og tilfeller med avhengighetsfeil; eksplisitt wire-discovery bekrefter at den/bruker serverresponsen og kontrollerer den valgte versjonen |
| Stdio JSON-RPC | BESTÅTT: discovery, påkrevde resultattypeverdier, feil for ikke-støttet versjon `-32022`, feil for manglende ressurs `-32602`, MRTR, operatørlogging på stderr og ingen protokollvarsling om logg selv når `logLevel` er oppgitt |
| Databasegrense | BESTÅTT med injisert pool: transaksjonslokal leietakerkontekst, bundne SQL-verdier, tilbakerulling/frigjøring ved feil og kansellering |
| Leverandørgrense | BESTÅTT med ekte HTTP-klient og injisert transport: distribusjon, omfang, forespørselstekst, vektorvalidering og redigerte feilmeldinger |
| Dokumenteksempler | Python-kildekodeutdrag og SQL/syntakskonfigurasjon/formkontroller kjøres i standard pytest-testserien; dette er ikke kjøring mot eksterne tjenester |
| Inspector 2.17.0 | BESTÅTT: moderne `tools/list` og `tools/call` for alle fem verktøyene mot den ekte stdio-app/ruteren med eksterne avhengigheter kun for testing |

Inspector ble bygget fra den offisielle kildekoden for versjon 2.17.0 på
`2069a1a4d8c777360621f4c90c04017012bd5fae`, med Node.js **26.14.0**.
Dette er **bevis på interoperabilitet med et kildebyg**, ikke en påstand om at den
publiserte npm-artefakten ble installert. CLI-kallet brukte appens Python-
tolk og
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, og
`--connect-timeout 15000`. Hvert verktøy ble deretter kalt med `--method tools/call`,
sin `--tool-name`, og eksplisitt `--tool-args-json`.

SDK-en markerer hjelpefunksjonen for loggvarsler som foreldet (SEP-2577).
Applikasjonen kaller den ikke lenger: rapportverktøyet logger et renset antall rader
via Pythons `logging` modul til stderr. Før denne endringen
sendte testserien ut fire `MCPDeprecationWarning` meldinger fra hjelpefunksjonskallet; med
advarsler behandlet som feil består den nå uten problemer. Stdio-testen på ledningsnivå bekrefter
at ingen `notifications/message` sendes selv når en forespørsel inneholder
`io.modelcontextprotocol/logLevel`, at stderr-linjen vises, og at ingen
varig endring av loggnivået finnes.

### Ny validering av loggendringen 2026-12-04

Testserien ble kjørt på nytt 2026-12-04 UTC med CPython 3.13.17, og den låste
`mcp 2.3.0`. `httpx2` ble løst til **2.16.2** i stedet for den låste
**2.17.0**: den tilgjengelige pakkekatalogen stoppet ved 2.16.2, og PyPI-fil-
verten mislyktes i TLS-håndtrykket fra den maskinen. `mcp 2.3.0` krever bare
`httpx2>=2.10.0`, men den nøyaktige **2.17.0-låsen er IKKE VERIFISERT** her. Ingen
flagg for å omgå TLS eller globale installasjoner ble brukt. Inspector ble **ikke** kjørt på nytt for
denne loggendringen; Inspector-bevisene ovenfor er fra før endringen.

## Regresjon i discovery med fast modus

SDK 2.3.0 forhåndslaster syntetisk discovery for `Client(mode="2026-07-28")`;
`session.discover()` kan returnere den uten å sende en forespørsel. Eksempelet og
protokolltestene kaller nå `send_discover("2026-07-28")`, validerer råresponsen
som `DiscoverResult`, bruker den og kontrollerer `session.protocol_version`.

Den nye regresjonstesten for eksempelinngangspunktet feilet med den opprinnelige klienten:
den registrerte ingen discovery-forespørsel. Den består med den korrigerte klienten gjennom
ekte SDK-ruting. Avgrensede protokoll-, stdio- og dokumentkontroller ga
**24 bestått** (på det tidspunktet, med fire advarsler fra SDK-ens logghjelper, som siden er fjernet):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Hele testserien ble kjørt på nytt med resultatet ovenfor. Tidligere Inspector-bevis
er fortsatt uavhengige; Inspector ble ikke kjørt på nytt for denne rettelsen av Python-klienten.

## Uttrykkelig ikke verifisert

- **PostgreSQL i drift/pgvector/RLS:** ingen konfigurert testdatabase med data.
  `test_live_database.py` hopper eksplisitt over uten `TEST_DATABASE_URL`.
  Mokker og SQL-parseren regnes ikke som bevis på RLS.
- **Foundry:** intet aktivt endepunkt, ingen distribusjon eller Azure-legitimasjon; faktisk datainntak,
  autorisasjon hos leverandør, likhetskvalitet, ventetid og kvoteatferd er ikke verifisert.
- **VS Code:** ingen samhandling med skrivebordsprogrammet eller test av interoperabilitet med nøyaktig vertsbygg.
- **Containere:** ingen kjøring av Docker-bygg/eller validering av basisavbildningens/plattform.
- **Sky:** ingen Azure-distribusjon eller test av HTTP-autorisasjonsserver/gateway,
  PostgreSQL HA-/failover, mottak i Application Insights eller måling av skykostnader.
- **Last/sikkerhetskopi:** ingen ytelsestest i produksjonsskala eller aktiv test av/gjenoppretting fra sikkerhetskopi.

Dette er eksterne akseptansetester med tydelige forutsetninger, ikke grunner
til å la den kjørbare MCP-appen bruke en eldre protokoll. Leksjonens
[leksjons-/kildekart](../README.md) skiller implementasjon fra veiledet
operatørarbeid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->