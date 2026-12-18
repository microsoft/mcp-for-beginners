# Mga pangunahing konsepto ng MCP: mga host, client, at server

**Nakaraan:** [Panimula sa MCP](../00-Introduction/README.md) ·
**Susunod:** [Ang rebisyon noong 2026-07-28](./mcp-2026-07-28.md)

Para sa araling ito, ginagamit ang [espesipikasyon ng MCP noong 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Mga Pangunahing Konsepto ng MCP](../../../translated_images/tl/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Piliin ang larawan sa itaas para panoorin ang opsyonal na video ng aralin. Maaaring ipakita nito ang
mas naunang rebisyon ng protocol; gamitin ang araling ito para sa kasalukuyang modelo ng kahilingan.

Ang [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
ay nagbibigay ng pamantayang paraan para ikonekta ng mga application ang mga panlabas na tool at
data. Maaaring magmungkahi ang isang malaking modelo ng wika (LLM) na gumamit ng tool, ngunit ang
application ang magpapasya kung ipapadala ang kahilingan at kung ano ang ibabahagi.

**Kinakailangan muna:** Basahin ang [panimula](../00-Introduction/README.md). Hindi
kinakailangan ang programming environment, account, o naunang karanasan sa MCP para sa
konseptuwal na pagsasanay.

**Tinatayang oras:** 20–40 minuto, hindi kasama ang pag-set up at pag-download. Basahin ang
arkitektura, mga primitive ng server, daloy ng impormasyon, at mahahalagang aral, pagkatapos ay
gawin ang pagsasanay. Opsyonal na sangguniang materyal ang mga detalye ng protocol at code na partikular sa wika;
balikan ang mga ito pagkatapos ng unang aralin tungkol sa server.

## Mga terminong dapat malaman

- **Protocol:** mga napagkasunduang tuntunin sa pagpapalitan ng mga mensahe.
- **Host:** ang application na ginagamit mo. Nagpapadala ang Client nito ng **client** mga mensahe ng MCP sa isang
  **server**, programang nagbibigay ng mga kakayahan.
- **Transport:** kung paano naglalakbay ang mga mensahe. Ang standard input/output (stdio) ang nag-uugnay sa
  mga lokal na proseso; nagpapadala naman ng mga mensahe ang Streamable HTTP sa HTTP.
- **JSON-RPC:** isang format para sa mga kahilingan at tugon na nakasulat sa JSON. Inilalarawan ng
  **schema** ang anyo at mga limitasyon ng data gaya ng mga input ng tool.
- **Kakayahan:** isang suportadong feature. **Pagtuklas** nagbibigay-daan sa client na malaman kung ano ang sinusuportahan ng isang
  server; ang isang **URI** ay identifier para sa isang resource.
- **Kahilingan na may maraming round trip (MRTR):** kahilingan kung saan nagbabalik ang server ng
  resultang nangangailangan ng input at maaaring muling subukan ng client gamit ang hiniling na input.

## Mga pangunahing layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Maunawaan ang arkitekturang client-server ng MCP.
- Tukuyin ang mga tungkulin at responsibilidad ng mga Host, Client, at Server.
- Suriin ang mga pangunahing feature na dahilan kung bakit nababagong integration layer ang MCP.
- Matutuhan kung paano dumadaloy ang impormasyon sa ekosistema ng MCP.
- Ilarawan ang isang ligtas na kahilingan ng tool at subukan ang iyong pagkaunawa gamit ang isang halimbawa.

## Arkitektura ng MCP: mas malalim na pagtalakay

Nakabatay ang ekosistema ng MCP sa modelong client-server. Dahil modular ang estrukturang ito, mahusay na nakikipag-ugnayan ang mga AI application sa mga tool, database, API, at resource na nagbibigay ng konteksto. Himayin natin ang arkitekturang ito at talakayin ang mga pangunahing bahagi nito.

Sa pinakapuso nito, gumagamit ang MCP ng arkitekturang client-server kung saan maaaring kumonekta ang isang host application sa maraming server:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Mga MCP Host**: Mga programang gaya ng VSCode, Claude Desktop, mga IDE, o AI tool na gustong mag-access ng data sa pamamagitan ng MCP
- **Mga MCP Client**: Mga bahagi ng protocol na nagpapanatili ng iisang lohikal na ugnayan
  sa isang server; hindi nakadepende ang mga kahilingan ng MCP `2026-07-28` sa iisang tuluy-tuloy na
  koneksiyon o session
- **Mga MCP Server**: Mga magagaan na programang bawat isa ay naglalantad ng partikular na mga kakayahan sa pamamagitan ng estandardisadong Model Context Protocol
- **Mga Lokal na Pinagmumulan ng Data**: Mga file, database, at serbisyo sa computer mo na ligtas na maa-access ng mga MCP server
- **Mga Malayuang Serbisyo**: Mga panlabas na system na makukuha sa internet at makokonektahan ng mga MCP server sa pamamagitan ng mga API.

Patuloy na umuunlad na pamantayan ang espesipikasyon ng MCP na gumagamit ng paglalagay ng bersiyon batay sa petsa
(format na YYYY-MM-DD). Ang kasalukuyang matatag na bersiyon ng protocol ay **2026-07-28**
(sinuri noong Disyembre 3, 2026). Tingnan ang
[espesipikasyon ng protocol noong 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Kasalukuyang release:** Ginagawang walang estado ng MCP ang protocol sa `2026-07-28` pamamagitan ng pag-aalis sa
> layer ng transport ng `initialize` handshake at mga session ID sa antas ng protocol. Pormal din nitong itinatakda ang balangkas ng Extensions at itinatakdang laos na ang
> Roots, Sampling, at Logging bilang pabor sa mga mas bagong pattern. Tingnan ang
> para sa paliwanag at gabay sa paglilipat. Ang mga opsyonal na halimbawa ng code sa ibaba ay
> [Ano ang Nagbago sa MCP: Ang Espesipikasyon noong 2026-07-28](./mcp-2026-07-28.md)
> para sa paliwanag at gabay sa paglilipat. Nakatuon ang mga opsyonal na halimbawa ng code sa ibaba sa
> bersiyong `2026-07-28`; inilalabel ng aralin tungkol sa release ang paghahambing nito sa nakaraan.

### 1. Mga Host

Sa Model Context Protocol (MCP), **ang mga Host** ay mga AI application na nagsisilbing pangunahing interface na ginagamit ng mga user sa pakikipag-ugnayan sa protocol. Pinangangasiwaan ng mga Host ang maraming MCP server sa pamamagitan ng mga nakatalagang client, na may iisang lohikal na ugnayan ng client para sa bawat server. Kabilang sa mga halimbawa ng Host ang:

- **Mga AI Application**: Claude Desktop, Visual Studio Code, Claude Code
- **Mga Kapaligiran sa Pag-develop**: Mga IDE at code editor na may integrasyon sa MCP  
- **Mga Custom na Application**: Mga AI agent at tool na ginawa para sa partikular na layunin

**Ang mga Host** ay mga application na nangangasiwa sa mga pakikipag-ugnayan sa modelo ng AI. Sila ay:

- **Nag-oorkestra ng mga Modelo ng AI**: Nagpapatakbo o nakikipag-ugnayan sa mga LLM para bumuo ng mga tugon at mag-ugnay-ugnay ng mga workflow ng AI
- **Namamahala ng mga Ugnayan ng Client**: Gumagawa at namamahala ng isang MCP client para sa bawat MCP
  server na ginagamit ng host
- **Kumokontrol sa User Interface**: Namamahala sa daloy ng pag-uusap, pakikipag-ugnayan ng user, at pagpapakita ng tugon  
- **Nagpapatupad ng Seguridad**: Kumokontrol sa mga pahintulot, limitasyon sa seguridad, at pagpapatotoo
- **Namamahala sa Pahintulot ng User**: Namamahala sa pag-apruba ng user para sa pagbabahagi ng data at pagpapatakbo ng tool

### 2. Mga Client

**Ang mga Client** ay mga bahagi ng protocol na ginagawa ng isang host para sa mga partikular na MCP
server. Isa itong lohikal na ugnayang one-to-one, hindi kahingian para sa isang
tuluy-tuloy na koneksiyon sa network. Sa MCP `2026-07-28`, bawat kahilingan ay
buo sa sarili nito at maaaring pangasiwaan ng anumang instance ng server.

**Ang mga Client** ay mga bahaging pangkoneksiyon sa loob ng host application. Sila ay:

- **Komunikasyon sa Protocol**: Nagpapadala ng mga kahilingan sa JSON-RPC 2.0 gaya ng `tools/call`, `resources/read`, at `prompts/get`; hindi MCP request ang mismong mensahe ng chat ng user
- **Pagtuklas ng Kakayahan**: Gumagamit ng `server/discover` para malaman ang mga sinusuportahang
  bersiyon ng protocol, kakayahan, at extension ng server
- **Pagpapatakbo ng Tool**: Nagpapadala ng mga tawag sa tool na pinahintulutan ng host at ibinabalik ang mga resulta nito sa host
- **Mga Update sa Real-time**: Nagpapaalam na tatanggap ng mga sinusuportahang notification ng pagbabago gamit ang `subscriptions/listen`
- **Pagproseso ng Tugon**: Nagde-decode ng mga resulta ng protocol; nagpapasya ang host kung ano ang makararating sa modelo at user interface

### 3. Mga Server

**Ang mga Server** ay mga programang nagbibigay ng konteksto, tool, at kakayahan sa mga MCP client. Maaari silang tumakbo nang lokal (sa iisang makina ng Host) o nang malayuan (sa mga panlabas na platform), at sila ang may pananagutan sa pangangasiwa sa mga kahilingan ng client at pagbibigay ng mga nakabalangkas na tugon. Naglalantad ang mga server ng partikular na tungkulin sa pamamagitan ng estandardisadong Model Context Protocol.

**Ang mga Server** ay mga serbisyong nagbibigay ng konteksto at mga kakayahan. Sila ay:

- **Pagpaparehistro ng Feature**: Nagpaparehistro at naglalantad ng mga magagamit na primitive (resource, prompt, tool) sa mga client
- **Pagproseso ng Kahilingan**: Tumatanggap at nagpapatakbo ng mga tawag sa tool, kahilingan para sa resource, at kahilingan para sa prompt mula sa mga client
- **Pagbibigay ng Konteksto**: Nagbibigay ng impormasyong nagbibigay-konteksto at data para pagandahin ang mga tugon ng modelo
- **Pamamahala ng Estado**: Nagpapanatili ng estado ng application gamit ang mga tahasang handle na ipinapasa
  sa mga kahilingan kapag kinakailangan; walang `2026-07-28` session sa antas ng protocol ang MCP
- **Mga Notification sa Real-time**: Nagpapadala ng mga notification ng pagbabago sa mga client lamang na nagpaalam na tatanggap sila nito sa pamamagitan ng `subscriptions/listen`; nananatili sa stream ng tugon ng orihinal na kahilingan ang progreso na kaugnay ng kahilingan

Maaaring gumawa ng mga server ang sinuman para palawakin ang mga kakayahan ng modelo gamit ang mga espesyalisadong tungkulin, at sinusuportahan ng mga ito ang pag-deploy sa lokal at malayuang kapaligiran.

### 4. Mga primitive ng server

Ang mga server sa Model Context Protocol (MCP) ay nagbibigay ng tatlong pangunahing **primitive** na tumutukoy sa mga pundamental na sangkap para sa mas mayamang pakikipag-ugnayan ng mga client, host, at modelo ng wika. Tinutukoy ng mga primitive na ito ang mga uri ng impormasyong nagbibigay-konteksto at mga aksiyong makukuha sa protocol.

Maaaring maglantad ang mga MCP server ng anumang kombinasyon ng sumusunod na tatlong pangunahing primitive:

#### Mga Resource

**Ang mga Resource** ay mga pinagmumulan ng data na nagbibigay ng impormasyong nagbibigay-konteksto sa mga AI application. Kinakatawan ng mga ito ang static o dynamic na nilalamang makapagpapahusay sa pag-unawa at pagpapasya ng modelo:

- **Data na Nagbibigay-konteksto**: Nakaayos na impormasyon at konteksto para gamitin ng modelo ng AI
- **Mga Batayang Kaalaman**: Mga imbakan ng dokumento, artikulo, manwal, at papel-pananaliksik
- **Mga Lokal na Pinagmumulan ng Data**: Mga file, database, at lokal na impormasyon ng system  
- **Panlabas na Data**: Mga tugon ng API, serbisyo sa web, at data mula sa malayuang system
- **Dynamic na Nilalaman**: Data sa real-time na nag-a-update batay sa mga panlabas na kondisyon

Tinutukoy ang mga Resource sa pamamagitan ng mga URI at sinusuportahan ng mga ito ang pagtuklas gamit ang `resources/list` at pagkuha gamit ang mga `resources/read` method:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Mga halimbawang identifier lamang ang mga URI na ito, hindi mga kahilingan para i-access ang mga system na iyon.
Inilalathala ang mga resource na may parameter sa pamamagitan ng `resources/templates/list`.
Pinipili ng host kung aling nilalaman ng resource ang isasama sa konteksto ng modelo.

#### Mga Prompt

**Ang mga Prompt** ay mga template na maaaring gamitin muli para makatulong sa pag-aayos ng mga pakikipag-ugnayan sa mga modelo ng wika. Nagbibigay ang mga ito ng mga estandardisadong pattern ng pakikipag-ugnayan at mga workflow na nakabatay sa template:

- **Mga Pakikipag-ugnayang Nakabatay sa Template**: Mga paunang inayos na mensahe at panimula ng pag-uusap
- **Mga Template ng Workflow**: Mga estandardisadong pagkakasunod-sunod para sa karaniwang gawain at pakikipag-ugnayan
- **Mga Halimbawang Few-shot**: Mga template na gumagamit ng mga halimbawa para magbigay ng tagubilin sa modelo
- **Mga Tagubiling Pinipili ng Host**: Mga template na maaaring isama ng host sa konteksto ng modelo; hindi ito paraan para mapalitan ng server ang mga tagubilin ng host para sa system
- **Mga Dynamic na Template**: Mga prompt na may parameter at umaangkop sa mga partikular na konteksto

Sinusuportahan ng mga Prompt ang pagpapalit ng variable at maaaring matuklasan sa pamamagitan ng `prompts/list` at makuha gamit ang `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Halimbawa lamang ito ng teksto ng template, hindi mensahe sa MCP wire o kinakailangang
sintaks ng interpolation. Ipinapatupad ng server ang pagpapalit ng argumento; karaniwang
pinipili ng user ang prompt sa pamamagitan ng host.

#### Mga Tool

**Ang mga Tool** ay mga naipapatakbong function na maaaring imungkahing gamitin ng isang modelo. Inilalapat ng host ang mga pagsusuri sa patakaran at pahintulot, saka ipinapadala ng MCP client nito ang tawag sa server. Kinakatawan ng mga Tool ang mga “pandiwa” ng ekosistema ng MCP:

- **Mga Naipapatakbong Function**: Mga hiwa-hiwalay na operasyong maaaring tawagin ng mga modelo gamit ang mga partikular na parameter
- **Integrasyon sa Panlabas na System**: Mga tawag sa API, query sa database, operasyon sa file, kalkulasyon
- **Natatanging Pagkakakilanlan**: May natatanging pangalan, paglalarawan, at schema ng parameter ang bawat tool
- **Nakaayos na Input//Output**: Tumatanggap ang mga Tool ng napatunayang parameter at nagbabalik ng mga nakabalangkas at may-type na tugon
- **Mga Kakayahang Magsagawa ng Aksyon**: Nagbibigay-daan sa mga modelo na magsagawa ng mga aksiyon sa totoong mundo at kumuha ng live na data

Tinutukoy ang mga Tool gamit ang JSON Schema para sa pagpapatunay ng parameter at natutuklasan ang mga ito sa pamamagitan ng `tools/list` at isinasagawa sa pamamagitan ng `tools/call`. Maaari ring magsama ng **mga icon** ang mga Tool bilang karagdagang metadata para mapahusay ang pagpapakita sa UI.

**Mga Anotasyon ng Tool**: Sinusuportahan ng mga Tool ang mga anotasyong naglalarawan ng asal (hal. `readOnlyHint`, `destructiveHint`) na naglalarawan sa nilalayong asal. Mga hindi pinagkakatiwalaang pahiwatig ang mga ito, hindi pahintulot o patunay ng kaligtasan.

Data ng protocol ang konseptuwal na depinisyon ng tool na ito, hindi tawag sa pagpaparehistro ng SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Pinapatunayan ng server ang mga argumento at inilalapat ang mga default na value para sa mga hindi isinamang argumento sa
implementasyon nito; walang itinatakda ng anotasyon sa JSON Schema `default` na mga value.
Kapag inaangkop ang mga MCP tool para sa isang provider ng modelo, panatilihin ang buong
`inputSchema`, kabilang ang `$defs`, mga sanggunian, at mga keyword para sa komposisyon. Huwag itong
buuin muli mula lamang sa `properties` at `required`. Kung hindi
sinusuportahan ng provider ang isang feature ng schema, iulat ang limitasyong iyon sa halip na tahimik na alisin ang
mga limitasyon. Panatilihin ang pagpapatunay sa panig ng server kahit nagpapatunay rin ang host.
Tingnan ang panghuling [mga tuntunin ng schema ng tool](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Mga primitive ng client

Sa Model Context Protocol (MCP), **maaaring maglantad ang mga client ng mga primitive** na nagbibigay-daan sa mga server na humiling ng mga karagdagang kakayahan mula sa host application. Nagbibigay-daan ang mga primitive na ito sa panig ng client para sa mas mayaman at interaktibong implementasyon ng server na nakaka-access sa mga kakayahan ng modelo ng AI at pakikipag-ugnayan ng user.

### Sampling

> **Itinakdang laos na sa MCP `2026-07-28`:** Available pa rin ang Sampling para sa
> pagiging tugma, ngunit dapat direktang maisama ng mga bagong implementasyon ang API ng provider ng LLM.
> Maaari itong alisin sa unang rebisyon ng espesipikasyon na
> ilalabas sa o pagkatapos ng Hulyo 28, 2027. Tingnan ang
> [Ano ang Nagbago sa MCP: Ang Espesipikasyon noong 2026-07-28](./mcp-2026-07-28.md).

**Sampling** nagbibigay-daan sa mga server na humiling ng mga pagkumpleto ng modelo ng wika mula sa AI application ng client. Dahil sa primitive na ito, naa-access ng mga server ang mga kakayahan ng LLM nang hindi isinasama ang sarili nilang mga dependency ng modelo:

- **Access na Hindi Nakadepende sa Modelo**: Maaaring humiling ng mga pagkumpleto ang mga server nang hindi nagsasama ng mga SDK ng LLM o namamahala ng access sa modelo
- **AI na Saklaw ng Kahilingan**: Maaaring humiling ang server ng pagkumpleto habang pinangangasiwaan ang suportadong kahilingan ng client, alinsunod sa patakaran ng host
- **Mga Recursive na Pakikipag-ugnayan sa LLM**: Sumusuporta sa mga komplikadong sitwasyon kung saan kailangan ng mga server ng tulong ng AI sa pagproseso
- **Pagbuo ng Dynamic na Nilalaman**: Nagbibigay-daan sa mga server na lumikha ng mga tugong may konteksto gamit ang modelo ng host
- **Suporta sa Pagtawag ng Tool**: Maaaring magsama ang mga server ng `tools` at `toolChoice` mga parameter para pahintulutan ang modelo ng client na tumawag ng mga tool habang nagsasagawa ng sampling

Sa rebisyong ito, isinasama ng compatibility sampling ang `sampling/createMessage` sa loob ng
isang `InputRequiredResult`; hindi ito hiwalay na RPC mula server papunta sa client.

### Roots

> **Itinakdang laos na sa MCP `2026-07-28`:** Available pa rin ang Roots para sa
> pagiging tugma, ngunit dapat ipasa ng mga bagong implementasyon ang mga direktoryo o file sa pamamagitan ng
> mga parameter ng tool, mga URI ng resource, o configuration ng server. Kwalipikado ang Roots
> na alisin sa unang rebisyon ng espesipikasyon na ilalabas sa o pagkatapos ng Hulyo
> 28, 2027. Tingnan ang
> [Ano ang Bago sa MCP: Ang Espesipikasyon ng 2026-07-28](./mcp-2026-07-28.md).

**Roots** ay nagbibigay ng estandardisadong paraan para matukoy ng mga client ang mga lokasyon ng filesystem
na may kaugnayan sa mga server:

- **Mga Pahiwatig sa Filesystem**: Tinutukoy ang mga direktoryo at file na may kaugnayan sa kahilingan
- **Hiwalay sa Awtorisasyon**: Hindi nagbibigay ng access o nagpapatupad ng hangganan ng seguridad
- **Kakayahan sa Bawat Kahilingan**: Inihahayag ng mga client ang suporta sa Roots sa metadata ng kahilingan
- **Pagkakakilanlang Batay sa URI**: Gumagamit ang Roots ng mga `file://` URI upang tukuyin ang mga naa-access na direktoryo at file

Sa MCP `2026-07-28`, humihiling ang server ng `roots/list` sa pamamagitan ng
`InputRequiredResult` habang pinoproseso ang sinusuportahang kahilingan ng client. Ibinabalik ng client
ang mga root kapag muli nitong sinubukan ang orihinal na kahilingan.

### Elicitation

**Elicitation** nagbibigay-daan sa mga server na humiling ng karagdagang impormasyon o kumpirmasyon mula sa mga user sa pamamagitan ng interface ng client:

- **Mga Kahilingan para sa Input ng User**: Maaaring humingi ang mga server ng karagdagang impormasyon kapag kailangan ito para maisagawa ang tool
- **Mga Dialog ng Kumpirmasyon**: Humihingi ng pag-apruba ng user para sa sensitibo o may malaking epekto na mga operasyon
- **Mga Interaktibong Workflow**: Nagbibigay-daan sa mga server na lumikha ng mga sunod-sunod na interaksiyon ng user
- **Dinamikong Pangangalap ng Parameter**: Kinakalap ang nawawala o opsyonal na mga parameter habang isinasagawa ang tool

Gumagamit ang Elicitation ng paraang `elicitation/create` sa loob ng isang
`InputRequiredResult` upang mangalap ng input ng user sa pamamagitan ng interface ng client.
Dapat ihayag ng host ang kaugnay na kakayahan ng elicitation. Maaari itong tumanggi
o magkansela, at hindi dapat ipagpalagay ng server na may muling pagsubok na magaganap. Hindi dapat mangalap ang form elicitation
ng mga password, token, o iba pang sensitibong kredensyal.

**Elicitation sa URL Mode**: Maaaring humiling ang mga server ng interaksiyon sa web sa labas ng pangunahing daloy.
Ipinapakita ng host ang destinasyon upang masuri ito ng user; ang pagkumpleto sa interaksiyong iyon
ay hindi mismo nagbibigay ng pahintulot na magsagawa ng hiwalay na aksiyon ng tool. Sa
rebisyong ito, nalalaman ng client ang kinalabasan sa pamamagitan ng muling pagsubok sa orihinal na kahilingan, hindi
sa pamamagitan ng `notifications/elicitation/complete`.

### Pag-log

> **Hindi na ginagamit sa MCP `2026-07-28`:** Mananatiling available ang pag-log para sa
> compatibility, ngunit dapat gumamit ang mga bagong implementasyon ng `stderr` kasama ng stdio at
> OpenTelemetry para sa structured observability. Kwalipikadong alisin ang pag-log
> sa unang rebisyon ng espesipikasyon na ilalabas sa o pagkatapos ng Hulyo 28, 2027. Tingnan ang
> [Ano ang Bago sa MCP: Ang Espesipikasyon ng 2026-07-28](./mcp-2026-07-28.md).

**Pag-log** nagbibigay-daan sa mga server na magpadala ng mga structured na mensahe ng log sa mga client para sa pag-debug, pagsubaybay, at operasyonal na pagtingin:

- **Suporta sa Pag-debug**: Nagbibigay-daan sa mga server na magbigay ng detalyadong log ng pagpapatupad para sa pag-troubleshoot
- **Operasyonal na Pagsubaybay**: Nagpapadala ng mga update sa status at sukatan ng performance sa mga client
- **Pag-uulat ng Error**: Nagbibigay ng detalyadong konteksto ng error at impormasyong pantukoy sa problema
- **Mga Tala ng Audit**: Lumilikha ng komprehensibong log ng mga operasyon at desisyon ng server

Nangangailangan ang compatibility logging ng `io.modelcontextprotocol/logLevel` sa
orihinal na kahilingan; `_meta`kung wala ito, hindi dapat maglabas ang server ng
`notifications/message`. `logging/setLevel` ay inalis. Huwag kailanman sumulat ng diagnostic
log sa stdout ng server na gumagamit ng stdio, na nakalaan para sa mga mensahe ng protocol.

## Daloy ng impormasyon sa MCP

Tinutukoy ng Model Context Protocol (MCP) ang isang nakabalangkas na daloy ng impormasyon sa pagitan ng mga host, client, server, at modelo. Nakakatulong ang pag-unawa sa daloy na ito upang linawin kung paano pinoproseso ang mga kahilingan ng user at kung paano isinasama ang mga panlabas na tool at data sa mga tugon ng modelo.

- **Gumagawa ng Client ang Host**
  Gumagawa ang host ng client ng protocol para sa isang server gamit ang stdio o Streamable HTTP, ang dalawang estandardisadong transport. Nangangailangan ng tahasang kasunduan ang mga custom na transport; hindi estandardisadong MCP transport ang WebSocket.

- **Pagtuklas sa Bersyon at Kakayahan**
  Maaaring tawagin ng client ang `server/discover` upang malaman ang mga sinusuportahang bersyon at kakayahan ng server. Kasama sa bawat kahilingan ang bersyon at mga kakayahan ng client nito sa `_meta`; walang initialization handshake na nagtatatag ng session.

- **Kahilingan ng User**  
  Nakikipag-ugnayan ang user sa host (hal., naglalagay ng prompt o utos). Iniuugnay ng host ang usapan sa modelo; hindi pinapalitan ng MCP client ang host o tumatawag sa modelo para sa host.

- **Paggamit ng Resource o Tool**  
  - Maaaring humiling ang client ng karagdagang konteksto o resource mula sa server (gaya ng mga file, entry sa database, o artikulo sa knowledge base) upang palawakin ang pagkaunawa ng modelo.
  - Kung magmungkahi ang modelo ng tool (hal., para kumuha ng data o magsagawa ng kalkulasyon), sinusuri ng host ang mga pahintulot at anumang kinakailangang pag-apruba bago ipadala ng client ang pangalan at mga argumento sa server.

- **Pagpapatupad ng Server**  
  Tinatanggap ng server ang kahilingan para sa resource o tool, isinasagawa ang mga kinakailangang operasyon (gaya ng pagpapatakbo ng function, pagtatanong sa database, o pagkuha ng file), at ibinabalik ang mga resulta sa client sa isang nakabalangkas na format.

- **Pagbuo ng Tugon**  
  Ibinabalik ng client ang resulta ng protocol sa host. Itinuturing ng host na hindi pinagkakatiwalaang data ang nilalaman mula sa server at nagpapasya kung ano ang isasama sa interaksiyon ng modelo.

- **Pagpapakita ng Resulta**  
  Ipinapakita ng host sa user ang tugon ng modelo at ang mga kaugnay na resulta ng tool o resource. Hindi estandardisado ng MCP ang API ng tagapagbigay ng modelo o ang user interface ng host.

Dahil sa daloy na ito, nasusuportahan ng MCP ang mga sopistikado, interaktibo, at may kamalayang AI application sa pamamagitan ng tuluy-tuloy na pagkonekta ng mga modelo sa mga panlabas na tool at pinagmumulan ng data.

## Arkitektura at mga layer ng protocol

Binubuo ang MCP ng dalawang magkahiwalay na layer ng arkitektura na nagtutulungan upang magbigay ng kumpletong balangkas ng komunikasyon:

### Layer ng data

Ipinapatupad ng **Layer ng Data** ang pangunahing MCP protocol gamit ang **JSON-RPC 2.0** bilang pundasyon nito. Tinutukoy ng layer na ito ang estruktura ng mensahe, semantika, at mga pattern ng interaksiyon:

#### Mga pangunahing bahagi

- **JSON-RPC 2.0 Protocol**: Gumagamit ang lahat ng komunikasyon ng estandardisadong format ng mensaheng JSON-RPC 2.0 para sa mga method call, tugon, at notification
- **Pagbubersiyon at Pagtuklas**: Ipinapahayag ang bersyon ng protocol at mga kakayahan ng client sa bawat kahilingan; `server/discover` ipinapakita ang suporta ng server
- **Mga Primitive ng Server**: Nagbibigay-daan sa mga server na maghatid ng pangunahing functionality sa pamamagitan ng mga tool, resource, at prompt
- **Input ng Client**: Gumagamit ng MRTR para sa elicitation ng user (paghingi ng karagdagang input); nananatiling hindi na ginagamit na mga feature para sa compatibility ang Sampling at Roots
- **Mga Notification**: Inihihiwalay ang mga subscription sa pagbabago na pinipili ng user mula sa progreso na may kaugnayan sa kahilingan

#### Mga pangunahing feature

- **Pakikipagkasundo sa Bersyon ng Protocol**: Gumagamit ng pagbubersiyong batay sa petsa (YYYY-MM-DD) upang matiyak ang compatibility
- **Pagtuklas sa Kakayahan**: Maaaring tuklasin ng mga client ang mga kakayahan ng server at ideklara ang sarili nilang kakayahan sa bawat kahilingan
- **Tahasang State ng Application**: Tinutukoy ang state sa pamamagitan ng karaniwang argumento gaya ng handle ng basket na nilikha ng server, hindi sa mga nakatagong session ng protocol; hindi kailanman kapalit ng awtorisasyon ang handle

### Layer ng transport

Pinamamahalaan ng **Layer ng Transport** ang mga channel ng komunikasyon, framing ng mensahe, at pagpapatotoo sa pagitan ng mga kalahok sa MCP:

#### Mga sinusuportahang mekanismo ng transport

1. **STDIO Transport**:
   - Gumagamit ng JSON-RPC na pinaghihiwalay ng mga newline sa standard input/at output para sa direktang komunikasyon sa pagitan ng mga proseso
   - Angkop para sa mga lokal na prosesong nasa iisang makina nang walang HTTP listener
   - Karaniwang ginagamit para sa mga lokal na implementasyon ng MCP server

2. **Streamable HTTP Transport**:
   - Gumagamit ng HTTP POST para sa mga mensahe mula client patungo sa server  
   - Ibinabalik ang alinman sa JSON o mga Server-Sent Event na nakatali sa kahilingan (SSE) na tugon, isang stream ng mga event sa HTTP; dapat suportahan ng mga HTTP client ang dalawa
   - Nagbibigay-daan sa komunikasyon sa mga malayuang server sa iba't ibang network
   - Gumagamit ng espesipikasyon ng OAuth authorization ng MCP para sa mga protektadong malayuang server
   - Walang hiwalay na GET event stream; gumagamit ang mga pagbabagong pinili ng user ng POST `subscriptions/listen` response stream

#### Abstraksiyon ng transport

Inililihim ng layer ng transport sa layer ng data ang mga detalye ng komunikasyon, kaya nagagamit ang iisang format ng mensaheng JSON-RPC 2.0 sa lahat ng mekanismo ng transport. Nagbibigay-daan ang abstraksiyong ito sa mga application na tuluy-tuloy na magpalit-palit sa pagitan ng mga lokal at malayuang server.

### Mga pagsasaalang-alang sa seguridad

Dapat sumunod ang mga implementasyon ng MCP sa ilang mahahalagang prinsipyo ng seguridad upang matiyak ang ligtas, mapagkakatiwalaan, at secure na mga interaksiyon sa lahat ng operasyon ng protocol:

- **Pahintulot at Kontrol ng User**: Dapat magbigay ang mga user ng tahasang pahintulot bago i-access ang anumang data o isagawa ang mga operasyon. Dapat malinaw ang kontrol nila sa kung anong data ang ibinabahagi at kung aling mga aksiyon ang pinahihintulutan, sa tulong ng madaling gamiting interface para suriin at aprubahan ang mga aktibidad.

- **Pagkapribado ng Data**: Dapat ilantad lamang ang data ng user kapag may tahasang pahintulot, at dapat itong protektahan ng angkop na mga kontrol sa access. Dapat magbigay ng proteksiyon ang mga implementasyon ng MCP laban sa hindi awtorisadong pagpapadala ng data at tiyaking napapanatili ang pagkapribado sa lahat ng interaksiyon.

- **Kaligtasan ng Tool**: Ipakita sa mga user ang mga available na tool at ang paggamit sa mga ito, panatilihin ang kakayahan nilang tumanggi, at kumpirmahin ang mga sensitibo o mahalagang operasyon. Hindi hinihingi ng MCP ang hiwalay na dialog ng kumpirmasyon para sa bawat tawag. Kailangan pa rin ang awtorisasyon sa panig ng server kahit inaprubahan ng host ang tawag.

Mga responsibilidad ito sa implementasyon, hindi mga garantiyang nagmumula lamang sa
paggamit ng MCP. Para sa HTTP, patunayan ang `Origin`, at itali ang mga listener ng lokal na development sa
loopback, at patotohanan ang mga protektadong kahilingan. Tingnan ang
[mga kinakailangan sa seguridad ng transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Mga halimbawa ng code: mahahalagang bahagi

Naglalantad ang mga kumpletong stdio server na ito ng isang `add` tool. Ginagawang
deterministiko ng aritmetika ang halimbawa: hindi kailangan ng API ng panahon, kredensyal, o account ng tagapagbigay ng modelo.
Pinangangasiwaan ng bawat SDK ang framing, pagtuklas, metadata sa bawat kahilingan, at mga envelope ng resulta.
Gumamit ng client na naka-configure para sa MCP `2026-07-28`, hindi ng client na para lamang sa `initialize`.
Mga reference implementation ang mga ito, hindi mga paunang kailangan para sa konseptuwal na
pagsasanay. Para sa may gabay na pag-setup, patakbuhin ang
[unang aralin sa server](../03-GettingStarted/01-first-server/README.md) sa halip;
ibinibigay nito ang kapaligiran at workflow ng pagsubok.

### .NET: mga attribute at dependency injection

Gamit ang .NET SDK 10, gumawa ng console project at idagdag ang mga naka-pin na package:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Palitan ang `Program.cs` ng:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Buuin gamit ang `dotnet build`. I-configure ang iyong MCP client para ilunsad ang `dotnet` gamit ang
na pinagsama-samang `ConceptsServer.dll` path bilang argumento nito. Gamitin ang pinagsama-samang DLL
sa halip na `dotnet run` upang hindi masira ng output ng build ang stdout.
Inilalarawan ng mga attribute ang tool; nirerehistro ito ng .NET generic host at pinangangasiwaan nito ang
pagsasara ng proseso ng server. Hindi ang AI host na inilarawan kanina sa aralin ang abstraksiyon ng .NET hosting na ito.
ng server. Hindi ang AI host na inilarawan kanina sa aralin ang abstraksiyon ng .NET hosting na ito.
Tinatanggihan ng tahasang bersyon ng protocol ang legacy initialization.

Mga sanggunian: [C# gabay sa mabilis na pagsisimula ng SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
at [opsiyon ng bersyon ng protocol](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: mga modernong feature ng server

Inihihiwalay ng Java SDK ang modernong protocol sa
`io.modelcontextprotocol.modern`. Nagbibigay ang isang tool feature ng parehong list operation
at paghahanap ayon sa pangalan; inihahatid ng transport ang protocol nang walang initialization
handshake.

Gamit ang JDK 25 at Maven, gumawa ng walang lamang direktoryo ng project at ilagay rito ang
`pom.xml` :

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Gumawa ng mga `src/main/java` direktoryo sa loob ng project, pagkatapos ay i-save ito bilang
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Buuin ang class at kopyahin ang mga runtime dependency nito:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

I-configure ang client mo para ilunsad ang `java` gamit ang mga argumento `-cp`,
`target/classes;target/dependency/*`, at `AddServer`, gamit ang direktoryo ng project
bilang gumaganang direktoryo nito. Sa Linux at macOS, gamitin ang `:` sa halip na
`;` bilang separator ng classpath. Pinapatunayan ng feature ang mga argumento bago tumakbo ang
handler. Panatilihing tumatakbo ang proseso gamit ang `start().block()` hanggang magsara ang stdin.

Para sa Java project na nakabatay sa framework at mga tagubilin sa pagbuo, gamitin ang
[solusyong Java para sa unang server](../03-GettingStarted/01-first-server/solution/java/README.md).
Mga sanggunian: [modernong stdio server fixture](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
at [tool feature na may validation](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: mga type hint at decorator

Gamitin ang Python 3.13.17 at ang opisyal na package na `mcp` , hindi ang hiwalay na
third-party na `fastmcp` package:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Patakbuhin ang utos sa pag-install gamit ang bagong bersiyon ng pip na sumusuporta sa `--python`, o
i-activate ang `.venv` at patakbuhin ang `python -m pip install "mcp==2.3.0"`.
I-save ito bilang `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

I-configure ang client mo para ilunsad ang Python interpreter ng virtual environment
gamit ang ganap na `server.py` path. Lumilikha ang mga type hint ng schema ng argumento;
nirerehistro ng decorator ang function. Sinusuportahan ng server na ito ang mga modernong kahilingan;
sinusuportahan din ng SDK ang mga legacy client, kaya tahasang i-configure ang iyong client para sa
`2026-07-28` kapag sinusuri ang araling ito.

Sanggunian: [minimal server ng Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
at [implementasyon ng server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: mga schema at factory ng server

Gamitin ang Node.js 26.14.0. Sa isang walang lamang direktoryo, i-install ang modular na server
package at Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

I-save ito bilang `server.mjs` (ang `.mjs` extension ay nagbibigay-daan sa ES modules):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

I-configure ang client mo para ilunsad ang `node` gamit ang ganap na `server.mjs` path.
`registerTool` iniuugnay ang isang napatunayang schema sa implementasyon nito.
`serveStdio` pinipili ang modernong asal sa paghahatid; ang direktang pagkonekta ng server sa
`StdioServerTransport` ang legacy na paraan sa SDK na ito, kahit naka-configure ang isang bersyon
. `legacy: "reject"` pinipigilan ang di-sinasadyang fallback.

Mga source: [Mga halimbawa ng pagpaparehistro sa TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
at [makabagong stdio entry point](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Subukan ang parehong operasyon sa iba't ibang wika

Kung na-configure mo na ang isang makabagong client, ipadala ang `server/discover`, pagkatapos ay `tools/list`, at tawagin ang `add`
gamit ang `{"a": 2, "b": 3}`. Dapat kumatawan ang resulta sa `5`. Maaaring ibalot ng mga SDK ang
primitive na resulta sa iba't ibang paraan, kaya siyasatin ang `content` at, kung mayroon, ang
`structuredContent` sa halip na ipagpalagay na magkakapareho ang text na ibinabalik ng lahat ng SDK.
Magpadala rin ng argumentong hindi numero at tiyaking mabibigo ito sa halip na magbigay ng
matagumpay na kabuuan. Siyasatin ang mga sinusuportahang bersyon sa discovery at ang aktuwal na metadata ng
kahilingan: hindi patunay kung anong protocol ang ginagamit ng isang tumatakbong proseso lamang.

Gumagamit ng stdio ang lahat ng apat na inline server at naghihintay ng input mula sa client; kapag nagpatakbo ka ng isa sa
karaniwang terminal, hindi ito magpi-print ng tugon sa chat. Gamitin lamang ang stdout
para sa mga MCP message at ang stderr para sa mga diagnostic. Kung hindi masimulan ng client ang
server, tingnan ang executable at ang ganap na path ng script o DLL, ang gumaganang
directory nito, at ang naka-install na bersyon ng SDK. Kung mabigo ang discovery, tiyaking
ginagamit ng client ang `2026-07-28` sa halip na ang mas lumang initialization handshake.
Siyasatin ang stderr ng server sa halip na ipagpalagay na
tumutugon ito dahil lang tumatakbo ang proseso. Para sa gabay na client, tingnan ang
[aralin tungkol sa client](../03-GettingStarted/02-client/README.md).

## Seguridad at awtorisasyon

May ilang konsepto at mekanismong nakapaloob sa MCP para pamahalaan ang seguridad at awtorisasyon sa buong protocol:

1. **Pagkontrol sa Pahintulot ng Tool**:  
  Maaaring tukuyin ng mga client kung aling mga tool ang magagamit ng isang modelo sa bawat kahilingan o workflow.
  Nababawasan nito ang di-sinasadyang paglalantad sa modelo, ngunit hindi ito access
  control sa panig ng server. Dapat hiwalay na awtorisahin ng server ang tumatawag sa bawat kahilingan.

2. **Pagpapatunay ng pagkakakilanlan**:  
  Sumusunod ang mga protektadong remote server sa espesipikasyon ng awtorisasyon ng MCP OAuth.
  Patunayan ang mga bearer token para sa nilalayong resource, at ibukod ang
  pagpapatunay ng pagkakakilanlan (kung sino ang tumatawag) sa awtorisasyon (kung ano ang maaari nilang gawin).

3. **Pagpapatunay**:  
  Tinutukoy ng bawat tool ang mga inaasahang uri at limitasyon, at dapat patunayan ng server ang
  mga argumento bago isagawa ang mga ito. Hindi sapat ang pagpapatunay ng schema lamang para maiwasan ang injection:
  gumamit ng mga parameterized na query sa database, ligtas na API para sa subprocess, at malinaw na mga hangganan ng
  path sa implementasyon.

4. **Paglilimita sa Bilis**:  
  Para maiwasan ang pang-aabuso at matiyak ang patas na paggamit ng mga resource ng server, maaaring
  magpatupad ang mga MCP server ng paglilimita sa bilis para sa mga tawag sa tool at pag-access sa resource. Maaaring
  ilapat ang mga limitasyon sa bawat user, kredensyal, operasyon, o sa kabuuan.

Sa pagsasama-sama ng mga mekanismong ito, nagbibigay ang MCP ng ligtas na pundasyon para isama ang mga modelo ng wika sa mga panlabas na tool at pinagmumulan ng data, habang binibigyan ang mga user at developer ng masusing kontrol sa pag-access at paggamit.

## Mga mensahe ng protocol at daloy ng komunikasyon

Gumagamit ang komunikasyon sa MCP ng mga nakabalangkas na **JSON-RPC 2.0** mensahe para mapadali ang malinaw at maaasahang pakikipag-ugnayan ng mga host, client, at server. Tinutukoy ng protocol ang mga partikular na padron ng mensahe para sa iba't ibang uri ng operasyon:

### Mga pangunahing uri ng mensahe

#### Metadata ng kahilingan at discovery

- **Metadata ng bawat kahilingan**: Bawat `2026-07-28` kahilingan ay kumpleto sa sarili nito.
  Kinakailangan ang bersyon ng protocol at mga kakayahan ng client sa `_meta` . Kinakailangan ang pagkakakilanlan ng
  client (`clientInfo`) ayon sa SHOULD: ipinapadala ito ng mga halimbawang nasa kursong ito bilang
  kumbensyon at tumatanggap ng mga kahilingang wala nito. Pawang mga pahayag ng
  client na sila mismo ang nagtakda ng mga ito, hindi pagpapatunay ng pagkakakilanlan; huwag kailanman mag-awtorisa ng kahilingan batay sa
  mga ito. Sinusubok ng hakbang na `identity-is-optional` ito sa
  [3.17 wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  ang bagay na ito.
- **`server/discover` Kahilingan**: Kinukuha ang mga sinusuportahang bersyon ng protocol, pagkakakilanlan ng server,
  mga kakayahan, at extension kapag kailangan ng client ang mga ito.
- **Mga header ng Streamable HTTP**: Kasama sa mga kahilingan sa HTTP ang `MCP-Protocol-Version` at
  `Mcp-Method`; `tools/call`, `resources/read`, at `prompts/get` kasama rin ang
  `Mcp-Name`, na tumutugma sa `name` o resource ng katawan ng mensahe. Dapat `uri`tumugma ang header ng protocol sa metadata ng bersyon ng katawan ng mensahe.
  Dapat tumugma ang metadata ng bersyon ng katawan ng mensahe sa header ng protocol.

Ang mga ID ng `initialize`/`notifications/initialized` handshake at session sa antas ng protocol ay mula sa mas naunang rebisyon ng protocol
at hindi bahagi ng MCP `2026-07-28`.

#### Mga mensahe ng discovery

- **`tools/list` Kahilingan**: Tinutuklas ang mga available na tool mula sa server
- **`resources/list` Kahilingan**: Inililista ang mga available na resource (na pinagmumulan ng data)
- **`prompts/list` Kahilingan**: Kinukuha ang mga available na template ng prompt

#### Mga mensahe ng pagpapatupad

- **`tools/call` Kahilingan**: Isinasagawa ang isang partikular na tool gamit ang mga ibinigay na parameter
- **`resources/read` Kahilingan**: Kinukuha ang nilalaman mula sa isang partikular na resource
- **`prompts/get` Kahilingan**: Kinukuha ang template ng prompt gamit ang mga opsyonal na parameter

#### Mga kahilingan para sa input sa panig ng client

- **`elicitation/create`**: Humihiling ang server ng input mula sa user sa pamamagitan ng interface ng
  client habang pinoproseso ang kahilingan ng client.
- **`sampling/createMessage`**: Hindi na ginagamit na kahilingan ng server para sa pagkumpleto ng LLM.
- **`roots/list`**: Hindi na ginagamit na kahilingan ng server para sa mga root ng filesystem ng client.

Sa ilalim ng `2026-07-28`, gumagamit ang mga kahilingan para sa input mula server papuntang client ng padron na
`InputRequiredResult` maraming palitan sa halip na umasa sa tuluy-tuloy na session.

#### Mga mensahe ng notification

Nangangailangan ang mga notification ng pagbabago ng sinusuportahang `subscriptions/listen` kahilingan na may
katumbas na filter na pinili ng kliyente at isang pagkilala sa pagtanggap. Hindi ipinadadala ang mga ito
sa bawat nakakonektang client:

- **`notifications/tools/list_changed`**: Inaabisuhan ng server ang client tungkol sa mga pagbabago sa tool
- **`notifications/resources/list_changed`**: Inaabisuhan ng server ang client tungkol sa mga pagbabago sa resource  
- **`notifications/prompts/list_changed`**: Inaabisuhan ng server ang client tungkol sa mga pagbabago sa prompt

Ang `notifications/progress` na saklaw ng kahilingan ay nangangailangan ng progress token mula sa
client at nananatiling kaugnay ng orihinal na kahilingan nito, hindi ng stream ng
subscription sa pagbabago. Nangangailangan ang mga natapos at maaaring i-cache na resulta ng discovery, listahan, at
pagbasa ng resource ng `ttlMs` at `cacheScope`; gamitin ang ipinahayag na
sariwa at ihiwalay ang mga pribadong cache ayon sa konteksto ng awtorisasyon, hindi lang ayon sa
user. Huwag i-cache ang mga pansamantalang resulta ng MRTR o mga resulta ng muling pagsubok na may dalang
`inputResponses` o `requestState`. Tingnan ang
[mga subscription](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
at [pag-cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Istruktura ng mensahe

Sumusunod ang lahat ng MCP message sa format ng JSON-RPC 2.0 na may:

- **Mga Mensahe ng Kahilingan**: Kasama ang `id` at `method`; kailangan din sa mga makabagong MCP request ang `params._meta`, bagaman itinuturing ng batayang JSON-RPC na `params` opsyonal ito
- **Mga Mensahe ng Tugon**: Kasama ang `id` at alinman sa `result` o `error`  
- **Mga Mensahe ng Notification**: Kasama ang `method` at opsyonal na `params` (walang `id` inaasahang tugon)

Kailangan din ng mga matagumpay na object ng resulta ang `resultType`: `"complete"` para sa pinal na
resulta, o `"input_required"` para sa pansamantalang resulta ng MRTR. Ituring ang nawawalang
`resultType` bilang `"complete"` mula lamang sa server na gumagamit ng mas naunang rebisyon ng protocol
; DAPAT itong ipadala ng server na inilabas noong 2026-07-28. DAPAT ituring ng client na
`resultType` di-wasto ang halagang hindi nito nakikilala. Gumagamit ang mga error sa protocol ng
JSON-RPC; samantala, ang pagkabigo sa pagpapatupad ng tool ay maaari namang maging natapos na `error`resulta ng tool na may
. Huwag ituring na matagumpay na output ang alinman sa mga ito. `isError: true`Tinitiyak ng nakabalangkas na komunikasyong ito ang maaasahan, nasusubaybayan, at napapalawak na pakikipag-ugnayan, na sumusuporta sa mga mas masulong na sitwasyon gaya ng mga real-time na update, pagkakadena ng mga tool, at matatag na paghawak sa error.

Extension ng Tasks

### Sa MCP

, opisyal na extension ang Tasks sa halip na isang eksperimental na `2026-07-28`pangunahing feature. Gumagamit ito ng muling idinisenyong
, at `tasks/get`, `tasks/update`siklo ng buhay; inalis ang
`tasks/cancel` . Hindi backward compatible sa extension na ito ang eksperimental na `tasks/list` API ng Tasks. Tingnan ang
`2025-11-25` Ano ang Nagbago sa MCP: Ang Espesipikasyon noong 2026-07-28
[Nagbibigay ang](./mcp-2026-07-28.md).

**Tasks** ng mga wrapper para sa matibay na pagpapatupad, na nagbibigay-daan sa pagpapaliban ng pagkuha ng resulta at
pagsubaybay sa status:

- **Mga Operasyong Matagal Isagawa**: Subaybayan ang mga magastos na kalkulasyon, awtomasyon ng workflow, at pagproseso ng batch
- **Mga Ipinagpalibang Resulta**: Suriin ang status ng gawain at kunin ang mga resulta kapag nakumpleto na ang mga operasyon
- **Pagsubaybay sa Status**: Subaybayan ang pag-usad ng gawain sa pamamagitan ng mga tinukoy na estado ng siklo ng buhay
- **Mga Operasyong Maraming Hakbang**: Suportahan ang masalimuot na workflow na sumasaklaw sa maraming pakikipag-ugnayan

Binabalot ng Tasks ang mga karaniwang kahilingan sa MCP upang paganahin ang mga padron ng asynchronous na pagpapatupad para sa mga operasyong hindi agad matatapos.

## Mahahalagang punto

- **Arkitektura**: Gumagamit ang MCP ng arkitekturang client-server kung saan namamahala ang mga host ng maraming koneksyon ng client sa mga server
- **Mga Kalahok**: Kabilang sa ekosistema ang mga host (mga AI application), mga client (mga konektor ng protocol), at mga server (mga tagapagbigay ng kakayahan)
- **Mga Mekanismo ng Transport**: Sinusuportahan ng komunikasyon ang stdio (lokal) at Streamable
  HTTP (remote); `2026-07-28` inaalis ang hiwalay na GET event stream
- **Mga Pangunahing Primitive**: Naglalantad ang mga server ng mga tool (mga executable function), mga resource (mga pinagmumulan ng data), at mga prompt (mga template)
- **Mga Primitive ng Client**: Sinusuportahan ng Elicitation ang input ng user, samantalang ang Sampling at
  Roots ay pinananatili lamang bilang mga hindi na ginagamit na feature para sa compatibility
- **Mga Extension**: Nagbibigay ang opisyal na extension ng Tasks ng matibay na pagpapatupad
  mga wrapper para sa mga operasyong matagal isagawa
- **Pundasyon ng Protocol**: Nakabatay sa JSON-RPC 2.0 at gumagamit ng versioning na batay sa petsa
  (kasalukuyan: `2026-07-28`)
- **Mga Kakayahang Real-Time**: Sinusuportahan ang mga subscription sa pagbabago na kailangang piliin at mga notification sa pag-usad na saklaw ng kahilingan
- **Seguridad ang Unahin**: Mga pangunahing kinakailangan ang tahasang pahintulot ng user, proteksyon sa pribadong data, at ligtas na transport

## Pagsasanay

Magsanay nang walang kailangang i-install:

1. Hiniling ng isang user sa isang assistant na idagdag ang 2 at 3. Tukuyin ang host, client, server,
   tool, input, at resulta sa sitwasyong ito.
2. Magbanggit ng isang hakbang na dapat gawin ng host bago tumawag sa tool para sa mahalagang gawain.
3. Magdisenyo ng tool na kapaki-pakinabang sa larangan mo. Isulat ang pangalan nito, mga input parameter,
   inaasahang output, at sitwasyong maaari itong imungkahi ng isang modelo.

**Suriin ang iyong ginawa:** Ang application ng assistant ang host, ang bahagi nitong MCP
ang client, at ang programa ng calculator ang server. Tumatanggap ang `add` tool
ng `2` at `3` at nagbabalik ng `5`. Dapat ipakita ng host ang gagawing pagkilos at humingi
ng kumpirmasyon kapag sensitibo o mahalaga ito; kailangan pa ring
awtorisahin ng server ang kahilingan. Magkakaiba ang magiging sagot sa sarili mong tool.

---

## Ano ang susunod

Magpatuloy sa [rebisyon noong 2026-07-28](./mcp-2026-07-28.md) upang maunawaan ang
kasalukuyang modelo ng kahilingan at makilala ang mga mas lumang halimbawa. Pagkatapos, bumuo ng
[unang server](../03-GettingStarted/01-first-server/README.md). Kasunod nito ang
[aralin tungkol sa seguridad](../02-Security/README.md) sa panimulang serye ng mga praktikal na gawain
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->