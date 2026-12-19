# Pag-aaral ng Kaso: Pag-publish sa mga Social Network mula sa isang Ahente na may Remote MCP Server

> **Paalala:** Maraming mga serbisyo at open-source na proyekto ang maaaring mag-publish sa mga social network, at maaaring direktang i-integrate ng isang koponan ang API ng bawat network. Ang senaryong nasa ibaba ay isang halimbawa kung paano maaaring idisenyo at gamitin ang isang **write-capable remote MCP server**. Ang Publora ay isang komersyal na serbisyo na may libreng tier; ang mga pattern na inilarawan dito ay naaangkop sa anumang MCP server na gumagawa ng mga hindi mababaling aksyon para sa isang user.

## Pangkalahatang-ideya

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Panggitna. **Oras:** 20–40 minuto, hindi kasama ang pag-setup ng account.
Kumpletuhin ang [kaso sa dokumentasyon](./docs-mcp/README.md) at suriin ang
[seguridad](../02-Security/README.md). Isa itong pagsasanay na nakabatay sa papel; hindi ito
nangangailangan ng Publora account o access sa isang social network.

Isang *tool na may kakayahang magsulat* ay nagbabago ng data o nagsasagawa ng panlabas na aksyon. Ang isang draft ay
ay hindi katulad ng isang ipinapatupad na gate ng pag-apruba. *Idempotency* ay nangangahulugang ang pag-uulit sa
parehong kahilingan ay magkakaroon lamang ng nilalayong epekto nang isang beses, ayon sa isang dokumentadong kontrata.
Ang OAuth ay isang paraan upang bigyan ng user ang isang application ng limitadong access nang hindi
ibinabahagi ang password. Tinutulungan ng PKCE (Proof Key for Code Exchange) na maprotektahan ang isang OAuth
authorization code laban sa pagharang.

## Mga layunin sa pagkatuto

- Ihiwalay ang draft sa hangganan ng pag-apruba na ipinapatupad ng server.
- Tukuyin ang ligtas na pagkilos kapag hindi tiyak ang kinalabasan ng kahilingang maglathala.

