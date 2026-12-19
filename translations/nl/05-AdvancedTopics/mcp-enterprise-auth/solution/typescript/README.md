# Enterprise-authenticatielab: TypeScript-oplossing

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze port voert het kerncontract van het lab in-process uit, met dezelfde lokale issuers,
doelgroepen en client-ID's als de [Python-oplossing](../python/README.md). Er
is geen MCP SDK nodig, omdat dit tokenuitgifte en controles behandelt en geen
MCP-transport. Bij elke uitvoering worden de ondertekeningssleutels gegenereerd, dus de repository bevat geen
sleutels.

## Vereisten

- Node.js 26.14.0
- Geen cloudresources, accounts of netwerktoegang

## Uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
npm ci
npm run build
npm test
```

Verwacht `tests 13`, `pass 13`, en `fail 0`. Voer het volgende uit om de
samenvatting zonder tokens van elk scenario af te drukken: `npm start`.

## Wat de tests aantonen

Elke test eindigt met een audit, in `src/audit.ts`, die elk token controleert
dat is uitgegeven of geaccepteerd, en een foutmelding geeft als een flow de toegang verruimt. Een flow die moet
stoppen, geeft ook geen tokenrespons en geen toolresultaat.

| Criterium | Test |
| --- | --- |
| Drie verschillende doelgroepen in de ID-JAG-uitwisseling, en de MCP-server weigert een ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Een token voor clientreferenties heeft geen gebruikerssubject en kan geen tool aanroepen die gebruikersdelegatie vereist | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Een token voor een verkeerde doelgroep wordt geweigerd, met een controle voor de juiste doelgroep | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Terugvallen op gebruikersdelegatie wanneer EMA niet wordt aangekondigd | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Een nette foutafhandeling wanneer EMA vereist is of er geen terugvaloptie is | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Een RFC 9207 `iss` mismatch stopt de client voordat er een tokenverzoek wordt gedaan | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Een afgewezen refreshtoken leidt tot nieuwe autorisatie met dezelfde scopes | `handles a declined refresh token by re-authorizing with the same scopes` |
| Geen `offline_access` verzoek wanneer de AS het niet vermeldt | `doesn't ask for offline_access when the AS doesn't list it` |
| Een refresh voegt nooit scopes toe | `never lets a refresh add scopes` |
| Metadata-URL's met pad, in SEP-2351-volgorde | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Referenties zijn gekoppeld aan de issuer | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Gebruikersdelegatie met PKCE, `resource`, en step-up | `user delegation steps up to notes:write and acts for Alice` |

Als je de `iss` vergelijking uit `checkAuthorizationResponse` in
`src/client.ts`verwijdert, mislukken de twee RFC 9207-tests.

## Wat deze port niet herhaalt

Het Python-lab behandelt ook het volgende, maar deze port niet:

- De authenticatieproviders van de MCP Python SDK met de fixtures
- CIMD- en DCR-registratie nadat de server is verplaatst, en DCR `application_type`
- De tabellen met ID-JAG-claimschendingen en IdP-groepsbeleid
- Een test die niet-overeenkomende `Mcp-Method` of `Mcp-Name` headers verstuurt. De
  resource server controleert ze, maar geen enkele test in deze port verstuurt een mismatch.
- De consistentiecontroles voor het transcript en de README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->