# MCP praktikas: tegeliku elu juhtumiuuringud

[![MCP praktikas: tegeliku elu juhtumiuuringud](../../../translated_images/et/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot)_

Mudeli konteksti protokoll (MCP) muudab seda, kuidas tehisintellekti rakendused andmete, tööriistade ja teenustega suhtlevad. Selles jaotises tutvustatakse tegeliku elu juhtumiuuringuid, mis näitavad MCP praktilisi rakendusi erinevates ettevõtete kasutusstsenaariumides.

## Ülevaade

Selles jaotises tutvustatakse konkreetseid MCP rakendamise näiteid ning seda, kuidas organisatsioonid kasutavad protokolli keerukate äriprobleemide lahendamiseks. Juhtumiuuringuid uurides saate ülevaate MCP mitmekülgsusest, skaleeritavusest ja praktilistest eelistest tegelikes kasutusstsenaariumides.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Välised serverid võivad toetada teistsugust versiooni; kontrollige nende ühilduvust
enne ühenduse loomist. Kohalik dokumentatsiooni näide toetab sihtversiooni.

## Teekond läbi juhtumite

Pärast [moodulit 8](../08-BestPractices/README.md), alustage
[dokumentatsiooni juhtumist](./docs-mcp/README.md): selle võrguühenduseta harjutus vajab Pythonit,
kuid mitte pilvekontot. Seejärel valige teid huvitav juhtum. Ülejäänud juhtumid
on peamiselt kavandamise ülesanded; nende valikulised aktiivsed töövood vajavad
väliseid teenuseid ja võivad olla tasulised.

| Juhtum | Mida harjutate | Tase ja kestus |
|---|---|---|
| [Dokumentatsiooniotsing](./docs-mcp/README.md) | Käivitage kohalik klient ja võrrelge võrguühenduseta tulemusi reaalajas dokumentatsiooniga. | Kesktase, 45–90 minutit |
| [Reisiagendid](./travelagentsample.md) | Jälgige päringu liikumist rakenduse ja MCP tööriistade vahel. | Kesktase, 20–40 minutit |
| [Azure DevOps ja YouTube](./UpdateADOItemsFromYT.md) | Kavandage heakskiidetud, versioonikontrolliga uuendus. | Kesktase, 20–40 minutit |
| [API haldus](./apimsample.md) | Tehke REST-toiming tööriistana kättesaadavaks ja kaaluge juurdepääsu piiranguid. | Kesktase, 20–40 minutit |
| [Sotsiaalmeedias avaldamine](./publora-social-publishing.md) | Kavandage kaitsemeetmed tööriistale, mis muudab väliseid andmeid. | Kesktase, 20–40 minutit |
| [GitHubi MCP kataloog](#7-github-mcp-registry--accelerating-agentic-integration) | Hinnake integratsiooni enne selle usaldamist. | Kesktase, 20–40 minutit |

Hinnangud ei hõlma installimist, allalaadimisi, konto seadistamist ega pilvekeskkonna
ettevalmistamist. Indeks on navigeerimiseks, mitte täiendav ajastatud õppetund.
Enne alustamist läbige serveri ja kliendi põhiharjutused
[moodulis 3](../03-GettingStarted/README.md) ning vaadake üle
[turvalisus](../02-Security/README.md). MCP *hostrakendus* on rakendus, mis
kasutab serveriga suhtlemiseks MCP klienti; *tööriist* on toiming, mille
server avalikustab. Vt [põhimõisteid](../01-CoreConcepts/README.md) meeldetuletuseks.

## Peamised õpieesmärgid

Neid juhtumiuuringuid uurides saate:

- mõista, kuidas MCP abil konkreetseid äriprobleeme lahendada
- õppida tundma erinevaid integratsioonimustreid ja arhitektuurilisi lähenemisviise
- tunda ära MCP rakendamise parimaid tavasid ettevõtetes
- saada ülevaate tegelikes rakendustes ette tulnud probleemidest ja nende lahendustest
- leida võimalusi sarnaste mustrite rakendamiseks oma projektides

## Valitud juhtumiuuringud

### 1. [Azure AI reisiagendid – etalonrakendus](./travelagentsample.md)

Jälgige reisipäringut rakenduse orkestreerija ja eraldi
majutatud MCP tööriistade kaudu. Orkestreerija koordineerib agente; MCP määratleb
kliendi ja serveri vahelise tööriistapiiri.

### 2. [Azure DevOpsi tööüksuste uuendamine YouTube'i andmete põhjal](./UpdateADOItemsFromYT.md)

Kavandage Azure DevOpsi tööüksuse kinnitatud uuendamine YouTube'i vaatamiste
arvu põhjal. Enne kirjutamist vaadake üle allikas, arv, ajatempel ja üksuse versioon.

### 3. [Dokumentatsiooni otsimine reaalajas MCP abil](./docs-mcp/README.md)

Käivitage Pythoni klient kohaliku kureeritud dokumentatsiooniserveriga. Soovi korral
võrrelge tulemust Microsoft Learnist otsimisega reaalajas, kasutades selgesõnalist
pärandühilduvust.

### 4. [Interaktiivne MCP-ga õppeplaani generaator](./docs-mcp/README.md)

Sisestage samas dokumentatsiooni juhtumis teema ja kestus, et koostada otsingutulemuste põhjal iganädalased
jaotised. Väljund ei ole LLM-i loodud vastus ega
kontrollitud sertifikaadiõppekava.

### 5. [Dokumentatsioon toimetajas: MCP-server VS Code'is](./docs-mcp/README.md)

Samas dokumentatsiooni juhtumis on valikuline VS Code'i juhend. Seadistage
kaugserver, tehke kirjutuskaitstud otsingupäring ja kontrollige selle allikaid.

### 6. [APIM MCP-serveri loomine](./apimsample.md)

Valige API toiming, mida tööriistana avalikustada, ning kaaluge juurdepääsu piiranguid.
Valikulises juhendis kasutatakse Azure API Managementi (APIM-i), millega võivad kaasneda kulud.

### 7. [GitHubi MCP register — agendipõhise integratsiooni kiirendamine](https://github.com/mcp)

GitHubi MCP kataloog aitab teil serveriintegratsioone leida.

#### Ülevaade
Serverid ühendavad rakendused väliste tööriistade ja andmetega. Kataloog aitab
teil leida võimalikke lahendusi, kuid ei tõenda nende ohutust ega ühilduvust.

#### Probleemi kirjeldus
Serverid erinevad väljaandja, õiguste, kvaliteedi ja toetatud protokolliversiooni poolest.
Tundmatu integratsioon tuleb enne ühendamist üle vaadata.

#### Lahenduse arhitektuur
Uurige kirjet, väljaandja lähtekoodi ja seadistusjuhiseid. Enne ühendamist kontrollige
taotletavaid õigusi ja ühilduvust teie kliendiga.

#### Võimalikud eelised
Kirjed võivad muuta konfiguratsiooni üksikasjade leidmise lihtsamaks. Need on
hindamise lähtekohad, mitte soovitused.

#### Strateegiline väärtus
Pange kirja üle vaadatud versioon ja õigused, et teine inimene saaks
hindamist korrata.

#### Proovige: hinnake kirjet

Avage [GitHubi MCP kataloog](https://github.com/mcp), valige üks kirje
ning märkige üles selle väljaandja, lähtekoodihoidla, taotletavad õigused ja
dokumenteeritud protokolliversioon. Ärge selle harjutuse jaoks seda installige. Kui mõni
neist üksikasjadest puudub, märkige see tundmatuks ja uurige enne ühendamist
väljaandja dokumentatsiooni. Kataloogikirje aitab midagi leida, kuid see pole
tõend selle kohta, et server on ohutu või toetab kindlat protokolliversiooni.

### 8. [Sotsiaalvõrgustikes avaldamine agendi abil](./publora-social-publishing.md)

Selles juhtumiuuringus uuritakse **kirjutamisvõimelist kaug-MCP-serverit** — serverit, mille tööriistad
saavad teha väliseid toiminguid — sotsiaalmeedias avaldamise näitel. Selles
käsitletakse mustandit, inimese heakskiitu ja ajastamist ilma päris postitust nõudmata.

Arvestage autoriseerimise, inimese heakskiidu, turvaliste korduskatsete ja isoleeritud testimisega.
Tööriista annotatsioonid on vihjed, mitte õiguste jõustamine.

## Kokkuvõte

Need juhtumid näitavad MCP eri kasutusviise: dokumentatsiooni lugemist,
olemasolevate API-de ühendamist ja töö koordineerimist, mis võib väliseid andmeid muuta. Kasutage neid
mustreid lähtekohtadena, mitte tootmiskõlblikkuse sertifikaatidena.
Kontrollige valitud protokolliversiooni, SDK-d, teenusepakkuja käitumist ja autoriseerimist
keskkonnas, kus kavatsete iga integratsiooni käitada.

## Lisamaterjalid

- [Azure AI reisiagentide GitHubi hoidla](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOpsi MCP tööriist](https://github.com/microsoft/azure-devops-mcp)
- [Playwrighti MCP tööriist](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docsi MCP-server](https://github.com/MicrosoftDocs/mcp)
- [GitHubi MCP register — agendipõhise integratsiooni kiirendamine](https://github.com/mcp)
- [MCP kogukonna näited](https://github.com/microsoft/mcp)

## Kontrollige arusaamist

Valige üks juhtum ja selgitage, milline rakendus tööd koordineerib, milline
toiming on MCP tööriist ja milliseid õigusi tööriist vajab. Näiteks
dokumentatsiooni juhtumis kutsub Pythoni klient välja kirjutuskaitstud otsingutööriista;
server ei koordineeri õppeplaani koostamist.

## Mis järgmiseks

- Eelmine: [Moodul 8: head tavad](../08-BestPractices/README.md)
- Alusta: [Dokumentatsiooniotsing](./docs-mcp/README.md)
- Pärast juhtumeid: [Moodul 5: edasijõudnud teemad](../05-AdvancedTopics/README.md)
- Valikuline hilisem labor: [Moodul 10: tehisintellekti töövood](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->