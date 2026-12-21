# Bewijs van de migratie van Module 02

Waargenomen op **3 december 2026 (UTC)**. Dit rapport behandelt de Engelstalige
lessen van Module 02 en `samples/cimd-dcr-auth`, niet het volledige curriculum.
De migratie bouwt voort op de afzonderlijke afhankelijkheidsupdate in
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Deze voegt die pull request niet samen, wijzigt die niet en vervangt die niet.

## Doel en herkomst

- Protocol: [MCP `2026-07-28`][spec], de meest recente officiële stabiele revisie
  waargenomen op de validatiedatum.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Officiële TypeScript-SDK: server/client/core **2.4.0**, Node-adapter
  **2.1.2**, Express-adapter **2.0.2**.
- Inspector: **2.17.0**, gebouwd op basis van de officiële releasebroncode op commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  De gebouwde CLI `--version` retourneert `2.17.0`.

Het voorbeeld volgt geverifieerde SDK-declaraties en deze upstream-bronnen:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderne serving-factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registratie van primitives en scope-uitdagingen][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-orkestratie en issuer-binding][oauth]).

Dit zijn bronverwijzingen, geen beweringen dat het cursusvoorbeeld is gekopieerd
van een upstream-voorbeeld. De cursustests zijn originele integratiecode.

## Native opdrachtresultaten

Uitgevoerd vanuit `02-Security/samples/cimd-dcr-auth` met de bovenstaande runtime:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Controle | Waargenomen resultaat |
| --- | --- |
| Schone installatie vanuit lockfile | Geslaagd |
| Strikte TypeScript-build | Geslaagd |
| Native tests | 21 geslaagd, waaronder de oorspronkelijke 12 tests |
| Echte Inspector CLI-integratie | 1 geslaagd: tools weergeven, beide tools aanroepen |
| Eerdere native npm-audit | Afsluitcode 0; geen bevindingen |
| Laatste auditvernieuwing | NIET GEVERIFIEERD: HTTP 429; rechtstreekse TLS-fout bij registry |

`test:inspector` vereist `INSPECTOR_CLI` om het geïnstalleerde of
uit broncode gebouwde CLI-startpunt van versie 2.17.0 aan te duiden. Het voert dat bestand uit met hetzelfde Node-
uitvoerbare bestand als de testrunner. Inspector wordt niet globaal geïnstalleerd en er worden geen
opgeslagen OAuth-inloggegevens van een persoon gebruikt.

Het npm-artifact van Inspector is niet gevalideerd: de geconfigureerde registry
leverde tijdens de auditvoorbereiding het artifact van versie 2.17.0 niet. De geslaagde
uitvoering hier vormt bewijs voor de officiële **build vanuit broncode**, maar geen bewijs
dat `npx` die release in elke registry kan ophalen.

De laatste vernieuwing van de beveiligingsadviezen via de geconfigureerde registry gaf HTTP
`429 Too Many Requests`. Een afzonderlijk verzoek aan `registry.npmjs.org` mislukte
tijdens de TLS-handshake; TLS-verificatie is niet uitgeschakeld. Een eerdere geslaagde
audit leverde geen bevindingen op, maar geen van beide mislukte vernieuwingen is een schone audit.

## Wat de tests behandelen

De resourceserver gebruikt dezelfde applicatiefactory en JWT-verificateur in
tests en bij normale opstart. Er is geen omzeiling van productieauthenticatie.
De geïsoleerde issuer bestaat alleen onder `test/` en genereert nieuwe ondertekenings-
sleutels voor elke fixture.

- Echte HTTP `server/discover`, `tools/list`, en beide `tools/call`
  bewerkingen; moderne aanvraagmetadata en gespiegelde headers.
- `resultType: "complete"`, privédetectie/cachinghints voor lijsten, niet-ondersteunde
  versie `-32022`, afwijzing van verouderde initialisatie en `405` voor
  GET-bewerkingen in sessiestijl/en DELETE-bewerkingen.
