# Tagasta multimodaalne MCP-sisu

See õppetund kasutab [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythonit **3.13.17** ja `mcp` **2.3.0**, lukustatud versiooniga failis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapp 5 · Edasijõudnu · Hinnanguliselt 60–120 minutit**, arvestamata seadistust, allalaadimisi
ja pilvekeskkonna ettevalmistamist. Läbi [moodul 09](../../09-CaseStudy/README.md),
seejärel valmista ette [kohalik testkeskkond](../README.md#run-and-validate).
Multimodaalne sisu ühendab eri vorminguid, näiteks teksti, pilte ja heli.
MIME-tüüp tähistab sisuvormingut, näiteks `image/png`.
Serveripoolne päringuvõltsing (SSRF) paneb serveri pärima soovimatut
võrgusihtkohta.
Impulsskoodmodulatsioon (PCM) esitab heli digitaalsete näidiste jadana.

## Õpieesmärgid

- Erista pildi-/ja heliedastust mudeli analüüsist või genereerimisest.
- Tagasta ühest tööriistast mitu eri tüüpi sisuplokki.
- Säilita MIME-tüübid ning valideeri andmekoorma suurus ja päritolu.
- Kujunda mittetekstilisele väljundile ligipääsetav tekstiline alternatiiv.

## Käivita näide

Tööriist failis `media_preview` tagastab [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
tegeliku sisuploki, `CallToolResult` mis sisaldab teksti, base64-kodeeritud PNG-pilti ja
lühikest PCM WAV-faili. SDK serialiseerib `mimeType` ning nõutava
`resultType: "complete"` välja.

Meedia on selgesõnaliselt **sünteetiline**: ühe piksliga pilt ja 0,1 sekundit
vaikust. See ei väida pildi mõistmist, kõnetuvastust ega reaalajas
teenusepakkuja loodud sisu genereerimist. Kaasasolev tekst kirjeldab täpselt tagastatut.

Käivita kataloogis `05-AdvancedTopics`abil:

```powershell
python -m pytest tests\test_advanced.py -q
```

Ametliku SDK klient kutsub tööriista; test dekodeerib tagastatud pildi
ja WAV-faili, kontrollib PNG-signatuuri ning loeb helikaadrite arvu. Serveri
interaktiivseks uurimiseks seadista oma MCP-host käivitama
`samples\advanced_server.py` samas Pythoni keskkonnas.
Oota pytesti läbitud/ja ebaõnnestunud testide kokkuvõtet; testi läbimine kinnitab selle testfixture'i
andmekoormaid, mitte seda, et mudel neist aru saab. Kui `mcp` ei saa importida,
aktiveeri keskkond, mille seadistas [mooduli seadistus](../README.md#run-and-validate).

## Analüüsi ja genereerimise piirid

MCP-sisuplokid edastavad tüübistatud andmeid. Teenusepakkuja peab siiski tegema pildi
analüüsi, transkriptsiooni või sünteesi. Kasuta seadistatud juurutust, mis
toetab seda modaalsust ja selle dokumenteeritud API-t. Ära eelda, et iga vestlus- või
Responses-mudel toetab heli- või pildigenereerimist.

Õppetund [otse teenusepakkuja kasutamise kohta](../mcp-sampling/README.md) demonstreerib mandaatide
eraldamist ja teenusepakkuja lisamist testitud teksti genereerimise tööriista abil. Rakenda
meediateenusepakkuja lisamisel samu piire: testi päringu täpset kuju,
mudeli/juurutuse võimekust, vastuse teisendamist ja veateed. Kohalik
näide ei hõlma reaalajas pildi- ega helianalüüsi ja -genereerimist; selleks
on vaja seadistatud teenusepakkujat.

## Turvalisus ja kasutatavus

Luba loendisse ainult toetatud MIME-tüübid ja dekodeeri/ning valideeri andmekoormad enne töötlemist.
Määra piirangud kodeeritud suurusele, dekodeeritud mõõtmetele, heli kestusele ja teenusepakkuja
kuludele. Ära laadi suvalisi failiteid ega ava mudeli antud meedia-URL-e ilma
autoriseerimise ja SSRF-kaitseta. Skanni või eralda ebausaldusväärsed koodekid vastavalt juurutuse
nõuetele.

Käsitle manustatud teksti ja transkribeeritud kõnet ebausaldusväärse sisendina. Need võivad sisaldada
juhiseid, kuid need ei tühista rakenduse poliitikat.
Hoia tundlik meedia logidest eemal ning küsi enne selle saatmist välisele
teenusepakkujale nõusolekut. Tagasta sisukas tekstiline alternatiiv ning säilita allika
omistus ja ajatemplid, kui need on asjakohased.

## Harjutus

Asenda sünteetiline pilt lubatud loendis oleva kohaliku näidisfailiga. Lisa suuruse
piirang ning testid vigase andmekoorma ja MIME-tüübi jaoks. Seejärel kavanda
teenusepakkujal põhinev transkriptsioonitööriist, millel on selged andmete säilitamise ja kinnitamise
nõuded; ära nimeta seda kontrollituks enne, kui oled päris API-t katsetanud.

## Kontroll ja kokkuvõte

Kas PNG-sisuploki saamine tähendab, et mudel tõlgendas pilti? Ei.
MCP edastab tüübistatud sisu; analüüsi teeb eraldi mudel või teenusepakkuja.
Näidis sisaldab üht sünteetilist pikslit, vaikust ja neid kirjeldavat teksti
alternatiivi.

## Mis järgmiseks

**Eelmine:** [integratsioon](../mcp-integration/README.md) ·
**Järgmine:** [selgesõnaline kontekst](../mcp-root-contexts/README.md).
Autoriseerimise kordamiseks vaata uuesti [etapi 3 OAuthi õppetund](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->