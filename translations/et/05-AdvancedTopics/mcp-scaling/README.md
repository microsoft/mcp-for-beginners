# Skaleeri olekuta MCP-rakendust

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käivitatavates näidetes kasutatakse Pythonit **3.13.17**, `mcp` **2.3.0**, ja mooduli
[fikseeritud sõltuvusi](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · edasijõudnutele · hinnanguliselt 60–120 minutit**, arvestamata seadistamist, allalaadimisi
ja pilve ettevalmistamist. Läbi [Moodul 09](../../09-CaseStudy/README.md)
ja valmista ette [kohalik testkeskkond](../README.md#run-and-validate).
Skaleerimine suurendab võimekust ressursside või teenusekoopiate lisamisega (replikad).
Näiteks on p95-latentsus reageerimisaeg, millest väiksema või võrdse ajaga
lõppes 95% mõõdetud päringutest.
Eluiga (TTL) on ajavahemik, mille jooksul saab vahemällu salvestatud tulemust uuesti kasutada.
Idempotentset toimingut saab korrata ilma täiendavat mõju tekitamata.
Serveri saadetud sündmused (SSE) edastavad serveri sündmusi HTTP kaudu. JSON-RPC on
päringute ja vastuste sõnumivorming.

## Õpieesmärgid

- Skaleeri replikate arvu, toetumata MCP-ühenduse olekule.
- Piira CPU, I/O-d, samaaegsust ja teenusepakkuja kulu.
- Kasuta vahemäluvihjeid autoriseerimispiire ületamata.
- Kavanda tõrgete käsitlemine ning mõõda läbilaskevõimet ja saba-latentsust.

## Alusta tegelikust protokollist

Kasuta [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). See pakub aritmeetika-
tööriista, kasutab Streamable HTTP-d ja
seob end ainult loopback-aadressiga ning kontrollib Hosti ja Origini päiseid.

Käivita `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Server kuulab pordil `http://127.0.0.1:8000` ja töötab edasi, kuni
vajutad Ctrl+C. Ainuüksi töötav protsess ei tõesta skaleeritavust. Kui
port on juba kasutusel, peata muu kohalik teenus või vali vaba port
näidise koopias enne uuesti proovimist.

See on avalike andmete **kohalik näidisandmestik**, mitte autentimisega kaitstud juurutus.
Kaitstud töökoormuste puhul alusta
[OAuthi näidisest](../mcp-oauth2-demo/README.md) ja
[turbenõuetega](../mcp-security/README.md) enne teenuse avalikustamist.

## Horisontaalne ja vertikaalne skaleerimine

Iga praegune päring sisaldab protokolliversiooni ja kliendi võimalusi;
algkäepigistus puudub ning `Mcp-Session-Id`. Olekuta
replikad saavad teenindada sõltumatuid päringuid. Avastamine ei loo kleepuvat seanssi
ning kataloogiloendid ei erine ühenduse järgi.

Hoia rakenduse olekut autoriseeritud ühisteenuses, millele viidatakse
selgesõnaliselt serveri loodud käepidemetega.
[Konteksti näidis](../../../../05-AdvancedTopics/samples/advanced_server.py) salvestab tahtlikult oma
lühiajalised käepidemed ühes protsessis: see näitab omandiõigust ja aegumist,
**mitte** hajutatud salvestusruumi. Selle viimine koormusjaoturi taha ilma
seda salvestusruumi asendamata muudaks käepidemed teistes replikates kättesaamatuks.

Vertikaalse skaleerimise puhul taaskasuta teenusepakkuja ühendusi ja muuda I/O tühistamisteadlikuks,
väldi sündmusetsükli blokeerimist ja piira iga kutse töömahtu. Otsinguserver
kasutab üht HTTP-klienti; `stream_observations` aktsepteerib ainult 1–10 kirjet.
Kasuta protsessorimahuka töö jaoks piiratud töötegijate kogumit, selle asemel et luua piiramatult
ülesandeid.

## Vahemällu salvestamine

Avastamise, loendite ja ressursi lugemiste vastustes on `ttlMs` ja `cacheScope`.
Järgi null-TTL-i ning avalike ja privaatsete vahemäluandmete eristust.
Kaitstud sisu vahemäluklahvid peavad sisaldama autoriseerimiskonteksti ja
asjakohaseid parameetreid; ainult jagatud URI-st ei piisa.

Tagasta tööriistad stabiilses järjestuses ja tühista vahemällu salvestatud andmed teadlikult.
Ära salvesta ülesvoolu ajalõppu ega autoriseerimistõrget tühja
eduka tulemusena vahemällu. Järgi teenusepakkuja andmete värskuse ja litsentsimise piiranguid.

## Töökindlus ja jälgitavus

Määra läbivad tähtajad ja teenusepakkujapõhised ajalõpud. Piira korduskatseid, lisa sobivusel juhuslik viivitus
ning nõua korduvate kõrvalmõjudega toimingute puhul rakenduse idempotentsust. Katkenud
vastus ei tõesta, et toimingut ei tehtud.
SSE sündmuste ID-d ja `Last-Event-ID` uuestiedastus ei kuulu praeguse
transpordi juurde; saada sobiv päring uuesti uue JSON-RPC ID-ga.

Mõõda päringusagedust, veasagedust, järjekorra pikkust, ressursikasutust ja p50/p95/p99
latentsust. Hoia tokenid ja privaatsed tööriistaandmed telemeetriast eemal. Erista
vastuvõtmisest keeldumisi, teenusepakkuja tõrkeid ja protokollivigu.

## Katsetamine ja tõendusmaterjal

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Need on funktsionaalsed kontrollid, mitte läbilaskevõime võrdlustest. Koosta koormustest
kindla töökoormuse, samaaegsuspiiri, sihtlatentsuse ja tõrkeeelarvega.
Käivita see kahe kaitstud replika ja ühise kontekstihoidla vastu. Kohalikud
kontrollid ei tõenda hajutatud koormust, automaatset skaleerimist ega pilvetõrke üleelamist; need
nõuavad ettevalmistatud juurutust ja mõõtmisi.

## Kontroll ja kokkuvõte

Kas kaks replikat saavad selle näidise konteksti käepidemeid kirjeldatud kujul turvaliselt jagada? Ei.
Käepidemed asuvad ühes protsessis. Mitme replikaga juurutus vajab
autoriseeritud ühist salvestusruumi, kasutuspõhiseid kontrolle ja mõõdetud võimekust, mitte
eeldust, et funktsionaalsed testid tõendavad läbilaskevõime sihti.

## Mis järgmiseks

**Eelmine:** [kutsu mudelit otse](../mcp-sampling/README.md) ·
**Järgmine:** [turvalisus](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->