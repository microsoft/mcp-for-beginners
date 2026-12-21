# Turvalise täiustatud MCP-rakenduse loomine

See õppetund on mõeldud kasutamiseks koos [MCP spetsifikatsiooniga 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythoni näidetes kasutatakse versioone **3.13.17** ja `mcp` **2.3.0**. kaitstud Java näites kasutatakse
Java versiooni **25.0.5.1+2**, Spring AI-d **2.1.0**, ja MCP Java SDK-d **2.2.0**.
Vaadake täieliku seadistuse kohta [Pythoni versioonipiiranguid](../../../../05-AdvancedTopics/requirements.txt) ja
[OAuthi näidet](../mcp-oauth2-demo/README.md) .

**5. etapp · edasijõudnutele · hinnanguliselt 60–120 minutit**, v.a seadistamine, allalaadimised
ja pilvekeskkonna ettevalmistamine. Läbige esmalt [mooduli 02 turbeosa](../../02-Security/README.md),
[lihtautentimise](../../03-GettingStarted/11-simple-auth/README.md),
ja [OAuthi](../mcp-oauth2-demo/README.md) ning
[Entra ID](../mcp-security-entra/README.md) õppetunnid 3. etapis.

Autoriseerimisotsuse käigus hinnatakse, kas autentitud helistajal on lubatud teha
toimingut. Nõusolek dokumenteerib isiku antud loa, kuid see ei asenda serveripoolset
autoriseerimiskontrolli. Serveripoolne päringuvõltsimine (SSRF) esineb siis, kui
ründaja paneb serveri päringut tegema soovimatusse võrguaadressi.
Saidiülene päringuvõltsimine (CSRF) meelitab brauserit saatma soovimatut
päringut kasutaja olemasolevate mandaatidega.
Mitme edasi-tagasi päringuga päring (MRTR) võimaldab serveril enne kliendi toimingu kordamist
vastusega täiendavat sisendit küsida.

## Õpieesmärgid

- Eristada autentimist, autoriseerimist, nõusolekut ja mudeli ohutust.
- Rakendada ajakohast OAuthi avastust ja ressursile suunatud pääsuloa nõudeid.
- Vältida segaduses asetäitja käitumist, pääsuloa edastamist, SSRF-i ja käepidemete väärkasutust.
- Piirata tööriistade käivitamist ja käsitleda hangitud juhiseid ebausaldusväärsete andmetena.
- Kavandada töökorralduse seiret ja tarneahela kontrolle, väitmata nende katvuse kohta enamat, kui tegelikult on.

## Usalduspiiride tuvastamine

MCP host sisaldab kliendikomponente, mis suhtlevad serveritega. Mudel võib
pakkuda tööriistakutset, kuid host ja server vastutavad endiselt reeglite täitmise eest.
Tööriistade kirjeldused, viibad ja väljundi märkused ei ole autoriseerimine.
Autentige helistaja, kontrollige toimingu õigusi ja valideerige selle
argumendid, hankige nõutud nõusolek ning alles seejärel käivitage toiming.

stdio puhul käivitab host kohaliku protsessi ja annab mandaadid edasi
keskkonna või saladuste haldamise mehhanismi kaudu. HTTP OAuthi vood ei ole stdio
autentimismehhanism. Ka kohalik protsess vajab failisüsteemi eraldatust,
vähimaid õigusi ja üle vaadatud käivitussätteid.

## HTTP autoriseerimise kontrollnimekiri

Kasutage normatiivset
[autoriseerimise spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
koos
[turbe parimate tavadega](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Piir | Nõutav rakenduskäitumine |
| --- | --- |
| Ressursi avastamine | RFC 9728 metaandmed ja avalik 401-väljakutse |
| Väljastaja avastamine | Valideerige RFC 8414/OpenID Connecti väljastaja metaandmed |
| Brauserivoog | PKCE S256, state ja täpselt registreeritud ümbersuunamise URI-d |
| Pääsuloa sihtimine | RFC 8707 `resource` kanoonilise MCP ressursi jaoks |
| Autoriseerimisvastus | Siduge eeldatav väljastaja; valideerige olemasolev `iss` |
| Reklaamitud `iss` tugi | Lükake puuduv väärtus tagasi `iss` kui tuge reklaamitakse |
| Pääsuloa valideerimine | Allkiri, väljastaja, sihtrühm, aegumine, ulatused või rollid |
| Mandaatide talletamine | Eraldage mandaadid autoriseerimisserveri väljastaja järgi |
| Kliendi registreerimine | CIMD või eelregistreerimine; DCR on aegunud |

Kasutage interaktiivsete klientide jaoks PKCE S256-ga autoriseerimiskoodi voogu. Lisage
RFC 8707 `resource` nii autoriseerimis- kui ka pääsuloa päringusse. Salvestage
PKCE-tehinguga seotud eeldatav väljastaja ja võrrelge olemasolevat vastust
`iss` enne koodi lunastamist täpse stringivõrdluse abil. Kui metaandmetes on määratud
`authorization_response_iss_parameter_supported: true`, lükake tagasi ka puuduv
`iss` väärtus. Valideerige pääsuluba ja toimingupõhised õigused iga
ressursipäringu korral, mitte ainult avastamise ajal.

Eelistage toetuse korral kliendi ID metaandmedokumente (CIMD) või kasutage
eelregistreerimist. Ärge kasutage kliendi mandaate pärast väljastaja muutumist uuesti.

CIMD ei muuda suvalisi HTTPS-metaandmeid ohutuks. Piirake allalaadimise suurust ja kestust,
valideerige ümbersuunamised, lahendage sihtaadressid ja valideerige need uuesti ning blokeerige
era-, tagasiside- ja lingiaadressid ning pilvemetaandmete sihtkohad, välja arvatud juhul, kui eraldi
kohaliku arenduse reeglid neid selgesõnaliselt lubavad. Rakendage samu SSRF-i
kontrolle ressursi metaandmete, väljastaja metaandmete ja tööriistade algatatud URL-ide päringute puhul.

Avalikud kliendid ei saa kliendi saladust turvaliselt hoida. Konfidentsiaalsed kliendid peavad kaitsma
oma mandaate, eelistatavalt hallatava identiteedi või turvalise mandaadisalve abil.
Ärge kasutage autentimiseks mudeli võimet saladust korrata.

## Pääsuluba ei tohi edasi anda

MCP server peab tagasi lükkama pääsuloa, mis pole väljastatud selle enda ressursi sihtrühmale.
Ärge võtke vastu Microsoft Graphi või Foundry jaoks mõeldud pääsuluba ega edastage seda
muutmata kujul edasi. Hankige eraldi allavoolu mandaat selgesõnaliselt
lubatud vahetuse, delegeeritud voo või töökoormuse identiteedi kaudu. Rakendage nii
MCP toimingu autoriseerimist kui ka allavoolu API autoriseerimist.

OAuthi puhverserverina tegutsedes hankige **enne voo algatamist** igalt kliendilt
nõusolek. Siduge nõusolek kasutaja, kliendi ID, ulatuste ja täpse
ümbersuunamise URI-ga. Ülesvoolu teenusepakkuja olemasolev nõusolekuküpsis ei anna
luba uuele registreeritud MCP kliendile. Kasutage brauseri nõusoleku puhul CSRF-kaitset, ühekordset state-väärtust, turvalisi
küpsiseid ja raamides kuvamise vastaseid kontrolle.

## Olekuta ei tähenda õigusteta

Praeguses põhituumas pole protokolliseanssi ega lähtestamise käepigistust.
Iga päring sisaldab versiooni ja võimalusi väljal `_meta`; HTTP marsruutimisel kasutatakse
`Mcp-Method` ja `Mcp-Name` vajaduse korral. Need väljad on ebausaldusväärsed metaandmed,
mitte identiteet. Ärge kunagi autoriseerige kliendi nime, ühenduse ID ega meelde jäetud
seansi põhjal.

Näide [konteksti kohta](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstreerib selgesõnalisi
serveri loodud käepidemeid koos aegumise, tühistamise ja omaniku kontrolliga. Näites kasutatav OS-i kasutaja
sidumine kehtib ainult kohaliku stdio puhul. Kaugserver peab siduma käepidemed
valideeritud põhisubjektiga ning autoriseerima iga kasutuse uuesti jagatud salvesti alusel. Äraarvamise
raskus üksi ei ole autoriseerimine.

MRTR `requestState` on kliendi tagastamisel ründaja kontrolli all.
Kaitske äriloogikat mõjutavat olekut tervikluse, põhisubjekti, toimingu,
parameetrite ja aegumise sidumisega. Lisage ühekordsete toimingute jaoks serveripoolne ühekordse kasutuse kontroll.
Ärge käsitlege vormiandmete küsimist autentimise või kõrvalmõju heakskiidu asendusena.
ega kasutage seda nende asemel.

## Kohaliku transpordi kontrollid

HTTP prooviserver [HTTP näidisserver](../../../../05-AdvancedTopics/samples/http_server.py) seotakse aadressiga `127.0.0.1`
ning kasutab selgesõnalisi Host- ja Origin-lubatud loendeid. See pakub ainult aritmeetikat
ja see **ei ole** turvaline tootmislõpp-punkt. Loopback- ja Origin-kontrollid
aitavad DNS-i ümbersuunamist leevendada, kuid ei asenda autentimist.

Kasutage [OAuthi tervitust](../mcp-oauth2-demo/README.md) kaitstud kohaliku
masina-masina voo jaoks. Selle testid kontrollivad tegelikku pääsuloa väljastamist, vale
ressursi tagasilükkamist, väljastaja ja sihtrühma kontrolli ning ametlikke SDK tööriistakutseid.
See ei ole tootmiskõlblik autoriseerimisserver ega brauseri sisselogimise lahendus.

## Mudeli ja tööriistade ohutus

Käsitlege otsingukatkeid, dokumente, tööriistade väljundit ja agendi argumente
ebausaldusväärsete andmetena. Hoidke juhised eraldi, säilitage päritoluteave, lubage ainult
kindlad tööriistad ja sihtkohad ning nõudke tundlike toimingute jaoks selgesõnalist heakskiitu.
Piirake sisendi ja väljundi suurust, samaaegsete toimingute arvu, käitusaega ja teenusepakkuja kulusid.
Kasutage käivitatavate töökoormuste jaoks protsessi/või konteineri isoleerimist; ärge esitage algajatele mõeldud näites piiranguteta
kesta ega failide kirjutamise tööriista.

Microsoft Prompt Shields ja Azure AI Content Safety võivad lisada tuvastussignaale,
kuid need ei tõenda kaitset viibasüstide vastu ega moodusta autoriseerimise
piiri. Enne nende lubamist testige valepositiivseid ja valenegatiivseid tulemusi, katkestusi ning andmete säilitamise
nõudeid. Siin ei väideta, et Content Safetyga oleks loodud reaalajas integratsioon.
sealsamas.

## Seire ja tarneahel

Kirjutage stdio logid stderr-i ning kasutage juurutuste jaoks OpenTelemetryt või oma heakskiidetud telemeetria
torujuhet. Eemaldage logidest pääsuload, päringustringi API-võtmed, isiklik
sisu ja teenusepakkuja töötlemata erandid. Salvestage toimingute nimed, ohutud oleku
koodid, kestused, korrelatsiooniidentifikaatorid ja poliitikaotsused. Piirake
juurdepääsu telemeetriale ja määrake säilitusaeg teadlikult.

Kinnitage sõltuvuste versioonid, vaadake üle ülesvoolu väljalasked, kasutage algupärast sõltuvuste skannimist
ning hoidke testitud lukustusfaile, kui ökosüsteem neid kasutab. Edukas ühiktest
ei tõenda sõltuvuste skannimise katvust. Vaadake teatatud
turbeleide üle hoidla privaatse turbeprotsessi kaudu.

## Harjutused ja tõendid

Käivitage kaustas `05-AdvancedTopics`:

```powershell
python -m pytest tests -q
```

Kontrollige sihitud teste vale omaniku/ja aegunud käepidemete, vigase Hosti ja
Origini, protokolliversiooni vigade, teenusepakkuja tõrgete ja selgesõnalise Foundry
heakskiidu kohta. Käivitage eraldi Java näidise testid selle kaustas, nagu dokumenteeritud.
Need kontrollivad käitumist, kuid ei asenda sissetungimistesti ega turbesertifikaati.
Need kontrollid ei hõlma Entra, välise OAuthi, Azure'i juurutuse ega
turvateenuste päringuid; nende jaoks on vaja seadistatud ressursse ja mandaate.

## Kontrolli ja tee kokkuvõte

Kas teise API jaoks mõeldud OAuthi pääsuloast piisab selle MCP ressursi kutsumiseks? Ei.
Valideerige pääsuloa kavandatud sihtrühma ja iga toimingu jaoks nõutavat õigust.
Avastamise metaandmed ja kliendi antud käepide ei tõenda identiteeti.

## Edasi

**Eelmine:** [skaleerimine](../mcp-scaling/README.md) ·
**Järgmine:** [veebiotsing](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->