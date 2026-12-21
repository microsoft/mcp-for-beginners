# Kusambaza seva za MCP

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Kati. **Makadirio ya muda:** dakika 60–120, bila kujumuisha usanidi
na utoaji wa rasilimali. **Sharti la awali:** [Majaribio](../08-testing/README.md) na hatua ya
usalama iliyoelezwa katika [njia ya kujifunza](../README.md#your-learning-path).

**Safari:** [Iliyotangulia: Majaribio](../08-testing/README.md) |
[Inayofuata: Utekelezaji wa vitendo](../../04-PracticalImplementation/README.md).

Funga seva ya sasa ya MCP kwenye kifurushi kabla ya kuchagua jukwaa la upangishaji. Sasisho la kifurushi
pekee halitoshi: wateja waliowekwa lazima watumie ugunduzi wa kisasa na
watume metadata ya ombi na vichwa vya uelekezaji vya HTTP katika kila simu.

## Malengo ya kujifunza

- Chagua kati ya mchakato mdogo wa ndani na huduma ya mtandao.
- Fungasha seva ya sasa iliyowekwa kwenye hazina ndani ya kontena.
- Tambua vidhibiti vya uidhinishaji na mtandao vinavyohitajika kabla ya kusambaza kwenye wingu.

## Michakato midogo ya ndani

Mwenyeji wa stdio huanzisha seva yenyewe. Jenga
[seva inayotanguliza TypeScript](../01-first-server/solution/typescript/README.md)
kwa kutumia Node.js 26.14.0 LTS:
Tekeleza amri hizi ukiwa kwenye `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Sanidi seva pangishi izindue `node` kwa kutumia njia kamili ya `build/index.js`.
Tumia seva pangishi inayotumia `2026-07-28`; wateja maalum lazima wabandike marekebisho hayo.
Usiandike taarifa za uchunguzi wa uanzishaji kwenye stdout.

## Kontena za HTTP za ndani

Tumia toleo lililowekwa kwenye hazina la [kikokotoo cha Java](../samples/java/calculator/README.md),
kinachotekeleza MCP ya kisasa badala ya seva ya hali ya hewa ya zamani isiyohusiana.
Dockerfile yake hujenga juu ya Java 25 kwa kutumia Maven 3.9.16.

Kutoka `03-GettingStarted/samples/java/calculator`, endesha:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Ubatilishaji wa anwani huwezesha huduma kupokea trafiki **ndani ya kontena**.
Porti ya mwenyeji hubaki ya loopback pekee. Usibadilishe mpangilio wa kufunga porti ya mwenyeji kuwa
`0.0.0.0` au kuiweka wazi kwenye intaneti: kikokotoo hiki cha ndani si huduma ya mbali yenye
uthibitishaji.

Unganisha Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

HTTP ya Streamable ya kisasa hutumia maombi ya POST yanayojitosheleza, si `/sse`,
`initialize`, vitambulisho vya kipindi, au mtiririko huru wa arifa wa GET. SDK
huweka `MCP-Protocol-Version`, `Mcp-Method`, na, kwa shughuli zilizopewa majina,
`Mcp-Name`, kwa kuzingatia mwili wa JSON-RPC.

## Uwekaji kwenye wingu

Huduma za kontena, Kubernetes, na majukwaa yanayofaa ya serverless zinaweza kupangisha
itifaki hiyo hiyo. Kabla ya kuweka mfano huu wa ndani wazi, tekeleza na uthibitishe:

1. HTTPS na uidhinishaji unaozingatia
   [mahitaji ya sasa ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Sera mahususi za Host na Origin zinazoaminika kwa endpoint iliyowekwa.
1. Uhifadhi wa siri, uthibitishaji wa hadhira ya tokeni, na uidhinishaji kwa kila operesheni.
1. Vikomo vya maombi, kughairi, muda wa kuisha, ukaguzi wa afya, na uandishi wa kumbukumbu wa stderr au telemetry.
1. Hifadhi ya pamoja inayodumu kwa vipini vya programu vilivyoainishwa wazi inapohitajika, ikiwa na
   ufungamanisho na mpigaji, muda wa kuisha, na uidhinishaji kwa kila operesheni.

Usitumie vipindi vya itifaki kama utambulisho au uidhinishaji. Sanidi
mteja wa kilichowekwa kazini `/mcp` endpoint na uthibitishe ugunduzi, kila kilichowekwa wazi kati ya
zana, kukataliwa kwa routing-header, na hitilafu ya toleo lisilotumika `-32022`.

**Mipaka ya uthibitishaji:** Majaribio ya ndani ya itifaki ya Java yanaendeshwa bila rasilimali za wingu.
Ujenzi wa picha za Docker, utoaji wa jukwaa, ufikiaji wa umma unaoingia, na uidhinishaji wa wingu la moja kwa moja
bado vinahitaji kukaguliwa katika mazingira yako.
Zoezi hili halihusishi uwekaji wa wingu au uundaji wa rasilimali zinazotozwa bili.

## Utatuzi wa matatizo

Ikiwa kontena la ndani haliwezi kuanza, angalia matokeo ya Docker na kama bandari
8080 tayari inatumika. Ikiwa Inspector haiwezi kuunganisha, angalia kwamba kontena
inaendesha na kwamba bandari ya mwenyeji imefungamanishwa na loopback.

## Angalia uelewa wako

1. Kwa nini mfano wa kontena hufunga bandari ya mashine mwenyeji kwa `127.0.0.1`?
2. Je, kikao cha itifaki ya MCP ni utaratibu wa uthibitishaji?

Ufungaji wa loopback huzuia ufikiaji kutoka kwa wapangishi wengine. Vipindi vya itifaki si
utaratibu wa uthibitishaji; badala yake, tekeleza udhibiti wa ruhusa kwa kila operesheni.

## Muhtasari

Endesha seva za ndani kwa kuzifichua kwa kiwango kidogo, na uthibitishe vidhibiti vya usafirishaji na uidhinishaji
kabla ya kupeleka seva kwa ufikiaji wa mbali.

## Rasilimali za ziada

- [Muhtasari wa Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Mahitaji ya usafirishaji ya MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Mbinu bora za usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Nini kinachofuata

Endelea hadi [utekelezaji wa vitendo](../../04-PracticalImplementation/README.md).
Kwa uchunguzi wa kina zaidi wa hiari, chunguza [mada za kina kuhusu seva](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->