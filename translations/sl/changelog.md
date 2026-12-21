# Dnevnik sprememb: učni načrt MCP za začetnike

Ta dokument beleži vse pomembne spremembe protokola Model Context Protocol (MCP) za začetnike. Spremembe so dokumentirane v obratnem kronološkem vrstnem redu (najnovejše spremembe so navedene najprej).

## 10. december 2026

### Posodobitev orodij, primerov modelov in odvisnosti

- Dodana je bila izbirna vaja za [lokalno iskanje kode](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  z uporabo začasnega repozitorija ter odjemalca in strežnika Python stdio. Pojasnjuje
  dovoljenja za procese, lokalne predpomnilnike in izpostavljenost podatkov modelu.
- Posodobljena so bila aktualna navodila za Inspector in ukazi za zagon na popravljeno različico
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Prejšnjo izdajo 2.17.0 zadeva
  [obvestilo o ranljivosti izvornega projekta](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  V zgodovinskih zapisih preverjanja so ohranjene preizkušene različice.
- Primeri zastarelih modelov v konfiguraciji Foundry Toolbox so bili nadomeščeni
  in v [lekciji o neposrednem ustvarjanju](./05-AdvancedTopics/mcp-sampling/README.md)
  z `gpt-5.6-sol`. Vzorčni primer ustvarjanja uporablja sklepanje Responses API
  namesto temperature ter pojasnjuje omejitve števila izhodnih žetonov.
- V prizadetih primerih so bile posodobljene odvisnosti OpenAI, httpx2 in Azure Identity.
  Modul 10 zdaj preverja skladnost datoteke zaklepa ter v CI preverja namestitve z zamrznjenimi `uv` in
  preverjenimi zgoščenimi vrednostmi `pip` .
- Različica odvisnosti v modulu 11 je bila zaklenjena na `httpx2` različico `2.17.1`, združljivo z dokumentiranim izvajalnim okoljem
  Python 3.13, dodan pa je bil tudi `aiohttp`, ki ga zahteva asinhroni Azure Identity.
- Popravljene so bile povezave v lekciji za odjemalca [C# : do](./03-GettingStarted/02-client/README.md)
  uradnih primerov pozivov in virov.

## 5. december 2026

### Odprava ugotovitev pri pripravi za javno objavo

- Nespremenljiva različica `cross-spawn` je bila posodobljena na izvorno izdajo 7.1.1
  in posodobljene so bile prizadete datoteke npm lock za
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  To nadomešča prejšnji omilitveni ukrep za različico 7.1.0 zaradi na novo objavljenega obvestila;
  časovno označen zapis migracije ostaja nespremenjen.
- Pred posredovanjem zahtev ponudnika so bile odstranjene neodobrene lastnosti prtljage,
  na lokalnih končnih točkah žetonov pa je bila zavrnjena uporaba več načinov preverjanja pristnosti. Regresijski primeri za Python in TypeScript pokrivajo te popravke.
  Regresijski testi za Python in TypeScript pokrivajo popravke.
- Posodobljena je bila Microsoftova predloga za poročanje o varnosti; prezrte so bile lokalne
  različice okolij, ugnezdeni izhodi gradnje in predpomnilniki pytest, predloge okolij pa so bile ohranjene.
  predloge okolij pa so bile ohranjene.
- Iz nadzora izvorne kode so bile odstranjene tri ustvarjene datoteke MCP Apps. Navodila
  za primer zdaj pred zagonom zgradijo sveženj uporabniškega vmesnika; čista gradnja in
  preizkus vira, podprt s SDK-jem, znova ustvarita zahtevani izhod.
- Popravljeni so bili aktualni povzetki skladnosti, dokazi za vzorčni CI v README so bili osveženi z najnovejšim
  dokazom 37//37 zagonov glavne veje, zamenjana pa sta bila tudi cilja dveh nedelujočih značk Watch
  in Star. Prejšnji časovno označeni rezultati revizije ostajajo nespremenjeni.

### Dokončanje odjemalčevega/preizkusa skladnosti strežnika

- Dodan je bil gonilnik Python SDK, omejen na povratno zanko, za vseh 32 zahtevanih scenarijev odjemalca izvornega projekta; brez izhodišča napak, z ohranjenimi zapisi komunikacije za vsak scenarij.
  Dodan je bil gonilnik Python SDK, omejen na povratno zanko, za vseh 32 zahtevanih scenarijev odjemalca izvornega projekta; brez izhodišča napak, z ohranjenimi zapisi komunikacije za vsak scenarij.
- Dodan je bil negativni odjemalec, ki mora pasti na natančnem preverjanju manjkajočih metapodatkov.
  Preizkusi izvajalnika zavrnejo manjkajoče dokaze, nepričakovane uspehe in nepovezane napake.
- Odpravljeno je bilo medpomnjenje odgovorov na naročnine v kanoničnem prehodu Python, dodani pa so bili tudi
  metapodatki o identiteti replike. Zdaj so uspešni štirje pregledi, zato se je izhodišče zmanjšalo z
  34 na 30; preostale vrzeli so izrecno navedene, ne pa predstavljene kot trditev o popolni skladnosti.
- Poznejši popravek za izvor v povratni zanki zmanjša to izhodišče na 29 preverjanj,
  vsako je označeno z `not implemented in lesson scope`. Ločena referenčna
  priprava uspešno prestane 37//37 zahtevanih strežniških scenarijev brez izhodišča; njen
  rezultat ne potrjuje skladnosti vzorčnega primera z zbirko.
- Posodobljeni so bili dokumentacija [preizkusa skladnosti](./.github/conformance/README.md), lekcija o preizkušanju,
  matrika zmožnosti in poročilo o izvedbi. To nadomešča prejšnjo trditev, da preizkus skladnosti zajema samo strežnik;
  zgodovinski rezultati so še vedno v zgodovini Git.

### Ohranjanje časovno označenih dokazov o oddaljeni interoperabilnosti

- Dodana so bila [opazovanja komunikacije Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  zavrnjena sonda za odkrivanje iz julija in ločena, izrecno navedena starejša povezava,
  ki je vzpostavila dogovor za 2025-06-18 in navedla orodja. Brez klicev orodij ali poverilnic.
- Dodan je bil izbirni opazovalnik in pet nedosegljivih testov, ki zavrnejo tiho znižanje različice,
  ločijo napake pri avtorizaciji in preprečijo, da bi bil starejši katalog
  opisan kot dokaz iz julija. Vzorčni CI jih znova zažene tudi ob spremembi zajema.
- Posodobljeni sta bili matrika zmožnosti in poročilo o izvedbi, pri čemer so ohranjene
  opombe glede gostovanih končnih točk Foundry in opazovanje z dne 3. decembra.

## 4. december 2026

### Odprava produkcijskih vrzeli v dokumentu za odločanje

- Dodani so bili praktični laboratoriji, vsak z lokalnimi testnimi podatki in negativnimi testi:
  - [Trajna opravila](./05-AdvancedTopics/mcp-tasks/README.md): izbirno,
    trajni ročaji, `tasks/update` vhod, namen preklica in
    zavrnjen drug klicatelj.
  - [Pravilnik prehoda](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    usmerjanje in `Mcp-Param-*` preverjanje glav glede na telo, zvišanje ravni dostopa do obsega
    in kontekst sledenja W3C.
  - [Izbirni modul za poslovno preverjanje pristnosti](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegiranje uporabnika, poverilnice odjemalca in izmenjava EMA ID-JAG s
    tremi različnimi občinstvi.
  - [Odkrivanje ni zaupanje](./06-CommunityContributions/discover-vs-trust/README.md):
    lokalno `server.json` preverjanje, razširitve Beta, označene glede na stopnjo, ter
    izbirni modul Skills, ki primerja zaupanja vredno spretnost s spremenjeno.
  - [Migracija starejšega vrstnika iz novembra](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    stare in nove sledi, napaka ob tihem znižanju različice ter migracijska kartica
    za vsak jezik. Rešitve za Python, TypeScript, C#, Rust in Java poganjajo
    iste zamrznjene vrstnike z lastnim SDK-jem, vsak pa dokazuje, da napaka dovoljenja
    nikoli ne izbere starejše različice.
  - [Dve resnični repliki](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    in [načrtovanje orodij](./08-BestPractices/tool-design/README.md).
- Razširjene so bile obstoječe lekcije:
  - 3.18 vključuje tok soglasja v načinu URL.
  - 3.19 vključuje podvajanje na ravni aplikacije in zapisovalnik komunikacije.
  - 5.4 zdaj najprej obravnava izrecne argumente, URI-je virov in avtorizacijo.
  - 5.6 se zdaj imenuje »Neposreden klic modela«.
  - V stavkih o življenjskem ciklu v 3.2 in 3.13 ni več trditve, da je prva
    zahteva univerzalna.
- Osrednja lekcija o brezstanovnem delovanju je bila prenesena v Javo in Rust, lekcija z več izmenjavami pa
  v Javo. Vseh pet jezikov zdaj v vzorčnem CI predvaja en skupni zapis komunikacije.
  v vzorčnem CI predvaja en skupni zapis komunikacije.
- Ugotovljeno je bilo, da TypeScript SDK 2.4.0 `serveStdio` po prvi sodobni zahtevi preneha preverjati različico protokola
  Vzorčni primer brezstanovnega jedra za TypeScript zdaj vključuje označeno preverjanje za vsako zahtevo, ki vrne
  in `-32022`, kartica za migracijo
  [TypeScripta](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  pa pojasnjuje, zakaj.
- Posodobljeni so bili vzorci in testi za C# z različice `ModelContextProtocol` 2.4.0 na 2.4.1.
- Dodan je bil potek dela za preverjanje skladnosti izvornega projekta, zaklenjen na
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Strežnik iz lekcije 3.17 izvaja
  znano izhodišče napak; testni strežnik mora prestati vsak zahtevani scenarij,
  namenoma pokvarjen strežnik pa mora pasti pri preverjanju
  različic.
- Posodobljen je bil `AGENTS.md`: obseg 00–12, časovno označena matrika SDK-jev in
  razlika med rezultati orodja Inspector, obnovitve paketov in preverjanja skladnosti.
- Dodani so bili prenosi v TypeScript za
  [laboratorij predpomnjenja](./04-PracticalImplementation/caching/typescript/README.md),
  in [laboratorij pravilnika prehoda](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  ter osrednja vsebina
  [izbirnega modula za poslovno preverjanje pristnosti](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Vsak se izvaja v vzorčnem CI.
- Zajete sledi so bile dodane v lekciji [pretakanja v realnem času](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  in [stranskih sistemov za zanesljivost](./08-BestPractices/reliability-sidecars/README.md):
  »vprašaj znova pozneje«, »sporoči mi, ko se katalog spremeni« in »povej mi, kako
  poteka ta zahteva«, vzporedno, vsaka z eno sledjo napake.
- Dodana je bila [matrika zmožnosti](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  ki za vsako celico jezika navaja dokaz ali razlog za stanje NEPREVERJENO.

### Dodajanje laboratorijev za naročnine in predpomnjenje

- Dodana je bila [lekcija 3.19](./03-GettingStarted/19-subscriptions/README.md) v
  Pythonu: `subscriptions/listen` tok s filtrom vira,
  potrjeni filter in ID naročnine, izmet predpomnilnika ob `ResourceUpdated`,
  urejenem zaprtju strežnika ter ponovno poslušanje s ponovnim pridobivanjem, ker se zamujeni dogodki
  ne predvajajo znova. V CI se izvaja osem testov SDK, vključno z nenadnim koncem transporta EOF, novo povezavo, usklajevanjem zastarelega predpomnilnika in posodobitvami po obnovitvi.
  ne predvajajo znova. V CI se izvaja osem testov SDK, vključno z nenadnim koncem transporta EOF, novo povezavo, usklajevanjem zastarelega predpomnilnika in posodobitvami po obnovitvi.
- Dodana je bila [lekcija o predpomnjenju](./04-PracticalImplementation/caching/README.md) v
  modul 4: `ttlMs` ter `cacheScope` namigi, `use`/`refresh`/`bypass` načini predpomnjenja,
  izmet zastarelih kazalcev in razdeljene skupne shrambe. Zasebne particije predpomnilnika
  vključujejo preverjene poverilnice in veljaven kontekst avtorizacije,
  ne le ID uporabnika. Regresijski testi pokrivajo zmanjšane obsege, zamenjavo žetonov,
  spremembe pravilnikov in spremembe najemnika za isti subjekt.
- Popravljen je bil dnevnik sporočil orodja Inspector (primer, ki najprej izvede odkrivanje, ne pa
  obvezno rokovanje), opombe v lekciji za odjemalca o `ping` in odkrivanju, zahteve v
  varnostni lekciji `_meta` in utrditve OAuth ter besedilo o obnovitvi naročnin in stopnjah razširitev v vodniku
  z dne 2026-07-28.
  Med najboljšimi praksami je zdaj naveden `task` vrsta rezultata iz razširitve Tasks.

### Posredovanje razdeljenih zahtev skozi novi prehod

- Popravljena je bila napaka, zaradi katere je prehod TypeScript iz lekcije 3.17 za veljavne
  razdeljene zahteve vračal HTTP 500: pred posredovanjem medpomnjenega telesa se zdaj odstrani glava transfer-encoding
  iz dohodne zahteve. Testi med replikami zdaj pošiljajo razdeljene zahteve neposredno
  skozi prehod posameznega jezika, brez testnega zapisovalnika.

### Popravek odvisnosti za zagon procesov v novih vzorčnih primerih

- Prehodna odvisnost v obeh novih vzorčnih primerih TypeScript je bila zaklenjena na `cross-spawn` različico
  preverjene izvorne izdaje 7.1.0, enako kot v obstoječih vzorčnih primerih.
  S tem sta odpravljeni [vbrizgavanje ukazov v paketne datoteke Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  in [vbrizgavanje argumentov v Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  brez sprememb zaklenjenih različic MCP SDK.

### Dodajanje primerov pozivanja z več izmenjavami

- Dodana je bila [lekcija 3.18](./03-GettingStarted/18-multi-round-trip/README.md) v
  Pythonu, TypeScriptu in C#: izbira sloga brez občutljivih podatkov, z izrecnimi odločitvami
  uporabnika, zaščitenim stanjem, svežimi ID-ji ponovnih poskusov in natančnim odmevom stanja.
- Dodani so bili preizkusi zmožnosti, sprejema,/zavrnitve,/preklica, nepravilnega vnosa, posega, poteka veljavnosti,
  vezave argumentov/klicatelja ter predvajanja na dejanskih strežnikih in odjemalcih SDK. Predogled je samo za branje; zaščita stanja ne zagotavlja enkratne uporabe.
  klicatelja ter predvajanja na dejanskih strežnikih in odjemalcih SDK. Predogled je samo za branje; zaščita stanja ne zagotavlja enkratne uporabe.
- Povezavi do novih lekcij o pozivanju in izrecnem kontekstu sta dodani v
  [opombo o nadomestitvi Sampling](./03-GettingStarted/14-sampling/README.md).
  Za zamenjavo ustvarjanja so še vedno priporočeni primeri z neposrednim ponudnikom.

### Dodajanje sodobnih brezstanovnih primerov

- Dodana je bila [lekcija 3.17](./03-GettingStarted/17-stateless-core/README.md) v Pythonu,
  TypeScriptu in C#: resnično odkrivanje, neodvisni metapodatki zahtev, izrecni
  ročaji košarice, vezani na klicatelja, dokumenti s seznama dovoljenih in dva poslušalnika SDK
  za prehodom z izmeničnim usmerjanjem.
- Dodani so bili testi komunikacije in odjemalca SDK za nadaljevanje med replikami, lastništvo,
  skladnost glav, napake različic in zasebne namige predpomnilnika. Primer uporablja
  učne identitete povratne zanke in skupno shrambo v procesu, ne pa produkcijskega
  preverjanja pristnosti ali porazdeljene obstojnosti.

### Popravek ranljivih odvisnosti dotenv

- Rešitvi odjemalca modela in omejenega preverjanja pristnosti za Python sta bili posodobljeni z različice
  `python-dotenv==1.2.1` na `1.2.2`, prvo popravljeno izdajo za
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Obvestilo se nanaša na sledenje simbolnim povezavam med `.env` prepisovanjem; ti
  vzorčni primeri nalagajo datoteke okolja in ne kličejo prizadetih API-jev za zapisovanje.
- Drugi dve opozorili dotenv sta se nanašali na manifeste lekcije 3.14, ki so bili izbrisani v
  plasti odstranjevanja. GitHub zdaj poroča, da sta opozorili 1602 in/1603 odpravljeni, potem ko so bile odstranitve vključene v privzeto vejo;
  nista bili ročno zavrnjeni.

### Odstranitev neveljavnih samostojnih primerov MCP

- Odstranjen je bil osiroteli seznam odjemalca Rust: njegov zastareli življenjski cikel in neobstoječa
  pot do sorodne datoteke sta nadomeščena z izvedljivim primerom
  [sodobnega odjemalca Rust](./03-GettingStarted/02-client/solution/rust/README.md).
- Odstranjeni so bili samostojna koda Sampling iz lekcije 3.14, dodelitev izdelka in
  podvojena primerjava z neposrednim ponudnikom. Sampling ostaja zastarel tudi
  znotraj MRTR; [navodila o nadomestitvi](./03-GettingStarted/14-sampling/README.md)
  vodijo do odjemalcev z neposrednim ponudnikom, neposrednega ustvarjanja in aktualnega pozivanja.
- Posodobljena navigacija in članstvo v vzorčnem naboru. Celovitost nadaljevanja,
  potek veljavnosti, vezava zahteve/na klicatelja in preverjanja ponovitev ostajajo v
  preizkusni pripravi, namenjeni samo elicitationu; zastarel tovor Sampling ni potreben.
- Ohranjena je bila lekcija [o tem, kaj se je spremenilo](./01-CoreConcepts/mcp-2026-07-28.md),
  iz modula 05 o izrecnem kontekstu in neposrednem generiranju ter zgodovinski
  vnosi spodaj. Različice SDK se niso spremenile in nov učni vzorec ni bil dodan.
- Prevajalske datoteke niso bile urejene. Natančne odstranitve, nadomestne povezave,
  omejitve preverjanja in viri za ponovno generiranje so zabeleženi v
  [dnevniku migracije](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Revizija migracije vzorcev MCP 2026-07-28

Revizija vseh vzorcev glede na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
je pokazala, da repozitorij že uporablja ciljne SDK-je, zato je migracija majhna. Celoten
popis in izidi so v dokumentu
[delovni/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Strežnik za podatkovne zbirke (`11-MCPServerHandsOnLabs/solution`)** ne uporablja več
  zastarelega pripomočka SDK za beleženje protokola. Orodje za poročila zabeleži število anonimiziranih
  vrstic v stderr prek Pythonovega `logging` modula, saj je zmožnost beleženja
  v specifikaciji 2026-07-28 zastarela. Preizkusi prenosa in angleško besedilo laboratorijske vaje
  so bili posodobljeni, da se ujemajo, zbirka pa zdaj prestane preverjanja, pri katerih se opozorila o zastarelosti
  obravnavajo kot napake.
- **Strežnik TypeScript stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  zdaj v opisu paketa navaja specifikacijo 2026-07-28 namesto 2025-11-25.
  Koda je že uporabljala sodobno `serveStdio` vstopno točko.
- Različice SDK se niso spremenile; obstoječe fiksne različice že ustrezajo trenutnim ciljem.

## 3. december 2026

Vnosi za ta datum so navedeni od najnovejšega do najstarejšega.

### Pokritost z orodjem Microsoft Foundry Toolbox (faze 1–3)

Združeno 3. decembra 2026 kot trije zaporedno naloženi zahtevki za združitev:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (faza 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (faza 2) in
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (faza 3),
pri čemer je vsaka gradila na prejšnji.

- **Pojasnjene so razlike med Foundry Toolkit, Toolbox in mostom MCP** v lekciji 3.7 in
  lekciji 5.13. Dodani so bili navzkrižno povezani vnosi v glosarju za Foundry Toolkit, Foundry
  Toolbox in most MCP, s čimer se je število izrazov v
  [glosarju](./00-Introduction/glossary.md) povečalo na 45 (#1335).
- **Dodana je bila izbirna lekcija 3.16,
  [Kaj je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  z oznako *Izbirno – potrebni so viri v oblaku*. Navaja orodja orodjarne z MCP
  Inspectorjem in odjemalcem Python, pojasnjuje, da `require_approval=always`
  klic na končni točki ni blokiran, ter vključuje korake za čiščenje. Preizkusi brez povezave so v
  ; preizkusi v živo `03-GettingStarted/tests/python/test_toolbox.py`z resnično orodjarno niso bili izvedeni
  Dodana je bila izbirna lekcija 5.18, (#1336).
- **Gostujoči agent s Foundry Toolbox
  [z oznako](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  Izbirno – potrebni so viri v oblaku *samo z vzorcema Python in .NET. Klicatelj*, pred uporabo katerega koli orodja, ki zahteva odobritev, vpraša uporabnika in zavrne klic, če
  nihče ne more odgovoriti. Lekcija obravnava tudi fiksiranje različic, iskanje orodij in
  prijavo v imenu uporabnika, označuje funkcije Preview ter vključuje
  korake za čiščenje. Preizkusi odobritev brez povezave se izvajajo v CI
  s pytest za Python in (preizkusnim izvajalnikom .NET
  ; preizkusi v živo z resnično orodjarno niso bili izvedeni)Obe lekciji sta navedeni kot
  (#1337).
- **Izbirno – potrebni so viri v oblaku *v korenskem README-ju,*** učnem vodniku in seznamih lekcij modulov 03 in 05. Vsak vnos
  navaja, da lekcija zahteva plačljive vire Azure
  plačljive vire Azure (. Register preverjanja vzorcev)zdaj vključuje vzorec Python iz lekcije 3.16 in
  (`.github/samples.json`) projekte .NET iz lekcije 5.18, Dependabot pa preverja pakete NuGet v
  Preverjanje glavne veje
  `05-AdvancedTopics`.
- **Pri:** potrditvi `main` , je `8c13e61`preverjanje vzorcev
  [uspešno zaključilo vseh 31 opravil](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  eno izbirno opravilo in 30 opravil projektov z vzorci (. Ta)vključujejo preizkuse Python v modulu 03, ki pokrivajo lekcijo 3.16, ter opravili Python in .NET za lekcijo 5.18. Zagon
  CodeQL
  je uspešno opravil vseh šest jezikovnih analiz. Preverjanja vzorcev za dva prejšnja
  [zahtevka za združitev so bila preklicana, ker potek dela prekliče tekoči zagon,](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  ko prispe novejša objava. Preizkusi vzorcev se izvajajo brez povezave; noben ni uporabil orodjarne v živo,
  virov Azure ali uvedenega modela.
  Združljivost orodjarne s MCP
  v tem
- tečaju ni bila preizkušena. Sledilna težava, `2026-07-28` , je bila
  zaprta z opombo, da se preverjanje nadaljuje z ekipo Toolbox. Tukaj ni zabeležen noben rezultat preverjanja združljivosti.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)Spremembe angleških izvornih datotek zahtevajo samodejno ponovno prevajanje, vključno z novo
  lekcijo in README-ji vzorcev. Ustvarjeni prevodi in prevedene slike
  niso bili urejeni.
- Začetna učna pot in trenutno stanje
  Združeno v zahtevkih za združitev
  do vključno

### , po en

zahtevek za združitev na posamezno področje. Šlo je večinoma za spremembo dokumentacije, vendar so štirje zahtevki spremenili tudi [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
kodo, zvezke ali preizkuse [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)navedene spodaj
Korenski README je bil preusmerjen
na hiter začetek, učne cilje, petstopenjsko (učno pot, ocene zahtevnosti in trajanja ter nujno predznanje.).

- **Vsebina o stanju vzdrževanja je bila odstranjena iz učnega besedila in prestavljena v ta** dnevnik sprememb in
  poročilo o odpravljanju težav
  Dodan je bil glosar
  s 42 temeljnimi izrazi v [ter posodobljen](./REMEDIATION_REPORT.md).
- **je bil** učni vodnik
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) z učnimi potmi, vključno s
  hitro potjo [00, 01, 03.01, 03.02, 03.13, nato 02](./study_guide.md) in ocenami trajanja.
  Vseh 13 modulov je bilo prenovljenih (za začetnike, z jasnejšimi cilji,) predpogoji in naslednjimi koraki. Zahtevek za združitev posameznega modula navaja spremenjene angleške
- **izvorne datoteke. (00-12)** Koda in preizkusi so bili spremenjeni skupaj z lekcijami
  Klici orodij, ki jih predlaga model, zdaj v rešitvah odjemalca LLM zahtevajo odobritev
  za vseh pet jezikov, lekcija MCP Apps pa poimenuje kontrolnike
- **Preprosta rešitev TypeScript za preverjanje pristnosti obravnava datoteke žetonov v ločenem:**
  - modulu in vključuje preizkuse žetonov
    Dodan je bil preizkus kalkulatorja v Pythonu
    (#1332).
  - in
    preizkus dokumenta v laboratorijski vaji s podatkovno zbirko (#1332).
  - Prenovljena sta bila dva zvezka modula 05
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) ter posodobljena register preverjanja vzorcev
    in njegovi preizkusi
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Preverjanje glavne veje (#1323) Pri
    potrditvi (`.github/samples.json`) , je (#1332).
- **preverjanje vzorcev:** uspešno zaključilo vseh 29 opravil `main` eno izbirno opravilo in 28 opravil projektov z vzorci `5fea3b7`, zagon
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  pa je uspešno opravil vseh šest jezikovnih analiz. Ta števila zajemajo samo ta poteka dela. (Ne dokazujejo, da deluje vsak izsek v lekcijah, in ne zajemajo ponudnikov v živo,)grafičnih orodij ali podporne tehnologije, zasebnosti datotek žetonov v sistemu Windows
  [niti zaprtja katerega koli varnostnega opozorila.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  Spremembe angleških izvornih datotek zahtevajo samodejno ponovno prevajanje. Od 2. decembra ni bila združena nobena sprememba prevodov, zato so prevedene različice morda za temi
  posodobitvami. Ustvarjeni prevodi in prevedene slike niso bili urejeni.
  Migracija MCP 2026-07-28, pokritost CI in posodobitve odvisnosti
  Združeno 3. decembra 2026 v zahtevkih za združitev
- do vključno
  Migrirani so bili učne vsebine in vzorci prve stranke v modulih 00–12
  na MCP

### : brezstanjskostne zahteve,

, metapodatki zahtev,
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) ter posodobljena navodila za avtorizacijo in varnost. Zahtevki za združitev modulov:
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **, in** . Popolna migracija modula 04 v
  `2026-07-28`1301 nadomešča minimalno posodobitev `server/discover`1282.
  `resultType`Zastareli ali nepodprti primeri
  z izmišljenimi API-ji, starinskimi [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)stranskimi kanali ter neutemeljenimi trditvami o statistiki in skladnosti
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **so bili zamenjani** (z izvedljivimi in aktualnimi primeri.
  Združene so bile posodobitve odvisnosti za posamezne module) za module 02, 03, 04 in
  , in
- **. Dodana sta bila preverjanje vzorcev in pokritost posodobitev** v
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)zahtevku za združitev
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)): register vzorcev, izvorno preverjanje, filtrirano po poteh, odkrivanje manifestov in
  pokritost Dependabot. Dodano je bilo tudi #poročilo o odpravljanju težav #Manjkajoči ukazi, izhodi, ki niso ničelni, in prazno odkrivanje preizkusov povzročijo napako namesto preskoka.
- **Združene so bile posodobitve zgodovinskih dokumentov** v
  [zahtevku za združitev #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)Združene so bile rutinske posodobitve odvisnosti
  2.1.0 v
  vzorcu za preverjanje pristnosti CIMD [DCR](./REMEDIATION_REPORT.md).
  , nadrejeni zagonski paket Spring Boot 4.2.0
  ter pydantic, httpx in python-dotenv
- **1314 do vključno** Združeni popravki ne dokazujejo, da so varnostna opozorila GitHub zaprta.
  [Vzdrževalci naj z ustreznim dostopom do zavihka Security preverijo stanje opozoril, iskanje skrivnosti in učinkovite #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **nastavitve CodeQL. Podrobnosti niso navedene v tej javni datoteki.:** `@modelcontextprotocol/node` Zgodovinska izhodiščna točka in navigacija za odpravljanje težav
  Revizijsko poročilo je bilo označeno/kot zgodovinska izhodiščna točka z dne 2. decembra (#1304)brez spreminjanja prvotnih števk ali izidov vzorcev. (#1313),
  Povezava do (#poročila o odpravljanju težav #1317).
- je bila dodana za poznejše
  spremembe, trenutno pokritost preverjanja in preostale ovire. Ta spremljevalni dokument je bil združen v
  zahtevku za združitev
  Odgovornosti gostitelja, odjemalca, strežnika in modela so bile pojasnjene v korenskem README-ju in učnem vodniku. Različice SDK same po sebi ne dokazujejo skladnosti.

### Zgodnji posnetek paginiranih opozoril Dependabot z dne 3. decembra

- z zabeleženimi zapisi, od katerih je bil eden že odpravljen, je bil označen kot zgodovinski, ne kot prikaz trenutnega [stanja opozoril. Odprti popravki ne pomenijo, da so opozorila dejansko zaprta; nedostopne nastavitve iskanja skrivnosti](./AUDIT_REPORT.md) in varnostne nastavitve ostajajo nepreverjene.
  2. december 2026
- Revizija preverjanja in pojasnila protokola [Dodano je bilo datirano](./REMEDIATION_REPORT.md) revizijsko poročilo
  z izhodiščnim stanjem na podlagi uradnih virov,
  popisom vzorcev, opaženimi rezultati ukazov, vrzelmi v pokritosti in
  [prednostno razvrščenimi nadaljnjimi nalogami. Gre za delno revizijo, ne za varnostno potrdilo #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- ali trditev, da deluje vsak vzorec.
  Popravljen je bil primer MRTR, obvezna polja rezultata in predpomnilnika,
- odstranitve prenosov, zahteve za odkrivanje ter preverjanja izdajatelja odgovora avtorizacije. (185
  Pojasnjena sta bila zaščita celovitosti in vezava klicatelja za odmevano stanje.) Razločeni so bili namerno ohranjeni primeri zastarelega SDK-ja in razpoložljivost trenutnega SDK-ja; popravljene so bile tudi oznake Tasks in SSE v učnem vodniku.
  Popravljeni so bili primer MRTR, obvezna polja rezultata in predpomnilnika,
  odstranitve prenosov, zahteve za odkrivanje ter preverjanja izdajatelja odgovora avtorizacije.

## Pojasnjena sta bila zaščita celovitosti in vezava klicatelja za odmevano stanje.

### Razločeni so bili namerno ohranjeni primeri zastarelega SDK-ja od razpoložljivosti trenutnega SDK-ja, popravljene pa so bile tudi oznake Tasks in SSE v učnem vodniku.

- Dodano je bilo datirano [revizijsko poročilo](./AUDIT_REPORT.md) z izhodiščnim stanjem na podlagi uradnih virov,
  popisom vzorcev, opaženimi rezultati ukazov, vrzelmi v pokritosti in
  prednostno razvrščenimi nadaljnjimi nalogami. Gre za delno revizijo, ne za varnostno potrdilo
  ali trditev, da deluje vsak vzorec.
- Popravljen je bil `2026-07-28` primer MRTR, obvezna polja rezultata in predpomnilnika,
  odstranitve prenosov, zahteve za odkrivanje ter preverjanja izdajatelja odgovora avtorizacije.
  Pojasnjena sta bila zaščita celovitosti in vezava klicatelja za odmevano stanje.
- Razločeni so bili namerno ohranjeni primeri zastarelega SDK-ja od razpoložljivosti trenutnega SDK-ja
  ter popravljene oznake Tasks in SSE v učnem vodniku.
- Pripravljeni so bili ločeni popravki odvisnosti in kalkulatorja, omejeni na posamezne module; njihovo
  preverjanje in stanje združitve sta zabeležena v revizijskem poročilu, pri
  poznejši migraciji pa tudi v [poročilu o odpravi težav](./REMEDIATION_REPORT.md).
- Prav tako je bilo 2. decembra združeno: odjemalec Python zdaj upošteva paginacijo
  kataloga orodij ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  popravljene so bile nedelujoče povezave do virov za napredno varnost
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), primeri za Python
  so bili usklajeni s podprtimi različicami MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), poleg tega pa so bile
  združene redne posodobitve odvisnosti (#1257 do #1269 in #1273 do
  #1276).
- Za angleške izvorne spremembe je potrebna samodejna ponovna prevedba. Ustvarjeni prevodi
  in prevedene slike niso bili urejeni.

## 9. september 2026

### Uskladitev s končno specifikacijo MCP 2026-07-28

Angleški učni načrt je bil posodobljen z navodil za kandidata za izdajo in `2025-11-25`
izhodiščnih navodil na končno specifikacijo MCP `2026-07-28` .

- **Posodobljeni**: sklici na trenutno različico, povezave do specifikacije, navodila za brezstanjejske
  zahteve, `server/discover`glave Streamable HTTP in življenjski cikel razširitve Tasks v 38 angleških dokumentacijskih datotekah.
  v 38 angleških dokumentacijskih datotekah.
- **Popravljeno**: Elicitation zdaj uporablja `elicitation/create`, Sampling uporablja
  `sampling/createMessage`, medtem ko `InputRequiredResult.resultType` uporablja
  `"input_required"`.
- **Zamenjana**: netočna lekcija o stanju pogovora Root Context z lekcijo o Roots, skladno s protokolom, ki obravnava informativne namige datotečnega sistema,
  trenutni potek z več izmenjavami, varnostne meje in možnosti migracije.
  trenutni potek z več izmenjavami, varnostne meje in možnosti migracije.
- **Pojasnjeno**: Roots, Sampling, Logging in Dynamic Client Registration so
  opuščeni v `2026-07-28`, navedene pa so priporočene zamenjave in najzgodnejši datum
  odstranitve.
- **Označeni**: vzorci, ki so še vedno odvisni od MCP `2025-11-25`, HTTP+SSE,
  rokovanj inicializacije ali protokolnih sej, so ohranjeni kot primeri za združljivost z zastarelimi različicami,
  namesto da bi bili predstavljeni kot trenutne izvedbe.
- **Varnostna navodila**: Samostojni varnostni vodniki so bili posodobljeni tako, da uporabljajo
  avtorizacijo za vsako zahtevo in izrecne ročice stanja aplikacije namesto
  odstranjenih ID-jev protokolnih sej. Dokumenti z metapodatki ID-ja odjemalca so zdaj
  prednostna pot registracije, DCR pa je dokumentiran samo zaradi združljivosti.
- **Gradivo za podporo**: Posodobljeni so bili študijski vodnik, kontrolni seznam za sodelavce,
  študija primera Publora in študija primera APIM. Navodila za APIM zdaj priporočajo
  njegovo trenutno končno točko Streamable HTTP `/mcp` namesto opuščene `/sse`.
- **Kanonikalne povezave**: Zamenjani so bili umaknjeni in osnutki URL-jev specifikacij v angleški
  izvorni Markdown z različicami določenimi `2026-07-28` povezavami, pri čemer so bile izrecne
  povezave do zastarelih različic ohranjene, kjer je vzorec še vedno vezan na starejša orodja.
- **Stabilna imena datotek**: Vodnik po končni specifikaciji in dva varnostna
  vodnika sta bila preimenovana, da bi odstranili pripone za kandidata za izdajo in letnice, nato pa so bile posodobljene vse angleške
  hiperpovezave na stabilne poti.
- **Nov vzorec za avtorizacijo**: Dodano je bilo preizkušeno
  [strežniško okolje MCP za TypeScript `2026-07-28` virov](./02-Security/samples/cimd-dcr-auth/README.md)
  ki primerja prednostne dokumente z metapodatki ID-ja odjemalca z opuščenim nadomestnim postopkom dinamične
  registracije odjemalcev. Vzorec vključuje odkrivanje RFC 9728, preverjanje JWKS, obsege za posamezna orodja, dvanajst preizkusov in vodnik za nastavitev Auth0.
  registracije odjemalcev. Vzorec vključuje odkrivanje RFC 9728, preverjanje JWKS, obsege za posamezna orodja, dvanajst preizkusov in vodnik za nastavitev Auth0.
- **Obseg prevajanja**: Urejene so bile samo angleške izvorne datoteke; ustvarjeni
  prevodi in prevedene slike ostajajo nespremenjeni, saj se samodejno prevajajo.

## 29. julij 2026

### Novo spremljevalno gradivo za modul 08: stranski sistemi za zanesljivost in varni ponovni poskusi

Dodana je bila spremljevalna lekcija, neodvisna od ponudnika, za orodja MCP, ki povzročajo resnične
učinke, usklajena s končno `2026-07-28` specifikacijo.

- **Novo**: Spremljevalna lekcija o stranskem sistemu za zanesljivost [Spremljevalna lekcija o stranskem sistemu za zanesljivost][reliability-sidecar]
  za razlago stabilnih ključev operacij, atomskega sprejema podvojenih zahtev,
  usklajevanja, dokazov in meja razširitve Tasks uporablja eno zgodbo o zahtevku za podporo, dva diagrama Mermaid in potek odločanja o ponovnih poskusih.
  usklajevanja, dokazov in meja razširitve Tasks uporablja eno zgodbo o zahtevku za podporo, dva diagrama Mermaid in potek odločanja o ponovnih poskusih.
- **Novo**: Vaja za vbrizgavanje napak s standardno knjižnico Python in SQLite
  uporablja ločeni shrambi za operacije in zahtevke, da prikaže izgubo odgovora
  po potrditvi zunanjega učinka. Šest determinističnih preizkusov pokriva naivno
  podvajanje, obnovitev po varovanem ponovnem zagonu, konflikte koristnih vsebin, predpomnjene rezultate,
  aktivne zahtevke in sočasni sprejem podvojenih zahtev.
- **Posodobljeno**: Modul 08 zdaj vključuje povezavo do spremljevalne lekcije, opredeljuje
  končni `2026-07-28` brezstanjejski model zahtev, razlikuje opazljivost OpenTelemetry od
  opuščene funkcije beleženja MCP in omejuje svoj
  splošni primer ponovnega poskusa na operacije samo za branje.
- **Izbirno**: Lekcija prenosljive koncepte povezuje z eno označeno skupnostno
  implementacijo, pri čemer gostovana storitev ali omrežni klic nista del
  vaje.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. julij 2026

### Nova lekcija: Kandidat za izdajo specifikacije MCP 2026-07-28

Dodana je bila obravnava prihajajočega kandidata za izdajo `2026-07-28` specifikacije MCP (najavljenega 21. maja 2026; končna izdaja je predvidena za 28. julij 2026), povzeto po [uradni objavi v spletnem dnevniku](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Izhodišče učnega načrta ostaja **specifikacija MCP 2025-11-25** do izdaje nove različice, zato je to predstavljeno kot pogled v prihodnost in ne kot prepis obstoječih lekcij.

- **Novo**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — celovita lekcija, ki obravnava brezstanjejsko jedro protokola (odstranitev `initialize` rokovanja in `Mcp-Session-Id`), novih `Mcp-Method`/`Mcp-Name` glav za usmerjanje, `ttlMs`/`cacheScope` metapodatkov za predpomnjenje, konteksta sledenja W3C v `_meta`, formalnega okvira razširitev (MCP Apps in nove razširitve Tasks), šest SEP-ov za utrditev avtorizacije, opustitev Roots/Sampling/Logging in prehod na celotno shemo JSON Schema 2020-12 za sheme orodij.
- **Posodobljeno** z omembami prihodnjih sprememb, ki vodijo na novo lekcijo:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): opomba o različici protokola ter razdelki Sampling/Roots/Logging/Tasks in »Kaj sledi«
  - [02-Security/README.md](./02-Security/README.md): omemba utrditve avtorizacije
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): omemba brezstanjejskega prenosa
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): omemba opustitve Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): omembi opustitve Logging in razširitve Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): omemba brezstanjejskega/usmerjanja sej
  - [README.md](./README.md): opomba »Pogled naprej« v razdelku o specifikaciji in nov `1.1` vnos v tabeli modulov učnega načrta
  - [study_guide.md](./study_guide.md): omemba prihodnjih sprememb pod pregledom osnovnih konceptov in dodatek z datumom
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): omemba `mcp-session-id` zemljevida prenosa pred brezstanjejskim modelom zahtev
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): omemba v pregledu modula o kontekstih Root/opustitvah Sampling in razširitvi Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): omemba utrditve avtorizacije

## 24. junij 2026

### Nova lekcija: Uporaba MCP v aplikaciji Copilot

- [razdelek Orodja](./12-tooling/README.md) Dodan je bil razdelek z orodji.
- [MCP v aplikaciji Copilot](./12-tooling/01-copilot-app/README.md)

## 16. junij 2026

### Uskladitev s specifikacijo MCP in preverjanje vzorcev

Učni načrt je bil preverjen glede na trenutno **specifikacijo MCP 2025-11-25** in najnovejše uradne SDK-je; nato so bili popravljeni preostali zastareli sklici na specifikacijo ter potrjeno, da se osrednji vzorci še vedno zgradijo in izvajajo.

#### Popravki različic specifikacije (2025-06-18 / 2025-03-26 → 2025-11-25)

Angleška vsebina je bila posodobljena tam, kjer je še vedno navajala starejšo revizijo specifikacije kot *trenutni/najnovejši* standard, povezave pa so bile preusmerjene na kanonične `modelcontextprotocol.io` poti specifikacij:
- **05-AdvancedTopics/mcp-security/README.md**: Posodobljeni so bili pasica »Trenutni standard«, uvod, naslov osrednjih varnostnih načel, naslov obveznih zahtev, razdelek Microsoft Entra ID, povezave v razdelku Reference in viri ter sklepno varnostno obvestilo (8 sklicev) na 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Povezava do specifikacije v razdelku Dodatni viri in pasica »Trenutni standard« sta bili posodobljeni na 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Zastarela povezava `2025-03-26` security-and-trust je bila zamenjana s trenutno stranjo z najboljšimi varnostnimi praksami 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Povezava do uradne dokumentacije za Sampling je bila posodobljena na 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Sklic na »trenutno specifikacijo MCP« v sedanjiku in povezava do specifikacije v razdelku Dodatni viri sta bili posodobljeni na 2025-11-25 (zgodovinske opombe o opustitvi SSE so bile zaradi točnosti ohranjene)

#### Preverjanje vzorcev glede na trenutne SDK-je

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` razrešene `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` so se uspešno preverile brez napak tipov — obstoječi `McpServer`/`StdioServerTransport` API-ji ostajajo veljavni
- **Python (03-GettingStarted/01-first-server/solution/python)**: Preverjeno v izoliranem okolju `.venv` z `mcp[cli]` (1.27.2); `py_compile` se je uspešno izvedel in `FastMCP.list_tools()` pravilno vrnil `add` ter `subtract` orodja
- Potrjeno je bilo, da se vsi vzorci `@modelcontextprotocol/sdk` razponov različic (`>=1.26.0` / `^1.26.0` / `^1.27.0`) pravilno razrešijo na trenutni `1.29.0` brez nezdružljivih sprememb API-jev

#### Uskladitev zaklenjenih različic odvisnosti (odpravljanje razlik v različicah)

Zastarele različice SDK so bile posodobljene, tako da vsi vzorci uporabljajo trenutno izdajo MCP v skladu s konvencijo za celoten repozitorij:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Posodobljena različica `@modelcontextprotocol/sdk` z `^1.8.0` → `>=1.26.0` in zastarel opis paketa posodobljen na `"updated for MCP 2025-06-18"` opis paketa na `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** in **lab4/code/github_mcp_server/pyproject.toml**: Posodobljena je bila natančna zaklenjena različica `mcp==1.23.0` → `mcp>=1.26.0`; obe `uv.lock` datoteki sta bili znova ustvarjeni (`uv lock`) tako da se zaklenjene datoteke razrešijo na trenutno `mcp 1.27.2` in ostanejo usklajene z manifesti

#### Analiza vrzeli v učnem načrtu — pokritost funkcij najnovejše specifikacije

Preverjeno je bilo, da učni načrt že obravnava vse gradnike, uvedene/ali razširjene v MCP 2025-11-25, zato ni več vrzeli v vsebini:
- **Sampling**: Lekcija 03-GettingStarted/14-sampling ter 05-AdvancedTopics/mcp-sampling
- **Elicitation (vključno z načinom URL)**: Dokumentirano v 01-CoreConcepts in 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumentirano v 00-Introduction, 01-CoreConcepts in 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperimentalne dolgotrajne operacije)**: Dokumentirano v 01-CoreConcepts in 05-AdvancedTopics/mcp-protocol-features
- **Opombe orodij** (`readOnlyHint` / `destructiveHint`): Dokumentirano v 01-CoreConcepts in 05-AdvancedTopics/mcp-protocol-features

### Utrditev varnosti in odprava ranljivosti v odvisnostih

Izveden je bil celovit varnostni pregled vseh manifestov odvisnosti in izvorne kode vzorcev, nato pa so bila odpravljena vsa prijavljena varnostna opozorila npm in ena ugotovitev na ravni kode. Po odpravi `npm audit` poročila kažejo **0 ranljivosti** v vseh pregledanih imenikih.

#### Ranljivosti v odvisnostih npm (prehodne) — odpravljene

Pregledanih je bilo vseh 15 predanih `package-lock.json` datotek. Ranljivosti so bile omejene na prehodne odvisnosti, ki so jih prinesla razvojno orodje MCP Inspector, odjemalec OpenAI in MCP SDK; vse so zdaj odpravljene, ne da bi se vzorci pokvarili:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** in **lab3/code/weather_mcp/inspector**: Posodobljena `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), s čimer so bile odpravljene priložene `ajv`, `brace-expansion`, `diff`, `path-to-regexp` in `ws` dodana je bila odvisnost npm `overrides` z vsiljeno popravljeno različico `shell-quote@1.8.4` za odpravo preostalega kritičnega varnostnega opozorila, ki ga je povzročala `concurrently`; obe datoteki zaklepa sta bili znova ustvarjeni (zdaj je ranljivosti 0)
- **03-GettingStarted/samples/typescript**: `npm audit fix` prehodno odvisnost `qs` (zmerno resnostjo) na popravljeno izdajo
- **03-GettingStarted/samples/javascript**: `npm audit fix` prehodno odvisnost `hono` (zmerno resnostjo) na popravljeno izdajo
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` prehodno odvisnost `form-data` (visoko resnostjo) na popravljeno izdajo
- **03-GettingStarted/11-simple-auth/solution/typescript**: Manjkajočo datoteko `package-lock.json` tako da je projekt ponovljiv in ga je mogoče revidirati (0 ranljivosti)

#### Varnostni popravek na ravni kode (OWASP A03: vbrizgavanje)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Odstranjen je bil `shell=True` iz orodja `open_in_vscode` Prejšnja različica `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` je omogočala, da so se metaznaki lupine v poti do mape interpretirali kot ukazi v `cmd.exe` (vektor za vbrizgavanje ukazov). Zdaj zažene razrešeni `Code.exe` neposredno z mapo kot argumentom — brez lupine — kar je funkcionalno enakovredno in varno

#### Pregled odvisnosti Pythona

- Pregledan je bil vsak nabor zahtev Pythona z orodjem `pip-audit`. `05-AdvancedTopics` in `03-GettingStarted/samples/python` je poročal, da **ni znanih ranljivosti** (njihovi `mcp` / `httpx` / `pydantic` / `python-dotenv` razponi se razrešijo v trenutno popravljene izdaje)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` je označil prehodno odvisnost **`werkzeug` 3.1.1** s tremi varnostnimi opozorili za DoS zaradi imen naprav Windows — `safe_join` — `CVE-2025-66221`, `CVE-2026-21860`, in `CVE-2026-27199` (vse so odpravljene v različici 3.1.6). Dodana je bila izrecna varnostna omejitev različice `werkzeug>=3.1.6` za razrešitev popravljene izdaje; preverjeno je bilo, da se omejitev pravilno razreši z `chainlit` / `mcp` / `semantic-kernel` skladom

### Preimenovanje izdelka

Vsa vsebina učnega načrta je bila posodobljena, da odraža Microsoftovo preimenovanje izdelka:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Posodobljena povezava do skupnosti Discord
- **AGENTS.md**: Posodobljena omemba strežnika Discord
- **README.md**: Posodobljene omembe tehnološkega ekosistema
- **study_guide.md**: Posodobljene omembe študij primerov
- **05-AdvancedTopics/README.md**: Posodobljena naslov in opis modula 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Posodobljena naslov in opis razdelka
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Posodobljen celoten naslov in vsebina modula
- **05-AdvancedTopics/mcp-security-entra/README.md**: Posodobljena povezava na drugo mesto
- **07-LessonsfromEarlyAdoption/README.md**: Posodobljene omembe študij primerov
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Posodobljeni naslov razdelka 9, značke in zmožnosti
- **08-BestPractices/README.md**: Posodobljena povezava do skupnosti Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Posodobljena omemba kanala Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Posodobljena omemba uvedbe modela
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Posodobljena tabela storitev AI
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Posodobljene omembe virov

#### AI Toolkit / AITK → razširitev Microsoft Foundry Toolkit za VS Code
- **README.md**: Posodobljene glavne omembe učnega načrta
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Posodobljeni naslov modula, pregled in vsi naslovi razdelkov
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Posodobljeni naslov, učni cilji, navodila za nastavitev in viri
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Posodobljeni naslov, učni cilji, tabela gostiteljev MCP in povezave na druga mesta
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Posodobljeni naslov, značke, predpogoji in viri
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Posodobljene omembe orodja Agent Builder in povezava za povratne informacije
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Posodobljeni predpogoji in omembe razširitev

---

## 11. april 2026

### Nova lekcija, popravki dokumentacije in posodobitve odvisnosti

#### Dodana nova vsebina učnega načrta

**Modul 05 – Napredne teme**
- **Lekcija 5.17: nasprotujoče si sklepanje več agentov z MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nov obsežen vodnik, ki obravnava vzorec nasprotne razprave za sisteme z več agenti
  - Arhitekturni diagram Mermaid: dva agenta → skupni strežnik MCP → zapis razprave → razsodnik → razsodba
  - Skupni strežnik orodij MCP (`web_search` + `run_python`) izveden v Pythonu in TypeScriptu
  - Nasprotujoča si sistemska poziva (ZA / PROTI / Razsodnik) z izrecnimi zahtevami za uporabo orodij
  - Koordinator razprave v Pythonu, TypeScriptu in C# za vodenje krogov in usmerjanje argumentov
  - Povezava MCP `ClientSession` za povezavo koordinatorja z dejanskimi klici orodij
  - Tabela primerov uporabe (zaznavanje halucinacij, modeliranje groženj, pregled zasnove API-jev, preverjanje dejstev, izbira tehnologije)
  - Varnostni vidiki: izvajanje v peskovniku, preverjanje klicev orodij, omejevanje hitrosti, beleženje za revizijo
  - strukturirana vaja s tremi praktičnimi scenariji (pregled kode, odločitev o arhitekturi, moderiranje vsebine)

#### Popravki dokumentacije

**Modul 03 – Začetek**
- **05-stdio-server/README.md**: Popravljen nepopoln primer strežnika stdio v TypeScriptu — dodana manjkajoča instanca transporta (`new StdioServerTransport()`) in `server.connect(transport)` klic, da se ujema s primeroma za Python in .NET v istem razdelku
- **14-sampling/README.md**: Popravljena tipkarska napaka — popravljeno `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Posodobitve učnega načrta

**Glavna datoteka README.md**
- Dodana je bila postavka 5.17 (Nasprotujoče si sklepanje več agentov z MCP) v tabelo učnega načrta z neposredno povezavo do nove lekcije

**05-AdvancedTopics/README.md**
- V tabelo lekcij je bila dodana vrstica za lekcijo 5.17

**study_guide.md**
- V miselni zemljevid in besedilni opis naprednih tem je bila dodana tema nasprotujočega si sklepanja več agentov

#### Popravki kode in varnosti

**Modul 05 – Nasprotni agenti (`mcp-adversarial-agents`)**
- **Varnostni popravek — vbrizgavanje ukazov**: Zamenjana je bila `execSync` interpolacija lupine z `execFile` + `promisify` v orodju TypeScript `run_python` s čimer je bila odpravljena možnost vbrizgavanja ukazov (Koda, ki jo nadzoruje LLM, se zdaj posreduje kot dobesedni element argv, brez uporabe lupine)
- **Povezava zanke orodij MCP**: Koordinator razprave v Pythonu je bil posodobljen tako, da uporablja odjemalca `AsyncAnthropic` client (namesto blokirajočih sinhronih klicev `Anthropic`), v vsak krog agenta neposredno posreduje dejavni `ClientSession` , v vsakem krogu pridobi definicije orodij prek `session.list_tools()` in razpošlje `tool_use` bloke prek `session.call_tool()` v zanki, dokler model ne vrne končnega besedilnega odgovora

#### Posodobitve odvisnosti

- Posodobljena različica `hono` na 4.12.12 v več paketih (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Posodobljena različica `@hono/node-server` z 1.19.11 na 1.19.13 v paketih TypeScript
- Posodobljena različica `cryptography` s 46.0.5 na 46.0.7 v paketih Python (laboratorijske vaje 3 in 4 v 10-StreamliningAIWorkflows)
- Posodobljena različica `lodash` s 4.17.23 na 4.18.1 v pregledovalniku 10-StreamliningAIWorkflows

#### Prevodi

- Prevodi za več kot 48 jezikov so bili usklajeni z najnovejšimi spremembami izvorne vsebine (posodobitev i18n)

---

## 5. februar 2026

### Preverjanje celotnega repozitorija in izboljšave krmarjenja

#### Dodana nova vsebina učnega načrta

**Modul 03 – Začetek**
- **12-mcp-hosts/README.md**: Nov obsežen vodnik za nastavitev gostiteljev MCP
  - Primeri konfiguracije za Claude Desktop, VS Code, Cursor, Cline in Windsurf
  - Predloge konfiguracije JSON za vse glavne gostitelje
  - Primerjalna tabela vrst transporta (stdio, SSE/HTTP, WebSocket)
  - Odpravljanje pogostih težav s povezavo
  - Najboljše varnostne prakse za konfiguracijo gostitelja

- **13-mcp-inspector/README.md**: Nov vodnik za odpravljanje napak z MCP Inspectorjem
  - Načini namestitve (npx, globalni npm, iz izvorne kode)
  - Povezovanje s strežniki prek stdio in HTTP/SSE
  - Preizkušanje potekov dela z orodji, viri in pozivi
  - Integracija MCP Inspectorja z VS Code
  - Pogosti scenariji odpravljanja napak z rešitvami

**Modul 04 – Praktična izvedba**
- **pagination/README.md**: Nov vodnik za izvedbo paginacije
  - Vzorci paginacije na podlagi kazalca v Pythonu, TypeScriptu in Javi
  - Upravljanje paginacije na strani odjemalca
  - Strategije zasnove kazalcev (neprosojni ali strukturirani)
  - Priporočila za optimizacijo zmogljivosti

**Modul 05 – Napredne teme**
- **mcp-protocol-features/README.md**: Nov poglobljen pregled funkcij protokola
  - Izvedba obvestil o napredku
  - Vzorci preklica zahtev
  - Predloge virov z vzorci URI
  - Upravljanje življenjskega cikla strežnika
  - Nadzor ravni beleženja
  - Vzorci obravnave napak s kodami JSON-RPC

#### Popravki krmarjenja (Posodobljenih več kot 24 datotek)

**Glavne datoteke README modulov**
 Zdaj vsebujejo povezavi do prve lekcije IN naslednjega modula

**Podrejene datoteke 02-Security**
- Vseh 5 dodatnih varnostnih dokumentov zdaj vsebuje krmarjenje »Kaj sledi«:

**Datoteke 09-CaseStudy**
- Vse datoteke s študijami primerov zdaj vsebujejo zaporedno krmarjenje:

**Laboratorijske vaje 10-StreamliningAI**
Razdelku »Kaj sledi« sta bila dodana pregled modula 10 in modul 11

#### Popravki kode in vsebine

**Posodobitve SDK-jev in odvisnosti**
Popravljena je bila prazna različica openai v `^4.95.0`
SDK je bil posodobljen z različice `^1.8.0` na `>=1.26.0`
Različice mcp so bile posodobljene na `>=1.26.0`

**Popravki kode**
Popravljen je bil neveljaven model `gpt-4o-mini` na `gpt-4.1-mini`

**Popravki vsebine**
Popravljena je bila nedelujoča povezava `READMEmd` → `README.md`, popravljen je bil naslov učnega načrta `Module 1-3` → `Module 0-3`, popravljena je bila pot, občutljiva na velikost črk
Odstranjena je bila poškodovana podvojena vsebina študije primera 5

**Izboljšave navodil za začetnike**
Za začetnike so bili dodani ustrezen uvod, učni cilji in predpogoji

#### Posodobitve učnega načrta

**Glavna datoteka README.md**
- Dodane so bile postavke 3.12 (Gostitelji MCP), 3.13 (MCP Inspector), 4.1 (Paginacija), 5.16 (Funkcije protokola) v tabelo učnega načrta

**Datoteke README modulov**
Na seznam lekcij sta bili dodani lekciji 12 in 13
Dodan je bil razdelek s praktičnimi vodniki in povezavo do paginacije
Dodani sta bili lekciji 5.15 (Transport po meri) in 5.16 (Funkcije protokola)

**study_guide.md**
- Posodobljen miselni zemljevid z vsemi novimi temami: nastavitev gostiteljev MCP, MCP Inspector, strategije paginacije, poglobljen pregled funkcij protokola

## 28. januar 2026

### Pregled skladnosti s specifikacijo MCP 2025-11-25

#### Razširitev temeljnih konceptov (01-CoreConcepts/)
- **Nova primitiva odjemalca – Roots**: Dodana je bila obsežna dokumentacija o primitivu odjemalca Roots, ki strežnikom omogoča razumevanje meja datotečnega sistema in dovoljenj za dostop
- **Opombe orodij**: Dodana je bila dokumentacija o opombah glede vedenja orodij (`readOnlyHint`, `destructiveHint`) za boljše odločitve pri izvajanju orodij
- **Klicanje orodij pri vzorčenju**: Dokumentacija za Sampling je bila posodobljena in vključuje `tools` ter `toolChoice` parametre za priklic orodij med zahtevami za vzorčenje, ki ga vodi model
- **Pridobivanje prek načina URL**: Dodana je bila dokumentacija o pridobivanju prek URL-jev za zunanje spletne interakcije, ki jih sproži strežnik
- **Opravila (Eksperimentalno)**: Dodan je nov razdelek z dokumentacijo eksperimentalne funkcije Tasks za ovojnice trajnega izvajanja in odloženo pridobivanje rezultatov
- **Podpora za ikone**: Zabeleženo je, da lahko orodja, viri, predloge virov in pozivi zdaj vključujejo ikone kot dodatne metapodatke

#### Posodobitve dokumentacije
- **README.md**: Dodana je referenca na različico MCP Specification 2025-11-25 in razlaga različic na podlagi datumov
- **study_guide.md**: Posodobljen je zemljevid učnega načrta, ki zdaj v razdelek Core Concepts vključuje Tasks in Tool Annotations; posodobljen je časovni žig dokumenta

#### Preverjanje skladnosti s specifikacijo
- **Različica protokola**: Preverjeno je, da se vse reference v dokumentaciji nanašajo na trenutno različico MCP Specification 2025-11-25
- **Usklajenost arhitekture**: Potrjena dvoslojna arhitektura (Podatkovni sloj + transportni sloj) natančnost dokumentacije
- **Dokumentacija gradnikov**: Preverjeni gradniki strežnika (Resources, Prompts, Tools) in gradniki odjemalca (Sampling, Elicitation, Logging, Roots)
- **Transportni mehanizmi**: Preverjena je točnost dokumentacije o transportih STDIO in Streamable HTTP
- **Varnostne smernice**: Potrjena je usklajenost s trenutno dokumentacijo MCP Security Best Practices

#### Dokumentirane ključne funkcije MCP 2025-11-25
- **Odkrivanje OpenID Connect**: Odkrivanje avtorizacijskega strežnika prek OIDC
- **Dokumenti metapodatkov ID-ja odjemalca OAuth**: Priporočeni mehanizem za registracijo odjemalcev
- **JSON Schema 2020-12**: Privzeti dialekt za definicije shem MCP
- **Sistem stopenj SDK**: Formalizirane zahteve za podporo funkcijam SDK in vzdrževanje
- **Struktura upravljanja**: Formalizirane delovne in interesne skupine v okviru upravljanja MCP

### Obsežna posodobitev varnostne dokumentacije (02-Security/)

#### Delavnica MCP Security Summit (Sherpa) Integracija
- **Nov praktični učni vir**: Dodana je obsežna integracija z virom [Delavnica MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) v celotni varnostni dokumentaciji
- **Pokritost poti odprave**: Dokumentiran je celoten potek med tabori od baznega tabora do vrha
- **Usklajenost z OWASP**: Vse varnostne smernice so zdaj povezane s tveganji iz vodnika OWASP MCP Azure Security Guide

#### Integracija z OWASP MCP Top 10
- **Nov razdelek**: V glavni README za Security je dodana tabela varnostnih tveganj OWASP MCP Top 10 z omilitvenimi ukrepi za Azure
- **Dokumentacija na podlagi tveganj**: Datoteka mcp-security-controls-2025.md je posodobljena z referencami na tveganja OWASP MCP za vsako varnostno področje
- **Referenčna arhitektura**: Dodana je povezava do referenčne arhitekture in vzorcev implementacije v OWASP MCP Azure Security Guide

#### Posodobljene varnostne datoteke
- **README.md**: Dodan je pregled delavnice Sherpa, tabela poti odprave, povzetek tveganj OWASP MCP Top 10 in razdelek o praktičnem usposabljanju
- **mcp-security-controls-2025.md**: Glava posodobljena na februar 2026, dodane reference na tveganja OWASP (MCP01-MCP08), odpravljena nedoslednost različic specifikacije
- **mcp-security-best-practices-2025.md**: Dodan razdelek z viri Sherpa in OWASP, posodobljen časovni žig
- **mcp-best-practices.md**: Dodan razdelek o praktičnem usposabljanju s povezavami Sherpa in OWASP
- **azure-content-safety-implementation.md**: Dodana referenca OWASP MCP06, uskladitev s taborom Sherpa 3 in razdelek z dodatnimi viri

#### Dodane povezave do novih virov
- [Delavnica MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Posamezne strani s tveganji OWASP MCP (MCP01-MCP10)

### Uskladitev celotnega učnega načrta z MCP Specification 2025-11-25

#### Modul 03 – Začetek
- **Dokumentacija SDK**: Go SDK je dodan na uradni seznam SDK-jev; vse reference na SDK-je so posodobljene za uskladitev z MCP Specification 2025-11-25
- **Pojasnilo transporta**: Opisi transportov STDIO in HTTP Streaming so posodobljeni z izrecnimi referencami na specifikacijo

#### Modul 04 – Praktična implementacija
- **Posodobitve SDK**: Dodan Go SDK; seznam SDK-jev posodobljen z referenco na različico specifikacije
- **Specifikacija avtorizacije**: Povezava do specifikacije MCP Authorization je posodobljena na trenutno različico 2025-11-25

#### Modul 05 – Napredne teme
- **Nove funkcije**: Dodana opomba o novih funkcijah MCP Specification 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Varnostni viri**: Dodane povezave do OWASP MCP Top 10 in delavnice Sherpa v dodatne reference

#### Modul 06 – Prispevki skupnosti
- **Seznam SDK-jev**: Dodana sta SDK-ja Swift in Rust; povezava do specifikacije posodobljena na različico 2025-11-25
- **Referenca na specifikacijo**: Povezava do MCP Specification je posodobljena na neposredni URL specifikacije

#### Modul 07 – Nauki iz zgodnje uporabe
- **Posodobitve virov**: Dodana povezava do MCP Specification 2025-11-25 in OWASP MCP Top 10 med dodatne vire

#### Modul 08 – Najboljše prakse
- **Različica specifikacije**: Referenca na MCP Specification je posodobljena na različico 2025-11-25
- **Varnostni viri**: OWASP MCP Top 10 in delavnica Sherpa sta dodana med dodatne reference

#### Modul 10 – Poenostavitev delovnih tokov umetne inteligence
- **Posodobitev značke**: Značka različice MCP je spremenjena z različice SDK (1.9.3) na različico specifikacije (2025-11-25)
- **Povezave do virov**: Povezava do MCP Specification je posodobljena; dodan OWASP MCP Top 10

#### Modul 11 – Praktične vaje za strežnik MCP
- **Referenca na specifikacijo**: Povezava do MCP Specification je posodobljena na različico 2025-11-25
- **Varnostni viri**: OWASP MCP Top 10 je dodan med uradne vire

## 18. december 2025

### Posodobitev varnostne dokumentacije – MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) – Posodobitev različice specifikacije
- **Posodobitev različice protokola**: Posodobljena referenca na najnovejšo MCP Specification 2025-11-25 (izdano 25. novembra 2025)
  - Vse reference na različice specifikacije so posodobljene z 2025-06-18 na 2025-11-25
  - Datumske reference dokumenta so posodobljene z 18. avgusta 2025 na 18. december 2025
  - Preverjeno je, da vsi URL-ji specifikacije vodijo do trenutne dokumentacije
- **Preverjanje vsebine**: Celovito preverjanje najboljših varnostnih praks glede na najnovejše standarde
  - **Microsoftove varnostne rešitve**: Preverjena sta aktualna terminologija in povezave za Prompt Shields (prej »zaznavanje tveganja vdora«), Azure Content Safety, Microsoft Entra ID in Azure Key Vault
  - **Varnost OAuth 2.1**: Potrjena je usklajenost z najnovejšimi najboljšimi varnostnimi praksami OAuth
  - **Standardi OWASP**: Preverjeno je, da so reference na OWASP Top 10 for LLMs še vedno aktualne
  - **Storitve Azure**: Preverjene so vse povezave do Microsoftove dokumentacije za Azure in najboljše prakse
- **Usklajenost s standardi**: Potrjeno je, da so vsi navedeni varnostni standardi aktualni
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Najboljše varnostne prakse OAuth 2.1
  - Varnostni okviri in okviri skladnosti Azure
- **Viri za implementacijo**: Preverjene so vse povezave in viri v vodnikih za implementacijo
  - Vzorci preverjanja pristnosti Azure API Management
  - Vodniki za integracijo Microsoft Entra ID
  - Upravljanje skrivnosti v Azure Key Vault
  - Cevovodi DevSecOps in rešitve za nadzor

### Zagotavljanje kakovosti dokumentacije
- **Skladnost s specifikacijo**: Zagotovljeno je, da so vse obvezne varnostne zahteve MCP (MUST/MUST NOT) usklajene z najnovejšo specifikacijo
- **Aktualnost virov**: Preverjene so vse zunanje povezave do Microsoftove dokumentacije, varnostnih standardov in vodnikov za implementacijo
- **Pokritost najboljših praks**: Potrjena je celovita pokritost preverjanja pristnosti, avtorizacije, groženj, značilnih za UI, varnosti dobavne verige in vzorcev za podjetja

## 6. oktober 2025

### Razširitev razdelka Začetek – napredna uporaba strežnika in preprosta avtentikacija

#### Napredna uporaba strežnika (03-GettingStarted/10-advanced)
- **Dodano novo poglavje**: Predstavljen je obsežen vodnik za napredno uporabo strežnikov MCP, ki zajema običajne in nizkonivojske arhitekture strežnikov.
  - **Običajni in nizkonivojski strežnik**: Podrobna primerjava in primeri kode v Pythonu in TypeScriptu za oba pristopa.
  - **Zasnova na podlagi obravnavalnikov**: Razlaga upravljanja orodij na podlagi obravnavalnikov/virov/in pozivov za prilagodljive ter razširljive implementacije strežnikov.
  - **Praktični vzorci**: Primeri iz resničnega sveta, v katerih so nizkonivojski vzorci strežnikov koristni za napredne funkcije in arhitekturo.

#### Preprosta avtentikacija (03-GettingStarted/11-simple-auth)
- **Dodano novo poglavje**: Vodnik po korakih za implementacijo preproste avtentikacije v strežnikih MCP.
  - **Koncepti avtentikacije**: Jasna razlaga razlike med avtentikacijo in avtorizacijo ter ravnanja s poverilnicami.
  - **Implementacija osnovne avtentikacije**: Vzorci avtentikacije na podlagi vmesne programske opreme v Pythonu (Starlette) in TypeScriptu (Express), s primeri kode.
  - **Prehod na napredno varnost**: Navodila za začetek s preprosto avtentikacijo in nadaljevanje z OAuth 2.1 ter RBAC, skupaj s sklici na napredne varnostne module.

Te dopolnitve ponujajo praktične, neposredno uporabne napotke za izdelavo zanesljivejših, varnejših in prilagodljivejših implementacij strežnikov MCP ter povezujejo temeljne koncepte z naprednimi produkcijskimi vzorci.

## 29. september 2025

### Praktične vaje za integracijo podatkovnih baz s strežnikom MCP – celovita praktična učna pot

#### 11-MCPServerHandsOnLabs – nov, celovit učni načrt za integracijo podatkovnih baz
- **Celovita učna pot s 13 vajami**: Dodano je celovito praktično učno gradivo za izdelavo produkcijsko pripravljenih strežnikov MCP z integracijo podatkovne baze PostgreSQL
  - **Implementacija iz resničnega sveta**: Primer uporabe analitike podjetja Zava Retail, ki prikazuje vzorce za poslovna okolja
  - **Strukturiran napredek pri učenju**:
    - **Vaje 00–03: Osnove** – Uvod, osnovna arhitektura, varnost in večnajemništvo, nastavitev okolja
    - **Vaje 04–06: Izdelava strežnika MCP** – Zasnova in shema podatkovne baze, implementacija strežnika MCP, razvoj orodij  
    - **Vaje 07–09: Napredne funkcije** – Integracija semantičnega iskanja, testiranje in razhroščevanje, integracija z VS Code
    - **Vaje 10–12: Produkcija in najboljše prakse** – Strategije uvajanja, nadzor in opazljivost, najboljše prakse in optimizacija
  - **Podjetniške tehnologije**: Orodje FastMCP, PostgreSQL s pgvector, vdelave Azure OpenAI, Azure Container Apps, Application Insights
  - **Napredne funkcije**: Varnost na ravni vrstic (RLS), semantično iskanje, dostop do podatkov za več najemnikov, vektorske vdelave, spremljanje v realnem času

#### Poenotenje terminologije – pretvorba modulov v vaje
- **Celovita posodobitev dokumentacije**: Vse datoteke README v 11-MCPServerHandsOnLabs so bile sistematično posodobljene, tako da uporabljajo izraz »vaja« namesto »modul«
  - **Naslovi razdelkov**: Vseh 13 vaj ima posodobljen naslov »Kaj zajema ta modul« v »Kaj zajema ta vaja«
  - **Opis vsebine**: V dokumentaciji je besedilo »Ta modul zagotavlja ...« povsod spremenjeno v »Ta vaja zagotavlja ...«
  - **Cilji učenja**: »Ob koncu tega modula ...« je spremenjeno v »Ob koncu te vaje ...« 
  - **Navigacijske povezave**: V sklicih in navigaciji so vse omembe »Modul XX:« zamenjane z »Vaja XX:«
  - **Spremljanje dokončanja**: »Po dokončanju tega modula ...« je spremenjeno v »Po dokončanju te vaje ...«
  - **Ohranjanje tehničnih referenc**: Ohranjene so reference na module Python v konfiguracijskih datotekah (npr. `"module": "mcp_server.main"`)

#### Izboljšava učnega priročnika (study_guide.md)
- **Vizualni zemljevid učnega načrta**: Dodan je nov razdelek »11. Vaje za integracijo podatkovnih baz« s celovitim vizualnim prikazom strukture vaj
- **Struktura repozitorija**: Posodobljena je z desetih na enajst glavnih razdelkov, vključno s podrobnim opisom 11-MCPServerHandsOnLabs
- **Usmeritve za učno pot**: Izboljšana so navigacijska navodila, ki zdaj zajemajo razdelke 00–11
- **Pokritost tehnologij**: Dodane so podrobnosti o integraciji FastMCP, PostgreSQL in storitev Azure
- **Učni izidi**: Poudarjeni so razvoj strežnikov, pripravljenih za produkcijo, vzorci integracije podatkovnih baz in varnost za podjetja

#### Izboljšava strukture glavne datoteke README
- **Terminologija na podlagi vaj**: Glavna datoteka README.md v 11-MCPServerHandsOnLabs je posodobljena tako, da dosledno uporablja strukturo »vaja«
- **Organizacija učne poti**: Jasen napredek od temeljnih konceptov prek napredne implementacije do uvajanja v produkcijo
- **Osredotočenost na resnični svet**: Poudarek na praktičnem učenju z vzorci in tehnologijami za poslovna okolja

### Izboljšave kakovosti in doslednosti dokumentacije
- **Poudarek na praktičnem učenju**: V dokumentaciji je okrepljen praktični pristop, ki temelji na vajah
- **Poudarek na vzorcih za podjetja**: Izpostavljene so implementacije, pripravljene za produkcijo, in varnostni vidiki za podjetja
- **Integracija tehnologij**: Celovita pokritost sodobnih storitev Azure in vzorcev integracije UI
- **Napredek pri učenju**: Jasna, strukturirana pot od osnovnih konceptov do uvajanja v produkcijo

## 26. september 2025

### Izboljšava študij primerov – integracija z registrom GitHub MCP

#### Študije primerov (09-CaseStudy/) – Poudarek na razvoju ekosistema
- **README.md**: Obsežna razširitev s celovito študijo primera registra GitHub MCP
  - **Študija primera registra GitHub MCP**: Nova celovita študija primera, ki obravnava zagon registra MCP GitHub septembra 2025
    - **Analiza težave**: Podrobna analiza izzivov pri razdrobljenem odkrivanju in uvajanju strežnikov MCP
    - **Arhitektura rešitve**: GitHubov pristop s centraliziranim registrom in namestitvijo v VS Code z enim klikom
    - **Poslovni učinek**: Merljive izboljšave pri uvajanju razvijalcev in produktivnosti
    - **Strateška vrednost**: Poudarek na modularnem uvajanju agentov in interoperabilnosti med orodji
    - **Razvoj ekosistema**: Pozicioniranje kot temeljne platforme za agentsko integracijo
  - **Izboljšana struktura študij primerov**: Vseh sedem študij primerov je posodobljenih z doslednim oblikovanjem in celovitimi opisi
    - Azure AI Travel Agents: poudarek na orkestraciji več agentov
    - Integracija Azure DevOps: poudarek na avtomatizaciji delovnih tokov
    - Pridobivanje dokumentacije v realnem času: implementacija odjemalca konzole Python
    - Generator interaktivnega učnega načrta: pogovorna spletna aplikacija Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Celovit zaključek**: Preoblikovan razdelek z zaključkom, ki izpostavlja sedem študij primerov, ki zajemajo več razsežnosti implementacije MCP
    - Integracija v podjetjih, orkestracija več agentov, produktivnost razvijalcev
    - Razvoj ekosistema, kategorizacija izobraževalnih aplikacij
    - Izboljšani vpogledi v arhitekturne vzorce, strategije implementacije in najboljše prakse
    - Poudarek na MCP kot zrelem protokolu, pripravljenem za produkcijsko rabo

#### Posodobitve študijskega vodnika (study_guide.md)
- **Vizualni zemljevid učnega načrta**: Posodobljen miselni vzorec, ki vključuje GitHub MCP Registry v razdelek Študije primerov
- **Opis študij primerov**: Splošni opisi so bili nadgrajeni s podrobnimi razčlenitvami sedmih celovitih študij primerov
- **Struktura repozitorija**: Posodobljen razdelek 10, ki odraža celovit pregled študij primerov s podrobnostmi o posameznih implementacijah
- **Vključitev dnevnika sprememb**: Dodan je bil zapis z dne 26. septembra 2025, ki dokumentira dodatek GitHub MCP Registry in izboljšave študij primerov
- **Posodobitve datumov**: Posodobljen časovni žig v nogi, ki odraža najnovejšo revizijo (26. september 2025)

### Izboljšave kakovosti dokumentacije
- **Izboljšanje doslednosti**: Poenoteno oblikovanje in struktura študij primerov v vseh sedmih primerih
- **Celovita pokritost**: Študije primerov zdaj zajemajo scenarije za podjetja, produktivnost razvijalcev in razvoj ekosistema
- **Strateško pozicioniranje**: Večji poudarek na MCP kot temeljni platformi za uvajanje agentnih sistemov
- **Vključevanje virov**: Posodobljeni dodatni viri zdaj vključujejo povezavo do GitHub MCP Registry

## 15. september 2025

### Razširitev naprednih tem – prilagojeni prenosi in inženiring konteksta

#### Prilagojeni prenosi MCP (05-AdvancedTopics/mcp-transport/) - Nov napredni vodnik za implementacijo
- **README.md**: Celovit vodnik za implementacijo prilagojenih mehanizmov prenosa MCP
  - **Prenos prek Azure Event Grid**: Celovita implementacija brezstrežniškega prenosa, ki temelji na dogodkih
    - C#, primeri v TypeScriptu in Pythonu z integracijo storitve Azure Functions
    - Arhitekturni vzorci, ki temeljijo na dogodkih, za razširljive rešitve MCP
    - Sprejemniki spletnih kavljev in obravnava sporočil na podlagi potisnega načina
  - **Prenos prek Azure Event Hubs**: Implementacija pretočnega prenosa z visoko prepustnostjo
    - Zmožnosti pretočnega prenosa v realnem času za scenarije z nizko zakasnitvijo
    - Strategije particioniranja in upravljanje kontrolnih točk
    - Paketno združevanje sporočil in optimizacija zmogljivosti
  - **Vzorci integracije v podjetjih**: Produkcijsko pripravljeni arhitekturni primeri
    - Porazdeljena obdelava MCP v več instancah Azure Functions
    - Hibridne arhitekture prenosa, ki združujejo več vrst prenosa
    - Trajnost sporočil, zanesljivost in strategije obravnave napak
  - **Varnost in spremljanje**: Integracija Azure Key Vault in vzorci opazljivosti
    - Preverjanje pristnosti z upravljano identiteto in dostop z najmanjšimi potrebnimi pravicami
    - Telemetrija Application Insights in spremljanje zmogljivosti
    - Vzorci odklopnikov in odpornosti na napake
  - **Ogrodja za testiranje**: Celovite strategije testiranja prilagojenih prenosov
    - Testiranje enot z nadomestki in ogrodji za posnemanje
    - Integracijsko testiranje z Azure Test Containers
    - Vidiki testiranja zmogljivosti in obremenitve

#### Inženiring konteksta (05-AdvancedTopics/mcp-contextengineering/) - Nastajajoča disciplina na področju umetne inteligence
- **README.md**: Celovit pregled inženiringa konteksta kot nastajajočega področja
  - **Temeljna načela**: Celovita souporaba konteksta, zavedanje pri odločanju o dejanjih in upravljanje kontekstnega okna
  - **Usklajenost s protokolom MCP**: Kako zasnova MCP rešuje izzive inženiringa konteksta
    - Omejitve kontekstnega okna in strategije postopnega nalaganja
    - Določanje relevantnosti in dinamično pridobivanje konteksta
    - Večmodalna obravnava konteksta in varnostni vidiki
  - **Pristopi k implementaciji**: Enonitne arhitekture v primerjavi z večagentskimi arhitekturami
    - Tehnike razdeljevanja konteksta na dele in določanja prednosti
    - Strategije postopnega nalaganja in stiskanja konteksta
    - Večplastni pristopi h kontekstu in optimizacija pridobivanja
  - **Ogrodje za merjenje**: Nastajajoče metrike za ocenjevanje učinkovitosti konteksta
    - Učinkovitost vnosa, zmogljivost, kakovost in uporabniška izkušnja
    - Eksperimentalni pristopi k optimizaciji konteksta
    - Analiza napak in metodologije izboljševanja

#### Posodobitve navigacije po učnem načrtu (README.md)
- **Izboljšana struktura modulov**: Posodobljena tabela učnega načrta, ki vključuje nove napredne teme
  - Dodana tema inženiringa konteksta (5.14) in prilagojenih prenosov (5.15) vnosi
  - Poenoteno oblikovanje in navigacijske povezave v vseh modulih
  - Posodobljeni opisi, ki odražajo trenutni obseg vsebine

### Izboljšave strukture imenikov
- **Standardizacija poimenovanja**: Preimenovanje »mcp transport« v »mcp-transport« zaradi doslednosti z drugimi mapami naprednih tem
- **Organizacija vsebine**: Vse mape v 05-AdvancedTopics zdaj upoštevajo enoten vzorec poimenovanja (mcp-[topic])

### Izboljšave kakovosti dokumentacije
- **Usklajenost s specifikacijo MCP**: Vsa nova vsebina se sklicuje na trenutno specifikacijo MCP 2025-06-18
- **Primeri v več jezikih**: Celoviti primeri kode v jezikih C#, TypeScript in Python
- **Osredotočenost na podjetja**: Produkcijsko pripravljeni vzorci in integracija z oblakom Azure v celotni vsebini
- **Vizualna dokumentacija**: Diagrami Mermaid za vizualizacijo arhitekture in poteka

## 18. avgust 2025

### Celovita posodobitev dokumentacije – standardi MCP 2025-06-18

#### Najboljše varnostne prakse MCP (02-Security/) - Popolna posodobitev
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Celovita predelava, usklajena s specifikacijo MCP 2025-06-18
  - **Obvezne zahteve**: Dodane izrecne zahteve MUST/in MUST NOT iz uradne specifikacije z jasnimi vizualnimi oznakami
  - **12 temeljnih varnostnih praks**: Seznam s 15 postavkami je bil preoblikovan v celovita varnostna področja
    - Varnost žetonov in preverjanje pristnosti z integracijo zunanjega ponudnika identitete
    - Upravljanje sej in varnost prenosa s kriptografskimi zahtevami
    - Zaščita pred grožnjami, specifičnimi za umetno inteligenco, z integracijo Microsoft Prompt Shields
    - Nadzor dostopa in dovoljenja po načelu najmanjših potrebnih pravic
    - Varnost vsebine in spremljanje z integracijo Azure Content Safety
    - Varnost dobavne verige s celovitim preverjanjem komponent
    - Varnost OAuth in preprečevanje težave zmedenca pri posredovanju z implementacijo PKCE
    - Odzivanje na incidente in obnovitev z avtomatiziranimi zmožnostmi
    - Skladnost in upravljanje z uskladitvijo z regulativnimi zahtevami
    - Napredni varnostni nadzor z arhitekturo ničelnega zaupanja
    - Integracija z Microsoftovim varnostnim ekosistemom s celovitimi rešitvami
    - Nenehen razvoj varnosti s prilagodljivimi praksami
  - **Microsoftove varnostne rešitve**: Izboljšana navodila za integracijo Prompt Shields, Azure Content Safety, Entra ID in GitHub Advanced Security
  - **Viri za implementacijo**: Celovite povezave do virov, razvrščene po uradni dokumentaciji MCP, Microsoftovih varnostnih rešitvah, varnostnih standardih in vodnikih za implementacijo

#### Napredni varnostni nadzor (02-Security/) - Implementacija v podjetjih
- **MCP-SECURITY-CONTROLS-2025.md**: Celovita prenova z varnostnim ogrodjem za podjetja
  - **9 celovitih varnostnih področij**: Razširitev osnovnih kontrol v podrobno ogrodje za podjetja
    - Napredno preverjanje pristnosti in avtorizacija z integracijo Microsoft Entra ID
    - Varnost žetonov in nadzor za preprečevanje posredovanja z obsežnim preverjanjem
    - Varnostni nadzor sej s preprečevanjem ugrabitve
    - Varnostni nadzor, specifičen za umetno inteligenco, s preprečevanjem vbrizgavanja pozivov in zastrupljanja orodij
    - Preprečevanje napadov zmedenega posrednika z varnostjo posrednika OAuth
    - Varnost izvajanja orodij z uporabo peskovnika in izolacije
    - Varnostni nadzor dobavne verige s preverjanjem odvisnosti
    - Nadzorni in zaznavni ukrepi z integracijo SIEM
    - Odzivanje na incidente in obnovitev z avtomatiziranimi zmožnostmi
  - **Primeri implementacije**: Dodani podrobni konfiguracijski bloki YAML in primeri kode
  - **Integracija Microsoftovih rešitev**: Celovit pregled varnostnih storitev Azure, GitHub Advanced Security in upravljanja identitet v podjetjih

#### Varnost naprednih tem (05-AdvancedTopics/mcp-security/) - Implementacija, pripravljena za produkcijsko rabo
- **README.md**: Celovita predelava za implementacijo varnosti v podjetjih
  - **Usklajenost z aktualno specifikacijo**: Posodobljeno na specifikacijo MCP 2025-06-18 z obveznimi varnostnimi zahtevami
  - **Izboljšano preverjanje pristnosti**: Integracija Microsoft Entra ID s celovitimi primeri za .NET in Java Spring Security
  - **Integracija varnosti umetne inteligence**: Implementacija Microsoft Prompt Shields in Azure Content Safety s podrobnimi primeri v Pythonu
  - **Napredno blaženje groženj**: Celoviti primeri implementacije za
    - preprečevanje napadov zmedenega posrednika s PKCE in preverjanjem soglasja uporabnika
    - preprečevanje posredovanja žetonov s preverjanjem ciljne publike in varnim upravljanjem žetonov
    - preprečevanje ugrabitve sej s kriptografsko vezavo in vedenjsko analizo
  - **Varnostna integracija za podjetja**: Spremljanje Azure Application Insights, cevovodi za zaznavanje groženj in varnost dobavne verige
  - **Kontrolni seznam za implementacijo**: Jasno ločevanje obveznih in priporočenih varnostnih kontrol ter prednosti Microsoftovega varnostnega ekosistema

### Kakovost dokumentacije in usklajenost s standardi
- **Sklici na specifikacije**: Vsi sklici so bili posodobljeni na trenutno specifikacijo MCP 2025-06-18
- **Microsoftov varnostni ekosistem**: Izboljšana navodila za integracijo v celotni varnostni dokumentaciji
- **Praktična implementacija**: Dodani so bili podrobni primeri kode v jezikih .NET, Java in Python z vzorci za podjetja
- **Organizacija virov**: Celovita kategorizacija uradne dokumentacije, varnostnih standardov in vodnikov za implementacijo
- **Vizualni označevalniki**: Jasno označevanje obveznih zahtev in priporočenih praks


#### Temeljni koncepti (01-CoreConcepts/) - Celovita posodobitev
- **Posodobitev različice protokola**: Posodobljeno tako, da se sklicuje na trenutno specifikacijo MCP 2025-06-18 z različicami, označenimi z datumom (oblika LLLL-MM-DD)
- **Izpopolnitev arhitekture**: Izboljšani opisi gostiteljev, odjemalcev in strežnikov, ki odražajo aktualne arhitekturne vzorce MCP
  - Gostitelji so zdaj jasno opredeljeni kot aplikacije umetne inteligence, ki usklajujejo več povezav z odjemalci MCP
  - Odjemalci so opisani kot povezovalniki protokola, ki vzdržujejo razmerja ena proti ena s strežniki
  - Strežniki so dopolnjeni s scenariji lokalne in oddaljene uvedbe
- **Prestrukturiranje primitivov**: Celovita prenova primitivov strežnika in odjemalca
  - Primitivi strežnika: viri (viri podatkov), pozivi (predloge), orodja (izvedljive funkcije) s podrobnimi razlagami in primeri
  - Primitivi odjemalca: vzorčenje (dopolnjevanja LLM), pridobivanje podatkov (vnos uporabnika), beleženje (razhroščevanje/spremljanje)
  - Posodobljeno z aktualnimi vzorci odkrivanja (`*/list`), pridobivanja (`*/get`)in izvajanja (`*/call`) metod
- **Arhitektura protokola**: Predstavljen je bil dvoslojni arhitekturni model
  - Podatkovni sloj: osnova JSON-RPC 2.0 z upravljanjem življenjskega cikla in primitivi
  - Transportni sloj: STDIO (lokalni) in Streamable HTTP s SSE (oddaljeni) mehanizmi prenosa
- **Varnostno ogrodje**: Celovita varnostna načela, vključno z izrecnim soglasjem uporabnika, zaščito zasebnosti podatkov, varnostjo izvajanja orodij in varnostjo transportnega sloja
- **Komunikacijski vzorci**: Posodobljena so bila sporočila protokola, ki prikazujejo poteke inicializacije, odkrivanja, izvajanja in obveščanja
- **Primeri kode**: Osveženi večjezični primeri (.NET, Java, Python, JavaScript) za uskladitev z aktualnimi vzorci SDK-ja MCP

#### Varnost (02-Security/) - Celovita varnostna prenova  
- **Usklajenost s standardi**: Popolna usklajenost z varnostnimi zahtevami specifikacije MCP 2025-06-18
- **Razvoj preverjanja pristnosti**: Dokumentiran razvoj od strežnikov OAuth po meri do posredovanja zunanjemu ponudniku identitete (Microsoft Entra ID)
- **Analiza groženj, specifičnih za umetno inteligenco**: Razširjena obravnava sodobnih napadalnih vektorjev umetne inteligence
  - Podrobni scenariji napadov z vbrizgavanjem pozivov s primeri iz resničnega sveta
  - Mehanizmi zastrupljanja orodij in vzorci napadov »rug pull«
  - Napadi z zastrupljanjem kontekstnega okna in zmedo modela
- **Microsoftove varnostne rešitve za umetno inteligenco**: Celovit pregled Microsoftovega varnostnega ekosistema
  - AI Prompt Shields z naprednim zaznavanjem, izpostavljanjem in tehnikami ločil
  - Vzorci integracije Azure Content Safety
  - GitHub Advanced Security za zaščito dobavne verige
- **Napredno blaženje groženj**: Podrobni varnostni nadzorni ukrepi za
  - ugrabitev sej s scenariji napadov, značilnimi za MCP, in zahtevami za kriptografske ID-je sej
  - težave zmedenega posrednika v scenarijih posrednikov MCP z izrecnimi zahtevami glede soglasja
  - ranljivosti zaradi posredovanja žetonov z obveznimi kontrolami preverjanja
- **Varnost dobavne verige**: Razširjena pokritost dobavne verige umetne inteligence, vključno s temeljnimi modeli, storitvami vdelav, ponudniki konteksta in API-ji tretjih oseb
- **Temeljna varnost**: Izboljšana integracija z varnostnimi vzorci za podjetja, vključno z arhitekturo ničelnega zaupanja in Microsoftovim varnostnim ekosistemom
- **Organizacija virov**: Celovite povezave do virov, razvrščene po vrsti (Uradna dokumentacija, standardi, raziskave, Microsoftove rešitve, vodniki za implementacijo)

### Izboljšave kakovosti dokumentacije
- **Strukturirani učni cilji**: Izboljšani učni cilji z določenimi, izvedljivimi rezultati 
- **Navzkrižne reference**: Dodane povezave med sorodnimi temami o varnosti in temeljnih konceptih
- **Aktualne informacije**: Vsi datumi in povezave do specifikacij so bili posodobljeni v skladu z veljavnimi standardi
- **Navodila za implementacijo**: V oba razdelka so bila dodana konkretna, izvedljiva navodila za implementacijo

## 16. julij 2025

### Izboljšave datoteke README in navigacije
- Navigacija po učnem načrtu v datoteki README.md je bila v celoti prenovljena
- Zamenjane so bile `<details>` oznake z dostopnejšo obliko, ki temelji na tabeli
- Ustvarjene so bile alternativne možnosti postavitve v novi mapi »alternative_layouts«
- Dodani so primeri navigacije v obliki kartic, zavihkov in harmonike
- Posodobljen je razdelek o strukturi repozitorija, da vključuje vse najnovejše datoteke
- Razdelek »Kako uporabljati ta učni načrt« je bil izboljšan z jasnimi priporočili
- Povezave do specifikacije MCP so bile posodobljene na pravilne URL-je
- Dodano je bilo poglavje o inženiringu konteksta (5.14) v strukturo učnega načrta

### Posodobitve študijskega vodnika
- Študijski vodnik je bil v celoti prenovljen, da ustreza trenutni strukturi repozitorija
- Dodana so bila nova razdelka o odjemalcih in orodjih MCP ter priljubljenih strežnikih MCP
- Vizualni zemljevid učnega načrta je bil posodobljen, da natančno prikazuje vse teme
- Opisi naprednih tem so bili razširjeni, da zajemajo vsa specializirana področja
- Razdelek Študije primerov je bil posodobljen, da odraža dejanske primere
- Dodan je bil ta celovit dnevnik sprememb

### Prispevki skupnosti (06-CommunityContributions/)
- Dodane so bile podrobne informacije o strežnikih MCP za ustvarjanje slik
- Dodano je bilo obsežno poglavje o uporabi Claude v VSCode
- Dodana so bila navodila za namestitev in uporabo terminalskega odjemalca Cline
- Razdelek o odjemalcih MCP je bil posodobljen, da vključuje vse priljubljene možnosti odjemalcev
- Primeri prispevkov so bili izboljšani z natančnejšimi vzorci kode

### Napredne teme (05-AdvancedTopics/)
- Vse mape s specializiranimi temami so bile organizirane z enotnim poimenovanjem
- Dodana so bila gradiva in primeri o inženiringu konteksta
- Dodana je bila dokumentacija o integraciji agentov Foundry
- Izboljšana je bila dokumentacija o varnostni integraciji Entra ID

## 11. junij 2025

### Začetna izdelava
- Izdana je bila prva različica učnega načrta MCP za začetnike
- Ustvarjena je bila osnovna struktura za vseh 10 glavnih razdelkov
- Dodana je bila vizualna karta učnega načrta za navigacijo
- Dodani so bili začetni vzorčni projekti v več programskih jezikih

### Začetek (03-GettingStarted/)
- Ustvarjeni so bili primeri prve implementacije strežnika
- Dodana so bila navodila za razvoj odjemalca
- Vključena so bila navodila za integracijo odjemalca LLM
- Dodana je bila dokumentacija za integracijo z VS Code
- Implementirani so bili dogodki, poslani s strežnika (SSE) primeri strežnikov

### Osnovni koncepti (01-CoreConcepts/)
- Dodana je bila podrobna razlaga arhitekture odjemalec-strežnik
- Ustvarjena je bila dokumentacija o ključnih komponentah protokola
- Dokumentirani so bili vzorci sporočanja v MCP

## 23. maj 2025

### Struktura repozitorija
- Repozitorij je bil inicializiran z osnovno strukturo map
- Ustvarjene so bile datoteke README za vsak glavni razdelek
- Vzpostavljena je bila infrastruktura za prevajanje
- Dodana so bila slikovna gradiva in diagrami

### Dokumentacija
- Ustvarjena je bila začetna datoteka README.md s pregledom učnega načrta
- Dodano CODE_OF_CONDUCT.md in SECURITY.md
- Datoteka SUPPORT.md je bila pripravljena z navodili za pridobitev pomoči
- Ustvarjena je bila predhodna struktura študijskega vodnika

## 15. april 2025

### Načrtovanje in ogrodje
- Začetno načrtovanje učnega načrta MCP za začetnike
- Opredeljeni so bili učni cilji in ciljna publika
- Orisana je bila 10-delna struktura učnega načrta
- Razvit je bil konceptualni okvir za primere in študije primerov
- Ustvarjeni so bili začetni prototipni primeri za ključne koncepte

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->