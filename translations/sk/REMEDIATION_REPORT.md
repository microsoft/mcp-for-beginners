<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Správa o náprave učebného plánu MCP

## Záver a rozsah

**Stav aktualizovaný 3. decembra 2026 podľa `main` pri
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Migračné PR opísané nižšie
(#1277 až #1302) a PR pre začiatočnícku cestu (#1318 až #1332) sú
zlúčené do `main`; pri kontrole tohto stavu neboli otvorené žiadne ďalšie PR. Príklady prvej strany
sú zamerané na MCP `2026-07-28`, s dôkazmi natívneho vykonávania offline pre
nižšie uvedené rozsahy. Toto **nie je bezpečnostná previerka ani certifikácia každého
SDK, nasadenia, externej integrácie či úryvku dokumentácie**.

Pôvodný audit sa začal pri `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Kombinovaná revízia validácie zdrojov je
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dôkazy pre jednotlivé moduly nižšie boli
zaznamenané podľa týchto revízií spred zlúčenia a sú **historické**; aktuálne
hosťované dôkazy nájdete v časti [CI, pokrytie aktualizácií a
reprodukcia](#ci-update-coverage-and-reproduction). Táto správa nahrádza
tvrdenia o stave migrácie v datovanom [historickom audite](AUDIT_REPORT.md);
neprepisuje pôvodné výsledky tohto auditu.

Moduly **00 až 12** sú pokryté. Vygenerované `translations/` a
`translated_images/` neboli upravované ani započítané medzi programy prvej strany.
Nezmenené exporty autentifikovaných bezpečnostných údajov, úplný register upozornení, dôkazy o zabezpečení zdrojov
a podrobné záznamy príkazov zostávajú v obmedzene prístupných artefaktoch relácie, nie v
tomto verejnom repozitári.

## Oficiálna základňa

Oficiálne vydania/zdrojov špecifikácie boli skontrolované 2. – 3. decembra 2026. Úplná história vydaní špecifikácie neobsahovala novšiu stabilnú revíziu ani
novšiu RC. Staršia verzia
nie je konečnou revíziou. `2026-07-28-RC` nie je konečnou revíziou.

| Komponent                            | Zistený cieľ                                          | Oficiálny dôkaz                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, finálna                                      | [Špecifikácia][spec], [vydanie][spec-release], [zoznam zmien][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Vydanie][python-release]                                                                  |
| TypeScript SDK                       | Modulárny klient/server/jadro `2.4.0`; adaptér Node `2.1.2` | [Vydanie][typescript-release]                                                              |
| Starší monolitický balík TypeScript | `@modelcontextprotocol/sdk` vydanie `1.32.2`             | [Vydanie][legacy-typescript-release]; nejde o monolitické SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Vydanie][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Vydanie][rust-release]                                                                    |
| Go                                   | Neuplatňuje sa                                           | Žiadny sledovaný zdrojový kód Go ani `go.mod` v rozsahu                                                  |
| MCP Inspector                        | Oficiálne vydanie zdroja `2.17.0`                         | [Vydanie][inspector-release]; vykonanie zdrojového kódu, nie úspešná inštalácia artefaktu npm |
| Bezpečnosť / autorizácia             | Revízia `2026-07-28`                                    | [Bezpečnostné pokyny][security-spec], [autorizácia][authorization-spec]                    |

Testované nástroje zahŕňali Node `26.14.0`, CPython `3.13.17`, súpravu SDK .NET `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`a Rust `1.100.1`.
Ide o **testované verzie**, nie o dôkaz, že funguje každá deklarovaná minimálna verzia runtime
Nástroje a prostredia boli izolované; neboli zmenené žiadne globálne runtime, poverenia,
bezpečnostné nastavenia ani overovanie certifikátov.

## Historický stav bezpečnostných upozornení a miestna použiteľnosť

> **Historický stav, nie aktuálny stav upozornení.** Všetky údaje v tejto časti
> boli zhromaždené 3. decembra 2026 približne od 02:00 do 02:32 UTC, pred
> zlúčením migračných PR. Aktuálny stav upozornení nebol pre túto
> správu znovu overený a tu sa netvrdí. Zlúčené zmeny nedokazujú, že je niektoré
> upozornenie GitHub uzavreté. Oprávnený správca by mal skontrolovať kartu Security
> a znova spustiť stránkované dotazy (pozri [zostávajúce úlohy
> prevádzkovateľa](#documentation-and-remaining-operator-work)).

Záverečný stránkovaný zber cez API z **3. decembra 2026, približne o 02:00
UTC**, najprv vrátil rovnakých **185 ID záznamov** ako pôvodný
zber. Zhromaždili sa všetky strany. Dôležité je, že koncový bod, ktorého dotaz obsahoval
`state=open` zahŕňal **jeden záznam, ktorý už bol 23. októbra označený ako opravený**. Nezávislý
opakovaný dotaz potvrdil tento nesúlad. Počítaním skutočných stavov záznamov sa zistilo
184 otvorených upozornení **nie 185. Historický export sa uchováva**, bez tichého odstránenia opraveného záznamu. Záverečný dotaz o
02:32 UTC **vrátil**
182 otvorených záznamov a tento už opravený záznam **Priame**. jednotlivé čítania cez API potvrdili, že ďalšie dva kritické záznamy, ktoré boli pri základnom stave zastarané, sa opravili
o 02:28 UTC. Uzavretie sa nepripisuje migračným PR, ktoré v tom čase ešte neboli
zlúčené.
základnom stave zastarané

| Závažnosť  | Predtým otvorené | Napokon otvorené | Nové položky mimo pôvodného rozsahu, zistené lokálne | Opravené počas auditu, no zastarané už pri základnom stave | Stále v pôvodnom rozsahu, zistené lokálne |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritické  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Vysoké      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Stredné    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Nízke       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Spolu** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Ide o **počty inštancií upozornení**, nie jedinečné oznámenia ani preukázané cesty zneužitia
Pri zosúladení sa porovnal rozsah uvedený pri každom oznámení s pôvodnými
a potvrdenými integračnými súbormi zámkov:

- **75** inštancií má zachované balíky mimo pôvodných rozsahov.
- **98** inštancií má balíky, ktoré chýbajú v znovu vytvorených stromoch závislostí.
- **9** inštancií sa týka odstránených zastaraných manifestov pribalených závislostí.
- **záznamy, ktoré boli spočiatku otvorené,** už boli v základnom stave vyriešené a GitHub ich počas snímky
  označil ako opravené.
- **Ďalší opravený záznam** bol tiež vyriešený už v základnom stave.

Neprítomnosť nie je výsledok testu: dôkazy o náhradných programoch sú zaznamenané
samostatne. Miestne porovnanie rozsahov nie je nová kontrola všetkých oznámení, ich
ignorovanie ani uzavretie na GitHube. Počty v oznamovacom paneli sa zhodovali s príslušnými
skutočnými otvorenými stavmi, nie s nefiltrovanými počtami vrátených riadkov.

| Zdroj alebo nastavenie                  | Zistený výsledok ((snímka))                   | Zostávajúca úloha                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Otvorené upozornenia Dependabot / zamietnuté        | `182` / `0`; vrátil sa aj jeden ďalší opravený záznam | Po zlúčení PR znova spustiť stránkovaný dotaz a skontrolovať aktuálne stavy                  |
| Otvorené upozornenia kontroly kódu          | `0`                                          | Z prázdneho zoznamu nemožno vyvodiť, že konfigurácia skenera je úplná                            |
| Oznámenia repozitára              | `0`                                          | Nie je dôkazom, že neexistujú nezverejnené chyby                                               |
| Upozornenia skenovania tajných údajov             | **NEOVERENÉ**, HTTP `404`                   | Správca musí rozlíšiť nedostupný prístup od vypnutého skenovania                  |
| Otvorené PR vytvorené nástrojom Dependabot       | `0`                                          | Opravné PR boli pripravené manuálne, nie robotom                                   |
| Konfigurácia predvoleného nastavenia CodeQL | **NEOVERENÉ**, HTTP `403`                   | Správca musí skontrolovať účinné nastavenia                                             |
| Bezpečnostné aktualizácie / nastavenia upozornení | **NEOVERENÉ**, HTTP `404`                   | Nastavenia neboli zmenené                                                                  |
| Súkromné nahlasovanie                  | API vrátilo `enabled: false`                | Postupujte podľa [SECURITY.md](SECURITY.md) a MSRC; bez schválenia nepovoľujte alternatívu |

Súkromný **register 185 upozornení** uchováva všetkých 182 záznamov, ktoré boli pri
snímke otvorené, a tri opravené záznamy, ktoré už boli zastarané v základnom stave. Obsahuje zdrojové/ID,
GHSA/CVE, CVSS, balík,/ekosystém, manifest a riadky základného stavu, vzorku, dotknutý
rozsah, prvú opravenú verziu, vzťah závislosti, stav PR od robota, vek v UTC,
základný stav,/aktuálne verzie, stav na GitHube, skupinu opráv a vyriešenie. Chýbajúce údaje z API sú výslovne označené ako
NEOVERENÉ **Tri záznamy zastarané už v základnom stave sa**. nepripisujú týmto zmenám a neboli zamietnuté. Žiadne živé uzavretie sa nepripisuje
tejto práci.
skupiny nápravy závislostí

### Skupiny nápravy závislostí

Všetkých osem nižšie uvedených PR bolo zlúčených do `main` 3. decembra 2026.

| Rozsah                     | Počet pôvodných inštancií, ktoré boli novo riešené | Bezpečnostné PR     | Aktuálna migrácia |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03 vrátane Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Úplná migrácia modulu 04 (#1301) nahrádza minimálnu aktualizáciu starej závislosti
aktualizácia (#1282); obe boli zlúčené. Počty inštancií zodpovedajú zosúladeniu s pôvodnými rozsahmi
zaznamenanému v snímke vyššie a nie sú aktuálnym počtom upozornení.

## Sledovanie migrácie a natívneho vykonávania

Všetky PR v tejto tabuľke sú zlúčené do `main` (3. decembra 2026). Miestne
dôkazy boli zaznamenané pre zdrojový kód jednotlivých PR spred zlúčenia, nie pre `main`; neskoršie
hosťované spustenie z `main` je opísané v časti [CI, pokrytie aktualizácií a
reprodukcia](#ci-update-coverage-and-reproduction). **ÚSPECH** znamená, že uvedená
miestna kontrola prešla pri zaznamenanom zdrojovom kóde. Simulované poskytovateľmi testujú integráciu SDK
bez toho, aby preukázali prístup k živým poskytovateľom. Zdieľané sady testov a prekrývajúce sa
natívne/kontroly Inspector sa nesmú sčítavať ako nezávislé počty aplikácií.
kontroly Inspector sa nesmú sčítavať ako nezávislé počty aplikácií.

| Modul | Úkon a dôkazy                                                                                                                                                                                                                   | Zlúčené PR       | Výslovné obmedzenie                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Opravené hostiteľské/klientske/tvrdenia o rolách modelov, zisťovaní, MRTR, federácii a riadení údajov; štyri miestne referencie a kontrola rozsahu Markdown lint prešli                                                                                           | [#1293][pr1293] | Tri diagramy skontrolované v zdrojovom kóde, nie vykreslené                                                                                  |
| 01     | Nahradené vymyslené/zastarané API pre štyri jazyky; C#/kompilácia Java, Python/načítanie JS/kontrola syntaxe prešla; 36 obmedzených výmen cez skutočné spojenie; záverečné kontroly schémy JSON                                                                                | [#1302][pr1302] | Vložené príklady boli testované samostatne; úplná zhoda s upstreamom nie je certifikovaná                                                    |
| 02     | Aktuálne lekcie OAuth/o bezpečnosti a ukážka oficiálneho SDK s ochranou; čistá inštalácia npm/zostavenie, 21 testov, samostatný chránený zoznam Inspector/dve volania                                                                                      | [#1284][pr1284] | Prehliadač/poskytovateľ/CIMD/cloudová integrácia a záverečná kontrola upozornení zostávajú neoverené                                          |
| 03     | Obnovenie všetkých 14 koreňových balíkov npm; 13 zostavení a kontrola syntaxe JS, šesť cielených sád testov a 14 centrálnych kontrol protokolu; sedem zostavení .NET/zdieľaný test smoke; šesť koreňových projektov Java/19 testov; šesť natívnych skupín Rust; 46 kontrol Python                              | [#1289][pr1289] | Pri spustení podradeného procesu Python nastal časový limit; úplné opakovanie bez zmien prešlo; živé modely/identita/editor/nasadenie neoverené |
| 04     | JS/TS štyri skutočné testy protokolu; Python/stránkovanie, päť testov a obaja zdokumentovaní klienti; samostatný .NET a spravovaný HTTP smoke test Aspire; tri testy Java a čisté overenie; osem operácií Inspector                                | [#1301][pr1301] | Údaje o dokončení sú výslovne simulované; nasadenie v cloude a záverečná aktualizácia auditu npm zostávajú neoverené                              |
| 05     | Staré skryté kanály nahradené explicitnými aktuálnymi tokmi, volaniami spravovanými poskytovateľom a spustiteľnými príkladmi; 31 kontrol Python, štyri testy Java, offline kontroly notebooku a päť operácií Inspector                                      | [#1285][pr1285] | Živé Azure/Foundry/vyhľadávanie/sprostredkovatelia/kvalita a skenovanie NVD neoverené                                                             |
| 06     | Nahradené vymyslené rozhrania štandardnej knižnice/pre príspevky obmedzeným serverom CSV so skutočnými údajmi; šesť testov, zdokumentovaný klient a zoznam Inspector/volanie filtra prešlo                                                                                   | [#1296][pr1296] | Prístup k URL/súboru; publikovanie a ďalšie platformy neoverené                                                                 |
| 07     | Nahradené nepodporované API/štatistické/tvrdenia o súlade tromi syntetickými scenármi podloženými zdrojovým kódom; deväť testov, klient a zoznam Inspector/bez straty desatinných miest pri volaní                                                                  | [#1298][pr1298] | Bez klinickej validity ani živého/finančného/nároku poskytovateľa; podpora revízií externým serverom neoverená                          |
| 08     | Nedokončený pseudokód nahradený aktuálnym vyhľadávaním dokumentov a pracovným postupom klienta; sedem nových testov, šesť zachovaných testov SQLite sidecar a zoznam Inspector/úspešné volanie vyhľadávania                                                               | [#1297][pr1297] | Sidecar je bežný pomocný nástroj v Pythone, nie koncový bod MCP                                                                     |
| 09     | Odstránený Chainlit/Semantic Kernel `mcp<2` prekážka; aktuálny predvolený lokálny stdio/HTTP a ohraničené CLI na tvorbu študijných plánov; 11 kontrol unittest, kompilácia a zdokumentované príkazy prešli                                                           | [#1286][pr1286] | Verejný koncový bod Learn odmietol moderné zisťovanie; voliteľná explicitná spätná kompatibilita je samostatná                        |
| 10     | Zjednotené laboratóriá aktuálneho SDK a odstránené zastarané pribalené stromy Inspector; 17 testov v prostrediach pip uzamknutých hashmi a zmrazených prostrediach uv; skutoční poslucháči, Chromium, dočasný Git a zachytené spustenie editora; dôkazy z CLI a skutočného grafického rozhrania Inspector | [#1290][pr1290] | Živé odvodzovanie, autentifikovaný Toolkit/používateľské rozhranie Copilot, externý klon a skutočné grafické rozhranie editora neoverené                             |
| 11     | Pridaná jedna kanonická databáza/aplikácia RAG pre 13 lekcií; 39 testov prešlo, jeden test so živou databázou preskočený; regresný test skutočného zisťovania a kontroly nástrojov Inspector                                                                                 | [#1283][pr1283] | Živý PostgreSQL/RLS, identita, vkladania, nasadenie a záťaž neoverené                                                     |
| 12     | Opravené nastavenie nástrojov a kompatibilita/bezpečnostné hranice; miestne a externé ciele prešli; existujúca kalkulačka a surové moderné kontroly prešli                                                                                   | [#1288][pr1288] | Aktuálne používateľské rozhranie aplikácie/OAuth/cloudové kroky neboli vykonané                                                                                 |

Obmedzený aktuálny inventár dopĺňa pôvodných 77 kandidátskych koreňových adresárov
o novozavedené zdieľané sady a náhradné príklady. Zaznamenáva
deklarované závislosti oddelene od testovaných prostredí a pozorovaného správania
protokolu. Dokumentačné lekcie, súhrnné koreňové adresáre, notebooky, pomocné nástroje, klienti a
odstránené spúšťacie balíky sa neuvádzajú ako samostatne spustiteľné servery.
Deklarácie aktuálneho SDK a súbory zámkov sú zachované kvôli reprodukovateľnosti vo vzťahu k
zaznamenaným natívnym dôkazom, nie ako trvalé záruky kompatibility. Stará
predvolená hodnota modulu 09 už nemá `mcp<2` obmedzenie. Žiadna zachovaná deklarácia
nebráni oprave pôvodných rozsahov upozornení; tento záver nenahrádza
zablokované nové kontroly odporúčaní. Súkromný inventár rozhodnutí o pripnutých verziách
rozlišuje skutočné deklarácie SDK od všeobecných výsledkov vyhľadávania názvov projektov alebo
vlastností.

## Zmeny protokolu a bezpečnostných pokynov

| Požiadavka             | Implementované alebo otestované                                                                                                             | Obmedzenie                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Bezstavové jadro          | Skutočné zisťovanie; požiadavka `_meta`, identita servera, úplné výsledky; bez zastaraného úvodného rokovania/hlavička relácie v testovaných moderných cestách        | Nie je to vyčerpávajúca sada testov zhody s upstream SDK                                                            |
| Prenos               | Natívni klienti stdio a Streamable HTTP/servery; moderné smerovanie HTTP/kontroly výsledkov                                                  | Proxy, prehliadač, nasadenie a pravidlá pôvodu v produkcii vyžadujú overenie špecifické pre dané prostredie              |
| MRTR                    | Skutočné rozlíšenie vstupov na strane klienta/integrácia poskytovateľa, typované odpovede a chránený stav v príslušných ukážkach                 | Integrita neznamená jednorazové použitie ani idempotenciu účinkov; presné oprávnené opakovanie môže účinok zopakovať |
| Dôkazy zisťovania      | Klienti v Pythone explicitne odosielajú zisťovanie, overujú `DiscoverResult`, potom ho preberajú                                                   | Vynútený režim `discover()` samotný môže vrátiť syntetické údaje z vyrovnávacej pamäte a nie je dôkazom prenosu po sieti                       |
| Správanie/vyrovnávacej pamäte výsledkov   | Surové kontroly pokrývajú `resultType`, polia vyrovnávacej pamäte, identitu servera, deterministický výpis a neplatné/chýbajúce vstupy v pomenovaných sadách       | Normalizácia Inspector nie je dôkazom pre každé surové pole                                                 |
| Stránkovanie              | Nemenný katalóg 12 zdrojov, stránky po štyroch položkách, overovanie kurzora, čitateľné záznamy a zastarané/chyby neplatného kurzora                  | Bez tvrdenia o sémantike snímok pre viac zapisujúcich v produkcii                                                      |
| Zastarané funkcie     | Vzorkovanie/Koreňové adresáre/Rozlíšenia protokolovania, aktuálne náhrady, odbery s výslovným súhlasom/označenie rozšírení progress a Tasks                | Bez tvrdenia, že každé voliteľné rozšírenie bolo nasadené alebo otestované                                            |
| OAuth a autorizácia | Zodpovednosti servera zdrojov a klienta/poskytovateľa, cieľová skupina/vydavateľ/kontroly rozsahov, žiadne preposielanie tokenov, CIMD/PKCE/pokyny SSRF | Integrácia interaktívneho vydavateľa a produkčné viacnásobné tenantové ovládacie prvky neoverené                              |
| Dôvera a vedľajšie účinky  | Autorizácia viazaná na volajúceho, ohraničené vstupy, najmenšie oprávnenia, nedôveryhodný obsah nástrojov a pokyny na zosúladenie                      | Bez všeobecného tvrdenia, že obslužné objekty, anotácie alebo filtre obsahu vynucujú autorizáciu                         |

Vyhľadávanie zastaraných vzorov v sledovanom zdrojovom kóde prinieslo **19** výsledkov, ktoré boli klasifikované
a nie bezhlavo odstránené: štyri platné volania C# stdio-builder, šesť tvrdení, že
hlavičky relácie chýbajú, jedno vložené tvrdenie o metóde vzorkovania MRTR, jedna inicializácia generátora
kľúčov RSA a sedem použití/testov triedy SDK `ClientSession`
. Tieto výsledky nedokazujú správanie zastaranej komunikácie po sieti. Historické porovnania,
explicitné režimy externej kompatibility, aliasy CLI a vysvetlenia zastaraných funkcií
zostávajú zámerne označené.

Cielená nezávislá statická kontrola zmenených hraníc dôvery v produkčnom kóde
neuviedla **žiadne nové vysoko dôveryhodné zraniteľnosti zdrojového kódu v kontrolovanom
rozsahu**. Nešlo o hodnotenie zabezpečenia celej základne, behu, závislostí, nasadenia ani formálne hodnotenie
zabezpečenia. Obmedzené dôkazy zachovávajú obmedzenia okrajových prípadov SDK; žiadne
citlivé zistenie nebolo zverejnené ako verejné bezpečnostné upozornenie.

## Dôkazy a nedostatky skenovania

| Kontrola                           | Aktuálne dôkazy                                                                                                              | Upresnenie                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Pôvodné rozsahy upozornení GitHub    | Všetkých 185 pôvodných ID zosúladených so snímkou z 3. decembra: 182 otvorených a tri zastarané opravené už v základnej verzii; 182 sa lokálne stalo bezpredmetnými       | Historické, nie aktuálny stav upozornení; nejde o pokrytie nových odporúčaní ani o živé uzavretie pripísané tejto práci         |
| Audity npm                      | Niekoľko auditov v určenom rozsahu prešlo; viaceré záverečné obnovenia vrátili chybu HTTP `429`; zachované priame zlyhania TLS koncového bodu            | **NEOVERENÉ** tam, kde zlyhali; skoršie grafy zamerané len na bezpečnosť nie sú výsledkami auditu modernej migrácie             |
| NuGet                           | Dvanásť skenovaní projektov nezistilo známe zraniteľnosti v kontrolách kompilovaných vlastníkov                                           | Nie je to dôkaz zabezpečenia všetkých aplikácií                                                                        |
| Cargo                           | Šesť natívnych auditov prešlo po náprave; informatívne upozornenia na údržbu zostali zachované                                       | Zhody s odporúčaniami a počty inštancií upozornení GitHub sú odlišné metriky                                     |
| Java dependency-check           | Databáza NVD/Prístup k API neúplný                                                                                            | **NEOVERENÉ**, nejde o čistý sken                                                                             |
| Python                          | Zachované skoršie dôkazy natívneho auditu; nové pripnuté prostredia sa obnovia a prejdú `pip check`                                  | Konzistentnosť závislostí nie je skenovaním zraniteľností; skoršie výsledky nepotvrdzujú bezpečnosť každého konečného prostredia |
| Voliteľné zostavenie zdrojového kódu Inspector | Výslovné prepísania v module 10: audity koreňového projektu, webovej aplikácie a spúšťača vrátili nulu; obnovenie samostatného podprojektu CLI zlyhalo `429`/TLS | Vydanie zdrojového kódu, publikácia npm, CLI, grafické rozhranie a audit celého stromu sú samostatné tvrdenia                           |
| CodeQL                          | Kontroly PR modulu 03 prešli piatimi jazykovými analýzami; [`main` spustenie na `5fea3b7`][main-codeql] prešlo všetkými šiestimi (pridáva Actions)   | Pozorované spustenia nedokazujú konfiguráciu celého úložiska; nastavenia predvoleného režimu **NEOVERENÉ**       |
| Tajomstvá                         | Záverečný sken pracovného stromu s redakciou našiel jeden nezmenený, expirovaný laboratórny JWT; žiadne potvrdené živé poverenie; API nedostupné         | Nie je to kontrola platnosti živých poverení ani úplné skenovanie histórie; neprebehla rotácia ani prepísanie histórie                      |

Kontroly CLI Inspector použili oficiálny zdrojový commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Verzia `2.17.0` spustenia bola
určená podľa tohto zdrojového kódu. Zhodu s publikáciou npm nebolo možné overiť.
Modul 10 dokumentuje úzke, reprodukovateľné prepísania voliteľných nástrojov a samostatný
dôkaz z grafického rozhrania; tieto výsledky nepotvrdzujú čistý strom CLI použitý inde.

## CI, pokrytie aktualizácií a reprodukovanie

[PR #1281][pr1281] pridalo natívne overovanie filtrované podľa ciest, zisťovanie manifestov,
závislosti zdieľaných sád a pokrytie Dependabotom. Je zlúčené do
`main`.

### Aktuálne hostované dôkazy z `main`

Na `main` commite `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, ktorý zahŕňa všetky
PR migrácie a začiatočníckej cesty:

- Spustenie overovania [ukážky][main-ci] (udalosti push; [definícia
  pracovného postupu](.github/workflows/samples-ci.yml)) **úspešná: 29 z 29 úloh
  prešlo**. Patrí sem úloha výberu a **28 natívnych jednotiek vykonávania**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet a 9 pip). Žiadna nebola preskočená.
