# Planeeri Azure'is OAuthiga kaitstud MCP juurutus

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps majutab konteinerit; Azure API Management (APIM) on
lüüs selle MCP lõpp-punkti ees.

**Etapp 5 · edasijõudnutele · hinnanguliselt 60–120 minutit**, arvestamata seadistamist, allalaadimisi,
ja pilvekeskkonna ettevalmistamist. Läbi tuleb esmalt teha [mooduli 02 turvalisuse osa](../../02-Security/README.md),
ning [kohalik OAuthi õppetund](README.md)ning [moodul 09](../../09-CaseStudy/README.md).
APIM on lüüs, mis saab päringuid autentida ja suunata enne, kui need jõuavad
taustateenuseni; see ei asenda taustateenuse autoriseerimiskontrolle.
Ristpäritolupäringute jagamine (CORS) määrab, milliste brauseri päritolude päringud saavad
vastuseid lugeda; see ei asenda autoriseerimist.
OpenID Connect (OIDC) on OAuthile rajatud identiteedikiht.

> [!IMPORTANT]
> See lisa on juurutuse kavandamise kontrollnimekiri, mitte Azure'i testitud
> juurutusjuhend. Muutmata kohalik demoprogramm pole
> avalikuks sissetulevaks liikluseks valmis. Kohalikes testides ei kasutatud ühtegi Container Appi, APIM-i poliitikat, välist identiteedi
> pakkujat ega pilve mandaati.

## Mida õpid

- Tuvasta avalik MCP-ressurss ja autoriseerimisserveri väljastaja.
- Kirjelda lüüsis ja taustateenuses vajalikke kontrolle.
- Kavanda vastuvõtutestid enne, kui nimetad juurutuse tootmiskõlblikuks.

## Sihtversioonid ja testitud lähtekood

| Komponent | Sihtversioon |
|---|---|
| MCP spetsifikatsioon | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Vaata [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js Inspectori jaoks | 26.14.0 |

Alusta [kohaliku seadistuse ja Inspectori juhistest](README.md). Tegelik
teostus, mitte teine konfiguratsiooninäide, on võrdlusalus:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registreerib
  tervitustööriista ja loopback-aadresside Host-/ja Origin-lubatud loendid.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  eraldab autoriseerimisserveri ja ressursiserveri filtrid, avaldab
  kaitstud ressursi metaandmed ning valideerib väljastaja, ressursi sihtrühma ja ulatuse.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) määratleb
  kohaliku väljastaja, ressursi ja pordi.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testib kohalike pääsutõendite väljastamist, metaandmeid, autentitud MCP-päringuid ja
  transpordi tagasilükkamise juhtumeid.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontrollib kliendi konfiguratsiooni ning lükkab tagasi valed JWT väljastajad ja sihtrühmad.

Need testid ei tõesta, et lüüs säilitab sama käitumise.
See harjutus ei sisalda juurutatavat APIM-i poliitikat.

## Vali avalik ressurss ja väljastaja

„ **väljastaja** tähistab autoriseerimisserverit, mis pääsutõendeid allkirjastab.
„ **ressursi sihtrühm** tähistab API-t, millele pääsutõend annab juurdepääsu. Kliendi ID
tähistab päringu teinud rakendust; see ei ole MCP-ressursi sihtrühm.

Näiteks järgmised väärtused on kavandamise kohatäited, mitte juurutatud lõpp-punktid:

| Seadistus | Näide | Vajalik kokkulepe |
|---|---|---|
| Avalik MCP-ressurss | `https://mcp.example.com/mcp` | Kliendi `resource` parameeter, JWT sihtrühm, APIM-i sihtrühma kontroll ja taustateenuse sihtrühma kontroll |
| Autoriseerimisserveri väljastaja | `https://login.example.com/tenant` | Pakkuja metaandmed, JWT väljastaja, APIM-i usaldus ja taustateenuse usaldus |
| Nõutav õigus | `mcp.access` | Pääsutõendi õigused ning lüüsi ja/taustateenuse autoriseerimisreeglid |
| Kaitstud ressursi metaandmed | MCP väljakutses avaldatud avalik HTTPS-i URL | Metaandmete `resource` väärtus on avalik MCP-ressurss; `authorization_servers` määrab usaldatud väljastaja |

Kasuta sihtrühmana avaliku MCP-ressursi URI-d ka siis, kui APIM pöördub
teise privaatse taustateenuse hostinime poole. Hoia need väärtused kooskõlas, selle asemel et
nõrgendada valideerimist kliendi ID või sõltumatu API pääsutõendi aktsepteerimiseks.

