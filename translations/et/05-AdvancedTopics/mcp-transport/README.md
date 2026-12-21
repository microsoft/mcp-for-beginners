# Kohanda transpordikihti MCP-d muutmata

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythonit **3.13.17** ja ametlikku `mcp` SDK-d **2.3.0**, mis on fikseeritud failis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · Edasijõudnuile · Eeldatav kestus 60–120 minutit**, arvestamata seadistamist, allalaadimisi,
ja pilveressursside ettevalmistamist. Läbi [moodul 09](../../09-CaseStudy/README.md)
ja valmista ette [kohalik testkeskkond](../README.md#run-and-validate).
Transport edastab MCP-sõnumeid kliendi ja serveri vahel.
Mürgine sõnum nurjub korduvalt töötlemisel ja vajab läbimõeldud
käitlemispoliitikat, mitte lõputut korduskatsete tsüklit.
Idempotentset toimingut saab korrata ilma täiendava mõjuta.
Serveri saadetud sündmused (SSE) on viis, kuidas server saab HTTP kaudu sündmusi saata.
JSON-RPC on päringute ja vastuste jaoks kasutatav sõnumivorming.
Mitme edasi-tagasi vooruga päring (MRTR) võimaldab serveril enne kliendi
toimingu vastusega korduskatset küsimata sisendit küsida.

## Õpieesmärgid

- Eralda JSON-RPC/MCP semantika transpordi edastusmehhanismist.
- Rakenda piiratud mahuga järjekorrad, vastuste seostamine ja tühistamise järelkoristus.
- Säilita iga päringu metaandmed ja praegune avastuskäitumine.
- Hinda Event Gridi/ja Event Hubsi lahendusi SDK liideseid välja mõtlemata.
- Eelista standardseid transpordilahendusi, kui koostalitlusvõimeline klient peab ühenduma.

## Näite käivitamine

Järjekorra [transpordinäide](../../../../05-AdvancedTopics/samples/queue_transport.py) näitab
adapteri piiri. See kasutab avalikke madala taseme `Server` tagasikutseid,
ametliku SDK mälupuhvreid ja `ClientSession`.

Alates `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Järjekorranäide loetleb ühe `echo` tööriista ja kuvab `Bounded queue transport`.
Testid esitavad läbitud ja/nurjunud testide kokkuvõtte. Kui `mcp` ei saa importida, aktiveeri
keskkond [mooduli seadistamise](../README.md#run-and-validate).

Kaks piiratud mahuga ühe sõnumiga järjekorda edastavad `SessionMessage` objekte kliendi ja serveri vahel. SDK haldab päringute ID-sid, avastamist, versiooni metaandmeid,
skeeme ja vastuste ümbriseid. Adapter käivitab serveri ülesannete
rühmas ning tühistab ja
ühendab selle uuesti, kui ühendus sulgub. Kasuliku sisu valideerimine/piirab kajastatava sisendi 1000 märgiga.
See on

protsessisisene õppeotstarbeline transport **mitte maakleri traadivorming,**, püsiv järjekord ega hajutatud autoriseerimismehhanism. See ei väida, et toetab
ühenduvust Event Gridiga, Event Hubsiga, Kafkaga või Pulsariga. Tegelik võrguadapter
peab kaadreid serialiseerima ja valideerima ning autentima suhtluspartnereid eraldi.
Säilita praegune leping

## Iga päring on iseseisev; avastamine ei loo seanssi.

Kasuta
päringu kohta käivat versiooni ja kliendi võimekusi ning `server/discover`tulemustel. Stabiilsed loendid sisaldavad praeguseid vahemäluvihjeid. Hoia
`resultType` transpordi sõnumiidentiteet JSON-RPC päringu ID-st eraldi.
Edasta päringupõhiseid edenemis- ja diagnostikateavitusi koos

algatanud toiminguga. Tagasta MRTR-i
tulemused ja töötle `input_required` kliendi korduspäring, selle asemel et teha soovimatuid vastupidiseid RPC-päringuid. Valideeri mis tahes
jätkuolek ja ära tuleta järjekorra partitsioonist autoriseerimist.
Püsiva maakleri vähemalt-ühekordne edastus ei taga kõrvalmõjuga tööriista täpselt-ühekordset käivitamist. Määra rakenduse idempotentsus, duplikaatide mahasurumine, piiratud

säilitusaeg, tähtajad, tühistamine ja mürgiste sõnumite käitlemine. Kordusedastamine
pärast ebakindlat tulemust ei tohi tasulist toimingut märkamatult kaks korda käivitada.
Standardne HTTP-alternatiiv
HTTP

## näide

kasutab ametlikku Streamable HTTP [transporti ning loopback Host- ja](../../../../05-AdvancedTopics/samples/http_server.py) Origin-kontrolle. Käivita see mooduli kataloogist:
Praegused POST-päringud sisaldavad/ja

```powershell
python samples\http_server.py
```

vajaduse korral. `Mcp-Method` ning keha metaandmed peavad ühtima. GET-vood, SSE-sündmuste `Mcp-Name` ID-d,
`MCP-Protocol-Version` kordusedastus ja protokolli seansi päised ei kuulu
praeguse transpordi hulka. Pikaajalised muudatusteavitused kasutavad soovi korral lubatud `Last-Event-ID` POST-voogu.
Kohalik aritmeetikaserver on tahtlikult autentimata ega sisalda kaitstud
`subscriptions/listen` andmeid. Enne kaitstud kaugjuurutuse

kavandamist kasuta
OAuthi näidet [.](../mcp-oauth2-demo/README.md) Event Gridi ja Event Hubsi disainiharjutus
Hoia standardne MCP lõpp-punkt servas ja kasuta maaklerit tööriista taga,

## välja arvatud juhul, kui nii klient kui ka server rakendavad tahtlikult sama kohandatud

transporti. Nii säilib klientide koostalitlusvõime ja maakleri edastussemantika eraldatakse
protokolli käitumisest.
Event Gridi puhul otsusta, kuidas veebikonks kinnitab kättesaamist tööriista täitmisest eraldi, kuidas tuvastatakse duplikaatsündmused ja kust saab vastuse
kätte. Event Hubsi puhul määra partitsioonivõtmed, tarbijate kontrollpunktid,

järjestus ja säilitusaeg. Mõlema lahenduse puhul kasuta hallatavaid mandaate, vähimaid
õigusi, krüptimist, turvalist telemeetriat ja toimingupõhist autoriseerimist.
Testi vales järjekorras edastamist, duplikaatide edastamist, liiga suuri sõnumeid,
tühistamist, aegunud päringuid ja kadunud vastuseid. Mõõda piiratud koormuse korral latentsust ja järjekorra
sügavust. Järjekorranäite testid ei tõesta toimivat

Azure'i maakleriedastust, juurutamist ega jõudlust; selleks on vaja eraldi ettevalmistatud
ressursse ja teste.
Kontroll ja kokkuvõte
Kas protsessisisene järjekorranäide tagab püsiva edastuse? Ei. Selle piiratud mahuga
järjekorrad näitavad sõnumivahetust ja koristamist ühes protsessis. Hajutatud

## adapter vajab sõltumatult kontrollitud autentimist, edastust ja kordusesituse

käitumist, säilitades samal ajal MCP päringu- ja vastuselepingut.
Viited
Transpordinõuded
Streamable HTTP

## Python SDK v2.3.0

- [Järgmiseks](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Eelmine](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [konteksti kujundamine](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Järgmine

**protokolli funktsioonid:** [Eelmine](../mcp-contextengineering/README.md) ·
**konteksti kujundamine:** [Järgmine](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->