Ang mga sumusunod na kakayahan ng produkto ay iniuugnay sa vendor na may
[README sa rebisyong baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Magkaiba ang snapshot ng source at ang naka-host na serbisyo. Hindi pa nasusuri rito ang protocol ng naka-host na serbisyo, paglalathala,
mga retry, at gawi sa pagsubok; hindi rin
nakumpirma rito na alinman sa dalawang bersyon ay isang implementasyon ng MCP 2026-07-28.

Maaaring gumawa ang isang ahente ng draft ng post para sa ilang network, na bawat isa ay may sariling API at
mga patakaran sa media. Maaaring isagawa ng isang tool sa paglalathala ang susunod na hakbang, ngunit ang isang maling API call
ay maaaring maglantad sa publiko ng nilalaman. Nakatuon ang kasong ito sa mga pananggalang para sa operasyong iyon.

## Senaryo

Ang isang maliit na koponan ng developer-relations ay gumagawa ng mga draft ng post sa loob ng ahente (Claude, VS Code, Cursor — hindi mahalaga ang client). Nais nila na ang ahente ay:

- makita kung aling mga social account ang nakakonekta ng koponan,
- gumawa ng draft ng post at panatilihin ito bilang draft para aprubahan ng tao,
- maglakip ng imahe,
- mag-iskedyul nito sa ilang mga network sa napiling oras,
- at mag-ulat sa kalaunan kung paano ito nagganap.

Mahalaga, nais nilang *hindi* makapag-publish nang aksidente ang ahente habang sila ay nagsusubok pa lamang.

## Mga Ginamit na Tool

- [Publora MCP Server](https://github.com/publora/mcp-server) — ang vendor
  nagdodokumento ng naka-host na Streamable HTTP service na may mga tool para sa pag-publish, pag-iskedyul,
  media, at mga account. Nakasaad sa kasalukuyang README nito na available ang analytics ng LinkedIn
  sa pamamagitan ng REST API nito, **hindi** MCP na naka-host. Hindi patunay ng pagsunod sa protocol o kaligtasan ng awtorisasyon ang mga listahan sa registry at
  mga pangalan ng tool.

## Konseptuwal na daloy ng trabaho

Ang pagkakasunod-sunod sa ibaba ay naglalarawan ng nilalayong daloy ng trabaho, hindi ng isang naka-host na
pagpapatakbo. Suriin ang kasalukuyang mga schema at pahintulot ng tool bago umasa sa
anumang operasyon. Para sa araling ito, huwag magkonekta ng account o maglathala ng post.

1. **Ikonekta ang server.** Inilalarawan ng vendor ang pag-sign in sa browser para sa mga sinusuportahang
   OAuth client at API key para sa iba pang environment. Hindi
   likas na nangangahulugan ang headless execution na hindi sinusuportahan ang OAuth. Tiyakin ang aktuwal na kakayahan ng client at
   ng server; huwag isama ang mga kredensyal sa naka-commit na configuration.
2. **Ilista ang mga koneksyon.** Tumatawag ang agent sa `list_connections` at natatanggap ang mga nakakonektang account kasama ang mga identifier ng mga ito.
3. **Gumawa ng draft.** Tumatawag ang agent sa `create_post` *nang walang* nakatakdang oras. Naka-save ang post bilang draft — walang ipa-publish.
4. **Mag-attach ng media.** Ipinapasa ang mga pampublikong URL ng larawan sa parehong tawag; dina-download at bine-validate ng server ang mga ito.
5. **Mag-iskedyul.** Pagkatapos aprubahan ng isang tao, `update_post` itatakda ang status sa naka-iskedyul gamit ang oras na ISO 8601.
6. **Sukatin.** Tuklasin ang mga available na tool para sa estadistika ng iyong network.
   Idinodokumento ng vendor ang `post_stats` para sa mga sinusuportahang account sa Mastodon at Bluesky;
   gamitin ang dokumentasyon ng REST API nito para sa analytics ng LinkedIn sa halip na ipagpalagay
   na umiiral pa ang mas lumang `linkedin_post_stats` tool ng MCP sa naka-host na serbisyo.

## Halimbawa ng Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Teknikal na Pagpapatupad

Ang mga aral sa ibaba ay mga kinakailangan sa disenyo na dapat suriin sa isang integrasyong may kakayahang
magsulat, hindi mga pahayag na napatunayan na ang pag-uugali ng vendor na hindi pa naisagawa.

### Bukas na pagtuklas, na-authenticate na pagpapatupad

Maaaring gawing pampubliko ng isang implementasyon ang mga schema ng tool habang nangangailangan ng pahintulot
para sa pagpapatupad, o maaari nitong protektahan ang pareho. Huwag ipagpalagay na pinapayagan ng Publora ang
hindi nagpapakilalang pag-access `tools/list`: sinusuri ng inilathalang snapshot ng source ang isang API key bago nito pangasiwaan ang
mga kahilingan sa MCP
([pinagmulan](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Para sa implementasyong sumusunod sa kasalukuyang protocol, gumamit ng metadata kada request at
`server/discover`, hindi isang `initialize` handshake. Para sa mga operasyong protektado ng OAuth,
sundin ang kasalukuyang espesipikasyon para sa `401` challenge, metadata ng protected resource,
at mga kinakailangan sa pagtuklas ng authorization server. Ang open discovery ay isang pagpili sa deployment
hindi pahintulot na tumawag ng tool.

### Rehistrasyon: dynamic client registration, at ano ang pumapalit dito

Inilalarawan ng vendor ang pag-sign in sa browser gamit ang OAuth, ngunit hindi pa nabe-verify rito ang naka-host na metadata, PKCE,
gawi ng refresh token, at mga mekanismo ng pagpaparehistro.
Suriin ang aktuwal na metadata ng protektadong resource at ang kaugnay na authorization
server bago pumili ng daloy ng pagpaparehistro.

Dinamikong pagpaparehistro ng kliyente (DCR) nagbibigay-daan sa isang kliyente na magparehistro sa isang awtorisasyon
server. Sa MCP 2026-07-28, ituring ito bilang hindi na inirerekomendang gawi para sa compatibility.
Ang inirerekomendang alternatibo ay isang Dokumento ng Metadata ng Client ID (CIMD): ang kliyente
ay nagho-host ng metadata nito sa isang HTTPS URL na ginagamit bilang `client_id`.
Sinusuportahan din ang paunang pagpaparehistro. Bine-validate ng mga kliyente ang issuer ng tugon sa awtorisasyon, gumagamit ng PKCE,
at humihiling ng mga token para sa nilalayong resource. Suriin ang aktuwal na server bago
ipagpalagay na sinusuportahan nito ang CIMD.

### Hindi dekorasyon ang mga anotasyon ng tool

Para sa iyong implementasyon, bigyan ang mga tool ng kapaki-pakinabang na mga pamagat at naaangkop na mga pahiwatig:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, at `openWorldHint`.

Maaaring gamitin ng mga kliyente ang mga pahiwatig na ito kapag nagpapakita ng mga pagpipilian sa pagkumpirma. Ang mga ito ay
mga pahiwatig na hindi pinagkakatiwalaan, hindi pagpapatupad ng awtorisasyon o pag-apruba; dapat ipatupad ng server
ang sarili nitong mga tuntunin. Suriin ang kasalukuyang mga kinakailangan sa pagsusuri ng bawat direktoryo ng connector
sa halip na ipagpalagay na may iisang pangkalahatang patakaran.

### Gawing hindi mahuhulaan ang mga identifier

Kopyahin ang mga platform identifier mula sa `list_connections` sa halip na hulaan ang mga ito.
Sa iyong server, tiyakin ang mga identifier na iyon at kung sino ang may-ari ng mga ito bago baguhin
o mag-publish ng post. Hindi pa nabe-verify dito ang gawi ng pagtanggi sa panig ng vendor.

Tanggihan ang mga hindi kilala o hindi awtorisadong identifier sa halip na kumilos batay sa hinulaang halaga.

### Mag-fail bago mag-publish, na may makatwirang mensahe

May ilang network na nangangailangan ng media. Suriin ang mga kinakailangang partikular sa platform bago
mag-iskedyul at magbalik ng error na tumutukoy sa nawawalang kinakailangan.

Halimbawa, mas
madaling maaksyunan kaysa sa isang pangkalahatang `400` error.

### Gawing ligtas ang mga retry

Huwag ipagpalagay na `create_post` o `update_post` tumatanggap o nagpapatupad ng isang
idempotency key: hindi na-verify ang asal ng mga ito sa naka-host na kapaligiran. Tuklasin ang kasalukuyang
mga schema at basahin ang kontrata ng provider tungkol sa muling pagsubok. Kung dahil sa timeout ay may paglalathalang
hindi tiyak ang kinalabasan, siyasatin ang umiiral na post bago muling sumubok sa halip na gumawa ng
isa pa.

Para sa server na kontrolado mo, tumanggap ng idempotency key, itali ito sa tumatawag at
kahilingan, tanggihan ang salungat na muling paggamit, at ibalik ang naitalang resulta para sa magkakaparehong
muling pagtatangka. Subukan ang mga duplicate at sabayang kahilingan gamit ang ini-inject na provider sa pag-publish
bago umasa sa garantiyang iyon.

### Magbigay ng paraan na subukan na walang nai-publish

Gumamit ng sandbox na dokumentado ng provider o injected publisher kapag sinusubukan ang mga write
path. Ang gawa-gawang target string ay hindi hangganan ng kaligtasan; huwag ipagpalagay na
pinipigilan nito ang paglalathala.

Para sa server na kontrolado mo, ihiwalay ang mga kredensyal at destinasyon ng pagsubok mula sa
produksyon, subukan ang pag-apruba at paghawak sa mga duplicate na kahilingan, at tiyakin na ang
publisher ay walang natanggap na kahilingan para sa totoong account. Huwag magpatakbo ng mga probe ng pagbabago para lamang
matuklasan kung may umiiral na hindi dokumentadong no-op.

## Magsanay at suriin

Gamit ang sitwasyon sa itaas, bumuo ng panukalang may tatlong hakbang: ipakita ang draft at
ang destinasyon nito sa isang tao, itala ang pag-apruba, saka iiskedyul ang naaprubahang content.
Ipagpalagay naman na nag-time out ang tawag sa pag-iiskedyul. Huwag basta magpadala ng pangalawang write:
suriin muna ang umiiral na post at ang kontrata ng provider para sa mga muling pagsubok. Ang isang prompt
lang ay hindi nagpapatupad ng pag-apruba; isang layer ng patakaran o magkakahiwalay na kredensyal ang dapat
magpatupad nito.

Kung mabigo ang isang read-only na kahilingan sa pagtuklas, tingnan ang authentication ng provider at
dokumentasyon ng protocol. Huwag subukan ang mga pahintulot sa pamamagitan ng pag-publish sa isang totoong
account. Kung walang dokumentadong sandbox, gawin lang sa papel ang pagsasanay na ito.

## Buod

- Inilipat ang hakbang ng paglalathala mula sa browser papunta sa mismong pag-uusap kung saan isinusulat ang content, at tinitiyak ng gawi na unahin ang draft na may taong nakasubaybay pa rin. Maging tiyak sa kung ano ito: kumbensiyon ang draft, hindi hangganan. Maaaring gamitin ang parehong credential para mag-iskedyul o maglathala, kaya kailangang ipatupad ito sa labas ng tool kung kailangan ng isang tao ng tunay na gate ng pag-apruba — sa pamamagitan ng magkakahiwalay na credential o isang layer ng patakaran sa harap ng server.
- Isang beses lang hinahawakan sa server ang mga pagkakaiba sa bawat network — mga kinakailangan sa media, pag-thread, mga kontrol sa pagtugon — sa halip na sa bawat agent na nakikipag-ugnayan dito.
- Nagdodokumento ang vendor ng maraming integrasyon ng client. Kung ang isang partikular na
  integrasyon ay sumusuporta sa pagtuklas ng kasalukuyang protocol o sa CIMD, kailangang tiyakin
  nang hiwalay; hindi napatunayan ang alinman dito.

## Mga Sanggunian

- [Publora MCP Server (pinagmulan)](https://github.com/publora/mcp-server)
- [Dokumentasyon ng Publora API at MCP](https://docs.publora.com)
- [Entry sa MCP Registry: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Espesipikasyon ng MCP — Awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Espesipikasyon ng MCP — Mga tool at anotasyon](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Ano ang Susunod

- Nakaraang opsyonal na kaso: [API Management](./apimsample.md)
- Bumalik sa: [Pangkalahatang-ideya ng mga case study](./README.md)
- Pagkatapos ng mga kaso: [Mga advanced na paksa](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->