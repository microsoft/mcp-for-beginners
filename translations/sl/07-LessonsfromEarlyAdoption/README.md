# Lekcije iz zgodnje uporabe

[![Videoposnetek z uvodom v lekcije prvih uporabnikov MCP](../../../translated_images/sl/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Če videoposnetek prikazuje starejšo sintakso SDK, uporabite spodnji različicno označeni vir.

MCP standardizira dostop do orodij, virov in pozivov. Ne izbira
modela, ne zagotavlja skladnosti z industrijskimi predpisi in sama po sebi ne zagotavlja varnosti dejanj orodja.
Ta modul ločuje **ponazoritvene učne scenarije** od **dokumentiranih
zunanjih projektov**, nato pa scenarije pretvori v lokalno aplikacijo, ki jo lahko zaženete.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja, z napotki za začetnike. **Čas:** 20–40 minut
za osrednjo lekcijo in lokalno vajo, brez časa za namestitev in prenose. Neobvezni
projekti zahtevajo več časa.

## Pred začetkom

Nadaljujte z [Modulom 06: Skupnost in prispevki](../06-CommunityContributions/README.md).
Ponovite njegove koncepte in preverite, kako se gostitelj, odjemalec, strežnik, orodje, vir in
poziv povezujejo.
Če vam ti pojmi niso znani, ponovite [osnovne koncepte](../01-CoreConcepts/README.md).
Za lokalno vajo potrebujete Python in terminal; navodila za
[namestitev](samples/python/README.md) navajajo različice. Račun v oblaku
ali resnični podatki strank niso potrebni.

V tej lekciji je **testni nabor** fiksni testni podatki, **usmerjanje modela** pa pomeni
izbiro ponudnika modela, ki obdela zahtevo, in **avtorizacija** pomeni
preverjanje, ali lahko določena identiteta izvede dejanje.
Komplet za razvoj programske opreme **SDK** je komplet za razvoj programske opreme, **shema** pa opisuje obliko
podatkov, **prenos** pa prenaša sporočila med odjemalcem in strežnikom.
**JSON-RPC** je oblika sporočil, ki jo MCP uporablja za zahteve, odgovore in
obvestila; **metapodatki** so dodatne informacije, priložene sporočilu.
Predpomnilnik **predpomnilnik** začasno shrani rezultate za ponovno uporabo; **najemnik** pa je
organizacija ali druga ločena stranka.

Sledite tej poti: zaženite lokalnega odjemalca, preberite tri scenarije, preverite svoje
razumevanje in se nato odločite, ali želite raziskati
[Microsoftov vodnik po strežnikih](microsoft-mcp-servers.md). Vodnik je neobvezna
pot do nadaljevanja z [Modulom 10: Ustvarjanje potekov dela MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Učni cilji

Ob koncu tega modula boste znali:

- Analizirati zahteve za integracijo podpore strankam, zdravstva in financ.
- Zgraditi in preizkusiti aplikacijo MCP z orodji, viri in pozivi.
- Ločiti zmogljivosti protokola od pravil gostitelja, ponudnika in avtorizacije.
- Oceniti zunanjo implementacijo na podlagi virov in izvedljivih dokazov.
- Načrtovati preizkuse za usmerjanje, upravljanje pozivov in pregledano generiranje.

## Zaženite učno aplikacijo

Začnite z vzorcem za [Python](samples/python/README.md). Uporablja uradni
`mcp==2.3.0` SDK in samo sintetične podatke. Ne potrebujete računa, ključa API, prenosa modela,
zdravstvenega kartona, podatkovne zbirke ali plačljivega vira.

Ta [strežnik](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) omogoča dostop do treh orodij samo za branje, vira
in poziva. Ta [odjemalec](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) zažene strežnik prek
standardnega vhoda in izhoda (stdio), odkrije njegove zmogljivosti in pokliče vsako
funkcijo. Enkrat zaženite vzorec po navodilih v README, nato pa naj bo izpis JSON
odprt med branjem spodnjih scenarijev. Če časovna omejitev za odkrivanje poteče, preberite razdelek za odpravljanje težav v
vzoru in uporabite navedene pričakovane vrednosti za sledenje
konceptom, medtem ko raziskujete napako.

En jezik, ki ga je mogoče zagnati, omogoča primerjavo vsebinskih lekcij. Za druge jezike
preučite delujoče implementacije v različicah
[C# vzorca](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
in [vzorca za Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
To sta ločena artefakta iz Modula 04, ne implementaciji v jezikih C in Java#/za
scenarije iz tega Modula 07.

### Kaj se je spremenilo v protokolu

Dnevnik sprememb z dne [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
opisuje spremembe, pomembne za te primere. SDK obravnava sporočila protokola,
zato se lahko koda aplikacije osredotoči na orodja in podatke.

- Sodobne zahteve so samozadostne; ne potrebujejo
  `initialize`/`notifications/initialized` rokovanja ali seje na ravni protokola.
- `server/discover` oglašuje podprte različice in zmogljivosti.
- Vsaka zahteva vsebuje različico protokola in zmogljivosti odjemalca v `_meta`.
  Rezultati vsebujejo `resultType` za določitev njihove vrste. Pri rezultatih, ki jih je mogoče predpomniti,
  `ttlMs` navaja čas veljavnosti v milisekundah, `cacheScope` pa označuje,
  ali je odgovor namenjen javni ali zasebni uporabi.
- Za manjkajoče vire se uporablja JSON-RPC `-32602`; nepodprte različice povzročijo `-32022`.
- Zahteve Streamable HTTP zahtevajo `Mcp-Method` in, kjer je primerno, `Mcp-Name`.
  Ta vzorec uporablja stdio in **ne preizkuša glav HTTP ali oddaljene avtorizacije**.
- Nove aplikacije ne bi smele uporabljati zastarelih funkcij Roots, Sampling ali Logging.
  Klice ponudnika modela ohranite v aplikaciji, diagnostiko stdio pa na stderr.

SDK obravnava ovojnice. Pythonov način `Client(mode="2026-07-28")` sam po sebi ni
dokaz odkrivanja: ta način vnaprej nastavi lokalni rezultat odkrivanja. Vzorec
izrecno pošlje zahtevo za odkrivanje podrejenemu procesu in uporabi preverjeni odgovor.
SDK lahko podpira tudi starejše odjemalce; to ni primer zavračanja podedovanih različic.

## Trije ponazoritveni scenariji

To so **izmišljeni učni scenariji**, in ne poročila o imenovanih ali anonimnih
strankah. Za njimi ni dokazov o izmerjenem znižanju stroškov, izboljšanju kliničnih rezultatov,
hitrejšem uvajanju ali potrdilu o skladnosti.

### Scenarij 1: Podpora strankam v podjetju

**Težava:** Različne ekipe za podporo želijo dosledne odgovore, hkrati pa preizkušajo
različne ponudnike modelov. Skupno znanje ne bi smelo biti odvisno od podatkov za učenje modela niti mu dajati dovoljenja za spreminjanje računov strank.
Podatki za učenje modela ali dovoljenja za posodabljanje računov strank ne bi smeli biti pogoj za uporabo skupnega znanja.

**Zasnova aplikacije:** Odobrene članke podpore omogočite prek orodja samo za branje,
omogočite preglednost njihovih revizij in ponudite poziv za ponovni pregled. Gostitelj
izbere model in predlagani odgovor prikaže pregledovalcu. Ločeno orodje za
pisanje v sistem zahtevkov bi moralo imeti lastna pravila avtorizacije in potrditve;
poziv, ki prosi za odobritev, ni mehanizem za uveljavljanje pravil.

**Preizkusite:** V izpisu odjemalca poiščite `support`. Odjemalec pokliče
`lookup_support_article` z `topic="billing"`.
Rezultat vsebuje članek `KB-DEMO-001`, njegovo revizijo, fiksne smernice in
`requires_human_review=true`. `account_access` Tema opozarja, naj ne zahtevate
gesel ali žetonov za dostop. Neznane teme povzročijo izrecne napake orodja.

Poziv `review_support_response` vključuje izbrani članek in revizijo.
Pridobitev poziva ne zažene modela in ne pošlje odgovora stranki. Vir
`training://scenarios` opisuje fiksni nabor podatkov in mejo podatkov.

**Lekcija:** MCP standardizira vmesnik za odobreni kontekst. Usmerjanje modela,
shranjevanje poverilnic, ločevanje predpomnilnika, uveljavljanje pregledov in dovoljenja
za sistem zahtevkov ostajajo odgovornost aplikacije. Pripisi orodij so namigi,
ne pa nadzor dostopa.

**Vaja za načrtovanje:** Predlagajte ključ predpomnilnika, ki vsebuje najemnika, revizijo članka,
kontekst avtorizacije in konfiguracijo modela. Pojasnite, kako preklic dostopa
razveljavi predpomnjene odgovore. Besedila strank ne predpomnite zgolj zato, ker sta si dve
zahtevi podobni.

**Pred trditvami o izboljšavah najprej merite:** Za vsakega ponudnika uporabite enaka sintetična vprašanja in
merila za pregled. Ločeno beležite pravilnost odgovorov, navedbo virov,
zakasnitev, število žetonov in dejanske podatke o cenah. Vzorec ne kliče modelov,
zato ne zagotavlja dokazov o stroških modela ali kakovosti odgovorov.

### Scenarij 2: Zdravstvene reference in človeški pregled

**Težava:** Klinična ekipa želi vaditi pregled povzetkov, ustvarjenih z UI,
ne da bi razkrila podatke pacientov ali zamenjala pridobivanje referenc z diagnozo.

**Zasnova aplikacije:** Začnite s fiksnim izmišljenim primerom in izrecno navedbo izvora.
Resnična uvedba bi zahtevala preverjanje identitete, avtorizacijo na ravni zapisov,
dostop do najmanjšega potrebnega obsega, pravila hrambe in ustrezno zaščitene
revizijske dogodke. Zdravstvena organizacija mora neodvisno oceniti veljavne pravne,
klinične in pogodbene zahteve; nastavitev SDK ne more potrditi skladnosti s HIPAA.
skladnosti s HIPAA.

**Preizkusite:** Poiščite `healthcare` v izpisu odjemalca. Odjemalec pokliče
`get_training_case` z `case_id="DEMO-001"` in vrne
izmišljen potek dela in tri korake pregleda: potrdite testni nabor, primerjajte z
odobrenim virom in za razlago poiščite usposobljen klinični pregled.
Ne sprejema simptomov, anamneze, identifikatorja pacienta ali poljubne poizvedbe.
Drugi ID-ji primerov in manjkajoči obvezni argumenti povzročijo napako.

**Lekcija:** Pred dodajanjem povezovalnika za elektronski zdravstveni karton določite mejo podatkov
(EHR) . Ta primer pridobiva učno referenco; ne postavlja
diagnoze, ne priporoča zdravljenja, se ne povezuje z EHR in ne dokazuje klinične
učinkovitosti.

**Vaja za načrtovanje:** Narišite mejo avtorizacije med gostiteljem, strežnikom MCP
in zbirko EHR. Določite, kje se preverja dostop zdravstvenega delavca, ki zahtevo
pošilja, pri **vsaki zahtevi**. Opišite uporabne revizijske dogodke, ne da bi v diagnostične dnevnike zapisali
besedilo pacientov.

**Pred trditvami o izboljšavah najprej merite:** S sintetičnimi testnimi nabori, ki jih odobrijo klinični strokovnjaki,
ocenite zvestobo virom in izpuščene informacije. Primer ne dokazuje klinične
varnosti, učinkovitosti v resničnem svetu ali pravne skladnosti: ni bila izvedena
nobena klinična študija, resnična uvedba ali ocena skladnosti.

### Scenarij 3: Izračun finančnega tveganja

**Težava:** Več oddelkov potrebuje ponovljiv izračun z izrecnimi
vhodi in sledljivo formulo, ne pa številk, ki jih ustvari model in niso pregledane.

**Zasnova aplikacije:** Deterministične izračune ohranite v kodi aplikacije.
Prek MCP ponudite omejene vhode in strukturirane izhode. Različico formule
upravljajte neodvisno od protokola in ohranite dovolj podatkov o izvoru za pregled.

**Preizkusite:** Poiščite `finance` v izpisu odjemalca. Odjemalec pokliče
`estimate_demo_expected_loss` s temi nizi kot argumenti:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Predstavitvena formula je izpostavljenost, pomnožena z verjetnostjo neplačila,
pomnoženo z ena minus stopnja izterjave. Pričakovana izguba je `"12.00"` USD.
Izhod vključuje vhodne nize, `formula_version="demo-el-v1"`,
`synthetic=true`, in omejitev, da to ni kalibriran model tveganja
ali finančni nasvet.

Zneski so decimalni nizi od nič do `999999999.99`, z največ dvema
decimalnima mestoma. Verjetnosti in stopnje izterjave so od nič do ena, z
največ štirimi decimalnimi mesti. Znanstveni zapis, nekončne vrednosti in
vrednosti zunaj dovoljenega obsega so zavrnjeni. `Decimal` Aritmetika
preprečuje odstopanje zaradi binarne aritmetike s plavajočo vejico; končni znesek je zaokrožen navzgor na cente.

**Lekcija:** Ponovljiva formula ne dokazuje kalibracije modela,
pravičnosti, regulativne odobritve ali primernosti za posojanje oziroma naložbe.
Za to so potrebni neodvisni dokazi in upravljanje.

**Vaja za načrtovanje:** Dodajte drugo različico formule s sintetičnimi testnimi nabori.
Zahtevajte izrecno izbiro različice in regresijske primere na mejah zaokroževanja.
Pojasnite, kako bi revizor razlikoval med spremenjeno formulo in spremenjenimi vhodi.

**Pred trditvami o izboljšavah najprej merite:** Preverite znane izhode, robne primere
in vedenje pri zavrnitvi. Testi preverjajo aritmetiko in vedenje prenosa,
ne pa točnosti napovedi tveganja, odkrivanja goljufij ali skladnosti s predpisi.

## Učite se iz dokumentiranih zunanjih projektov

Preberite [Microsoftov vodnik po strežnikih MCP](microsoft-mcp-servers.md) za vire,
omejitve namestitve in stanje združljivosti za vsak strežnik. Javno skladišče
ali dostopna spletna stran ne dokazujeta `2026-07-28` združljivosti na ravni protokola.

### Avtomatizacija brskalnika s Playwright MCP

Vir [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje orodja za brskalnik, ki uporabljajo strukturirane posnetke dostopnosti.
Posnetek dostopnosti predstavlja dostopne elemente strani in
njihova razmerja kot strukturirane podatke.
Uporabite implementacijo izdajatelja, namesto da jo poustvarjate z
izmišljenim `createServer` API-jem.

Za učni preizkus uporabite osamljen profil brskalnika in začasno lokalno
stran. Najprej zahtevajte navigacijo in pregled, nato pa vsak ustvarjeni
preizkus primerjajte z izrecnimi trditvami. Vsebino strani obravnavajte kot nezaupanja vreden vhod.
Dostop do brskalnika lahko razkrije poverilnice in izvede zapisovanje; MCP sam po sebi ne
izolira brskalnika ali zagotavlja, da je vsako dejanje mogoče revidirati.

Preden se zanesete na Playwright MCP, preverite podprte revizije protokola in
vedenje brskalnika za uporabljeno različico; učinke na produktivnost
merite ločeno.

### Azure MCP in gostovanje sta različni vprašanji

Datoteka [README za Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje orodja za storitve Azure in ločene možnosti oddaljenega gostovanja.
Azure MCP Server ni isto kot upravljano gostovanje poljubnih aplikacij MCP.
Če se odločite za uvedbo, uporabite dokumentirane predloge za namestitev;
v tej lekciji ni mogoče zagnati `mcp.microsoft.com/v1` vira po meri.

Za preizkus pred povezavo računa določite eno operacijo samo za branje in vlogo z najmanjšimi potrebnimi dovoljenji.
Ne omogočite operacij pisanja
zgolj zato, da bi raziskali katalog.

V svojem okolju preverite dostop do storitev Azure, uvajanje, konfiguracijo identitete, omejitve dovoljenj
v oblaku in revizije protokola.

### NLWeb in Foundry

Datoteka [README za NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
opisuje pogovorne spletne vmesnike, ki uporabljajo strukturirano spletno vsebino in
zmogljivost `ask` z vmesnikom MCP. Predstavlja implementacije za dokaz koncepta,
ne pa splošnega jamstva za vsako uvedbo.

Staro [eksperimentalno skladišče Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
zdaj uporabnike usmerja k predogledni različici oddaljenega strežnika Foundry MCP. Ne uporabljajte
starih navodil za zagon eksperimenta, kot da bi šlo za trenutno storitev.

Za posamezno uvedbo preverite podporo protokola in pripravljenost za produkcijo;
ne predpostavljajte, da je kateri koli projekt izmeril rezultate pri strankah.

## Praktični projekti

To so naloge za razširitev, ne dodatni dokončani ali preizkušeni vzorci.
Začnite lokalno s sintetičnimi testnimi nabori in ponarejenimi ponudniki.

### Projekt 1: Ustvarite usmerjanje med več ponudniki

**Cilj:** Ohranite en vmesnik MCP in primerjajte tri adapterje modelov.

Izvedite usmerjevalno politiko na strani gostitelja z izrecnimi ID-ji ponudnikov in modelov.
Začnite s tremi determinističnimi lokalnimi nadomestnimi implementacijami, nato preizkusite nedosegljive ponudnike,
časovne omejitve in različne oblike odgovorov. Poverilnice ponudnikov hranite zunaj
pozivov in nadzora različic. Pred dodajanjem predpomnilnika, ki upošteva najemnike, določite njegova
pravila za razveljavitev. Poročajte o odločitvah glede usmerjanja, zakasnitvi in napakah, ne da bi
beležili občutljiva telesa zahtev.

**Dokazila o sprejemu:** Isti nabor preizkusnih primerov zaženite prek vsakega adapterja; pokažite,
kateri ponudnik je obravnaval posamezno zahtevo, preizkusite posredovanje časovne omejitve in dokažite,
da vnos v predpomnilniku ne more prestopiti meja najemnika ali avtorizacije. Nadzorna plošča
je uporabna le, če prikazuje te meritve, ne pa izmišljenih prihrankov.

### Projekt 2: Upravljanje odobrenih različic pozivov

**Cilj:** Različice pozivov upravljajte, pregledujte in pridobivajte prek enotnega API-ja.

Razširite scenarij podpore s shrambo pozivov z različicami. Osnutke ločite od
odobrenih različic, odobritev uveljavite v aplikacijski kodi ter ločeno določite pravice
za branje in spreminjanje. Različico poziva vključite v zapise vrednotenja.
Pri sodobnem MCP naj katalog orodij ne bo odvisen od predhodnih zahtev
povezave; dostop do zaščitenih podatkov uveljavite med izvajanjem.

**Dokazila o sprejemu:** Pokažite, da nepooblaščena sprememba ni uspešna, da neodobrene
različice ni mogoče ponuditi kot odobrene in da je vrednotenje mogoče ponoviti
za določeno različico. Uporabite samo lokalno testno shrambo.

### Projekt 3: Ustvarjanje vsebine s pregledom

**Cilj:** Zgradite potek ustvarjanja vsebine s pregledom, povratnimi informacijami in podatki o izvoru.

Z orodjem za podporo in pozivom pripravite kontekst za lokalno nadomestno implementacijo modela.
Pridobljeno vsebino hranite ločeno od zaupanja vrednih navodil. Ob vsakem osnutku shranite
revizijo vira, konfiguracijo modela in odločitev pregledovalca.
Objavo obravnavajte kot ločeno, izrecno avtorizirano operacijo; pri tej vaji ne dodajajte
dejanskega pošiljanja e-pošte ali zapisovanja v sistem za zahtevke oziroma družbena omrežja.

**Dokazila o sprejemu:** Prikažite ustvarjanje osnutkov, zavrnjene in odobrene
postopke pregleda ter vhod, ki vsebuje zavajajoča vdelana navodila.
Izmerite ujemanje z dejstvi v nespremenljivih člankih, ne zgolj tekočnosti besedila.

## Prihodnje smeri in raziskave

Obravnavajte jih kot vprašanja za raziskovanje, ne kot jamstva protokola, ki so že uveljavljena:

- Kako naj avtorizacija in aktualnost predpomnilnika delujeta skupaj med organizacijami?
- Kateri večmodalni poteki dela imajo več koristi od virov MCP kot od vnosa orodja?
- Kako lahko gostitelj pred omogočanjem
  nadgrajenega strežnika primerja spremembe sheme, dovoljenj in različic?
- Kakšna dokazila naj zahteva register poleg opisa izdajatelja?
- Kako naj uvedba na robu uravnoteži omejitve virov in zakasnitev odgovora?

Predloge primerjajte z
[veljavno specifikacijo](https://modelcontextprotocol.io/specification/2026-07-28/)
in [razširitvami](https://modelcontextprotocol.io/extensions/overview).
Predlagane razširitve za skladnost ali postopkov certificiranja ne opisujte kot
funkcijo, ki že obstaja.

## Preverite svoje razumevanje

1. Katero polje v izpisu odjemalca kaže, da je primer iz zdravstva
   sintetičen? Zakaj ta rezultat ne dokazuje klinične učinkovitosti?
2. Preverite, ali `finance.expected_loss_usd` je `"12.00"`. Izračunajte
   1,000 × 0.02 × (1 − 0.40) in ga primerjajte z rezultatom.
3. Če poziv zahteva človeško odobritev, kaj mora aplikacija še storiti
   pred objavo odgovora?

**Preverite:** Polje `synthetic` v zdravstvenem objektu je `true`; izmišljeni
preizkusni primer ni klinična študija. Izračun znaša 12 USD. Aplikacija
mora sama uveljaviti pregled in avtorizacijo: samo besedilo poziva
ne prepreči zapisovanja.

## Dodatne vaje

1. Zamenjajte aplikacijsko politiko enega scenarija, vmesnik MCP pa ohranite.
   Ugotovite, katere preizkuse je treba spremeniti in kateri naj ostanejo nespremenjeni.
2. Napišite tehnično specifikacijo za en praktični projekt, vključno z mejami
   podatkov, obnašanjem ob napakah in izvedljivimi merili sprejema.
3. Izberite zunanji strežnik iz spremljevalnega vodnika. Zabeležite njegovo točno izdajo,
   različico gostitelja, transport, odgovor na odkrivanje in rezultat enega orodja samo za branje.
   Zabeležite korake, ki jih ne morete izvesti, in pojasnite, zakaj.
4. Predlagajte poskus v drugi panogi. Ločite ponazoritvene cilje od
   izmerjenih rezultatov in navedite, kaj bi ovrglo vašo hipotezo.

## Dodatni viri

- [Uradni Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Življenjski cikel na dan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Avtorizacija na dan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoftov imenik projektov MCP](https://github.com/microsoft/mcp)

## Povzetek in naslednji koraki

Primer uporablja MCP za izpostavljanje sintetičnih referenc in deterministične
aritmetike. Aplikacija je še vedno odgovorna za dovoljenja, pregled in vse klice
modelov. Opisi zunanjih strežnikov v virih ne dokazujejo združljivosti
ali varnosti.

Po želji raziščite [vodnik po strežnikih Microsoft](microsoft-mcp-servers.md), ali
nadaljujte vodeno pot do [Modula 10: Ustvarjanje potekov dela MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->