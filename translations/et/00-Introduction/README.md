# Sissejuhatus Model Context Protocoli (MCP)

[![Valikuline video: sissejuhatus Model Context Protocoli](../../../translated_images/et/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video vaatamine on valikuline; see kirjalik õppetund sisaldab vajalikku teavet.
Videol on ingliskeelsed automaatsed subtiitrid, kuid nende täpsust pole
kontrollitud. Video võib käsitleda protokolli varasemat versiooni.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tehisintellekti assistendil võib olla vaja enne vastamist dokument üles otsida või tulemus arvutada. Kuidas saab selle rakendus nende funktsioonidega ühenduda,
ilma et igaühe jaoks tuleks luua eraldi integratsioon? MCP pakub rakendusele ühist viisi, kuidas suhelda tarkvaraga, mis neid võimalusi pakub.
MCP pakub rakendusele ühist viisi, kuidas suhelda tarkvaraga, mis neid võimalusi pakub.
MCP pakub rakendusele ühist viisi, kuidas suhelda tarkvaraga, mis neid võimalusi pakub.

**Eeldatav aeg:** 20–40 minutit mõistete omandamiseks, seadistamisele kuluvat aega arvestamata. Õppetunni lugemiseks
või mõtteharjutuse tegemiseks pole vaja midagi installida, kontot ega API-võtit omada või programmeerimisega kokku puutunud olla.
Tehisintellekti assistendi tundmine tuleb kasuks, kuid pole vajalik. Valikuline kohalik
praktiline harjutus lõpus võtab lisaks 45–90 minutit, allalaadimisi arvestamata.
Lisaks 45–90 minutit, allalaadimisi arvestamata.

## Õpieesmärgid

Pärast seda õppetundi oskad:

- selgitada, millega MCP ühendab ja miks ühine protokoll kasulik on;
- määrata lihtsas suhtluses kindlaks hosti, kliendi, serveri ja mudeli;
- eristada tööriistu, ressursse ja viipasid;
- kirjeldada, kuidas sobituvad tööriistataotlusse õigused ja kasutaja heakskiit.

## Mis on Model Context Protocol?

MCP ehk **Model Context Protocol (MCP)** on **avatud protokoll** mille kaudu tehisintellekti
rakendused saavad andmete ja toimingutega ühenduse luua. A **protokoll** on reeglistik
sõnumite vahetamiseks. A **suur keelemudel (LLM)** on mudel, mis on treenitud
keelt mõistma ja looma. A **tööriist** on toiming, mida rakendus
saab taotleda, näiteks otsing või arvutus. MCP **server** on programm,
mis pakub tööriistu või andmeid. MCP **klient** on rakenduse osa, mis
saadab serverile taotlusi. Rakendusliides (API) on
viis, kuidas tarkvara saab taotleda mõne teise komponendi funktsionaalsust. LLM võib
tegevust soovitada, kuid rakendus otsustab, kas see ellu viia ja milliseid
tulemusi mudeliga jagada.

---

## Miks on ühisest protokollist kasu?

Tehisintellekti rakenduste arenedes võib ühine protokoll muuta integratsioonide loomise,
muutmise ja taaskasutamise lihtsamaks. MCP aitab järgmiselt:

- pakub ühist liidest rakenduse klientide ja serverite vahel
- vähendab hapraid, ühekordseid kohandatud lahendusi
- võimaldab ühilduvaid servereid taaskasutada eri hostrakendustes

Jälgi protokolli muudatusi ja haldust
[MCP ametlikust hoidlast](https://github.com/modelcontextprotocol/modelcontextprotocol)
. Avatud protokoll ei taga,
et kõik teostused toetavad sama versiooni või valikulisi funktsioone.

## Kuidas MCP vähendab korduvat integratsioonitööd

Ilma ühise protokollita võib rakendus vajada iga tööriista või andmeallika jaoks eraldi integratsiooni. MCP asendab osa korduvast tööst
ühiste sõnumitega. Iga server vajab ikkagi oma integratsiooni teenusega,
mida see pakub, ning tähtsad on nii ühilduvus kui ka hooldus.
Ühise protokolli eelised

### Ühise protokolli eelised

| Eelis | Kirjeldus |
| --- | --- |
| Ühilduvus | Ühine viis eri rakenduste suhtlemiseks |
| Ühtsus | Ühised sõnumivormingud |
| Taaskasutus | Servereid saab jagada hostidega, millel on nende kasutamiseks luba |
| Arenduse kiirus | Ühiskasutatavad teegid vähendavad korduvat integratsioonitööd |

---

## MCP arhitektuur

MCP kasutab **klient-serveri mudelit**, , kus:

- **MCP hostid** on rakendused, näiteks koodiredaktor või assistent, mis koordineerivad
  juurdepääsu mudelile, kasutajasuhtlust ja õigusi. Host võib kasutada kohalikku mudelit
  või kaugmudeli pakkujat.
- **MCP kliendid** on hostis paiknevad protokollikomponendid, mis saadavad taotlusi
  MCP serveritele.
- **MCP serverid** pakuvad tööriistu, ressursse, viipasid ja muid protokolli funktsioone.

### Mida server võib pakkuda

- **Ressursid** – andmed, mida klient saab lugeda, näiteks dokument.
- **Viibad** – korduvkasutatavad sõnumimallid, mis aitavad kasutajatel või rakendustel
  mudelit suunata.
- **Tööriistad** – toimingud, mida klient saab taotleda, näiteks otsing või arvutus.

Järgmisi valikulisi protokollidetaile pole harjutuse jaoks vaja:

- **Lisateabe küsimine** – Kui server vajab toimingu lõpuleviimiseks
  lisateavet, võib see paluda hostil seda teavet küsida. Host võib küsida
  kasutajalt, kontrollida oma reegleid ja saata heakskiidetud vastusega uue taotluse.
- **Sampling** – vanem funktsioon, mis võimaldas serveril paluda hostil oma
  mudelit kasutada. Sampling on aegunud (ja seda ei soovitata enam uutes
  teostustes) MCP-s `2026-07-28`. Uued serverid ei tohiks Samplingut kasutusele võtta.
  Mudelivajav server võib kasutada eraldi heakskiidetud ühendust mudelit pakkuva
  teenusega. MCP ei käivita mudeleid.
- **Roots** – vanem funktsioon failisüsteemi asukohtade jagamiseks serveriga.
  Roots on aegunud (ja seda ei soovitata enam uutes teostustes) MCP-s
  `2026-07-28`. Kasuta selle asemel tööriista sisendit, ressursiidentifikaatoreid või usaldusväärset serveri
  konfiguratsiooni.

### Kuidas sõnumid liiguvad

MCP määratleb nii sõnumid kui ka nende liikumise:

- **Sõnumid**: MCP kasutab JSON-RPC 2.0-t, mis on levinud viis tarkvarale taotluste
  ja vastuste saatmiseks.
- **Transport**: Standardne sisend ja väljund (stdio) võimaldab hostil kohaliku programmiga suhelda.
  Streamable HTTP ühendab hosti serveriga HTTP kaudu; server võib töötada samas arvutis või mõnes teises. See võib kasutada serveri saadetud sündmusi
  serveriga suhtlemiseks HTTP kaudu; server võib töötada samas arvutis või mõnes teises. See võib kasutada serveri saadetud
  sündmusi (SSE-d) vastuse osade kaupa saatmiseks nende valmimise ajal. Vanem HTTP+SSE-transport
  on aegunud (ja seda ei soovitata enam uutes teostustes).

Sõnumite üksikasju pole veel vaja pähe õppida. MCP-s `2026-07-28`, sisaldab iga
taotlus metaandmetes protokolli- ja kliendiandmeid (lisateavet, mis on
taotlusele lisatud). Server saab kliendile teada anda, milliseid
funktsioone see toetab. Kui nende protokolliversioonid ei ühti, tagastab server
vea. Rakendus vastutab endiselt oma oleku jälgimise ja otsustamise eest,
kellel on õigus iga toiming teha.

---

## Kuidas MCP-taotlus toimib

Näiteks võib assistent kasutada kalkulaatoriserverit küsimusele vastamiseks:

1. Kasutaja esitab hostile küsimuse. Host kontrollib, milliseid funktsioone server
   pakub, ja loetleb MCP kliendi kaudu saadaolevad tööriistad.
2. Mudel saab lubatud konteksti ja tööriistade kirjeldused ning võib teha ettepaneku
   kutsuda tööriista.
3. Host kontrollib, millised toimingud on reeglite järgi lubatud, küsib vajaduse korral heakskiidu
   ja saadab kutse kliendi kaudu. Server kontrollib sõltumatult,
   kas taotlus on lubatud.
4. Server teeb toimingu ja tagastab tulemuse hostile. Host võib seda mudeliga jagada
   ning kuvab seejärel vastuse kasutajale.

Järgmine diagramm näitab ka valikulist teist serverit. Host
suhtleb oma mudeliga MCP klientidest eraldi.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Tekstiline kirjeldus:** Rakendus suhtleb tehisintellekti mudeliga eraldi. See
kasutab üht MCP klienti kohaliku kalkulaatoriserveriga suhtlemiseks ja teist MCP klienti
kaugotsinguserveriga suhtlemiseks. Kasutaja saadab rakendusele küsimuse
ja saab sellelt vastuse.

## Loo hiljem server

MCP serverid võimaldavad tehisintellekti rakendustel kasutada rohkem tööriistu ja andmeid.

Pärast põhimõistete õppetundi juhendavad alustamisõppetunnid sind
serveri ja kliendi loomisel. Tarkvaraarenduskomplekt (SDK) pakub
teeke ja näiteid MCP-ga töötamiseks:

- [Pythoni SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScripti SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Esimene [serveri loomise õppetund](../03-GettingStarted/01-first-server/README.md) on
pärast põhimõistete omandamist praktiline alguspunkt. Hilisemaks viiteks on
[praktilised teostused](../04-PracticalImplementation/README.md) mõeldud
valikuliseks kasutamiseks. Järgi iga õppetunni seadistus- ja ühilduvusjuhiseid; SDK versioon üksi ei taga protokolli ühilduvust.
SDK versioon üksi ei taga protokolli ühilduvust.

## MCP kasutusnäiteid

MCP võimaldab tehisintellekti rakendustel kasutada eri tööriistu ja andmeid:

| Rakendus | Kirjeldus |
| --- | --- |
| Äriteave | Otsi teavet heakskiidetud ärisüsteemidest |
| Mitmeetapilised ülesanded | Kombineeri ülesande täitmiseks lubatud tööriistu |
| Teksti-, pildi- ja helirakendused | Töötle toetatud sisutüüpe |
| Värsked andmed | Too andmeallikast hiljutist teavet |

### Ühine liides, mitte mudeli API

USB-C analoogia aitab mõista ühist liidest, kuid sellel on
piirangud. MCP standardib suhtlust rakenduste klientide ja serverite vahel,
mitte seda, kuidas keelemudel vastuse loob või kuidas iga teenus töötab. Server
vajab endiselt koodi oma andmeallikaga ühenduse loomiseks ning host peab ikkagi
ühenduma keelemudeliga, kontrollima õigusi ja toetama serveritega sama MCP
versiooni.

Server võib pakkuda mitut tööriista. Igal tööriistal on nimi, kirjeldus ja
sisendskeem (ehk kirjeldus oodatava teabe kohta). Ühilduv
klient saab tööriistu loetleda ja taotleda serverilt ühe käivitamist. Tööriist on üks
serveri pakutav toiming, mitte teine nimetus serverile.

### Juurdepääs teabele

Server saab teha teabe rakendusele kättesaadavaks. Näiteks võib
server võimaldada rakendusel ettevõtte raamatukogust dokumente leida. Teine
server võib pakkuda tööriistu e-kirjade saatmiseks või kirjete uuendamiseks. Klient võib lugeda
dokumenti ressursina või paluda serveril otsingutööriista käivitada; ressursid ja
tööriistad on eri funktsioonid.

Kui server on seadistatud ja selle kasutamine heaks kiidetud, saab host teada, milliseid
funktsioone see pakub, ning standardvormingus loetleda lubatud tööriistu või ressursse.
Konfiguratsioon, sisselogimisandmed, kasutaja heakskiit või toetatud mudel võivad
siiski olla vajalikud. Tagastatud kirjeldused ja sisu on ebausaldusväärsed andmed, mitte
luba hosti reeglite eiramiseks.

Järgmine diagramm näitab rakendust, mis kasutab eri
teabe ja toimingute jaoks kahte serverit.

### Näide: kahe serveriga rakendus

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Tekstiline kirjeldus:** Kasutaja esitab rakendusele küsimuse. Rakendus
kasutab tehisintellekti mudeliga ühenduse loomiseks mudeliühendust ja kahe
serveriga suhtlemiseks eraldi MCP kliente. Kumbki server võib pakkuda teavet ja tööriistu. Rakendus
otsustab, milliseid tulemusi mudeliga jagada.

Host ühendab mitmest serverist saadud lubatud tööriistad ja andmed. MCP ei
ühenda servereid automaatselt omavahel. Server võib kasutada ka MCP
klienti teise serveriga ühenduse loomiseks, kuid selleks on vaja eraldi seadistust,
sisselogimisandmeid, õigusi ja turvakontrolle.

Serverite ühendamine ei ühenda nende õigusi. Anna igale ühendusele ainult vajalik
juurdepääs. Ära kunagi edasta ühe teenuse juurdepääsutõendit (ehk mandaati, mis
tõendab juurdepääsu) teisele teenusele.

### Valikuline: lisateabe küsimine tööriista kasutamisel

See valikuline näide laiendab eespool kirjeldatud lisateabe küsimise funktsiooni. Kui
server ei saa toimingut lisateabeta lõpule viia, küsib see seda hostilt.
Host otsustab, kas kasutajalt küsida ja kas vastus on
lubatud. Seejärel saadab host serverile uue taotluse. Server tagastab
tulemuse hostile, kes otsustab, millist teavet mudeliga jagada.

## Praktilised eelised ja piirangud

MCP võib aidata rakendusel järgmist teha:

- **Leida värsket teavet**: Mudelid saavad kasutada teavet allikast, mis jääb
  nende treeningandmetest väljapoole.
- **Kasutada eriotstarbelisi toiminguid**: Mudelid saavad paluda tööriistadel teha ülesandeid, mida nad ise
  teha ei suuda.
- **Kasutada lisakonteksti**: Hangitud teave võib aidata küsimusele vastata,
  kuid see võib olla puudulik, vale või pahatahtlik ning vajab kontrollimist.
- **Kontrollida jagatavaid andmeid**: Host saab piirata, millised andmed mudelini jõuavad.
  MCP üksi ei taga privaatsust ega takista tundlike andmete sattumist
  viipadesse, logidesse või tööriistade tulemustesse

## Valikuline praktiline harjutus: käivita kohalik kalkulaatoriserver

Allolev mõtteharjutus ei vaja tarkvara. Kui soovid näha, kuidas MCP
klient päris serveriga suhtleb, käivita hoidlas olev Pythoni kalkulaatori
test. Test käivitab serveri kohaliku protsessina, kontrollib selle protokolli
tuge ja kutsub standardse sisendi ja väljundi kaudu välja selle kalkulaatoritööriistu
(stdio). See ei kutsu pilveteenust ega vaja API-võtit. Serveri
lähtekood ja testid asuvad failis
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Nõuded:** Selle hoidla kohalik koopia, CPython 3.13.17 ja
internetiühendus pakettide allalaadimiseks. Laadi hoidla alla ja paki lahti
või kasuta olemasolevat koopiat. Nendes käskudes on hoidla juurkaust
kausta, mis sisaldab faili `03-GettingStarted`; alusta sealt. Näites on Pythoni
MCP SDK versiooniks määratud 2.3.0. Need käsud loovad näitekausta sisse virtuaalkeskkonna,
nii et pakette ei paigaldata süsteemi Pythonisse. Keskkonda pole vaja
aktiveerida ega serverit käsitsi käivitada.

1. Liigu näitekausta ja kontrolli, kas Python on paigaldatud. Versiooni
   käsk peaks väljastama `Python 3.13.17`.
2. Loo eraldatud keskkond, paigalda näite ja testi sõltuvused
   ning käivita test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS ja Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Oodatav tulemus:** Pytest teatab `1 passed`. Test kinnitab, et
klient tuvastab serveri MCP toe `2026-07-28`ja seejärel kutsub välja
kalkulaatoritööriistad, et kontrollida, kas liitmine, lahutamine, korrutamine ja
jagamine annavad oodatud tulemused ning nulliga jagamine tagastab vea.

**Tõrkeotsing:** Kui Python teatab teistsuguse versiooni, installige CPython
3.13.17 ja kasutage seda interpretaatorit keskkonna loomiseks. Kui näete
`ModuleNotFoundError` for `mcp` or `pytest`, käivitage uuesti `pip install` käsk
ülaltoodud ja seejärel käivitage test sama virtuaalkeskkonna Pythoni
käivitatava failiga. Kui näidisekausta ei leita, minge tagasi hoidla juurkausta
ja proovige uuesti. Ebaõnnestunud test sisaldab väidet või serveri tõrget, mis vajab
tähelepanu; ärge käsitlege seda õnnestunud tulemusena.

## Harjutus: jälgi päringut

Selle harjutuse jaoks pole tarkvara ega kontot vaja. Kujutlege, et palute assistendil
arvutada `12 + 8`. Selle hostil on juurdepääs kalkulaatori MCP-serverile.

1. Tehke kindlaks, kes on selles stsenaariumis host, klient, server ja mudel.
2. Jälgige päringu teekonda kasutaja küsimusest vastuseni. Kes otsustab,
   kas kavandatud arvutus käivitatakse?
3. Kui server pakub ka tööriista, mis kustutab faili, kas mudeli
   ettepanekust üksi piisab selle toimingu lubamiseks?

### Kontrolli oma arusaamist

1. Assistendirakendus on **host**. Selle MCP **klient** saadab päringuid
   kalkulaatori **serverile**. Keele **mudel** tõlgendab
   küsimust ja võib pakkuda arvutust.
2. Host edastab mudelile lubatud tööriistade kirjeldused. Kui mudel
   pakub arvutust, kontrollib host eeskirju ja vajaduse korral nõuab heakskiitu,
   seejärel saadab selle klient päringu serverile. Server tagastab `20`;
   host saab selle tulemuse mudelile edastada ja vastuse kuvada. Selles mõttelises harjutuses ei käivitatud tegelikult ühtegi serverit.
   selles mõttelises harjutuses ei käivitatud tegelikult ühtegi serverit.
3. Ei. Host peab jõustama oma eeskirju ja vajaduse korral saama heakskiidu;
   server jõustab juurdepääsu kontrolli iseseisvalt. Käsitlege tööriista tulemusi
   usaldamatute andmetena, mitte juhistena nendest kontrollidest möödahiilimiseks.

Kui ajasite kliendi ja serveri segamini, vaadake uuesti läbi [MCP arhitektuur](#mcp-architecture)
ja lugege pärast selle diagrammi tekstilist kirjeldust. Kui te pole kindel, kuidas
heakskiit toimib, vaadake üle [MCP-päringu toimimine](#how-an-mcp-request-works).

## Peamised järeldused

MCP kasutamise peamised järeldused on järgmised:

- **MCP** standardiseerib, kuidas rakenduste kliendid serveritega suhtlevad, kui need
  pakuvad tööriistu ja andmeid; mudeli integreerimine on eraldi
- Muudab lihtsamaks **tööriistade ja andmete lisamise** rakendusse
- Kasutab **ühtseid sõnumeid** suhtluseks
- Võimaldab rakendustel **ühilduvaid servereid taaskasutada** rohkemate ülesannete jaoks

## Lisamaterjalid

- [MCP GitHubi hoidla](https://github.com/modelcontextprotocol)

## Jätka edasi

Eelmine: [Õppekava ülevaade](../README.md) · Järgmine:
[Põhimõisted](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->