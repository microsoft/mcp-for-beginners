# Lab ng enterprise authentication: solusyon sa TypeScript

> Tinutukoy ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pinapatakbo ng port na ito ang pangunahing kontrata ng lab sa loob ng proseso, gamit ang parehong mga lokal na issuer,
audience, at client ID gaya ng sa [solusyon sa Python](../python/README.md). Hindi
nangangailangan ng MCP SDK, dahil saklaw nito ang pag-isyu at pagsusuri ng token sa halip na isang
transport ng MCP. Bumubuo ng mga signing key ang bawat pagtakbo, kaya walang
susi sa repositoryo.

## Mga Kinakailangan

- Node.js 26.14.0
- Walang kinakailangang cloud resource, account, o access sa network

## Patakbuhin ito

Patakbuhin ang sumusunod mula sa folder na ito:

```powershell
npm ci
npm run build
npm test
```

Asahan ang `tests 13`, `pass 13`, at `fail 0`. Para ipakita ang buod ng bawat senaryo na walang mga token, patakbuhin ang
Patakbuhin ang sumusunod para ipakita ang buod ng bawat senaryo na walang mga token: `npm start`.

## Ano ang pinatutunayan ng mga pagsubok

Nagtatapos ang bawat pagsubok sa isang audit, sa `src/audit.ts`na nagbe-verify sa bawat token na
na-isyu o tinanggap, at nagtatapon ng error kung nagpalawak ng access ang anumang daloy. Wala ring tugon na may token at resulta ng tool ang daloy na kailangang huminto.
Ang daloy na kailangang huminto ay wala ring tugon na may token at resulta ng tool.

| Pamantayan | Pagsubok |
| --- | --- |
| Tatlong magkakaibang audience sa palitan ng ID-JAG, at tinatanggihan ng MCP server ang isang ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Walang user subject ang token na client credentials, at hindi ito magagamit para tumawag sa tool na itinalaga sa user | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Tinatanggihan ang token na may maling audience, habang tinatanggap ang isang control na may tamang audience | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Paglipat sa delegasyon ng user kapag hindi inanunsyo ang EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Malinis na pagkabigo kapag kinakailangan ang EMA o walang fallback | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Ang isang RFC 9207 `iss` na mismatch ay nagpapatigil sa client bago ang anumang kahilingan para sa token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Ang pagtanggi sa refresh token ay nagdudulot ng muling pag-authorization gamit ang parehong mga scope | `handles a declined refresh token by re-authorizing with the same scopes` |
| Walang `offline_access` kahilingan kapag hindi ito nakalista ng AS | `doesn't ask for offline_access when the AS doesn't list it` |
| Hindi kailanman nagdaragdag ng mga scope ang pag-refresh | `never lets a refresh add scopes` |
| Mga metadata URL na may path, ayon sa pagkakasunod-sunod ng SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Nakabatay sa issuer ang mga kredensyal | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegasyon ng user gamit ang PKCE, `resource`, at step-up | `user delegation steps up to notes:write and acts for Alice` |

Kung aalisin mo ang `iss` paghahambing mula sa `checkAuthorizationResponse` sa
`src/client.ts`, mabibigo ang dalawang pagsubok sa RFC 9207.

## Mga hindi inuulit ng port na ito

Saklaw din ng Python lab ang mga sumusunod, ngunit hindi ito inuulit ng port na ito:

- Mga auth provider ng MCP Python SDK laban sa mga fixture
- Pagpaparehistro ng CIMD at DCR matapos mailipat ang server, at DCR `application_type`
- Mga talahanayan ng mga paglabag sa claim ng ID-JAG at patakaran ng grupo ng IdP
- Isang pagsubok na nagpapadala ng hindi magkatugmang `Mcp-Method` o `Mcp-Name` na mga header. Sinusuri ng
  resource server ang mga ito, ngunit walang pagsubok sa port na ito ang nagpapadala ng hindi magkatugmang halaga.
- Mga pagsusuri sa pagkakatugma ng transcript at README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->