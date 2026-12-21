# Maabara ya uthibitishaji wa biashara: suluhisho la TypeScript

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toleo hili hutekeleza mkataba mkuu wa maabara ndani ya mchakato, kwa kutumia watoa-tokeni wa ndani,
hadhira na vitambulisho vya mteja sawa na vilivyo katika [suluhisho la Python](../python/README.md). Halihitaji
SDK ya MCP, kwa sababu linashughulikia utoaji na ukaguzi wa tokeni badala ya usafirishaji wa MCP. Kila utekelezaji hutengeneza funguo zake za kusaini, kwa hiyo hazina haina
funguo
.

## Masharti ya awali

- Node.js 26.14.0
- Hakuna rasilimali za wingu, akaunti au ufikiaji wa mtandao

## Iendeshe

Kutoka kwenye folda hii, endesha:

```powershell
npm ci
npm run build
npm test
```

Tarajia `tests 13`, `pass 13`na `fail 0`. Ili kuchapisha muhtasari usio na tokeni wa kila hali, endesha
Muhtasari wa kila hali usio na tokeni, endesha `npm start`.

## Mambo yanayothibitishwa na majaribio

Kila jaribio huishia kwa ukaguzi katika `src/audit.ts`, unaothibitisha kila tokeni
iliyotolewa au kukubaliwa na hutupa hitilafu ikiwa mtiririko wowote ulipanua ufikiaji. Mtiririko unaopaswa
kusimama pia hauna jibu la tokeni wala matokeo ya zana.

| Kigezo | Jaribio |
| --- | --- |
| Hadhira tatu tofauti katika ubadilishanaji wa ID-JAG, na seva ya MCP hukataa ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Tokeni ya client credentials haina subject ya mtumiaji na haiwezi kuita zana iliyokasimiwa na mtumiaji | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Tokeni yenye hadhira isiyo sahihi hukataliwa, huku tokeni ya udhibiti ikiwa na hadhira sahihi | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Kurejea kwenye ukasimu wa mtumiaji wakati EMA haijatangazwa | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Kushindwa safi pale EMA inapohitajika au hakuna njia ya kurejea | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Kutolingana kwa RFC 9207 `iss` husimamisha mteja kabla ya ombi lolote la tokeni | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Tokeni ya kuonyesha upya iliyokataliwa husababisha idhini kutolewa upya kwa upeo huohuo | `handles a declined refresh token by re-authorizing with the same scopes` |
| Hakuna `offline_access` inayoombwa ikiwa AS haijaorodhesha | `doesn't ask for offline_access when the AS doesn't list it` |
| Uonyeshaji upya hauongezi kamwe upeo | `never lets a refresh add scopes` |
| URL za metadata zenye njia kwa mpangilio wa SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Vitambulisho vya kuingia hufungamanishwa na mtoaji | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Ukasimu wa mtumiaji kwa PKCE, `resource`na uthibitishaji wa hatua ya juu | `user delegation steps up to notes:write and acts for Alice` |

Ukiondoa `iss` ulinganisho kutoka kwenye `checkAuthorizationResponse` katika
`src/client.ts`, majaribio mawili ya RFC 9207 hushindwa.

## Mambo ambayo toleo hili halijumuishi tena

Maabara ya Python pia hushughulikia haya, na toleo hili halijumuishi:

- Watoa uthibitishaji wa SDK ya MCP Python dhidi ya fixtures
- Usajili wa CIMD na DCR baada ya seva kuhamishwa, na DCR `application_type`
- Majedwali ya ukiukaji wa madai ya ID-JAG na sera ya makundi ya IdP
- Jaribio linalotuma vichwa vya `Mcp-Method` au `Mcp-Name` visivyolingana. Seva ya
  rasilimali huvikagua, lakini hakuna jaribio katika toleo hili linalotuma kutolingana.
- Ukaguzi wa ulinganifu wa transcript na README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->