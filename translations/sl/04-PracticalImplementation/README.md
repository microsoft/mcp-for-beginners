# Praktična izvedba

[![Izdelajte, preizkusite in uvedite aplikacije MCP](../../../translated_images/sl/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Če videoposnetek prikazuje starejšo sintakso SDK, uporabite spodnjo različico izvorne kode.

V tem poglavju bomo koncepte MCP pretvorili v delujoča orodja, vire, pozive in
odjemalce. Začnite z lokalnim primerom, preizkusite njegovo delovanje po protokolu, nato pa
razmislite o dodatnih zaščitnih ukrepih, potrebnih za oddaljeno uvedbo.

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Predviden čas za vajo:** 60–120 minut,
brez nastavitve, prenosov in zagotavljanja virov v oblaku.

## Preden začnete

Najprej opravite lekciji o [preizkušanju](../03-GettingStarted/08-testing/README.md) in
[uvajanju](../03-GettingStarted/09-deployment/README.md) .
Znati morate zagnati lokalni strežnik, z odjemalcem poklicati orodje in
pojasniti, zakaj oddaljeni dostop zahteva preverjanje pristnosti in pooblastitev. Izberite
jezik, ki ga znate brati; ni vam treba namestiti vseh izvajalnih okolij.

Komplet **SDK** (za razvoj programske opreme) je nabor knjižnic za izdelavo
programske opreme. **stdio** (standardni vhod/in izhod) odjemalcu omogočata izmenjavo sporočil
s procesom, ki ga zažene. Prehod **predpomnilnika** shrani rezultat za morebitno ponovno uporabo;
metapodatki predpomnilnika odjemalcu povedo, ali in kako dolgo ga lahko znova uporabi. Prehod
**omrežna vrata** je med odjemalcem in strežnikom ter lahko preverja ali usmerja omrežne
zahteve.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Izvajati funkcije MCP z uradnim SDK.
- Odpravljati napake in preizkušati dejanske interakcije med odjemalcem in strežnikom.
- Izdelati znova uporabna orodja, vire in pozive.
- Zasnovati potek dela, ki združuje več orodij.
- Pojasniti straničenje, obravnavo napak in omejitve oddaljene uvedbe.

## Vaja: izberite en primer

1. Izberite eno vrstico in upoštevajte navodila za nastavitev ter preizkus. Python je
   dober začetek, če želite videti strežnik in odjemalca skupaj.
2. Poiščite registrirano orodje in sledite njegovim vhodnim podatkom prek klica odjemalca
   do rezultata. Nato poiščite vir ali poziv, če ga izbrani primer ponuja.
3. V preizkusih izbranega primera preverite neveljaven vhod. Ugotovite, ali gre za
   napako pri preverjanju veljavnosti, napako orodja ali težavo s povezavo.
4. Nato se vrnite sem k spodnji vaji in preverjanju znanja.

Datoteke README v primerih uporabljajo ukaze PowerShell; zaženite jih iz navedenih
imenikov. Nastavitev in odvisnosti se razlikujejo glede na jezik.

| Primer | Ciljni SDK | Ciljno izvajalno okolje | Poudarek |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | Strežnik HTTP in lokalno usklajevanje Aspire |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integracija Spring in meje ponudnika |
| [JavaScript](samples/javascript/README.md) | Modularni strežnik/odjemalec `2.4.0` | Node.js `26.14.0` | Orodje za dokončevanje, predloga vira, dogodki |
| [TypeScript](samples/typescript/README.md) | Modularni strežnik/odjemalec `2.4.0` | Node.js `26.14.0` | Tipizirana ustreznica in deljeni preizkusi protokola |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Orodja, viri, pozivi, popoln odjemalec |
| [Straničenje](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Omejene strani kataloga in preverjeni kazalci |
| [Predpomnjenje](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` in `cacheScope` namigi, načini predpomnjenja, deljene shrambe |

To so cilji preverjanja, ne zagotovilo, da vsaka zunanja gostiteljska aplikacija ali
storitev podpira to različico. Različice izdaj SDK in protokola
so različne številke različic. Upoštevajte navodila za nastavitev in dokaze v posameznem primeru.

Orodji za dokončevanje v Node in Python uporabljata `demo-model` in simulirane odgovore.
Ne kličeta ponudnika in ne dokazujeta dejanske kakovosti modela, zakasnitve ali porabe
žetonov. Preizkusi po potrebi vstavijo meje ponudnika; klici storitev v oblaku v živo
se preverjajo ločeno.

Uradni viri:

- [Pregled SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Trenutna specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/)

## Izvedite osnovne gradnike strežnika

**Viri** prek URI-jev zagotavljajo kontekst. Izpišite vire ali predloge virov,
nato preberite določen URI. Primer v Pythonu ponuja `models://` in
`greeting://{name}` predlogo. Dostop do virov še vedno zahteva pooblastitev, kadar
podatki niso javni.

**Pozivi** zagotavljajo znova uporabna sporočila, ki jih aplikacija lahko predstavi
modelu. Poziv v Pythonu `review_code` vstavi posredovano kodo v zahtevo za pregled;
same kode ne zažene in pregleda ne opravi.

**Orodja** omogočajo klicljive operacije z vhodnimi shemami. Model lahko predlaga
klic, vendar gostitelj nadzira izvajanje, odobritev uporabnika in dostop. Preverite
argumente, pooblastite zahtevano operacijo in ob napaki vrnite vidno sporočilo.
Samo preverjanje sheme ne pomeni pooblastitve dejanja.

Preberite povezano izvorno kodo, namesto da kopirate starejše odseke za `.tool(...)`, inicializacijo,
ali povratne klice s strežnika odjemalcu. Primeri za Node uporabljajo modularno registracijo SDK
in sodobno vstopno točko `serveStdio` . Odjemalec Python pripne
različico in izrecno pošlje zahtevo za odkrivanje, s čimer se izogne sintetičnemu
predpomnilniku odkrivanja, ki ga uporablja njegov SDK.

## Preizkusite delovanje protokola

Sodobni protokol ne uporablja `initialize`,
`notifications/initialized`, niti `Mcp-Session-Id`. Vsaka zahteva vsebuje svojo
različico in metapodatke odjemalca. Strežniki izvajajo `server/discover`, vračajo
metapodatke strežnika in zavračajo nepodprte različice.

Preizkusi zaženejo prave odjemalce in strežnike. Nekateri izmenjujejo sporočila med
procesi prek stdio; drugi pošiljajo zahteve HTTP na naslov zanke povratnega vmesnika, ki
ostane na vašem računalniku. Nekateri preizkusi pregledajo tudi izvirna sporočila,
vključno z vrsto rezultata in metapodatki predpomnilnika, ne le oblikovanega prikaza v orodju Inspector.
prikaza.

Deljeni nabor preizkusov za Node namesti obe jezikovni različici, zgradi TypeScript
in se enkrat zažene iz JavaScripta. Nabor preizkusov za Python zažene tudi programe za straničenje
in predpomnjenje. Natančne ukaze najdete v datotekah README.

Pri strežnikih stdio naj bodo dnevniki zunaj standardnega izhoda. Pred ponovnim poskusom diagnosticirajte napako;
ponovni poskus pisanja brez aplikacijskega ključa operacije in uskladitve lahko
ponovi stranski učinek. Ključ operacije je identifikator, s katerim aplikacija
prepozna ponovne poskuse istega pisanja; strežnik ga mora za zagotovitev zaščite preveriti in zabeležiti.
Uskladitev pomeni preveriti, ali je pisanje že imelo učinek, preden se odločite, kaj storiti
naprej. Pri večjih
seznamih si oglejte vajo o [straničenju](pagination/README.md).

## Nastavitev CLI orodja Inspector

Inspector je izbirno orodje za pošiljanje zahtev strežniku MCP; preizkusi primerov ga
ne zahtevajo. Upoštevajte navodila za [izgradnjo izvorne kode](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
za izdelavo orodja Inspector `2.18.0`, nato v PowerShellu nastavite pot do CLI:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Vrnite se v imenik izbranega primera in zaženite dokumentirane ukaze CLI.
Vedno določite `--protocol-era modern`: sicer se priložnostni ukazi privzeto izvajajo v
podedovanem načinu. `--connect-timeout 15000` vzame milisekunde. Za več
`--tool-arg` argumentov uporabite eno variadično možnost `key=value` .

S tem zgradite CLI, ne pa interaktivne spletne aplikacije. Uporabljajte samo
neobčutljive vzorčne podatke in pred uporabo zasebnih podatkov preverite odvisnosti.

## Zaščitite oddaljeno uvedbo

Lokalni primeri stdio se zanašajo na zagon zaupanja vrednega procesa. Če tak primer postavite za
omrežni poslušalnik, s tem samodejno ne dodate preverjanja pristnosti ali pooblastitve.
Pri Streamable HTTP mora vsaka zahteva vsebovati ustrezni `Mcp-Method` in, kadar je
zahtevano, `Mcp-Name` glave. Prehod mora ohraniti telo in zahtevane
metapodatke, preveriti ali posredovati ustrezen izziv za preverjanje pristnosti ter
ne sme znova uvesti odstranjenega ID-ja seje ali podedovanega `/sse` poteka.

Azure API Management je primer prehoda. Uporablja lahko pravilnike in
omejuje hitrost zahtev, vendar mora strežnik še vedno preveriti, ali je bil žeton izdan
zanj in ali lahko klicatelj izvede zahtevano operacijo. Žetona, namenjenega drugemu viru, ne posredujte neposredno nadaljnji storitvi.
Odstranite poverilnice in občutljiva telesa zahtev iz dnevnikov.
Uporabite to vajo za uvedbo, ko lokalni primer uspešno prestane preizkuse:

Uporabite naslednjo vajo za uvedbo, ko lokalni primer uspešno prestane preizkuse:

1. Izberite primer HTTP in zabeležite dejanska vrata, končno točko ter izvajalno okolje.
2. Zapakirajte trenutno izvorno kodo, ne pa podedovane zunanje predloge, za katero domnevate, da je
   združljiva s protokolom. Skrivnosti hranite v shrambi skrivnosti platforme.
3. Preden omogočite javni dostop, nastavite HTTPS in pooblastitev. Preverite, ali je
   žeton namenjen temu strežniku in omogoča samo dovoljenja, ki jih
   klicatelj potrebuje.
4. Nastavite obravnavo glav zahtev prehoda/in omejite velikost zahtev,
   čas izvajanja ter hitrost zahtev.
5. Z odjemalcem pravega SDK preverite odkrivanje in dovoljeno operacijo prek
   prehoda. Preverite tudi, ali zahteve brez žetona, z napačnim občinstvom ali nezadostnimi
   dovoljenji ter nasprotujočimi si glavami z imeni/metod odpovejo.
6. Preizkusite čiščenje, menjavo poverilnic in spremljanje, ne da bi beležili
   žetone ali neobdelano zasebno vsebino.

Lokalni primeri ne nastavijo oddaljene uvedbe, ponudnika identitete
ali pravilnika prehoda. Pred izpostavitvijo storitve vsako od teh stvari preverite posebej.
Zagotavljanje virov lahko povzroči stroške; uporabite testno naročnino in počistite
vire.

Pred uvedbo si oglejte [specifikacijo za pooblastitev](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [lekcije o varnosti](../02-Security/README.md) .

## Vaja

Zasnovite potek dela za težavo na svojem področju:

1. Določite tri ali štiri uporabne operacije in potrebna dovoljenja.
2. Narišite interakcije med gostiteljem, ponudnikom modela, odjemalcem MCP in strežnikom.
3. Izvedite eno operacijo po dejanskem vzorcu SDK iz delujočega primera.
4. Dodajte poziv, ki opiše uporabo, ne da bi podelil dodatna pooblastila.
5. Preizkusite uspešno izvedbo, neveljaven vhod, zavrnitev in ponovljeno zahtevo.
6. Odločite, katero stanje potrebuje izrecni ročaj, potek veljavnosti ali ključ operacije.

## Preverite svoje znanje

1. Kakšna je razlika med orodjem, virom in pozivom?
2. Zakaj samo preverjanje sheme ne pooblasti klica orodja?
3. Kaj mora odjemalec storiti s kazalcem za straničenje?

**Preverjanje:** Orodje izvede operacijo, vir zagotavlja kontekst,
poziv pa zagotavlja znova uporabna sporočila. Pooblastitev ločeno določa, ali
lahko klicatelj izvede operacijo. Kazalec posredujte nespremenjen, dokler
strežnik ne vrne praznega naslednjega kazalca.

## Povzetek in naslednji koraki

Sledili ste lokalni operaciji MCP in razmislili, kaj se spremeni na omrežni
meji. Nadaljujte z vajama o [straničenju](pagination/README.md) in
[predpomnjenju](caching/README.md) za izbirno poglobitev, nato pa naučeno
uporabite v
[dobrih praksah](../08-BestPractices/README.md) in
[študijah primerov](../09-CaseStudy/README.md). Za dodatno izbirno smer si oglejte
[napredne teme](../05-AdvancedTopics/README.md).

**Prejšnja lekcija:** [Uvajanje strežnikov MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->