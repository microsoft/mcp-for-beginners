<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Správa o náprave učebných materiálov MCP

## Záver a rozsah

**Stav aktualizovaný 3. decembra 2026 na základe `main` z
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Migračné PR opísané nižšie
(#1277 až #1302) a PR pre začiatočnícku cestu (#1318 až #1332) sú
zlúčené do `main`; v čase overenia tohto stavu neboli otvorené žiadne ďalšie PR. Príklady prvej strany sú určené pre MCP
; vykonanie natívne offline je doložené pre `2026-07-28`, pričom natívny offline dôkaz vykonania platí pre
nižšie uvedené rozsahy. Toto **nie je bezpečnostné schválenie ani certifikácia každého
SDK, nasadenia, externej integrácie či úryvku dokumentácie**.

Pôvodný audit sa začal pri `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Kombinovaná revízia validácie zdrojového kódu je
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dôkazy pre jednotlivé moduly uvedené nižšie boli
zaznamenané voči týmto revíziám pred zlúčením a sú **historické**; ; aktuálne
dôkazy hostované na [CI, pokrytie aktualizácií a
reprodukcia](#ci-update-coverage-and-reproduction). Táto správa nahrádza
tvrdenia o stave migrácie v datovanom [historickom audite](AUDIT_REPORT.md); nemení však
pôvodné výsledky tohto auditu.

Moduly **00 až 12** sú pokryté. Vygenerované `translations/` a
`translated_images/` neboli upravované ani započítané ako programy prvej strany.
Nezostrené exporty bezpečnostných údajov vyžadujúcich autentifikáciu, úplný register upozornení, dôkazy o bezpečnosti zdrojového kódu
a podrobné protokoly príkazov zostávajú v obmedzene prístupných artefaktoch relácie, nie v tomto verejnom
repozitári.

## Oficiálny základ

Oficiálne zdroje špecifikácií vydaní/boli skontrolované 2. až 3. decembra 2026. Úplná história vydaní špecifikácie neobsahovala novšiu stabilnú revíziu ani
novšiu RC. Staršie
nie je konečná revízia. `2026-07-28-RC` Komponent

| Zistený cieľ                            | Oficiálny dôkaz                                          | MCP                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| , finálna                                  | `2026-07-28`Špecifikácia                                      | [vydanie][spec], [zoznam zmien][spec-release], [Python SDK][spec-changelog]                |
| Vydanie                           | `mcp==2.3.0`                                             | [TypeScript SDK][python-release]                                                                  |
| Modulárny klient                       | server/jadro/; adaptér Node `2.4.0`Vydanie `2.1.2` | [Starší monolitický balík TypeScript][typescript-release]                                                              |
| vydanie | `@modelcontextprotocol/sdk` Vydanie `1.32.2`             | [; nejde o monolitické SDK][legacy-typescript-release]C `2.4.0`                         |
| SDK# Vydanie                               | `ModelContextProtocol` `2.4.0`                           | [Java SDK][csharp-release]                                                                  |
| Spring AI / Java                 | `2.2.0` / `2.1.0`                                        | [Spring AI][java-release], [Rust SDK][spring-release]                                          |
| Vydanie                             | `rmcp` `3.12.1`                                          | [Go][rust-release]                                                                    |
| Nevzťahuje sa                                   | V rozsahu nie je žiadny sledovaný zdrojový kód Go ani                                           | v rozsahu `go.mod` MCP Inspector                                                  |
| Oficiálne zdrojové vydanie                        | Vydanie `2.17.0`                         | [; vykonanie zdrojového kódu, nie úspešná inštalácia artefaktu npm][inspector-release]Zabezpečenie |
| autorizácia / Revízia             | Bezpečnostné usmernenia `2026-07-28`                                    | [autorizácia][security-spec], [Testované nástroje zahŕňali Node][authorization-spec]                    |

, CPython `26.14.0`, .NET SDK `3.13.17`runtime `10.0.404` /
, Temurin `10.0.15`, Maven `25.0.5.1+2`a Rust `3.9.16`Ide o `1.100.1`.
testované verzie **, nie dôkaz, že fungujú všetky deklarované minimálne verzie runtime**, . Nástroje a prostredia boli izolované; nezmenili sa žiadne globálne runtime, poverenia,
bezpečnostné nastavenia ani overovanie certifikátov.
Historická snímka bezpečnostných upozornení a lokálna použiteľnosť

## Historická snímka, nie aktuálny stav upozornení

> **Všetko v tejto časti.** bolo zhromaždené 3. decembra 2026 približne od 02:00 do 02:32 UTC, pred zlúčením
> migračných PR. Aktuálny stav upozornení sa pre túto správu znova neoveroval a
> netvrdí sa tu. Zlúčené zmeny nedokazujú, že je niektoré upozornenie GitHub
> uzavreté. Oprávnená osoba s právami správcu by mala skontrolovať kartu Zabezpečenie
> a znova spustiť stránkované dotazy
> pozri (zostávajúce úlohy operátora [a
> prácu](#documentation-and-remaining-operator-work)).

Záverečná stránkovaná kolekcia API z **3. decembra 2026, približne o 02:00
UTC**, najprv vrátila rovnakých **185 ID záznamov** ako pôvodná
kolekcia. Boli zhromaždené všetky strany. Dôležité je, že koncový bod dotazovaný s
`state=open` obsahoval **jeden záznam, ktorý už bol 23. októbra označený ako opravený**. Nezávislý
opakovaný dotaz potvrdil tento nesúlad. Počítaním skutočných stavov záznamov sa zistilo
184 otvorených upozornení **, nie 185. Historický export sa uchováva**, bez tichého odstránenia opraveného záznamu. Záverečný dotaz o
02:32 UTC **vrátil**
182 otvorených záznamov a tento už opravený záznam **Priame**. individuálne načítania API potvrdili, že ďalšie dva kritické záznamy, ktoré boli zastarané už v základnom stave, sa opravili
o 02:28 UTC. Žiadne uzavretie sa nepripisuje migračným PR, ktoré v tom čase ešte
neboli zlúčené.
Závažnosť

| Predtým otvorené  | Napokon otvorené | Nové prípady mimo pôvodného rozsahu podľa lokálnej kontroly | Základné zastarané záznamy opravené počas auditu | Stále v pôvodnom rozsahu podľa lokálnej kontroly | Kritické |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Vysoké  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Stredné      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Nízke    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Spolu       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Ide o** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

počty inštancií upozornení **, nie o jedinečné odporúčania ani preukázané cesty zneužitia**, Kontrola súladu porovnala rozsah uvedený pri každom odporúčaní s pôvodnými
a potvrdenými uzamykacími súbormi integrácie:
inštancií obsahuje zachované balíky mimo pôvodných rozsahov.

- **75** inštancií obsahuje balíky, ktoré chýbajú v regenerovaných stromoch závislostí.
- **98** inštancií sa týka odstránených zastaraných manifestov pribalených závislostí.
- **9** 2 záznamy, ktoré boli pôvodne otvorené,
- **už boli v základnom stave vyriešené a GitHub ich počas snímkovania** označil ako opravené.
  1 ďalší opravený záznam
- **bol tiež vyriešený už v základnom stave.** Neprítomnosť nie je výsledkom testu: dôkazy o náhradných programoch sú zaznamenané

samostatne. Lokálne porovnanie rozsahov nie je novým skenovaním všetkých odporúčaní,
odmietnutím upozornenia ani uzavretím na GitHube. Počty na banneroch push zodpovedali
skutočným otvoreným stavom, nie nefiltrovaným počtom vrátených riadkov.
Zdroj alebo nastavenie

| Zistený výsledok                  | snímka (Zostávajúca akcia)                   | Otvorené upozornenia Dependabot                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| ignorované / ; vrátený bol jeden ďalší opravený záznam        | `182` / `0`Po zlúčení PR znova spustite stránkovaný dotaz a skontrolujte aktuálne stavy | Otvorené upozornenia skenovania kódu                  |
| Z prázdneho zoznamu nemožno vyvodzovať úplnosť konfigurácie skenera          | `0`                                          | Odporúčania pre repozitár                            |
| Nie je dôkazom, že neexistujú nezverejnené chyby              | `0`                                          | Upozornenia skenovania tajomstiev                                               |
| NEOVERENÉ             | **HTTP**, Správca musí rozlíšiť nedostupný prístup od vypnutého skenovania `404`                   | Otvorené PR vytvorené nástrojom Dependabot                  |
| Opravné PR boli pripravené manuálne, nešlo o PR od bota       | `0`                                          | Konfigurácia predvoleného nastavenia CodeQL                                   |
| NEOVERENÉ | **HTTP**, Správca musí skontrolovať účinné nastavenia `403`                   | Aktualizácie zabezpečenia                                             |
| nastavenia upozornení / NEOVERENÉ | **HTTP**, Nastavenia sa nemenili `404`                   | Súkromné oznamovanie                                                                  |
| API vrátilo                  | Postupujte podľa `enabled: false`                | SECURITY.md [a MSRC; bez schválenia nepovoľujte inú možnosť](SECURITY.md) Súkromný |

register 185 upozornení **uchováva všetkých 182 záznamov, ktoré boli otvorené v čase** snímky, a tri zastarané záznamy zo základného stavu, ktoré už boli opravené. Obsahuje ID zdroja,
GHSA/CVE, CVSS, balík,
ekosystém, manifest a riadky základného stavu, vzorku, dotknutý/rozsah, prvú opravenú verziu, vzťah závislosti, stav PR bota, vek v UTC,/základnú
a aktuálnu verziu, stav na GitHube, skupinu opráv a klasifikáciu. Chýbajúce údaje API
sú výslovne označené ako/NEOVERENÉ
Tri zastarané položky zo základného stavu sa **nepripisujú týmto zmenám a neboli odmietnuté. Žiadne aktuálne uzavretie sa nepripisuje**. tejto práci.
Skupiny nápravy závislostí
Všetkých osem nižšie uvedených PR bolo zlúčených do

### 3. decembra 2026.

Rozsah `main` Novo vyriešené pôvodné inštancie

| Bezpečnostné PR                     | Aktuálna migrácia | Modul 02     | Modul 03 vrátane Rust |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 04                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 10 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Úplná migrácia modulu 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| nahrádza minimálnu aktualizáciu starej závislosti                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

; obe PR boli zlúčené. Počty inštancií predstavujú zosúladenie s pôvodnými rozsahmi (#1301) zaznamenané v snímke vyššie, nejde o aktuálny počet upozornení.
Sledovanie migrácie a natívneho vykonávania (#1282)Všetky PR v tejto tabuľke sú zlúčené do
3. decembra 2026

## . Lokálne

dôkazy boli zaznamenané pri zdrojovom kóde každého PR pred zlúčením, nie pri `main` (; neskorší)hostovaný beh na
je opísaný v časti `main`CI, pokrytie aktualizácií a
reprodukcia `main` PASS [znamená, že pomenovaná
lokálna kontrola prešla na zaznamenanom zdrojovom kóde. Falošné objekty poskytovateľov overujú integráciu SDK, nie živý prístup k poskytovateľovi. Zdieľané sady a prekrývajúce sa](#ci-update-coverage-and-reproduction). **natívne** kontroly Inspector sa nesmú sčítavať ako nezávislé počty aplikácií.
Modul
Akcia a dôkazy
Zlúčené PR/Výslovné obmedzenie
Opravený hostiteľ

| klient | roly modelu, zisťovanie, MRTR, federácia a tvrdenia o kontrole údajov; prešli štyri lokálne kontroly odkazov a kontrola Markdownu s obmedzeným rozsahom                                                                                                                                                                                                                   | Tri diagramy skontrolované v zdroji, nie vykreslené       | Nahradené vymyslené                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | zastarané API pre štyri jazyky; kompilácia C/Java, načítanie Python/a kontrola syntaxe JS prešli; 36 obmedzených výmen cez skutočné pripojenie; záverečné kontroly schémy JSON                                                                                           | [#1293][pr1293] | Vložené príklady testované samostatne; úplná zhoda s upstreamom nie je certifikovaná                                                                                  |
| 01     | Aktuálne bezpečnostné poznatky OAuth/a chránená ukážka oficiálneho SDK; čistá inštalácia npm#/zostavenie, 21 testov, samostatný chránený zoznam Inspector/dve volania/Prehliadač                                                                                | [#1302][pr1302] | poskytovateľ                                                    |
| 02     | CIMD/integrácia cloudu a záverečná aktualizácia bezpečnostných odporúčaní zostávajú neoverené/Obnovených všetkých 14 koreňových balíkov npm; 13 zostavení a kontrola syntaxe JS, šesť cielených testovacích sád a 14 centrálnych kontrol protokolu; sedem zostavení .NET/spoločný dymový test; šesť koreňových projektov Java                                                                                      | [#1284][pr1284] | 19 testov; šesť natívnych skupín Rust; 46 kontrol Python/Vyskytlo sa jedno uplynutie časového limitu pri spustení podriadeného procesu Python; nezmenené úplné opakovanie prešlo; živé modely/identita/editor                                          |
| 03     | nasadenie neoverené/JS/štyri skutočné testy protokolu TS; Python                              | [#1289][pr1289] | päť testov stránkovania a obaja zdokumentovaní klienti; samostatný test HTTP .NET a test HTTP spravovaný cez Aspire; tri testy Java a čisté overenie; osem operácií Inspector/Údaje o dokončení sú výslovne simulované; nasadenie do cloudu a záverečná aktualizácia auditu npm zostávajú neoverené/Nahradené staré skryté kanály výslovnými aktuálnymi tokmi, volaniami riadenými poskytovateľom a spustiteľnými príkladmi; 31 kontrol Python, štyri testy Java, offline kontroly notebookov a päť operácií Inspector/Živý Azure |
| 04     | Foundry/vyhľadávanie/sprostredkovatelia                                | [#1301][pr1301] | kvalita a skenovanie NVD neoverené                              |
| 05     | Nahradené vymyslené API štandardnej knižnice                                      | [#1285][pr1285] | príspevkov obmedzeným skutočným serverom CSV; šesť testov, zdokumentovaný klient a úspešný zoznam Inspector/a volanie filtra/Žiadny prístup k URL/ani k súborom; publikovanie a ďalšie platformy neoverené/Neprítomnosť prístupu k URL                                                             |
| 06     | ani k súborom; publikovanie a ďalšie platformy neoverené/Nahradené vymyslené API štandardnej knižnice/príspevkov obmedzeným skutočným serverom CSV; šesť testov, zdokumentovaný klient a úspešný zoznam Inspector                                                                                   | [#1296][pr1296] | Žiadny prístup k URL/ani k súborom; publikovanie a ďalšie platformy neoverené                                                                 |
| 07     | Nahradené nepodporované API/štatistické/tvrdenia o súlade tromi syntetickými scenármi podloženými zdrojovým kódom; deväť testov, klient a zoznam Inspector/prechod volania bez straty desatinných miest                                                                  | [#1298][pr1298] | Bez klinickej validity ani živého EHR/finančné/tvrdenie poskytovateľa; podpora revízií na externom serveri nebola overená                          |
| 08     | Nedokončený pseudokód nahradený aktuálnym vyhľadávaním dokumentov a pracovným postupom klienta; sedem nových testov, šesť zachovaných testov SQLite sidecar a zoznam Inspector/prechod volania vyhľadávania                                                               | [#1297][pr1297] | Sidecar je bežný pomocný nástroj Python, nie koncový bod MCP                                                                     |
| 09     | Odstránené Chainlit/Semantic Kernel `mcp<2` prekážka; aktuálny predvolený režim je lokálne stdio/a obmedzené CLI na tvorbu študijných plánov cez HTTP; prešlo 11 kontrol unittest, kompilácia a zdokumentované príkazy                                                           | [#1286][pr1286] | Verejný koncový bod Learn odmietol moderné zisťovanie; voliteľná explicitná interoperabilita so starou verziou je samostatná                        |
| 10     | Zjednotené laboratórne cvičenia aktuálnej SDK a odstránené zastarané pribalené stromy Inspector; 17 testov v prostrediach pip uzamknutých hashmi a zmrazených prostrediach uv; skutočné listenery, Chromium, dočasný Git a zachytené spustenie editora; dôkaz z CLI a skutočného GUI Inspector | [#1290][pr1290] | Živá inferencia, autentifikovaný Toolkit/používateľské rozhranie Copilot, externý klon a skutočné GUI editora neoverené                             |
| 11     | Pridaná jedna kanonická databáza/aplikácia RAG pre 13 lekcií; prešlo 39 testov, jeden preskočený test so živou databázou; regresná kontrola skutočného zisťovania a kontroly nástrojov Inspector                                                                                 | [#1283][pr1283] | Živá PostgreSQL/RLS, identita, vektorizácia, nasadenie a záťaž neoverené                                                     |
| 12     | Opravené nastavenie nástrojov a kompatibilita/bezpečnostné hranice; lokálne a externé ciele prešli; existujúca kalkulačka a priame moderné kontroly prešli                                                                                   | [#1288][pr1288] | Aktuálne používateľské rozhranie aplikácie/OAuth/cloudové kroky neboli vykonané                                                                                 |

Obmedzený aktuálny inventár dopĺňa pôvodných 77 kandidátskych koreňových adresárov
o novo zavedené zdieľané sady a náhradné príklady. Zaznamenáva
deklarované závislosti oddelene od testovaných behových prostredí a pozorovaného správania
na linkovej úrovni. Dokumentačné lekcie, súhrnné koreňové adresáre, zápisníky, pomocné nástroje, klienti a
odstránené balíky na spúšťanie sa neuvádzajú ako samostatne spustené servery.
Deklarácie aktuálnej SDK a súbory zámkov sa zachovávajú na účely reprodukovateľnosti v porovnaní so
zaznamenanými natívnymi dôkazmi, nie ako trvalé záruky kompatibility. Staré
predvolené nastavenie modulu 09 `mcp<2` bolo odstránené. Žiadna zachovaná deklarácia
nebráni oprave pôvodných rozsahov upozornení; tento záver nenahrádza zablokované nové kontroly bezpečnostných upozornení. Súkromný inventár rozhodnutí o verziách
rozlišuje skutočné deklarácie SDK od výsledkov širokého vyhľadávania názvov projektov alebo
vlastností.
vlastností.

## Zmeny protokolu a bezpečnostných usmernení

| Požiadavka             | Implementované alebo overené                                                                                                             | Obmedzenie                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Bezstavové jadro          | Skutočné zisťovanie; požiadavka `_meta`, identita servera, úplné výsledky; bez starej výmeny pri nadviazaní spojenia/hlavička relácie v testovaných moderných cestách        | Nejde o vyčerpávajúcu sadu testov zhody s upstream SDK                                                            |
| Prenos               | Natívne klienty stdio a Streamable HTTP/servery; moderné smerovanie HTTP/kontroly výsledkov                                                  | Proxy, prehliadač, nasadenie a pravidlá originu v produkcii si vyžadujú overenie špecifické pre dané prostredie              |
| MRTR                    | Skutočné rozlíšenie vstupov riadené klientom/integrácia poskytovateľa, typované odpovede a chránený stav v príslušných ukážkach                 | Integrita neznamená jednorazové použitie ani idempotenciu účinku; presné autorizované opakovanie môže účinok zopakovať |
| Dôkazy o zisťovaní      | Klienti Python explicitne odosielajú požiadavku na zisťovanie, overujú `DiscoverResult`, potom si ho osvoja                                                   | Samotný vynútený režim `discover()` môže vrátiť syntetické údaje z vyrovnávacej pamäte a nie je dôkazom komunikácie na linkovej úrovni                       |
| Správanie/vyrovnávacej pamäte výsledkov   | Priame kontroly pokrývajú `resultType`, polia vyrovnávacej pamäte, identitu servera, deterministický zoznam a neplatné/chýbajúce vstupy v pomenovaných sadách       | Normalizácia Inspector nie je dôkazom pre každé priame pole                                                 |
| Stránkovanie              | Nemenný katalóg 12 zdrojov, stránky so štyrmi položkami, overovanie kurzora, čitateľné položky a chyby/neplatného kurzora                  | Bez tvrdenia o produkčnej sémantike snímok pri zápise viacerými používateľmi                                                      |
| Zastarané funkcie     | Vzorkovanie/Koreňové adresáre/Rozlíšenia protokolovania, aktuálne náhrady, odbery s výslovným súhlasom/označenia rozšírení progress a Tasks                | Bez tvrdenia, že každé voliteľné rozšírenie bolo nasadené alebo overené                                            |
| OAuth a autorizácia | Zodpovednosti servera zdrojov a klienta/poskytovateľa, publikum/vydavateľa/kontroly rozsahu, žiadne preposielanie tokenu, CIMD/PKCE/usmernenia SSRF | Interaktívna integrácia vydavateľa a produkčné riadenie viacerých nájomcov neoverené                              |
| Dôvera a vedľajšie účinky  | Autorizácia viazaná na volajúceho, obmedzené vstupy, minimálne oprávnenia, nedôveryhodný obsah nástrojov a usmernenia na zosúladenie                      | Bez všeobecného tvrdenia, že obslužné objekty, anotácie alebo filtre obsahu vynucujú autorizáciu                         |

Vyhľadávanie zastaraných vzorov v sledovanom zdrojovom kóde našlo **19** výskyty, ktoré boli klasifikované namiesto toho, aby sa
bez rozmyslu odstránili: štyri platné volania C# stdio-builder, šesť kontrolných tvrdení, že
hlavičky relácie chýbajú, jedno tvrdenie o metóde vzorkovania MRTR v ukážke, inicializácia generátora kľúčov
RSA a sedem použití/testov triedy SDK. Tieto prípady nedokazujú správanie starej verzie na linkovej úrovni. Historické porovnania, `ClientSession`
explicitné režimy externej kompatibility, aliasy CLI a vysvetlenia zastaraných funkcií
sú zámerne označené.
sú zámerne označené.

Cielená nezávislá statická kontrola zmenených hraníc dôvery v produkčnom kóde
neuviedla **žiadne nové zdrojové zraniteľnosti s vysokou mierou istoty v rámci preskúmaného
rozsahu**. Nešlo o celoplošné posúdenie bezpečnosti základnej línie, behu, závislostí, nasadenia ani formálne posúdenie
bezpečnosti. Obmedzené dôkazy zachovávajú obmedzenia okrajových prípadov SDK; žiadny
citlivý nález nebol zverejnený ako verejné bezpečnostné upozornenie.

## Dôkazy skenerov a medzery

| Kontrola                           | Aktuálne dôkazy                                                                                                              | Upresnenie                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Pôvodné rozsahy upozornení GitHub    | Všetkých 185 pôvodných ID bolo zosúladených so snímkou z 3. decembra: 182 otvorených a tri opravené ešte pred základnou líniou; 182 bolo lokálne novo odstránených       | Historické údaje, nie aktuálny stav upozornení; nejde o pokrytie nových upozornení ani o uzavretie pripisované tejto práci         |
| Audity npm                      | Niekoľko auditov v obmedzenom rozsahu prešlo; pri viacerých záverečných obnoveniach sa vrátil kód HTTP `429`; zlyhania TLS pri priamom prístupe ku koncovému bodu sú zdokumentované            | **NEOVERENÉ** tam, kde zlyhali; skoršie grafy zamerané iba na bezpečnosť nie sú výsledkami auditov modernej migrácie             |
| NuGet                           | Dvanásť kontrol projektov nezistilo známe zraniteľnosti pri kontrolách skompilovaných vlastníkov                                           | Nie je to dôkaz celkovej bezpečnosti aplikácie                                                                        |
| Cargo                           | Šesť natívnych auditov prešlo po nápravných opatreniach; informatívne upozornenia na údržbu zostali zachované                                       | Zhody s bezpečnostnými upozorneniami a počty inštancií upozornení GitHub sú odlišné metriky                                     |
| Java dependency-check           | Databáza NVD/Prístup k API neúplný                                                                                            | **NEOVERENÉ**, nejde o čistý sken                                                                             |
| Python                          | Zachované skoršie dôkazy natívnych auditov; nové pripnuté prostredia sa obnovia a prejdú kontrolami `pip check`                                  | Konzistentnosť závislostí nie je skenovanie zraniteľností; skoršie výsledky nepotvrdzujú bezpečnosť každého konečného prostredia |
| Voliteľné zostavenie zdrojového kódu Inspector | Explicitné prepísania v module 10: audity koreňového adresára, webovej časti a spúšťača vrátili nulu; obnovenie samostatného podprojektu CLI zlyhalo `429`/TLS | Vydanie zdrojového kódu, publikácia npm, CLI, GUI a audit celého stromu sú samostatné tvrdenia                           |
| CodeQL                          | Kontroly PR modulu 03 prešli analýzami piatich jazykov; [`main` spustenie na `5fea3b7`][main-codeql] prešlo všetkými šiestimi (pridáva Actions)   | Pozorované spustenia nedokazujú konfiguráciu celého úložiska; nastavenia predvoleného režimu sú **NEOVERENÉ**       |
| Tajné údaje                         | Záverečná kontrola redigovaného pracovného stromu našla jeden nezmenený, expirovaný testovací JWT; žiadne potvrdené aktívne prihlasovacie údaje; API nedostupné         | Nejde o kontrolu platnosti aktívnych prihlasovacích údajov ani úplnú kontrolu histórie; nedošlo k rotácii ani prepísaniu histórie                      |

Kontroly CLI Inspector použili oficiálny commit zdrojového kódu
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Spustenie verzie `2.17.0` bolo
overené zo zdrojového kódu. Zhodu s publikáciou npm nebolo možné zistiť.
Modul 10 dokumentuje úzko vymedzené, reprodukovateľné prepísania voliteľných nástrojov a samostatný
dôkaz GUI; tieto výsledky nepotvrdzujú neporušený strom CLI použitý inde.

## CI, pokrytie aktualizácií a reprodukovateľnosť

[PR #1281][pr1281] pridal natívne overovanie filtrované podľa ciest, zisťovanie manifestov,
závislosti zdieľaných sád a pokrytie Dependabotom. Zlúčil sa do
`main`.

### Aktuálne dôkazy z hostovaného prostredia k `main`

V `main` commite `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, ktorý zahŕňa všetky PR
migrácie a cesty pre začiatočníkov:

- Spustenie overovania [ukážky][main-ci] (udalosti push; [definícia
  pracovného postupu](.github/workflows/samples-ci.yml)) **uspela: 29 z 29 úloh
  prešlo**. Patrí sem úloha výberu a **28 jednotiek natívneho vykonávania**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet a 9 pip). Žiadna sa nepreskočila.
