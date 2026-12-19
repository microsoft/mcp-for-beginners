# Ushahidi wa uhamishaji wa Module 02

Ulizingatiwa tarehe **3 Desemba 2026 (UTC)**. Ripoti hii inahusu masomo ya Kiingereza ya
Module 02 na `samples/cimd-dcr-auth`, si mtaala mzima.
Uhamishaji huu unajengwa juu ya sasisho tofauti la utegemezi katika
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Hauchanganyi, haubadilishi, wala kuchukua nafasi ya ombi hilo la kuvuta.

## Lengo na chanzo

- Itifaki: [MCP `2026-07-28`][spec], toleo thabiti rasmi la hivi karibuni
  lililoonekana tarehe ya uthibitishaji.
- Mazingira ya utekelezaji: Node.js **26.14.0**, npm **11.21.3**.
- SDK rasmi ya TypeScript: server/client/core **2.4.0**, Adapta ya Node
  **2.1.2**, Adapta ya Express **2.0.2**.
- Inspector: **2.17.0**, iliyojengwa kutoka kwenye chanzo rasmi cha toleo katika commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI iliyojengwa ya `--version` hurejesha `2.17.0`.

Sampuli hii inafuata matamko ya SDK yaliyothibitishwa na vyanzo hivi vya juu:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([factory ya kisasa ya serving][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([usajili wa primitive na changamoto za scope][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([uratibu wa OAuth na uhusishaji wa issuer][oauth]).

Haya ni marejeleo ya chanzo, si madai kwamba sampuli ya kozi imenakiliwa
kutoka kwenye sampuli ya upstream. Majaribio ya kozi ni msimbo asilia wa ujumuishaji.

## Matokeo ya amri asilia

Tekeleza kutoka `02-Security/samples/cimd-dcr-auth` kwa mazingira ya utekelezaji hapo juu:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Ukaguzi | Matokeo yaliyoonekana |
| --- | --- |
| Usakinishaji kwa lockfile safi | Umefaulu |
| Uundaji mkali wa TypeScript | Umefaulu |
| Majaribio asilia | 21 yamefaulu, yakiwemo majaribio 12 asilia |
| Ujumuishaji halisi wa CLI ya Inspector | 1 limefaulu: orodhesha tools, kisha ita tools zote mbili |
| npm audit ya awali | Toka 0; hakuna matokeo yaliyopatikana |
| Usasishaji wa mwisho wa audit | HAIJATHIBITISHWA: HTTP 429; muunganisho wa TLS wa moja kwa moja kwa registry umeshindwa |

`test:inspector` inahitaji `INSPECTOR_CLI` kutaja sehemu ya kuingilia ya CLI ya 2.17.0 iliyosakinishwa au
iliyojengwa kutoka kwenye chanzo. Huendesha faili hiyo kwa Node ileile
inayotumiwa na test runner. Haiinstall Inspector duniani kote wala
kutumia credentials za OAuth zilizohifadhiwa za mtu.

Artifact ya npm ya Inspector haikuthibitishwa: registry iliyosanidiwa
haikutoa artifact ya 2.17.0 wakati wa maandalizi ya audit. Utekelezaji uliofaulu
hapa ni ushahidi wa **ujenzi kutoka kwenye chanzo**, si uthibitisho
kwamba `npx` hutatua toleo hilo katika kila registry.

Usasishaji wa mwisho wa ushauri dhidi ya registry iliyosanidiwa ulirudisha HTTP
`429 Too Many Requests`. Ombi tofauti kwa `registry.npmjs.org` lilishindwa
kuanzisha muunganisho wake wa TLS; uthibitishaji wa TLS haukuzimwa. Audit iliyofaulu awali
ilirudisha matokeo sifuri, lakini hakuna kati ya masasisho hayo yaliyoshindwa ambayo ni audit safi.

## Majaribio yanachunguza nini

Seva ya rasilimali hutumia factory ileile ya programu na kithibitishaji cha JWT katika
majaribio na uanzishaji wa kawaida. Hakuna njia ya kuruka uthibitishaji katika mazingira ya uzalishaji.
Issuer iliyotengwa ipo tu chini ya `test/` na huzalisha funguo mpya za kusaini
kwa kila fixture.

- HTTP halisi `server/discover`, `tools/list`, na shughuli zote mbili `tools/call`
  ; metadata ya kisasa ya ombi na vichwa vilivyorudiwa.
- `resultType: "complete"`, ugunduzi wa faragha/vidokezo vya akiba ya orodha, visivyotumika
  toleo `-32022`, kukataa uanzishaji wa zamani, na `405` kwa
  shughuli za GET za mtindo wa session/DELETE.
- Uthibitishaji wa JWT, authorization isiyokuwepo na yenye muundo mbovu, kuisha kwa muda, issuer, audience, utambulisho wa client, scopes, tabia ya Host na Origin.
  pamoja na changamoto ya scope inayoweza kugunduliwa kabla ya
- `403 insufficient_scope` kuendeshwa;
  `greet` hubaki kupatikana kwa wapigaji waliohakikiwa. `registration-info` Ubadilishanaji wa authorization-code wa S256 wa SDK rasmi wenye resource indicators.
- Issuer ya majaribio huhusisha code na challenge yake, client, redirect URI,
  na resource, kisha hutoa JWT halisi inayokubaliwa na seva ya rasilimali.
  Ukaguzi wa issuer wa RFC 9207 kabla ya exchange, ulinganisho kamili wa issuer, na
- usajili unaotumia issuer kama ufunguo wakati wa kuchagua seva nyingine ya authorization.
  Ombi la DCR
- uoanifu wa response, kitambulisho cha CIMD/muundo wa document, na/uhifadhi wa hitilafu za huduma kama makosa badala ya mafanikio ya uthibitishaji
  au njia mbadala ya tokeni ya mtumiaji batili.
  Hakuna resources, prompts, subscriptions, handles za hali ya programu, au MRTR

zinazotangazwa na sampuli hii. Mahitaji yao ya usalama
yanaelezwa katika masomo, si kuwasilishwa kama ushahidi wa majaribio yaliyotekelezwa.
Nyaraka na mipaka ya ushahidi wa majaribio

## Masomo yote sita ya usalama ya Kiingereza na README ya sampuli hutaja toleo lengwa

na vyanzo vya sasa vya authorization
na usalama. Marekebisho ya viungo vya marejeleo yaliyotolewa/yamejumuishwa. Tafsiri na picha zilizotafsiriwa hazijabadilishwa;
mtiririko wa tafsiri lazima uzitengeneze upya kutoka kwenye vyanzo hivi vya Kiingereza.
Vyanzo vya tafsiri, kuhusiana na

Lint ya kawaida ya Markdown yenye scope maalum bado `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

inashindwa **kutokana na uumbizaji uliokuwepo:** Matokeo 659 dhidi ya 666 kwenye msingi wa usalama ambao haujabadilishwa, katika
hati saba asilia. Ulinganisho tofauti unaoondoa urefu wa mstari
una matokeo 272 dhidi ya 278. Uhamishaji huu haudai matokeo safi ya lint
wala haufichi kanuni za lint za hazina nzima.
Ukaguzi wa viungo vya Markdown wenye scope maalum ulitatua viungo vyote 37 vya faili za ndani na kukagua

anchors mpya za modeli ya ombi. Kati ya URL 77 za nje za kipekee, 75 zilijibu
kwa mafanikio. Ukurasa wa ISO 27001 ulirudisha HTTP 403, na makala ya Microsoft
Tech Community API Management iliyounganishwa ilirudisha HTTP 400; zote mbili
hazijathibitishwa
**kuwa zimevunjika wala kuhesabiwa kimyakimya kuwa zimefaulu.**, Viungo vya HTML ghafi, URL zilizo ndani ya code blocks, na anchors zisizohusiana hazikuwa
sehemu ya ukaguzi huu.
Majaribio ya OAuth yanaiga idhini na uelekezaji upya kwa issuer ya loopback.

Si jaribio halisi la kivinjari la mtoa huduma wa
utambulisho. CIMD inayopatikana kupitia HTTPS ya umma/kupangisha na kupata maudhui, idhini halisi ya mtumiaji, mipangilio ya dashibodi ya mtoa huduma,
sera ya refresh-token, utumaji wa wingu, na SSRF ya uzalishaji
ya egress/bado haijatekelezwa
haijathibitishwa **Tumia mtoa huduma wa authorization anayodumishwa**. na ufuate
mwongozo wa sasa wa authorization [na][auth] mwongozo wa usalama [kabla ya kusambaza.][security]
Audit ya utegemezi ni matokeo ya wakati fulani kutoka kwa meneja wa vifurushi, si

kibali cha usalama, utatuzi wa tahadhari za GitHub, au ukaguzi wa tabia ya kila
zana. Rekodi ghafi za tahadhari na data binafsi za audit hazijajumuishwa
katika ripoti hii ya umma.
.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->