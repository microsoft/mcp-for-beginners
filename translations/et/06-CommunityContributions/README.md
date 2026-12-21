# Kogukond ja panustamine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Eeldatav kestus:** 20–40 minutit, seadistamisele kuluvat aega arvestamata.
Valikuline [CSV praktiline harjutus](samples/python/README.md) kestab hinnanguliselt
45–90 minutit, seadistamisele kuluvat aega arvestamata.

**Enne alustamist:** Läbi [mooduli 05 edasijõudnute teemad](../05-AdvancedTopics/README.md),
või vaata vajaduse korral selle õppetunnid üle. Peaksid teadma, kuidas MCP klient kutsub
serveri tööriista, ning oskama lugeda Pythoni funktsioone ja JSON-i. Valikulise
harjutuse jaoks on vaja ka terminali ja Pythonit; näidis-README
sisaldab seadistusjuhiseid.

[![MCP-sse panustamine: tööriistad, dokumentatsioon, kood ja muu](../../../translated_images/et/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Vali õppetunni vaatamiseks pilt. Kui videos näidatakse vanemat SDK süntaksit või
panustamisprotseduure, kasuta allpool olevat versioonitud lähtekoodi.

## Ülevaade

Panusta Model Context Protocoli (MCP) dokumentatsiooni, probleemikirjelduste,
tarkvaraarenduskomplekti (SDK) paranduste ja sõltumatult hooldatavate
serverite kaudu. Selles õppetunnis ühendatakse kogukonna juhised käivitatava
komaga eraldatud väärtuste (CSV)vormingus tabelandmete tekstivorminguga.

SDK on teek, mis aitab sul protokolli rakendada. Näidis kasutab
Pythoni SDK-d `mcp==2.3.0` ja CPythoni `3.13.17`. Selle paketi versioon ja
protokolli redaktsioon on erinevad identifikaatorid.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Leida sobiva MCP kogukonna ja panustamiskanali.
- Eristada spetsifikatsiooni muudatusi SDK ja serveri panustest.
- Käivitada ja uurida kohandatud MCP tööriista.
- Valmistada ette selgepiirilise panuse koos korratavate tõenditega.
- Selgitada, kuidas serverit jagada ilma protokollitaseme paketi API-t välja mõtlemata.

## MCP kogukonna ökosüsteem

Protokolli hooldajad, SDK hooldajad, serverite autorid, integratsiooniteenuse pakkujad
ja kasutajad panustavad eri hoidlates. Alusta projekti
panustamisjuhendist, selle asemel et eeldada, et kõikjal kehtib üks ja sama protsess.
Teade **probleemist** kirjeldab probleemi või ettepanekut; **tõmbetaotlus (PR)** pakub välja
konkreetse muudatuse, mida teised saavad üle vaadata. Server pakub toiminguid nimega
**tööriistad**, ning klient taotleb neid toiminguid hosti nimel.

### Ametlikud kanalid ja materjalid

- [MCP GitHubi organisatsioon](https://github.com/modelcontextprotocol)
- [MCP dokumentatsioon](https://modelcontextprotocol.io/)
- [MCP spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP suhtluskanalid](https://modelcontextprotocol.io/community/communication)
- [Töörühmad ja huvirühmad](https://modelcontextprotocol.io/community/working-interest-groups)
- [Viiteserverid](https://github.com/modelcontextprotocol/servers)
- [Ametlike SDK-de ülevaade](https://modelcontextprotocol.io/docs/sdk)
- [MCP register](https://modelcontextprotocol.io/registry/about)

### Kogukonna ressursid

Kogukonna hallatavad kataloogid, näiteks
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) ja
[PulseMCP](https://www.pulsemcp.com/) aitavad projekte avastada. Need ei tõenda, et server oleks turvaline, hooldatud või sinu hostiga
ühilduv.
Vaata üle selle lähtekood, väljalasete ajalugu, nõutud õigused ja testimistõendid.
Kasuta praeguste arutelukanalite leidmiseks ametlikku suhtluslehte,
mitte kontrollimata kutset või märgendit.

## MCP-sse panustamine

### Vali sobiv panustamisviis

Andmeskeem **skeem** kirjeldab andmete struktuuri. Taaste **regressioonitest** tuvastab
varem täheldatud probleemi, kui see peaks korduma.

| Panus | Lisatavad tõendid |
| --- | --- |
| Spetsifikatsioon või skeem | Probleem, redaktsioon, töörühma arutelu, prototüüp |
| SDK veaparandus | Täpne väljalase, taasesitusjuhis, ebaõnnestuv regressioonitest |
| Dokumentatsioon | Allikatega põhjendatud parandus, lingid, käivitatavad näited |
| Uus tööriist või server | Versioonid, skeemid, piirangud, testid, paigaldus |
| Kogukonna tugi | Probleemi taasesitamise üksikasjad ilma privaatsete andmeteta |

Protokolli muudatuste jaoks järgi spetsifikatsiooni panustamisjuhendit, SDK vigade korral kasuta mõjutatud
SDK probleemide jälgijat ja dokumentatsiooni parandamiseks dokumentatsioonihoidla juhendit.
Uued serverid võivad asuda omaette hoidlates.

Dokumentatsioon, probleemide sortimine, testimine, mentorlus ja ligipääsetavuse parandamine
on samuti väärtuslikud panused. Järgi iga hoidla käitumiskoodeksit,
litsentsi, panustamisnõudeid ja tehisintellekti kasutamise avalikustamise eeskirju.

### Spetsifikatsiooni panustamisprotsess

Ametlik [panustamisjuhend](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
nõuab konkreetseid rakendustõendeid ja suunab ettepanekud läbi
[spetsifikatsiooni täiustamise ettepaneku (SEP) protsessi](https://modelcontextprotocol.io/community/sep-guidelines).
Aruta ettepanekut enne selle koostamist asjaomase töörühmaga ning
hangi sponsor, enne kui märgid SEP-i tõmbetaotluse ülevaatuseks valmis olevaks.

Kontrollimise kuupäeva seisuga saavad spetsifikatsioonihoidlasse tõmbetaotlusi avada ainult `modelcontextprotocol` GitHubi
organisatsiooni liikmed.
Mitteliikmed peaksid muudatuse kaalumiseks kasutama probleemimallide või töörühmade võimalusi.
See piirang ei kehti üldiselt SDK-de ega sõltumatute
serverihoidlate kohta; loe nende enda juhendeid.

### Sea sihthoidla töökorda

Spetsifikatsiooniga töötades järgi kehtivaid
[seadistusjuhiseid](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Kasuta selle `.nvmrc` (Node'i versiooni) ja lukufailis määratud (sõltuvuste versioone), mitte mitteseotud SDK
käitusnõudeid. Allpool nimetatud skripte kontrolliti
[`package.json` järgmise väljalaske juures `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Ülesanne | Ülesvoolu skript |
| --- | --- |
| TypeScripti skeemiallika valideerimine | `npm run check:schema:ts` |
| Skeemi artefaktide uuesti genereerimine | `npm run generate:schema` |
| Dokumentatsiooni kontrollimine | `npm run check:docs` |
| Lähtekoodi ja dokumentatsiooni vormindamine | `npm run format` |
| Dokumentatsiooni eelvaade | `npm run serve:docs` |

Kohalik CSV harjutus neid ülesvoolu käske ei käivita. Mõned neist nõuavad
POSIX-ühilduvat kesta, näiteks Bashi; oma keskkonna kohta vaata ülesvoolu juhendit.
Ära muuda genereeritud skeemi artefakte käsitsi.

## Panustamisharjutus: kohalik CSV server

MCP tööriist on serveri pakutav toiming, mitte protokollis määratletud
„standardteegi” alamklass. Selles õppekavas koostatud näidis kasutab
ametliku Pythoni SDK `MCPServer` ja `@mcp.tool()` API-sid.

Ava [käivitatav näidis ja seadistusjuhised](samples/python/README.md).
Harjutus on valikuline: võid tutvuda panustamisjuhistega ja jätkata
mooduliga 07 ilma midagi paigaldamata. See suhtleb standardse
sisendi ja väljundi (stdio)kaudu, mis on kohalike protsesside vaheline kanal.
Täielikud lähtekoodid on järgmised:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): võtab CSV andmed kokku, filtreerib ridu
  sõnasõnalise alamstringi järgi või teisendab read JSON-iga ühilduvateks kirjeteks.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): käivitab serveri stdio kaudu, saadab
  avastamistaotluse, loetleb tööriista ja katsetab iga toimingut.
- [Testid](../../../06-CommunityContributions/samples/python/test_csv_server.py): kontrollivad CSV käitumist, piiratud
  sisendeid, nähtavaid tõrkeid ja tegelikke protokollipäringuid.

Harjutus aktsepteerib ainult CSV teksti. See ei hangi URL-e, loe kohalikke faile,
laadi mudeleid ega nõua pandast. Sisendi suurus on piiratud 16 384 UTF-8 baidiga,
(mis on märgikodeering), 100 andmereaga ja 32 veeruga. See lükkab tagasi
korduvad või tühjad päised ning ebaühtlase laiusega read. CSV väärtused jäävad
stringideks: teisendus ei tuvasta
arvulisi tüüpe, käivita valemeid ega muuda faile.

### Paranda viga

Oletame, et CSV filter käsitleb kasutaja otsinguväärtust ekslikult regulaaravaldisena.
Sõnasõnaline `.` otsing vastaks siis peaaegu kõigile ridadele, mitte ainult
punktile. Näidise
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) tegelik tööriistakutse
näitab kavandatud käitumist. See on õppekava harjutus, mitte väide,
et ametlikus SDK-s oleks selline viga.

Olemasolevasse projekti panustamisel:

1. Taasesita teatatud käitumine täpselt määratud väljalaske põhjal.
2. Lisa sihitud regressioonitest, mis enne parandust ebaõnnestub.
3. Tee võimalikult väike parandus ja käivita projekti ettenähtud kontrollid.
4. Kirjelda oma PR-is vea põhjust, oodatud käitumist ja täheldatud tulemusi.

### Laienda tööriista

Vali üks täiendus, näiteks veergude alamhulga valimine. Määra
sisendi/ja väljundi leping, säilita olemasolevad piirangud, lükka tundmatud veerud tagasi
ning lisa enne teostuse muutmist päris klienditest. Ära tagasta
eduteadet toimingu kohta, mida pole rakendatud.

Server rakendab juba kokkuvõtte koostamise, filtreerimise ja teisendamise. Teisendustoimingut
ei reklaamita tahtlikult; selle lisamine on laiendusülesanne,
mitte edukalt vastatud päringu taha peidetud lõpetamata toiming.

### Mõista praegust protokolli käitumist

MCP `2026-07-28` edastab igas päringus versiooni, identiteedi ja võimalused;
see ei kasuta lähtestamise käepigistust ega MCP seansi ID-d. Vaata
[versioonimist ja ühilduvust](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Näidisklient esitab päringu `server/discover` et küsida serverilt, milliseid protokolli
versioone ja võimalusi see toetab. Klient valideerib vastuse ja valib
sihtredaktsiooni. Kinnitatud Pythoni klient võib muidu kasutada kohapeal loodud
avastamistulemust, seega kontrollib selgesõnaline päring tegelikku serverit. Seejärel
loetleb klient tööriista ja teeb päris stdio-kutseid.

SDK genereerib ja valideerib tööriista sisendskeemi, (mis on aktsepteeritavate argumentide
kirjeldus,) annoteeritud funktsiooni signatuuri põhjal. Rakenduse
valideerimine jõustab endiselt UTF-8 baitide ja ridade piirangud.
Vigane CSV tagastab veaga tööriistatulemuse, mitte väljamõeldud andmeid ega edukat
tühja vastust. Testid kontrollivad ka toetamata protokolliredaktsiooni tagasilükkamist.

## MCP serverite loomine ja jagamine

### Kasuta ametlikku SDK-d

SDK-de [ülevaade](https://modelcontextprotocol.io/docs/sdk) viitab keeltepõhistele
teostustele ja nende tugitasemetele. Teise keele puhul alusta
selle ajakohastest näidetest ja paketi manifestidest, mitte ära tõlgi Pythoni
klassinimesid oletuslikeks API-deks.

Selle mooduli käivitatav näide on Pythonis. Teise keele puhul järgi selle
SDK panustamisjuhendit ja kontrolli enne avaldamist valitud väljalaset.

### Jaga koodi ja paigaldusjuhiseid

Jaga serverihoidlat, kus on litsents, fikseeritud sõltuvused, käivitatav
lähtekood, testid ja README. Dokumenteeri selle transpordiviis, toetatud protokolli
redaktsioonid ja sisendi/ning väljundi skeemid, veajuhud, õigused ja ressursipiirangud.
Erista kohalikku stdio-protsessi kaugteenusest.

Pythoni paketi levitamisel järgi
[Pythoni pakendamise kasutusjuhendit](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Kasuta selle ajakohast `pyproject.toml` töövoogu ja testi ehitatud
artefakti paigaldamist puhtas keskkonnas. Ära eelda, et väljamõeldud
`mcp_tools` või `mcp_server` paketi importimine rakendab MCP SDK-d. Siin kasutatav ametlik SDK
sõltuvus on `mcp`.

See harjutus ei avalda paketti, esita registrikirjet ega juuruta
kaugteenust. Avaldamiseks on vaja sinu enda paketi identiteeti, mandaate
ja väljalaske ülevaatust. Ära pane mandaate lähtekoodi ega logidesse.

### Kasuta olemasolevat MCP registrit

Ametlik [MCP register](https://modelcontextprotocol.io/registry/about)
pakub juba serveri metaandmete avastamist. See viitab pakettidele või kaugserveritele;
see pole pakettide majutusteenus ega üksikute tööriistakutsete register.
Praegu on see dokumenteeritud eelvaatena, seega kontrolli kehtivat skeemi ja
[avaldamisjuhendit](https://modelcontextprotocol.io/registry/quickstart)
enne metaandmete esitamist.

Kogukonnaprojekti puhul kaalu dokumentatsiooni täiustamist või
kirjeldatud API põhjal kirjutuskaitstud kataloogi loomist. Ära pea mälusisest
CRUD-demot tootmisregistriks. Avaldamiseks ja kustutamiseks on vaja identiteedi
kontrolli, autoriseerimist, püsisalvestust, väärkasutuse tõkestamist ja
tegevuse eest vastutajat. Registrikirje ei asenda serveri ülevaatust.

### Labor: avastamine ei tähenda usaldamist

[Avastamine ei tähenda usaldamist](discover-vs-trust/README.md) (45–60 minutit,
lisaks 15-minutiline valikuline lisaülesanne) võrdleb registrikirjet, serveri
kaarti, `server/discover`ja `tools/list`. Valideerid kohaliku `server.json`
kirje fikseeritud skeemi ja selle paketi metaandmete põhjal, fikseerid tööriistade määratlused, et
muudetud kirjeldus vajaks uut heakskiitu, ning hoiad avastamise
õigustest eraldi. Võrdlus [laiendustega](discover-vs-trust/extensions-comparison.md)
märgistab oskused, serverikaardid ja sündmused nende avaldatud elutsükli etapiga.
Pärisregistrisse midagi ei avaldata.

## Koostöö ja jagamise head tavad

Hoia tõmbetaotlused selgepiirilised ja vasta tagasisidele konstruktiivselt. Hea
ülevaatus kontrollib järgmist:

- **Selgus:** kas teine panustaja saab näidise paigaldada ja sellest aru?
- **Õigsus:** kas testid hõlmavad tegelikku protokollikäitumist ja tõrkejuhtumeid?
- **Ühilduvus:** kas SDK, käituskeskkond ja protokolli redaktsioon on selgelt määratud?
- **Õigused:** kas andmetele juurdepääs, väliskutsed ja kõrvalmõjud on selged?
- **Täielikkus:** kas sõltuvused, piirangud ja käsud on dokumenteeritud?

Teata turbeprobleemidest privaatselt sihtprojekti turbe-
eeskirjade kaudu. Ära lisa avalikku probleemi või PR-i avalikustamata üksikasju, tokeneid, privaatseid CSV andmeid ega tundlikke
probleemi taasesitamise logisid.

## Põhipunktid

- Vali sobiv hoidla ja järgi selle kehtivat panustamisprotsessi.
- Kasuta ametlikke SDK API-sid ja nimeta õppekava näited ausalt.
- Testi päris transpordi kaudu nii edukaid toiminguid kui ka tõrkeid.
- Jaga korratavaid tõendeid, mitte väiteid, et käivitamata näited töötavad.
- Erista pakettide levitamist, serveri avastamist ja tööriistade käivitamist.

## Kontrolli oma arusaamist

1. Server tagastab literaalse filtri puhul valed read. Kus teataksite
   sellest probleemist ja millised tõendid aitaksid hooldajal seda korrata?
2. Miks ei tõesta registri kirje, et serverit on ohutu käivitada?
3. Miks näidis sõnaselgelt küsib `server/discover`?

<details>
<summary>Soovitatavad vastused</summary>

1. Teatage sellest serveri probleemijälgijas ning lisage selle versioon, väike mittetundlik
   sisend, oodatud tulemus, tegelik tulemus ja probleemi kordamise juhised.
2. Kirje kirjeldab serverit, kuid ei kontrolli sõltumatult selle koodi,
   õigusi, hooldust ega ühilduvust.
3. Päring kontrollib serveri enda reklaamitud versioone ja võimalusi,
   selle asemel et tugineda kliendi loodud kohalikule avastamistulemusele.

</details>

Harjutamiseks tee läbi [valikuline CSV-harjutus](samples/python/README.md), seejärel
proovi täiustust juhendis [Tööriista laiendamine](#extend-the-tool). Kui jagad
muudatust, järgi sihtprojekti panustamisreegleid.

## Lisaressursid

- [Python SDK `v2.3.0` lähtekood](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK panustamisjuhend](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP kogukonnaprojektid](https://github.com/topics/model-context-protocol)

## Mis edasi?

Eelmine: [Täiustatud teemad](../05-AdvancedTopics/README.md) |
Valikuline harjutus: [Kohalik CSV-näide](samples/python/README.md) |
Järgmine: [Varase kasutuselevõtu õppetunnid](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->