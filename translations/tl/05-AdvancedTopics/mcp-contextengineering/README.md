# Context engineering sa ekosistema ng MCP

Tinatarget ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ng Python ang mga executable na halimbawa ng konteksto **3.13.17** at ng opisyal na
`mcp` SDK **2.3.0**, na naka-pin sa [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga download,
at provisioning ng cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ang [aralin tungkol sa tahasang konteksto](../mcp-root-contexts/README.md).
Hinahati ng tokenization ang teksto sa mga yunit na pinoproseso ng modelo; hindi laging
tumutugma nang paisa-isa ang mga token sa mga salita.

Hindi awtomatikong nagtatago ang MCP ng pag-uusap o nagpapasimula ng sesyon ng protocol.
Ipasa ang piniling konteksto sa mga argumento ng tool o mga URI ng resource, at gumamit ng mga awtorisado at
inilabas ng server na handle para sa estado ng application sa pagitan ng mga tawag. Ipinapakita ng
[aralin tungkol sa tahasang konteksto](../mcp-root-contexts/README.md) ang mga alternatibo
sa hindi na ginagamit na Roots. Ipadala ang mga operational log sa stderr o
OpenTelemetry sa halip na gamitin ang hindi na ginagamit na kakayahan ng protocol na Logging.

## Pangkalahatang-ideya

Isang umuusbong na konsepto sa larangan ng AI ang context engineering. Sinusuri nito kung paano binubuo, inihahatid, at pinananatili ang impormasyon sa mga interaksiyon ng mga client at serbisyo ng AI. Habang umuunlad ang ekosistema ng Model Context Protocol (MCP) lalo pang nagiging mahalagang maunawaan kung paano mabisang pamahalaan ang konteksto. Ipinapakilala ng module na ito ang konsepto ng context engineering at sinusuri ang mga posibleng aplikasyon nito sa mga implementasyon ng MCP.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng module na ito, magagawa mong:

- Unawain ang umuusbong na konsepto ng context engineering at ang posibleng papel nito sa mga application ng MCP
- Tukuyin ang mahahalagang hamon sa pamamahala ng konteksto na tinutugunan ng disenyo ng protocol ng MCP
- Suriin ang mga teknik para pahusayin ang performance ng modelo sa pamamagitan ng mas mahusay na pangangasiwa sa konteksto
- Pag-isipan ang mga paraan ng pagsukat at pagsusuri sa pagiging epektibo ng konteksto
- Ilapat ang mga umuusbong na konseptong ito upang pahusayin ang mga karanasan sa AI gamit ang framework ng MCP

## Panimula sa Context Engineering

Isang umuusbong na konsepto ang context engineering na nakatuon sa maingat na pagdidisenyo at pamamahala sa daloy ng impormasyon sa pagitan ng mga user, application, at modelo ng AI. Di-gaya ng mga matatag nang larangan gaya ng prompt engineering, patuloy pang binibigyang-kahulugan ng mga practitioner ang context engineering habang nilulutas nila ang mga natatanging hamon ng pagbibigay sa mga modelo ng AI ng tamang impormasyon sa tamang oras.

Habang umuunlad ang malalaking modelo ng wika (LLM) lalong nagiging malinaw ang kahalagahan ng konteksto. Direktang naaapektuhan ng kalidad, kaugnayan, at pagkakaayos ng kontekstong ibinibigay natin ang mga output ng modelo. Sinusuri ng context engineering ang ugnayang ito at nilalayon nitong bumuo ng mga prinsipyo para sa mabisang pamamahala ng konteksto.

> “Sa 2025, napakatalino ng mga modelong mayroon tayo. Pero kahit ang pinakamatalinong tao ay hindi magagawa nang mahusay ang trabaho niya kung wala siyang konteksto tungkol sa ipinagagawa sa kanya... Ang ‘context engineering’ ang susunod na antas ng prompt engineering. Tungkol ito sa awtomatikong paggawa nito sa isang dinamikong sistema.” — Walden Yan, Cognition AI

Maaaring saklawin ng context engineering ang:

1. **Pagpili ng Konteksto**: Pagtukoy kung anong impormasyon ang may kaugnayan sa isang partikular na gawain
2. **Pag-aayos ng Konteksto**: Pag-oorganisa ng impormasyon upang mapahusay ang pag-unawa ng modelo
3. **Paghahatid ng Konteksto**: Pag-optimize kung paano at kailan ipinadadala ang impormasyon sa mga modelo
4. **Pagpapanatili ng Konteksto**: Pamamahala sa estado at pagbabago ng konteksto sa paglipas ng panahon
5. **Pagsusuri sa Konteksto**: Pagsukat at pagpapahusay sa pagiging epektibo ng konteksto

Lalong mahalaga ang mga larangang ito sa ekosistema ng MCP, na nagbibigay ng istandardisadong paraan upang makapagbigay ang mga application ng konteksto sa mga LLM.


## Pananaw sa Daloy ng Konteksto

Isang paraan para mailarawan ang context engineering ay subaybayan ang paglalakbay ng impormasyon sa isang sistema ng MCP:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Mahahalagang Yugto sa Daloy ng Konteksto:

1. **Input ng User**: Hilaw na impormasyong mula sa user (teksto, mga larawan, mga dokumento)
2. **Pagtitipon ng Konteksto**: Pagsasama ng input ng user sa konteksto ng sistema, kasaysayan ng pag-uusap, at iba pang nakuhang impormasyon
3. **Pagproseso ng Modelo**: Pinoproseso ng modelo ng AI ang pinagsama-samang konteksto
4. **Pagbuo ng Tugon**: Gumagawa ang modelo ng mga output batay sa ibinigay na konteksto
5. **Pamamahala ng Estado**: Ina-update ng sistema ang panloob nitong estado batay sa interaksiyon

Itinatampok ng pananaw na ito ang pagiging dinamiko ng konteksto sa mga sistema ng AI at nagbubukas ng mahahalagang tanong tungkol sa pinakamahusay na paraan ng pamamahala ng impormasyon sa bawat yugto.

## Mga Umuusbong na Prinsipyo sa Context Engineering

Habang nahuhubog ang larangan ng context engineering, nagsisimula nang mabuo ang ilang paunang prinsipyo mula sa karanasan ng mga practitioner. Maaaring makatulong ang mga prinsipyong ito sa pagpili ng mga implementasyon ng MCP:

### Prinsipyo 1: Magbahagi ng may kaugnayan at awtorisadong konteksto

Panatilihing pare-pareho ang ebidensiyang kailangan para sa pagpapasya sa lahat ng component na
awtorisadong magpasya tungkol dito. Huwag ibahagi ang buong kasaysayan, mga kredensyal,
o pribadong dokumento para lamang maiwasan ang pagkakawatak-watak. Piliin ang may kaugnayang ebidensiya,
panatilihin ang pinagmulan nito, at ipatupad ang mga pahintulot ng bawat tatanggap.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Sa mga application ng MCP, ipasa ang tahasang mga pakete ng ebidensiya sa mga awtorisadong
hangganan. Hindi dapat manaig ang pagiging pare-pareho sa prinsipyo ng pinakamababang pribilehiyo.

### Prinsipyo 2: Kilalaning May Kaakibat na Di-tuwirang Pagpapasya ang mga Aksyon

May kaakibat na di-tuwirang pagpapasya ang bawat aksyong ginagawa ng modelo tungkol sa kung paano bibigyang-kahulugan ang konteksto. Kapag magkakaibang konteksto ang ginagamit ng maraming component, maaaring magkasalungat ang mga di-tuwirang pagpapasyang ito at humantong sa hindi magkakatugmang resulta.

May mahahalagang implikasyon ang prinsipyong ito para sa mga application ng MCP:
- Mas piliin ang sunod-sunod na pagproseso ng mga komplikadong gawain kaysa sabayang pagpapatakbo gamit ang magkakahiwalay na konteksto
- Ibigay sa bawat punto ng pagpapasya ang may kaugnayang impormasyong awtorisado itong basahin
- Panatilihin ang mga naunang pagpapasya at identifier ng pinagmulan nang hindi ipinapasa ang mga lihim

### Prinsipyo 3: Balansehin ang Lalim ng Konteksto at ang mga Limitasyon ng Window

Habang humahaba ang mga pag-uusap at proseso, kalaunan ay napupuno ang mga window ng konteksto. Sinusuri ng epektibong context engineering ang mga paraan upang mapangasiwaan ang tensiyon sa pagitan ng komprehensibong konteksto at mga teknikal na limitasyon.

Kabilang sa mga posibleng sinusuring paraan ang:
- Pag-compress ng konteksto nang pinananatili ang mahahalagang impormasyon habang binabawasan ang paggamit ng token
- Unti-unting pag-load ng konteksto batay sa kaugnayan nito sa kasalukuyang pangangailangan
- Pagbubuod ng mga naunang interaksiyon habang pinananatili ang mahahalagang pagpapasya at katotohanan

## Mga Hamon sa Konteksto at Disenyo ng Protocol ng MCP

Idinisenyo ang Model Context Protocol (MCP) na isinasaalang-alang ang mga natatanging hamon sa pamamahala ng konteksto. Makakatulong ang pag-unawa sa mga hamong ito upang maipaliwanag ang mahahalagang aspekto ng disenyo ng protocol ng MCP:


### Hamon 1: Mga Limitasyon ng Window ng Konteksto
May nakapirming laki ng window ng konteksto ang karamihan sa mga modelo ng AI, kaya limitado ang dami ng impormasyong mapoproseso ng mga ito nang sabay-sabay.

**Tugon sa Disenyo ng MCP:** 
- Sinusuportahan ng protocol ang nakabalangkas at resource-based na konteksto na mahusay na matutukoy bilang sanggunian
- Maaaring lagyan ng pahina ang mga resource at i-load nang paunti-unti

### Hamon 2: Pagtukoy sa Kaugnayan
Mahirap tukuyin kung aling impormasyon ang pinakamahalagang isama sa konteksto.

**Tugon sa Disenyo ng MCP:**
- Nagbibigay-daan ang mga flexible na tool sa dinamikong pagkuha ng impormasyon batay sa pangangailangan
- Nagbibigay-daan ang mga nakabalangkas na prompt sa pare-parehong pag-oorganisa ng konteksto

### Hamon 3: Pagpapatuloy ng Konteksto
Nangangailangan ng maingat na pagsubaybay sa konteksto ang pamamahala ng estado sa iba’t ibang interaksiyon.

**Tugon sa Disenyo ng MCP:**
- Walang implicit na sesyon ng protocol o kasaysayan ng pag-uusap
- Tahasan na ipinapasa ang estado ng application bilang mga argumento o awtorisadong handle
- Muling pag-awtorisa, pag-expire, at pagbawi kapag hinahanap ang nakaimbak na handle

### Hamon 4: Kontekstong Multimodal
Nangangailangan ng magkakaibang pangangasiwa ang iba’t ibang uri ng datos (teksto, mga larawan, nakabalangkas na datos) .

**Tugon sa Disenyo ng MCP:**
- Kayang pangasiwaan ng disenyo ng protocol ang iba’t ibang uri ng nilalaman
- Istandardisadong representasyon ng multimodal na impormasyon

### Hamon 5: Seguridad at Pagkapribado
Madalas maglaman ang konteksto ng sensitibong impormasyong kailangang protektahan.

**Tugon sa Disenyo ng MCP:**
- Malinaw na mga hangganan sa pagitan ng mga responsibilidad ng client at server
- Mga opsyon sa lokal na pagproseso upang mabawasan ang paglalantad ng datos

Nagbibigay ng batayan ang pag-unawa sa mga hamong ito at sa paraan ng pagtugon ng MCP sa mga ito para masuri ang mas advanced na mga teknik sa context engineering.

## Mga Umuusbong na Paraan sa Context Engineering

Habang umuunlad ang larangan ng context engineering, lumilitaw ang ilang kapana-panabik na paraan. Sumasalamin ang mga ito sa kasalukuyang pag-iisip sa halip na sa mga napatunayang pinakamahuhusay na gawain, at malamang na magbabago pa habang dumarami ang karanasan natin sa mga implementasyon ng MCP.

### 1. Sunod-sunod na Pagproseso sa Isang Thread

Di-gaya ng mga arkitekturang multi-agent na namamahagi ng konteksto, natutuklasan ng ilang practitioner na nagbubunga ng mas magkakatugmang resulta ang sunod-sunod na pagproseso sa iisang thread. Kaayon ito ng prinsipyong panatilihin ang pinag-isang konteksto.
Ipinapakita ng sumusunod na diagram ang isang gawaing dumaraan sa tatlong sunod-sunod na hakbang ng pagproseso
bago makagawa ng resulta.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Sa sunod-sunod na pagproseso, natatanggap ng bawat hakbang ang mga resulta ng naunang hakbang. Kung
mas maaasahan o mahusay ito kaysa sa sabayang pagproseso ay nakadepende sa gawain;
ihambing ang dalawang paraan gamit ang parehong hanay ng pagsusuri.

### 2. Paghahati-hati at Pagbibigay-priyoridad sa Konteksto

Paghahati ng malalaking konteksto sa mga bahaging madaling pamahalaan at pagbibigay-priyoridad sa pinakamahahalagang bahagi.

Magsimula sa gumaganang [server ng konteksto](../../../../05-AdvancedTopics/samples/advanced_server.py) at
[client](../../../../05-AdvancedTopics/samples/advanced_client.py). Naglalantad ang server ng katalogong pinapayagan at template ng resource ng dokumento; pinipili ng client ang isang dokumento at
nagpapasa ng tahasang handle sa pagitan ng mga tawag sa tool. Hindi nagpapatupad ang fixture ng paghahati-hati, pagraranggo, o pagbuo ng nilalaman.
.

Para sa mas malaking kalipunan ng dokumento, mag-awtorisa muna ng mga dokumento bago magranggo, hatiin ang mga ito sa
mga bahaging may hangganan, rangguhan batay sa query, at panatilihin ang mga identifier ng pinagmulan kapag
binubuo ang piniling konteksto. Sukatin ang recall at paggamit ng token batay sa isang
nakapirming hanay ng pagsusuri. Lohika ito ng pagkuha ng impormasyon sa application, hindi isang kakayahan ng MCP.
Ibahagi lamang ang may kaugnayan at awtorisadong konteksto, hindi ang bawat dokumentong
magagamit.

Mula sa `05-AdvancedTopics`, patakbuhin ang halimbawa:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Gumagamit ang fixture ng mga pampublikong lokal na dokumento; hindi ito kumukuha mula sa isang live na retrieval
index o sumusuri sa output ng modelo. Para hiwalay na masuri ang mga iyon, i-configure ang mga
provider at ihambing ang mga resulta sa isang dataset ng pagsusuri.

Suriin ang output para sa mga entry ng katalogo `security` at `weather`, kasunod
nito ang napiling dokumento tungkol sa lagay ng panahon at isang panimulang brief. Tumutukoy ang handle ng konteksto sa estadong hawak ng server; hindi ito kredensyal o sesyon ng protocol.
.
Kung hindi ma-import ng client ang `mcp`, i-activate ang environment mula sa
[pag-setup ng module](../README.md#run-and-validate) at patakbuhin itong muli.

Subukan ang pagsusuring ito: kung tungkol sa lagay ng panahon ang tanong, aling fixture ang dapat mong
piliin, at dapat mo bang ipadala ang buong katalogo bilang pribadong konteksto? Piliin
`weather` at ipadala lamang ang may kaugnayan at awtorisadong impormasyon. Gawa-gawa ang katalogo;
hindi pinatutunayan ng pagpili rito ang kalidad ng isang live na sistema ng pagkuha ng impormasyon.

### 3. Unti-unting Pag-load ng Konteksto

Unti-unting pag-load ng konteksto kapag kailangan, sa halip na sabay-sabay itong i-load lahat.
Sa sumusunod na diagram, nagpapadala ang isang application ng paunang kahilingan, nagtatanong ang server sa modelo gamit ang kaunting konteksto, at kung kinakailangan ay nagdaragdag ng konteksto bago
magbalik ng pinal na tugon sa user.
.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Nagsisimula ang unti-unting pag-load ng konteksto sa kaunting konteksto at pinalalawak lamang ito kung kinakailangan. Malaki ang maitutulong nito sa pagbawas ng paggamit ng token para sa mga simpleng query, habang napapanatili ang kakayahang pangasiwaan ang mga komplikadong tanong.

### 4. Pag-compress at Pagbubuod ng Konteksto

Pagbabawas sa laki ng konteksto habang pinananatili ang mahahalagang impormasyon.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Nakatuon ang pag-compress ng konteksto sa:
- Pag-aalis ng paulit-ulit na impormasyon
- Pagbubuod ng mahahabang nilalaman
- Pagkuha ng mahahalagang katotohanan at detalye
- Pagpapanatili ng mga kritikal na elemento ng konteksto
- Pag-optimize para sa matipid na paggamit ng token

Lalo itong kapaki-pakinabang para mapanatili ang mahahabang pag-uusap sa loob ng mga window ng konteksto o mahusay na maproseso ang malalaking dokumento. Gumagamit ang ilang practitioner ng mga espesyalisadong modelo para mismo sa pag-compress ng konteksto at pagbubuod ng kasaysayan ng pag-uusap.


## Mga Pagsasaalang-alang sa Pagsusuri ng Context Engineering

Habang sinusuri natin ang umuusbong na larangan ng context engineering, may ilang pagsasaalang-alang na dapat tandaan kapag nagtatrabaho sa mga implementasyon ng MCP. Hindi ito mga iniuutos na pinakamahuhusay na gawain, kundi mga larangang maaaring magdulot ng mga pagpapabuti sa partikular mong gamit.

### Isaalang-alang ang mga Layunin Mo sa Konteksto

Bago magpatupad ng mga komplikadong solusyon sa pamamahala ng konteksto, malinaw na ilahad kung ano ang nais mong makamit:
- Anong partikular na impormasyon ang kailangan ng modelo para magtagumpay?
- Aling impormasyon ang mahalaga at alin ang pandagdag lamang?
- Ano ang mga limitasyon mo sa performance (latency, mga limitasyon ng token, mga gastos)?

### Suriin ang mga Paraan ng Pag-aayos ng Konteksto sa mga Layer

May ilang practitioner na nagtatagumpay sa pag-aayos ng konteksto sa mga konseptuwal na layer:
- **Pangunahing Layer**: Mahahalagang impormasyong laging kailangan ng modelo
- **Layer para sa Sitwasyon**: Kontekstong partikular sa kasalukuyang interaksiyon
- **Pantulong na Layer**: Karagdagang impormasyong maaaring makatulong
- **Layer para sa Ibang Paraan**: Impormasyong kinukuha lamang kapag kailangan

### Siyasatin ang mga Estratehiya sa Pagkuha ng Impormasyon

Madalas nakadepende sa paraan ng pagkuha mo ng impormasyon ang bisa ng konteksto:
Ang embedding ay numerikong representasyong ginagamit upang ihambing ang pagkakahawig ng kahulugan.

- Semantikong paghahanap at mga embedding para makahanap ng impormasyong magkatulad ang konsepto
- Paghahanap batay sa keyword para sa mga partikular na detalye ng katotohanan
- Mga hybrid na paraang pinagsasama ang maraming pamamaraan ng pagkuha ng impormasyon
- Pag-filter ng metadata upang paliitin ang saklaw batay sa mga kategorya, petsa, o pinagmulan

### Mag-eksperimento sa Pagkakaugnay-ugnay ng Konteksto

Maaaring makaapekto sa pag-unawa ng modelo ang pagkakaayos at daloy ng konteksto:
- Pagsasama-sama ng magkakaugnay na impormasyon
- Paggamit ng pare-parehong pag-format at pag-oorganisa
- Pagpapanatili ng lohikal o kronolohikal na pagkakasunod-sunod kung naaangkop
- Pag-iwas sa magkasalungat na impormasyon

### Timbangin ang mga Kompromiso ng mga Arkitekturang Multi-Agent

Bagaman popular ang mga arkitekturang multi-agent sa maraming framework ng AI, nagdudulot ang mga ito ng malalaking hamon sa pamamahala ng konteksto:
- Maaaring magdulot ng hindi magkakatugmang pagpapasya sa iba’t ibang agent ang pagkakawatak-watak ng konteksto
- Maaaring lumikha ng mga salungatang mahirap lutasin ang sabayang pagproseso
- Maaaring mapawi ng gastos sa komunikasyon sa pagitan ng mga agent ang mga pakinabang sa performance
- Kailangan ang komplikadong pamamahala ng estado upang mapanatili ang pagkakaugnay-ugnay

Sa maraming pagkakataon, maaaring magbunga ng mas maaasahang resulta ang iisang agent na may komprehensibong pamamahala sa konteksto kaysa sa maraming espesyalisadong agent na may magkakahiwalay na konteksto.

### Bumuo ng mga Paraan ng Pagsusuri

Para patuloy na mapahusay ang context engineering, pag-isipan kung paano mo susukatin ang tagumpay:
- A/pagsubok na maghambing ng iba’t ibang pagkakaayos ng konteksto
- Pagsubaybay sa paggamit ng token at oras ng pagtugon
- Pagsubaybay sa kasiyahan ng user at mga rate ng pagkumpleto ng gawain
- Pagsusuri kung kailan at bakit pumapalya ang mga estratehiya sa konteksto

Aktibo pang sinasaliksik ang mga pagsasaalang-alang na ito sa larangan ng context engineering. Habang nahihinog ang larangan, malamang na lilitaw ang mas tiyak na mga padron at gawain.

## Pagsukat sa Bisa ng Konteksto: Isang Umuunlad na Balangkas

Habang umuusbong bilang konsepto ang context engineering, sinisimulan nang suriin ng mga practitioner kung paano masusukat ang bisa nito. Wala pang itinatag na balangkas, pero pinag-iisipan na ang iba’t ibang sukatan na maaaring gumabay sa gawain sa hinaharap.

### Mga Posibleng Dimensiyon ng Pagsukat


#### 1. Mga Pagsasaalang-alang sa Kahusayan ng Input

- **Ratio ng Konteksto sa Tugon**: Gaano karaming konteksto ang kailangan kaugnay ng laki ng tugon?
- **Paggamit ng Token**: Ilang porsiyento ng mga token sa ibinigay na konteksto ang tila nakaaapekto sa tugon?
- **Pagbawas ng Konteksto**: Gaano kaepektibo nating mapaiikli ang hilaw na impormasyon?

#### 2. Mga Pagsasaalang-alang sa Pagganap

- **Epekto sa Latency**: Paano naaapektuhan ng pamamahala ng konteksto ang oras ng pagtugon?
- **Pagtitipid sa Token**: Epektibo ba nating ino-optimize ang paggamit ng token?
- **Katumpakan ng Pagkuha**: Gaano kaangkop ang nakuhang impormasyon?
- **Paggamit ng mga Resource**: Anong mga computational resource ang kailangan?

#### 3. Mga Pagsasaalang-alang sa Kalidad

- **Kaugnayan ng Tugon**: Gaano kahusay sinasagot ng tugon ang tanong?
- **Katumpakan ng mga Katotohanan**: Pinahuhusay ba ng pamamahala ng konteksto ang katumpakan ng mga katotohanan?
- **Pagkakapare-pareho**: Magkakapare-pareho ba ang mga tugon sa magkakatulad na tanong?
- **Antas ng mga Guni-guning Sagot**: Nababawasan ba ng mas mahusay na konteksto ang mga guni-guning sagot ng modelo?

#### 4. Mga Pagsasaalang-alang sa Karanasan ng User

- **Dalas ng mga Follow-up**: Gaano kadalas nangangailangan ng paglilinaw ang mga user?
- **Pagkumpleto ng Gawain**: Matagumpay bang nakakamit ng mga user ang kanilang mga layunin?
- **Mga Palatandaan ng Kasiyahan**: Paano tinatasa ng mga user ang kanilang karanasan?

### Mga Paunang Paraan ng Pagsukat

Kapag nag-eeksperimento sa context engineering sa mga implementasyon ng MCP, isaalang-alang ang mga sumusunod na paunang paraan:

1. **Mga Paghahambing sa Baseline**: Magtakda ng baseline gamit ang mga simpleng paraan ng paghawak sa konteksto bago subukan ang mas sopistikadong mga pamamaraan

2. **Mga Paunti-unting Pagbabago**: Baguhin nang paisa-isa ang isang aspeto ng pamamahala ng konteksto upang matukoy ang mga epekto nito

3. **Pagtatasa na Nakasentro sa User**: Pagsamahin ang mga kwantitatibong sukatan at kwalitatibong feedback ng user

4. **Pagsusuri ng mga Pagkabigo**: Suriin ang mga pagkakataong pumalya ang mga estratehiya sa konteksto upang matukoy ang mga posibleng pagpapahusay

5. **Pagtatasa sa Maraming Dimensyon**: Isaalang-alang ang mga kompromiso sa pagitan ng kahusayan, kalidad, at karanasan ng user

Naaayon ang ganitong eksperimental at maraming anggulong paraan ng pagsukat sa umuusbong na katangian ng context engineering.

## Mga Pangwakas na Kaisipan

Umuusbong na larangan ng paggalugad ang context engineering, at maaaring maging sentro ito ng mga epektibong aplikasyon ng MCP. Sa maingat na pagsasaalang-alang sa daloy ng impormasyon sa iyong sistema, maaari kang lumikha ng mga karanasan sa AI na mas episyente, tumpak, at kapaki-pakinabang sa mga user.

Ang mga teknik at paraang inilalarawan sa modyul na ito ay mga paunang ideya lamang sa larangang ito, hindi mga napatunayang kasanayan. Maaaring maging mas malinaw na disiplina ang context engineering habang umuunlad ang mga kakayahan ng AI at lumalalim ang ating pag-unawa. Sa ngayon, tila pinakamainam ang pag-eeksperimento kasabay ng maingat na pagsukat.

## Mga Posibleng Direksiyon sa Hinaharap

Nasa mga unang yugto pa lamang ang larangan ng context engineering, ngunit may ilang direksiyong nangangako nang umuusbong:

- Maaaring magkaroon ng malaking epekto sa performance ng modelo, kahusayan, karanasan ng user, at pagiging maaasahan ang mga prinsipyo ng context engineering
- Maaaring makahigit sa mga arkitekturang multi-agent ang mga paraang gumagamit ng iisang thread at komprehensibong pamamahala ng konteksto sa maraming gamit
- Maaaring maging karaniwang bahagi ng mga pipeline ng AI ang mga espesyalisadong modelo para sa pagkompres ng konteksto
- Malamang na magtutulak ng inobasyon sa paghawak ng konteksto ang tensiyon sa pagitan ng pagiging kumpleto ng konteksto at mga limitasyon sa token
- Habang nagiging mas mahusay ang mga modelo sa mahusay at tulad-taong pakikipag-usap, maaaring maging mas praktikal ang tunay na kolaborasyong multi-agent
- Maaaring umunlad ang mga implementasyon ng MCP upang gawing pamantayan ang mga padron ng pamamahala ng kontekstong mabubuo mula sa kasalukuyang pag-eeksperimento

Inilalarawan ng sumusunod na diagram ang isang siklo: humahantong ang paggalugad sa mga umuusbong na
padron; ang pagpapatibay, sa mga napatunayang kasanayan; ang aplikasyon, sa mga bagong hamon;
at ang inobasyon, pabalik sa paggalugad.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Mga Mapagkukunan

### Mga Opisyal na Mapagkukunan ng MCP
- [Website ng Model Context Protocol](https://modelcontextprotocol.io/)
- [Espesipikasyon ng Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentasyon ng MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visual na tool sa pagsubok para sa mga server ng MCP

### Mga Artikulo tungkol sa Context Engineering
- [Huwag Gumawa ng Multi-Agent: Mga Prinsipyo ng Context Engineering](https://cognition.ai/blog/dont-build-multi-agents) - Mga pananaw ni Walden Yan tungkol sa mga prinsipyo ng context engineering
- [Praktikal na Gabay sa Pagbuo ng mga Agent](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Gabay ng OpenAI sa epektibong disenyo ng agent
- [Pagbuo ng mga Epektibong Agent](https://www.anthropic.com/engineering/building-effective-agents) - Paraan ng Anthropic sa pagbuo ng agent

### Kaugnay na Pananaliksik
- [Dynamic Retrieval Augmentation for Large Language Models](https://arxiv.org/abs/2310.01487) - Pananaliksik sa mga dinamikong paraan ng retrieval
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) - Mahalagang pananaliksik tungkol sa mga padron ng pagproseso ng konteksto
- [Hierarchical Text-Conditioned Image Generation with CLIP Latents](https://arxiv.org/abs/2204.06125) - Papel ng DALL-E 2 na may mga pananaw tungkol sa pagsasaayos ng konteksto
- [Exploring the Role of Context in Large Language Model Architectures](https://aclanthology.org/2023.findings-emnlp.124/) - Kamakailang pananaliksik tungkol sa paghawak ng konteksto
- [Multi-Agent Collaboration: A Survey](https://arxiv.org/abs/2304.03442) - Pananaliksik tungkol sa mga sistemang multi-agent at mga hamon ng mga ito

### Karagdagang Mapagkukunan
- [Pamahalaan ang kasaysayan ng pag-uusap at mga window ng konteksto](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dinamikong pagpili ng komunidad](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentasyon ng Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit para sa Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Ano ang susunod 

**Nakaraan:** [Integrasyon ng Foundry agent](../mcp-foundry-agent-integration/README.md) ·
**Susunod:** [Pasadyang transportasyon ng MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->