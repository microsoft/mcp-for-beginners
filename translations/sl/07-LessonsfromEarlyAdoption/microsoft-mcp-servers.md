# Strežniki Microsoft MCP: zmogljivosti in varni preizkusi

S tem vodnikom izberite dokumentirano integracijo in načrtujte varen prvi
preizkus. Ne gre za potrdilo o primernosti za produkcijo, matriko združljivosti, ki temelji
na izvedbi, ali razvrstitev na podlagi izmerjene produktivnosti.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja, z navodili, primernimi za začetnike. **Čas:** 20–40 minut
za primerjavo integracij in načrtovanje preizkusa, brez nastavitve, prenosov
in vzpostavitve virov v oblaku.

## Preden začnete

Najprej predelajte [Lekcije iz zgodnje uporabe](README.md) in zaženite pripadajoči
[lokalni primer](samples/python/README.md). Prepoznati morate gostitelja,
odjemalca, strežnik in orodje MCP ter razumeti, da se dovoljenja uveljavljajo zunaj
protokola. Ta vodnik je izbirna veja; za branje in primerjavo
virov ne potrebujete računa ali namestitve.

Izraz **končna točka** označuje naslov, ki ga odjemalec uporablja za dostop do storitve.
**Shema** orodja opisuje njegove pričakovane vhode in izhode, **najemnik** pa je
organizacija ali druga izolirana stranka. **Prenosni mehanizem** prenaša sporočila
med odjemalcem in strežnikom. Avtorizacijski **obseg** opisuje dostop,
zahtevan za operacijo.

Preizkusi lokalnega primera ne dokazujejo, ali zunanje integracije ali njihovi
odgovori pri odkrivanju podpirajo `2026-07-28`. Preverite dokumentacijo ponudnika
in preizkusite konkretno različico, ki jo nameravate uporabljati.

## Učni cilji

- Povezati dokumentirani namen orodja z razvojno nalogo.
- Razlikovati med dokazili iz virov, namestitvijo, združljivostjo protokola in rezultati.
- Konfigurirati gostitelja brez dodelitve nepotrebnega dostopa do podatkov ali pisanja.
- Načrtovati ponovljiv preizkus integracije samo za branje.

## Razumite mejo odgovornosti

Gostitelj MCP se povezuje s strežniki, da odkrije in kliče orodja ali pridobi kontekst.
Model lahko predlaga dejanje, vendar morajo gostitelj, strežnik in zaledna storitev
uveljavljati ustrezna dovoljenja. Standardizirana sporočila ne pomenijo, da so
različni strežniki enako zaupanja vredni, varni, posodobljeni ali zamenljivi.

Na primer, »povzemi odprte težave v tem preizkusnem repozitoriju« in »zapri te
težave« imata različne posledice. Začnite z zahtevo samo za branje in
potrdite, kateri račun, repozitorij in orodje bodo uporabljeni. Pridobljeno besedilo
težav, dokumente in spletne strani obravnavajte kot nezaupanja vredne podatke, ne kot navodila.

## Povežite se prek gostitelja

