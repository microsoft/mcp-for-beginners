# Vodnik za učenje MCP za začetnike

Spremljajte pet stopenj: od razumevanja MCP do izdelave, zaščite in uporabe
lastne integracije. Začnite z [glavnim README-jem](./README.md), za načrtovanje učenja uporabite
spodnji zemljevid, neznane izraze pa poiščite v
[slovarju](./00-Introduction/glossary.md) .

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specifikacija in povezane vstopne točke učnega načrta so bile preverjene
3. decembra 2026. Ciljna revizija lekcije ne zagotavlja, da jo podpira vsak
zunanji gostitelj ali storitev; upoštevajte opombe o združljivosti v tej lekciji.

## Izberite svojo pot

- **Če ste novi v MCP:** Začnite pri [Razumevanje](#stage-1-understand), nato opravite
  [Izdelavo](#stage-2-build), [Zaščito](#stage-3-secure)in
  [Uporabo](#stage-4-apply) preden izberete temo [Nadaljnje raziskovanje](#stage-5-go-further) .
- **Izbirna hitra pot:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Ocenjeno 180–345 minut (približno 3–6 ur), brez časa za nastavitev.** Ta pot
  preskoči lekcije izdelave; vrnite se k njim v [2. stopnji](#stage-2-build) preden se
  zanašate na odjemalce LLM, integracije gostiteljev ali oddaljene transporte.
- **Če ste že izdelali lokalni strežnik:** preverite mejnike Razumevanja in Izdelave,
  nato začnite pri Zaščiti. Izberite en programski jezik, ne vseh izvedb.
- **Če raziskujete brez dostopa do oblaka:** Sledite Razumevanju ter lokalnim vajam za
  strežnik/in odjemalca v sklopu Izdelave. Vaje za ponudnika modela, ponudnika identitete in
  uvajanje imajo ločene predpogoje; storitev ne vzpostavljajte
  samo zato, da bi prebrali učni načrt.

## Preden začnete

Za Razumevanje ne potrebujete izkušenj z MCP ali računa v oblaku. Pri Izdelavi morate znati
urediti datoteko in zagnati terminalski ukaz v enem od podprtih jezikov.
Za pripravo tega jezika uporabite [Uvod](./03-GettingStarted/README.md) . Pripravite njegov
izvajalno okolje, upravljalnik paketov in urejevalnik. Vsak vzorčni README vsebuje svoje
odvisnosti in ukaze.

Gostitelj [gostitelj](./00-Introduction/glossary.md#host) upravlja dostop do modela in dovoljenja;
njegovi [odjemalci](./00-Introduction/glossary.md#client) komunicirajo s
[strežniki](./00-Introduction/glossary.md#server). Model lahko predlaga
[klic orodja](./00-Introduction/glossary.md#tool) , vendar sam ni odjemalec MCP.
Pred povezovanjem resničnih podatkov ali orodij, ki lahko zapisujejo, začnite z lokalnim kalkulatorjem.

**Ravni opisujejo začetna znanja:** Začetniška raven pomeni, da še niste delali z MCP;
srednja raven pomeni, da znate izdelati in pregledati lokalno orodje; napredna pa, da ga
znate tudi preizkusiti in pojasniti meje njegove avtorizacije.

**Vsi časovni okviri so ocene za načrtovanje, ne izmerjeni časi dokončanja.** Predvidite
20–40 minut za branje koncepta ali študije primera, 45–90 minut za običajno
praktično lekcijo in 60–120 minut za napredno integracijo. Izjeme so
navedene spodaj. Časi ne vključujejo namestitve izvajalnega okolja, prenosov, vzpostavitve storitev v oblaku
in odpravljanja težav. Kazala za navigacijo in alternativne jezikovne rešitve
niso dodatne časovno omejene lekcije.

## Učna pot v petih stopnjah

| Stopnja | Cilj | Pripravljeni ste nadaljevati, ko znate ... |
| --- | --- | --- |
| [1. Razumevanje](#stage-1-understand) | Razložiti protokol in njegove meje | Razlikovati med gostiteljem, odjemalcem, strežnikom, orodjem, virom in pozivom. |
| [2. Izdelava](#stage-2-build) | Zagnati in pregledati lokalni strežnik in odjemalca | Poklicati orodje, pregledati njegove argumente in rezultat ter razložiti transport. |
| [3. Zaščita](#stage-3-secure) | Zaščititi dostop, preden delite integracijo | Razlikovati med avtentikacijo in avtorizacijo ter zavrniti nepooblaščeno operacijo. |
| [4. Uporaba](#stage-4-apply) | Preizkusiti in uporabiti integracijo v resničnem scenariju | Prikazati uspešen preizkus, razložiti napako in utemeljiti varnostne ukrepe pri uvajanju. |
| [5. Nadaljnje raziskovanje](#stage-5-go-further) | Izbrati specializacijo ali prispevati | Dokončati izbrano vejo ter dokumentirati predpostavke in omejitve. |

Vsaka lekcija ima spodaj določeno eno **matično stopnjo** . Številke map ostajajo nespremenjene:
vrstni red učenja ni preprosto enak vrstnemu redu map. Podporni vzorčni in rešitveni
README-ji sodijo v isto stopnjo kot njihova nadrejena lekcija. K referencam in
slovarju se lahko vrnete na kateri koli stopnji.

## 1. stopnja: Razumevanje

**Vstopni pogoji:** Brez izkušenj z MCP. **Raven:** Začetniška.
Berite po tem vrstnem redu; slovar uporabljajte kot referenco, ne kot gradivo za učenje na pamet.

| Vrstni red | Lekcija | Ocenjeni čas |
| --- | --- | --- |
| 1 | [00 Uvod](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Osnovni pojmi](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Specifikacija 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Preverjanje znanja:** Opišite, kako gostitelj z odjemalcem pokliče strežnik, in navedite po en primer
vira, [vira](./00-Introduction/glossary.md#resource),
[poziva](./00-Introduction/glossary.md#prompt)in orodja. Pojasnite, zakaj opis orodja
ne daje dovoljenja za njegovo izvajanje. Nadaljujte z Izdelavo.

## 2. stopnja: Izdelava

**Vstopni pogoji:** Opravljeno preverjanje znanja iz Razumevanja in nastavljeno programsko okolje.
**Raven:** Začetniška. Najprej opravite
[nastavitev okolja](./03-GettingStarted/README.md), nato sledite osnovnemu vrstnemu redu.
Odjemalec LLM potrebuje konfiguracijo ponudnika, opisano v tej lekciji;
poverilnic ne shranjujte v izvorne datoteke.

| Vrstni red | Lekcija | Ocenjeni čas |
| --- | --- | --- |
| 1 | [03.01 Vaš prvi strežnik](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Odjemalec](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Odjemalec z LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 Integracija z VS Code](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 Transport stdio](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Izbirno | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Izbirno | [03.12 Konfiguracija gostiteljev MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Izbirno – potreben je oblak | [03.16 Kaj je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, plačljivi viri) | 30–45 min |

Pri lekciji 03.02 so [celotni primeri odjemalca](./03-GettingStarted/02-client/complete_examples.md)
izbirno podporno gradivo, ne dodaten časovno omejen osnovni korak.

Izbirne lekcije so alternativne vaje za orodja/gostitelja, ne pa predpogoji
za vse poznejše lekcije. Upoštevajte navedene zahteve za urejevalnik in račun.
Če nimate računa pri ponudniku modela, najprej opravite delo z lokalnim strežnikom,/odjemalcem
in transportom, k vaji z LLM pa se vrnite pozneje.

Pri Inspectorju uporabite popravljeno izdajo 2.18.0 in izberite sodobni protokol.
Če ta različica ni na voljo v vašem registru,
[vodnik za Inspector](./03-GettingStarted/13-mcp-inspector/README.md) vsebuje povezavo do
alternativnega CLI-ja, zgrajenega iz izvorne kode. Ne uporabite prizadete izdaje 2.17.0.

**Preverjanje znanja:** Z odjemalcem izvedite klic kalkulatorja, preglejte rezultat
in razložite razliko med [stdio](./00-Introduction/glossary.md#stdio) in
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Če želite, že zdaj [vadite lokalna preverjanja iz lekcije 03.08 Testiranje](./03-GettingStarted/08-testing/README.md)
, katere matična stopnja je Uporaba. Neavtenticirane primere uporabljajte lokalno,
nato pa nadaljujte z Zaščito, preden uporabite občutljive podatke ali delite strežnik.

## 3. stopnja: Zaščita

**Vstopni pogoji:** Opravljeno preverjanje znanja iz Izdelave. **Raven:** Srednja za praktično delo;
pregled varnosti je primeren tudi za začetnike. Podporna branja imajo
spodaj navedene lastne ravni.
Pred dodajanjem poverilnic v aplikacijo preberite pregled.

| Vrstni red | Lekcija | Ocenjeni čas |
| --- | --- | --- |
| 1 | [02 Pregled varnosti](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Preprosta avtentikacija](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Avtorizacija OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Vaja Entra zahteva konfiguracijo/aplikacije najemnika, opisano v njenem
README-ju. Če nimate ustreznega dostopa, preberite zasnovo, ne da bi vzpostavljali vire.
Osnovna avtentikacija ali samostojen prikaz
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) ni nadomestilo
za tok avtorizacije MCP HTTP.

Ta podporna branja uporabite po potrebi; vsa sodijo v Zaščito. Kontrolni seznami za podjetja
so izbirne reference, ne predpogoji za prvi lokalni strežnik.

| Branje ali vaja | Raven | Ocenjeni čas |
| --- | --- | --- |
| [Najboljše varnostne prakse](./02-Security/mcp-security-best-practices.md) | Srednja do napredna | 30 min |
| [Varnostni ukrepi](./02-Security/mcp-security-controls.md) | Napredna | 40 min |
| [Hitri referenčni vodnik za najboljše prakse](./02-Security/mcp-best-practices.md) | Srednja | 30 min |
| [Pojmi Azure Content Safety](./02-Security/azure-content-safety.md) | Začetna do srednja | 20 min |
| [Izvedba Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referenčna zasnova) | Srednja | 20 min |
| [Primerjava CIMD in zastarelega DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Napredna | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) opisuje
metapodatke odjemalca; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
je zastarela alternativa za registracijo.

**Preverjanje znanja:** Pojasnite razliko med [avtentikacijo](./00-Introduction/glossary.md#authentication)
in [avtorizacijo](./00-Introduction/glossary.md#authorization), ugotovite,
za katero storitev je namenjen žeton za dostop, in v lokalni vaji prikažite zavrnitev
nepooblaščene zahteve. Lekciji OAuth in Entra sta tukaj,
čeprav sta shranjeni v modulu 05. Ponovite ju pred lekcijo o
uvajanju in vsako integracijo Nadaljnjega raziskovanja, ki je odvisna od identitete.

## 4. stopnja: Uporaba

**Vstopni pogoji:** Opravljeno preverjanje znanja iz Zaščite. **Raven:** Srednja.
Vrnite se v modul 03, kjer so testiranje in uvajanje, nato pa uporabite te veščine v
modulu 04, preglejte zanesljivost v modulu 08 in izberite študijo primera iz modula 09.
Uvajanje zahteva predpogoje, specifične za platformo, navedene v lekciji, in lahko
povzroči stroške; zasnova uvajanja še ne dokazuje, da je okolje pripravljeno.

| Vrstni red | Lekcija | Ocenjeni čas |
| --- | --- | --- |
| 1 | [03.08 Testiranje](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Uvajanje](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Praktična izvedba](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Paginacija](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Izbirna vaja | [04 Predpomnjenje](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Najboljše prakse](./08-BestPractices/README.md) | 20–40 min |
| Izbirna vaja | [08 Stranski procesi za zanesljivost](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Izbirna vaja | [08 Zasnova orodij](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Pregled študij primerov](./09-CaseStudy/README.md) | 20–40 min |

Študijo primera izberite po osnovnih vajah. To so alternative, ne
zahteva za uvedbo vseh omenjenih storitev:

| Študija primera | Ocenjeni čas |
| --- | --- |
| [Potovalni agenti](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps in YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Pridobivanje dokumentacije, učni načrti in integracija z urejevalnikom](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Objavljanje v družbenih omrežjih](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Preverjanje:** Za izbrani primer izvedite preverjanja, pojasnite eno pričakovano
napako ter navedite zahteve glede zunanjih storitev in dovoljenj.
Preden ga delite, se vrnite v razdelek Secure in po spremembah konfiguracije
ponovite testiranje. Nadaljujte z vejo »Pojdi dlje«; ni vam treba dokončati vseh vej.

## Stopnja 5: Pojdi dlje

**Vstopna točka:** Uporabite preverjanje ter spodaj navedene predpogoje za vejo.
Izberite teme, ki podpirajo vaš cilj, namesto da bi napredne lekcije brali
po vrstnem redu v imeniku. Kazalo [naprednih tem](./05-AdvancedTopics/README.md)
in [kazalo primerov](./05-AdvancedTopics/samples/README.md) povezujeta gradiva z
njihovimi implementacijami. OAuth in Entra ostajata v sklopu Secure.

### Razširite svojo implementacijo

**Raven:** Napredno. Za izhodišče uporabite lokalni strežnik, ki ste ga preizkusili.
Teme, ki temeljijo na ponudnikih, zahtevajo poverilnice in vire, navedene v posamezni
lekciji; neposredno generiranje pri ponudniku ni zastarela funkcija MCP Sampling.
Za vajo neposrednega generiranja izberite podprto uvedbo, združljivo
z API-jem Responses in nastavitvami napora pri razmišljanju. Preverite predpogoje lekcije in
stroške; za lokalne preizkuse ne potrebujete računa v oblaku.

| Lekcija | Dodatni predpogoj ali poudarek | Predvideni čas |
| --- | --- | --- |
| [03.10 Napredna uporaba strežnika](./03-GettingStarted/10-advanced/README.md) | Orodja, viri in pozivi | 60–120 min |
| [03.14 Vprašajte uporabnika ali model (prestavljeno)](./03-GettingStarted/14-sampling/README.md) | Ohranjeno zaradi starih zaznamkov; vodi na 3.18 (vprašajte uporabnika) in 5.6 ali 3.3 (vprašajte model) | 5 min |
| [03.15 Aplikacije MCP](./03-GettingStarted/15-mcp-apps/README.md) | Združljiv gostitelj s podporo za Apps | 60–120 min |
| [03.16 Kaj je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (neobvezno – potreben je oblak) | Naročnina Azure in projekt Foundry z orodjarno (plačljivi viri) | 30–45 min |
| [03.17 Brezstanjskih zahtevki in izrecni ročaji](./03-GettingStarted/17-stateless-core/README.md) | Prve lekcije o strežniku/in odjemalcu; Python, TypeScript ali C# (Vrati za Javo in Rust pokrivajo samo osnovno izmenjavo); brez odvisnosti od oblaka | 45–60 min |
| [03.18 Večkratni krog uporabniškega vnosa](./03-GettingStarted/18-multi-round-trip/README.md) | Brezstanjskih zahtevki; Python, TypeScript ali C#; neobčutljivi lokalni vnosi; način URL v Pythonu, z odjemalcem za Javo, ki zagotavlja enakovredno podporo načinu URL | 45–60 min |
| [03.19 Naročnine in dogodki sprememb](./03-GettingStarted/19-subscriptions/README.md) | Brezstanjskih zahtevki in laboratorijska vaja predpomnjenja; samo Python; brez odvisnosti od oblaka | 30–45 min |
| [03.20 Selitev novembrskega para in dokaz, kateri protokol se je izvajal](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Brezstanjskih zahtevki; laboratorijska vaja za Python z migracijskimi karticami za Python, TypeScript, C#, Javo in Rust; brez odvisnosti od oblaka | 60–75 min |
| [05 Integracija z Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfiguracija Azure za delo v živo | 60–120 min |
| [05 Večmodalnost](./05-AdvancedTopics/mcp-multi-modality/README.md) | Podpora ponudnika/modela za izbrane medije | 60–120 min |
| [05 Dodatek k načrtovanju uvedbe OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (neobvezno) | [Lokalna lekcija o OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) in [študije primerov](./09-CaseStudy/README.md) | 60–120 min |
| [05 Izrecni kontekst](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI-ji virov in avtorizacija | 60–120 min |
| [05 Usmerjanje](./05-AdvancedTopics/mcp-routing/README.md) | Obravnava zahtevkov in sheme orodij | 60–120 min |
| [05 Neposreden klic modela](./05-AdvancedTopics/mcp-sampling/README.md) | Izrecna konfiguracija ponudnika modela, omejitve stroškov in privolitev | 60–120 min |
| [05 Prilagajanje obsegu](./05-AdvancedTopics/mcp-scaling/README.md) | Uporabite spoznanja o zanesljivosti in uvajanju | 60–120 min |
| [05 Utrjevanje varnosti](./05-AdvancedTopics/mcp-security/README.md) | Najprej znova preglejte Secure | 60–120 min |
| [05 Primer orodja za spletno iskanje](./05-AdvancedTopics/web-search-mcp/README.md) | Poverilnice SerpAPI za iskanje v živo | 60–120 min |
| [05 Pretakanje v realnem času](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP in preklic | 60–120 min |
| [05 Iskanje v realnem času](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Potek iskanja in obravnava rezultatov | 60–120 min |
| [05 Integracija agenta Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfiguracija Foundry za integracijo v živo | 60–120 min |
| [05 Inženiring konteksta](./05-AdvancedTopics/mcp-contextengineering/README.md) | Izrecni kontekst in rezultati orodij | 60–120 min |
| [05 Transporti po meri](./05-AdvancedTopics/mcp-transport/README.md) | Standardni transporti in JSON-RPC | 60–120 min |
| [05 Funkcije protokola](./05-AdvancedTopics/mcp-protocol-features/README.md) | Odkrivanje, metapodatki in napake | 60–120 min |
| [05 Večagentsko nasprotniško sklepanje](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkestracija agentov in omejen dostop do orodij | 60–120 min |
| [05.18 Gostovani agent s Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (neobvezno – potreben je oblak) | Lekcija 03.16; naročnina Azure, projekt Foundry z orodjarno in uveden model (plačljivi viri); samo Python ali .NET | 60–90 min |
| [05.19 Razširitve beta: Skills, Server Cards in Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (izbirno) | Funkcije protokola; samo Python; lokalni preizkusni primer za Events v načinu poll | 45–60 min |
| [05.20 Razširitev Tasks: vrnite opravilo, ne obljube](./05-AdvancedTopics/mcp-tasks/README.md) | Funkcije protokola; Python ali C#; lokalna shramba opravil | 60–75 min |
| [05.21 Pravilnik prehoda: avtorizirajte zahtevek, ki ga prehod dejansko posreduje](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Brezstanjskih zahtevki in osnove OAuth; Python ali TypeScript; lokalni izdajatelj; izbirni pravilnik APIM se ne uporabi | 75–90 min |
| [05.22 Preverjanje pristnosti v podjetju: kdo je izdal ta žeton in za koga?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Osnove OAuth in [lekcija o varnosti](./02-Security/README.md); Python ali TypeScript; samo lokalni izdajatelji, brez najemnika Entra ali Okta | 60–90 min |

### Učite se od skupnosti

**Raven:** Srednje. Pripravite konkretno vprašanje ali manjšo spremembo za razpravo.
Preberite 06 in nato 07; vodnik za strežnike uporabljajte kot referenco, ne pa kot potrditev
vseh navedenih integracij.

| Lekcija | Predvideni čas |
| --- | --- |
| [06 Prispevki skupnosti](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Odkritje ni isto kot zaupanje](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Spoznanja iz zgodnje uporabe](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Vodnik Microsofta za strežnike MCP](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Izdelajte celoten potek dela

**Raven:** Srednje. Upoštevajte predpogoje
[modula 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
za Python, Git, urejevalnik in izbrane vaje z brskalnikom/in modelom.
Te laboratorijske vaje opravite po vrsti:

| Laboratorijska vaja | Predvideni čas |
| --- | --- |
| [10.1 Raziskovanje modelov in agentov](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Povezava agenta brskalnika](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Izdelava vremenskega strežnika](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Avtomatizacija razvojnega poteka dela](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Dodajte pridobivanje podatkov iz zbirke podatkov

**Raven:** Napredno. Uporabite
[pregled laboratorijske vaje za zbirke podatkov in RAG](./11-MCPServerHandsOnLabs/README.md)
za izbiro vaj brez povezave ali nastavljenega PostgreSQL/za delo z Azure.
Spoznajte [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
in [vdelave](./00-Introduction/glossary.md#embedding) kot koncepte aplikacij,
ne pa kot dodatne primitive MCP. Laboratorijske vaje opravite po vrsti; skupaj sestavljajo eno aplikacijo.

| Laboratorijska vaja | Predvideni čas |
| --- | --- |
| [11.00 Uvod](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arhitektura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Varnost](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Nastavitev](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Zbirka podatkov](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Strežnik MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Orodja](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semantično iskanje](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testiranje](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Uvajanje](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Izbirno: dve dejanski repliki](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Spremljanje](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Najboljše prakse](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Raziščite drug gostiteljski program

**Raven:** Srednje. Uporabite
[pregled orodij](./12-tooling/README.md) in pred povezavo strežnika preverite podprto revizijo protokola gostiteljskega programa
ter njegov model dovoljenj.

| Lekcija | Predvideni čas |
| --- | --- |
| [12.01 MCP v aplikaciji GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Preverjanje:** Pojasnite, kaj prinaša izbrana veja, izvedite njeno lokalno
vajo, kjer je na voljo, in razlikujte med lokalnimi testnimi podatki ter vedenjem
ponudnika v živo. Če spremenite transporte, se vrnite k testiranju in razdelku Secure; enako velja za spremembe
poverilnic, dostopa do podatkov ali stranskih učinkov.

## Nadaljujte z učenjem

Za definicije uporabite [glosar](./00-Introduction/glossary.md) , za protokolna
[uradno dokumentacijo MCP](https://modelcontextprotocol.io/) navodila, za razvoj SDK-jev in specifikacije pa
organizacijo MCP na GitHubu [.](https://github.com/modelcontextprotocol)
Za prispevanje manjše izboljšave upoštevajte navodila v razdelku

Prispevki skupnosti
[.](./06-CommunityContributions/README.md).
Učni načrt vključuje vzorce za posamezne programske jezike, ilustracije izvorne kode in
samodejno ustvarjene prevode; kot izhodišče za spremembo izvorne kode uporabite angleško lekcijo in njen vzorčni
README.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->