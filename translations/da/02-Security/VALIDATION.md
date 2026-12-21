# Dokumentation for migreringen af modul 02

Observeret den **3. december 2026 (UTC)**. Denne rapport dækker de engelsksprogede
lektioner i modul 02 og `samples/cimd-dcr-auth`, ikke hele pensum.
Migreringen bygger på den separate afhængighedsopdatering i
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Den fletter, ændrer eller erstatter ikke den pull request.

## Mål og oprindelse

- Protokol: [MCP `2026-07-28`][spec], den seneste officielle stabile revision
  observeret på valideringsdatoen.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Officiel TypeScript-SDK: server/klient/kerne **2.4.0**, Node-adapter
  **2.1.2**, Express-adapter **2.0.2**.
- Inspector: **2.17.0**, bygget fra den officielle udgivelses kildekode ved commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Den byggede CLI's `--version` returnerer `2.17.0`.

Eksemplet følger verificerede SDK-erklæringer og disse upstream-kilder:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderne serveringsfabrik][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrering af primitiver og scope-udfordringer][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-orkestrering og binding af udsteder][oauth]).

Disse er kildehenvisninger, ikke påstande om, at kursuseksemplet er kopieret
fra et upstream-eksempel. Kursustestene er original integrationskode.

## Resultater af native kommandoer

Kør fra `02-Security/samples/cimd-dcr-auth` med ovenstående runtime:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontrol | Observeret resultat |
| --- | --- |
| Installation fra en ren låsefil | Bestået |
| Streng TypeScript-build | Bestået |
| Native tests | 21 bestået, herunder de oprindelige 12 tests |
| Integration med den faktiske Inspector-CLI | 1 bestået: vis værktøjer, kald begge værktøjer |
| Tidligere native npm-audit | Afslutningskode 0; ingen fund returneret |
| Endelig opdatering af audit | IKKE VERIFICERET: HTTP 429; direkte TLS-fejl fra registry |

`test:inspector` kræver `INSPECTOR_CLI` for at angive den installerede eller
kildebyggede CLI-indgang for 2.17.0. Den kører den fil med den samme Node
eksekverbare fil som testrunneren. Den installerer ikke Inspector globalt og
bruger ikke en persons gemte OAuth-legitimationsoplysninger.

Inspectors npm-artifact blev ikke valideret: det konfigurerede registry
stillede ikke 2.17.0-artifacten til rådighed under forberedelsen af auditten. En vellykket
kørsel her er dokumentation for den officielle **kildebuild**, ikke bevis
på `npx` at den opløser den udgivelse i alle registries.

Den endelige opdatering af sikkerhedsmeddelelser fra det konfigurerede registry returnerede HTTP
`429 Too Many Requests`. En separat anmodning til `registry.npmjs.org` mislykkedes
under TLS-handshaken; TLS-verifikation blev ikke deaktiveret. En tidligere vellykket
audit returnerede ingen fund, men ingen af de mislykkede opdateringer udgør en ren audit.

## Hvad testene afprøver

Ressourceserveren bruger den samme applikationsfabrik og JWT-verifikator i
testene og ved normal opstart. Der er ingen omgåelse af produktionsautentificering.
Den isolerede udsteder findes kun under `test/` og genererer friske signerings
nøgler til hver fixture.

- Faktiske HTTP `server/discover`, `tools/list`, og begge `tools/call`
  handlinger; moderne anmodningsmetadata og spejlede headere.
- `resultType: "complete"`, privat discovery/cachehenvisninger til lister, ikke-understøttet
  version `-32022`, afvisning af ældre initialisering og `405` for
  GET-lignende session/DELETE-handlinger.
- JWT-verifikation, manglende og fejlformet autorisation, udløb, udsteder,
  målgruppe, klientidentitet, scopes samt Host- og Origin-adfærd.
- `403 insufficient_scope` med en synlig scope-udfordring, før
  `greet` køres; `registration-info` forbliver tilgængelig for verificerede kaldere.
- Autorisation via S256-udveksling af authorization code med den officielle SDK og resource-indikatorer.
  Testudstederen knytter koden til dens udfordring, klient, omdirigerings-URI
  og resource og udsteder derefter et reelt JWT, som accepteres af ressourceserveren.
- RFC 9207-kontrol af udsteder før udveksling, nøjagtig sammenligning af udsteder og
  registrering med udsteder som nøgle ved valg af en anden autorisationsserver.
- Kompatibilitet med DCR-anmodningens/svar, CIMD-identifikatorens/dokumentstruktur og
  bevarelse af tjenestefejl som fejl i stedet for som vellykket autentificering
  eller reserveadfærd med ugyldigt brugertoken.

Dette eksempel annoncerer ingen resources, prompts, abonnementer, håndtag til applikationstilstand eller MRTR
interaktioner. Deres sikkerhedskrav
forklares i lektionerne og fremstilles ikke som implementeret testdækning.

## Dokumentation og dækningsbegrænsninger

Alle seks engelsksprogede sikkerhedslektioner og eksemplets README angiver mål
revisionen og de aktuelle kilder til autorisations/sikkerhed. De angivne rettelser af reference
links er inkluderet. Oversættelser og oversatte billeder er uændrede;
oversættelsesarbejdsgangen skal generere dem igen ud fra disse engelske kilder.

Oversættelseskilder, relativt til `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standard Markdown-lint med afgrænset omfang **fejler stadig** på grund af eksisterende formatering:
659 fund mod 666 i den uændrede sikkerhedsbaseline på tværs af de
oprindelige syv dokumenter. En separat sammenligning, der udelader linjelængde,
viser 272 mod 278 fund. Migreringen hævder ikke at give et rent lint
resultat eller at undertrykke lint-regler, der gælder for hele repositoryet.

Markdown-linkkontrollen med afgrænset omfang fandt alle 37 lokale fillinks og kontrollerede
de nye anmodningsmodel-ankre. Af 77 forskellige eksterne URL'er svarede 75
korrekt. ISO 27001-siden returnerede HTTP 403, og den tilknyttede Microsoft
Tech Community-artikel om API Management returnerede HTTP 400; begge er
**uverificerede**, — de er hverken bekræftet defekte eller stiltiende talt som beståede.
Rå HTML-links, URL'er i kodeblokke og uvedkommende ankre var ikke
omfattet af denne kontrol.

OAuth-testene simulerer samtykke og omdirigeringer med en loopback-udsteder.
De er ikke en reel browsertest af en identitetsudbyder. Offentlig HTTPS-/hosting og hentning af CIMD
samt reelt brugersamtykke, indstillinger i udbyderens kontrolpanel,
politik for refresh-tokens, cloudinstallation og produktionsmæssig SSRF-/udgående trafik-
håndhævelse er fortsat **uverificeret**. Brug en vedligeholdt autorisationsudbyder
og følg den [aktuelle autorisations-][auth] og [sikkerhedsvejledning][security]
før implementering.

Afhængighedsauditten er et øjebliksbillede af et pakkestyringsresultat, ikke en
sikkerhedsgodkendelse, en løsning på GitHub-advarsler eller en audit af hver enkelt
værktøjs adfærd. Rå advarselsregistre og private auditdata er ikke inkluderet
i denne offentlige rapport.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->