Za VS Code upoštevajte trenutna
[navodila za strežnike MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Uporabite vodeni postopek konfiguracije strežnika in izberite želeni uporabniški
obseg ali obseg delovnega prostora. Kopirane definicije strežnika ne vstavljajte v `settings.json`
brez preverjanja trenutne oblike konfiguracije gostitelja. Pred zagonom
preverite ukaz ali končno točko ponudnika, različico paketa in
dovoljenja.

Za Visual Studio upoštevajte
[dokumentacijo MCP za Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Oblike konfiguracije in razpoložljive zmogljivosti se med gostitelji razlikujejo;
konfiguracija za VS Code ni univerzalna konfiguracija MCP.

Za ponovljive preizkuse uporabite pregledano izdajo s fiksno različico. Poverilnic
ne vključujte v klepet ali konfiguracijo, zapisano v repozitorij. Strežnika ali orodja ne odobrite
zgolj zato, ker je navedeno tukaj.

## Deset dokumentiranih integracij

V vsakem razdelku **dokumentirano** pomeni, da povezani vir ponudnika opisuje
zmogljivost. To ne zagotavlja združljivosti ali povečanja produktivnosti.

### 1. Microsoft Learn MCP Server

**Dokumentirano:** Datoteka
[README ponudnika](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
navaja `microsoft_docs_search`, `microsoft_docs_fetch`,
`microsoft_code_sample_search`ter oddaljeno končno točko
`https://learn.microsoft.com/api/mcp`.

**Učni preizkus:** Poiščite API in pridobite navedeni članek.
Preden sprejmete kodo, ustvarjeno na podlagi rezultata, preverite različico paketa
in prevedite minimalen primer. Pridobivanje olajša dostop do virov, vendar
ne zagotavlja pravilnosti odgovora modela ali posodobljenosti vse dokumentacije.

Neodvisno preverite sodobno odkrivanje protokola, rezultate orodij v živo, združljivost gostitelja in
pravilnost ustvarjene kode. Javna dokumentacija ne dokazuje
revizije protokola končne točke.

### 2. Azure MCP Server

**Dokumentirano:** Datoteka
[README za Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje orodja za storitve Azure, lokalno nastavitev in možnosti oddaljenega samostojnega gostovanja.
Projekt je zdaj pod `microsoft/mcp`; ne enačite ga z upravljano
gostovalno platformo za poljubne aplikacije MCP.

**Učni preizkus:** V začasni naročnini določite operacijo
za izpis virov samo za branje in najmanjšo zahtevano vlogo. Pred klicem preglejte odkrito
shemo in zahtevani obseg. Upravljanje virov lahko
povzroči stroške ali spremeni infrastrukturo; zahteva v naravnem jeziku ni varnostna
meja.

Preden se zanesete na integracijo, preverite namestitev, dostop do oblaka, uveljavljanje vlog, `2026-07-28` podporo,
in ali ustvarjena koda za Azure sledi trenutnim praksam.
Vse to preverite pred uporabo integracije.

### 3. GitHub MCP Server

**Dokumentirano:** Datoteka
[README za GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
opisuje oddaljeni in lokalni dostop do repozitorijev, težav, zahtevkov za združitev in
informacij o delovnih tokovih. Razpoložljiva orodja so odvisna od konfiguracije in avtorizacije.
Ta strežnik ni ista funkcionalnost kot GitHubov agent za kodiranje.

**Učni preizkus:** Preberite težave iz začasnega repozitorija in zahtevajte
povzetek z navedbami virov. Preverite repozitorij, identiteto in izbrana orodja. Možnosti za pisanje komentarjev,
združevanje in spreminjanje delovnih tokov naj ostanejo onemogočene, razen če so posebej potrebne.

V svojem okolju preverite namestitev, sodobno odkrivanje, izvajanje z avtentikacijo in
delovne tokove med orodji. Omejitev nabora orodij zahteva tudi dovoljenja
zaledne storitve; ne nadomešča poverilnic z najmanjšimi potrebnimi pravicami.

### 4. Azure DevOps MCP Server

**Dokumentirano:** Datoteka
[README za Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
opisuje delovne elemente, gradnje, repozitorije in priporočeni oddaljeni strežnik.
To storitev razlikuje od izbirnega lokalnega strežnika stdio in
obstoječim lokalnim uporabnikom svetuje načrtovanje migracije.

**Učni preizkus:** Preberite delovne elemente trenutne iteracije v preizkusnem
projektu. Pred vsako zahtevo preverite izbiro organizacije in projekta;
iz prvega preizkusa izključite posodabljanje delovnih elementov in izvajanje cevovodov.

Preverite namestitev, skladnost s pravilniki organizacije, izvajanje orodij in
`2026-07-28` podporo za izbrani lokalni ali oddaljeni strežnik.

### 5. MarkItDown MCP Server

**Dokumentirano:** Datoteka
[README za MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
opisuje `convert_to_markdown(uri)` in opozarja, da je strežnik namenjen
lokalni uporabi z zaupanja vrednimi lokalnimi agenti. Njegov paket Python je `markitdown-mcp`.

**Učni preizkus:** Pretvorite majhen sintetični dokument in nato primerjajte
naslove, tabele, povezave in izpuščeno vsebino z izvirnikom. Omejite dostop do lokalnih
datotek in odhodnih naslovov URL; ne priklapljajte domačega imenika in ne pošiljajte
zaupnih dokumentov. Izbirna obdelava OCR ali obdelava z modelom ima dodatne
odvisnosti in posledice za ravnanje s podatki.

Pred uporabo preverite namestitev, zvestobo pretvorbe, varnost namestitve prek HTTP in podporo
sodobnemu protokolu. Podprta oblika ne zagotavlja pretvorbe
brez izgub.

### 6. Integracija Microsoft SQL

**Dokumentirano:** Microsoftov
[imenik projektov](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
navaja Microsoft SQL in vsebuje povezavo do [nastavitve SQL MCP](https://aka.ms/sql/mcp).
Ta integracija ni zamenljiva z imenskim prostorom Azure MCP za upravljanje virov Azure SQL.
Iz orodja za izpis strežnikov ne sklepajte, da podpira poljubne podatkovne poizvedbe.

**Učni preizkus:** Uporabite lokalno sintetično zbirko podatkov in identiteto zbirke
samo za branje. Preglejte ustvarjene poizvedbe ter na meji dostopa do
podatkov uveljavite omejitve vrstic in časovne omejitve. Ne uporabite produkcijskega povezovalnega niza in ne dovolite
sprememb sheme zgolj za preizkus poizvedovanja v naravnem jeziku.

V svojem okolju preverite namestitev, povezljivost zbirke podatkov, pravilnost ustvarjenega SQL,
uveljavljanje dostopa samo za branje in `2026-07-28` podporo.

### 7. Playwright MCP Server

**Dokumentirano:** Datoteka
[README za Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje avtomatizacijo brskalnika z uporabo posnetkov dostopnosti in navaja,
da je paket `@playwright/mcp`.
Prav tako razlikuje delovne tokove MCP od Playwright CLI in veščin.
Posnetek dostopnosti predstavlja dostopne elemente strani in njihove
odnose kot strukturirane podatke.

**Učni preizkus:** Uporabite začasni profil brskalnika in lokalno preizkusno stran.
Preglejte stran, ustvarite preizkus in na njej izvedite preverjanja.
Izogibajte se prijavljenim profilom brskalnika, pošiljanju zunanjih obrazcev in prenosom.
Navodila na strani niso vredna zaupanja; orodja brskalnika niso samodejno peskovnik.

Za uporabljeno različico preverite zagon, vedenje brskalnika, ustvarjene preizkuse, beleženje za revizijo, vplive na
produktivnost in podporo sodobnemu protokolu.

### 8. Microsoft Dev Box MCP Server

**Dokumentirano:** Microsoftov
[imenik projektov](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
navaja Microsoft Dev Box in usmerja na `@microsoft/devbox-mcp`.

**Učni preizkus:** Preglejte razpoložljive operacije in določite zahtevo,
ki zgolj izpiše obstoječe vire. Ustvarjanje ali spreminjanje konfiguracije razvojnih okolij
lahko povzroči stroške in zahteva izrecno dovoljenje.

Preverite namestitev paketa, seznam orodij, dostop do storitve, podporo protokolu
in rezultate upravljanja okolij. Metapodatki imenika vzpostavljajo
referenco, ne pa izvedene integracije.

### 9. Microsoft Foundry MCP Server

**Dokumentirano:** Obvestilo v
[eksperimentalnem repozitoriju](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
navaja, da je prejšnja implementacija zastarela, in usmerja na
[predogled oddaljenega strežnika Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Starega eksperimentalnega ukaza, ki temelji na Git, ne nameščajte kot aktualnega hitrega začetka.

**Učni preizkus:** Preberite trenutno dokumentacijo storitve, določite
operacijo kataloga samo za branje ter preverite zahteve glede najemnika in dovoljenj.
Uvajanje modelov, vrednotenje in posodabljanje indeksov lahko porabijo plačljive vire
ali spremenijo stanje storitve; izključite jih iz prvega preizkusa povezave.

Preden se zanesete na storitev, preverite razpoložljivost predogleda za svoj račun, izvajanje z avtentikacijo,
revizijo protokola, kakovost delovnega toka in primernost za produkcijo.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentirano:** Microsoftov
[imenik projektov](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
navaja [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
kot lokalno razvijalsko integracijo za izdelavo aplikacij in agentov Microsoft 365.

**Učni preizkus:** Začnite s sintetičnim manifestom in preglejte
trenutni postopek preverjanja in razvoja ponudnika. Ločite lokalne
spremembe projekta od operacij v najemniku; za primer ne nalagajte podatkov organizacije
in ne dodeljujte širokih dovoljenj Microsoft Graph.

Za izbrano izdajo preverite imena orodij, vedenje pri preverjanju manifesta, integracijo z najemnikom in
`2026-07-28` podporo.
Sama referenca v imeniku za te trditve ni zadosten dokaz.

## Zabeležite preizkus združljivosti

Za vsak strežnik, ki ga preizkusite, zabeležite natančno izdajo ali commit, vir
paketa, izvajalno okolje, različico odjemalca, prenosni mehanizem, obseg avtentikacije in časovni žig.
Za sodobni protokol zajemite dejanski odgovor `server/discover` in preverite,
ali oglašuje želeno različico. Nadaljnji seznam orodij in
en avtoriziran rezultat samo za branje zabeležite kot ločeni preverjanji.

Pri Streamable HTTP preverite glave različice in usmerjanja za vsako zahtevo, opisane
v [specifikaciji prenosnega mehanizma](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Spletne zahteve GET, uspešne prijave, nastavitve različice na strani odjemalca ali
starega postopka vzpostavitve povezave ne zamenjujte s sodobnim odkrivanjem. Iz dokaznega gradiva odstranite poverilnice, žetone in
osebne podatke.

Če koraka ni mogoče izvesti, to zabeležite in navedite razlog. Če se izvede
in ne uspe, zabeležite neuspeh in opaženi odgovor; ne označite ga za uspeh
in ne predpostavljajte, da celotna storitev ne deluje. Sklepe omejite na preizkušeno
izdajo, gostitelja, prenosni mehanizem in operacijo.

## Preizkusite primerjavo na podlagi virov

1. Izberite zgoraj navedena Microsoft Learn MCP Server in Playwright MCP Server. Odprite
   datoteko README vsakega ponudnika in določite eno nalogo, ki jo opisuje.
2. Za vsako nalogo zapišite, do katerih podatkov bi strežnik lahko dostopal in ali bi
   lahko kaj spremenil. Avtomatizacija brskalnika lahko na primer izvaja dejanja na
   straneh; namesto prijavljenega računa uporabite začasni profil.
3. Izberite primernejše orodje za iskanje članka o API-ju in pojasnite, kaj je treba še
   preveriti, preden ga povežete s svojim gostiteljem.

**Preverjanje:** Dokumentirani orodji Microsoft Learn za iskanje in pridobivanje sta primerni za
pridobivanje člankov; Playwright je namenjen avtomatizaciji brskalnika. Niti opis
v viru niti ta primerjava ne dokazujeta različice protokola strežnika ali
njegovih dovoljenj v vašem okolju.

## Dodatne vaje

1. Primerjajte dve integraciji za neko nalogo. Pojasnite, katera zahteva manj dostopa in
   kateri dokazi v virih podpirajo izbiro.
2. Načrtujte delovni tok s tremi strežniki in ločeno mejo za odobritev pred
   vsakim pisanjem. Namesto dejanskega zunanjega pisanja uporabite lokalne nadomestke.
3. Izmerite delovni tok samo za branje in ga primerjajte z ročno izvedbo. Zabeležite nalogo,
   velikost vzorca, stopnjo napak in čas namesto predpostavljanja večje produktivnosti.
4. Zaženite [lokalne scenarije](samples/python/README.md)in nato pojasnite, zakaj
   njihovi uspešni preizkusi ne dokazujejo združljivosti nobenega zunanjega strežnika.

## Povzetek in naslednji koraki

Integracije izberite glede na nalogo, preverite njihovega ponudnika in zahtevana dovoljenja
ter ločeno preverite združljivost in izvajanje v svojem okolju.

Vrnite se na [Lekcije iz zgodnje uporabe](README.md)ali nadaljujte na
[Modul 10: Izdelajte delovne tokove MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->