- Spustenie [CodeQL][main-codeql] prešlo všetkými **šiestimi** analytickými úlohami: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin a C#. GitHub uviedol
  udalosť ako `dynamic`; efektívna konfigurácia predvoleného režimu zostáva
  **NEOVERENÁ** (pozri [tabuľku nastavení](#historical-security-alert-snapshot-and-local-applicability)).
- Miestne opätovné spustenie na tom istom commite prešlo **50** regresné testy infraštruktúry
  (skoršia snímka nižšie zaznamenala 49). Úplná správa o výbere znova
  našla **71** položiek adresárov/ekosystémov pokrývajúcich **99** sledované
  súbory manifestov a zámkov, **28** spustiteľné jednotky a **43** členov pokrytých
  zdieľanou sadou.

Neskoršie PR začiatočníckej cesty sa týkajú prevažne dokumentácie, no štyri z nich
(#1323, #1325, #1329 a #1332) zmenili aj notebooky, kód alebo testy a
PR #1332 zmenilo register ukážok. Tieto zmeny prišli po dôkazoch modulu
zaznamenaných pred zlúčením; úspešné hostované spustenie na `main` ich zahŕňa.
Toto spustenie nedokazuje živý prístup k poskytovateľom, správanie grafických nástrojov ani
asistenčných technológií, ochranu súkromia tokenových súborov v systéme Windows ani každý vložený
príklad z dokumentácie.
Moduly 00, 01 a 12 nemajú hostovanú jednotku vykonávania; ich dôkazmi sú
skoršie miestne a vložené kontroly zaznamenané vyššie, nie hostovaná matica.

### Historické dôkazy pred zlúčením

V skoršej integrovanej snímke zdrojového kódu (`a76d99d1…`):

- **77** boli pôvodní kandidáti auditu výslovne klasifikovaní.
- **71** zistených položiek adresárov/ekosystémov pokrýva **99** sledované manifesty
  a súbory zámkov.
- **28** natívnych jednotiek vykonávania pokrýva seba a **43** členov zdieľanej sady;
  žiadna z týchto 71 položiek nie je potichu vynechaná.
- **49** regresných testov infraštruktúry prešlo vrátane skutočného pokrytia YAML Dependabota
  samostatného klienta/stránkovania/smerovania pomocného nástroja a sledovaných ciest
  riešení.
- Znovu vytvorený statický inventár našiel **72** deklarácie závislostí a
  analyzované **96** súbory v Pythone. Syntaktická analýza nie je vykonávaním programu.

Počty používajú rôzne, výslovne uvedené menovatele. Zdieľaná sada sa neopakuje
pre každý produkčný projekt. Vložené príklady Markdownu sa nespúšťajú všetky
v rámci pracovného postupu; samostatné dôkazy pre štyri jazyky v module 01 sa nesmú
uvádzať ako pokrytie hostovanou maticou.

Presné polia argumentov inštalácie/zostavenia/a testov pre každú jednotku sa udržiavajú v
[registri ukážok](../../.github/samples.json) a vysvetľujú sa v
[dokumentácii spúšťača](.github/scripts/README.md). Chýbajúce príkazy, nenulové
ukončovacie kódy a prázdne zistenia testov vedú k zlyhaniu, nie k preskočeniu.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Vyššie uvedený príkaz vytvorí miestnu správu o výbere; negenerované protokoly
ani autentifikované exporty neodovzdávajte. Kompilácia syntaxe Pythonu nie je zostavením balíka
a úspešný výber neznamená úspešnú maticu aplikácie.

Prvé [integračné spustenie][initial-ci] zlyhalo pre nesprávnu cestu riešenia modulu 04
a chýbajúcich starších manifestov modulu 08/10. Tie dodali ich
migrácie. Druhé spustenie potvrdilo chybu v ceste k riešeniu. Tá bola
opravená v PR #1281 a bol pridaný regresný test, ktorý pred opravou zlyháva. Druhé
spustenie prešlo v ďalších 28 úlohách vrátane náhrad modulu 08/10.
Opravené [spustenie kombinovaného zdrojového kódu][final-ci] overilo revíziu pred zlúčením
`a76d99d1…`: **ÚSPECH, prešlo 29 z 29 úloh**. Patrila sem úloha zisťovania
a infraštruktúry a všetkých **28 natívnych jednotiek vykonávania**. Žiadna úloha nebola
čakajúca, zrušená, neúspešná ani preskočená v čase načítania konečného výsledku. Zdokumentované
preskočenia testovacích prípadov, napríklad prípad so živou databázou, naďalej platia; úspešné úlohy
nedokazujú pokrytie živou integráciou ani každý vložený príklad z dokumentácie.

### História integrácie

PR modulov boli pripravené ako natívne sady a nezávislé PR a potom zlúčené
do `main` 3. decembra 2026. Pôvodné poradie kontroly sa zachováva ako
referencia:

- Natívna sada **1287**: [#1278][pr1278] potom [#1284][pr1284].
- Natívna sada **1299**: [#1279][pr1279], [#1289][pr1289], potom [#1301][pr1301];
  Sada .NET modulu 04 používa pomocný nástroj modulu 03.
- Natívna sada **1300**: [#1277][pr1277] potom [#1290][pr1290].
- Zvyšné PR modulov boli nezávislé. Aktualizácie historických dokumentov v koreňovom adresári
  sú v [#1280][pr1280]; táto správa a infraštruktúra CI sú v
  [#1281][pr1281].

Základ sady/poradie/hlavička/kontroly fronty sa vykonali pred registráciou a presné
následné podmienky sa overili potom. Registrácia sady sama osebe **nezlúčila** PR, nepovolila automatické zlúčenie, nezrušila upozornenia, nerebazovala vetvy iných vlastníkov ani nezmenila
žiadne
nastavenia. Následné zlúčenia sú zaznamenané v histórii PR.

## Dokumentácia a zostávajúce úlohy operátora

Pôvodne potvrdené chýbajúce lokálne odkazy a vyradené ciele boli
opravené alebo odstránené prostredníctvom PR príslušných modulov. Náhradné odkazy boli
skontrolované, nie odhadované. Ciele s obmedzeným prístupom/a podmienené ciele zostávajú
výslovne neoverené. Dôkazy z obmedzeného lintovania nie sú tvrdením, že je celé úložisko bez chýb: zachované zistenia týkajúce sa formátovania, najmä dlhé riadky v moduloch 01
tvrdenie: zachované zistenia týkajúce sa formátovania, najmä dlhé riadky v moduloch 01/02/–04 a
niektoré pokročilé materiály sú uvedené v jednotlivých PR. Kontrola odkazov Markdown pred zlúčením vyriešila
Kontrola odkazov Markdown pred zlúčením vyriešila **818 lokálnych odkazov** v **174
dokumentoch**. Z **449 externých cieľov**, **441** bolo úspešných; osem zostáva
neoverených z dôvodu odmietnutých/podmienených odpovedí, časových limitov siete alebo dvoch
navigačných stránok GitHubu vracajúcich anonymný stav HTTP 404. Kotvy, surový HTML kód, adresy URL za behu a správanie používateľského rozhrania po prihlásení neboli certifikované. Samostatná kontrola iba lokálnych odkazov
Samostatná lokálna
kontrola dokumentov v angličtine pri tomto obnovení (okrem `translations/` a
`translated_images/`) našla **1 520 lokálnych odkazov na súbory** v **175 dokumentoch**
a žiadny skutočne chýbajúci cieľ; jediná označená položka je falošne pozitívny výsledok pre blok kódu
falošne pozitívny výsledok v `03-GettingStarted/10-advanced/README.md`.
Použila inú metódu počítania než historické údaje uvedené vyššie, takže tieto dve skupiny nie sú
porovnateľné a externé odkazy, ktoré zostávajú **NEOVERENÉ**
pre zlúčený stav, znova nekontrolovala.

Každý zmenený zdrojový súbor Markdown v angličtine treba po kontrole znova preložiť. Každý
PR modulu a cesty pre začiatočníkov uvádza presné cesty k zdrojovým súborom; obmedzená
záverečná `retranslation-paths.json` poskytuje zjednotený zoznam pre PR migrácie. Toto
obnovenie mení aj `README.md`, `changelog.md` a `REMEDIATION_REPORT.md`.
Neupravujte ručne automaticky generované preklady. V `main` commite `5fea3b7`, žiadny commit
sa nedotkol `translations/` od 2. decembra 2026, takže preložené kópie zaostávajú za
zlúčenými zmenami v angličtine. Sledovaný je iba `samples-ci.yml` v rámci
`.github/workflows/`; prekladový postup, ktorý `AGENTS.md` odkazuje na
v tejto pracovnej kópii nie je prítomný. Správcovia musia potvrdiť udržiavaný
proces Co-op Translator namiesto predpokladu, že sa preklady znova vygenerovali.

Zostávajúce kroky si vyžadujú oprávneného správcu alebo schválené prostredie:

1. Teraz, keď sú PR zlúčené, znova spustite všetky stránkované exporty upozornení a nové
   natívne kontroly bezpečnostných odporúčaní a porovnajte ich s historickým prehľadom vyššie.
   Nepovažujte zlúčené opravy za uzavreté upozornenia. Pred akýmkoľvek zamietnutím zosúlaďte tri
   záznamy, ktoré sú zastarané vzhľadom na východiskový stav.
2. Potvrďte skenovanie tajomstiev, ochranu pri odosielaní zmien, nastavenia bezpečnostných aktualizácií a
   skutočné pokrytie CodeQL. Pri nahlasovaní citlivých problémov postupujte podľa MSRC.
3. Dokončite kontroly živého vydavateľa/PKCE/CIMD, databázového/RLS, modelu, cloudového/proxy, používateľského rozhrania a
   nasadenia pomocou schválených zdrojov a poverení. Nepovažujte makety ani slučkové testovacie zostavy za tieto integrácie.
   ani slučkové testovacie zostavy za tieto integrácie.
4. Preskúmajte obmedzenia nadväzujúcich SDK a dôkazy zablokovaných skenerov a overte
   úplný súbor testov zhody pred tým, než budete tvrdiť, že je dosiahnutá úplná zhoda.
5. Znova vygenerujte preklady pomocou udržiavaného postupu a potvrďte, že sa spustil,
   pretože zlúčené zmeny v angličtine sa v nich zatiaľ neodrážajú.

**Zhrnutie:** zmeny migrácie a cesty pre začiatočníkov sú zlúčené do
`main`. V `5fea3b7`pri (29 z 29 úloh) a CodeQL
(šiestich zo šiestich analýz) prebehli úspešne, ukážkové výukové príklady prvej strany majú aktuálne
funkčné offline náhrady a zostávajúce nedostatky sú zaznamenané. Aktuálny
stav karty Security nebol pre túto správu opätovne overený: 182 otvorených upozornení
v historickom prehľade predchádza zlúčeniam a nejde o aktuálny počet.
Úplná certifikácia nasadenia, skenerov a protokolov **nie je potvrdená**.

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
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->