# Ebidensya ng migration ng Module 02

Naobserbahan noong **Disyembre 3, 2026 (UTC)**. Saklaw ng ulat na ito ang mga araling
English sa Module 02 at `samples/cimd-dcr-auth`, hindi ang buong kurikulum.
Nakabatay ang migration sa hiwalay na pag-update ng dependency sa
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Hindi nito pinagsasama, binabago, o pinapalitan ang pull request na iyon.

## Target at pinagmulan

- Protocol: [MCP `2026-07-28`][spec], ang pinakabagong opisyal na stable na rebisyon
  na naobserbahan sa petsa ng validation.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Opisyal na TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, binuo mula sa opisyal na source ng release sa commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Ibinabalik ng binuong CLI ang `--version` ay `2.17.0`.

Sinusunod ng sample ang mga na-verify na deklarasyon ng SDK at ang mga upstream source na ito:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([modernong factory para sa paghahatid][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([pagpaparehistro ng primitive at mga hamon sa scope][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestration ng OAuth at pag-uugnay sa issuer][oauth]).

Mga sanggunian ito sa source, hindi pahayag na kinopya ang sample ng kurso
mula sa isang upstream sample. Orihinal na integration code ang mga test ng kurso.

## Mga resulta ng native command

Patakbuhin mula sa `02-Security/samples/cimd-dcr-auth` gamit ang runtime sa itaas:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Pagsusuri | Naobserbahang resulta |
| --- | --- |
| Pag-install mula sa malinis na lockfile | Pumasa |
| Mahigpit na TypeScript build | Pumasa |
| Mga native test | 21 ang pumasa, kabilang ang orihinal na 12 test |
| Tunay na integration sa Inspector CLI | 1 ang pumasa: ilista ang mga tool, tawagin ang parehong tool |
| Naunang native na npm audit | Exit 0; walang nakitang isyu |
| Panghuling pag-refresh ng audit | HINDI NA-VERIFY: HTTP 429; direktang pagkabigo ng registry TLS |

`test:inspector` nangangailangan ng `INSPECTOR_CLI` upang tukuyin ang naka-install o
source-built na 2.17.0 CLI entry point. Pinapatakbo nito ang file na iyon gamit ang kaparehong Node
executable ng test runner. Hindi nito ini-install ang Inspector sa buong sistema o
ginagamit ang naka-save na OAuth credentials ng sinumang tao.

Hindi na-validate ang npm artifact ng Inspector: hindi ibinigay ng naka-configure na registry
ang 2.17.0 artifact habang inihahanda ang audit. Ang matagumpay na
pagpapatakbo rito ay ebidensya para sa opisyal na **source build**, hindi patunay
na `npx` naresolba ang release na iyon sa bawat registry.

Nagbalik ng HTTP ang huling pag-refresh ng advisory sa naka-configure na registry
`429 Too Many Requests`. Nabigo ang hiwalay na kahilingan sa `registry.npmjs.org` TLS handshake nito
; hindi in-off ang pag-verify ng TLS. Walang nakitang isyu sa naunang matagumpay na
audit, pero hindi malinis na audit ang alinman sa dalawang nabigong pag-refresh.

## Mga sinusubok ng mga test

Gumagamit ang resource server ng parehong application factory at JWT verifier sa
mga test at sa normal na pagsisimula. Walang pag-bypass sa production authentication.
Umiiral lang ang hiwalay na issuer sa ilalim ng `test/` at bumubuo ito ng mga bagong signing
key para sa bawat fixture.

- Aktuwal na HTTP `server/discover`, `tools/list`, at parehong `tools/call`
  operasyon; modernong metadata ng request at mga naka-mirror na header.
- `resultType: "complete"`pribadong discovery/mga pahiwatig sa cache ng listahan, hindi sinusuportahang
  bersyon `-32022`pagtanggi sa legacy initialization, at `405` para sa
  mga GET-style na session/at DELETE na operasyon.
- Pag-verify ng JWT, nawawala at mali ang pagkakabuo ng authorization, pag-expire, issuer,
  audience, pagkakakilanlan ng client, mga scope, Host, at asal ng Origin.
- `403 insufficient_scope` na may matutuklasang hamon sa scope bago tumakbo ang
  `greet` ; `registration-info` nananatiling magagamit ng mga na-verify na caller.
- Pagpapalitan ng authorization code gamit ang S256 ng opisyal na SDK at mga resource indicator.
  Iniuugnay ng test issuer ang code sa hamon nito, client, redirect URI,
  at resource, saka nagbibigay ng tunay na JWT na tinatanggap ng resource server.
- Mga pagsusuri sa issuer ng RFC 9207 bago ang pagpapalitan, eksaktong paghahambing ng issuer, at
  pagpaparehistrong nakatali sa issuer kapag pumipili ng ibang authorization server.
- Kahilingan sa DCR/pagiging tugma ng tugon, identifier ng CIMD/anyo ng dokumento, at
  pagpapanatili ng mga pagkabigo ng serbisyo bilang mga error sa halip na
  matagumpay na authentication o fallback para sa invalid na user token.

Hindi inaanunsyo ng sample na ito ang mga resource, prompt, subscription, handle ng state ng application, o interaksyon sa MRTR.
Ipinapaliwanag sa mga aralin ang mga kinakailangan sa seguridad ng mga ito; hindi ipinapakita ang mga ito bilang saklaw ng mga test na naipatupad.
—

## Mga limitasyon ng dokumentasyon at saklaw

Tinutukoy ng lahat ng anim na araling pangseguridad sa English at ng README ng sample ang target
na rebisyon at ang kasalukuyang mga pinagmumulan ng seguridad sa/authorization. Kasama ang mga ibinigay na pag-aayos sa sanggunian
ng link. Hindi binago ang mga pagsasalin at isinaling larawan; kailangang buuing muli ng
workflow ng pagsasalin ang mga ito mula sa mga source na ito sa English.

Mga source ng pagsasalin, kaugnay ng `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Nananatiling may mga error ang karaniwang scoped Markdown lint **nabibigo** dahil sa umiiral na pag-format:
659 ang nakita kumpara sa 666 sa hindi binagong security baseline, sa kabuuan ng
orihinal na pitong dokumento. Sa hiwalay na paghahambing na hindi kasama ang haba ng linya,
272 ang nakita kumpara sa 278. Hindi ipinapahayag ng migration na malinis ang resulta ng lint
o na pinipigilan nito ang mga panuntunan ng lint sa buong repository.

Nalutas ng scoped Markdown link audit ang lahat ng 37 lokal na link ng file at sinuri
ang mga bagong anchor ng modelo ng request. Sa 77 natatanging external URL, 75 ang matagumpay na tumugon.
Nagbalik ng HTTP 403 ang pahina ng ISO 27001, at nagbalik ng HTTP 400 ang naka-link na artikulo sa Microsoft
Tech Community API Management; hindi na-verify ang dalawa at
**hindi na-verify**, hindi kinumpirmang sira o tahimik na ibinilang na pumasa.
Hindi saklaw ng pagsusuring ito ang mga raw HTML link, URL sa loob ng mga code block, at mga walang kaugnayang anchor.
—

Ginagaya ng mga OAuth test ang pahintulot at mga redirect gamit ang loopback issuer.
Hindi ito tunay na test sa browser ng identity provider/ang pagho-host at pagkuha ng pampublikong HTTPS CIMD
ang tunay na pahintulot ng user, mga setting sa dashboard ng provider,
patakaran sa refresh token, cloud deployment, at pagpigil sa SSRF sa/papalabas na trapiko
ay nananatiling **hindi na-verify**. Gumamit ng pinananatiling authorization provider
at sundin ang [kasalukuyang gabay sa authorization][auth] at [gabay sa seguridad][security]
bago mag-deploy.

Resulta lang sa isang takdang panahon ang dependency audit ng package manager, hindi
security clearance, pagresolba sa mga alerto ng GitHub, o pag-audit sa asal ng bawat
tool. Hindi kasama sa pampublikong ulat na ito ang mga raw alert record at pribadong datos ng audit
.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->