Näidis kasutab kohalikku kliendi mandaadivoogu, mälus olevat klientide registrit
ja käivitamisel loodud allkirjastamisvõtmeid. Muutes `DEMO_OAUTH_ISSUER` või
`DEMO_OAUTH_RESOURCE` muutuvad demoaadressid; see ei ühenda välist
identiteedipakkujat, salvesta võtmeid püsivalt ega seadista tootmiskeskkonna usaldust.

Tootmiskeskkonna jaoks loo ja valideeri spetsiaalne autoriseerimisserveri
integratsioon koos püsiva võtmete vahetamise ja mandaatide haldamisega enne
juurutamist. Interaktiivsed kliendid vajavad OAuth 2.1 autoriseerimiskoodi voogu
koos PKCE-ga, autoriseerimisvastuse väljastaja valideerimist ja kehtivaid klientide registreerimise
nõudeid, eelistades aegunud DCR-ile CIMD-d. Kohalik masinatevahelise suhtluse
demoprogramm neid interaktiivseid vooge ei rakenda. Järgi
[kehtivaid MCP autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Valmista ette Container Appi piir

Kasuta selle kohandatud Java-serveri jaoks eraldiseisvat konteinerirakendust. Konteineri
majutamine ei lisa ega uuenda automaatselt MCP autoriseerimist.

1. Koosta ja kontrolli projekti kohapeal, kasutades [README-d](README.md), seejärel
   koosta [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) keskkonnas, kus on Docker. Konteineri
   käivitamist kohalikud Maveni testid ei hõlma.
2. Kavanda siseneva liikluse sihtpordiks **8081**, see, mis vastab näidisele. Vaikimisi
   `SERVER_ADDRESS=127.0.0.1` pole konteineri pordi suunamise kaudu ligipääsetav.
   Konteineri sees aadressiga `SERVER_ADDRESS=0.0.0.0` sidumine on vajalik
   sissetuleva liikluse jaoks, kuid ei muuda rakendust avalikuks kasutamiseks valmis olevaks.
3. Jäta SDK päise valideerija alles. Asenda ainult kohaliku keskkonna lubatud loendid
   ülevaadatud, selgesõnaliste taustateenuse/ja lüüsi Host-väärtuste ning heakskiidetud brauseri Origin-väärtustega
   valitud topoloogia jaoks. Ära eemalda valideerimist ega kasuta marsruutimise toimima saamiseks piiramatuid
   metamärke. Usalda edastatud päiseid ainult enda hallatavalt
   lüüsilt.
4. Eelista APIM-i kaudu ligipääsetavat privaatset taustateenust või piira taustateenuse sissetulev liiklus
   ettenähtud lüüsi võrguga. Ära muuda Container Appi avalikult
   ligipääsetavaks pelgalt lüüsi seadistamise lihtsustamiseks.
5. Nõua avalikus piiris HTTPS-i ja valideeri taustateenuse TLS-sertifikaate.
   Hoia mandaate hallatavates saladustes või Key Vaultis, mitte pildikihtides,
   käskudes ega lähtefailides.
6. Lahenda võtmete püsivuse ja pakkujaga integreerimise küsimused enne replikate lisamist.
   Muutmata demo protsessipõhised allkirjastamisvõtmed ei moodusta jagatud identiteedi
   teenust ning muutuvad taaskäivitamisel.

Toetatud majutus- ja siseneva liikluse võimaluste kohta vaata
[MCP-d Container Appsis](https://learn.microsoft.com/azure/container-apps/mcp-overview)
ja [Container Appsi sisenevat liiklust](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Seadista APIM-i piir

Kasuta APIM-i olemasoleva MCP HTTP-lõpp-punkti kaitsmiseks ja marsruutimiseks. Ära eelda,
et hallatava MCP-funktsiooni lubamine uuendab taustateenuse protokolli.

**Valideeri mõlemas piiris.** Seadista sobiv pääsutõendi valideerimise
poliitika, mis kontrollib usaldatud allkirja, väljastajat, aegumisaega, avaliku MCP ressursi sihtrühma
ja nõutavat õigust enne tööriistapäringute suunamist. Arvesta pakkuja tegeliku
ulatuse või rakendusõiguse nõude vorminguga. Jäta taustateenuse JWT ja
õiguste valideerimine sisse ka siis, kui APIM valideerib sama päringu.

APIM-i `validate-jwt` poliitika saab pakkuja OpenID Connecti avastusdokumendi abil
allkirjastamisvõtmed leida. Kasuta tegeliku pakkuja toetatud metaandmeid
ja võtmevahetuse konfiguratsiooni. See demo ei luba OIDC avastamist:
ära eelda, et `/.well-known/openid-configuration` on olemas, ega aja segi
autoriseerimisserveri avastamist MCP kaitstud ressursi metaandmetega.

**Hoia avastamine ligipääsetavana.** Suuna kaitstud ressursi metaandmed nii, et neile pääsemiseks pole
vaja pääsutõendit, mida klient alles hangib. Säilita 401
`WWW-Authenticate` väljakutse ja selle `resource_metadata` URL. Väljakutse
ja metaandmed peavad sisaldama ligipääsetavaid avalikke HTTPS-i URL-e, mitte loopback- ega
privaatseid konteineri aadresse. Kui APIM lükkab päringu tagasi enne, kui see jõuab
taustateenuseni, peab APIM-i enda 401 sisaldama sobivat metaandmete väljakutset.
Hoia autoriseerimisserveri avastamine ja pääsutõendi lõpp-punktid MCP tööriista
marsruudi pääsutõendi nõudest väljas; pääsutõendi lõpp-punkt nõuab endiselt
pakkuja kliendi autentimist.

Kohalik ühendatud demoprogramm koostab metaandmete väljakutse kohaliku väljastaja põhjal,
sest mõlemad rollid jagavad sama lähtekohta. Autoriseerimisserveri
eraldamine MCP-ressursist nõuab selle loogika kohandamist ja lüüsi kaudu testimist;
ainult aadressi omaduste muutmisest ei piisa.

**Säilita protokoll.** Edasta POST-päringud `/mcp`, JSON-sisu, sealhulgas
päringupõhised `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ja
nõutavad sisutüübi läbirääkimise päised. Säilita JSON-RPC vead ja voogedastusega
POST-vastused, asendamata neid sisselogimise HTML-iga, puhverdamata edenemist lõpetamiseni
ega kehtestamata sobimatut ajalõppu. Ära lisa käivituse käepigistust,
seansipäist ega jätkatavat GET-transporti. Ära kasuta autentitud MCP
tulemuste jaoks eri helistajate vahel jagatud vahemälu.

**Ära edasta sõltumatuid pääsutõendeid.** Sama MCP-ressursiga seotud kandjapääsutõendi
võib APIM-i kaudu jõuda selle enda MCP taustateenuseni, kus seda uuesti valideeritakse.
See on lüüsi kaudu edastamine ühe loogilise ressursi jaoks, mitte luba aktsepteerida
teise API jaoks väljastatud pääsutõendit või edastada seda järgmisele teenusele. Hangi
järgmiste teenuste jaoks eraldi autoriseeritud, õige sihtmärgiga mandaadid.
Ära kunagi keela taustateenuse valideerimist ega asenda sihtrühma kontrolle selleks, et pääsutõend
aktsepteeritaks.

Vaata [MCP juurdepääsu kaitsmine APIM-is](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
ja [validate-jwt-poliitika viidet](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Juurutuse vastuvõtukontrolli nimekiri

Käivita need kontrollid avaliku lüüsi kaudu ning salvesta tegelikud käsud
ja väljundid enne, kui kirjeldad juurutust toimivana:

- Puuduva pääsutõendi korral tagastatakse 401 koos ligipääsetava kaitstud ressursi metaandmete
  väljakutsega; metaandmed määratlevad avaliku ressursi ja usaldatud väljastaja.
- Vale väljastaja, sihtrühm, õigused, aegunud pääsutõendid ja kehtetud allkirjad
  lükatakse tagasi nii APIM-is kui ka taustateenuses. Ükski alternatiivne marsruut ei jäta kontrolle vahele.
- Praeguse protokolliga autoriseeritud klient avastab serveri, loetleb ja kutsub
  `hello`tööriista ning saab APIM-i kaudu oodatud tervituse.
- Toorvastustes säilib `resultType`; toetamata versioonid lükatakse tagasi;
  Origin-/ja Host-kaitsed ning ainult POST-i lubav käitumine jäävad toimima.
- Kasutusel olev voogedastus säilitab edenemise ja lõpetamise. Lüüsivahemälu,
  CORS, veapoliitikad ja ajalõpud ei muuda MCP lepingut.
- Taaskäivitamise, allkirjastamisvõtmete vahetamise ja replikate testid säilitavad ettenähtud
  autoriseerimiskäitumise ega avalda pääsutõendeid logides.

Kohaliku Java ja Inspectori tulemused kehtivad ainult kohaliku näidise kohta; need ei
tõesta Azure'i juurutuse käitumist. Kontrolli Azure'i ressursse, marsruutimist, poliitikaid,
pakkuja usaldust ja juurutuskulusid enda seadistatud juurutuse põhjal.

## Kontrolli ja järgmine samm

Kui lüüs valideerib pääsutõendit, kas taustateenus võib enda sihtrühma ja
õiguste kontrollid vahele jätta? Ei. Rakenda ja kontrolli autoriseerimist mõlemas piiris.
See lisa on kavandamisharjutus, mitte juurutusjuhend. Tagasi edasijõudnute teemade
[indeksi juurde](../README.md) et valida mõni teine 5. etapi teema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->