# Pouke iz ranog prihvaćanja

[![Videozapis koji predstavlja pouke ranih korisnika MCP-a](../../../translated_images/hr/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Upotrijebite verzionirani izvor u nastavku ako videozapis prikazuje stariju sintaksu SDK-a.

MCP standardizira pristup alatima, resursima i upitima. Ne odabire
model, ne provodi usklađenost s industrijskim standardima niti sam po sebi čini radnje alata sigurnima.
Ovaj modul razlikuje **ilustrativne scenarije za učenje** od **dokumentiranih
vanjskih projekata**, a zatim scenarije pretvara u lokalnu aplikaciju koja se može pokrenuti.

Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja, uz smjernice prilagođene početnicima. **Trajanje:** 20–40 minuta
za glavnu lekciju i lokalnu vježbu, bez instalacije i preuzimanja. Neobavezni
projekti traju dulje.

## Prije početka

Nastavite od [Modula 06: Zajednica i doprinosi](../06-CommunityContributions/README.md).
Ponovite njegove koncepte i provjerite kako se host, klijent, poslužitelj, alat, resurs i
upit međusobno uklapaju.
Ako su vam ti pojmovi nepoznati, vratite se na [Osnovne koncepte](../01-CoreConcepts/README.md).
Za lokalnu vježbu potrebni su Python i terminal; u njezinim
[uputama za postavljanje](samples/python/README.md) navedene su verzije. Nije potreban račun u oblaku
ni stvarni podaci o klijentima.

U ovoj lekciji **fiksni skup podataka** znači nepromjenjive testne podatke, **usmjeravanje modela** znači
odabir pružatelja modela koji obrađuje zahtjev, a **autorizacija** znači
provjeru ima li neki identitet dopuštenje za izvršavanje radnje.
SDK **je komplet za razvoj softvera, a** shema **opisuje oblik** podataka, a
prijenosni protokol **prenosi poruke između klijenta i poslužitelja.** JSON-RPC
**je format poruka koji MCP upotrebljava za zahtjeve, odgovore i** obavijesti;
metapodaci **su dodatne informacije priložene poruci.** Predmemorija
privremeno pohranjuje rezultate radi ponovne upotrebe; **korisnički prostor** je **organizacija ili drugi izolirani korisnik.** Slijedite ovaj put: pokrenite lokalnog klijenta, pročitajte tri scenarija, provjerite svoje
razumijevanje, a zatim odlučite želite li istražiti

vodič za Microsoftov poslužitelj
. Vodič je neobavezna
[grana prije nastavka na](microsoft-mcp-servers.md)Modul 10: Izrada tijekova rada MCP-a
Ciljevi učenja [Po završetku ovog modula moći ćete:](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Analizirati zahtjeve za integraciju korisničke podrške, zdravstva i financija.

Izraditi i isprobati aplikaciju MCP s alatima, resursima i upitima.

- Razlikovati mogućnosti protokola od pravila za host, pružatelja i autorizaciju.
- Procijeniti vanjsku implementaciju na temelju izvora i izvršnih dokaza.
- Osmisliti eksperimente za usmjeravanje, upravljanje upitima i generiranje uz pregled.
- Pokretanje aplikacije za učenje
- Započnite s

## uzorkom za Python

. Upotrebljava službeni [SDK i samo sintetičke podatke. Nisu potrebni račun, API ključ, preuzimanje modela,](samples/python/README.md)zapis o pacijentu, baza podataka ni plaćeni resurs.
`mcp==2.3.0` Poslužitelj
izlaže tri alata samo za čitanje, resurs

i upit. Klijent [pokreće taj poslužitelj putem](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) standardnog ulaza i izlaza
(stdio), otkriva njegove mogućnosti i poziva svaku [značajku. Slijedite README uzorka kako biste ga jednom pokrenuli, a zatim ostavite otvoren JSON izlaz](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) dok čitate scenarije u nastavku. Ako istekne vrijeme za otkrivanje, pogledajte odjeljak za otklanjanje poteškoća u
uzorku i poslužite se navedenim očekivanim vrijednostima kako biste pratili (koncepte dok istražujete pogrešku.)Jedan jezik s primjerom koji se može pokrenuti omogućuje usporedbu lekcija iz pojedinih domena. Za druge jezike
proučite funkcionalne implementacije u verzioniranom
uzorku za jezik C
i
uzorku za jezik Java.

To su zasebni artefakti iz Modula 04, a ne implementacije scenarija iz Modula 07 na jezicima C
i Java.
[Što se promijenilo u protokolu# Zapis promjena od](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
2026-07-28 [opisuje promjene važne za ove primjere. SDK obrađuje poruke protokola kako bi se aplikacijski kod mogao usredotočiti na alate i podatke.](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Suvremeni zahtjevi samostalni su; ne zahtijevaju#/rukovanje ili sesiju na razini protokola.
oglašava podržane verzije i mogućnosti.

### Svaki zahtjev sadrži verziju protokola i mogućnosti klijenta u

Rezultati sadrže [za određivanje njihove vrste. Za rezultate koji se mogu predmemorirati,](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
navodi vrijeme valjanosti u milisekundama, a
označava

- je li odgovor namijenjen javnosti ili je privatan.
  `initialize`/`notifications/initialized` Nedostajući resursi koriste JSON-RPC
- `server/discover` ; nepodržane revizije koriste
- Zahtjevi putem Streamable HTTP-a zahtijevaju `_meta`.
  i, gdje je primjenjivo, `resultType` Ovaj uzorak koristi stdio i
  `ttlMs` ne provjerava HTTP zaglavlja ni udaljenu autorizaciju `cacheScope` Nove aplikacije ne bi trebale uvoditi zastarjele značajke Roots, Sampling ni Logging.
  Pozive pružateljima modela zadržite u aplikaciji, a dijagnostičke poruke za stdio šaljite na stderr.
- SDK obrađuje omotnice. Sam Python `-32602`nije `-32022`.
- dokaz otkrivanja: taj način rada unaprijed postavlja lokalni rezultat otkrivanja. Uzorak `Mcp-Method` izričito šalje zahtjev za otkrivanje potprocesu i prihvaća provjereni odgovor. `Mcp-Name`.
  SDK možda podržava i starije klijente; ovo nije primjer odbacivanja naslijeđenih verzija. **Tri ilustrativna scenarija**.
- Ovo su
  izmišljeni scenariji za učenje

a ne izvješća o imenovanim ili anonimnim `Client(mode="2026-07-28")` klijentima. Nema dokaza o izmjerenom smanjenju troškova, kliničkom poboljšanju,
poboljšanju brzine implementacije ni certificiranju usklađenosti.
Scenarij 1: Korisnička podrška u poduzeću
Problem

## Različiti timovi za podršku žele dosljedne odgovore dok eksperimentiraju

s različitim pružateljima modela. Zajedničko znanje ne bi smjelo ovisiti o podacima za treniranje modela niti modelu dati dopuštenje za ažuriranje korisničkih računa. **Dizajn aplikacije**, Smjestite odobrene članke podrške iza alata samo za čitanje,
omogućite vidljivost njihovih revizija i izložite višekratno upotrebljiv upit za pregled. Host
odabire model i prikazuje predloženi odgovor recenzentu. Zaseban

### alat za pisanje u sustav za podršku, ako se naknadno doda, treba imati vlastita pravila autorizacije i potvrde;

**upit kojim se traži odobrenje nije mehanizam za provedbu pravila.:** Isprobajte
U izlazu klijenta pronađite
. Klijent poziva

**s:** Rezultat sadrži članak
, njegovu reviziju, fiksne smjernice i
.
Tema upozorava da se ne traže lozinke ni pristupni tokeni.
Nepoznate teme uzrokuju izričite pogreške alata.

**Upit:** obuhvaća odabrani članak i reviziju. `support`Dohvaćanje upita ne pokreće model niti šalje odgovor korisniku. Resurs
`lookup_support_article` opisuje fiksni skup podataka i granice podataka. `topic="billing"`.
Pouka `KB-DEMO-001`MCP standardizira sučelje za odobreni kontekst. Usmjeravanje modela,
`requires_human_review=true`pohrana vjerodajnica, izolacija predmemorije, provedba pregleda i dopuštenja sustava za podršku `account_access` ostaju odgovornost aplikacije. Napomene o alatima služe kao smjernice,
a ne kao kontrole pristupa.

Vježba dizajna `review_support_response` Predložite ključ predmemorije koji sadrži korisnički prostor, reviziju članka,
kontekst autorizacije i konfiguraciju modela. Objasnite kako opoziv pristupa
`training://scenarios` poništava predmemorirane odgovore. Nemojte predmemorirati tekst korisnika samo zato što dva

**zahtjeva izgledaju slično.:** Izmjerite prije no što ustvrdite da postoji poboljšanje
Za svakog pružatelja upotrijebite ista sintetička pitanja i
istu rubriku za pregled. Zasebno zabilježite točnost odgovora, pripisivanje izvora,
latenciju, broj tokena i stvarne ulazne podatke o cijeni. Uzorak ne poziva modele,

**pa ne pruža dokaze o cijeni modela ni kvaliteti odgovora.:** Scenarij 2: Zdravstvene referentne informacije i ljudski pregled
Problem
Klinički tim želi uvježbavati pregled sažetaka generiranih umjetnom inteligencijom
bez izlaganja podataka o pacijentima i bez miješanja dohvaćanja referentnih informacija s dijagnozom.

**Dizajn aplikacije:** Započnite s fiksnim izmišljenim slučajem i izričito navedenim podrijetlom podataka.
Stvarna bi implementacija zahtijevala provjeru identiteta, autorizaciju na razini zapisa,
pristup u najmanjem potrebnom opsegu, pravila zadržavanja i primjereno zaštićene revizijske
događaje. Zdravstvena organizacija mora neovisno procijeniti primjenjive pravne,

### kliničke i ugovorne zahtjeve; postavka SDK-a ne može certificirati

**usklađenost s HIPAA-om.:** Isprobajte
U izlazu klijenta pronađite

**. Klijent poziva:** s
i vraća
izmišljeni tijek rada i tri koraka pregleda: potvrdite fiksni skup podataka, usporedite s
odobrenim izvorom i zatražite kvalificirani klinički pregled radi tumačenja.
Ne prihvaća simptome, anamnezu, identifikator pacijenta ni proizvoljan upit.
Drugi ID-jevi slučaja i nedostajući obavezni argumenti uzrokuju pogrešku.

**Pouka:** Definirajte granice podataka prije dodavanja povezivanja s elektroničkim zdravstvenim kartonom `healthcare` (EHR)
`get_training_case` . Ovaj primjer dohvaća referentne informacije za obuku; ne `case_id="DEMO-001"` postavlja dijagnozu, ne preporučuje liječenje, ne integrira se s EHR-om i ne dokazuje
kliničku učinkovitost.
Vježba dizajna
Nacrtajte granice autorizacije između hosta, MCP
poslužitelja i pohrane EHR-a. Odlučite gdje provjeriti dopuštenja

**stručnjaka koji šalje zahtjev pri:** svakom zahtjevu
(. Opišite korisne revizijske događaje bez pohrane) teksta pacijenta u dijagnostičkim zapisnicima.
Izmjerite prije no što ustvrdite da postoji poboljšanje
Uz sintetičke fiksne skupove podataka koje su odobrili kliničari,

**procijenite vjernost izvoru i izostavljene informacije. Primjer ne:** dokazuje kliničku sigurnost, učinkovitost u stvarnim uvjetima ni pravnu usklađenost: nije provedeno
kliničko ispitivanje, stvarna implementacija ni procjena usklađenosti.
Scenarij 3: Aritmetika financijskog rizika **Problem**. Više odjela treba ponovljiv izračun s izričitim
ulazima i sljedivom formulom, umjesto brojeva generiranih modelom bez pregleda.

**Dizajn aplikacije:** Zadržite determinističke izračune u aplikacijskom kodu.
Izložite ograničene ulaze i strukturirane izlaze putem MCP-a. Verziju formule
održavajte neovisno o protokolu i sačuvajte dovoljno podataka o podrijetlu za pregled.
Isprobajte

### U izlazu klijenta pronađite

**. Klijent poziva:** sa sljedećim argumentima u obliku nizova:
Formula za demonstraciju množi izloženost s vjerojatnošću neispunjenja obveze,

**a zatim s jedan minus stopa povrata. Očekivani gubitak iznosi:** USD.
Izlaz obuhvaća ulazne nizove,
, kao i ograničenje koje navodi da ovo nije kalibrirani model rizika

**ni financijski savjet.:** Iznosi su decimalni nizovi od nule do `finance` , s najviše dvije
`estimate_demo_expected_loss` decimalne znamenke. Vjerojatnosti i stope povrata kreću se od nule do jedan, s

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

najviše četiri decimalne znamenke. Znanstveni zapis, konačne vrijednosti i
vrijednosti izvan dopuštenog raspona odbacuju se. `"12.00"` aritmetika izbjegava odstupanja binarnog pomičnog zareza; konačni iznos zaokružuje se na najbliži cent, uz zaokruživanje polovice naviše.
Pouka `formula_version="demo-el-v1"`,
`synthetic=true`Ponovljiva formula ne dokazuje kalibraciju modela,
pravednost, regulatorno odobrenje ni prikladnost za kreditiranje ili ulaganje.

Za to su potrebni neovisni dokazi i upravljanje. `999999999.99`Vježba dizajna
Dodajte drugu verziju formule uz sintetičke fiksne skupove podataka.
Zahtijevajte izričit odabir verzije i regresijske slučajeve na granicama zaokruživanja.
Objasnite kako bi revizor razlikovao promijenjenu formulu od promijenjenih ulaza. `Decimal` Izmjerite prije no što ustvrdite da postoji poboljšanje
Provjerite poznate izlaze, rubne slučajeve

**i ponašanje pri odbacivanju. Testovi provjeravaju aritmetiku i ponašanje prijenosa,:** a ne točnost predviđanja rizika, otkrivanje prijevara ni usklađenost s propisima.
Učenje iz dokumentiranih vanjskih projekata
Pročitajte

**vodič za Microsoftove poslužitelje MCP-a:** radi izvora,
granica postavljanja i statusa kompatibilnosti za svaki poslužitelj. Javno spremište
ili dostupna web-stranica ne dokazuju

**kompatibilnost na razini protokola.:** Automatizacija preglednika uz Playwright MCP
U
izvoru Playwright MCP-a

## opisuju se alati preglednika koji koriste strukturirane snimke pristupačnosti.

Snimka pristupačnosti prikazuje pristupačne elemente stranice i [njihove odnose kao strukturirane podatke.](microsoft-mcp-servers.md) Upotrijebite implementaciju izdavača umjesto da je rekonstruirate pomoću
izmišljenog
API-ja. `2026-07-28` Za pokus u svrhu učenja upotrijebite izolirani profil preglednika i privremenu

### lokalnu stranicu. Najprije zatražite navigaciju i pregled, a zatim usporedite sve generirane

testove s izričitim tvrdnjama. Sadržaj stranice tretirajte kao nepouzdan ulaz. [Pristup pregledniku može izložiti vjerodajnice i izvršavati upise; MCP sam po sebi ne](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
izolira preglednik u sandbox ni omogućuje reviziju svake interakcije.
Prije oslanjanja na Playwright MCP provjerite podržane revizije protokola i
ponašanje preglednika za verziju koju upotrebljavate; učinke na produktivnost
mjerite zasebno.
Azure MCP i hosting različita su pitanja `createServer` U

README-u za Azure MCP
opisuju se alati za servise Azure i zasebne mogućnosti udaljenog hostinga.
Azure MCP Server nije isto što i upravljani hosting proizvoljnih aplikacija MCP-a.
Odlučite li se za implementaciju, upotrijebite dokumentirane predloške;
u ovoj lekciji nema pokrenutog

prilagođenog resursa.
Za eksperiment prije povezivanja računa utvrdite jednu operaciju samo za čitanje i ulogu s najmanjim potrebnim ovlastima.
Nemojte omogućivati operacije pisanja samo da biste istražili katalog.

### Provjerite pristup servisu Azure, implementaciju, konfiguraciju identiteta, granice

dopuštenja u oblaku i revizije protokola za vlastito okruženje. [NLWeb i Foundry](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
U
README-u za NLWeb
opisuju se sučelja web-stranica s razgovornim mogućnostima koja upotrebljavaju strukturirani web-sadržaj i
mogućnost usmjerenu prema `mcp.microsoft.com/v1` MCP-u. Opisuju se implementacije za dokaz koncepta,

a ne opće jamstvo za svaku implementaciju.
U
starom eksperimentalnom spremištu Foundry

korisnike se sada upućuje na pretpregled udaljenog poslužitelja MCP-a za Foundry. Nemojte slijediti
stare eksperimentalne upute za pokretanje kao da se radi o trenutačnoj usluzi.

### Provjerite podršku za protokol i spremnost za produkciju za određenu implementaciju;

nemojte pretpostaviti da je bilo koji od tih projekata izmjerio rezultate za korisnike. [Praktični projekti](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
Ovo su zadaci za proširenje, a ne dodatni dovršeni ili testirani uzorci.
Započnite lokalno sa sintetičkim fiksnim skupovima podataka i simuliranim pružateljima. `ask` Projekt 1: Izrada usmjeravanja za više pružatelja modela
Projekt 1: Izrada usmjeravanja za više pružatelja modela

Projekt 1: Izrada usmjeravanja za više pružatelja modela [Projekt 1: Izrada usmjeravanja za više pružatelja modela](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
Projekt 1: Izrada usmjeravanja za više pružatelja modela
Projekt 1: Izrada usmjeravanja za više pružatelja modela

Projekt 1: Izrada usmjeravanja za više pružatelja modela
Projekt 1: Izrada usmjeravanja za više pružatelja modela

## Projekt 1: Izrada usmjeravanja za više pružatelja modela

Projekt 1: Izrada usmjeravanja za više pružatelja modela
Projekt 1: Izrada usmjeravanja za više pružatelja modela

### Projekt 1: Izrada usmjeravanja za više pružatelja modela

**Cilj:** Zadržati jedno MCP sučelje uz usporedbu triju adaptera za modele.

Implementirati pravila usmjeravanja na strani glavnog računala s izričitim ID-ovima pružatelja usluga i modela.
Započeti s tri determinističke lokalne zamjenske implementacije, a zatim testirati nedostupne pružatelje usluga,
istek vremena i različite formate odgovora. Vjerodajnice pružatelja usluga držati izvan
upita i sustava za upravljanje izvornim kodom. Predmemoriju prilagođenu korisničkim prostorima dodati tek nakon definiranja pravila
za njezino poništavanje. Bilježiti odluke o usmjeravanju, latenciju i pogreške bez
zapisivanja osjetljivih tijela zahtjeva.

**Dokazi o prihvaćanju:** Pokrenuti isti skup testnih podataka kroz svaki adapter; prikazati
koji je pružatelj usluga obradio svaki zahtjev, testirati prosljeđivanje isteka vremena i pokazati
da se unos u predmemoriji ne može upotrijebiti izvan granica korisničkog prostora ili ovlaštenja. Nadzorna ploča
korisna je samo ako odražava ta mjerenja, a ne izmišljene uštede.

### Projekt 2: Upravljanje odobrenim verzijama upita

**Cilj:** Verzionirati upite, pregledavati ih i dohvaćati putem dosljednog API-ja.

Proširiti scenarij podrške spremištem upita s upravljanjem verzijama. Razdvojiti skice i
odobrene verzije, provoditi odobravanje u kodu aplikacije te zasebno ovlašćivati čitanje
i izmjene. U zapise evaluacije uključiti verziju upita.
U suvremenom MCP-u nemojte ovisiti o prethodnim zahtjevima veze da biste odredili katalog alata;
pristup zaštićenim podacima provodite u trenutku izvršavanja.

**Dokazi o prihvaćanju:** Pokazati da neovlaštena izmjena ne uspijeva, da se neodobrena
verzija ne može poslužiti kao odobrena te da se evaluacija može ponoviti
uz navedenu verziju. Koristiti samo lokalno testno spremište.

### Projekt 3: Generiranje sadržaja uz pregled

**Cilj:** Izraditi tijek rada za generiranje s pregledom, povratnim informacijama i podrijetlom sadržaja.

Upotrijebiti alat za podršku i upit za pripremu konteksta za lokalnu zamjensku implementaciju modela.
Dohvaćeni sadržaj držati odvojeno od pouzdanih uputa. Uz svaki nacrt pohraniti izvornu
reviziju, konfiguraciju modela i odluku recenzenta.
Objavu učiniti zasebnom, izričito ovlaštenom radnjom; u ovoj vježbi nemojte dodavati stvarno
slanje e-pošte ni upisivanje u sustave za podršku ili društvene mreže.

**Dokazi o prihvaćanju:** Prikazati generiranje nacrta, odbijene i odobrene
tijekove pregleda te ulaz koji sadrži obmanjujuće ugrađene upute.
Mjeriti činjeničnu podudarnost s fiksnim člancima, a ne samo tečnost izlaza.

## Budući smjerovi i istraživanja

Promatrajte ovo kao pitanja za istraživanje, a ne kao implementirana jamstva protokola:

- Kako bi autorizacija i ažurnost predmemorije trebale međudjelovati u različitim organizacijama?
- Koji multimodalni tijekovi rada imaju koristi od MCP resursa, a ne od ulaza alata?
- Kako glavno računalo može usporediti promjene sheme, dozvola i verzija prije omogućavanja
  nadograđenog poslužitelja?
- Koje bi dokaze registar trebao zahtijevati povrh opisa izdavača?
- Kako bi implementacija na rubu mreže trebala uravnotežiti ograničene resurse i latenciju odgovora?

Usporedite prijedloge s
[aktualnom specifikacijom](https://modelcontextprotocol.io/specification/2026-07-28/)
i [proširenjima](https://modelcontextprotocol.io/extensions/overview).
Nemojte opisivati predloženo proširenje za usklađenost ili postupak certificiranja kao
značajku koja već postoji.

## Provjerite razumijevanje

1. Koje polje u izlazu klijenta pokazuje da je zdravstveni slučaj
   sintetički? Zašto taj rezultat ne dokazuje kliničku učinkovitost?
2. Provjerite da `finance.expected_loss_usd` iznosi `"12.00"`. Izračunajte
   1,000 × 0.02 × (1 − 0.40) i usporedite s rezultatom.
3. Ako upit zatraži odobrenje čovjeka, što aplikacija još mora učiniti
   prije objave odgovora?

**Provjera:** Polje healthcare objekta `synthetic` je `true`; fiktivni
testni podatak nije kliničko ispitivanje. Izračun iznosi 12 USD. Aplikacija
mora sama provoditi pregled i autorizaciju: sam tekst upita ne
sprječava upisivanje.

## Dodatne vježbe

1. Zamijenite pravila aplikacije u jednom scenariju, a zadržite njegovo MCP sučelje.
   Odredite koji bi se testovi trebali promijeniti, a koji ostati nepromijenjeni.
2. Napišite tehničku specifikaciju za jedan praktični projekt, uključujući granice
   podataka, ponašanje pri pogreškama i izvršive kriterije prihvaćanja.
3. Odaberite vanjski poslužitelj iz pratećeg vodiča. Zabilježite njegovu točnu verziju izdanja,
   verziju glavnog računala, transport, odgovor na otkrivanje i rezultat jednog alata samo za čitanje.
   Zabilježite svaki korak koji ne možete izvršiti i objasnite zašto.
4. Predložite eksperiment u drugoj industriji. Razlikujte ilustrativne ciljeve od
   izmjerenih rezultata i navedite što bi opovrgnulo vašu hipotezu.

## Dodatni resursi

- [Službeni Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Životni ciklus od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorizacija od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoftov direktorij MCP projekata](https://github.com/microsoft/mcp)

## Sažetak i sljedeći koraci

U primjeru se MCP koristi za izlaganje sintetičkih referenci i determinističke
aritmetike. Aplikacija i dalje upravlja dozvolama, pregledom i svim pozivima
modela. Opisi vanjskih poslužitelja u izvorima ne jamče kompatibilnost
ni sigurnost.

Po želji istražite [Microsoftov vodič za poslužitelje](microsoft-mcp-servers.md), ili
nastavite vođeni put kroz [Modul 10: Izrada MCP tijekova rada](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->