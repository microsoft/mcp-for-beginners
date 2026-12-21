# Juhtumiuuring: sotsiaalvõrgustikesse avaldamine kaug-MCP-serveriga agendist

> **Vastutusest loobumine:** Sotsiaalvõrgustikesse saavad postitusi avaldada mitu teenust ja avatud lähtekoodiga projekti, samuti võib meeskond iga võrgustiku API otse integreerida. Allpool toodud stsenaarium on üks läbimängitud näide sellest, kuidas **kirjutamisvõimeline kaug-MCP-server** saab olla kavandatud ja kasutusele võetud. Publora on kommertsteenus, millel on tasuta pakett; siin kirjeldatud põhimõtted kehtivad kõigi MCP-serverite puhul, mis teevad kasutaja nimel pöördumatuid toiminguid.

## Ülevaade

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Kestus:** 20–40 minutit, konto seadistamise aega arvestamata.
Läbi [dokumentatsiooni juhtumiuuring](./docs-mcp/README.md) ja tutvu
[turbeosaga](../02-Security/README.md). See on paberil tehtav harjutus; selleks
pole vaja Publora kontot ega juurdepääsu sotsiaalvõrgustikule.

Kirjutamisvõimeline *kirjutamisvõimeline* tööriist muudab andmeid või teeb välise toimingu. Mustand
ei ole sama mis serveri jõustatud kinnitusetapp. *Idempotentsus* tähendab, et sama päringu kordamisel saavutatakse dokumenteeritud lepingu kohaselt soovitud tulemus ainult üks kord.
sama päringu kordamisel saavutatakse dokumenteeritud lepingu kohaselt soovitud tulemus ainult üks kord.
OAuth võimaldab kasutajal anda rakendusele piiratud juurdepääsu ilma parooli
jagamata. PKCE (Proof Key for Code Exchange) aitab kaitsta OAuthi
autoriseerimiskoodi pealtkuulamise eest.

## Õpieesmärgid

- Eristada mustandit serveri jõustatud kinnitustõkkest.
- Teha kindlaks, milline on turvaline käitumine, kui avaldamispäringu tulemus pole kindel.

