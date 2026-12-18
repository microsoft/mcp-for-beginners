# Komunidad at mga kontribusyon

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Panggitna. **Tinatayang oras:** 20–40 minuto, hindi kasama ang paghahanda.
Ang opsyonal na [praktikal na ehersisyo sa CSV](samples/python/README.md) ay tumatagal ng tinatayang
45–90 minuto, hindi kasama ang paghahanda.

**Bago ka magsimula:** Kumpletuhin ang [Mga advanced na paksa sa Module 05](../05-AdvancedTopics/README.md),
o repasuhin ang mga aralin nito kung kinakailangan. Dapat alam mo kung paano tumatawag ang isang MCP client sa isang
tool ng server at sanay ka nang magbasa ng mga function sa Python at JSON. Para sa
opsyonal na ehersisyo, kailangan mo rin ng terminal at Python; ang halimbawang README
ay nagbibigay ng mga tagubilin sa pag-setup.

[![Paano mag-ambag sa MCP: mga tool, dokumentasyon, code, at iba pa](../../../translated_images/tl/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Piliin ang larawan upang panoorin ang aralin. Gamitin ang source na may bersyon sa ibaba kapag
nagpapakita ang video ng mas lumang syntax ng SDK o mga pamamaraan sa pag-aambag.

## Pangkalahatang-Ideya

Mag-ambag sa Model Context Protocol (MCP) sa pamamagitan ng dokumentasyon, mga ulat ng isyu
mga pag-aayos sa kit sa pagbuo ng software (SDK) at mga server na pinananatili nang hiwalay
mga server. Iniuugnay ng araling ito ang gabay ng komunidad sa isang tool na maaaring patakbuhin para sa
mga halagang pinaghihiwalay ng kuwit (CSV), isang format ng teksto para sa tabular na data.

Ang SDK ay isang library na tumutulong sa iyong ipatupad ang protocol. Ginagamit ng sample ang
Python SDK `mcp==2.3.0` at CPython `3.13.17`. Magkaibang identifier ang bersyon ng package nito at ang
rebisyon ng protocol.

## Mga layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Hanapin ang naaangkop na komunidad ng MCP at channel para sa mga kontribusyon.
- Ihiwalay ang mga pagbabago sa espesipikasyon sa mga kontribusyon sa SDK at server.
- Patakbuhin at tuklasin ang isang custom na MCP tool.
- Maghanda ng nakatuong kontribusyon na may ebidensyang maaaring ulitin.
- Ipaliwanag kung paano magbahagi ng server nang hindi nag-iimbento ng package API sa antas ng protocol.

## Ang ekosistema ng komunidad ng MCP

Mga tagapangasiwa ng protocol, tagapangasiwa ng SDK, mga may-akda ng server, mga provider ng integrasyon,
at mga user ay nag-aambag sa magkakaibang repository. Magsimula sa gabay sa kontribusyon ng proyekto
sa halip na ipagpalagay na iisa ang prosesong nalalapat sa lahat ng lugar.
Ang **isyu** ay naglalarawan ng problema o mungkahi; ang isang **kahilingan sa pagsasama (PR)** ay nagmumungkahi ng
isang partikular na pagbabago na susuriin ng iba. Naglalantad ang server ng mga operasyong tinatawag na
**mga tool**, at humihiling ang isang client ng mga operasyong iyon para sa host nito.

### Mga opisyal na channel at mapagkukunan

- [Organisasyon ng MCP sa GitHub](https://github.com/modelcontextprotocol)
- [Dokumentasyon ng MCP](https://modelcontextprotocol.io/)
- [Espesipikasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Mga channel ng komunikasyon ng MCP](https://modelcontextprotocol.io/community/communication)
- [Mga pangkat sa trabaho at interes](https://modelcontextprotocol.io/community/working-interest-groups)
- [Mga reference server](https://github.com/modelcontextprotocol/servers)
- [Pangkalahatang-ideya ng opisyal na SDK](https://modelcontextprotocol.io/docs/sdk)
- [Registry ng MCP](https://modelcontextprotocol.io/registry/about)

### Mga mapagkukunan sa komunidad

Mga direktoryong pinananatili ng komunidad gaya ng
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) at
[PulseMCP](https://www.pulsemcp.com/) ay tumutulong sa iyong tumuklas ng mga proyekto. Hindi sila
katibayan na ligtas, pinananatili, o tugma ang isang server sa iyong host.
Suriin ang source nito, kasaysayan ng mga release, mga hinihinging pahintulot, at ebidensiya ng pagsubok.
Gamitin ang opisyal na pahina ng komunikasyon upang mahanap ang mga kasalukuyang channel ng talakayan
sa halip na umasa sa imbitasyon o tag na hindi pa nabeberipika.

## Pag-aambag sa MCP

### Piliin ang tamang kontribusyon

Ang **schema** ay naglalarawan ng istruktura ng datos. Ang **pagsubok sa regression** ay nakakahuli ng isang
problemang naobserbahan na dati kung muli itong bumalik.

| Kontribusyon | Mga ebidensyang isasama |
| --- | --- |
| Espesipikasyon o schema | Problema, rebisyon, talakayan ng grupo, prototype |
| Pag-aayos ng bug sa SDK | Eksaktong release, mga hakbang para muling gawin, pumapalya na regression test |
| Dokumentasyon | Pagwawastong may batayan sa source, mga link, mga halimbawang maaaring patakbuhin |
| Bagong tool o server | Mga bersyon, schema, limitasyon, mga test, pag-install |
| Suporta sa komunidad | Mga detalye para muling gawin nang walang pribadong data |

Gamitin ang gabay sa pag-aambag sa espesipikasyon para sa mga pagbabago sa protocol, ang apektadong
tracker ng mga isyu ng SDK para sa mga bug sa SDK, at ang gabay ng repositoryo ng dokumentasyon
para sa mga pag-aayos sa dokumentasyon. Maaaring nasa sarili nilang mga repositoryo ang mga bagong server.

Dokumentasyon, pag-uuri ng mga isyu, pagsubok, paggabay, at pagpapahusay sa aksesibilidad
ay mahahalagang ambag din. Sundin ang alituntunin sa asal ng bawat repository,
lisensya, mga kinakailangan sa pag-aambag, at patakaran sa pagsisiwalat ng tulong ng AI.

### Proseso ng pag-aambag sa espesipikasyon

Ang [opisyal na gabay sa kontribusyon](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
ay nangangailangan ng kongkretong ebidensiya ng pagpapatupad at nagdidirekta ng mga panukala sa pamamagitan ng
[Panukala para sa Pagpapahusay ng Espesipikasyon (SEP) proseso](https://modelcontextprotocol.io/community/sep-guidelines).
Talakayin ang isang panukala sa nauugnay na working group bago ito buuin, at
kumuha ng suporta ng sponsor bago markahang handa para sa pagsusuri ang isang SEP pull request.

Sa petsang sinuri, tanging mga miyembro ng `modelcontextprotocol` GitHub
organisasyon ang maaaring magbukas ng mga pull request sa repositoryo ng espesipikasyon.
Dapat gamitin ng mga hindi miyembro ang mga template ng isyu nito o ang mga working group upang mapag-usapan ang isang pagbabago
Hindi pangkalahatang tuntunin ang paghihigpit na ito para sa mga SDK o mga independiyenteng
repositoryo ng server; basahin ang kani-kanilang gabay.

### I-set up ang target na repository

Para sa paggawa ng espesipikasyon, sundin ang kasalukuyang
[mga tagubilin sa pag-setup](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Gamitin ang `.nvmrc` (bersyon ng Node) at lockfile (mga bersyon ng dependency), hindi ang
mga kinakailangan sa runtime ng isang hindi kaugnay na SDK. Sinuri ang mga pangalan ng script sa ibaba batay sa
[`package.json` sa `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Gawain | Script mula sa upstream |
| --- | --- |
| I-validate ang source ng TypeScript schema | `npm run check:schema:ts` |
| Muling buuin ang mga artifact ng schema | `npm run generate:schema` |
| Suriin ang dokumentasyon | `npm run check:docs` |
| I-format ang source at dokumentasyon | `npm run format` |
| I-preview ang dokumentasyon | `npm run serve:docs` |

Hindi pinapatakbo ng lokal na pagsasanay sa CSV ang mga upstream na command na ito. Nangangailangan ang ilan ng
POSIX-compatible na shell, gaya ng Bash; sumangguni sa upstream na gabay para sa iyong
kapaligiran. Huwag manu-manong baguhin ang mga nabuong artifact ng schema.

## Pagsasanay sa pag-aambag: isang lokal na CSV server

Ang MCP tool ay isang operasyong inilalantad ng server, hindi isang subclass mula sa
“standard library” na tinukoy ng protocol. Ginagamit ng halimbawang ito na isinulat para sa kurikulum ang
ng opisyal na Python SDK `MCPServer` at `@mcp.tool()` mga API.

Buksan ang [halimbawang maaaring patakbuhin at mga tagubilin sa pag-setup](samples/python/README.md).
Opsyonal ang pagsasanay: maaari mong basahin ang gabay sa pag-aambag at magpatuloy
sa Module 07 nang walang ini-install. Nakikipag-ugnayan ito gamit ang karaniwang
input at output (stdio), isang lokal na channel sa pagitan ng mga proseso.
Narito ang kumpletong source code:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): magbuod ng CSV, mag-filter ng mga row batay sa isang
  literal na substring, o mag-convert ng mga row sa mga record na compatible sa JSON.
- [Kliyente](../../../06-CommunityContributions/samples/python/client.py): ilunsad ang server sa pamamagitan ng stdio, magpadala ng
  mga kahilingan para sa pagtuklas, ilista ang tool nito, at subukan ang bawat operasyon.
- [Mga Pagsubok](../../../06-CommunityContributions/samples/python/test_csv_server.py): tiyakin ang gawi ng CSV, mga input na may limitasyon,
  mga nakikitang pagkabigo, at aktuwal na mga kahilingan sa protocol.

Tumatanggap lamang ang ehersisyo ng tekstong CSV. Hindi ito kumukuha ng mga URL, nagbabasa ng mga lokal na file,
naglo-load ng mga modelo, o nangangailangan ng pandas. Limitado ang input sa 16,384 byte ng UTF-8
(pag-encode ng character), 100 hilera ng data, at 32 kolum. Tinatanggihan nito ang
mga duplicate o blangkong header at hindi magkakatugmang lapad ng mga hilera. Nananatiling
mga string ang mga value ng CSV: hindi awtomatikong tinutukoy ng conversion ang
mga numerikong uri, nagpapatakbo ng mga formula, o nagbabago ng mga file.

### Mag-ambag ng pag-aayos ng bug

Ipagpalagay na maling itinuturing ng isang CSV filter ang halaga ng paghahanap ng user bilang isang regular na
ekspresyon. Ang literal `.` ay tutugma sa halos bawat hilera sa halip na isang
tuldok. Ang
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) ay nagpapakita ng nilalayong
gawi sa pamamagitan ng aktuwal na pagtawag sa tool. Isa itong pagsasanay sa kurikulum, hindi pahayag
na taglay ng isang opisyal na SDK ang bug na iyon.

Para sa kontribusyon sa isang umiiral na proyekto:

1. Muling likhain ang iniulat na asal gamit ang eksaktong release.
2. Magdagdag ng nakatuong regression test na bumabagsak bago ang pag-aayos.
3. Gawin ang pinakamaliit na pagwawasto at patakbuhin ang mga itinakdang pagsusuri ng proyekto.
4. Ilarawan sa iyong PR ang sanhi, inaasahang asal, at mga naobserbahang resulta.

### Palawakin ang tool

Pumili ng isang pagpapahusay, gaya ng pagpili ng subset ng mga column. Tukuyin ang
input/output contract, panatilihin ang mga umiiral na limitasyon, tanggihan ang mga hindi kilalang column,
at magdagdag ng aktuwal na client test bago baguhin ang implementasyon. Huwag magbalik ng
mensahe ng tagumpay para sa operasyong hindi pa naipapatupad.

Ipinapatupad na ng server ang pagbubuod, pag-filter, at conversion. Ang isang transform
na operasyon ay sadyang hindi inaanunsyo; ang pagdaragdag nito ay isang gawaing extension,
hindi isang hindi pa tapos na landas na nakatago sa likod ng matagumpay na tugon.

### Unawain ang kasalukuyang gawi ng protocol

MCP `2026-07-28` nagdadala ng bersyon, pagkakakilanlan, at mga kakayahan sa bawat kahilingan;
hindi ito gumagamit ng handshake sa pagsisimula o ng MCP session ID. Tingnan ang
[pagbabersyon at pagiging tugma](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Humihiling ang sample client ng `server/discover` upang itanong sa server kung aling mga bersyon ng protocol
at kakayahan ang sinusuportahan nito. Sinusuri nito ang tugon at pinipili ang
target na rebisyon. Kung hindi, maaaring gumamit ang naka-pin na Python client ng lokal na nilikhang
resulta ng discovery, kaya sinusuri ng tahasang kahilingan ang aktuwal na server. Pagkatapos ay
inililista nito ang tool at nagsasagawa ng mga aktuwal na tawag sa stdio.

Binubuo at bine-validate ng SDK ang schema ng input ng tool (isang paglalarawan ng
mga tinatanggap na argumento) mula sa function signature nito na may anotasyon. Ang application
validation ay patuloy na nagpapatupad ng mga limitasyon sa UTF-8 byte at bilang ng row.
Ang invalid na CSV ay nagbabalik ng resulta ng tool na may error, hindi ng gawa-gawang data o ng matagumpay na
walang-lamang tugon. Sinusuri rin ng mga test kung tinatanggihan ang hindi suportadong rebisyon ng protocol.

## Paglikha at pagbabahagi ng mga MCP server

### Gumamit ng opisyal na SDK

Ang [pangkalahatang-ideya ng SDK](https://modelcontextprotocol.io/docs/sdk) ay nagli-link sa mga
implementasyon ng wika at sa mga antas ng suporta ng mga ito. Para sa ibang wika, magsimula sa
kasalukuyang mga halimbawa nito at mga manifest ng package sa halip na isalin ang mga pangalan ng klase ng Python
tungo sa mga API na hinulaan

Ang halimbawang maaaring patakbuhin ng module na ito ay Python. Para sa ibang wika, sundin ang
gabay sa kontribusyon ng SDK nito at tiyakin ang napiling release bago mag-publish.

### Ibahagi ang code at mga tagubilin sa pag-install

Magbahagi ng repositoryo ng server na may lisensya, mga naka-pin na dependency, at mapapatakbong
source code, mga test, at README. Idokumento ang transport nito at mga suportadong protocol
mga rebisyon, input/mga schema ng output, mga kaso ng error, mga pahintulot, at mga limitasyon sa resource.
Ihiwalay ang lokal na prosesong stdio sa remote na serbisyo.

Kung namamahagi ng Python package, sundin ang
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Gamitin ang kasalukuyang `pyproject.toml` workflow nito at subukan ang pag-install ng nabuong
artifact sa isang malinis na kapaligiran. Huwag ipagpalagay na ang pag-import ng kathang-isip na
`mcp_tools` o `mcp_server` package ay nagpapatupad sa MCP SDK. Ang opisyal na SDK
dependency na ginagamit dito ay `mcp`.

Hindi nagpa-publish ng package, nagsusumite ng registry listing, o nagde-deploy
ng remote service ang pagsasanay na ito. Nangangailangan ang pagpa-publish ng sarili mong pagkakakilanlan ng package at mga kredensyal,
pati na ng pagsusuri sa release. Huwag kailanman maglagay ng mga kredensyal sa source o mga log.

### Gamitin ang umiiral na MCP Registry

Ang [opisyal na MCP Registry](https://modelcontextprotocol.io/registry/about)
ay nagbibigay na ng pagtuklas sa metadata ng server. Tumutukoy ito sa mga package o remote
server; hindi ito host ng package o registry ng mga indibidwal na tawag sa tool.
Kasalukuyan itong nakadokumento bilang preview, kaya tingnan ang kasalukuyang schema at
[gabay sa pag-publish](https://modelcontextprotocol.io/registry/quickstart)
bago magsumite ng metadata.

Para sa isang proyektong pangkomunidad, isaalang-alang ang pagpapahusay ng dokumentasyon o pagbuo ng isang
direktoryong pangbasa lamang gamit ang dokumentadong API nito. Huwag ipagkamali ang isang nasa memorya lamang na
CRUD demo bilang isang registry na pangproduksiyon. Kailangan sa paglalathala at pagbura ang beripikasyon ng pagkakakilanlan
pagpapahintulot, matibay na imbakan, mga pananggalang laban sa pang-aabuso, at isang
may-ari ng operasyon. Hindi kapalit ng pagsusuri ng server ang isang listahan ng registry.

### Lab: ang pagtuklas ay hindi katulad ng pagtitiwala

[Ang pagtuklas ay hindi katulad ng pagtitiwala](discover-vs-trust/README.md) (45–60 minuto,
kasama ang isang opsyonal na elektibong gawain na 15 minuto) inihahambing ang isang listahan sa Registry, isang Server
Card, `server/discover`, at `tools/list`. Bineberipika mo ang isang lokal na `server.json`
ayon sa isang naka-pin na schema at metadata ng package nito, pini-pin ang mga depinisyon ng tool upang ang isang
nagbagong paglalarawan ay mangailangan ng panibagong pag-apruba, at panatilihing hiwalay ang pagtuklas sa
pahintulot. Ang [paghahambing ng mga extension](discover-vs-trust/extensions-comparison.md)
nilalagyan ng label ang Skills, Server Cards, at Events ayon sa yugto ng lifecycle na inilathala para sa mga ito.
Walang anumang inilalathala sa isang totoong registry.

## Pinakamahuhusay na kasanayan sa pakikipagtulungan at pagbabahagi

Panatilihing nakatuon ang mga pull request at tumugon nang nakabubuti sa mga pagsusuri. Isang kapaki-pakinabang na
pagsusuri ay tumitingin sa:

- **Kalinawan:** maaari bang i-install at maunawaan ng ibang contributor ang halimbawang ito?
- **Kawastuhan:** sinasaklaw ba ng mga pagsubok ang aktuwal na gawi ng protocol at mga sitwasyon ng pagkabigo?
- **Pagkakatugma:** malinaw ba ang SDK, runtime, at rebisyon ng protocol?
- **Mga pahintulot:** malinaw ba ang pag-access sa data, mga panlabas na tawag, at mga side effect?
- **Pagkakumpleto:** dokumentado ba ang mga dependency, limitasyon, at command?

Iulat nang pribado ang mga alalahanin sa seguridad sa pamamagitan ng seguridad ng target na proyekto
patakaran. Huwag ilagay ang mga hindi pa ibinubunyag na detalye, token, pribadong data ng CSV, o sensitibong
mga log ng muling paggawa sa isang pampublikong isyu o PR.

## Mahahalagang punto

- Piliin ang tamang repositoryo at sundin ang kasalukuyang proseso nito sa pag-aambag.
- Gumamit ng mga opisyal na API ng SDK at tukuyin nang tapat ang mga halimbawa sa kurikulum.
- Subukan ang matagumpay na operasyon at mga pagkabigo sa pamamagitan ng aktuwal na transport.
- Magbahagi ng ebidensiyang maaaring ulitin, hindi ng mga pahayag na gumagana ang mga halimbawang hindi naisagawa.
- Ihiwalay ang pamamahagi ng package, pagtuklas ng server, at pagtawag sa tool.

## Suriin ang iyong pagkaunawa

1. Nagbabalik ang isang server ng mga maling row para sa isang literal na filter. Saan mo iuulat
   ang problema, at anong ebidensiya ang makatutulong sa isang tagapangasiwa na muling magawa ito?
2. Bakit hindi patunay na ligtas patakbuhin ang isang server ang pagkakalista nito sa isang registry?
3. Bakit tahasang hinihiling ng halimbawa ang `server/discover`?

<details>
<summary>Mga iminungkahing sagot</summary>

1. Gamitin ang issue tracker ng server na iyon at isama ang bersyon nito, isang maliit at hindi sensitibong
   input, ang inaasahang resulta, ang aktuwal na resulta, at mga hakbang sa muling paggawa.
2. Inilalarawan ng isang listing ang isang server; hindi nito independiyenteng bineberipika ang code nito,
   mga pahintulot, pagpapanatili, o pagiging tugma nito.
3. Sinusuri ng kahilingan ang mga bersyon at kakayahang inihahayag ng aktuwal na server,
   sa halip na umasa sa resulta ng pagtuklas na lokal na ginawa ng client.

</details>

Para sa pagsasanay, patakbuhin ang [opsyonal na pagsasanay sa CSV](samples/python/README.md), pagkatapos ay
subukan ang pagpapahusay sa [Palawakin ang tool](#extend-the-tool). Kung magbabahagi ka ng
pagbabago, sundin ang patakaran sa kontribusyon ng target na proyekto.

## Mga karagdagang mapagkukunan

- [Python SDK `v2.3.0` source](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Gabay sa pag-aambag sa Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Mga proyekto ng komunidad ng MCP](https://github.com/topics/model-context-protocol)

## Ano ang susunod?

Nakaraan: [Mas masusing mga paksa](../05-AdvancedTopics/README.md) |
Opsyonal na pagsasanay: [Lokal na halimbawa ng CSV](samples/python/README.md) |
Susunod: [Mga aral mula sa maagang paggamit](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->