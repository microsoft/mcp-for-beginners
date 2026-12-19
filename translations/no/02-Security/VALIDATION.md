# Bevisgrunnlag for migreringen av modul 02

Observert **3. desember 2026 (UTC)**. Denne rapporten dekker de engelskspråklige
leksjonene i modul 02 og `samples/cimd-dcr-auth`, ikke hele læreplanen.
Migreringen bygger på den separate avhengighetsoppdateringen i
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Den slår ikke sammen, endrer eller erstatter den pull requesten.

## Mål og proveniens

- Protokoll: [MCP `2026-07-28`][spec], den nyeste offisielle stabile revisjonen
  observert på valideringsdatoen.
- Kjøretidsmiljø: Node.js **26.14.0**, npm **11.21.3**.
- Offisiell TypeScript-SDK: server/klient/kjerne **2.4.0**, Node-adapter
  **2.1.2**, Express-adapter **2.0.2**.
- Inspector: **2.17.0**, bygget fra den offisielle utgivelseskilden ved commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Den bygde CLI-ens `--version` returnerer `2.17.0`.

Eksemplet følger verifiserte SDK-erklæringer og disse oppstrømskildene:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderne fabrikk for tjenestelevering][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrering av primitiver og utfordringer for tilgangsomfang][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-orkestrering og binding av utsteder][oauth]).

Dette er kildereferanser, ikke påstander om at kurseksemplet er kopiert
fra et oppstrømseksempel. Kurstestene er original integrasjonskode.

## Resultater fra innebygde kommandoer

Kjør fra `02-Security/samples/cimd-dcr-auth` med kjøretidsmiljøet ovenfor:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontroll | Observert resultat |
| --- | --- |
| Installasjon med ren låsefil | Bestått |
| TypeScript-bygg med streng modus | Bestått |
| Innebygde tester | 21 bestått, inkludert de opprinnelige 12 testene |
| Reell integrasjon med Inspector CLI | 1 bestått: list opp verktøy, kall begge verktøyene |
| Tidligere innebygd npm-revisjon | Avslutningskode 0; ingen funn returnert |
| Endelig oppdatering av revisjonen | IKKE VERIFISERT: HTTP 429; direkte TLS-feil fra registeret |

`test:inspector` krever `INSPECTOR_CLI` for å angi inngangspunktet til den installerte eller
kildebygde CLI-en i versjon 2.17.0. Den kjører denne filen med samme Node-
kjørbare fil som testløperen. Den installerer ikke Inspector globalt og
bruker ikke en persons lagrede OAuth-legitimasjon.

Inspectors npm-artefakt ble ikke validert: det konfigurerte registeret
leverte ikke 2.17.0-artefakten under forberedelsen av revisjonen. Vellykket
kjøring her er bevis for den offisielle **byggingen fra kildekoden**, ikke et bevis
på at `npx` løser den utgivelsen fra alle registre.

Den endelige oppdateringen av sikkerhetsråd mot det konfigurerte registeret returnerte HTTP
`429 Too Many Requests`. En separat forespørsel til `registry.npmjs.org` mislyktes
i TLS-håndtrykket; TLS-verifisering ble ikke deaktivert. En tidligere vellykket
revisjon fant ingen avvik, men ingen av de to mislykkede oppdateringsforsøkene utgjør en ren revisjon.

## Hva testene dekker

Ressurstjeneren bruker samme applikasjonsfabrikk og JWT-verifikator i
tester og ved normal oppstart. Det finnes ingen omgåelse av autentisering i produksjon.
Den isolerte utstederen finnes bare under `test/` og genererer nye signerings-
nøkler for hvert testoppsett.

- Faktiske HTTP-kall `server/discover`, `tools/list`, og begge `tools/call`
  operasjoner; moderne forespørselsmetadata og speilede headere.