Allpool kirjeldatud toote võimalused põhinevad tarnija
[README-l revisjonis baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Lähtekoodi hetktõmmis ja majutatud teenus erinevad. Majutatud protokolli, avaldamise,
korduskatsete ega testimise käitumist pole siin kontrollitud; samuti pole kinnitatud, et kumbki
versioonidest rakendab MCP 2026-07-28 spetsifikatsiooni.

Agent võib koostada postituse mitme võrgustiku jaoks, millest igaühel on oma API ja
meedianõuded. Avaldamistööriist saab teha järgmise sammu, kuid ekslik kõne
võib sisu avalikuks teha. See juhtum keskendub sellise kirjutustoimingu kaitsemeetmetele.

## Stsenaarium

Väike arendajasuhete meeskond koostab postitusi agendis (Claude, VS Code, Cursor — klient pole oluline). Nad soovivad, et agent:

- näeks, millised sotsiaalmeediakontod on meeskond ühendanud,
- koostaks postituse ja jätaks selle mustandina inimese kinnitust ootama,
- lisaks pildi,
- ajastaks selle valitud ajal mitmesse võrgustikku
- ning annaks hiljem teada, kuidas postitusel läks.

Oluline on see, et nad soovivad, et agent *ei saaks* katsetamise ajal kogemata avaldada.

## Kasutatavad tööriistad

- [Publora MCP Server](https://github.com/publora/mcp-server) — tarnija
  dokumenteerib majutatud Streamable HTTP teenuse, millel on avaldamise, ajastamise,
  meedia- ja kontotööriistad. Selle praeguses README-s on kirjas, et LinkedIni analüütika
  on saadaval REST API kaudu, **mitte** majutatud MCP kaudu. Registrikirjed ja
  tööriistade nimed ei tõenda protokollile vastavust ega autoriseerimise turvalisust.

## Kontseptuaalne töövoog

Alljärgnev jada kirjeldab kavandatud töövoogu, mitte kontrollitud majutatud
täitmist. Enne mis tahes toimingule toetumist kontrolli praeguseid tööriistade skeeme ja õigusi.
Selle õppetunni jaoks ära ühenda kontot ega avalda postitust.

1. **Ühenda server.** Tarnija dokumenteerib brauseripõhise sisselogimise toetatud
   OAuthi klientide jaoks ning API-võtmed teiste keskkondade jaoks. Peata töötlus ilma kasutajaliideseta ei
   tähenda iseenesest, et OAuthi ei toetata. Kontrolli kliendi ja
   serveri tegelikke võimalusi; ära lisa mandaate sissekannetesse, mida versioonihalduses hoitakse.
2. **Loetle ühendused.** Agent kutsub `list_connections` ning saab vastuseks ühendatud kontod koos nende identifikaatoritega.
3. **Koosta mustand.** Agent kutsub `create_post` *ilma* ajastatud kellaajata. Postitus salvestatakse mustandina — midagi ei avaldata.
4. **Lisa meedia.** Avalike piltide URL-id edastatakse sama kutsega; server laadib need alla ja valideerib.
5. **Ajasta.** Pärast inimese kinnitust `update_post` määrab olekuks ajastatud ja lisab ISO 8601 ajatempli.
6. **Mõõda.** Tee kindlaks, millised statistikatööriistad on sinu võrgustiku jaoks saadaval.
   Tarnija dokumenteerib `post_stats` toetatud Mastodoni ja Bluesky kontode jaoks;
   LinkedIni analüütika puhul kasuta selle REST API dokumentatsiooni, selle asemel et eeldada,
   et vanem `linkedin_post_stats` MCP-tööriist on majutatud teenuses endiselt olemas.

## Näidisprompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaidi vooskeem

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Tehniline teostus

Allpool toodud õppetunnid on nõuded, mille alusel hinnata kirjutamisvõimelist
integratsiooni, mitte väited selle kohta, et käivitamata tarnijakäitumist oleks kontrollitud.

### Avatud avastamine, autentitud käivitamine

Teostus võib teha tööriistade skeemid avalikuks, nõudes samas käivitamiseks autoriseerimist,
või võib kaitsta mõlemat. Ära eelda, et Publora lubab
anonüümset juurdepääsu `tools/list`: avaldatud lähtekoodi hetktõmmis nõuab enne
MCP-päringute käsitlemist API-võtit
([lähtekood](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Praeguse protokolli kohase teostuse jaoks kasuta iga päringu metaandmeid ja
`server/discover`, mitte `initialize` käepigistust. OAuthiga kaitstud toimingute puhul järgi
praeguse spetsifikatsiooni `401` väljakutse, kaitstud ressursi metaandmete
ja autoriseerimisserveri tuvastamise nõudeid. Avatud avastamine on juurutusvalik,
mitte luba tööriista käivitamiseks.

### Registreerimine: dünaamiline kliendi registreerimine ja selle asendaja

Tarnija dokumenteerib brauseripõhise OAuthiga sisselogimise, kuid majutatud metaandmeid, PKCE-d,
värskendustokeni käitumist ega registreerimismehhanisme pole siin kontrollitud.
Enne registreerimisvoo valimist vaata üle tegelikud kaitstud ressursi metaandmed ning seotud
autoriseerimisserver.

Dünaamiline kliendi registreerimine (DCR) võimaldab kliendil registreeruda autoriseerimis
serveris. MCP 2026-07-28 puhul käsitle seda aegunud ühilduvusfunktsioonina.
Soovitatav alternatiiv on Client ID Metadata Document (CIMD): klient
majutab oma metaandmed HTTPS-URL-il, mida kasutatakse selle `client_id`jaoks. Toetatud on ka eelregistreerimine. Kliendid valideerivad autoriseerimisvastuse väljastaja, kasutavad PKCE-d
ning küsivad tokeneid ettenähtud ressursi jaoks. Enne CIMD toe eeldamist kontrolli tegelikku serverit.
ning küsivad tokeneid ettenähtud ressursi jaoks. Enne CIMD toe eeldamist kontrolli tegelikku serverit.
Enne CIMD toe eeldamist kontrolli tegelikku serverit.

### Tööriistade annotatsioonid pole iluasjad

Lisa oma teostuse tööriistadele kasulikud pealkirjad ja asjakohased vihjed:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, ja `openWorldHint`.

kliendid võivad neid vihjeid kasutada kinnituse valikute esitamisel. Need on
usaldamatud vihjed, mitte autoriseerimine ega kinnituse jõustamine; server peab oma reegleid ise jõustama.
Kontrolli iga konnektorikataloogi kehtivaid ülevaatusnõudeid,
selle asemel et eeldada universaalset eeskirja.

### Muuda identifikaatorite väljamõtlemine võimatuks

Kopeeri platvormi identifikaatorid `list_connections` selle asemel et neid ära arvata.
Valideeri oma serveris need identifikaatorid ja nende omandiõigus enne postituse muutmist
või avaldamist. Tarnijapoolset tagasilükkamiskäitumist pole siin kontrollitud.

Tundmatud või autoriseerimata identifikaatorid tuleb tagasi lükata, mitte arvatud väärtuse alusel tegutseda.

### Tõrku enne avaldamist ja kuva juhiseid sisaldav teade

Mõni võrgustik nõuab meediat. Valideeri platvormipõhised nõuded enne
ajastamist ning tagasta viga, mis nimetab puuduva nõude.

Näiteks „Instagram nõuab meediat — lisa pilt või video” on
kasulikum kui üldine `400` veateade.

### Muuda korduskatsed ohutuks

Ära eelda, et `create_post` või `update_post` aktsepteerib või jõustab idempotentsusvõtit: nende majutatud käitumist ei kontrollitud.
Tee kindlaks praegused skeemid ja loe teenusepakkuja korduskatsete leping läbi. Kui ajalõpu tõttu on avaldamise
tulemus ebaselge, kontrolli enne korduskatset olemasolevat postitust, selle asemel et luua
veel üks.
veel üks.

Sinu hallatava serveri puhul võta vastu idempotentsusvõti, seo see kutsuja ja
päringuga, lükka vastuoluline korduskasutus tagasi ning väljasta identse
korduskatse korral salvestatud tulemus uuesti. Enne selle garantii usaldamist testi duplikaat- ja samaaegseid päringuid võltsitud avaldamis
teenusepakkujaga.

### Võimalda testimist nii, et midagi ei avaldata

Kasuta kirjutustoimingute testimisel teenusepakkuja dokumenteeritud testkeskkonda või võltsitud avaldajat.
Väljamõeldud sihtväärtus ei ole turvapiire; ära eelda, et see
takistab avaldamist.

Sinu hallatava serveri puhul hoia testimandaadid ja sihtkohad
tootmiskeskkonnast lahus, testi kinnituste ja duplikaatpäringute käsitlemist ning veendu, et
avaldaja ei saanud päringut päris kontole. Ära tee muudatusi tekitavaid katseid
pelgalt selleks, et uurida, kas dokumenteerimata tühitoiming on olemas.

## Harjutamine ja kontroll

Koosta ülaltoodud stsenaariumi põhjal kolmeastmeline ettepanek: näita mustandit ja
sihtkohta inimesele, salvesta kinnitus ja ajasta seejärel kinnitatud sisu.
Oletame nüüd, et ajastamiskutse aegub. Ära saada pimesi teist kirjutuspäringut:
kõigepealt kontrolli olemasolevat postitust ja teenusepakkuja korduskatsete lepingut. Prompt
üksi ei jõusta kinnitamist; seda peab jõustama reeglikihi või eraldi mandaatidega.
Kui kirjutuskaitstud avastamispäring ebaõnnestub, kontrolli teenusepakkuja autentimis- ja

protokollidokumentatsiooni. Ära kontrolli õigusi päriskontole avaldades.
Kui dokumenteeritud testkeskkonda pole, tee see harjutus paberil.
Kui dokumenteeritud testkeskkonda pole, tee see harjutus paberil.

## Kokkuvõte

- Avaldamine viidi brauserist samasse vestlusse, kus sisu kirjutatakse, ning esmalt mustandi koostamise harjumus hoiab inimese protsessis osalisena. Täpsusta, mida see tähendab: mustand on kokkulepe, mitte piirang. Sama mandaat võimaldab ajastada või avaldada, seega peab igaüks, kes vajab päriselt jõustatud kinnitusetappi, selle kehtestama väljaspool tööriista — kasutades eraldi mandaate või serveri ees olevat reeglikihi.
- Võrgustikevahelised erinevused — meedianõuded, lõimed ja vastuste juhtelemendid — lahendatakse üks kord serveris, mitte igas agendis, mis sellega suhtleb.
- Tarnija dokumenteerib mitme kliendi integratsioone. Kas konkreetne
  integratsioon toetab praeguse protokolli avastamist või CIMD-d, tuleb kontrollida
  eraldi; kumbagi pole siin kontrollitud.

## Viited

- [Publora MCP Server (lähtekood)](https://github.com/publora/mcp-server)
- [Publora API ja MCP dokumentatsioon](https://docs.publora.com)
- [MCP registri kirje: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP spetsifikatsioon — autoriseerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP spetsifikatsioon — tööriistad ja annotatsioonid](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Järgmisena

- Eelmine valikuline juhtumiuuring: [API haldus](./apimsample.md)
- Tagasi: [Juhtumiuuringute ülevaade](./README.md)
- Pärast juhtumiuuringuid: [Edasijõudnute teemad](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->