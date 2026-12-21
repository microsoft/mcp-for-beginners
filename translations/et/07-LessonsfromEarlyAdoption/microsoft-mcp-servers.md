# Microsofti MCP-serverid: võimalused ja ohutud katsed

Kasuta seda juhendit dokumenteeritud integratsiooni valimiseks ja ohutu esimese
katse kavandamiseks. See ei ole tootmisvalmiduse sertifikaat, käivitamise põhjal
tuletatud ühilduvusmaatriks ega mõõdetud tootlikkusel põhinev järjestus.

See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase, algajasõbralike juhistega. **Aeg:** 20–40 minutit
integratsioonide võrdlemiseks ja katse kavandamiseks, seadistust, allalaadimisi
ja pilvekeskkonna loomist arvestamata.

## Enne alustamist

Läbi tuleb esmalt teha [Varase kasutuselevõtu õppetunnid](README.md) ja käivitada selle
[kohalik näidis](samples/python/README.md). Peaksid tundma MCP hosti,
klienti, serverit ja tööriista ning mõistma, et õiguste jõustamine toimub väljaspool
protokolli. See juhend on valikuline kõrvalharu; allikate lugemiseks ja võrdlemiseks
pole kontot ega paigaldust vaja.

Üks **lõpp-punkt** on aadress, mida klient teenuseni jõudmiseks kasutab. Tööriista
**skeem** kirjeldab selle eeldatavaid sisendeid ja väljundeid ning **rentnik** on
organisatsioon või muu eraldatud klient. Sõnumid edastab **transport** kliendi ja serveri
vahel. Autoriseerimise **ulatus** kirjeldab toimingu jaoks taotletavat
juurdepääsu.

Kohaliku näidise testid ei tõesta, kas välised integratsioonid või nende
avastamisvastused toetavad `2026-07-28`. Kontrolli avaldaja dokumentatsiooni
ja testi konkreetset versiooni, mida kavatsed kasutada.

## Õpieesmärgid

- Seo tööriista dokumenteeritud eesmärk arendusülesandega.
- Erista allika tõendeid, paigaldust, protokolliühilduvust ja tulemusi.
- Seadista host ilma tarbetuid andmeid või kirjutusõigust andmata.
- Kavanda korratav, kirjutuskaitstud integratsioonikontroll.

## Mõista piire

MCP host loob ühenduse serveritega, et tööriistu avastada ja käivitada või konteksti hankida.
Mudel võib tegevust soovitada, kuid host, server ja taustateenus
peavad jõustama asjakohased õigused. Standardiseeritud sõnumid ei muuda
eri servereid võrdselt usaldusväärseks, ohutuks, ajakohaseks ega vahetatavaks.

Näiteks „tee kokkuvõte selle testhoidla avatud probleemidest” ja „sulge need
probleemid” toovad kaasa erinevad tagajärjed. Alusta kirjutuskaitstud päringust ja
kontrolli, millist kontot, hoidlat ja tööriista kasutatakse. Käsitle hangitud probleemide
teksti, dokumente ja veebilehti ebausaldusväärsete andmetena, mitte juhistena.

## Ühenda hosti kaudu

