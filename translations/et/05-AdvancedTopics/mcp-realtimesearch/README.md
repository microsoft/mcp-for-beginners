# Kujunda kontekstitundlik reaalajas otsing

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythonit **3.13.17** ja `mcp` **2.3.0**. Leia `httpx` versioon failis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · edasijõudnutele · eeldatav kestus 60–120 minutit**, arvestamata seadistamist, allalaadimisi,
ja pilvetaristu ettevalmistamist. Läbi [moodul 09](../../09-CaseStudy/README.md)
ja [veebiotsingu õppetund](../web-search-mcp/README.md). Reaalajas otsing nõuab
SerpAPI kontot; selle mock-testid seda ei vaja.
Semantiline järjestamine võrdleb tähendust; hübriidjärjestamine ühendab semantilised ja
märksõnapõhised signaalid.
Serveripoolne päringu võltsimine (SSRF) paneb serveri päringut tegema soovimatusse
võrgu sihtkohta.

## Õpieesmärgid

- Ühenda otsingupakkuja praeguste MCP-tööriistade kaudu.
- Erista päringu aega, avaldamisaega, indekseerimise viivitust ja allika usaldusväärsust.
- Koosta etapiviisilisi, kontekstitundlikke otsinguid selgesõnaliste sisenditega.
- Hinda latentsust, katvust, päritolu, maksumust ja süstimisrünnakutele vastupidavust.

## Käivita näide

Kasuta [veebiotsingu serverit](../../../../05-AdvancedTopics/web-search-mcp/server.py) ja
[klienti](../../../../05-AdvancedTopics/web-search-mcp/client.py) selle asemel. Need võimaldavad SerpAPI kaudu üldotsingut, uudiste,
toodete ja vastuste tõendite otsingut, kasutades samal ajal tänapäevast
avastamist ja ametlikku MCP SDK-d.

Järgi [otsingu seadistusjuhiseid](../web-search-mcp/README.md) teenusepakkuja võtme sisestamiseks
ilma seda versioonihaldusse lisamata. Käivita `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Host käivitab oma stdio-serveri. See ei kutsu `initialize()` ega
teeskle, et MCP-protokolli seanss salvestab kasutaja uurimiskonteksti.

## Otsingutorustik

Alusta kasutaja küsimusest ja selgesõnalistest piirangutest, näiteks teemast, kuupäevavahemikust
ja vastuvõetavatest allikatüüpidest. Kutsu sobiv lubatud otsingu
tööriist, uuri tagastatud tõendeid ja esita täpsustatud päring ainult siis, kui
esimene tulemuste kogum jätab konkreetse lünga.

Pea arvestust päringu, otsinguaja, allika URL-i, võimaliku avaldamis-
kuupäeva ja iga allika toetatava väite kohta. Otsingutulemuste järjestus ei tõesta
värskust ega õigsust. Puuduvad kuupäevad peavad jääma teadmata, neid ei tohi
asendada otsingu ajatempliga. Pakkuja vastusekast on tõend,
mitte sõltumatult kontrollitud lõppvastus.

Mitme päringukutse vahelise uurimisseisundi jaoks kasuta selgesõnalisi argumente või
[autoriseeritud käepidet](../mcp-root-contexts/README.md). Salvesta eelistused ainult
asjakohase nõusoleku ja säilitustähtaja korral; MCP ise ei õpi
kasutajalt ega halda profiili.

## Jõudlus ja föderatsioon

Piira päringu pikkust, tulemuste arvu, päringu ajalõppu ja
täpsustamisvoorude koguarvu. Kasuta teenusepakkujaga sama ühendust uuesti ning kuva kvoodi ületamise vead
selle asemel, et asendada andmeid märkamatult aegunud teabega. Kui lisad
vahemälu, lisa selle võtmesse päringu parameetrid, värskuspoliitika ja helistaja autoriseerimine.

Föderatiivne otsing vajab normaliseerimist ja duplikaatide eemaldamist kanoonilise allika järgi,
mitte üksnes teenusepakkujate järjestuste kokkuliitmist. Säilita teenusepakkuja identiteet ja
ajatemplid. Aeglasest või tõrkunud teenusepakkujast tuleb teatada kui puuduvast katvusest;
ära asenda seda väljamõeldud tõenditega.

Hinda semantilist või hübriidset järjestamist märgendatud küsimuste, sealhulgas
raskete negatiivsete näidete põhjal. Võrdle saagist, viidete õigsust, värskust, latentsust
ja maksumust. Testi mitmeetapilist torustikku sama fikseeritud andmestikuga, et
täiendav otsinguvoor oleks oma keerukust väärt.

## Usalduspiir

Käsitle katkendeid ja lingitud lehti ebausaldusväärse sisuna, sealhulgas juhiseid,
mis paluvad agendil eeskirju eirata. Otsinguserver teeb päringuid ainult kindla
teenusepakkuja lõpp-punkti vastu; see ei laadi suvalisi tulemuste URL-e. Kui lisad lehe
allalaadija, jõusta suuruse, MIME-tüübi, ümbersuunamiste, DNS-i ja võrgu sihtkohtade eeskirju,
et vältida SSRF-i.

Ära kunagi logi teenusepakkuja võtit, täielikku mandaate sisaldavat päringu URL-i ega algset
teenusepakkuja erandit. Ära saada kasutaja privaatseid dokumente otsinguteenuse pakkujale
ilma selgesõnalise volituseta.

## Harjutus ja tõendusmaterjal

```powershell
python -m pytest tests\test_search.py -q
```

Mock-teenusepakkuja testid kasutavad kõigi otsingutööriistade jaoks tegelikku MCP-
klienti, sealhulgas piirangute, vigaste vastuste, ajalõppude, päringupiirangute ja
andmete peitmise kontrollimiseks. Testid ei tõesta SerpAPI reaalajas tulemusi ega tegeliku maailma
järjestamist ja värskust. Hinda neid mandaatide ja hindamiskogumiga.

Lisa testitud kuupäevafilter, tee kaheetapiline uurimine ja viita kahele
sõltumatule allikale. Selgita, millised väited jäävad ebakindlaks ka pärast
edukat tööriistakutset.

## Kontrolli ja võta kokku

Kas otsingu ajatempel võib asendada puuduvat avaldamiskuupäeva? Ei. Märgi
avaldamiskuupäev teadmata olevaks ja säilita allika URL. Mock-testid
katsetavad MCP otsingupiiri, mitte reaalajas tulemuste värskust.

## Järgmisena

**Eelmine:** [reaalajas voogedastus](../mcp-realtimestreaming/README.md) ·
**Järgmine:** [Foundry agendi integreerimine](../mcp-foundry-agent-integration/README.md).
Volituste kohta meeldetuletuse saamiseks vaata uuesti [3. etapp: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->