- JWT-verificatie, ontbrekende en ongeldige autorisatie, verloop, issuer,
  audience, clientidentiteit, scopes, Host- en Origin-gedrag.
- `403 insufficient_scope` met een detecteerbare scope-uitdaging voordat
  `greet` wordt uitgevoerd; `registration-info` blijft beschikbaar voor geverifieerde aanroepers.
- Autorisatiecode-uitwisseling met S256 en resource-indicatoren via de officiële SDK.
  De testissuer bindt de code aan de challenge, client, redirect-URI
  en resource, en geeft vervolgens een echte JWT uit die door de resourceserver wordt geaccepteerd.
- RFC 9207-issuercontroles vóór uitwisseling, exacte issuervergelijking en
  issuergebonden registratie bij het selecteren van een andere autorisatieserver.
- DCR-aanvraag/compatibiliteit van het antwoord, CIMD-identifier/documentstructuur en
  het behouden van servicefouten als fouten, in plaats van ze als authenticatie-
  succes of als terugval naar een ongeldig gebruikerstoken te behandelen.

Dit voorbeeld biedt geen resources, prompts, subscriptions, handles voor applicatiestatus of MRTR-
interacties aan. De beveiligingsvereisten daarvoor worden in de lessen
uitgelegd en niet voorgesteld als geïmplementeerde testdekking.

## Documentatie en beperkingen van de dekking

Alle zes Engelstalige beveiligingslessen en de README van het voorbeeld vermelden de doel-
revisie en actuele autorisatie-/beveiligingsbronnen. De meegeleverde reparaties van verwijzingen
zijn opgenomen. Vertalingen en vertaalde afbeeldingen zijn ongewijzigd;
de vertaalworkflow moet ze opnieuw genereren op basis van deze Engelstalige bronnen.

Vertaalbronnen, relatief ten opzichte van `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

De standaard, afgebakende Markdown-lintcontrole blijft **mislukken** op bestaande opmaak:
659 bevindingen tegenover 666 in de ongewijzigde beveiligingsbaseline, verspreid over de
oorspronkelijke zeven documenten. Een afzonderlijke vergelijking zonder de controle op
regellengte telt 272 tegenover 278 bevindingen. De migratie claimt geen schone lint-
resultaten en onderdrukt geen lintregels voor de hele repository.

Bij de afgebakende controle van Markdown-links zijn alle 37 lokale bestandslinks opgelost en zijn
de nieuwe ankers voor aanvraagmodellen gecontroleerd. Van de 77 verschillende externe URL's reageerden er 75
succesvol. De ISO 27001-pagina gaf HTTP 403 en het gelinkte Microsoft-
Tech Community-artikel over API Management gaf HTTP 400; beide zijn
**niet geverifieerd**, en zijn niet bevestigd als defect of stilzwijgend als geslaagd meegerekend.
HTML-links, URL's in codeblokken en niet-gerelateerde ankers vielen
buiten deze controle.

De OAuth-tests simuleren toestemming en omleidingen met een loopback-issuer.
Het zijn geen browsertests met een echte identiteitsprovider. Openbare HTTPS-/hosting en het ophalen van CIMD, echte gebruikerstoestemming, instellingen in het providerdashboard,
beleid voor vernieuwingstokens, clouddistributie en uitgaande SSRF-
verkeersafdwinging blijven/voor uitgaand verkeer
niet **geverifieerd**. Gebruik een onderhouden autorisatieprovider
en volg de [actuele autorisatie-][auth] en [beveiligingsrichtlijnen][security]
voordat je implementeert.

De afhankelijkhedenaudit is een momentopname van het pakketbeheerprogramma, geen
beveiligingsgoedkeuring, oplossing van GitHub-waarschuwingen of audit van het gedrag van elk
hulpmiddel. Ruwe waarschuwingsgegevens en private auditgegevens zijn niet opgenomen
in dit openbare rapport.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->