- Spustenie [CodeQL][main-codeql] prešlo všetkými **šiestimi** analytickými úlohami: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin a C#. GitHub uviedol,
  že jeho udalosť bola `dynamic`; účinná konfigurácia predvoleného režimu zostáva
  **NEOVERENÁ** (pozri [tabuľku nastavení](#historical-security-alert-snapshot-and-local-applicability)).
- Lokálne opakované spustenie na rovnakom commite prešlo **50** regresnými testami infraštruktúry
  (skoršia snímka nižšie zaznamenala 49). Úplná správa o výbere opäť
  zistila **71** položiek adresárov ekosystémov/zahŕňajúcich **99** sledované
  súbory manifestov a zámkov, **28** vykonateľné jednotky a **43** členov pokrytých
  zdieľanou sadou.

Neskoršie PR pre začiatočnícke postupy sa týkajú prevažne dokumentácie, ale štyri z nich
(#1323, #1325, #1329 a #1332) zmenili aj zápisníky, kód alebo testy a
PR #1332 zmenil register ukážok. Tieto zmeny vznikli po dôkazoch modulu
pred zlúčením; úspešné hostované spustenie na `main` ich pokrýva.
Toto spustenie nedokazuje živý prístup k poskytovateľovi, správanie grafických nástrojov ani
asistenčných technológií, súkromie tokenových súborov Windows ani každý vložený
príklad z dokumentácie.
Moduly 00, 01 a 12 nemajú hostovanú vykonávaciu jednotku; ich dôkazmi sú
skoršie lokálne kontroly a kontroly vložených príkladov zaznamenané vyššie, nie hostovaná matica.

### Historické dôkazy spred zlúčenia

V skoršej integrovanej snímke zdrojového kódu (`a76d99d1…`):

- **77** pôvodné kandidátske položky auditu si zachovávajú výslovné klasifikácie.
- **71** zistené položky adresárov ekosystémov/pokrývajú **99** sledované súbory manifestov
  a zámkov.
- **28** natívnych vykonávacích jednotiek pokrýva seba a **43** členov
  zdieľaných súborov; žiadna z týchto 71 položiek sa potichu nevynecháva.
- **49** regresných testov infraštruktúry prešlo vrátane skutočného pokrytia YAML Dependabota
  samostatného klienta/stránkovania/smerovania pomocného nástroja a sledovaných ciest
  riešení.
- Znovu vygenerovaný statický inventár našiel **72** deklarácie závislostí a
  analyzované **96** súbory Python. Syntaktická analýza nie je vykonaním programu.

Počty používajú odlišné, výslovne uvedené menovatele. Zdieľaná sada sa neopakuje
pre každý produkčný projekt. Pracovný postup nevykonáva všetky vložené príklady Markdown; samostatné štvorjazyčné dôkazy modulu 01 sa nesmú
uvádzať ako pokrytie hostovanej matice.
uvádzať ako pokrytie hostovanej matice.

Presné argumentové polia na inštaláciu/zostavenie/a testovanie pre každú jednotku sa udržiavajú v
[registri ukážok](../../.github/samples.json) a vysvetľujú sa v
[dokumentácii spúšťača](.github/scripts/README.md). Chýbajúce príkazy, nenulové
ukončovacie kódy a prázdne zistenia testov spôsobia zlyhanie, nie preskočenie.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Vyššie uvedený príkaz vytvorí lokálnu správu o výbere; negitujte vygenerované protokoly
ani autentifikované exporty. Kompilácia syntaxe Python nie je zostavením balíka,
a úspešný výber neznamená úspešnú maticu aplikácií.

Prvé [integračné spustenie][initial-ci] zlyhalo pre nesprávnu cestu k riešeniu modulu 04
a chýbajúce skoršie manifesty modulu 08/a 10. Tie poskytli ich migrácie. Druhé spustenie potvrdilo chybu v ceste k riešeniu. Bola
opravená v PR
1281 regresnou kontrolou, ktorá by pred opravou zlyhala. Druhé #spustenie prešlo aj v ďalších 28 úlohách vrátane náhrad modulu 08
a 10./a 10.
Opravené [spustenie kombinovaného zdrojového kódu][final-ci] overilo revíziu pred zlúčením
`a76d99d1…`: **ÚSPECH, prešlo 29 z 29 úloh**. Pozostávalo z úlohy zisťovania
a infraštruktúry a všetkých **28 natívnych vykonávacích jednotiek**. Žiadna úloha nebola
čakajúca, zrušená, neúspešná ani preskočená v čase prečítania konečného výsledku. Zdokumentované
preskočenia testovacích prípadov, napríklad testu so živou databázou, naďalej platia; úspešné úlohy
nedokazujú pokrytie živých integrácií ani každého vloženého príkladu z dokumentácie.

### História integrácie

PR modulov boli pripravené ako natívne série a nezávislé PR a potom zlúčené
do `main` 3. decembra 2026. Poradie pôvodných kontrol sa zachováva ako
referencia:

- Natívna séria **1287**: [#1278][pr1278] a potom [#1284][pr1284].
- Natívna séria **1299**: [#1279][pr1279], [#1289][pr1289], potom [#1301][pr1301];
  Sada .NET modulu 04 používa pomocný nástroj modulu 03.
- Natívna séria **1300**: [#1277][pr1277] a potom [#1290][pr1290].
- Zostávajúce PR modulov boli nezávislé. Aktualizácie koreňových historických dokumentov
  sú v [#1280][pr1280]; táto správa a infraštruktúra CI sú v
  [#1281][pr1281].

Základ série/poradie/hlava/kontroly fronty sa overovali pred registráciou a presné
podmienky po nej. Registrácia série sama osebe **neslúčila** PR
PR, nepovolila automatické zlúčenie, nezrušila upozornenia, nerebasovala vetvy iných vlastníkov ani nezmenila
nastavení. Nasledujúce zlúčenia sú zaznamenané v histórii PR.

## Dokumentácia a zostávajúce úlohy operátora

Pôvodné potvrdené chýbajúce lokálne odkazy a nefunkčné cieľové adresy boli
opravené alebo odstránené prostredníctvom PR príslušných modulov. Náhradné odkazy boli
skontrolované, nie odhadnuté. Ciele s obmedzeným prístupom/a podmienené ciele zostávajú
výslovne neoverené. Dôkazy z cielenej lint kontroly neznamenajú, že je čistý celý repozitár:
zostávajúce nálezy formátovania, najmä dlhé riadky v moduloch 01/02/04 a
niektoré pokročilé materiály, sú uvedené v jednotlivých PR. Kontrola odkazov v Markdown pred zlúčením vyriešila
818 lokálnych odkazov **v** dokumentoch **174
Z**. 449 externých cieľových adries **bolo úspešných; osem zostáva**, **441** neoverených pre odmietnuté
podmienené odpovede, časové limity siete alebo dve/stránky navigácie na GitHube, ktoré vracajú anonymným používateľom HTTP 404. Kotvy, nespracovaný HTML kód,
adresy URL za behu a správanie používateľského rozhrania po prihlásení neboli overené. Samostatná kontrola iba lokálnych odkazov
v anglických dokumentoch pri tejto aktualizácii
mimo (a `translations/` zistila
`translated_images/`) 1 520 lokálnych odkazov na súbory **v** 175 dokumentoch **a žiadny skutočne chýbajúci cieľ; jediná označená položka je falošne pozitívny nález týkajúci sa bloku kódu**
v
. Použila inú `03-GettingStarted/10-advanced/README.md`metódu počítania než historické údaje uvedené vyššie, preto tieto dve skupiny nie sú
porovnateľné. Opätovne nekontrolovala ani externé odkazy, ktoré v zlúčenom stave zostávajú
NEOVERENÉ **Zmenené zdrojové súbory Markdown v angličtine treba po kontrole znova preložiť. V každom**
PR modulu a začiatočníckej cesty sú uvedené presné cesty k zdrojovým súborom; obmedzený

finálny
obsahuje zjednotenie PR migrácie. Táto
aktualizácia mení aj `retranslation-paths.json` a
Neupravujte ručne vygenerované preklady. Pri `README.md`, `changelog.md` odovzdaní `REMEDIATION_REPORT.md`.
sa od `main` nezmenil žiadny commit `5fea3b7`od 2. decembra 2026, takže preložené kópie zaostávajú
za zlúčenými zmenami v angličtine. Sleduje sa iba `translations/` v rámci
; pracovný postup prekladu, ktorý `samples-ci.yml` odkazuje na
`.github/workflows/`, v tejto pracovnej kópii nie je. Správcovia musia potvrdiť, aký proces `AGENTS.md` Co-op Translator
sa používa, a nepredpokladať, že sa preklady vygenerovali.
Zostávajúce kroky vyžadujú oprávneného správcu alebo schválené prostredie:

Po zlúčení PR znova spustite všetky stránkované exporty upozornení a nové

1. natívne kontroly bezpečnostných upozornení a porovnajte ich s historickým prehľadom vyššie.
   Nepovažujte zlúčené opravy za uzavreté upozornenia. Pred uzavretím zosúlaďte tri
   záznamy so zastaraným základným stavom.
   Potvrďte skenovanie tajných údajov, ochranu pri odosielaní, nastavenia bezpečnostných aktualizácií a
2. skutočné pokrytie CodeQL. Pri citlivom nahlasovaní postupujte podľa MSRC.
   Dokončite živé kontroly issuer
3. PKCE/CIMD, databázy/RLS, modelu, cloudu/proxy, používateľského rozhrania a/nasadenia pomocou schválených zdrojov a prihlasovacích údajov. Nepovažujte makety
   ani testovacie prípravky so spätnou slučkou za tieto integrácie.
   Preskúmajte obmedzenia upstream SDK a blokované dôkazy skenera a overte
4. úplnú sadu testov zhody pred tvrdením, že je dosiahnutá úplná zhoda.
   Znova vygenerujte preklady pomocou udržiavaného procesu a potvrďte, že sa
5. spustil, pretože zlúčené zmeny v angličtine sa v nich zatiaľ neprejavili.
   Záver

**zmeny migrácie a začiatočníckej cesty boli zlúčené do:** . V čase
`main`, hostované overenie Sample `5fea3b7`všetkých 29 úloh z 29 (a CodeQL) všetkých šesť analýz
(prebehlo úspešne, výukové príklady prvej strany majú aktuálne) funkčné offline náhrady a zostávajúce medzery sú zaznamenané. Aktuálny
stav na karte Zabezpečenie nebol pre túto správu opätovne overený: 182 otvorených upozornení
v historickom prehľade predchádza zlúčeniam a nejde o aktuálny počet.
Úplná certifikácia nasadenia, skenera a protokolu
nebola potvrdená **.**.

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