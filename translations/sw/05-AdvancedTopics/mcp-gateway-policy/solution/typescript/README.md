# Sera ya Gateway katika TypeScript

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toleo hili la [Python fixture](../python/README.md) hutumia SDK ya moduli
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` na
`@modelcontextprotocol/server`). Lina majaribio pekee, bila script ya mwongozo wa hatua kwa hatua
Soma [muhtasari wa somo](../../README.md) kwanza.

## Mahitaji ya awali na usanidi

Tumia Node.js 26.14.0. Katika saraka hii:

```powershell
npm ci
```

`npm ci` husakinisha matoleo halisi yaliyoainishwa katika `package-lock.json`. Vifurushi vya SDK
vimefungwa kwenye toleo la 2.4.0. Maabara pia hutumia `jose` kusaini na kuthibitisha tokeni za maabara
na `zod` kwa skima za ingizo za zana.

## Thibitisha

```powershell
npm test
npm run build
```

Tarajia majaribio 27 yapite: muhtasari unaonyesha `tests 27`, `pass 27`na
`fail 0`. `npm run build`
hukagua aina za vyanzo na majaribio katika hali kali na kuandika `dist/`.

Majaribio hayahitaji mtandao. Ni gateway pekee inayosikiliza kwenye port ya loopback, ambayo
mfumo wa uendeshaji huchagua. Gateway huwasiliana na MCP server na provider stub
ndani ya mchakato, kwa hiyo port hii haina server au provider listener tofauti.

| Kikundi cha majaribio | Kigezo |
| --- | --- |
| "vichwa vya uelekezaji lazima vilingane na mwili" | `Mcp-Method`, `Mcp-Name`, na toleo la itifaki lilingane na mwili; `tools/list` bila `Mcp-Name` hupita. |
| "Mcp-Param-Region huakisi hoja ya region yenye ufafanuzi" | Mteja wa SDK huakisi `Region`; annotations batili na kutolingana kwa header/ya body hukataliwa. |
| "idhini hutokana na tokeni, kamwe si vichwa" | Kushindwa kwa issuer, audience na expiry (401) ni tofauti na kushindwa kwa scope (403); utambulisho hutokana na tokeni pekee. |
| "idhini ya hatua ya ziada" | Changamoto, idhini, muungano wa scopes, jaribio moja la kurudia, kukataa, majaribio ya kurudia yenye kikomo, na RFC 9207 `iss`. |
| "muktadha wa ufuatiliaji wa W3C hupitia hop ya MCP" | Kitambulisho kilekile cha trace, vitambulisho vipya vya span, vinavyohifadhiwa `tracestate`, na baggage nyeti inayotupwa. |
| "jibu lililotupwa hujaribiwa tena bila athari ya pili" | Kitambulisho kipya cha ombi chenye ufunguo uleule wa operesheni huunda booking moja. |

Somo hili [Thibitisha tabia](../../README.md#verify-the-behavior) jedwali
huunganisha kila jina la jaribio na kigezo chake.

## Faili

| Faili | Kilichomo |
| --- | --- |
| `src/gateway.ts` | Gateway ya sera, `startStack()`, na hitilafu ya jibu lililotupwa. |
| `src/mcpParams.ts` | `x-mcp-header` uchanganuzi, `Mcp-Param-*` usimbaji, na uthibitishaji wa/mwili wa header. |
| `src/server.ts` | `McpServer` yenye `get_forecast` na `book_slot`, kipengele cha idempotency `BookingStore`, na `ProviderStub`. |
| `src/client.ts` | `HostClient`: uakisi wa header, hatua ya ziada yenye kikomo, muktadha wa trace, na majaribio salama ya kurudia. |
| `src/tokens.ts` | Mtoaji wa tokeni wa maabara: tokeni za HS256, ngazi ya scope, idhini, na ubadilishanaji wa code na `iss`. |
| `src/tracing.ts` | W3C `traceparent` uchanganuzi, uchujaji wa baggage, na kumbukumbu ya span iliyo kwenye kumbukumbu. |
| `test/gateway.test.ts` | 27 `node:test` majaribio huendeshwa kupitia `tsx`. |

## Tofauti na Python fixture

- TypeScript SDK 2.4.0 huandika onyo kuhusu `x-mcp-header`
  annotation na bado husajili zana. Python hutupa `InvalidSignature`.
  Kwa hiyo `src/mcpParams.ts` hukagua annotations yenyewe, na gateway hutumia
  uchanganuzi huo.
- SDK huweka ukaguzi wake wa routing-header ndani, kwa hiyo `src/gateway.ts` hukagua
  `Mcp-Method`, `Mcp-Name`, na toleo la itifaki lenyewe.
- Majaribio ya Python pekee hushughulikia `resources/read` ukaguzi wa URI, kukataliwa kwa `Origin`
  na GET, na onyesho la booking mara mbili kwa ufunguo mpya. The
  Gateway ya TypeScript pia hukataa `Origin` headers na maombi yasiyo ya POST, lakini
  hakuna jaribio la TypeScript linalojaribu njia hizo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->