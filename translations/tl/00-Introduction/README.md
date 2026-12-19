# Panimula sa Model Context Protocol (MCP)

[![Opsyonal na video: panimula sa Model Context Protocol](../../../translated_images/tl/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Opsyonal ang video; nasa nakasulat na araling ito ang impormasyong kailangan mo.
May mga awtomatikong caption sa Ingles ang video, pero hindi pa
na-verify ang katumpakan ng mga ito. Maaaring inilalarawan nito ang mas naunang rebisyon ng protocol.

Nakabatay ang araling ito sa [detalye ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Maaaring kailanganing maghanap ng dokumento o magkalkula ng resulta ang isang AI assistant bago
sumagot. Paano makakakonekta ang application nito sa mga kakayahang ito nang hindi
gumagawa ng magkakaibang integration para sa bawat isa? Nagbibigay ang MCP ng iisang paraan para
makipag-ugnayan ang application sa software na nag-aalok ng mga ito.

**Tinatayang tagal:** 20–40 minuto para sa mga konsepto, hindi kasama ang paghahanda. Hindi
kailangan ng pag-install, account, API key, o karanasan sa programming para mabasa
ang aralin o makumpleto ang pagsasanay sa pag-iisip. Makakatulong ang pamilyaridad sa isang AI assistant,
pero hindi ito kinakailangan. Aabutin ng karagdagang 45–90 minuto ang opsyonal na lokal na pagsasanay sa dulo,
hindi kasama ang pag-download ng mga package.

## Mga layunin sa pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Ipaliwanag kung ano ang pinag-uugnay ng MCP at kung bakit nakakatulong ang iisang protocol.
- Tukuyin ang host, client, server, at model sa isang simpleng interaksyon.
- Ihiwalay ang mga tool, resource, at prompt.
- Ilarawan kung saan pumapasok ang mga pahintulot at pag-apruba ng user sa isang kahilingan sa tool.

## Ano ang Model Context Protocol?

Ang **Model Context Protocol (MCP)** ay isang **bukas na protocol** na ginagamit ng mga AI
application para kumonekta sa data at mga operasyon. Ang **protocol** ay isang hanay ng mga panuntunan
para sa pagpapalitan ng mga mensahe. Ang **large language model (LLM)** ay isang modelong sinanay
para umunawa at bumuo ng wika. Ang **tool** ay isang operasyong maaaring hilingin ng isang application,
gaya ng paghahanap o pagkalkula. Ang MCP **server** ay isang programang
nag-aalok ng mga tool o data. Ang MCP **client** ay bahagi ng application na
nagpapadala ng mga kahilingan sa isang server. Ang application programming interface (API) ay isang
paraan para makahiling ang software ng mga kakayahan ng ibang bahagi. Maaaring
magmungkahi ng aksyon ang isang LLM, pero ang application ang nagpapasya kung gagawin ito at kung anong
mga resulta ang ibabahagi sa model.

---

## Bakit mahalaga ang iisang protocol

Habang dumarami ang mga AI application, mapapadali ng iisang protocol ang
pagbuo, pagbabago, at muling paggamit ng mga integration. Nakakatulong ang MCP sa pamamagitan ng:

- Pagbibigay ng iisang interface sa pagitan ng mga application client at server
- Pagbabawas sa mga marurupok at minsanang pasadyang solusyon
- Paggawang magamit muli ang mga compatible na server sa iba't ibang host application

Sundan ang
[opisyal na repository ng MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
para sa mga pagbabago sa protocol at pamamahala rito. Hindi ginagarantiyahan ng pagiging bukas na protocol
na sinusuportahan ng bawat implementasyon ang parehong rebisyon o mga opsyonal na feature.

## Paano binabawasan ng MCP ang paulit-ulit na gawain sa integration

Kung walang iisang protocol, maaaring mangailangan ang isang application ng hiwalay na integration
para sa bawat tool o pinagmumulan ng data. Pinapalitan ng MCP ang bahagi ng paulit-ulit na gawaing iyon ng
mga karaniwang mensahe. Kailangan pa rin ng bawat server ng sarili nitong integration sa serbisyong
inilalantad nito, at mahalaga pa rin ang compatibility at maintenance.

### Mga pakinabang ng iisang protocol

| Pakinabang | Paglalarawan |
| --- | --- |
| Compatibility | Iisang paraan para makipag-ugnayan ang magkakaibang application |
| Pagkakapare-pareho | Mga karaniwang format ng mensahe |
| Muling paggamit | Maaaring ibahagi ang mga server sa mga host na may pahintulot na gamitin ang mga ito |
| Bilis ng pag-develop | Binabawasan ng mga pinagsasaluhang library ang paulit-ulit na gawain sa integration |

---

## Arkitektura ng MCP

Gumagamit ang MCP ng **client-server na modelo**, kung saan:

- **Mga MCP host** ay mga application, gaya ng code editor o assistant, na namamahala sa
  access ng model, interaksyon ng user, at mga pahintulot. Maaaring gumamit ang host ng lokal na model
  o malayuang provider ng model.
- **Mga MCP client** ay mga bahagi ng protocol sa loob ng host na nagpapadala ng mga kahilingan sa
  mga MCP server.
- **Mga MCP server** ay nag-aalok ng mga tool, resource, prompt, at iba pang feature ng protocol.

### Mga maaaring ialok ng server

- **Mga resource** – Data na mababasa ng client, gaya ng isang dokumento.
- **Mga prompt** – Mga template ng mensahe na magagamit muli upang tulungan ang mga user o application
  na gabayan ang isang model.
- **Mga tool** – Mga operasyong maaaring hilingin ng client, gaya ng paghahanap o pagkalkula.

Hindi kailangan para sa pagsasanay ang mga sumusunod na opsyonal na detalye ng protocol:

- **Karagdagang input** – Kung kailangan ng server ng higit pang impormasyon para matapos ang isang
  operasyon, maaari nitong hilingin sa host na kunin ang impormasyong iyon. Maaaring magtanong ang host
  sa user, tingnan ang mga panuntunan nito, at magpadala ng bagong kahilingan kasama ang inaprubahang sagot.
- **Sampling** – Isang lumang feature na nagpapahintulot sa server na hilingin sa host na gamitin ang
  model nito. Hindi na inirerekomenda ang Sampling (para sa mga bagong
  implementasyon) sa MCP `2026-07-28`. Hindi dapat gamitin ng mga bagong server ang Sampling.
  Maaaring gumamit ang server na nangangailangan ng model ng hiwalay at inaprubahang koneksyon sa isang
  serbisyong nagbibigay ng model. Hindi nagpapatakbo ng mga model ang MCP.
- **Mga root** – Isang lumang feature para magbahagi ng mga lokasyon sa filesystem sa isang server.
  Hindi na inirerekomenda ang Roots (para sa mga bagong implementasyon) sa MCP
  `2026-07-28`. Gumamit na lang ng mga input ng tool, identifier ng resource, o pinagkakatiwalaang
  configuration ng server.

### Paano dumadaloy ang mga mensahe

Tinutukoy ng MCP kapwa ang mga mensahe at kung paano dumadaloy ang mga ito:

- **Mga mensahe**: Gumagamit ang MCP ng JSON-RPC 2.0, isang karaniwang paraan para magpadala ang software ng
  mga kahilingan at tugon.
- **Transport**: Karaniwang input at output (stdio) ang nagpapahintulot sa host na makipag-ugnayan
  sa isang lokal na programa. Kumokonekta ang Streamable HTTP sa isang server sa pamamagitan ng HTTP; maaaring
  tumakbo ang server sa parehong computer o sa ibang computer. Maaari itong gumamit ng mga event na ipinapadala ng server
  mga event (SSE) upang magpadala ng tugon nang paisa-isang bahagi kapag handa na ang mga ito. Hindi na inirerekomenda ang mas lumang HTTP+SSE
  transport (para sa mga bagong implementasyon).

Hindi mo kailangang isaulo ang mga detalye ng mensahe sa ngayon. Sa MCP `2026-07-28`, bawat
kahilingan ay naglalaman ng mga detalye ng protocol at client sa metadata (karagdagang
impormasyong ikinakabit sa kahilingan). Maaaring ipaalam ng server sa client kung aling
mga feature ang sinusuportahan nito. Kung hindi magkatugma ang mga bersyon ng protocol nila, magbabalik ng error ang server. Ang application pa rin ang may pananagutan sa pagsubaybay sa sarili nitong
estado at pagpapasya kung sino ang maaaring magsagawa ng bawat aksyon.
Estado at pagpapasya kung sino ang maaaring magsagawa ng bawat aksyon.

---

## Paano gumagana ang isang kahilingan sa MCP

Halimbawa, maaaring gumamit ang isang assistant ng calculator server para sagutin ang isang tanong:

1. Nagtatanong ang user sa host. Sinusuri ng host kung anong mga feature ang iniaalok ng server
   at inililista ang mga available na tool sa pamamagitan ng MCP client nito.
2. Tumatanggap ang model ng pinahihintulutang konteksto at mga paglalarawan ng tool, at maaari itong magmungkahi
   ng pagtawag sa isang tool.
3. Sinusuri ng host ang mga panuntunan nito para sa mga pinapahintulutang aksyon, kumukuha ng anumang kinakailangang pag-apruba,
   at ipinapadala ang tawag sa pamamagitan ng client. Hiwalay ding sinusuri ng server
   kung pinapahintulutan ang kahilingan.
4. Isinasagawa ng server ang operasyon at ibinabalik ang resulta sa host. Maaaring ibahagi ito ng
   host sa model, at pagkatapos ay ipakita ang sagot sa user.

Ipinapakita rin ng sumusunod na diagram ang isang opsyonal na pangalawang server. Hiwalay na
nakikipag-ugnayan ang host sa model nito, bukod sa pakikipag-ugnayan nito sa mga MCP client.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Paglalarawan ng larawan:** Hiwalay na nakikipag-usap ang application sa AI model. Gumagamit ito ng
isang MCP client para makipag-usap sa lokal na calculator server at ng isa pang MCP client
para makipag-usap sa malayuang search server. Nagpapadala ang user ng tanong sa application
at natatanggap ang sagot nito.

## Bumuo ng server sa susunod

Nagbibigay-daan ang mga MCP server sa mga AI application na gumamit ng mas maraming tool at data.

Pagkatapos ng aralin tungkol sa mga pangunahing konsepto, gagabayan ka ng mga araling panimula sa
pagbuo ng server at client. Ang software development kit (SDK) ay nagbibigay ng
mga library at halimbawa para magamit ang MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Ang [aralin sa unang server](../03-GettingStarted/01-first-server/README.md) ang
praktikal na panimulang hakbang pagkatapos ng mga pangunahing konsepto. Ang
[mga praktikal na implementasyon](../04-PracticalImplementation/README.md) ay
opsyonal na sanggunian sa susunod. Sundin ang mga tagubilin sa paghahanda at compatibility ng bawat aralin; hindi ginagarantiyahan ng bersyon ng SDK lamang ang compatibility ng protocol.
Sundin ang mga tagubilin sa paghahanda at compatibility ng bawat aralin; hindi ginagarantiyahan ng bersyon ng SDK lamang ang compatibility ng protocol.

## Mga halimbawang gamit ng MCP

Nagbibigay-daan ang MCP sa mga AI application na gumamit ng iba't ibang tool at data:

| Application | Paglalarawan |
| --- | --- |
| Impormasyon sa negosyo | Maghanap ng impormasyon sa mga aprubadong sistema ng negosyo |
| Mga gawaing may maraming hakbang | Pagsamahin ang mga pinapahintulutang tool para matapos ang isang gawain |
| Mga app para sa teksto, larawan, at audio | Gumamit ng mga sinusuportahang uri ng content |
| Kasalukuyang data | Kumuha ng pinakabagong impormasyon mula sa pinagmumulan ng data |

### Isang pinagsasaluhang interface, hindi API ng model

Kapaki-pakinabang ang paghahambing sa USB-C para maunawaan ang isang pinagsasaluhang interface, pero
may mga limitasyon ito. Isinasa-standardize ng MCP ang komunikasyon sa pagitan ng mga application client at server,
hindi kung paano bumubuo ng sagot ang isang language model o kung paano gumagana ang bawat serbisyo. Kailangan pa rin ng server ng
code para kumonekta sa pinagmumulan ng data nito, at kailangan pa rin ng host na
kumonekta sa isang language model, suriin ang mga pahintulot nito, at suportahan ang parehong bersyon ng MCP
gaya ng mga server nito.

Maaaring mag-alok ang isang server ng maraming tool. Bawat tool ay may pangalan, paglalarawan, at
schema ng input (paglalarawan ng impormasyong inaasahan nito). Maaaring
ilista ng isang compatible na client ang mga tool at hilingin sa server na patakbuhin ang isa sa mga ito. Isang
operasyon ang tool na iniaalok ng server, hindi ibang tawag sa server.

### Access sa impormasyon

Maaari ring magbigay ng impormasyon ang isang server sa isang application. Halimbawa, maaaring
magpahintulot ang isang server sa application na maghanap ng mga dokumento sa aklatan ng isang kumpanya. Maaaring mag-alok ang isa pang
server ng mga tool para magpadala ng email o mag-update ng mga rekord. Maaaring magbasa ang client ng isang
dokumento bilang resource o magpasagawa sa server ng tool sa paghahanap; magkaibang feature ang mga resource at
tool.

Kapag naihanda na ang isang server at naaprubahan para gamitin, maaaring alamin ng host kung aling
mga feature ang iniaalok nito at ilista ang mga pinapahintulutang tool o resource sa pamamagitan ng karaniwang
format. Maaaring kailanganin pa rin ang configuration, mga detalye sa pag-sign in, pag-apruba ng user, o sinusuportahang model.
Hindi pinagkakatiwalaang data ang mga ibinalik na paglalarawan at content, at hindi pahintulot ang mga ito na balewalain
ang mga panuntunan ng host.

Ipinapakita ng sumusunod na diagram ang isang application na gumagamit ng dalawang server para sa magkaibang
impormasyon at operasyon.

### Halimbawa: application na may dalawang server

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Paglalarawan ng larawan:** Nagtatanong ang user sa application. Gumagamit ang application
ng koneksyon sa model para sa AI model at ng magkakahiwalay na MCP client para sa dalawang
server. Maaaring magbigay ang bawat server ng impormasyon at mga tool. Kinokontrol ng application
kung aling mga resulta ang ibabahagi sa model.

Pinagsasama ng host ang mga pinapahintulutang tool at data mula sa maraming server. Hindi awtomatikong
ikinokonekta ng MCP ang mga server sa isa't isa. Maaari ring gumamit ang isang server ng MCP
client para kumonekta sa isa pang server, pero nangangailangan iyon ng hiwalay na paghahanda,
mga detalye sa pag-sign in, pahintulot, at pagsusuring panseguridad.

Hindi pinagsasama ng pagsasama-sama ng mga server ang kani-kanilang pahintulot. Bigyan lang ang bawat koneksyon ng access na kailangan nito. Huwag kailanman ipasa ang access token ng isang serbisyo
isang kredensyal na (nagpapatunay ng access
sa) ibang serbisyo.

### Opsyonal: karagdagang input habang tumatawag ng tool

Pinalalawak ng opsyonal na halimbawang ito ang feature na karagdagang input sa itaas. Kung
hindi matapos ng server ang isang operasyon nang walang higit pang impormasyon, hihilingin nito ito sa host.
Nagpapasya ang host kung magtatanong ito sa user at kung pinapahintulutan ang sagot.
Pagkatapos, nagpapadala ang host ng bagong kahilingan sa server. Ibinabalik ng server
ang resulta sa host, na nagpapasya kung anong impormasyon ang ibabahagi sa model.

## Mga praktikal na pakinabang at limitasyon

Makakatulong ang MCP sa isang application na:

- **Makahanap ng kasalukuyang impormasyon**: Makakagamit ang mga model ng impormasyong mula sa pinagmumulan sa labas ng
  data na ginamit sa pagsasanay sa mga ito.
- **Gumamit ng mga espesyalisadong operasyon**: Maaaring hilingin ng mga model sa mga tool na gawin ang mga gawaing hindi nila
  kayang gawin nang mag-isa.
- **Gumamit ng karagdagang konteksto**: Makakatulong ang nakuhang impormasyon sa pagsagot sa tanong,
  pero maaaring hindi ito kumpleto, mali, o mapaminsala kaya kailangan itong suriin.
- **Kontrolin ang ibinabahaging data**: Maaaring limitahan ng host kung anong data ang makakarating sa isang model.
  Hindi ginagarantiyahan ng MCP lamang ang privacy o pinipigilan ang sensitibong data na mapunta sa
  mga prompt, log, o resulta ng tool

## Opsyonal na pagsasanay: magpatakbo ng lokal na calculator server

Hindi nangangailangan ng software ang pagsasanay sa pag-iisip sa ibaba. Kung gusto mong makita kung paano
nakikipag-ugnayan ang isang MCP client sa isang totoong server, patakbuhin ang Python calculator
test ng repository. Sinisimulan ng test ang server bilang lokal na proseso, sinusuri ang suporta nito sa
protocol, at tinatawag ang mga calculator tool nito sa pamamagitan ng karaniwang input at output
(stdio). Hindi ito tumatawag sa cloud service o nangangailangan ng API key. Nasa
loob ng
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Mga kinakailangan:** Lokal na kopya ng repository na ito, CPython 3.13.17, at
koneksyon sa internet para mag-download ng mga package. I-download at i-extract ang repository,
o gumamit ng dati nang checkout. Sa mga command na ito, ang root ng repository ay ang
folder na naglalaman ng `03-GettingStarted`; magsimula roon. Naka-pin sa halimbawang ito ang Python
MCP SDK sa bersyong 2.3.0. Lumilikha ang mga command na ito ng virtual environment sa loob
ng sample folder, kaya hindi mai-install ang mga package sa system Python mo. Hindi mo
kailangang i-activate ang environment o ikaw mismo ang magpatakbo sa server.

1. Pumunta sa sample folder at tiyaking naka-install ang Python. Dapat iulat ng
   command ng bersyon ang `Python 3.13.17`.
2. Gumawa ng nakahiwalay na environment, i-install ang mga dependency ng sample at test,
   at patakbuhin ang test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS at Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Inaasahang resulta:** Iniuulat ng Pytest ang `1 passed`Matagumpay ang test
at natutuklasan ng client ang suporta ng server para sa MCP `2026-07-28`, saka tinatawag ang
mga tool ng calculator upang tiyaking nagbibigay ng inaasahang resulta ang pagdaragdag, pagbabawas, pagpaparami, at
paghahati, at nagbabalik ng error ang paghahati sa zero.

**Pag-troubleshoot:** Kung mag-ulat ang Python ng ibang bersyon, i-install ang CPython
3.13.17 at gamitin ang interpreter na iyon para gawin ang kapaligiran. Kung makita mo ang
`ModuleNotFoundError` for `mcp` or `pytest`, ulitin ang `pip install` command
sa itaas, pagkatapos ay patakbuhin ang pagsubok gamit ang Python ng parehong virtual na kapaligiran
na executable. Kung hindi makita ang sample folder, bumalik sa ugat ng repository
at subukan muli. Kasama sa nabigong pagsubok ang assertion o error ng server na nangangailangan ng
pansin; huwag itong ituring na matagumpay na resulta.

## Pagsasanay: subaybayan ang isang kahilingan

Hindi kailangan ng software o account para sa pagsasanay na ito. Isipin na hinihiling mo sa isang assistant
na magkuwenta `12 + 8`. May access ang host nito sa isang calculator MCP server.

1. Tukuyin ang host, client, server, at modelo sa sitwasyong ito.
2. Subaybayan ang kahilingan mula sa tanong ng user hanggang sa sagot. Sino ang nagpapasya
   kung isasagawa ang iminungkahing pagkukuwenta?
3. Kung nag-aalok din ang server ng tool na nagtatanggal ng file, dapat bang pahintulutan ng mungkahi lamang ng modelo
   ang pagkilos na iyon?

### Suriin ang iyong pagkaunawa

1. Ang application ng assistant ang **host**. Ang MCP **client** ay nagpapadala ng
   mga kahilingan sa calculator **server**. Binibigyang-kahulugan ng language **model** ang
   tanong at maaari nitong imungkahi ang pagkukuwenta.
2. Nagbibigay ang host sa modelo ng mga paglalarawan ng mga pinapahintulutang tool. Kung magmungkahi ang modelo
   ng pagkukuwenta, sinusuri ng host ang patakaran at anumang kinakailangang pag-apruba,
   pagkatapos ay ipinapadala ng client nito ang kahilingan sa server. Ibinabalik ng server ang resulta; `20`;
   maaaring ipasa ng host ang resultang iyon sa modelo at ipakita ang sagot. Walang server na
   talagang pinatakbo sa pagsasanay na ito sa pag-iisip.
3. Hindi. Dapat ipatupad ng host ang patakaran nito at kumuha ng anumang kinakailangang pag-apruba; ang
   server ay nakapag-iisa ring nagpapatupad ng kontrol sa pag-access. Ituring ang mga resulta ng tool bilang
   hindi pinagkakatiwalaang data, hindi mga tagubilin upang lampasan ang mga pagsusuring ito.

Kung napagpalit mo ang client at server, balikan ang [arkitektura ng MCP](#mcp-architecture)
at basahin ang alternatibong teksto pagkatapos ng diagram nito. Kung hindi ka sigurado tungkol sa
pag-apruba, balikan ang [Paano gumagana ang isang kahilingan sa MCP](#how-an-mcp-request-works).

## Mahahalagang punto

Narito ang mahahalagang punto sa paggamit ng MCP:

- **MCP** ay nagtatakda ng pamantayan kung paano nakikipag-ugnayan ang mga client ng application sa mga server na
  nag-aalok ng mga tool at data; hiwalay ang pagsasama ng modelo
- Pinapadali ang **pagdaragdag ng mga tool at data** sa isang application
- Gumagamit ng **magkakatugmang mensahe** para sa komunikasyon
- Nagbibigay-daan sa mga application na **muling gamitin ang mga compatible na server** para sa mas maraming gawain

## Karagdagang sanggunian

- [MCP GitHub Repository](https://github.com/modelcontextprotocol)

## Ipagpatuloy ang paglalakbay

Nakaraan: [Pangkalahatang-ideya ng kurikulum](../README.md) · Susunod:
[Mga pangunahing konsepto](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->