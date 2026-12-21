# Mfano: Mwenyeji Msingi

Somo hili linalenga [Ufafanuzi wa MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hosti ya marejeleo ya ndani inayounganisha kwenye seva za sasa za MCP na kuonyesha
kiolesura cha zana kupitia sandbox ya iframe yenye origin tofauti. Huu si mpaka wa usalama wa uzalishaji
kwa programu zisizoaminika kiholela.

Mwenyeji huyu wa msingi pia unaweza kutumika kupima Programu za MCP wakati wa maendeleo ya ndani.

## Utajifunza nini

Unganisha seva pangishi kwenye seva ya programu ya ndani na uchunguze jinsi inavyoonyesha kiolesura cha zana.

## Mahitaji ya awali

Tumia Node.js 26.14.0 LTS na kivinjari. Anza na nakala kamili ya hazina na
ukague [somo la MCP Apps](../../../README.md).

## Faili Muhimu

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Seva mwenyeji ya React
  kwa ajili ya kuchagua zana, kuweka vigezo na kudhibiti iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Ya nje
  proksi ya iframe yenye uthibitishaji na uelekezaji wa ujumbe wa pande mbili.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Muunganisho wa seva,
  kuitisha zana na kusanidi AppBridge.

## Kuanzia

Tekeleza `npm test` kwa ukaguzi wa urejeshaji wa mandhari kwa kutumia Vitest 4, na
`npm run build` ili kukagua aina na kuunganisha kurasa zote mbili za mwenyeji.
Kwanza jenga na uwashe [seva ya programu](../../../code/typescript/README.md).
Kisha, kutoka kwenye saraka hii, washa mwenyeji:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Kwa chaguomsingi, seva pangishi huunganishwa na `http://127.0.0.1:3001/mcp` kwa kutumia iliyowekwa mapema
`2026-07-28` ugunduzi, bila SSE au njia mbadala ya urithi. Bandari zote za seva pangishi
8080 na 8081 lazima ziwe huru. Seva husikiliza tu kwenye `127.0.0.1` na hukataa
Hosts na Origins zisizoorodheshwa. Sanidi vituo tofauti vya MCP kwa kutumia JSON
safu katika `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Katika kivinjari, chagua seva na `get-time` zana, kisha uchague **Piga
Zana**. Kagua muhuri wa muda uliorejeshwa na kiolesura kilichowasilishwa; muhuri wa muda
hutofautiana.

## Mimaribo

Mfano huu unatumia muundo wa sandbox wa iframe mbili ili kutenga kiolesura cha mtumiaji:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Kwa nini iframes mbili?**

- iframe ya nje hutumika kwenye origin tofauti (port 8081), na kuzuia ufikiaji wa moja kwa moja wa
  mwenyeji.
- iframe ya ndani hupokea HTML kupitia `srcdoc` na imewekewa vikwazo na sifa za
  sandbox.
- Ujumbe hupitia iframe ya nje, ambayo huuthibitisha na kuusambaza.

Utenganishaji wa origin na vizuizi vya sandbox hupunguza ufikiaji wa DOM ya mwenyeji.
Kagua uthibitishaji wa ujumbe, CSP, vikoa vya rasilimali vinavyoruhusiwa, uidhinishaji,
na usanidi wa deployment kabla ya kuamini maudhui ya programu ya nje.

## Utatuzi wa Matatizo

Ikiwa seva pangishi haiwezi kuunganisha, hakikisha seva ya programu inaendesha kwenye
`http://127.0.0.1:3001/mcp` na kwamba milango 8080 na 8081 iko huru.
Ikiwa kiolesura hakionekani, kagua matokeo ya zana na ujenge upya UI ya
seva ya programu.

## Angalia uelewa wako

Je, vikwazo vya iframe vinachukua nafasi ya kukagua vidhibiti vya usalama vya programu? Hapana.
Pitia pia uthibitishaji wa ujumbe, ruhusa na mipangilio ya upelekaji.

## Muhtasari

Mwenyeji huunganisha kwenye seva ya MCP na kuonyesha rasilimali ya programu iliyounganishwa nayo.

## Nini kinafuata?

Rudi kwenye [somo la MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->