- `resultType: "complete"`, privat oppdagelse/hint om hurtigbufring av lister, ikke-støttet
  versjon `-32022`, avvisning av eldre initialisering og `405` for
  GET-operasjoner av økttypen/DELETE-operasjoner.
- JWT-verifisering, manglende og feilformatert autorisasjon, utløp, utsteder,
  målgruppe, klientidentitet, tilgangsomfang, Host- og Origin-atferd.
- `403 insufficient_scope` med en oppdagbar utfordring for tilgangsomfang før
  `greet` kjøres; `registration-info` forblir tilgjengelig for verifiserte kallere.
- S256-utveksling av autorisasjonskode med offisiell SDK og ressursindikatorer.
  Testutstederen binder koden til utfordringen, klienten, omdirigerings-URI-en
  og ressursen, og utsteder deretter en ekte JWT som godtas av ressurstjeneren.
- Kontroller av RFC 9207-utsteder før utveksling, nøyaktig sammenligning av utsteder og
  registrering med utsteder som nøkkel ved valg av en annen autorisasjonstjener.
- Kompatibilitet for DCR-forespørsel/og -svar, CIMD-identifikatorens/dokumentstruktur og
  bevaring av tjenestefeil som feil, i stedet for som
  vellykket autentisering eller reservealternativ med ugyldig brukertoken.

Dette eksemplet annonserer ingen ressurser, ledetekster, abonnementer, håndtak for applikasjonstilstand eller MRTR-
samhandlinger. Sikkerhetskravene deres
forklares i leksjonene, men fremstilles ikke som implementert testdekning.

## Dokumentasjon og begrensninger i testdekningen

Alle de seks engelske sikkerhetsleksjonene og eksempel-README-filen angir målets
revisjon og gjeldende kilder for autorisasjons-/sikkerhet. De medfølgende rettingene av
referanselenker er inkludert. Oversettelser og oversatte bilder er uendret;
arbeidsflyten for oversettelse må regenerere dem fra disse engelske kildene.

Oversettelseskilder, relativt til `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standard, avgrenset Markdown-linting **feiler fortsatt** på grunn av eksisterende formatering:
659 funn mot 666 i det uendrede sikkerhetsgrunnlaget, på tvers av de
opprinnelige sju dokumentene. En separat sammenligning uten linjelengde
viser 272 mot 278 funn. Migreringen hevder ikke å gi et rent lint-resultat
eller å undertrykke lint-regler for hele repositoriet.

Den avgrensede Markdown-kontrollen av lenker løste alle 37 lokale fillenker og kontrollerte
de nye ankerne for forespørselsmodellen. Av 77 unike eksterne URL-er svarte 75
uten feil. ISO 27001-siden returnerte HTTP 403, og den lenkede Microsoft-
artikkelen i Tech Community om API Management returnerte HTTP 400; begge er
**uverifiserte**, og er ikke bekreftet som ødelagte eller feilaktig regnet som bestått.
Rå HTML-lenker, URL-er i kodeblokker og urelaterte ankerlenker var ikke
omfattet av denne kontrollen.

OAuth-testene simulerer samtykke og omdirigeringer med en utsteder på loopback-adressen.
De er ikke en nettlesertest med en ekte identitetsleverandør./Offentlig HTTPS-
hosting og henting av CIMD, reelt brukersamtykke, innstillinger i leverandørens kontrollpanel,
regler for oppdateringstokener, skyutrulling og håndheving av SSRF-/utgående trafikk
er fortsatt **uverifisert**. Bruk en vedlikeholdt autorisasjonsleverandør
og følg [gjeldende autorisasjons-][auth] og [sikkerhetsveiledningen][security]
før utrulling.

Avhengighetsrevisjonen er et resultat fra pakkebehandleren på et bestemt tidspunkt, ikke en
sikkerhetsgodkjenning, en avklaring av GitHub-varsler eller en revisjon av alle
verktøyenes atferd. Rå varseloppføringer og private revisjonsdata er ikke inkludert
i denne offentlige rapporten.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->