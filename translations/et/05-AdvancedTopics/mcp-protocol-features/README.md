# Protokolli funktsioonid olekuta MCP-rakenduses

Selles õppetunnis lähtutakse versioonist [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kõigis käivitatavates Python-näidetes kasutatakse versiooni **3.13.17** ja ametlikku `mcp` SDK-d
**2.3.0**. Installige [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) jaoks
`pytest` **9.2.0** ning fikseeritud sõltuvuste komplekt.

**5. etapp · Edasijõudnutele · Eeldatav kestus 60–120 minutit**, välja arvatud seadistamine, allalaadimised
ja pilvekeskkonna ettevalmistamine. Läbige [moodul 09](../../09-CaseStudy/README.md),
ning seejärel valmistage ette [kohalik testkeskkond](../README.md#run-and-validate).
Eluaeg (TTL) näitab, kui kaua võib vahemällu salvestatud tulemust uuesti kasutada.
JSON-RPC on päringute, vastuste ja vigade jaoks kasutatav sõnumivorming.
Serveri saadetud sündmused (SSE) edastavad serveri sündmusi HTTP kaudu.

## Õpieesmärgid

- Avastage serveri võimalusi ilma lähtestamise käepigistuseta.
- Katsetage tööriistu, ressursse, ressursimalle ja viipasid.
- Teatage päringupõhisest edenemisest ja koristage tühistatud töö korralikult.
- Viige lõpule mitme edasi-tagasi sõnumivahetusega päring (MRTR).
- Eristage protokollivigu tööriista käivitamise tõrgetest.
- Rakendage ajakohaseid vahemälu vihjeid, logimisreegleid ja laienduste piire.

## Käivitage pärisnäited

Kataloogist `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Serveri [kood](../../../../05-AdvancedTopics/samples/advanced_server.py) ja
[kliendi kood](../../../../05-AdvancedTopics/samples/advanced_client.py) on selle õppetunni käivitatav lähtekood
Õppetunni klient käivitab päris stdio-alamprotsessi, mis `sys.executable`,
kasutab `Client(..., mode="2026-07-28")`ja kutsub välja avastamise, tööriistade loendi
ressursside lugemise, viipade hankimise ja andmeid küsiva tööriista. See ei kutsu välja
`initialize()` ega reklaami Roots, Samplingut ega Loggingut.

Klient väljastab `Protocol: 2026-07-28 complete`, tööriistade loendi, ressursi
ning lühiülevaate ja vaatlusvahendi tulemused. Testikäsk esitab
läbitud/ja nurjunud testide kokkuvõtte. Kui `mcp` importimine nurjub, aktiveerige keskkond failist
mooduli [seadistusjuhised](../README.md#run-and-validate) ja käivitage käsud uuesti.

## Avastamine ja päringu metaandmed

`server/discover` teatab toetatud versioonid, võimalused ja serveri
identiteedi. Iga päring kannab eraldi oma versiooni ja kliendi
võimalusi väljal `_meta`; kliendi tuvastamine on soovitatav. SDK
lisab need väljad automaatselt. Avastamine ei ole autentitud seanss ega õiguste
andmine. Ära käsitle kliendi identiteedi metaandmeid helistaja tõendina.

Klient kutsub selgesõnaliselt välja `client.session.send_discover("2026-07-28")`,
kontrollib tagastatud `DiscoverResult`ja võtab selle kasutusele. SDK 2.3.0-s võib
tänapäevase režiimi sundimine avastamise sünteetiliste andmetega eeltäita; pelk
`session.discover()` hilisem väljakutse ei tõenda, et võrgupäring tehti.
Päris tulemuse kasutuselevõtt uuendab kohalikke metaandmeid, loomata protokolli
seanssi.

Tavalised edukad tulemused sisaldavad `resultType: "complete"`. Avastamine,
loendid, ressursside lugemised ja ressursimallide loendid sisaldavad samuti `ttlMs`
ja `cacheScope`. Null TTL tähendab, et värskuse alusel taaskasutamist ei toimu. Privaatseid vahemällu salvestatud andmeid
tuleb hoida nende volitatud kasutaja piires ka siis, kui ressursi URI kattub.
Tagastage tööriistad deterministlikus järjestuses; see ei pea olema tähestikuline.

## MRTR

Tööriist `prepare_brief` vajab mittetundlikku sihtrühma valikut:

1. Klient kutsub tööriista välja teemaga.
2. Server kontrollib kliendi andmepäringu võimekust ja tagastab
   `InputRequiredResult` koos `elicitation/create` päringu ja objekti skeemiga.
3. Klient küsib sihtrühma kohta ja proovib sama tööriista uuesti, kasutades
   `inputResponses`, uue JSON-RPC päringu ID-ga.
4. Server loeb `ctx.input_responses`, kontrollib vastust ja tagastab
   valmis lühiülevaate.

Kõrgtaseme `Client` tegeleb korduskatsetega tagasihelistuse kaudu. Test kasutab ka
meetodit `client.session.call_tool(..., allow_input_required=True)` et kontrollida
vahetulemust ja anda vastus selgesõnaliselt. SDK 2.3.0 pärand-
`ctx.elicit()` tagasisidekanali abimeetodit ei **kasutata** tänapäevases
serveris. Enne vastuse kontrollimist ei tehta kõrvalmõjudega tööd.

Läbipaistmatu `requestState`, kui see on olemas, tuleb muutmata kujul tagasi saata. Kaitske
serveri olekut, mis mõjutab juurdepääsu või äriloogikat, tervikluse, põhise,
päringuparameetrite ja aegumise sidumisega. Ühekordsed toimingud vajavad ka serveripoolset
korduskasutuse tõkestamist. See ainult loetav sihtrühma näide ei vaja jätkuolekut
ega käsitle andmepäringut autentimise või toimingu heakskiiduna.

## Edenemine ja tühistamine

`stream_observations` töötleb piiratud suurusega sünteetilist partiid. Iga lõpetatud
kirje kohta saadetakse `ctx.report_progress(...)`; tulemus tagastatakse alles siis, kui
kogu partii on valmis. Klient annab nende päringupõhiste teavituste saamiseks
edenemise tagasihelistuse.

Kasutage tühistamist arvestavaid await-väljakutseid, piiratud suurusega partiisid, tähtaegu ja `finally`
koristamist. Ärge püüdke kinni `BaseException` ega suruge maha tühistamist. MCP-päringu tühistamine
ei pööra tagasi allavoolu tehtud kirjutustoimingut. Enne katkise päringu kordamist
otsustage, kas rakendus vajab idempotentsusvõtit.

Pikaajalised muudatuste teavitused kuuluvad `subscriptions/listen`lubamise korral
POST-vastuse voogu, mitte eraldiseisvasse GET-päringusse ega kogu seansi SSE-kanalisse.
Ühe toimingu edenemisteave jääb selle toimingu vastusevoogu.

## Ressursid, viibad ja vead

Server pakub `lesson://catalog`ressursi, malli
`lesson://documents/{document}`ja `review_evidence`dokument. Parameeter
on lubatud väärtuste loendiga piiratud, mitte failisüsteemi teena tõlgendatud. Viip
koostab mudelile soovitatava sisendi; see ei ole käivitatav autoriseerimispoliitika.

| Tõrge | Kehtiv käsitlus |
| --- | --- |
| Toetamata versioon | JSON-RPC `-32022`, millele lisatakse toetatud versioonid |
| HTTP marsruutimine/päise mittevastavus | JSON-RPC `-32020` |
| Nõutud võimekus puudub | JSON-RPC `-32021` |
| Ressurss puudub või parameetrid on vigased | JSON-RPC `-32602` |
| Tundmatu meetod | JSON-RPC `-32601` |
| Tööriista valideerimise/teenusepakkuja tõrge | Tööriista tulemus koos `isError: true` |

Streamable HTTP korral kannab olekukood osa vastusest:

- Toetamata meetod, näiteks eemaldatud `ping`, tagastab HTTP `404` koos
  `-32601`. See erineb lihtsast `404` vastusest lõpp-punktist, mis ei toeta üldse
  MCP-d.
- Vastu võetud teavituse POST-päring tagastab `202 Accepted` ilma sisuta. Juuli põhiprotokoll
  ei määratle ühtegi kliendi teavitust, mida HTTP-klient peaks saatma; HTTP-päringu tühistamiseks
  sulgege selle vastus.
- Kui päring saadab enne lõpetamist edenemisteavet, kinnitab server
  `text/event-stream` vastuse. Serverid PEAKSID saatma `X-Accel-Buffering: no` et
  puhverserverid seda puhverdada ei saaks, ning perioodilised SSE-kommentaarid hoiavad ühenduse elus. Päring, mis
  midagi ei saada, tagastab tavalise JSON-i.

`test_http_request_contract_and_boundary` ja
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
failis [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) kontrollivad iga juhtumit.

Oodatavate tööriistatõrgete korral tõstke SDK `ToolError` erand; ärge tagastage
näiliselt edukat stringi, mis algab sõnaga "Error". Ärge avaldage teenusepakkuja
URL-e, mis sisaldavad võtmeid, tokeneid või töötlemata erandiandmeid.

## Logimine ja laiendused

Kirjutage stdio korral operatiivlogid standardveaväljundisse, mitte kunagi standardväljundisse. Kasutage juurutatud telemeetria jaoks eelistatult
OpenTelemetryt. Protokolli Logging on aegunud; kui
seda siiski hooldate, määrake `io.modelcontextprotocol/logLevel` väärtus **igale** seda taotlevale
päringule ning ärge saatke protokollisõnumit päringute puhul, kus seda ei küsita. `logging/setLevel`
ja `ping` on eemaldatud.

Pikaajalised Tasks-id viidi põhiprotokollist välja
[Tasks-laiendusse](https://modelcontextprotocol.io/extensions/tasks).
Leppige laienduse toe kasutamises selgesõnaliselt kokku. Ärge kopeerige endisi eksperimentaalseid
`tasks/result` ega `tasks/list` näiteid ajakohasesse teostusse. See
piiratud põhiprotokolli näide ei reklaami Tasks-i.

## Katsetage

Vaadake testis toorest MRTR-tulemust. Keelduge andmepäringust ja veenduge,
et lühiülevaadet ei tagastata. Lisage kontrollitava teenusepakkuja toimingu ümber
tühistamistest, mis hõlmab ka selle ressursi koristamist, selle asemel et eeldada,
et tühistamine pöörab välise toimingu tagasi.

## Kontroll ja kokkuvõte

Kas `input_required` tulemus annab loa kõrvalmõjuga toiminguks? Ei. See küsib
lisateavet; autoriseerimine ja vajalik heakskiit jäävad eraldi küsimusteks.
Avastamine kirjeldab võimalusi ning iga praegune päring kannab oma
metaandmeid, mitte ei tugine protokolliseansile.

## Viited

- [Versioonimuudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Pythoni SDK lähtekood versioonis v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mis edasi?

**Eelmine:** [kohandatud transport](../mcp-transport/README.md) ·
**Järgmine:** [vastandlik mitme agendiga arutlus](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->