# Microsoft Entra ID ja MCP autoriseerimine

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kohalikes Pythoni harjutustes kasutatakse Pythonit **3.13.17**, `mcp` **2.3.0**, ja
`azure-identity` **1.27.0**. Kaitstud
[Java näites](../mcp-oauth2-demo/README.md) kasutatakse Javat **25.0.5.1+2**,
Spring AI-d **2.1.0**, ja MCP Java SDK-d **2.2.0**.

**3. etapp · Kesktase · Hinnanguliselt 60–120 minutit**, välja arvatud seadistamine,
allalaadimine ja pilveressursside ettevalmistamine. Kõigepealt läbige [mooduli 02 turvalisuse õppetund](../../02-Security/README.md),
[lihtsa autentimise õppetund](../../03-GettingStarted/11-simple-auth/README.md),
ja [kohaliku OAuthi õppetund](../mcp-oauth2-demo/README.md).

Microsoft Entra ID on identiteedipakkuja. See väljastab tokeneid, mida eraldi
seadistatud MCP server saab valideerida; üksnes rakenduse registreerimine ei
kaitse lõpp-punkti.

Alljärgnevas töövoos kasutatakse järgmisi termineid:

| Termin | Tähendus |
| --- | --- |
| Väljastaja | Autoriseerimisserver, mis tokeni väljastas |
| Sihtauditoorium | Ressurss, mille jaoks token on mõeldud |
| Ulatus või roll | Toimingu jaoks taotletud või antud õigus |
| JWT | JSON Web Token, mis sisaldab allkirjastatud väiteid, näiteks väljastajat ja sihtauditooriumi |
| OIDC | OpenID Connect, OAuthile rajatud identiteedikiht |
| SSRF | Serveripoolne päringuvõltsing, mille korral server suunatakse pärima soovimatut sihtkohta |
| PKCE | Proof Key for Code Exchange, mis seob autoriseerimiskoodi selle taotlenud kliendiga |
| CIMD | Client ID Metadata Documents, viis kliendi registreerimisandmete avaldamiseks |
| DCR | Dynamic Client Registration, kehtivas MCP spetsifikatsioonis iganenuks märgitud registreerimismehhanism |

## Õpieesmärgid

- Eristada avalikke ja konfidentsiaalseid OAuthi kliente MCP serveritest.
- Kavandada MCP kaugressursi Entra registreeringud.
- Valideerida iga toimingu puhul sihtauditoorium, väljastaja, ulatused ja rakenduserollid.
- Eristada MCP autoriseerimist järgnevate Foundry teenuste identimisteabest.
- Testida kohalikke autoriseerimispiire enne identimisteabest sõltuvat juurutust.

## Rollid ja töövoog

MCP server on kaitstud ressurss. MCP klient hangib
selle ressursi jaoks juurdepääsutokeni. Entra ID on väline identiteedi- ja
autoriseerimisteenuse pakkuja; mudel ei ole ükski neist komponentidest.

Töölaua- või veebirakendus on tavaliselt **avalik klient**, olenemata sellest, kas selle
MCP server on kohalik või kaugserver. See ei saa kliendisaladust turvaliselt salvestada.
Kaitstud identimisteabega deemon on **konfidentsiaalne klient**. Ainuüksi serveri
asukoht ei määra kliendi tüüpi.

Interaktiivse HTTP-kliendi puhul:

1. Lugege serveri 401-väljakutset ja standardile RFC 9728 vastavaid kaitstud ressursi metaandmeid.
2. Avastage valitud autoriseerimisserver valideeritud OAuthi/OIDC metaandmete kaudu.
3. Kasutage eelregistreeritud klienti või CIMD-d, kui teenusepakkuja seda toetab.
4. Taotlege autoriseerimiskoodi koos PKCE S256, olekukaitse ja
   selle MCP ressursi jaoks mõeldud RFC 8707 `resource` indikaatoriga.
5. Enne koodi vahetamist võrrelge autoriseerimisvastuses võimaluse korral leiduvat
   `iss` registreeritud väljastajaga täpselt. Kui metaandmed annavad teada väljastaja
   toest, lükake tagasi ka vastus, milles puudub `iss` .
6. Lisage tokenipäringusse sama ressursiindikaator.
7. Saatke sihtauditooriumiga seotud juurdepääsutoken iga MCP HTTP-päringuga.

Ärge normaliseerige autoriseerimisvastuse väljastajat enne võrdlemist.
Salvestage identimisteave selle väljastanud autoriseerimisserveri, mitte üksnes
serveri kuvatava nime alla. DCR on iganenuks märgitud; kui säilitate selle ühilduvuse huvides,
kasutage õiget `application_type` ja väljastajaga seotud registreerimist.

Entra rakenduste registreeringud ja toetatud tokeniparameetrid sõltuvad teie
rentnikust ja valitud töövoost. Valideerige integratsioon kehtivate
Entra ja MCP juhiste alusel; ärge väitke protokollile vastavust üksnes seetõttu, et
üldine OAuthi esitajatoken töötab.

## Seadistage kaugressurss läbimõeldult

Registreerige ressursirakendus ja tehke kättesaadavaks kitsa ulatusega delegeeritud
õigused ja/või rakenduserollid. Registreerige klient eraldi
sobiva avaliku/konfidentsiaalse tüübiga ja täpsete ümbersuunamise URI-dega. Kasutage
rentnikupõhist usaldusväärset väljastajat, välja arvatud juhul, kui olete sõnaselgelt rakendanud ja
testinud mitme rentniku usalduspoliitikat.

