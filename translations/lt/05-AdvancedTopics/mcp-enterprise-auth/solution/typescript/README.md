# Įmonių autentifikavimo laboratorija: TypeScript sprendimas

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ši versija vykdo pagrindinę laboratorijos sutartį tame pačiame procese, naudodama tuos pačius vietinius išdavėjus,
auditorijas ir klientų ID kaip ir [Python sprendime](../python/README.md). Jai
nereikia MCP SDK, nes joje nagrinėjamas žetonų išdavimas ir tikrinimas, o ne
MCP transportas. Kiekvieno paleidimo metu sugeneruojami pasirašymo raktai, todėl saugykloje nėra
raktų.

## Būtinosios sąlygos

- Node.js 26.14.0
- Nereikia debesijos išteklių, paskyrų ar tinklo prieigos

## Paleidimas

Šiame aplanke vykdykite:

```powershell
npm ci
npm run build
npm test
```

Tikėkitės `tests 13`, `pass 13`, ir `fail 0`. Norėdami išspausdinti kiekvieno scenarijaus
suvestinę be žetonų, vykdykite `npm start`.

## Ką įrodo testai

Kiekvienas testas baigiamas auditu, kuris `src/audit.ts`, patikrina kiekvieną žetoną
išduotą arba priimtą, ir sukelia klaidą, jei kuris nors srautas išplėtė prieigą. Srautas, kuris privalo
sustoti, taip pat nepateikia nei žetono atsakymo, nei įrankio rezultato.

| Kriterijus | Testas |
| --- | --- |
| ID-JAG apsikeitimo procese naudojamos trys skirtingos auditorijos, o MCP serveris atmeta ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Kliento įgaliojimų žetone nėra naudotojo subjekto, todėl juo negalima iškviesti naudotojo delegavimo įrankio | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Netinkamos auditorijos žetonas atmetamas, o tinkamos auditorijos žetonas naudojamas kaip kontrolinis | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Grįžtama prie naudotojo delegavimo, kai EMA nepaskelbta | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Tvarkingai nutraukiama, kai EMA būtina arba nėra atsarginio varianto | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` neatitiktis sustabdo klientą dar prieš bet kokią žetono užklausą | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Atmestas atnaujinimo žetonas lemia pakartotinį autorizavimą su tomis pačiomis apimtimis | `handles a declined refresh token by re-authorizing with the same scopes` |
| Nesiunčiama `offline_access` užklausa, jei AS jos nenurodo | `doesn't ask for offline_access when the AS doesn't list it` |
| Atnaujinant apimtys niekada nepadidinamos | `never lets a refresh add scopes` |
| Metaduomenų URL su kelio dalimis pateikiami SEP-2351 nurodyta tvarka | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Prisijungimo duomenys susiejami su išdavėju | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Naudotojo delegavimas su PKCE, `resource`, ir sustiprintas autentifikavimas | `user delegation steps up to notes:write and acts for Alice` |

Jei pašalinsite `iss` palyginimą iš `checkAuthorizationResponse` esančioje
`src/client.ts`, abu RFC 9207 testai nepraeis.

## Ko ši versija nekartoja

Python laboratorijoje taip pat nagrinėjami šie dalykai, kurių šioje versijoje nėra:

- MCP Python SDK autentifikavimo teikėjai, išbandyti su fikstūromis
- CIMD ir DCR registracija serveriui pakeitus vietą, taip pat DCR `application_type`
- ID-JAG teiginių pažeidimų ir IdP grupių politikos lentelės
- Testas, siunčiantis nesutampančias `Mcp-Method` arba `Mcp-Name` antraštes. Išteklių
  serveris jas tikrina, tačiau nė vienas šios versijos testas nesiunčia neatitinkančių reikšmių.
- Transkripto ir README nuoseklumo patikros

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->