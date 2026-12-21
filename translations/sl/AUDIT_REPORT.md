# Revizija preverjanja učnega načrta MCP

> **Zgodovinsko izhodišče, 2. december 2026:** To delno poročilo ohranja
> izvirne posnetke revizije in vzorčne rezultate; ne gre za poročilo o trenutnem stanju migracije
> ali varnostno potrdilo. Glejte
> [poročilo o odpravi pomanjkljivosti](./REMEDIATION_REPORT.md) za nadaljnje spremembe, trenutno
> pokritost preverjanja in preostale ovire. To spremljevalno poročilo bo
> posredovano ločeno v [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> njegova relativna povezava bo delovala, ko bo ta PR združen.
>
> **Popravek, 3. december 2026:** Pri pregledu, ki ga je opravila usklajevalna revizija, je bilo ugotovljeno, da
> je dejansko stanje vsakega zapisa pokazalo, da sta oba izvoza z 185 zapisi vsebovala
> **184 odprtih opozoril** (21 kritičnih, 45 visokih, 96 srednjih, 22 nizkih) in eno srednje
> opozorilo, ki je bilo odpravljeno že 23. oktobra, pred to revizijo. Neodvisna
> stranska poizvedba je potrdila ta stanja. Pasica za 184 opozoril je bila
> pravilna; 185 vrnjenih zapisov ni pomenilo 185 odprtih opozoril. Nobeno odprto opozorilo
> ni pripisano predlaganim popravkom. Spodnje izvorno število je ohranjeno
> kot zgodovinsko poročanje in ne kot popravljeno število trenutnega stanja; glejte
> [poročilo o odpravi pomanjkljivosti](./REMEDIATION_REPORT.md) za končno uskladitev.
> Zavrnjena opozorila Dependabota
> odprta opozorila code-scanning in varnostni nasveti za repozitorij so vsi vrnili
> nič; ta števila ne dokazujejo pokritosti pregledovalnika. Pregledovanje skrivnosti
> je vrnilo HTTP 404, varnostne nastavitve pa HTTP 403/404, zato so ta
> še vedno **NEPREVERJENA**. Popravki v odprtih PR-jih ne pomenijo, da so bila odprta opozorila odpravljena.

## Povzetek za vodstvo

**Stanje: delno; ne gre za varnostno potrdilo.** Ta revizija se je začela z
`main` ob `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. decembra 2026,
2026. Samodejno prevedeni prevodi in prevedene slike so bili izključeni.
Opisi popravkov se nanašajo na pripravljene zahtevke za združitev, ne pa na spremembe, ki so že bile
združene v `main`.

Trenutna specifikacija je še vedno **2026-07-28**. Več preizkušenih primerov
uporablja to revizijo; osem preizkušenih strežnikov JavaScript/TypeScript se še vedno pogaja o
2025-11-25. To so primeri podedovane združljivosti, ne implementacije trenutnega protokola.
Both paginated GitHub snapshots contain 185 open Dependabot alerts

Oba ostranačena posnetka GitHuba vsebujeta **185 odprtih opozoril Dependabota**.
Nobeno opozorilo ni bilo zavrnjeno, noben zahtevek za združitev ni bil združen in nobena skrivnost ni bila
zamenjana. Pregledovanje skrivnosti ni bilo dostopno; prazen odgovor za opozorila code-scanning
ne dokazuje, da CodeQL pokriva repozitorij.

| Resnost | Aktivna pred | Aktivna po | Lokalno na novo zunaj prvotnega razpona | Že odpravljeno v pregledani glavni veji | Še vedno prizadeto ali lokalno ni nadgrajeno |
|---|---:|---:|---:|---:|---:|
| Kritična | 21 | 21 | 4 | 2 | 15 |
| Visoka | 45 | 45 | 36 | 0 | 9 |
| Srednja | 97 | 97 | 89 | 1 | 7 |
| Nizka | 22 | 22 | 20 | 0 | 2 |
| Skupaj | 185 | 185 | 149 | 3 | 33 |

To so **števila posameznih primerov opozoril**, in ne edinstvene ranljivosti. Lokalne
primerjave razponov niso odprave v GitHubu, novo celovito pregledovanje varnostnih nasvetov
ali dokaz izkoristljivosti. Števila v GitHubu ostanejo nespremenjena, dokler
vzdrževalci ne združijo ustreznih sprememb in GitHub znova ne izračuna opozoril.

Omejeno dostopno spremljevalno poročilo vsebuje register opozoril s 185 vrsticami, izvirne
in končne primerjave različic, identifikatorje varnostnih nasvetov, skupine popravkov, posamezne
ovire in celoten popis. Surovi izvozi preverjenih opozoril in
redigirani kandidati, zaznani pri pregledovanju skrivnosti, namenoma niso **objavljeni v tem
javnem repozitoriju**, v skladu z dokumentom [SECURITY.md](./SECURITY.md).
Spremljevalno poročilo in dokazi ukazov so shranjeni skupaj z revizijsko sejo.

## Izhodišče

Uradni viri so bili preverjeni **2. 12. 2026 UTC**. Različica paketa ni
različica protokola, objava izdaje pa ne dokazuje, da se vzorec uspešno zgradi.

| Komponenta | Najnovejša opažena stabilna različica | Vir in opredelitev |
|---|---|---|
| Specifikacija MCP | 2026-07-28 | [specifikacija](https://modelcontextprotocol.io/specification), [izdaja](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Celotna ostraničena zgodovina izdaj ni vsebovala novejše izdaje ali kandidata za izdajo; 2026-07-28-RC je pred končno izdajo. |
| Python `mcp` | 2.3.0 | [Uradna izdaja](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 ali novejši. |
| Razdeljeni SDK TypeScript | 2.4.0 | [Uradna izdaja](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core in server-legacy so ločeni paketi. Izdaja adapterja Node je 2.1.2. |
| Monolitni TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Uradna izdaja](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Ne nameščajte neobstoječega monolitnega SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Uradna izdaja](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Izvajanje med izvajanjem tukaj ostaja nepreverjeno. |
| Java SDK | 2.2.0 | [Uradna izdaja](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Uradna izdaja](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI in osnovni Java SDK imata različni številki različice. |
| Rust `rmcp` | 3.12.1 | [Uradna izdaja](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Ni prisotno | V pregledanih angleških modulih ni bilo najdenih sledenih manifestov odvisnosti Go. |
| MCP Inspector | Izdaja 2.17.0 | [Uradna izdaja](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Konfigurirano zrcalo npm je poročalo o 2.16.0; enakost objav in izvajanje Inspector 2.17.0 sta **NEPREVERJENA**. |
| Avtorizacija | 2026-07-28 | [Uradne zahteve glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Dobre varnostne prakse | 2026-07-28 | [Uradne varnostne smernice](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Register opozoril

Omejeno dostopen register vsebuje po eno vrstico za vsako aktivno opozorilo, vključno z virom,
številko, GHSA/CVE, resnostjo in navedeno oceno CVSS, paketom, ekosistemom, manifestom,
modulom, prizadetim razponom, popravljeno različico, razmerjem in obsegom odvisnosti,
PR-jem Dependabota, starostjo v dnevih UTC, izhodiščnimi in končnimi različicami ter stanjem.
Manjkajoča polja so označena kot **NEPREVERJENA**, in niso bila sklepana.

Izvoz vključuje vse strani odprtih in zavrnjenih opozoril Dependabota, odprta
opozorila code-scanning in varnostne nasvete za repozitorij. Oba posnetka sta vrnila:

| Vir | Opaženi rezultat |
|---|---|
| Odprta opozorila Dependabota | 185: 179 npm, 2 pip, 4 Rust |
| Zavrnjena opozorila Dependabota | 0 |
| Odprta opozorila code-scanning | 0; omogočenost pregledovalnika in pokritost jezikov nista preverjeni |
| Odprta opozorila pregledovanja skrivnosti | **NEPREVERJENO: HTTP 404**, onemogočeno ali nedostopno |
| Varnostni nasveti za repozitorij | 0 |
| Odprti PR-ji Dependabota | 0; ni PR-jev Dependabota za pregled ali združitev |

Tri aktivna opozorila so zastarela glede na pregledane `main` datoteke zaklepa. V
omejeno dostopnem dodatku so navedeni natančni dokazi in priporočena ponovna izračunava pred morebitno
zavrnitvijo. Zasluge za te popravke niso pripisane `inaccurate` tem opozorilom.
Preostale nerešene skupine imajo določeno vlogo lastnika, izrecno oviro in
začasni ukrep; repozitorij ni določil posameznega lastnika.

### Pripravljeni zahtevki za združitev

| Obseg | Zahtevek za združitev | Število na novo obravnavanih primerov prvotnih opozoril | Omejitve |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Vseh 12 preizkusov avtentikacije je uspešnih; to ne pomeni, da je npm-audit brez opozoril. |
| Modul 03 npm in kalkulatorji | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dva nadomestna ukaza za preizkuse ne uspeta; čista namestitev basic-host je blokirana; migracija podedovanega SDK-ja ni dokončana. |
| Datoteke zaklepa laboratorija modula 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Odstranjena sta bila tudi dva osirotela vnosa zaklepa, za katera so bili popravki že uporabljeni; zunanja dejanja Git/desktop niso bila izvedena. |

Uporabljena je bila izvorna razrešitev z upravljalnikom paketov. Obstoječe vrednosti SHA512 za preverjanje celovitosti
nespremenjenih artefaktov npm so bile ohranjene. Zaklepi Python ohranjajo izvirne
javne URL-je artefaktov in zgoščene vrednosti; njihovi grafi odvisnosti se ujemajo z izvorno `uv`
ponovno generacijo. Namerno niso bili uvedeni URL-ji registrov, specifični za zrcalo.
Modul 04 nima neto spremembe odvisnosti: poskus posodobitve ni odpravil
preostalih opozoril.

## Popis

Statični popis vsebuje **77 možnih korenov vzorčnih/laboratorijskih vaj** in **46
manifestov odvisnosti** v modulih od 00 do 12. Nekateri koreni so nadrejene
lekcije ali laboratorijske vaje z vdelano kodo; to ne pomeni, da gre za 77 neodvisno izvedljivih
aplikacij ali izčrpen popis vseh odsekov kode.

<!-- audit:inventory-summary -->

| Zaznana vrsta | Možni koreni |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/vdelani odseki kode | 16 |
| Beležnica | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Omejeno dostopni popis vsebuje zahtevana polja za vsak koren: modul, pot,
jezik, navedeno izvajalno okolje, navedbo MCP SDK in razrešeno različico, kadar
je na voljo, omenjene in opažene različice protokola, kazalnike prenosa, pregled
avtentikacije, zaznavanje preizkusov, pregled navodil za zagon v README/ter števila opozoril po resnosti. Ujemanje ključnih besed izrecno ne dokazuje pravilne avtorizacije
ali obnašanja prenosa.
Omenjene različice niso samodejno obravnavane kot uveljavljene omejitve različic odvisnosti.

### Zaklenjene različice in odločitve glede združljivosti

- Trenutni modularni paketi TypeScript v vzorcu avtentikacije se razrešijo na SDK 2.4.0;
  razponi v njegovem manifestu so združljivi s to stabilno linijo.
- Preizkušeni primeri monolitnega SDK 1.x ostajajo podedovani. Njihove oznake ohranite, dokler
  se uvoz, API-ji, manifesti, odjemalci in preverjanja protokola ne preselijo skupaj; zgolj uspešna
  gradnja TypeScript ne zadostuje.
- Omejitev v študijskem primeru za Python `<2` varuje združljivost Chainlit/Semantic Kernel
  . Sveža razrešitev z omejitvami je bila uspešna `pip-audit`. Odstranitev
  omejitve, ne da bi preizkusili integracijo, je **NEPREVERJENA**.
- Izjave Rust `rmcp` z različico 2.1.0 zaostajajo za stabilno različico 3.12.1. Primeri Java, ki uporabljajo Spring
  AI 2.0.2, zaostajajo za različico 2.1.0. Za preverjanje združljivosti in odpravo pomanjkljivosti ob teh omejitvah
  so potrebna manjkajoča orodja; večjih nadgradenj, ki niso bile preizkušene, nismo uporabili.
- Izjave C# z različico 2.4.0 se ujemajo z opaženim izhodiščem SDK-ja, vendar obnavljanje paketov,
  gradnje, preizkusi in izvajanje protokola ostajajo **NEPREVERJENI**.
- Odvisnosti Inspector vključujejo starejše in predizdajne komponente SDK. Razlika v
  zrcalu preprečuje trditev, da je bil nameščen najnovejši Inspector.

Omejeno dostopni dodatek vključuje kazalo zaklenjenih različic po izvornih vrsticah in odločitve.
Omenjene različice v besedilu se samodejno ne obravnavajo kot uveljavljene omejitve odvisnosti.

## Skladnost s specifikacijo

Spodnja stanja veljajo za **navedene dokaze**, in ne za vsako pojavitev v
repozitoriju. Pravilna dokumentacija ni isto kot skladnost izvajanja.

<!-- audit:conformance -->

| Zahteva | Ocena | Datoteka/dokazi v vrsticah | Opredelitev |
|---|---|---|---|
| Jedro brez stanja in metapodatki zahtev | V priročniku pravilno; podedovana koda ostaja | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sedem sodobnih preverjanj odkrivanja v Python je bilo uspešnih; osem preizkušenih ciljev JS/TS še vedno uporablja podedovano rokovanje. |
| Odkrivanje in napake različic | V priročniku in preizkušenem sodobnem podnaboru pravilno | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sedem ciljev je zavrnilo nepodprto različico z -32022. |
| Glave usmerjanja in odstranjena podpora za GET/zmožnost nadaljevanja | V priročniku pravilno; drugi vzorci HTTP NEPREVERJENI | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Preizkusi HTTP za avtentikacijo so uspešni; ni trditve o skladnosti HTTP za celoten repozitorij. |
| Zahteve in odgovori za vhodne zahteve MRTR | Napačen primer je popravljen | `01-CoreConcepts/mcp-2026-07-28.md:106` | Primer zdaj uporablja metodo/params in objektno shemo; InputRequiredResult je bil preverjen glede na tipe MCP 2.3.0. |
| Obvezni resultType | Dodana manjkajoča razlaga; preizkušeni podnabor je pravilen | `01-CoreConcepts/mcp-2026-07-28.md:135` | Vsi opaženi uspešni sodobni odzivi v preizkusih smoke vsebujejo complete. |
| Odstranjena ping in beleženje/setLevel | Dodana manjkajoča razlaga | `01-CoreConcepts/mcp-2026-07-28.md:151` | Raven beleženja na zahtevo je dokumentirana; odsotnost teh metod ni bila izčrpno preizkušena. |
| Opravila in razširitve | V priročniku pravilno; popravljene oznake študijskega priročnika | `01-CoreConcepts/mcp-2026-07-28.md:170` | Integracije eksperimentalnih opravil niso bile v celoti izvedene. |
| Polja predpomnilnika in deterministični seznami | Popravljena nepopolna razlaga; opaženo v preizkušenem podnaboru | `01-CoreConcepts/mcp-2026-07-28.md:144` | Pregledani so bili sodobni odgovori iz preizkusov smoke, ki jih je mogoče shraniti v predpomnilnik; ponovljeni seznami orodij so v vsakem procesu ohranili vrstni red. |
| Napaka za manjkajoči vir -32602 | V priročniku pravilno; pokritost napak med izvajanjem NEPREVERJENA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Ne trdimo, da je bila izvedena veja za manjkajoči vir pri vsakem strežniku. |
| 3.14 Vzorčenje | Pravilno obvestilo o opustitvi in nadomestna rešitev | `03-GettingStarted/14-sampling/README.md:4` | Klici nadomestnih rešitev, ki temeljijo na ponudniku, so NEPREVERJENI brez poverilnic. |
| 5.4 Korenine | Pravilno obvestilo o opustitvi in nadomestna rešitev | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Izrecno navedeno, da korenine niso mehanizem za nadzor dostopa. |
| 5.6 Vzorčenje | Pravilno obvestilo o opustitvi in nadomestna rešitev | `05-AdvancedTopics/mcp-sampling/README.md:4` | Prilagajanje/primeri ponudnikov niso bili izčrpno izvedeni. |
| Izrecni ročaji za klice med storitvami | V priročniku pravilno; dodano pojasnilo o avtorizaciji | `01-CoreConcepts/mcp-2026-07-28.md:93` | Dokumentirani so vezava klicatelja, avtorizacija posamezne operacije, potek veljavnosti in preklic. |
| Gostitelj/odjemalec/strežnik/terminologija modela | Pravilno v vzorčenih osnovnih definicijah; globalni pregled NEPREVERJEN | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Gostitelj ustvari komponente odjemalca; namen modela sam po sebi ne pomeni izvedbe transporta MCP. |

<!-- /audit:conformance -->

Sedem ciljev Python je 2026-07-28 sprejelo odkrivanje in zavrnilo nepodprto
različico z `-32022`; osem ciljev JavaScript/TypeScript se je namesto tega dogovorilo za podedovano
enakovredno različico. Ponavljajoče se `tools/list` zahteve so imele stabilen vrstni red znotraj
vsakega preizkušenega procesa. To ne dokazuje vrstnega reda med instancami ali vseh scenarijev
preizkusnega nabora skladnosti.

## Rezultati vzorčenja

**USPEŠNO** spodaj pomeni, da je navedeno preverjanje uspelo, ne pa, da je bil uspešno izveden vsak zahtevani
scenarij od začetka do konca. **ODPRAVLJENO** označuje ponovljivo napako, ki je bila odpravljena
. **NEUSPEŠNO** pomeni, da je izvedeno preverjanje spodletelo. **BLOKIRANO** pomeni, da zahtevano
preverjanje ni popolno. Sledi celotna matrika po korenih.

<!-- audit:sample-results -->

| Koren | Izvedena preverjanja | Stanje | Opomba |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | sveženj npm: USPEŠNO | BLOKIRANO | Preverjanja gradnje/in namestitve so uspela; celovito preverjanje integracije/vzorca ostaja nepopolno |
| `03-GettingStarted/01-first-server/solution/dotnet` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/01-first-server/solution/java` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/01-first-server/solution/python` | stdio: USPEŠNO (2026-07-28) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/01-first-server/solution/typescript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/02-client` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/02-client/solution/dotnet` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/02-client/solution/java` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/02-client/solution/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/02-client/solution/rust` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/02-client/solution/server` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/02-client/solution/typescript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/03-llm-client/solution/java` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/03-llm-client/solution/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/03-llm-client/solution/rust` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/03-llm-client/solution/typescript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio: USPEŠNO (2026-07-28) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/06-http-streaming/solution/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/10-advanced/code/python` | stdio: USPEŠNO (2026-07-28) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | sveženj npm: NEUSPEŠNO | NEUSPEŠNO | Gradnja je uspela; deklarirani preizkus je označba mesta, ki ne prestane preverjanja |
| `03-GettingStarted/11-simple-auth/code/basic/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | sveženj npm: USPEŠNO | BLOKIRANO | Preverjanja gradnje/in namestitve so uspela; celovito preverjanje integracije/vzorca ostaja nepopolno |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | sveženj npm: USPEŠNO | BLOKIRANO | Preverjanja gradnje/in namestitve so uspela; celovito preverjanje integracije/vzorca ostaja nepopolno |
| `03-GettingStarted/11-simple-auth/solution/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/11-simple-auth/solution/typescript` | sveženj npm: USPEŠNO | BLOKIRANO | Preverjanja gradnje/in namestitve so uspela; celovito preverjanje integracije/vzorca ostaja nepopolno |
| `03-GettingStarted/14-sampling/code/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/14-sampling/solution/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | sveženj npm: NEUSPEŠNO | NEUSPEŠNO | Gradnja je uspela; deklarirani preizkus je označba mesta, ki ne prestane preverjanja |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | sveženj npm: NEUSPEŠNO | BLOKIRANO | Čista namestitev je blokirana, ker zahtevani artefakt ni na voljo v zrcalnem skladišču |
| `03-GettingStarted/samples/csharp/src` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/samples/java/calculator` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/samples/javascript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | ODPRAVLJENO | Ponavljiva napaka protokola stdout je bila odpravljena; regresijski preizkus aritmetike in deljenja z ničlo je uspešen |
| `03-GettingStarted/samples/python` | stdio: USPEŠNO (2026-07-28); 2 preizkusa pytest in neposredno preverjanje/funkcij protokola: USPEŠNO | USPEŠNO | Preverjanja kalkulatorja prek stdio so uspela; to ni splošno potrdilo o skladnosti |
| `03-GettingStarted/samples/rust` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `03-GettingStarted/samples/typescript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | ODPRAVLJENO | Ponavljiva napaka protokola stdout je bila odpravljena; regresijski preizkus aritmetike in deljenja z ničlo je uspešen |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `04-PracticalImplementation/samples/java/containerapp` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `04-PracticalImplementation/samples/javascript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `04-PracticalImplementation/samples/python` | stdio: USPEŠNO (2026-07-28) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `04-PracticalImplementation/samples/typescript` | sveženj npm: USPEŠNO; stdio: USPEŠNO (2025-11-25) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `05-AdvancedTopics` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `05-AdvancedTopics/mcp-oauth2-demo` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `05-AdvancedTopics/web-search-mcp` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `08-BestPractices/reliability-sidecars/python` | 6 primerov unittest: USPEŠNO | USPEŠNO | Preizkušena je bila dokumentirana lokalna vaja zanesljivosti; integracija z gostovano storitvijo ni bila zatrjevana |
| `09-CaseStudy/docs-mcp/solution/python` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio: USPEŠNO (2026-07-28) | BLOKIRANO | Preizkus stdio je uspel; celoten README ni bil preverjen/oblak/preverjanje HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | sveženj npm: USPEŠNO | BLOKIRANO | Preverjanja gradnje/in namestitve so uspela; celovito preverjanje integracije/vzorca ostaja nepopolno |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio: BLOKIRANO (2026-07-28) | BLOKIRANO | Odkrivanje/lažno vreme je prestalo preizkus; zunanja orodja Git in VS Code niso bila namerno klicana |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | sveženj npm: USPEŠNO | BLOKIRANO | Preverjanja gradnje/in namestitve so uspela; celovito preverjanje integracije/vzorca ostaja nepopolno |
| `11-MCPServerHandsOnLabs/00-Introduction` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `11-MCPServerHandsOnLabs/01-Architecture` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `11-MCPServerHandsOnLabs/02-Security` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `11-MCPServerHandsOnLabs/03-Setup` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `11-MCPServerHandsOnLabs/04-Database` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | NEPREVERJENO med izvajanjem; samo statični popis | BLOKIRANO | Zahtevana je čista nastavitev samo na podlagi README, izvajanje/klicev orodij ali integracij pa ni bilo v celoti preverjeno |
| `11-MCPServerHandsOnLabs/06-Tools` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |
| `11-MCPServerHandsOnLabs/08-Testing` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |
| `11-MCPServerHandsOnLabs/10-Deployment` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NEPREVERJENO izvajanje; samo statični popis | BLOKIRANO | Zahtevana čista nastavitev samo iz README-ja, izvajanje/klici orodij ali integracije niso bili v celoti preizkušeni |

<!-- /audit:sample-results -->

### Ukazi in opaženi izhod

| Preverjanje | Ukazi | Opaženi dokazi |
|---|---|---|
| Preverjanja projektov npm | V vsakem od 17 projektov: `npm ci --ignore-scripts --no-audit --no-fund`, deklarirana gradnja, deklarirani testi, kjer obstajajo | 14 paketov ukazov je bilo uspešnih, 3 neuspešni. Večina projektov nima testov. Skripti življenjskega cikla sta bili namenoma onemogočeni, zato to ni dobesedno izvajanje vseh postopkov nastavitve iz README-jev. |
| Regresijski test kalkulatorja | JavaScript `npm test`; TypeScript `npm test` gradnje, nato pa zažene skupni test | Oba sta bila uspešna. Pred popravkom je začetno besedilo na standardnem izhodu povzročilo napako pri razčlenjevanju JSON. Preverjena so vsa štiri aritmetična orodja in deljenje z nič. |
| Preverjanje pristnosti TypeScript | `npm run build` in `npm test` | Gradnja in 12 testov je bilo uspešnih. Prijava prek zunanjega ponudnika za avtorizacijo ni bila preizkušena. |
| Kalkulator Python | `python -m pytest -q`; obstoječa `test_calculator.py` | Dva testa pytest in neposredna preverjanja funkcij/protokola so bila uspešna. |
| Stranski modul za zanesljivost | `python -m unittest discover` v njegovem vzorčnem imeniku | Šest testov je bilo uspešnih, vključno s primeri napak/ponovnega zagona/in sočasnosti. |
| Preizkus protokola Stdio | Lokalna za sejo `smoke-stdio.py` zažene vsak strežnik in pošlje JSON-RPC | 14 PASS, 1 BLOKIRANO. Preverjanje odkrivanja ali starejše inicializacije, ponavljajočega se izpisa orodij, pregledanih varnih klicev orodij, izpostavljenih virov/predlog in pozivov je bilo izvedeno. Zahtevana sodobna polja `resultType` in polja predpomnilnika so bila pregledana. |
| Sintaksa Python | Razčlenitev vseh spremljanih angleških datotek Python z `ast.parse` | Razčlenjenih je bilo 39 datotek. To ne potrjuje pravilnosti izvajanja. |
| Obnovitev laboratorijske zaklepnice | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Obe končni kanonični zaklepnici sta bili obnovljeni; vsaka vsebuje 38 paketov. Preizkusi delovanja so uporabljali natanko ta laboratorijska okolja. |

Napredna projekta TypeScript in MCP Apps my-app se zgradita, vendar so njuni deklarirani
testni skripti neuspešni nadomestni skripti. Basic-host ne more dokončati čiste
namestitve, ker nastavljeno zrcalo za zahtevan artefakt vrne 404.
Teh neuspehov ne prikrivajte in vzorcev ne označujte kot v celoti preizkušenih.

Za izolirana revizijska orodja sta bila uporabljena Node 24.23.0 in Python 3.13.14. Gostitelj
je imel izvajalno okolje .NET, vendar ne SDK-ja .NET, in ni imel verige orodij za Javo/Maven ali Rust/Cargo.
Te gradnje, testi, izvorni pregledovalniki in preverjanja protokolov v živo so **NEPREVERJENI**.
V skupnem računalniku niso bile izvedene nobene globalne spremembe izvajalnega okolja.

Koda, podprta z oblakom, ukinjanje modelov/razpoložljivost uvedbe, Azure
konfiguracija, tokovi OAuth prek ponudnikov v živo, izolacija RLS v zbirki podatkov,
interakcija z VS Code in vedenje HTTP zunaj testov za preverjanje pristnosti ostajajo **NEPREVERJENI**.
Poverilnice niso bile posredovane. Ne predpostavljajte, da so vzdevki uvedb
kanonični ID-ji modelov. Vsi odlomki README niso bili prevedeni ali primerjani z
njihovo implementacijo in manjkajoči preizkusi delovanja niso bili dodani v vse laboratorije.

## Varnostne ugotovitve

### Pregled vsebine

Obstoječi [varnostni vodnik v izvorni kodi](./02-Security/mcp-security-best-practices.md)
že obravnava preverjanje ciljne skupine žetonov, brez posredovanja, ročice, vezane na klicatelja,
najmanjše pravice, meje vhodnih podatkov, spremembe definicij orodij in soglasje za posredniški strežnik.
Vzorec za [preverjanje pristnosti](./02-Security/samples/cimd-dcr-auth/README.md) razlikuje med
preverjanjem strežnika virov in odgovornostmi/strežnika za avtorizacijo odjemalca,
daje prednost CIMD, dokumentira PKCE in zaščito pred SSRF ter vsebuje preizkuse JWT in
obsegov. Ta opažanja ne predstavljajo celovitega pregleda vseh varnostnih odlomkov.

<!-- audit:security-coverage -->

| Tema | Ocena | Datoteka/dokazi z vrsticami |
|---|---|---|
| OAuth 2.1 / PKCE | Vključeno v nastavitev preverjanja pristnosti; tok ponudnika v živo NEPREVERJEN | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metapodatki zaščitenega vira in indikatorji virov | Vključeno v navodila za preverjanje pristnosti; interoperabilnost med ponudniki NEPREVERJENA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Preverjanje ciljne skupine / brez posredovanja | Vključeno; testi JWT/obsegov v vzorcu za preverjanje pristnosti so uspešni | `02-Security/mcp-security-best-practices.md:42` |
| Preverjanje izdajatelja RFC 9207 | Pogojno pravilo za manjkajočega izdajatelja je popravljeno; tok brskalnika odjemalca NEPREVERJEN | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Prednost ima CIMD / DCR je zastarel | Vključeno; razvrščanje mehanizmov je preizkušeno | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Zmedeni namestnik | Vključeno; celotna implementacija posredniškega strežnika NEPREVERJENA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentirano kot odgovornost strežnika za avtorizacijo; obseg implementacije NEPREVERJEN | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Ugrabitev seje in ročice | Vključeno za ročice; vse ohranjene podedovane seje NEPREVERJENE | `02-Security/mcp-security-best-practices.md:56` |
| Vbrizgavanje pozivov, zastrupljanje in rug pulli | Meje/vključeni so nadzorni ukrepi za spremembe metapodatkov; učinkovitost NEPREVERJENA | `02-Security/mcp-security-best-practices.md:76` |
| Najmanjše pravice in preverjanje vhodnih podatkov | Vključeno; to ne dokazuje, da jih uveljavlja vsak vdelani primer | `02-Security/mcp-security-best-practices.md:83` |
| Povratna zanka / Izvor / ponovna vezava DNS | NEPREVERJENO v vseh primerih HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Ravnanje s skrivnostmi in žetoni/beleženje PII | Delna pokritost pregledovalnika; zgodovina in vse poti beleženja NEPREVERJENE | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID in RLS zbirke podatkov | Pregledano je bilo izbrano besedilo; izolacija najemnikov in tok identitete v živo NEPREVERJENA | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Popravljeno učno besedilo pojasnjuje pogojno zavrnitev manjkajočega`iss` izdajatelja,
stanje MRTR, zaščiteno s celovitostjo, in avtorizacijo pri vsaki operaciji z ročico.
Vdelani primeri za zbirko podatkov, napredni OAuth, Entra ID in drugi obsežni primeri
še vedno potrebujejo preverjanje izvajanja in semantični pregled po vrsticah. Ne trdimo, da
so vsa avtorizacija, lupina, SQL, poti datotek, izvor, beleženje žetonov ali ravnanje s PII
varni.

### Obseg pregleda kode

Pomožno orodje za varnostni pregled, ki je bilo na voljo v tem okolju, je sprejemalo samo spremenjene
datoteke in zavrnilo pregled osnovne različice, ko je bila začetna razlika prazna. Zato
njegov odgovor o prazni razliki **ni** ocena ranljivosti osnovne različice.
Tukaj ne trdimo, da je bila neodvisno potrjena nova ranljivost izvorne kode osnovne različice.

| # | Resnost | Datoteka | Vrstice | Ranljivost | Zanesljivost |
|---|----------|------|-------|---------------|------------|

Prazna tabela pomeni **nepopoln pregled osnovne različice**, in ne ničelnega tveganja za repozitorij.
Znana opozorila glede odvisnosti so v celoti navedena v omejenem registru opozoril.
Morebitne občutljive ugotovitve v izvorni kodi je treba prijaviti po postopku MSRC, ne prek javnih težav.

### Pregledovalniki odvisnosti in skrivnosti

| Pregledovalnik | Rezultat | Omejitve pokritosti |
|---|---|---|
| `npm audit --package-lock-only --json` | Poskus za vseh 17 manifestov npm; večinoma blokiran zaradi HTTP 429 pri nastavljenem revizijskem servisu | Poznejša uspešna revizija projekta za preverjanje pristnosti še vedno poroča o nerešenem znanem varnostnem priporočilu. Neposreden dostop do registra ni uspel zaradi napake TLS. Neuspeh ne pomeni, da ni ranljivosti; pokritost z novimi priporočili ostaja nepreverjena. |
| `pip-audit` | Brez znanih ranljivosti v vseh petih manifestih Python/pregledani cilji razreševanja odvisnosti | Okolje kalkulatorja, napredne zahteve, omejene zahteve študije primera in obe natančno zamrznjeni laboratorijski okolji. Pip v orodni verigi, ki je bil sprva zastarel, je bil nadgrajen v izoliranem okolju in nato znova pregledan. Gre za sveže razrešitve ali preverjanja natančnega okolja, kot je navedeno, ne pa za pregled vseh zgodovinskih zaklepn ic. |
| Izvorni pregled NuGet | **NEPREVERJENO** | `dotnet list package --vulnerable --include-transitive` zahteva manjkajoči SDK. |
| OWASP dependency-check | **NEPREVERJENO** | Java/Orodja Maven niso na voljo. |
| `cargo audit` | **NEPREVERJENO** | Rust/Orodja Cargo niso na voljo. Štiri opozorila Rust so še vedno dokumentirana. |
| `govulncheck` | Ni relevantno | Manifesti Go niso bili zaznani. |
| Gitleaks 8.30.1 | Trije redigirani kandidati v delovnem drevesu | Zasebna triaža je ugotovila eno zamenjavo lupinske spremenljivke, ki ni skrivnost, in dva potekla dokumentacijska žetona JWT. Veljavnost podpisov in trenutna sprejemljivost teh žetonov ostajata nepreverjeni; noben ni potrjen kot veljavna poverilnica. Ustvarjeni prevodi, odvisnosti in gradnje so bili izključeni. Zgodovina Git ni bila pregledana. |

Dodatni pregledi niso potrdili nobenega novega priporočila za aplikacijo poleg tistih v aktualnem registru
ki so jih zaznali zaključeni dopolnilni pregledi. Zaradi nepopolnih izvornih pregledov to ne dokazuje,
da je GitHub zaznal vse težave. Če je kandidat prava poverilnica, jo obravnavajte
kot kompromitirano: lastnik jo mora nemudoma zamenjati in se odločiti glede prepisovanja
zgodovine. Vrednosti žetonov ne kopirajte v težave, zahteve PR ali to poročilo.

### Varnostne nastavitve repozitorija

Nastavitve so bile samo pregledane; nobena ni bila spremenjena.

| Nastavitev | Opažanje | Priporočeni ukrep |
|---|---|---|
| Opozorila Dependabot | Delujoč dostop za branje do 185 aktualnih opozoril; končna točka nastavitev HTTP 404 | Skrbnik naj potrdi nastavitve in po združitvah omogoči ponovni izračun. |
| Varnostne posodobitve | **NEPREVERJENO: HTTP 404** | Potrebna je potrditev skrbnika; odsotnost odprtih zahtev PR Dependabot ne dokazuje, da so posodobitve onemogočene. |
| Posodobitve različic | Ni spremljanih `.github/dependabot.yml` niti `.yaml` najdenih | Po pregledu vzdrževalcev dodajte pokritost za vsak imenik manifestov in ekosistem. |
| Privzeta nastavitev CodeQL/jeziki | **NEPREVERJENO: HTTP 403**, potrebna je skrbniška avtorizacija; spremljanega poteka dela CodeQL ni bilo mogoče najti | Potrdite dejansko konfiguracijo in pokritost za prisotne jezike. |
| Pregledovanje skrivnosti/zaščita ob pošiljanju | **NEPREVERJENO**: končna točka opozoril 404, varnostnih nastavitev repozitorija ni v odgovoru | Skrbnik mora razlikovati med onemogočenimi funkcijami in nezadostnim dostopom. |
| Zasebno poročanje o ranljivostih | API je izrecno vrnil `enabled: false` | Politiko potrdite z vzdrževalci; MSRC je dokumentirana pot za prijavo. Brez odobritve ne omogočite konkurenčne poti za prijavo. |

## Težave v dokumentaciji

Preverjevalnik povezav je razčlenil **158 angleških datotek Markdown**, ter našel **599 lokalnih
pojavitev povezav** in **601 edinstvenih zunanjih ciljev** pred novim poročilom.
Našel je 583 obstoječih lokalnih poti in 16 pojavitev manjkajočih poti. Zunanje
rezultati so bili: 530 dosegljivih, 34 odgovorov HTTP 404/410 kandidatov, potrjenih z GET,
27 nepreverjenih odgovorov HTTP, 9 omrežnih napak in 1 preskočen primer/lokalnega URL-ja.
Avtenticiran odgovor 404 ali odgovor, odvisen od konteksta, morda ne pomeni, da je vir umaknjen.

<!-- audit:links -->

| Vir | Cilj | Ugotovitev |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Manjkajoča pot (4 pojavitve) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Manjkajoča pot (2 pojavitvi) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Manjkajoča pot (2 pojavitvi) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Manjkajoča pot (4 pojavitve) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Manjkajoča pot (2 pojavitvi) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Manjkajoča pot (2 pojavitvi) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; nadomestilo NEPREVERJENO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; nadomestilo NEPREVERJENO |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; nadomestilo NEPREVERJENO |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; nadomestilo NEPREVERJENO |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; nadomestilo NEPREVERJENO |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; nadomestilo NEPREVERJENO |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; nadomestilo NEPREVERJENO |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; nadomestilo NI PREVERJENO |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; nadomestilo NI PREVERJENO |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; nadomestilo NI PREVERJENO |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; nadomestilo NI PREVERJENO |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; nadomestilo NI PREVERJENO |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; nadomestilo NI PREVERJENO |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; nadomestilo NI PREVERJENO |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; nadomestilo NI PREVERJENO |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; nadomestilo NI PREVERJENO |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; nadomestilo NI PREVERJENO |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; nadomestilo NI PREVERJENO |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; nadomestilo NI PREVERJENO |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; nadomestilo NI PREVERJENO |

<!-- /audit:links -->

Povezave HTML, sidra naslovov, dinamično ustvarjeni URL-ji in URL-ji znotraj
ograjenih primerov niso bili izčrpno preverjeni. Omejeni dokazi ohranjajo
vse preslikave/izvornih URL-jev. Noben nadomestni URL ni bil ugiban zgolj zato, da bi utišali
preverjanje.

Korenski README in študijski vodnik zdaj povezujeta to revizijo ter razlikujeta med starimi
primeri in trenutno razpoložljivostjo SDK-jev. Dnevnik sprememb beleži te popravke.
README-ja obeh kalkulatorjev opisujeta njun dejanski stari protokol, testiranje in
zahteve glede stderr. Drugi izseki in celotna učna tabela niso bili
izčrpno primerjani z vsemi spremenjenimi odvisnostmi.

PR #1279 zvišuje minimalne različice Node.js, zahtevane v datotekah README za prvi strežnik, odjemalca in odjemalca LLM v TypeScriptu,
na Node.js 20, da se ujemajo z zaklenjenim adapterjem Hono, namesto da bi obljubljali
združljivost z Node.js 18. Vsi zaklenjeni razponi različic Node v teh projektih
vključujejo 20.0.0; to je preverjanje metapodatkov, ne izvajanje v Node.js 20.

## Prednostni sanacijski ukrepi

| Prednost | Ukrep | Modul lastnika/vloga | Obseg dela |
|---|---|---|---|
| Kritično | Preglejte in združite tri omejeno opredeljene PR-je, nato znova preverite opozorila; ne predpostavljajte samodejnega zaprtja | Vzdrževalci modulov 02, 03, 10 | S |
| Kritično | Odpravite preostale skupine opozoril in preverite vse prizadete poti; ovire so navedene v omejenem registru | Vzdrževalci modulov 03, 04, 10 in vzorca Rust | L |
| Visoko | Zaupno razvrstite kandidate za skrivnosti in opozorila nedostopnega pregledovanja skrivnosti; poverilnice zamenjajte le, če je potrjena prava poverilnica | Varnostni skrbnik repozitorija, lastniki poverilnic | S |
| Visoko | Opravite osnovni pregled varnosti izvorne kode, preglede izvornih ekosistemov, preverjanja HTTP, preverjanja/oblačnih baz podatkov in čiste namestitve, ki zajemajo samo datoteke README | Vsi lastniki vzorcev | L |
| Visoko | Prenesite vzorce starih SDK-jev in dodajte regresijske teste na ravni protokola; izrecne oznake »staro« ohranite, dokler ne bo preverjeno | Moduli 03, 04, 09, 10 | L |
| Srednje | Zamenjajte nedelujoče nadomestne teste in dodajte manjkajoče teste osnovnega delovanja; zberite dokaze o izvedbi za vsak vzorec | Modul 03 in preostale laboratorijske vaje | L |
| Srednje | Pred morebitno utemeljeno zavrnitvijo uskladite tri zastarela opozorila z grafi odvisnosti privzete veje | Varnostni skrbnik repozitorija | S |
| Srednje | Potrdite varnostne nastavitve in pod nadzorom vzdrževalcev dodajte preverjanje posodobitev različic | Skrbniki repozitorija | S |
| Nizko | Popravite potrjene lokalne povezave in preverite nadomestila za zunanje povezave s kandidati za napako 404 | Moduli 02 do 12 in korenska navigacija | S |
| Nizko | Po združitvi odobrenih sprememb angleškega izvirnika znova ustvarite prevode | Lastniki avtomatizacije prevajanja | S |

## Človeške odločitve

- Določite odgovorne lastnike za nerešene skupine opozoril in nedokončano izvajanje
  vzorcev; vloge lastnikov v tem poročilu niso dodelitve imenovanim osebam.
- Odločite se, ali boste ohranili stare lekcije ali financirali v celoti preverjene migracije SDK-jev.
- Znova omogočite dostop do nedosegljivih popravljenih artefaktov ali izberite podprte
  zamenjave po pregledu združljivosti. Ne obidite preverjanja potrdil.
- O zavrnitvi opozoril odločite šele po pregledu omejenih dokazov o uporabljivosti;
  v tem postopku ni bilo nobenih zavrnitev.
- Če je kateri od kandidatov za skrivnost pristen, ga zamenjajte in se odločite, ali je treba prepisati
  zgodovino. Zamenjava poverilnic ali destruktivni posegi v zgodovino niso bili izvedeni.
- Naj skrbnik preveri nedostopne nastavitve pregledovalnika in odloči, ali je
  izklopljeno zasebno poročanje namerno v skladu s pravilnikom MSRC.
- Za preostala preverjanja v živo zagotovite odobrena testna okolja za oblačne/baze podatkov ter poverilnice prek
  varnih kanalov.

## Dokazi in sklep

V revizijski seji so shranjeni časovno označeni izvozi opozoril pred spremembami in po njih, napake API-ja,/uradni metapodatki o izdajah, JSON inventarja in pripenjanj, dnevniki ukazov npm,
izpisi, natančni rezultati preverjanj zahtev in stdio, rezultati preverjanja povezav ter
`pip-audit` poročilo Gitleaks z odstranjenimi občutljivimi podatki. Omejeni spremljevalni dokument se sklicuje na te artefakte
brez vključevanja poverilnic ali neobdelanih overjenih varnostnih zapisov v repozitorij.
brez vključevanja poverilnic ali neobdelanih overjenih varnostnih zapisov v repozitorij.

**Aktualno glede na najnovejšo specifikacijo MCP: delno. Delovanje vseh vzorcev:
ni potrjeno. Varnost: ni potrjena.** Izhodišče je posodobljeno,
odpravljene pa so konkretne napake v učnih gradivih in kalkulatorjih, vendar osem opaženih
strežnikov še vedno uporablja stari protokol, obsežna pokritost izvajanja/in varnosti pa
ni preverjena. Zadnja poizvedba v živo še vedno kaže **185 odprtih opozoril Dependabota:
21 kritičnih, 45 visokih, 97 srednjih in 22 nizkih**. Trije PR-ji lokalno premaknejo 149 prvotnih pojavitev
opozoril izven navedenih razponov; tri druga opozorila v živo so bila že odpravljena v revidirani glavni veji, 33 pa je še vedno prizadetih ali neodpravljenih
lokalno. Število opozoril pregledovanja skrivnosti ni znano, ne pa enako nič.
Število opozoril pregledovanja skrivnosti ni znano, ne pa enako nič.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->