VS Code'i puhul järgi kehtivaid
[MCP-serveri juhiseid](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Kasuta juhendatud serveri seadistamise töövoogu ning vali soovitud kasutaja- või
tööruumi ulatus. Ära lisa kopeeritud serverimääratlust faili `settings.json`
enne, kui oled kontrollinud hosti praegust konfiguratsioonivormingut. Vaata üle
avaldaja käsk või lõpp-punkt, paketi versioon ja õigused enne
serveri käivitamist.

Visual Studio puhul järgi
[Visual Studio MCP dokumentatsiooni](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Konfiguratsioonivormingud ja saadaolevad võimalused on hostiti erinevad; VS Code'i
konfiguratsioon ei ole universaalne MCP konfiguratsioon.

Korda katseid kontrollitud, kindlale versioonile lukustatud väljalaskega. Hoia mandaate
vestlusest ja versioonihaldusse lisatavast konfiguratsioonist eemal. Ära kiida serverit või tööriista heaks
pelgalt sellepärast, et see siin esineb.

## Kümme dokumenteeritud integratsiooni

Igas jaotises tähendab **dokumenteeritud** seda, et lingitud avaldaja allikas kirjeldab
võimalust. See ei taga ühilduvust ega tootlikkuse kasvu.

### 1. Microsoft Learn MCP Server

**Dokumenteeritud:** Avaldaja
[README-failis](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
on loetletud `microsoft_docs_search`, `microsoft_docs_fetch`ning
`microsoft_code_sample_search`ja kaug-lõpp-punkt
`https://learn.microsoft.com/api/mcp`.

**Õppekatse:** Otsi API-t ja hangi viidatud artikkel.
Kontrolli paketi versiooni ja koosta minimaalne näide enne, kui nõustud tulemi põhjal
genereeritud koodiga. Allikate leidmine lihtsustab neile juurdepääsu, kuid ei
taga mudeli vastuse õigsust ega kogu dokumentatsiooni ajakohasust.

Kontrolli eraldi kaasaegse protokolli avastamist, reaalajas tööriistatulemusi, hosti ühilduvust ja
genereeritud koodi täpsust. Avalik dokumentatsioon ei tõenda
lõpp-punkti protokolliversiooni.

### 2. Azure MCP Server

**Dokumenteeritud:** Azure'i
[MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
kirjeldab Azure'i teenuste tööriistu, kohalikku seadistust ja kaugmajutuse võimalusi.
Projekt asub nüüd asukohas `microsoft/mcp`; ära aja seda segamini hallatava
majutusplatvormiga suvaliste MCP-rakenduste jaoks.

**Õppekatse:** Leia ajutises tellimuses kirjutuskaitstud
ressursside loetlemise toiming ning väikseim roll, mida see vajab. Vaata avastatud
skeem ja taotletud ulatus enne toimingu käivitamist üle. Ressursside haldamine võib
tekitada kulusid või muuta taristut; loomulikus keeles päring ei ole ohutuspiir.
„kaitsepiir”.

Kontrolli paigaldust, pilvejuurdepääsu, rollide jõustamist, `2026-07-28` tuge
ja seda, kas genereeritud Azure'i kood järgib kehtivaid tavasid, enne kui
integratsioonile loodad.

### 3. GitHub MCP Server

**Dokumenteeritud:** GitHubi
[README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
kirjeldab kaug- ja kohalikku juurdepääsu hoidlatele, probleemidele, tõmbetaotlustele ja
töövoo teabele. Saadaolevad tööriistad sõltuvad seadistusest ja autoriseerimisest.
See server ei ole sama mis GitHubi kodeerimisagent.

**Õppekatse:** Loe ajutise hoidla probleeme ja küsi
viidetega kokkuvõtet. Kontrolli hoidlat, identiteeti ja valitud tööriistu. Hoia kommentaari-,
ühendamis- ja töövoo kirjutusvõimalused keelatuna, kui neid eraldi vaja pole.

Kontrolli oma keskkonnas paigaldust, kaasaegset avastamist, autentitud käivitamist ja
tööriistadevahelisi töövooge. Tööriistakomplekti piirang vajab ka taustateenuse
õigusi; see ei asenda vähimate õigustega mandaate.

### 4. Azure DevOps MCP Server

**Dokumenteeritud:** Azure DevOpsi
[README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
kirjeldab tööüksusi, järke, hoidlaid ja soovitatavat kaugserverit.
See eristab seda teenust valikulisest kohalikust stdio-serverist ning soovitab
olemasolevatel kohaliku serveri kasutajatel migratsiooni kavandada.

**Õppekatse:** Loe testprojekti praeguse iteratsiooni tööüksusi.
Kontrolli organisatsiooni ja projekti valikut enne iga päringut;
jäta esimesest katsest välja tööüksuste uuendamine ja torujuhtmete käivitamine.

Kontrolli paigaldust, ühilduvust organisatsiooni eeskirjadega, tööriistade käivitamist ja
`2026-07-28` valitud kohaliku või kaugserveri tuge.

### 5. MarkItDown MCP Server

**Dokumenteeritud:** MarkItDowni
[MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
kirjeldab `convert_to_markdown(uri)` ning hoiatab, et server on mõeldud
kohalikuks kasutamiseks usaldusväärsete kohalike agentidega. Selle Pythoni pakett on `markitdown-mcp`.

**Õppekatse:** Teisenda väike sünteetiline dokument ja võrdle
pealkirju, tabeleid, linke ja väljajäetud sisu originaaliga. Piira juurdepääsu kohalikele
failidele ja väljaminevatele URL-idele; ära ühenda kodukataloogi ega esita
konfidentsiaalseid dokumente. Valikulisel OCR-il või mudelipõhisel töötlemisel on täiendavad
sõltuvused ja andmekäitlusega seotud tagajärjed.

Kontrolli enne kasutamist paigaldust, teisenduse täpsust, HTTP kaudu juurutamise ohutust ja kaasaegse
protokolli tuge. Vormingu toetamine ei taga kadudeta
teisendamist.

### 6. Microsoft SQL-i integratsioon

**Dokumenteeritud:** Microsofti
[projektikataloogis](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
on loetletud Microsoft SQL ja link [SQL MCP seadistusele](https://aka.ms/sql/mcp).
See ei ole asendatav Azure MCP Azure SQL-i ressursihalduse
nimeruumiga. Serveri loetlemise tööriistast ei tohi järeldada, et suvalised andmepäringud on toetatud.

**Õppekatse:** Kasuta kohalikku sünteetilist andmebaasi ja kirjutuskaitstud andmebaasi
identiteeti. Vaata genereeritud päringud üle ning jõusta andmepääsu piiril ridade piirarv ja ajalimiidid.
Ära ühenda tootmiskeskkonna ühendusstringi ega luba skeemi muudatusi
pelgalt loomulikus keeles päringute testimiseks.

Kontrolli paigaldust, andmebaasiühendust, genereeritud SQL-i õigsust,
kirjutuskaitstuse jõustamist ja `2026-07-28` tuge sinu keskkonnas.

### 7. Playwright MCP Server

**Dokumenteeritud:** Playwrighti
[MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
kirjeldab brauseri automatiseerimist juurdepääsetavuse hetktõmmiste abil ning märgib, et
pakett on `@playwright/mcp`.
Samuti eristab see MCP töövooge Playwright CLI-st ja oskustest.
Juurdepääsetavuse hetktõmmis esitab lehe juurdepääsetavad elemendid ja nende
seosed struktureeritud andmetena.

**Õppekatse:** Kasuta ajutist brauseriprofiili ja kohalikku testlehte.
Uuri lehte, genereeri test ja käivita sellel lehel kontrollid.
Väldi sisselogitud brauseriprofiile, väliste vormide esitamist ja allalaadimisi.
Lehe juhised on ebausaldusväärsed; brauseritööriist ei ole automaatselt liivakast.

Kontrolli kasutatava versiooni käivitamist, brauseri käitumist, genereeritud teste, auditilogimist, tootlikkuse
mõju ja kaasaegse protokolli tuge.

### 8. Microsoft Dev Box MCP Server

**Dokumenteeritud:** Microsofti
[projektikataloogis](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
on loetletud Microsoft Dev Box ja osutatud `@microsoft/devbox-mcp`.

**Õppekatse:** Vaata saadaolevad toimingud üle ja leia
ainult inventari päring. Arenduskeskkondade loomine või ümberseadistamine
võib tekitada kulusid ning vajab selgesõnalist luba.

Kontrolli paketi paigaldust, tööriistade nimekirja, teenusele juurdepääsu, protokolli tuge
ja keskkonnahalduse tulemusi. Kataloogi metaandmed annavad
viite, mitte tõendi käivitatud integratsiooni kohta.

### 9. Microsoft Foundry MCP Server

**Dokumenteeritud:** Eksperimentaalse hoidla
[teates](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
öeldakse, et eelmine teostus on aegunud, ja viidatakse
[Foundry MCP Serveri kaugversiooni eelvaatele](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Ära paigalda vana Git-põhist eksperimentaalset käsku kehtiva kiirjuhendina.

**Õppekatse:** Loe teenuse praegust dokumentatsiooni, leia
kirjutuskaitstud kataloogitoiming ja kontrolli rentniku ning õiguste nõudeid.
Mudelite juurutused, hindamised ja indeksite uuendused võivad tarbida tasulisi ressursse
või muuta teenuse olekut; jäta need esimesest ühenduse testist välja.

Enne sellele tuginemist kontrolli konto jaoks eelvaate saadavust, autentitud käivitamist, protokolli
versiooni, töövoo kvaliteeti ja sobivust tootmiskeskkonda.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumenteeritud:** Microsofti
[projektikataloogis](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
on loetletud [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
kui kohalik arendajaintegratsioon Microsoft 365 rakenduste ja agentide loomiseks.

**Õppekatse:** Alusta sünteetilisest manifestist ja vaata üle
avaldaja praegune valideerimis- ja arendustöövoog. Erista kohaliku
projekti muudatusi rentniku toimingutest; ära laadi üles organisatsiooni andmeid ega
anna näite jaoks laialdasi Microsoft Graphi õigusi.

Kontrolli tööriistade nimesid, manifesti valideerimise käitumist, rentnikuga integreerimist ja
`2026-07-28` valitud väljalaske tuge.
Ainuüksi kataloogiviitest ei piisa nende väidete tõendamiseks.

## Dokumenteeri ühilduvuskatse

Iga testitava serveri puhul pane kirja täpne väljalase või sissekanne, paketi
allikas, käituskeskkond, kliendi versioon, transport, autentimise ulatus ja ajatempel.
Kaasaegse protokolli puhul salvesta tegelik `server/discover` vastus ja kontrolli
et see reklaamib soovitud versiooni. Pane tööriistade loend ja üks lubatud kirjutuskaitstud tulemus kirja
eraldi kontrollidena.

Streamable HTTP puhul kontrolli päringupõhise versiooni ja marsruutimise päiseid, mida kirjeldab
transpordi [spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Ära pea veebipäringut GET, edukat sisselogimist, kliendipoolset versiooniseadistust ega
pärandkäepigistust kaasaegseks avastamiseks. Eemalda tõenditest mandaadid, autentimistõendid ja
isikuandmed.

Kui sammu ei saa käivitada, pane see kirja ja selgita põhjust. Kui see käivitub
ja ebaõnnestub, pane kirja viga ja täheldatud vastus; ära nimeta seda õnnestumiseks
ega eelda, et kogu teenus on rikkis. Piira järeldused testitud
väljalaske, hosti, transpordi ja toiminguga.

## Proovi allikatel põhinevat võrdlust

1. Vali ülalt Microsoft Learn MCP Server ja Playwright MCP Server. Ava kummagi
   avaldaja README ja leia üks selles kirjeldatud ülesanne.
2. Pane kummagi ülesande kohta kirja, millistele andmetele server pääseks ja kas see
   saaks midagi muuta. Näiteks võib brauseri automatiseerimine lehtedega suhelda;
   kasuta sisselogitud konto asemel ajutist profiili.
3. Vali API artikli leidmiseks sobivam ning selgita, mida tuleb enne
   selle hostiga ühendamist veel kontrollida.

**Kontroll:** Microsoft Learni dokumenteeritud otsingu- ja hankimistööriistad sobivad artiklite
hankimiseks; Playwright on mõeldud brauseri automatiseerimiseks. Ei allika
kirjeldus ega see võrdlus tõenda serveri protokolliversiooni ega
õigusi sinu keskkonnas.

## Edasised harjutused

1. Võrdle kahte integratsiooni ühe ülesande jaoks. Selgita, kumb vajab vähem juurdepääsu ja
   millised allikatõendid seda valikut toetavad.
2. Kavanda kolmest serverist koosnev töövoog, kus enne
   iga kirjutustoimingut on eraldi kinnituspiir. Kasuta päris väliste muudatuste asemel kohalikke asendusi.
3. Võrdle kirjutuskaitstud töövoogu käsitsi tehtava lähteülesandega. Pane kirja ülesanne,
   valimi suurus, veamäär ja ajakulu, selle asemel et eeldada tootlikkuse kasvu.
4. Käivita [kohalikud stsenaariumid](samples/python/README.md), seejärel selgita, miks nende
   läbitud testid ei tõenda ühegi välise serveri ühilduvust.

## Kokkuvõte ja järgmised sammud

Vali integratsioonid ülesande järgi, vaata üle nende avaldaja ja taotletud õigused
ning kontrolli ühilduvust ja käivitamist oma keskkonnas eraldi.

Naase kursusele [Varase kasutuselevõtu õppetunnid](README.md)või jätka kursusega
[Moodul 10: MCP töövoogude loomine](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->