Ressursiserver peab valideerima JWT allkirja väljastaja
usaldusväärsete võtmete alusel, väljastaja, eeldatava sihtauditooriumi, ajaväited ning ulatused või rollid,
mida iga tööriist nõuab. Mis tahes tuttava rentniku tokeni aktsepteerimisest
ei piisa. Salvestage võtmed turvaliselt vahemällu ja toetage nende vahetamist; ärge keelake allkirja
ega kehtivusaja valideerimist, kui metaandmete hankimine nurjub.

Avaldage korrektsed kaitstud ressursi metaandmed ja asjakohane väljakutse
oma MCP rakenduse või lüüsi kaudu. Ainuüksi Entra rakenduse registreerimine
ei avalda teie MCP lõpp-punkti jaoks RFC 9728 metaandmeid.

## Transpordi- ja rakendustaseme kaitsemeetmed

Teenindage kaug-lõpp-punkte HTTPS-i kaudu. Kohaliku HTTP korral siduge server aadressiga `127.0.0.1` ja
valideerige Host ja Origin selgesõnaliste lubamisloendite alusel, et leevendada DNS-i
taassidumise ohtu. Käsitlege OAuthi/CIMD metaandmete hankimist SSRF-i riskipiirina, kontrollides muu hulgas
ümbersuunamisi ja DNS-i korduslahendamist.

Ärge edastage saabuvat Foundry või Graphi tokenit MCP-le ega MCP tokenit
muutmata kujul järgnevale ressursile. Hankige järgneva teenuse jaoks eraldi volitatud
identimisteave. Kui tegutsete OAuthi puhverserverina, nõudke iga kliendi jaoks kasutaja nõusolekut
enne ülesvoolu töövoogu; olemasolevast ülesvoolu nõusolekuküpsisest ei piisa.

MCP on olekuta: kliendi metaandmed ei ole identiteet. Kui rakendus salvestab
päringute vahel olekut, siduge juurdepääs valideeritud kutsujaga ja kontrollige
autoriseerimist igal kasutuskorral uuesti. 5. etapi [turvalisuse kontroll-loendis](../mcp-security/README.md)
käsitletakse pidemeid ja mitmest päringu-vastuse voorust koosnevaid päringuid üksikasjalikumalt.

## Harjutage autoriseerimispiiri kasutamist

Kasutage [OAuthiga kaitstud MCP tervitust](../mcp-oauth2-demo/README.md) et õppida tundma metaandmeid,
ressursiga seotud tokeneid, väljastaja/sihtauditooriumi kontrolli ning tänapäevaseid tööriistakutseid.
Selle protsessisisene autoriseerimisserver on kohalik masinatevahelise suhtluse testseadis,
**mitte Entra ID**, ning see ei rakenda brauseripõhist PKCE-d ega CIMD-d.

Näide [Foundry bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
kasutab `DefaultAzureCredential` eraldi pilveühenduse jaoks ja
ametlikku tänapäevast MCP klienti kohaliku alamprotsessi jaoks. Selle testid asendavad Foundry
testimitatsiooniga ning kontrollivad kinnitamise ja puhastamise piire ilma identimisteabeta.

Kohalik harjutus ei hõlma tegelikku Entra sisselogimist, rentniku nõusolekut, välise
autoriseerimisserveri avastamist ega Azure'i juurutust. Need nõuavad
seadistatud rentnikku ja ressursse. Tehke need testid enne, kui kirjeldate
juurutust Entra ID-ga kaitstuna.

## Harjutus

Dokumenteerige kavandatud väljastaja, MCP ressursi URI/sihtauditoorium, delegeeritud ulatused või
rakenduserollid, ümbersuunamise URI ja kliendi tüüp. Testige vale väljastaja, vale
sihtauditooriumi, aegunud tokeni, puuduva ulatuse, muutunud metaandmete ja keeldutud nõusoleku juhtumeid.
Ärge kunagi kleepige päris tokeneid lähtekoodi, märkmikesse, testandmetesse ega probleemikirjeldustesse.

Kohalikuks kontrolliks vaadake uuesti OAuthi näite käsku `mvn clean verify` .
Selle testid peaksid lõppema tulemusega `BUILD SUCCESS` ja näitama ressursiga seotud
autoriseerimist ilma Entra rentnikuta. Kui kohalik kontroll nurjub, kasutage Maveni
veateadet ja OAuthi õppetunni tõrkeotsingu juhiseid enne jätkamist.

## Kontrollige oma arusaamist

Kas teie rentniku kehtiv token annab automaatselt õiguse kasutada iga MCP tööriista?
Ei. Server peab ka valideerima ettenähtud sihtauditooriumi ja kontrollima iga toimingu jaoks
nõutavaid ulatusi või rolle. Kohalik harjutus ei kontrolli
tegelikku Entra juurutust.

## Viited

- [MCP autoriseerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP turvalisuse parimad tavad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsofti identiteediplatvorm](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra autentimine](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Mis edasi

**Eelmine:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Järgmine:** [MCP teostuste testimine](../../03-GettingStarted/08-testing/README.md),
seejärel juurutamine.
Vaadake uuesti [Foundry agendi integratsiooni](../mcp-foundry-agent-integration/README.md)
5. etapis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->