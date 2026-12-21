# Varase kasutuselevõtu õppetunnid

[![Video, mis tutvustab varastelt MCP kasutajatelt saadud õppetunde](../../../translated_images/et/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Kui videos kasutatakse SDK vanemat süntaksit, kasuta allolevat versioonitud lähtekoodi.

MCP standardib juurdepääsu tööriistadele, ressurssidele ja viipadele. See ei vali
mudelit, taga valdkonna nõuete täitmist ega muuda tööriista tegevusi iseenesest ohutuks.
See moodul eristab **õppimiseks mõeldud näitlikke stsenaariume** ja **dokumenteeritud
väliseid projekte**, ning muudab seejärel stsenaariumid käivitatavaks kohalikuks rakenduseks.

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase, algajasõbralike juhistega. **Aeg:** 20–40 minutit
põhiõppetunni ja kohaliku harjutuse jaoks, arvestamata seadistamist ja allalaadimist. Valikulised
projektid võtavad kauem aega.

## Enne alustamist

Jätka moodulist [06: kogukond ja panustamine](../06-CommunityContributions/README.md).
Vaata selle mõisted üle ning veendu, et tead, kuidas host, klient, server, tööriist, ressurss ja
viip omavahel seostuvad.
Kui need mõisted on võõrad, vaata uuesti [põhimõisteid](../01-CoreConcepts/README.md).
Kohalikuks harjutuseks on vaja Pythonit ja terminali; selle
[seadistusjuhised](samples/python/README.md) loetlevad versioonid. Pilve
kontot ega päris klientide andmeid pole vaja.

Selles õppetunnis on **testandmestik** fikseeritud testandmed, **mudeli suunamine** tähendab
valimist, milline mudelipakkuja päringut käsitleb, ja **autoriseerimine** tähendab
kontrollimist, kas identiteedil on lubatud toimingut teha.
SDK **on** tarkvaraarenduskomplekt, **skeem** kirjeldab andmete
kuju ja **transport** edastab sõnumeid kliendi ja serveri vahel.
**JSON-RPC** on sõnumivorming, mida MCP kasutab päringute, vastuste ja
teatiste jaoks; **metaandmed** on sõnumile lisatud lisateave.
Vahemälu **salvestab** tulemusi ajutiselt taaskasutamiseks; **rentnik** on
organisatsioon või muu eraldatud klient.

Järgi seda rada: käivita kohalik klient, loe kolme stsenaariumi, kontrolli arusaamist ja otsusta seejärel, kas uurid
Microsofti serveri juhendit
[Microsofti serveri juhendit](microsoft-mcp-servers.md). Juhend on valikuline
haru, enne kui jätkad mooduliga [10: MCP töövoogude loomine](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Õpieesmärgid

Selle mooduli lõpuks oskad:

- analüüsida klienditoe, tervishoiu ja finantsintegratsiooni nõudeid.
- luua ja katsetada MCP-rakendust tööriistade, ressursside ja viipadega.
- eristada protokolli võimalusi hosti, pakkuja ja autoriseerimise poliitikast.
- hinnata välist teostust allikate ja käivitatavate tõendite põhjal.
- kavandada katseid suunamise, viipade haldamise ja ülevaatusega genereerimise jaoks.

## Õpperakenduse käivitamine

Alusta [Pythoni näidisest](samples/python/README.md). See kasutab ainult ametlikku
`mcp==2.3.0` SDK-d ja sünteetilisi andmeid. Kontot, API-võtit, mudeli allalaadimist,
patsiendiandmeid, andmebaasi ega tasulist ressurssi pole vaja.

Server [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) pakub kolme kirjutuskaitstud tööriista, ressurssi
ja viipa. Klient [klient](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) käivitab selle serveri standardse
sisendi ja väljundi (stdio)kaudu, tuvastab selle võimalused ja kutsub iga
funktsiooni. Käivita näidis README juhiste järgi üks kord ning hoia allolevate stsenaariumide lugemise ajal JSON-väljund avatuna. Kui tuvastamine aegub, vaata
näidise tõrkeotsingu jaotist ja kasuta loetletud oodatavaid väärtusi, et mõisteid jälgida,
samal ajal kui uurid
viga.

Üks käivitatav keel aitab valdkondlikke õppetunde võrreldavana hoida. Teiste keelte puhul
uuri töötavaid teostusi versioonitud
[C# näidises](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
ja [Java näidises](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Need on eraldiseisvad mooduli 04 teostused, mitte C#/ja Java teostused
mooduli 07 stsenaariumidest.

### Protokolli muudatused

2026-07-28 [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
kirjeldab nende näidete jaoks olulisi muudatusi. SDK haldab protokolli
sõnumeid, et rakenduse kood saaks keskenduda oma tööriistadele ja andmetele.

- Kaasaegsed päringud on iseseisvad; need ei vaja
  `initialize`/`notifications/initialized` käepigistust ega protokollitaseme seanssi.
- `server/discover` teatab toetatud versioonidest ja võimalustest.
- Iga päring sisaldab protokolli versiooni ja kliendi võimalusi `_meta`.
  Tulemused sisaldavad `resultType` tulemuse liigi tuvastamiseks. Vahemällu salvestatavate tulemuste puhul
  `ttlMs` annab värskuse aja millisekundites ja `cacheScope` näitab
  kas vastus on mõeldud avalikuks või privaatseks kasutuseks.
- Puuduvate ressursside korral kasutatakse JSON-RPC veakoodi `-32602`; toetamata redaktsioonide puhul kasutatakse `-32022`.
- Streamable HTTP päringud nõuavad `Mcp-Method` ja vajaduse korral ka `Mcp-Name`.
  See näidis kasutab stdio-t ega **testi HTTP-päiseid ega kaugautoriseerimist**.
- Uued rakendused ei peaks kasutama aegunud Roots-, Sampling- ega Logging-funktsioone.
  Hoia mudelipakkujate päringud rakenduses ja stdio diagnostika stderr-is.

SDK haldab ümbriseid. Pythonis `Client(mode="2026-07-28")` üksi
ei tõenda tuvastamist: see režiim lisab kohaliku tuvastustulemuse. Näidis
saadab tuvastuspäringu selgesõnaliselt alamprotsessile ja kasutab valideeritud vastust.
SDK võib toetada ka vanemaid kliente; see näide ei käsitle pärandversioonide tagasilükkamist.

## Kolm näitlikku stsenaariumi

Need on **väljamõeldud õppestsenaariumid,**, mitte kirjeldused nimetatud või anonüümsetest
klientidest. Nende taga ei ole mõõdetud kulude vähenemist, kliinilist paranemist,
juurutuskiiruse paranemist ega vastavussertifikaati.

### Stsenaarium 1: ettevõtte klienditugi

**Probleem:** Erinevad tugimeeskonnad soovivad ühtseid vastuseid, katsetades samal ajal
erinevaid mudelipakkujaid. Jagatud teadmised ei tohiks sõltuda mudeli
treeningandmetest ega anda mudelile luba kliendikontosid muuta.

**Rakenduse ülesehitus:** Paiguta heakskiidetud tugiartiklid kirjutuskaitstud tööriista taha,
tee nende versioonid nähtavaks ja paku korduvkasutatavat ülevaatusviipa. Hosti
ülesanne on valida mudel ja esitada pakutud vastus ülevaatajatele. Eraldi
piletite kirjutamise tööriist vajab hiljem lisamisel oma autoriseerimis- ja kinnitamis
poliitikat; viip, mis palub kinnitust, ei ole jõustamismehhanism.

**Proovi järele:** Leia kliendi väljundist `support`. Klient kutsub
`lookup_support_article` koos argumendiga `topic="billing"`.
Tulemuses on artikli `KB-DEMO-001`versioon, fikseeritud juhised ja
`requires_human_review=true`. `account_access` Teema hoiatab paroole või pääsutõendeid küsimast.
Tundmatute teemade korral tagastatakse selgesõnalised tööriistavead.

Viip `review_support_response` sisaldab valitud artiklit ja versiooni.
Viiba hankimine ei käivita mudelit ega saada kliendile vastust. Ressurss
`training://scenarios` kirjeldab fikseeritud andmestikku ja andmepiiri.

**Õppetund:** MCP standardib juurdepääsu heakskiidetud kontekstile. Mudeli suunamine,
pääsutõendite salvestamine, vahemälu eraldamine, ülevaatuse jõustamine ja piletisüsteemi
õigused jäävad rakenduse vastutusalasse. Tööriista annotatsioonid on vihjed,
mitte juurdepääsukontrollid.

**Kavandamisülesanne:** Paku välja vahemälu võti, mis sisaldab rentnikku, artikli versiooni,
autoriseerimiskonteksti ja mudeli konfiguratsiooni. Selgita, kuidas juurdepääsu tühistamine
muudab vahemällu salvestatud vastused kehtetuks. Ära salvesta kliendi teksti vahemällu lihtsalt seetõttu, et kaks
päringut näivad sarnased.

**Mõõda enne, kui väidad paranemist:** Kasuta iga pakkuja puhul samu sünteetilisi küsimusi ja
ülevaatuse hindamisjuhendit. Salvesta eraldi vastuse õigsus, allikaviited,
latentsus, tokenid ja tegelikud hinnasisendid. Näidis ei tee mudelipäringuid,
seega ei anna see tõendeid mudeli maksumuse ega vastuse kvaliteedi kohta.

### Stsenaarium 2: tervishoiualane teave ja inimese ülevaatus

**Probleem:** Kliiniline meeskond soovib harjutada tehisintellekti loodud kokkuvõtete ülevaatamist
ilma patsiendiandmeid avaldamata või viiteinfo hankimist diagnoosimisega segi ajamata.

**Rakenduse ülesehitus:** Alusta fikseeritud väljamõeldud juhtumi ja selgesõnalise päritoluteabega.
Päris juurutus vajaks identiteedi kontrollimist, kirjetaseme autoriseerimist,
vajaliku miinimumi põhimõttel juurdepääsu, säilitamisreegleid ja nõuetekohaselt kaitstud auditi
sündmusi. Tervishoiuorganisatsioon peab ise hindama kohaldatavaid õiguslikke,
kliinilisi ja lepingulisi nõudeid; SDK säte ei saa HIPAA
vastavust tõendada.

**Proovi järele:** Leia `healthcare` kliendi väljundist. Klient kutsub
`get_training_case` koos argumendiga `case_id="DEMO-001"` ja tagastab
väljamõeldud töövoo ning kolm ülevaatusetappi: kontrolli testandmestikku, võrdle heakskiidetud allikaga
ja tõlgendamisel küsi pädeva kliiniku ülevaatust.
See ei aktsepteeri sümptomeid, haiguslugu, patsiendi tunnust ega suvalist päringut.
Muud juhtumitunnused ja puuduvad kohustuslikud argumendid lükatakse tagasi.

**Õppetund:** Määra andmepiir enne elektroonilise tervisekaardi
(EHR) ühenduse lisamist. See näide hangib õppematerjali; see ei
diagnoosi, soovita ravi, liitu EHR-iga ega tõenda kliinilist
tõhusust.

**Kavandamisülesanne:** Joonista autoriseerimispiir hosti, MCP
serveri ja EHR-i andmehoidla vahele. Otsusta, kus kontrollida päringu esitava spetsialisti
juurdepääsu **iga päringu puhul**. Kirjelda kasulikke auditisündmusi, jätmata
diagnostikalogidesse patsiendi teksti.

**Mõõda enne, kui väidad paranemist:** Kliiniku heakskiidetud sünteetiliste
testandmestikega hinda allikatruudust ja väljajäetud teavet. Näide ei
tõenda kliinilist ohutust, tegelikku tõhusust ega õigusnõuete täitmist:
kliinilist uuringut, päris juurutust ega vastavushindamist ei tehtud.

### Stsenaarium 3: finantsriski arvutamine

**Probleem:** Mitmed osakonnad vajavad korratavat, selgesõnaliste
sisendite ja jälgitava valemiga arvutust, mitte üle vaatamata mudeli loodud arve.

**Rakenduse ülesehitus:** Hoia deterministlikud arvutused rakenduse koodis.
Paku MCP kaudu piiratud sisendeid ja struktureeritud väljundeid. Versiooni muuda valemist
sõltumatult protokollist ja säilita ülevaatuseks piisav päritoluteave.

**Proovi järele:** Leia `finance` kliendi väljundist. Klient kutsub
`estimate_demo_expected_loss` nende stringargumentidega:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Näidisvalem on riskipositsioon korrutatuna maksejõuetuse tõenäosusega,
korrutatuna ühega, millest on maha lahutatud tagasisaamise määr. Oodatav kahju on `"12.00"` USA dollarites.
Väljund sisaldab sisendstringe, `formula_version="demo-el-v1"`,
`synthetic=true`ja piirangut, et tegemist pole kalibreeritud riskimudeli
ega finantsnõuga.

Summad on kümnendstringid nullist kuni `999999999.99`ni, kuni kahe
kümnendkohaga. Tõenäosused ja tagasisaamise määrad jäävad nulli ja ühe vahele,
kuni nelja kümnendkohaga. Teaduslik kirjaviis, mittetäielikud arvväärtused ja
vahemikust väljas sisendid lükatakse tagasi. `Decimal` Aritmeetika väldib binaarse
ujukomaarvu ümardusvigu; lõplik summa ümardatakse sendini ülespoole viie korral.

**Õppetund:** Korratav valem ei tõenda mudeli kalibreeritust,
õiglust, regulatiivset heakskiitu ega sobivust laenamiseks või investeerimiseks.
Need eeldavad sõltumatuid tõendeid ja juhtimist.

**Kavandamisülesanne:** Lisa sünteetiliste testandmestikega teine valemiversioon.
Nõua versiooni selgesõnalist valimist ja ümarduspiiride regressiooniteste.
Selgita, kuidas audiitor eristaks valemi muutumist sisendite muutumisest.

**Mõõda enne, kui väidad paranemist:** Kontrolli teadaolevaid väljundeid, piirtingimusi
ja tagasilükkamise käitumist. Testid kontrollivad aritmeetikat ja transpordi toimimist,
mitte ennustatava riski täpsust, pettuste tuvastamist ega regulatiivset vastavust.

## Õpi dokumenteeritud välisprojektidest

Loe [Microsofti MCP-serverite juhendit](microsoft-mcp-servers.md) allikate,
seadistuse piiride ja iga serveri ühilduvusoleku kohta. Avalik hoidla
või ligipääsetav veebileht ei tõenda `2026-07-28` traaditaseme ühilduvust.

### Brauseri automatiseerimine Playwright MCP-ga

Playwright MCP [lähtekood](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
kirjeldab brauseritööriistu, mis kasutavad struktureeritud juurdepääsetavuse hetktõmmiseid.
Juurdepääsetavuse hetktõmmis kujutab lehe ligipääsetavaid elemente ja
nende seoseid struktureeritud andmetena.
Kasuta avaldaja teostust, selle asemel et see ise väljamõeldud
API-ga `createServer` taasluua.

Õppekatseks kasuta eraldatud brauseriprofiili ja ajutist
kohalikku lehte. Esmalt küsi navigeerimist ja uurimist, seejärel võrdle loodud
testi selgesõnaliste väidetega. Käsitle lehe sisu usaldamatu sisendina.
Brauserile juurdepääs võib paljastada pääsutõendeid ja teha kirjutustoiminguid; MCP ise ei
isoleeri brauserit ega muuda iga suhtlust auditeeritavaks.

Enne Playwright MCP kasutamisele lootmist kontrolli selle toetatud protokolliredaktsioone ja
brauseri käitumist kasutatava versiooni puhul; mõõda tootlikkuse mõju
eraldi.

### Azure MCP ja majutus on eri küsimused

Azure MCP [README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
kirjeldab Azure'i teenuste tööriistu ja eraldi kaugmajutuse võimalusi.
Azure MCP Server ei tähenda sama mis suvaliste MCP
rakenduste hallatud majutus. Kui otsustad juurutada, kasuta dokumenteeritud juurutusmalle;
selles õppetunnis pole käivitatavat `mcp.microsoft.com/v1` kohandatud ressurssi.

Katseks tuvasta üks kirjutuskaitstud toiming ja selleks vajalik vähimate õigustega
roll enne konto ühendamist. Ära luba kirjutustoiminguid
lihtsalt kataloogiga tutvumiseks.

Kontrolli Azure'i teenuse juurdepääsu, juurutust, identiteedi konfiguratsiooni, pilve
õiguste piire ja protokolliredaktsioone oma keskkonna jaoks.

### NLWeb ja Foundry

NLWebi [README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
kirjeldab vestluslikke veebiliideseid, mis kasutavad struktureeritud veebisisu ja
MCP-ga kokkusobivat `ask` võimalust. See tutvustab kontseptsiooni tõestavaid teostusi,
mitte kõigi juurutuste üldist garantiid.

Vana [eksperimentaalne Foundry hoidla](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
suunab kasutajad nüüd Foundry MCP Serveri kaugteenuse eelvaate juurde. Ära järgi
vanu eksperimentaalse käivitamise juhiseid, nagu oleks tegu praeguse teenusega.

Kontrolli konkreetse juurutuse protokollituge ja tootmisküpsust;
ära eelda, et kumbki projekt on mõõtnud klienditulemusi.

## Praktilised projektid

Need on edasiarendusülesanded, mitte täiendavad valminud või testitud näidised.
Alusta kohapeal sünteetiliste testandmestike ja matkivate pakkujatega.

### Projekt 1: mitme pakkujaga suunamise loomine

**Eesmärk:** Säilita üks MCP-liides, võrreldes kolme mudeliadapterit.

Rakenda hostipoolne marsruutimispoliitika selgesõnaliste teenusepakkuja ja mudeli ID-dega.
Alusta kolme deterministliku kohaliku kohatäitjaga, seejärel testi kättesaamatuid teenusepakkujaid,
ajalõppe ja erinevaid vastusevorminguid. Hoia teenusepakkuja mandaadid
viipadest ja lähtekoodihoidlast eemal. Lisa tenantiteadlik vahemälu alles pärast selle
kehtetuks tunnistamise reeglite määratlemist. Esita marsruutimisotsused, latentsus ja vead ilma
tundlike päringukehade logimiseta.

**Vastuvõtutõendid:** Käivita sama testandmestik iga adapteri kaudu; näita,
milline teenusepakkuja iga päringut käsitles, testi ajalõpu edastamist ja tõesta,
et vahemälukirje ei saa liikuda üle tenantide ega autoriseerimispiiride. Armatuurlaud
on kasulik vaid siis, kui see kajastab neid mõõtmisi, mitte väljamõeldud kokkuhoidu.

### Projekt 2: Halda kinnitatud viipade versioone

**Eesmärk:** Versiooni, vaata üle ja hangi viipasid ühtse API kaudu.

Laienda tugistsenaariumi versioonitud viipade andmehoidlaga. Hoia mustand- ja
kinnitatud versioonid lahus, jõusta kinnitamine rakenduskoodis ning luba lugemis-
ja muutmistoimingud eraldi. Lisa viiba versioon hindamiskirjetesse.
Tänapäevase MCP puhul ära seo tööriistade kataloogi ühenduse varasemate
päringutega; jõusta juurdepääs kaitstud andmetele käivitamise ajal.

**Vastuvõtutõendid:** Näita, et volitamata muudatus nurjub, kinnitamata
versiooni ei saa kinnitatuna väljastada ning hindamist saab korrata
määratud versiooni alusel. Kasuta ainult kohalikku testandmehoidlat.

### Projekt 3: Loo sisu ülevaatusega

**Eesmärk:** Koosta sisu genereerimise töövoog ülevaatuse, tagasiside ja päritoluteabega.

Kasuta tugivahendit ja viipa kohaliku mudeli kohatäitja jaoks konteksti ettevalmistamiseks.
Hoia hangitud sisu usaldatud juhistest lahus. Salvesta iga mustandiga koos allika
redaktsioon, mudeli konfiguratsioon ja ülevaataja otsus.
Muuda avaldamine eraldi, selgesõnaliselt volitatud toiminguks; ära lisa selle harjutuse jaoks päris
e-kirjade, piletite ega sotsiaalmeedia postituste kirjutamist.

**Vastuvõtutõendid:** Näita mustandi genereerimist, tagasilükatud ja heakskiidetud
ülevaatusvooge ning sisendit, mis sisaldab eksitavaid manustatud juhiseid.
Mõõda faktide kooskõla fikseeritud artiklitega, mitte ainult teksti ladusust.

## Edasised suunad ja uurimisteemad

Käsitle neid uurimist vajavate küsimustena, mitte rakendatud protokolligarantiidena:

- Kuidas peaksid autoriseerimine ja vahemälu värskus organisatsioonide vahel toimima?
- Millised multimodaalsed töövood saavad rohkem kasu MCP ressurssidest kui tööriista sisendist?
- Kuidas saab host enne täiendatud serveri lubamist võrrelda skeemi, õiguste ja versiooni muudatusi
  ?
- Milliseid tõendeid peaks register nõudma lisaks avaldaja kirjeldusele?
- Kuidas peaks servajuurutus tasakaalustama ressursipiiranguid ja vastuse latentsust?

Võrdle ettepanekuid dokumendiga
[kehtiv spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/)
ja [laiendused](https://modelcontextprotocol.io/extensions/overview).
Ära kirjelda kavandatavat vastavuslaiendust ega sertifitseerimisprotsessi
olemasoleva funktsioonina.

## Kontrolli oma arusaamist

1. Milline väli kliendi väljundis näitab, et tervishoiujuhtum on
   sünteetiline? Miks see tulemus ei tõenda kliinilist tõhusust?
2. Kontrolli, et `finance.expected_loss_usd` on `"12.00"`. Arvuta
   1,000 × 0.02 × (1 − 0.40) ja võrdle seda tulemusega.
3. Kui viip palub inimese heakskiitu, mida peab rakendus veel tegema
   enne vastuse avaldamist?

**Kontrolli:** Tervishoiuobjekti `synthetic` väli on `true`; fiktiivne
testandmestik ei ole kliiniline uuring. Arvutus annab tulemuseks 12 USD. Rakendus
peab ise jõustama ülevaatuse ja autoriseerimise: viiba tekst üksi ei
takista kirjutamistoimingut.

## Täiendavad harjutused

1. Asenda ühe stsenaariumi rakenduspoliitika, jättes selle MCP-liidese samaks.
   Tee kindlaks, millised testid peaksid muutuma ja millised jääma samaks.
2. Kirjuta ühe praktilise projekti tehniline spetsifikatsioon, sealhulgas andmete
   piirid, tõrgete käsitlemine ja käivitatavad vastuvõtukriteeriumid.
3. Vali kaasjuhendist väline server. Pane kirja selle täpne väljalase,
   hosti versioon, transport, avastamisvastus ja ühe kirjutuskaitstud tööriista tulemus.
   Pane kirja kõik sammud, mida sa ei saa käivitada, ja selgita, miks.
4. Paku välja katse mõnes teises valdkonnas. Erista näitlikud eesmärgid
   mõõdetud tulemustest ja ütle, mis lükkaks sinu hüpoteesi ümber.

## Lisaressursid

- [Ametlik Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 elutsükkel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 autoriseerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsofti MCP projektide kataloog](https://github.com/microsoft/mcp)

## Kokkuvõte ja järgmised sammud

Näidis kasutab MCP-d sünteetiliste viidete ja deterministlike
aritmeetiliste tehete pakkumiseks. Rakendus vastutab endiselt õiguste, ülevaatuse ja kõigi mudeli
väljakutsete eest. Väliste serverite lähtekoodikirjeldused ei tõenda ühilduvust
ega ohutust.

Soovi korral tutvu [Microsofti serverijuhendiga](microsoft-mcp-servers.md), või
jätka juhendatud teekonda moodulisse [10: MCP töövoogude loomine](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->