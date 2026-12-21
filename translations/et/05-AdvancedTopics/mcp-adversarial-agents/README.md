# Vastandlike seisukohtadega mitme agendi arutluskäik MCP abil

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Python **3.13.17**, `mcp` **2.3.0**, ja `openai` **3.44.0**, mille versioonid on fikseeritud failis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · edasijõudnutele · hinnanguliselt 60–120 minutit**, v.a seadistamine ja allalaadimised,
ning pilvetaristu ettevalmistamine. Läbi [moodul 09](../../09-CaseStudy/README.md)
ja valmista ette [kohalik testkeskkond](../README.md#run-and-validate).
Siin tähendab vastandlikkus seda, et agendid kaaluvad sihilikult vastandlikke argumente;
see ei anna neile luba tööriistade kaitsemeetmetest mööda hiilida.
Lähteväärtus on võrdlusviis, näiteks samadele küsimustele vastamine
ühe agendiga, mille suhtes arutelu tulemust hinnatakse.

## Õpieesmärgid

- Määra sõltumatutele agentidele ühise MCP-tõendusmaterjali põhjal vastandlikud arutlusrollid.
- Säilita päritoluteave, hoides samal ajal iga agendi vestluse eraldi.
- Lisa piiratud mahuga kohtunikuetapp, mis annab teada ebakindlusest.
- Erista arutelu kokkulepet õigsusest ja jõusta tööriistade kasutamise reegleid keskselt.

## Tutvu näitega

Funktsioon [arutelu](../../../../05-AdvancedTopics/samples/debate.py) kasutab praegust teenusepakkuja SDK-d ja
ametlikku MCP-serverit `Client`. See hangib sama kirjutuskaitstud tõendusmaterjali
`route_query`kaudu ja saadab selle seejärel kahele sõltumatule Responses-kutsele:

| Roll | Juhis |
| --- | --- |
| Poolt | Toeta väidet, viidates allikale ja ebakindlusele |
| Vastu | Vaidle väitele sama tõendusmaterjali põhjal vastu |
| Kohtunik | Võrdle mõlemat argumenti tõendusmaterjaliga; üksmeel ei tõesta midagi |

`asyncio.TaskGroup` piirab kahe paralleelse argumenteerimisülesande kestust ja tühistab
teise ülesande, kui üks neist nurjub. Tulemusi hindab kolmas, eraldiseisev teenusepakkuja kutse.
Kummagi argumendi väljund on piiratud 400 tokeniga ja kohtuniku väljund 500 tokeniga.
Agente ei looda rekursiivselt ega peeta piiramatut aruteluringi.

Tõendusmaterjal pärineb selgesõnaliselt sünteetilisest testandmestikust failis
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Seda ei esitata
reaalajas ilmainfona ega teenusepakkuja tõrke korral asendusena. Reaalajas uurimisülesande jaoks
asenda see teadlikult
[testitud otsinguserveriga](../web-search-mcp/README.md), säilitades URL-id ja kuupäevad.

## Käivita ja testi

Käivita `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test kutsub `debate` välja päris tänapäevase MCP-kliendiga ja teeseldud
teenusepakkujat kasutades. See kontrollib ühist tõendusmaterjali, vastandlikke rolle, eraldi kutseid,
kohtuniku sisendit, väljundipiiranguid ja tõrgete käsitlemist.
[Foundry sild](../mcp-foundry-agent-integration/README.md) pakub
reaalajas hostrakenduse juurutus- ja autentimismustrit.

Sellest hostist arutelu käivitamiseks anna kaasa seadistatud teenusepakkuja klient,
`Client(..., mode="2026-07-28")`juurutuse nimi ja piiratud mahuga väide.
Hoia teenusepakkuja autentimisandmed viipadest ja tööriistaargumentidest eemal.
Kohalikud testid ei hõlma reaalajas mudelite arutelusid ega tõesta kvaliteedi
paranemist või pilvearvelduse käitumist. Nende hindamiseks on vaja autentimisandmeid
ja hindamisandmestikku.

## Piirangud ja ohutus

Kaks agenti võivad lähtuda samast ekslikust eeldusest. Kohtunik võib eelistada ladusat sõnastust
tõendusmaterjalile. Hinda seda lähenemist ühe agendiga saadud lähteväärtuse suhtes, kasutades
õige vastusega küsimusi, viidete kontrolli ja inimeste ülevaatust. Mõõda lisaks veamäärale ka
lisaaja- ja -kulu.

Tööriistadele juurdepääs jääb hosti/serveri reeglite määrata. Vastandlikud rollid ei anna
luba käivitada koodi, sirvida privaatseid ressursse ega heakskiidust mööda hiilida.
Selles näites ei pakuta teadlikult suvalise koodi käivitamise tööriista.
Hankitud tekst jääb ebausaldusväärseks andmeks ka siis, kui mõlemad agendid seda tsiteerivad.

MCP-l pole protokollipõhist seanssi, mis jagaks agentide varasemat vestlust automaatselt. See
funktsioon saadab eraldi teenusepakkuja kutsetele selgesõnalise tõendusmaterjali kogumi.
Kui talletad arutelu tulemusi, seo nende viited autentitud kasutajaga,
piira säilitusaega ja kontrolli lugemisõigust uuesti.

## Harjutus

Koosta väike hindamiskogum, mis sisaldab mitmetähenduslikke ja vääraid väiteid. Võrdle
ühe agendi, arutelu ja inimeste üle vaadatud tulemusi. Lisa teenusepakkuja tõrke juhtum
ja veendu, et rakendus teatab tõrkest, selle asemel et välja mõelda
argument või kuulutada välja üksmeel.

## Kontrolli ja võta kokku

Kas väide on tõestatud, kui mõlemad agendid nõustuvad? Ei. Neil võib olla ühine ekslik eeldus
või eksitav tõendusmaterjal. Kontrolli allikaid sõltumatult ja võrdle arutelu
lähteväärtusega; host jõustab endiselt samu tööriistade kasutusõigusi.

## Mis järgmiseks

**Eelmine:** [protokolli funktsioonid](../mcp-protocol-features/README.md) ·
**Järgmine:** naase [edasijõudnute teemade registrisse](../README.md) ja vali mõni muu teema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->