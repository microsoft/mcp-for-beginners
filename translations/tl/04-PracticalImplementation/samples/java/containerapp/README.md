# Calculator para sa kaligtasan ng nilalaman

Nilalayon ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 at
LangChain4j 1.24.1. Tahasang pinipili ng MCP client ang `2026-07-28`, nang walang
fallback sa legacy.

Isa itong advanced na opsyonal na bahagi ng
[aralin sa praktikal na implementasyon](../../../README.md), na tinatayang aabot ng 60–120
minuto, hindi kasama ang pag-setup, pag-download at paglalaan ng cloud resources. Dapat ay
komportable ka sa Java, pagpapatakbo ng HTTP MCP server at paggamit ng mga environment variable.
Hindi nangangailangan ng Azure resources ang mga offline na pagsubok; nangangailangan naman ang web exercise ng Microsoft
Foundry model deployment, Azure Content Safety resource at tumatakbong
calculator server. Maaaring may singil ang mga cloud service.

Susubaybayan mo ang isang prompt habang dumaraan ito sa pagsusuri, isang modelo at isang calculator tool, at
tutukuyin kung aling mga pagsusuri ang hindi kapalit ng authentication o authorization.
Isang Java library ang LangChain4j na nag-uugnay sa modelo at sa MCP client. Ang
endpoint ay ang address na ginagamit ng application para kumonekta sa isang serbisyo. Ang model
deployment ay isang modelong ginawang available sa isang service endpoint.

## Arkitektura ng system

Ipinapakita ng proyektong ito ang isang web application na nagsusuri ng kaligtasan ng nilalaman bago ipasa ang mga prompt ng user sa isang calculator service sa pamamagitan ng Model Context Protocol (MCP).

![Sequence diagram na nagpapakita ng pagsusuri sa prompt, mga tawag sa calculator at pagsusuri sa tugon.](../../../../../../translated_images/tl/plant.b079fed84e945b7c.webp)

Hindi kumpleto ang hakbang na “Ipakita ang babala” sa diagram para sa isang hindi ligtas na tugon:
kasama rin sa ipinapakitang pagsusuri sa kaligtasan ang tekstong tinukoy bilang mapanganib.

### Paano ito gumagana

1. **Input ng user**: Naglalagay ang user ng prompt para sa pagkalkula sa web interface
2. **Pagsusuri sa Kaligtasan ng Nilalaman (ng input)**: Sinusuri ang prompt ng Azure Content Safety API
3. **Pagpapasya sa Kaligtasan (ng input)**:
   - Kung ligtas ang nilalaman (ang antas ng kalubhaan ay < 2 sa lahat ng kategorya), ipagpapatuloy ito sa calculator
   - Kung matukoy na posibleng mapanganib ang nilalaman, ititigil ang proseso at magbabalik ng babala
4. **Pagsasama sa Calculator**: Pinoproseso ang ligtas na nilalaman ng LangChain4j, na nakikipag-ugnayan sa MCP calculator server
5. **Pagsusuri sa Kaligtasan ng Nilalaman (ng output)**: Sinusuri ng Azure Content Safety API ang tugon ng bot
6. **Pagpapasya sa Kaligtasan (ng output)**:
   - Kung ligtas ang tugon ng bot, ipapakita ito sa user
   - Kung matukoy na posibleng mapanganib ang tugon ng bot, ang field ng tugon
     ay nagpapakita ng babala, ngunit kasama pa rin sa ipinapakitang pagsusuri sa kaligtasan ang
     tekstong tinukoy bilang mapanganib
7. **Tugon**: Mga resulta (kung ligtas) ay ipinapakita sa user kasama ng dalawang pagsusuri sa kaligtasan

## Gamitin ang Model Context Protocol kasama ng mga calculator service

Ipinapakita ng proyektong ito kung paano gamitin ang Model Context Protocol (MCP) para tumawag sa mga calculator service ng MCP mula sa LangChain4j. Gumagamit ang implementasyon ng lokal na MCP server na tumatakbo sa port 8080 para magbigay ng mga operasyon ng calculator.

### I-set up ang Azure Content Safety

Bago gamitin ang mga feature para sa kaligtasan ng nilalaman, kailangan mong gumawa ng Azure Content Safety service resource:

1. Mag-sign in sa [Azure Portal](https://portal.azure.com)
2. I-click ang “Create a resource” at hanapin ang “Content Safety”
3. Piliin ang “Content Safety” at i-click ang “Create”
4. Maglagay ng natatanging pangalan para sa resource mo
5. Piliin ang subscription at resource group mo (o gumawa ng bago)
6. Pumili ng sinusuportahang rehiyon (tingnan ang [Availability ng rehiyon](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) para sa mga detalye)
7. Pumili ng naaangkop na pricing tier
8. I-click ang “Create” para i-deploy ang resource
9. Kapag kumpleto na ang deployment, i-click ang “Go to resource”
10. Sa kaliwang pane, sa ilalim ng “Resource Management,” piliin ang “Keys and Endpoint”
11. Kopyahin ang alinman sa mga key at ang endpoint URL para gamitin sa susunod na hakbang

### I-configure ang mga environment variable

Itakda ang Microsoft Foundry model endpoint, API key at dati mo nang
deployment name sa terminal kung saan mo sisimulan ang app. Para sa sumusunod na
halimbawa, PowerShell ang ginagamit; palitan ang mga placeholder sa lokal mong kapaligiran at huwag kailanman mag-commit ng mga key:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Sa POSIX shell, gamitin ang `export` sa halip:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Para sa mga feature para sa kaligtasan ng nilalaman, itakda ang:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Kailangan ng application ng mga wastong kredensyal. Kapag nawawala ang mga setting ng Content Safety,
ginagamit ang mga placeholder value, na hindi nagpapatunay ng pagkakakilanlan; kapag wala ang
model endpoint, hindi rin magsisimula ang application. Huwag mag-paste ng mga lihim sa mga prompt o
magbahagi ng terminal output na naglalaman ng mga ito.

### Simulan ang calculator MCP server

Sa hiwalay na terminal, sundin ang mga
[tagubilin para sa Java calculator server](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
para buuin at patakbuhin ang server sa localhost:8080. Panatilihin itong tumatakbo habang ginagamit
mo ang app. Kumokonekta ang client sa `http://127.0.0.1:8080/mcp` sa pamamagitan ng Streamable
HTTP.

## Paglalarawan ng proyekto

Ipinapakita ng proyektong ito ang pagsasama ng Model Context Protocol (MCP) at LangChain4j para tumawag sa mga calculator service. Kabilang sa mga pangunahing feature ang:

- Paggamit ng MCP para kumonekta sa isang calculator service para sa mga pangunahing operasyong pangmatematika
- Dalawang antas na pagsusuri sa kaligtasan ng nilalaman sa mga prompt ng user at tugon ng bot
- Pagsasama sa isang naka-deploy na Microsoft Foundry model sa pamamagitan ng LangChain4j
- Paggamit ng Streamable HTTP transport para sa MCP (LangChain4j `StreamableHttpMcpTransport`)
- Ginawa gamit ang Java 25 LTS, Spring Boot 4.1.2 at LangChain4j 1.24.1

## Bumuo at magsagawa ng mga pagsubok

```powershell
mvn clean verify
```

Patakbuhin ito mula sa `04-PracticalImplementation/samples/java/containerapp` at
asahan ang `BUILD SUCCESS`mula sa Maven. Kung hindi makita ang Maven o Java, tingnan ang
mga naka-install na bersyon at ang terminal `PATH`; kung mabigo ang pag-download ng mga dependency, tingnan ang
koneksyon sa registry at subukang muli pagkatapos masuri ang error.

Nagsisimula ang mga offline na pagsubok ng lokal na test server at sinusuri kung nakakadiskubre,
nakakapaglilista at nakakatawag ng mga tool ang MCP client gamit ang kinakailangang bersyon at mga HTTP header.
Pinapalitan naman ng ibang mga pagsubok ang mga serbisyo ng model at Content Safety ng mga test double,
para masuri nila ang pag-screen sa input at output nang hindi gumagamit ng Azure. Nakatakda ang
listahan ng mga calculator tool; hindi tumatanggap ang client ng mga pagbabago sa listahan ng tool.

Ang Microsoft Entra ID ay serbisyo ng Microsoft para sa pamamahala ng pagkakakilanlan at access.
Nangangailangan ng magkakahiwalay na kredensyal ang aktuwal na paggamit ng Content Safety, mga tawag sa Microsoft Foundry model, Entra ID at Azure
deployment, at dapat suriin nang magkakahiwalay ang mga ito.
Bilang default, nakikinig ang web application sa `127.0.0.1` ; suriin ang authentication at mga proteksiyong
HTTP bago ito ilantad sa labas ng iyong makina.

## Pagsasama sa Content Safety

Sinusuri ng proyekto ang mga input ng user at tugon ng system:

1. **Pagsusuri ng Input**: Sinusuri ang lahat ng prompt ng user para sa mapaminsalang nilalaman gaya ng mapoot na pananalita, karahasan, pananakit sa sarili at seksuwal na nilalaman bago iproseso.

2. **Pagsusuri ng Output**: Sinusuri ng system ang mga nabuong tugon gamit ang
   parehong mga filter para sa kaligtasan ng nilalaman. Ipinapakita sa pagsusuri ang tekstong sinuri,
   kasama ang mga tugong tinukoy bilang mapanganib.

Nakababawas ng panganib ang pagsusuri, ngunit hindi nito ginagarantiya na matutukoy ang lahat ng mapaminsalang nilalaman.
Suriin ang mga kategorya at threshold ng serbisyo para sa iyong sitwasyon ng paggamit.

## Web client

May madaling gamiting web interface ang application na nagbibigay-daan sa mga user na makipag-ugnayan sa Content Safety Calculator system:

### Mga feature ng web interface

- Simple at madaling gamiting form para maglagay ng mga prompt para sa pagkalkula
- Dalawang antas na pagpapatunay sa kaligtasan ng nilalaman (ng input at output)
- Agarang feedback tungkol sa kaligtasan ng prompt at tugon
- Mga indicator ng kaligtasan na may magkakaibang kulay para madaling maunawaan
- Malinis at responsive na disenyo na gumagana sa iba't ibang device
- Mga halimbawang ligtas na prompt bilang gabay sa mga user

### Gamitin ang web client

1. Simulan ang application:
   ```sh
   mvn spring-boot:run
   ```

2. Buksan ang browser mo at pumunta sa `http://localhost:8087`

3. Maglagay ng prompt para sa pagkalkula sa ibinigay na text area (hal., “Kalkulahin ang suma ng 24.5 at 17.3”)

4. I-click ang “Submit” para iproseso ang kahilingan mo

5. Tingnan ang mga resulta, na kinabibilangan ng:
   - Pagsusuri sa kaligtasan ng nilalaman ng prompt mo
   - Ang kinuwentang resulta (kung ligtas ang prompt)
   - Pagsusuri sa kaligtasan ng nilalaman ng tugon ng bot
   - Anumang babala tungkol sa kaligtasan kung natukoy na mapanganib ang input o output

Para sa halimbawa sa itaas, dapat magpakita ang matagumpay na tugon ng resultang `41.8`
at ng dalawang pagsusuri sa kaligtasan. Maaaring mag-iba ang pagkakalahad ng modelo. Kung mabigo ang pagsisimula,
tingnan ang mga environment variable at tiyaking nakikinig ang calculator sa
port 8080. Kung mabigo ang pagsusuri o mga tawag sa model, tingnan ang kaugnay na endpoint,
deployment, kredensyal at access sa serbisyo; huwag ilathala ang mga kredensyal kapag
nagbabahagi ng mga error. Pindutin ang Ctrl+C sa bawat terminal para ihinto ang dalawang lokal na proseso.
Tanggalin kapag tapos na ang anumang cloud resource na ginawa para lamang sa pagsasanay na ito.

## Suriin at magpatuloy

**Suriin:** Nangangahulugan ba na ligtas ang nabuong tugon kapag pumasa sa pagsusuri ang input
o na awtorisadong tumawag ng tool ang user? Hindi. Hiwalay na sinusuri ng app ang
tugon, at hindi nagbibigay ng pahintulot o garantiya ng kaligtasan ang pagsusuri.
kaligtasan.

Sinusuri ng app ang prompt, tinatawag ang model at calculator para sa tinanggap na input,
at sinusuri ang tugon. Lokal na demonstrasyon ang halimbawang ito, hindi isang
panseguridad na hangganan para sa production.
Bumalik sa [pagsasanay ng aralin](../../../README.md#exercise) o magpatuloy sa
[mga pinakamahuhusay na gawain](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->