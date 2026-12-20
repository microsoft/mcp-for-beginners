<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Poročilo o odpravljanju pomanjkljivosti v učnem načrtu MCP

## Sklep in obseg

**Stanje je bilo posodobljeno 3&#46; decembra 2026 na podlagi `main` ob
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Spodaj opisani migracijski PR&#45;ji
(#1277 do #1302) in PR&#45;ji za začetniško pot (#1318 do #1332) so
združeni v `main`; ob preverjanju tega stanja ni bil odprt noben drug PR&#46; Primeri prve stranke so namenjeni MCP
s primeri `2026-07-28`, z dokazi o izvajanju brez povezave za
spodaj navedene obsege&#46; To **ni varnostna odobritev ali potrdilo za vsak
SDK, uvedbo, zunanjo integracijo ali izsek dokumentacije**.

Prvotna revizija se je začela pri `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`&#46; Združena revizija preverjanja izvorne kode je
je
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`&#46; Dokazi za posamezne module spodaj so bili
zabeleženi glede na te revizije pred združitvijo in so **zgodovinski**; trenutni
gostovani dokazi pa so v razdelku [CI, pokritost s posodobitvami in
ponovitev](#ci-update-coverage-and-reproduction)&#46; To poročilo nadomešča
trditve o stanju migracije v datirani [zgodovinski reviziji](AUDIT_REPORT.md); ne
spreminja prvotnih rezultatov te revizije&#46;

Moduli **00 do 12** so zajeti&#46; Generirana `translations/` in
`translated_images/` nista bila urejana ali šteta kot programa prve stranke&#46;
Neobdelani overjeni varnostni izvozi, celoten register opozoril, varnostni dokazi izvorne kode
in podrobni dnevniki ukazov ostajajo v omejeno dostopnih artefaktih seje, ne pa v
tem javnem skladišču&#46;

## Uradna osnova

Uradni viri/specifikacije so bili preverjeni 2&#46; in 3&#46; decembra 2026&#46; Celotna zgodovina izdaj specifikacije ni vsebovala nobene novejše stabilne različice ali
novejšega RC&#45;ja&#46; Starejši
ni končna revizija&#46; `2026-07-28-RC` ni končna revizija&#46;

| Komponenta                            | Ugotovljeni cilj                                          | Uradni dokazi                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, končna                                      | [Specifikacija][spec], [izdaja][spec-release], [dnevnik sprememb][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Izdaja][python-release]                                                                  |
| TypeScript SDK                       | Modularni odjemalec/strežnik/jedro `2.4.0`; adapter Node `2.1.2` | [Izdaja][typescript-release]                                                              |
| Zastareli monolitni paket TypeScript | `@modelcontextprotocol/sdk` izdaja `1.32.2`             | [Izdaja][legacy-typescript-release]; ne gre za monolitni SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Izdaja][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Izdaja][rust-release]                                                                    |
| Go                                   | Se ne uporablja                                           | V obsegu ni izvorne kode Go ali `go.mod` v obsegu                                                  |
| MCP Inspector                        | Uradna izvorna izdaja `2.17.0`                         | [Izdaja][inspector-release]; izvajanje izvorne kode, ne uspešna namestitev artefakta npm |
| Varnost / avtorizacija             | Revizija `2026-07-28`                                    | [Varnostne smernice][security-spec], [avtorizacija][authorization-spec]                    |

Preizkušene verige orodij so bile Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`in Rust `1.100.1`.
To so **preizkušene različice**, in ne dokaz, da deluje vsako deklarirano minimalno izvajalno okolje
Orodja in okolja so bila izolirana; globalna izvajalna okolja, poverilnice,
varnostne nastavitve ali preverjanje potrdil niso bili spremenjeni&#46;

## Zgodovinski posnetek varnostnih opozoril in lokalna uporabljivost

> **Zgodovinski posnetek, ne trenutno stanje opozoril.** Vse v tem razdelku
> je bilo zbrano 3&#46; decembra 2026 približno med 02&#46;00 in 02&#46;32 UTC, pred
> združitvijo migracijskih PR&#45;jev&#46; Trenutno stanje opozoril za to
> poročilo ni bilo ponovno poizvedeno in ga tu ne potrjujemo&#46; Združene spremembe ne dokazujejo, da je katero koli
> opozorilo GitHub zaprto&#46; Pooblaščeni vzdrževalec naj pregleda zavihek Security
> in znova zažene paginirane poizvedbe (glejte [preostalo delo upravljavca
> delo](#documentation-and-remaining-operator-work)).

Končno paginirano zbiranje prek API&#45;ja dne **3&#46; decembra 2026, približno ob 02&#46;00
UTC**, je sprva vrnilo enake **ID&#45;je 185 zapisov** kot prvotno
zbiranje&#46; Zbrane so bile vse strani&#46; Pomembno je, da je končna točka, po kateri smo poizvedovali z
`state=open` vsebovala **en zapis, ki je bil že 23&#46; oktobra označen kot odpravljen**. Neodvisna
ponovljena poizvedba je potrdila to neskladje&#46; Štetje dejanskih stanj zapisov je pokazalo
184 odprtih opozoril **in ne 185&#46; Zgodovinski izvoz je ohranjen**, brez tihega brisanja odpravljenega zapisa&#46; Končna poizvedba ob
02&#46;32 UTC **je vrnila**
182 odprtih zapisov in tisti že odpravljeni zapis **Neposredni**. posamezni
klici API&#45;ja so potrdili, da sta bila druga dva kritična zapisa, ki sta bila ob osnovnem stanju zastarela, odpravljena
ob 02&#46;28 UTC&#46; Nobena odprava ni pripisana migracijskim PR&#45;jem, ki takrat še niso bili
združeni&#46;

| Resnost  | Prej odprtih | Končno odprtih | Lokalno na novo zunaj prvotnega obsega | Med revizijo odpravljeno, a zastarelo že ob osnovnem stanju | Lokalno še vedno v prvotnem obsegu |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritično  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Visoko      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Srednje    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Nizko       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Skupaj** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

To so **števila primerkov opozoril**, in ne edinstvena varnostna obvestila ali dokazani izkoriščevalni
poti&#46; Uskladitev je za vsako varnostno obvestilo primerjala navedeni obseg s prvotnimi
in integracijskimi zaklepnimi datotekami v potrjeni različici&#58;

- **75** primerkov ima ohranjene pakete zunaj prvotnih obsegov&#46;
- **98** primerkov ima pakete, ki jih ni v ponovno ustvarjenih drevesih odvisnosti&#46;
- **9** primerkov zadeva odstranjene zastarele manifeste priloženih odvisnosti&#46;
- **zapisov, ki so bili sprva odprti,** je bilo že ob osnovnem stanju brez težav in jih je GitHub med
  posnetkom označil kot odpravljene&#46;
- **Še en dodatni odpravljeni zapis** je bil prav tako že ob osnovnem stanju brez težav&#46;

Odsotnost ni rezultat preizkusa&#58; dokazi o nadomestnih programih so navedeni
ločeno&#46; Lokalna primerjava obsegov ni novo pregledovanje vseh varnostnih obvestil, njihova
zavrnitev ali zaprtje na GitHubu&#46; Števila v pasici po potisku so se ujemala z ustreznimi
dejanskimi odprtimi stanji, ne s skupnim številom vseh vrnjenih vrstic&#46;

| Vir ali nastavitev                  | Ugotovljeni rezultat (posnetka)                   | Preostali ukrep                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Odprta opozorila Dependabot / zavrnjena        | `182` / `0`; vrnjen je bil še en dodaten odpravljen zapis | Znova zaženite paginirano poizvedbo in preglejte stanja, zdaj ko so PR&#45;ji združeni                  |
| Odprta opozorila pregledovanja kode          | `0`                                          | Iz praznega seznama ne sklepajte, da je konfiguracija pregledovalnika popolna                            |
| Priporočila za skladišče              | `0`                                          | Ne dokazujejo, da ni nerazkritih napak                                               |
| Opozorila pregledovanja skrivnosti             | **NI PREVERJENO**, HTTP `404`                   | Skrbnik mora razlikovati med nedostopnim dostopom in onemogočenim pregledovanjem                  |
| Odprti PR&#45;ji, ki jih je ustvaril Dependabot       | `0`                                          | Sanacijski PR&#45;ji so bili pripravljeni ročno, ne pa kot PR&#45;ji bota                                   |
| Konfiguracija privzete nastavitve CodeQL | **NI PREVERJENO**, HTTP `403`                   | Skrbnik mora pregledati veljavne nastavitve                                             |
| Varnostne posodobitve / nastavitve opozoril | **NI PREVERJENO**, HTTP `404`                   | Nobena nastavitev ni bila spremenjena                                                                  |
| Zasebno poročanje                  | API je vrnil `enabled: false`                | Upoštevajte [SECURITY.md](SECURITY.md) in MSRC; brez odobritve ne omogočite druge možnosti |

Zasebni **register 185 opozoril** ohranja vseh 182 zapisov, ki so bili ob
posnetku odprti, in tri zapise, ki so bili odpravljeni, a zastareli že ob osnovnem stanju&#46; Vsebuje izvorni/ID,
GHSA/CVE, CVSS, paket/ekosistem, manifest in vrstice osnovnega stanja, vzorec, prizadeti
obseg, prvo popravljeno različico, razmerje odvisnosti, stanje PR&#45;ja bota, starost v UTC,
različice ob osnovnem stanju/in trenutne različice, stanje GitHub, skupino popravkov ter razporeditev&#46; Manjkajoči podatki API&#45;ja so izrecno označeni kot
NI PREVERJENO **Trije zapisi, zastareli že ob osnovnem stanju, niso**. pripisani tem spremembam in niso bili zavrnjeni&#46; Nobeno sprotno zaprtje ni pripisano
temu delu&#46;
Skupine odpravljanja pomanjkljivosti odvisnosti

### Vseh osem PR&#45;jev spodaj je bilo združenih v

3&#46; decembra 2026&#46; `main` Obseg

| Na novo obravnavani primerki iz prvotnega obsega                     | Varnostni PR | Trenutna migracija     | Modul 02 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 03, vključno z Rust                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 04 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 10                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Celotna migracija modula 04                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

nadomešča minimalno staro odvisnost (#1301) posodobitev
; oba sta združena&#46; Število primerkov je uskladitev s prvotnim obsegom, (#1282)zabeležena v zgornjem posnetku, in ni število trenutnih opozoril&#46;
Sledilnik migracij in izvornega izvajanja

## Vsi PR&#45;ji v tej tabeli so združeni v

3&#46; decembra 2026 `main` (&#46; Lokalni)dokazi so bili zabeleženi za izvorno kodo vsakega PR&#45;ja pred združitvijo, ne za
; poznejši `main`gostovani zagon dne
je opisan v razdelku `main` CI, pokritost s posodobitvami in [ponovitev
USPEŠNO](#ci-update-coverage-and-reproduction). **pomeni, da je navedeno** lokalno preverjanje uspešno prestalo zabeleženo izvorno kodo&#46; Ponudniški lažni podatki preizkusijo integracijo SDK&#45;ja, ne dokazujejo pa dostopa do delujočega ponudnika&#46; Skupnih zbirk in prekrivajočih se
izvornih
preizkusov Inspectorja se ne sme seštevati kot neodvisnih števil
aplikacij&#46;/Modul
Ukrep in dokazi

| Združeni PR | Izrecna omejitev                                                                                                                                                                                                                   | 00       | Popravljene trditve o vlogah gostitelja                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | odjemalca/modela, odkrivanju, MRTR, federaciji in nadzoru podatkov; uspešni štirje lokalni sklici in omejeni lint za Markdown/Trije diagrami so bili pregledani v izvorni obliki, ne pa izrisani                                                                                           | [#1293][pr1293] | 01                                                                                  |
| 01     | Zamenjani izmišljeni/zastareli API&#45;ji za štiri jezike; prevajanje C#/in Java, Python/nalaganje JS/uspešno preverjanje sintakse; 36 omejenih izmenjav prek dejanske povezave; končna preverjanja sheme JSON                                                                                | [#1302][pr1302] | Vdelani primeri so bili preizkušeni ločeno; skladnost s celotno specifikacijo upstream ni potrjena                                                    |
| 02     | 02/Najnovejša spoznanja o varnosti OAuth in zaščiten vzorec uradnega SDK&#45;ja; čista namestitev npm/gradnja, 21 preizkusov, ločen seznam zaščitenega Inspectorja/dveh klicev                                                                                      | [#1284][pr1284] | Brskalnik/ponudnik/CIMD/integracija z oblakom in končna osvežitev varnostnih priporočil ostajata nepreverjeni                                          |
| 03     | Vseh 14 korenskih paketov npm se obnovi; 13 gradenj in preverjanje sintakse JS, šest osredotočenih zbirk in 14 osrednjih preverjanj protokola; sedem gradenj &#46;NET/skupni preizkus; šest korenskih projektov Java/19 preizkusov; šest izvornih skupin Rust; 46 preverjanj Python                              | [#1289][pr1289] | Pri enem zagonu podrejenega procesa Python je prišlo do časovne omejitve; nespremenjeni ponovni zagon v celoti je uspel; modeli v živo/identiteta/urejevalnik/uvedba ni preverjena |
| 04     | 03/štirje resnični preizkusi protokola TS; Python/pet preizkusov paginacije in oba dokumentirana odjemalca; samostojni &#46;NET in upravljani HTTP&#45;preizkus Aspire; trije preizkusi Java in uspešen čisti verify; osem operacij Inspectorja                                | [#1301][pr1301] | Podatki o dokončanju so izrecno simulirani; uvedba v oblak in končna osvežitev npm&#45;audit nista preverjeni                              |
| 05     | 04                                      | [#1285][pr1285] | Neposredno Azure/Foundry/iskanje/posredniki/kakovost in pregled NVD niso preverjeni                                                             |
| 06     | 05/Nadomeščeni izmišljeni API&#45;ji standardne knjižnice za/prispevke z omejenim strežnikom CSV; šest preizkusov, dokumentirani odjemalec in uspešen klic seznama/filtra Inspectorja                                                                                   | [#1296][pr1296] | Brez dostopa do URL&#45;jev/ali datotek; objavljanje in druge platforme niso preverjene                                                                 |
| 07     | Zamenjani nepodprti API-ji/statistične/trditve o skladnosti s tremi sintetičnimi scenariji, utemeljenimi v izvorni kodi; devet testov, seznam odjemalcev in Inspector/klic je prestal preverjanje decimalnih izgub                                                                  | [#1298][pr1298] | Brez klinične veljavnosti ali povezave z dejanskim EHR/finančni/zahtevek ponudnika; podpora za revizije zunanjega strežnika ni preverjena                          |
| 08     | Nepopolno psevdokodo smo zamenjali z aktualnim iskanjem dokumentov in potekom dela odjemalca; uspešnih je bilo sedem novih testov, šest ohranjenih testov za SQLite-sidecar in seznam Inspector/klic iskanja je prestal preverjanje                                                               | [#1297][pr1297] | Sidecar je običajen pomožni program Python, ne končna točka MCP                                                                     |
| 09     | Odstranili Chainlit/Semantic Kernel `mcp<2` oviro; trenutni privzeti način je lokalni stdio/HTTP in omejeni CLI za načrte študija; 11 preverjanj unittest, prevajanje in dokumentirani ukazi so uspešni                                                           | [#1286][pr1286] | Javna končna točka Learn je zavrnila sodobno odkrivanje; neobvezna izrecna podpora za staro interoperabilnost je ločena                        |
| 10     | Poenotili aktualne laboratorijske vaje SDK in odstranili zastarela priložena drevesa Inspector; 17 testov v okoljih pip z zaklenjenimi zgoščenimi vrednostmi in zamrznjenem uv; preizkusili prave poslušalnike, Chromium, začasni Git in zajet zagon urejevalnika; dokazi za CLI in dejanski grafični vmesnik Inspector | [#1290][pr1290] | sklepanje v živo, overjeni Toolkit/uporabniški vmesnik Copilot, zunanji klon in dejanski grafični vmesnik urejevalnika niso preverjeni                             |
| 11     | Dodana ena kanonična zbirka podatkov/aplikacija RAG za 13 lekcij; uspešnih je 39 testov, en preskok za aktivno zbirko podatkov; regresijski test dejanskega odkrivanja in preverjanja orodij Inspector                                                                                 | [#1283][pr1283] | aktivna PostgreSQL/RLS, identiteta, vdelave, uvajanje in obremenitev niso preverjeni                                                     |
| 12     | Popravljena nastavitev orodij in združljivost/varnostne meje; lokalni in zunanji cilji so prestali preverjanja; obstoječi kalkulator in surova sodobna preverjanja so uspešna                                                                                   | [#1288][pr1288] | uporabniški vmesnik aktualne aplikacije/OAuth/koraki v oblaku niso bili izvedeni                                                                                 |

Omejeni trenutni popis dopolnjuje prvotnih 77 kandidatnih korenov
z na novo uvedenimi skupnimi zbirkami in nadomestnimi primeri. Ločeno beleži
deklarirane odvisnosti ter preizkušena izvajalna okolja in opaženo vedenje
protokola. Dokumentacijske lekcije, združeni koreni, zvezki, pomožni programi, odjemalci in
odstranjeni paketi za zagon niso navedeni kot samostojno delujoči strežniki.
Trenutne deklaracije SDK in datoteke zaklepanja so ohranjene za ponovljivost ob primerjavi z
zabeleženimi dokazi iz izvorne kode, ne pa kot trajna jamstva za združljivost. Odstranili smo
staro omejitev privzete nastavitve modula 09 `mcp<2` . Nobena ohranjena deklaracija
ne preprečuje popravka prvotnih razponov opozoril; ta ugotovitev ne nadomešča
blokiranih svežih pregledov varnostnih priporočil. Zasebni popis odločitev o pripenjanju različic
razlikuje med dejanskimi deklaracijami SDK in zadetki širokega iskanja imen projektov ali
lastnosti.

## Spremembe protokola in varnostnih smernic

| Zahteva             | Izvedeno ali preizkušeno                                                                                                             | Omejitev                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Jedro brez stanja          | Dejansko odkrivanje; zahteva `_meta`, identiteta strežnika, popolni rezultati; brez starega rokovanja/glava seje v preizkušenih sodobnih poteh        | Ni izčrpen nabor testov skladnosti z nadrejenim SDK                                                            |
| Prenos               | Izvorna stdio in odjemalci Streamable HTTP/strežniki; sodobno usmerjanje HTTP/preverjanja rezultatov                                                  | Produkcijski posrednik, brskalnik, uvajanje in pravilniki izvora zahtevajo preverjanje, prilagojeno okolju              |
| MRTR                    | Dejansko razreševanje vhodov, ki ga upravlja odjemalec/integracija ponudnika, tipizirani odgovori in zaščiteno stanje v ustreznih primerih                 | Celovitost ne pomeni enkratne porabe ali idempotentnosti učinkov; natančna ponovitev z dovoljenjem lahko učinek ponovi |
| Dokazi odkrivanja      | Odjemalci Python izrecno pošljejo zahtevo za odkrivanje, preverijo `DiscoverResult`, nato pa jo uporabijo                                                   | Samo vsiljeni način `discover()` lahko vrne sintetične predpomnjene podatke in ni dokaz o protokolu                       |
| Vedenje/predpomnilnika rezultatov   | Surova preverjanja zajemajo `resultType`, polja predpomnilnika, identiteto strežnika, deterministično izpisovanje in neveljavne/manjkajoče vhode v imenovanih zbirkah       | Normalizacija Inspector ni dokaz za vsa surova polja                                                 |
| Ostranjevanje              | Nespremenljiv katalog z 12 viri, strani s po štirimi elementi, preverjanje kazalcev, berljivi vnosi in zastareli/neveljavni kazalci povzročijo napake                  | Brez trditve o semantiki produkcijskih posnetkov za več zapisovalcev                                                      |
| Opustljene funkcije     | Vzorčenje/Koreni/Razlikovanje beleženja, aktualne zamenjave, naročnine z izrecno vključitvijo/označevanje napredka in razširitve Tasks                | Brez trditve, da je bila uvedena ali preizkušena vsaka neobvezna razširitev                                            |
| OAuth in avtorizacija | Odgovornosti strežnika virov in odjemalca/ponudnika, občinstvo/izdajatelj/preverjanja obsegov, brez posredovanja žetona, CIMD/PKCE/smernice SSRF | Interaktivna integracija izdajatelja in produkcijski nadzor za več najemnikov nista preverjena                              |
| Zaupanje in stranski učinki  | Avtorizacija, vezana na klicatelja, omejeni vhodi, najmanjši privilegiji, nezaupanja vredna vsebina orodij in smernice za usklajevanje                      | Brez splošne trditve, da ročice, opombe ali filtri vsebine uveljavljajo avtorizacijo                         |

Iskanje zastarelih vzorcev v sledenih izvornih datotekah je našlo **19** zadetke, ki so bili razvrščeni
namesto slepo odstranjenih: štiri veljavne klice C# stdio-builder, šest trditev, da
glave seje manjkajo, ena trditev o metodi vzorčenja MRTR vdelanega
inicializacija generatorja ključev RSA in sedem uporab/preizkusov razreda SDK `ClientSession`
Ti ne dokazujejo vedenja starega protokola. Zgodovinske primerjave,
izrecni zunanji načini združljivosti, vzdevki CLI in razlage opuščenih funkcij
so namenoma še vedno tako označeni.

Osredotočen neodvisen statični pregled spremenjenih produkcijskih meja zaupanja
ni **odkril novih visokozanesljivih ranljivosti v izvorni kodi v pregledanem
obsegu**. To ni bila splošna ocena izhodiščnega stanja, izvajanja, odvisnosti, uvajanja ali formalne
varnosti. Omejeni dokazi ohranjajo omejitve robnih primerov SDK; nobena
občutljiva ugotovitev ni bila objavljena kot javno varnostno obvestilo.

## Dokazi pregledovalnikov in vrzeli

| Preverjanje                           | Trenutni dokazi                                                                                                              | Omejitev                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Prvotni razponi opozoril GitHub    | Vseh 185 prvotnih ID-jev je usklajenih s posnetkom z dne 3. decembra: 182 odprtih in tri že odpravljene v izhodiščnem stanju; 182 je zdaj lokalno razrešenih       | Zgodovinsko, ne trenutno stanje opozoril; ne zajema novih varnostnih priporočil in temu delu ni pripisano živo zaprtje         |
| Pregledi npm                      | Več omejenih pregledov je bilo uspešnih; več končnih osvežitev je vrnilo HTTP `429`; neposredne napake TLS na končnih točkah so ohranjene            | **NI PREVERJENO** tam, kjer je prišlo do napake; prejšnji grafi samo za varnost niso rezultati pregleda sodobne migracije             |
| NuGet                           | Pregledi dvanajstih projektov pri preverjanju prevedenih lastnikov niso poročali o znanih ranljivostih                                           | Ni dokaz o varnosti vseh aplikacij                                                                        |
| Cargo                           | Po odpravi težav je bilo uspešnih šest izvornih pregledov; informativna opozorila o vzdrževanju so ohranjena                                       | Zadetki varnostnih priporočil in število primerkov opozoril GitHub so različni kazalniki                                     |
| Java dependency-check           | Podatkovna zbirka NVD/Dostop do API-ja ni bil popoln                                                                                            | **NI PREVERJENO**, ne gre za čist pregled                                                                             |
| Python                          | Prejšnji dokazi izvornih pregledov so ohranjeni; nova pripeta okolja se obnovijo in uspešno prestanejo preverjanja `pip check`                                  | Skladnost odvisnosti ni pregled ranljivosti; prejšnji rezultati ne potrjujejo vsakega končnega okolja |
| Izbirna gradnja izvorne kode Inspector | Izrecne preglasitve modula 10: pregledi korena, spletnega vmesnika in zaganjalnika so vrnili nič; ločena osvežitev podprojekta CLI ni uspela `429`/TLS | Izdaja izvorne kode, objava npm, CLI, grafični vmesnik in pregled celotnega drevesa so ločene trditve                           |
| CodeQL                          | Preverjanja PR modula 03 so uspešno opravila analize petih jezikov; [`main` zagon ob `5fea3b7`][main-codeql] je uspešno opravil vseh šest (doda Actions)   | Opaženi zagoni niso dokaz nastavitev za celotno skladišče; nastavitve privzete konfiguracije so **NI PREVERJENO**       |
| Skrivnosti                         | Končni pregled delovnega drevesa z zakritimi podatki je našel en nespremenjen, potekel žeton JWT laboratorijske vaje; nobenih potrjenih veljavnih poverilnic; API ni dostopen         | Ni pregled veljavnosti poverilnic v živo ali popolne zgodovine; rotacija in prepis zgodovine nista bila izvedena                      |

Preverjanja CLI Inspector so uporabila uradno izvorno objavo z revizijo
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Izvedba različice `2.17.0` je bila
potrjena iz te izvorne kode. Ujemanje z objavo npm ni bilo mogoče preveriti.
Modul 10 dokumentira ozke, ponovljive preglasitve neobveznih orodij in ločen
dokaz za grafični vmesnik; ti rezultati ne potrjujejo neokrnjenega drevesa CLI, uporabljenega drugje.

## CI, pokritost s posodobitvami in ponovljivost

[PR #1281][pr1281] je dodal izvorno preverjanje s filtri poti, odkrivanje manifestov,
odvisnosti skupnih zbirk ter pokritost z Dependabot. Združen je v
`main`.

### Trenutni dokazi iz gostovanega okolja z dne `main`

Pri `main` reviziji `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, ki vključuje vse
PR-je za migracijo in začetniško pot:

- Zagon preverjanja [vzorčnega projekta][main-ci] (ob dogodku push; [definicija
  poteka dela](.github/workflows/samples-ci.yml)) **je bila uspešna: uspešnih je bilo 29 od 29 opravil
  uspešno**. Ta obsegajo izbirno opravilo in **28 izvornih izvedbenih enot**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet in 9 pip). Nobeno ni bilo preskočeno.
- Zagon [CodeQL][main-codeql] je uspešno opravil vseh **šest** analiznih opravil: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin in C#. GitHub je dogodek označil kot
  dogodek z oznako `dynamic`; dejanska konfiguracija privzete nastavitve ostaja
  **NI PREVERJENA** (glej [tabelo nastavitev](#historical-security-alert-snapshot-and-local-applicability)).
- Lokalni ponovni zagon pri isti reviziji je uspešno opravil **50** regresije infrastrukture
  (prejšnji posnetek spodaj je zabeležil 49). Celotno poročilo o izbiri je znova
  odkrilo **71** vnosov imenikov ekosistemov,/ki zajemajo **99** sledene
  datoteke manifestov in zaklepanja, **28** izvedljive enote in **43** člane, ki jih pokriva skupna zbirka.
  Poznejši PR-ji za začetniško pot so večinoma dokumentacija, vendar so štirje od njih

večinoma dokumentacijski, vendar so štirje od njih
(#1323, #1325, #1329 in #1332) spremenili tudi zvezke, kodo ali teste, PR
PR #1332 pa je spremenil register vzorcev. Te spremembe so nastale po dokazih sledilnika modulov, zbranih pred združitvijo; uspešni gostovani zagon na
zajema tudi njih. `main` Ta zagon ne dokazuje dostopa do ponudnikov v živo, vedenja grafičnih orodij ali podpornih tehnologij, zasebnosti datotek žetonov v sistemu Windows ali vsakega vdelanega
primera v dokumentaciji.
Moduli 00, 01 in 12 nimajo gostovane izvedbene enote; njihovi dokazi so
prejšnja lokalna preverjanja in preverjanja v vrstici, zabeležena zgoraj, ne pa gostovana matrika.
Moduli 00, 01 in 12 nimajo gostovane izvedbene enote; njihovi dokazi so
prejšnja lokalna preverjanja in preverjanja v vrstici, zabeležena zgoraj, ne pa gostovana matrika.

### Zgodovinski dokazi pred združitvijo

V prejšnjem integriranem posnetku izvorne kode (`a76d99d1…`):

- **77** so prvotni kandidati za pregled ohranili izrecne razvrstitve.
- **71** odkritih vnosov imenikov ekosistemov/zajema **99** sledeni manifesti
  in datoteke zaklepanja.
- **28** izvorne izvedbene enote pokrivajo same sebe in **43** člane skupne zbirke;
  noben od teh 71 vnosov ni tiho izpuščen.
- **49** regresije infrastrukture so bile uspešne, vključno z dejansko pokritostjo YAML za Dependabot,
  samostojnim usmerjanjem odjemalca,/ostraničenjem,/usmerjanjem pomožnih programov in potmi sledene rešitve
  .
- Ponovno ustvarjen statični popis je našel **72** deklaracije odvisnosti in
  razčlenjene **96** datoteke Python. Razčlenjevanje sintakse ni izvajanje programa.

Števila uporabljajo različne, izrecno navedene imenovalce. Skupna zbirka se ne šteje znova
za vsak produkcijski projekt. Vsi primeri Markdown v vrstici se ne izvajajo v
poteku dela; ločenih dokazov za štiri jezike v modulu 01 ne smemo
prikazovati kot pokritost gostovane matrike.

Natančni seznami argumentov za namestitev/gradnjo/in preizkus za vsako enoto se hranijo v
[registru vzorcev](../../.github/samples.json) in so pojasnjeni v
[dokumentaciji izvajalnika](.github/scripts/README.md). Manjkajoči ukazi, ne ničelni
izhodi in prazno odkrivanje testov povzročijo napako, ne pa preskoka.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Zgornji ukaz ustvari lokalno poročilo o izbiri; ustvarjenih dnevnikov
ali overjenih izvozov ne smete potrditi. Prevajanje sintakse Python ni gradnja paketa,
uspešno izbiranje pa ne pomeni uspešne matrike aplikacije.

Prvi [integracijski zagon][initial-ci] je odpovedal zaradi napačne poti do rešitve modula 04
in manjkajočih prejšnjih manifestov modula 08/10. Slednje so zagotovile njihove migracije. Drugi zagon je potrdil napako poti do rešitve. Napaka je bila
popravljena
v PR #1281, skupaj z regresijskim testom, ki odpove pred popravkom. Drugi
zagon je uspešno opravil ostalih 28 opravil, vključno z nadomestitvami modula 08/10.
Popravljeni [zagon združenega izvornega drevesa][final-ci] je preveril revizijo pred združitvijo
`a76d99d1…`: **USPEŠNO, uspešnih je bilo 29 od 29 opravil**. Ta so obsegala opravilo za odkrivanje
in infrastrukturo ter vseh **28 izvornih izvedbenih enot**. Nobeno opravilo ni bilo
v čakanju, preklicano, neuspešno ali preskočeno, ko smo prebrali končni rezultat. Dokumentirani
preskoki testnih primerov, kot je primer z aktivno zbirko podatkov, še vedno veljajo; uspešna opravila ne
dokazujejo pokritosti integracij v živo ali vseh primerov vdelane dokumentacije.

### Zgodovina integracije

PR-ji modulov so bili pripravljeni kot izvorni nizi in neodvisni PR-ji, nato združeni
v `main` 3. decembra 2026. Prejšnji vrstni red pregleda je ohranjen za
referenco:

- Izvorni niz **1287**: [#1278][pr1278] nato [#1284][pr1284].
- Izvorni niz **1299**: [#1279][pr1279], [#1289][pr1289], nato [#1301][pr1301];
  Zbirka .NET v modulu 04 uporablja pomožni program modula 03.
- Izvorni niz **1300**: [#1277][pr1277] nato [#1290][pr1290].
- Preostali PR-ji modulov so bili neodvisni. Posodobitve zgodovinske dokumentacije v korenu
  so v [#1280][pr1280]; to poročilo in infrastruktura CI pa v
  [#1281][pr1281].

Osnova niza/vrstni red/glava/varovala čakalne vrste so bila preverjena pred registracijo, natančni
pogoji po dejanju pa preverjeni po njej. Registracija niza **ni** sama po sebi združila
PR-jev, omogočila samodejne združitve, zavrnila opozoril, ponovno postavila veje drugih lastnikov na novo osnovo ali spremenila
nastavitvah. Nadaljnje združitve so zabeležene v zgodovini PR-jev.

## Dokumentacija in preostalo delo operaterjev

Prvotno potrjene manjkajoče lokalne reference in neveljavne cilje
so popravili ali odstranili v PR-jih ustreznih modulov. Nadomestne povezave so
preverili, ne ugibali. Dostopno omejeni/pogojni cilji ostajajo
izrecno nepreverjeni. Dokazi omejenega preverjanja lint niso trditev, da je celotno skladišče brez napak:
ohranjene ugotovitve oblikovanja, zlasti predolge vrstice v modulih 01/02/04 in
nekaj naprednega gradiva, so navedene v posameznih PR-jih. Celovito preverjanje povezav Markdown pred združitvijo je razrešilo
lokalnih referenc **818** v **174
dokumentih**. Od **449 zunanjih ciljev**, **441** jih je bilo dosegljivih; osem jih ostaja
nepreverjenih zaradi zavrnjenih/pogojnih odzivov, časovnih omejitev omrežja ali dveh
strani družbene navigacije GitHub, ki anonimno vračata HTTP 404. Sidra, neobdelani HTML,
URL-ji izvajalnega okolja in vedenje uporabniškega vmesnika ob prijavi niso bili potrjeni. Ločeno lokalno preverjanje
angleških dokumentov ob tej osvežitvi (zunaj `translations/` in
`translated_images/`) je našlo **1.520 lokalnih sklicev na datoteke** v **175 dokumentih**
in nobenega dejansko manjkajočega cilja; edini označeni element je lažno pozitivno zaznavanje v bloku kode
v `03-GettingStarted/10-advanced/README.md`. Uporabljena je bila drugačna
metoda štetja kot pri zgornjih zgodovinskih številkah, zato ti dve množici nista
primerljivi; zunanje povezave niso bile ponovno preverjene in ostajajo **NEPREVERJENE**
v združenem stanju.

Vsako spremenjeno angleško izvorno datoteko Markdown je treba po pregledu znova prevesti. Vsak
PR modula in začetniške poti navaja natančne izvorne poti; omejeni
končni `retranslation-paths.json` vsebuje združeni seznam za migracijske PR-je. Ta
osvežitev spreminja tudi `README.md`, `changelog.md` in `REMEDIATION_REPORT.md`.
Ne urejajte ročno ustvarjenih prevodov. Ob `main` objavi `5fea3b7`, nobena objava ni
spremenila `translations/` od 2. decembra 2026, zato prevedene kopije zaostajajo za
združenimi angleškimi spremembami. Samo `samples-ci.yml` je vključeno v
`.github/workflows/`; prevajalski potek dela, ki `AGENTS.md` se sklicuje na
ga v tem izvodu ni. Vzdrževalci morajo potrditi vzdrževani
postopek Co-op Translator, namesto da predpostavljajo, da je bilo prevajanje znova izvedeno.

Preostala opravila mora izvesti pooblaščeni vzdrževalec ali odobreno okolje:

1. Zdaj, ko so bili PR-ji združeni, znova zaženite vse paginirane izvoze opozoril in sveže
   izvorne preglede varnostnih priporočil ter jih primerjajte z zgornjim zgodovinskim posnetkom.
   Združenih popravkov ne obravnavajte kot zaprtih opozoril. Preden kar koli zavrnete, uskladite tri
   zapise, ki so bili zastareli že v osnovnem stanju.
2. Potrdite pregledovanje skrivnosti, zaščito ob potisku, nastavitve varnostnih posodobitev in
   dejansko pokritost s CodeQL. Pri občutljivem poročanju upoštevajte MSRC.
3. Dokončajte preverjanja delujočega izdajatelja/PKCE/CIMD, baze podatkov/RLS, modela, oblačnega/posredniškega strežnika, uporabniškega vmesnika in
   preverjanja uvajanja z odobrenimi viri in poverilnicami. Ponaredkov
   ali lokalnih testnih okolij ne obravnavajte kot teh integracij.
4. Preverite omejitve nadaljnjih SDK-jev in blokirane dokaze pregledovalnika ter pred trditvijo o popolni skladnosti preverite
   celoten nabor preskusov skladnosti.
5. Znova ustvarite prevode po vzdrževanem postopku in potrdite, da se je
   izvedel, saj združene angleške spremembe še niso odražene v prevodih.

**Na kratko:** so spremembe migracije in začetniške poti združene v
`main`. Ob `5fea3b7`, je preverjanje gostovanega vzorca (29 od 29 opravil) in CodeQL
(šest od šestih analiz) uspešno; učni primeri prve stranke imajo zdaj delujoče nadomestne možnosti brez povezave, preostale vrzeli pa so zabeležene. Trenutno
stanje zavihka Varnost za to poročilo ni bilo ponovno preverjeno: 182 odprtih opozoril
v zgodovinskem posnetku je nastalo pred združitvami in ne predstavlja trenutnega števila.
Potrditev uvajanja, pregledovalnika in protokola
ni bila dokončana **.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->