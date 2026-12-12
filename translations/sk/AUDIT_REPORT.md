# Audit overenia kurikula MCP

> **Historický základ, 2. decembra 2026:** Táto čiastková správa zachováva
> pôvodné snímky auditu a výsledky vzoriek; nejde o aktuálnu správu o stave migrácie
> ani o potvrdenie bezpečnosti. Pozrite si
> [správu o nápravných opatreniach](./REMEDIATION_REPORT.md) pre následné zmeny, aktuálne pokrytie overeniami
> a zostávajúce prekážky. Správa sa
> doručuje samostatne v [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> jej relatívny odkaz bude funkčný až po zlúčení tejto PR.
>
> **Oprava, 3. decembra 2026:** Kontrola koordinujúceho auditu
> skutočného stavu každého záznamu zistila, že oba exporty s 185 záznamami obsahovali
> **184 otvorených upozornení** (21 kritických, 45 vysokých, 96 stredných, 22 nízkych) a jedno stredne závažné
> upozornenie, ktoré bolo opravené už 23. októbra, pred týmto auditom. Nezávislý
> stránkovaný dotaz tieto stavy potvrdil. Banner s počtom 184 upozornení push bol
> správny; 185 vrátených záznamov neznamenalo 185 otvorených upozornení. Žiadne živé uzavretie
> sa nepripisuje navrhovaným opravám. Pôvodné počty nižšie zostávajú zachované
> ako historické údaje, nie ako opravené súčty aktuálneho stavu; pozrite si
> [správu o nápravných opatreniach](./REMEDIATION_REPORT.md) konečné zosúladenie údajov.
> Odmietnuté upozornenia Dependabot
> otvorené upozornenia skenovania kódu a bezpečnostné upozornenia repozitára vrátili nulové výsledky; tieto počty nedokazujú pokrytie skenerom. Skenovanie tajomstiev
> vrátilo HTTP 404 a nastavenia zabezpečenia HTTP 403
> 404, takže tieto funkcie/zostávajú
> NEOVERENÉ **NEOVERENÉ**. Opravy v otvorených PR nie sú živými uzavretiami upozornení.

## Zhrnutie pre vedenie

**Stav: čiastočný; nejde o potvrdenie bezpečnosti.** Tento audit vychádzal zo stavu
`main` k dátumu `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. decembra,
2026. Vygenerované preklady a preložené obrázky boli vylúčené.
Popisy opráv sa vzťahujú na pripravené pull requesty, nie na zmeny už
zlúčené do `main`.

Aktuálna špecifikácia je stále **2026-07-28**. Viaceré testované príklady
používajú túto revíziu; osem testovaných serverov JavaScript/TypeScript stále používa vyjednávanie
z 25. 11. 2025. Ide o príklady so zastaranou kompatibilitou, nie o implementácie aktuálneho protokolu.
implementáciami.

Obe stránkované snímky GitHubu obsahujú **185 otvorených upozornení Dependabot**.
Neboli odmietnuté žiadne upozornenia, neboli zlúčené žiadne pull requesty a nebolo
otočené žiadne tajomstvo. Skenovanie tajomstiev nebolo dostupné; prázdna odpoveď na upozornenia skenovania kódu
nedokazuje, že CodeQL pokrýva repozitár.

| Závažnosť | Aktívne predtým | Aktívne potom | Nové upozornenia mimo pôvodného rozsahu lokálne | Už vyriešené v auditovanej hlavnej vetve | Stále zasiahnuté alebo lokálne neaktualizované |
|---|---:|---:|---:|---:|---:|
| Kritické | 21 | 21 | 4 | 2 | 15 |
| Vysoké | 45 | 45 | 36 | 0 | 9 |
| Stredné | 97 | 97 | 89 | 1 | 7 |
| Nízke | 22 | 22 | 20 | 0 | 2 |
| Celkom | 185 | 185 | 149 | 3 | 33 |

Ide o **počty výskytov upozornení**, nie o jedinečné zraniteľnosti. Lokálne
porovnania rozsahov nie sú potvrdením vyriešenia na GitHube, novým komplexným skenom upozornení
ani dôkazom zneužiteľnosti. Počty na GitHube sa nezmenia, kým
správcovia nezlúčia príslušné zmeny a GitHub upozornenia neprepočíta.

Obmedzená sprievodná správa obsahuje register upozornení s 185 riadkami, pôvodné
a konečné porovnania verzií, identifikátory upozornení, skupiny opráv, jednotlivé
prekážky a úplný inventár. Nespracované autentifikované exporty upozornení a
redigované kandidáty zo skenovania tajomstiev zámerne nie sú **zahrnuté v tomto
verejnom repozitári**, v súlade s [SECURITY.md](./SECURITY.md).
Sprievodná správa a dôkazy z príkazov sa uchovávajú spolu s auditnou reláciou.

## Základný stav

Oficiálne zdroje boli skontrolované **2026-12-02 UTC**. Verzia balíka nie je verziou
protokolu a oznámenie o vydaní nedokazuje, že sa vzorka zostaví.

| Komponent | Najnovšia zistená stabilná verzia | Zdroj a poznámky |
|---|---|---|
| Špecifikácia MCP | 2026-07-28 | [Špecifikácia](https://modelcontextprotocol.io/specification), [vydania](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Úplná stránkovaná história vydaní neobsahovala novšie vydanie ani RC; 2026-07-28-RC predchádza finálnemu vydaniu. |
| Python `mcp` | 2.3.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 alebo novší. |
| Modulárna súprava SDK TypeScript | 2.4.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); klient, server, core a server-legacy sú samostatné balíky. Vydanie adaptéra Node je 2.1.2. |
| Monolitická súprava SDK TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Neinštalujte neexistujúcu monolitickú súpravu SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Spustenie za behu zostáva neoverené. |
| Súprava SDK Java | 2.2.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Oficiálne vydanie](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI a príslušná súprava SDK Java majú odlišné čísla verzií. |
| Rust `rmcp` | 3.12.1 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nie je prítomný | V auditovaných anglických moduloch sa nenašli žiadne sledované manifesty závislostí Go. |
| MCP Inspector | vydanie 2.17.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Nakonfigurované zrkadlo npm uvádzalo 2.16.0; zhoda publikovaných verzií a spustenie Inspectora 2.17.0 sú **NEOVERENÉ**. |
| Autorizácia | 2026-07-28 | [Oficiálne požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Osvedčené bezpečnostné postupy | 2026-07-28 | [Oficiálne bezpečnostné pokyny](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Register upozornení

Obmedzený register obsahuje jeden riadok pre každé živé upozornenie vrátane zdroja,
čísla, GHSA,/CVE, závažnosti a poskytnutého skóre CVSS, balíka, ekosystému, manifestu,
modulu, dotknutého rozsahu, opravenej verzie, vzťahu a rozsahu závislosti,
PR Dependabot, veku v dňoch UTC, základných a konečných verzií a výsledného stavu.
Chýbajúce polia sú označené ako **NEOVERENÉ**, a nie sú odhadované.

Export zahŕňa všetky strany otvorených a odmietnutých upozornení Dependabot, otvorené
upozornenia skenovania kódu a bezpečnostné upozornenia repozitára. Obe snímky vrátili:

| Zdroj | Zistený výsledok |
|---|---|
| Otvorené upozornenia Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Odmietnuté upozornenia Dependabot | 0 |
| Otvorené upozornenia skenovania kódu | 0; povolenie skenera a pokrytie jazykov neoverené |
| Otvorené upozornenia skenovania tajomstiev | **NEOVERENÉ: HTTP 404**, zakázané alebo nedostupné |
| Bezpečnostné upozornenia repozitára | 0 |
| Otvorené PR Dependabot | 0; nie sú žiadne PR Dependabot na kontrolu ani zlúčenie |

Tri živé upozornenia sú zastarané vzhľadom na auditované `main` súbory zámkov. V
obmedzenej prílohe sú zaznamenané presné dôkazy a odporúča sa prepočet pred zvažovaním
ich `inaccurate` odmietnutia. Tieto upozornenia sa nepripisujú týmto opravám.
Ostatné nevyriešené skupiny majú určenú zodpovednú rolu, konkrétnu prekážku a
dočasné zmierňujúce opatrenie; repozitár nepriradil zodpovednosť žiadnej konkrétnej osobe.

### Pripravené pull requesty

| Rozsah | Pull request | Počet nových vyriešených výskytov pôvodných upozornení | Obmedzenia |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Všetkých 12 testov autentifikácie prešlo; nejde o tvrdenie, že npm-audit je bez nálezov. |
| Modul 03 npm a kalkulačky | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dva zástupné testovacie príkazy zlyhávajú; čistá inštalácia basic-host je blokovaná; migrácia zo zastaranej súpravy SDK nie je dokončená. |
| Zámky laboratórnych cvičení modulu 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Odstránili sa aj dve osirelé položky zámku, ktoré už boli opravené; externé akcie Git/pre desktop neboli vykonané. |

Použilo sa natívne riešenie závislostí správcom balíkov. Existujúce hodnoty integrity SHA512
sa pre nezmenené artefakty npm zachovali. Zámky Pythonu zachovávajú pôvodné
verejné adresy URL artefaktov a heše; ich grafy závislostí zodpovedajú natívnemu `uv`
opätovnému generovaniu. Zámerne sa nepridali adresy URL registrov špecifické pre zrkadlo.
Modul 04 nemá čistú zmenu závislostí: pokus o aktualizáciu nevyriešil
zostávajúce upozornenia.

## Inventár

Statický inventár obsahuje **77 kandidátnych koreňov vzoriek laboratórnych cvičení/a manifesty závislostí** v **46
moduloch 00 až 12. Niektoré korene sú zastrešujúce** lekcie alebo laboratórne cvičenia s vloženým kódom; nejde o tvrdenie, že ide o 77 samostatne spustiteľných
aplikácií ani o vyčerpávajúci súpis každého bloku kódu.
aplikácií ani o vyčerpávajúci súpis každého bloku kódu.

<!-- audit:inventory-summary -->

| Zistený typ | Kandidátske korene |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/vložené úryvky kódu | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Obmedzený inventár obsahuje požadované polia pre každý koreň: modul, cestu,
jazyk, deklarované prostredie, deklaráciu súpravy SDK MCP a vyriešenú verziu, ak
je dostupná, uvedené a zistené verzie protokolu, signály prenosu, stav kontroly
autentifikácie, zisťovanie testov, stav kontroly krokov spustenia v README/a počty upozornení podľa závažnosti. Zhody kľúčových slov výslovne nedokazujú správnu autorizáciu
ani správanie prenosu.
ani správanie prenosu.

### Pripnuté verzie a rozhodnutia o kompatibilite

- Aktuálne modulárne balíky TypeScript vo vzorke autentifikácie sa vyriešia na SDK 2.4.0;
  rozsahy v ich manifeste sú kompatibilné s touto stabilnou verziou.
- Testované príklady monolitickej súpravy SDK 1.x zostávajú zastarané. Ponechajte ich označenia, kým
  sa súčasne nemigrujú importy, API, manifesty, klienti a kontroly protokolu; samotné
  úspešné zostavenie TypeScriptu nestačí.
- Horná hranica verzie Pythonu v `<2` príklade štúdie prípadu zabezpečuje kompatibilitu Chainlit/a Semantic Kernel. Nové obmedzené riešenie závislostí prešlo
  úspešne `pip-audit`. Odstránenie
  tejto hornej hranice bez otestovania integrácie je **NEOVERENÉ**.
- Rust `rmcp` Deklarácie 2.1.0 zaostávajú za stabilnou verziou 3.12.1. Príklady Java používajúce Spring
  AI 2.0.2 zaostávajú za verziou 2.1.0. Kompatibilita a náprava pri týchto obmedzeniach
  vyžadujú chýbajúce nástroje; nebola použitá žiadna netestovaná aktualizácia hlavnej verzie.
- Deklarácie C# verzie 2.4.0 zodpovedajú zistenej základnej verzii SDK, ale obnovenie balíkov,
  zostavenia, testy a vykonávanie protokolu zostávajú **NEOVERENÉ**.
- Závislosti Inspectora zahŕňajú staršie a predbežné komponenty SDK. Nezhoda
  zrkadla neumožňuje potvrdiť, že bola nainštalovaná najnovšia verzia Inspectora.

Obmedzená príloha obsahuje index pripnutých verzií zdrojových riadkov a rozhodnutia.
Zmienenia v texte sa automaticky nepovažujú za vynútené obmedzenia závislostí.

## Súlad so špecifikáciou

Nižšie uvedené stavy sa vzťahujú na **citované dôkazy,**, nie na každý výskyt v
repozitári. Správna dokumentácia sa líši od súladu za behu.

<!-- audit:conformance -->

| Požiadavka | Posúdenie | Súbor/dôkazy v riadkoch | Poznámka |
|---|---|---|---|
| Bezstavové jadro a metadáta požiadavky | V príručke správne; v kóde zostáva zastaraná verzia | `01-CoreConcepts/mcp-2026-07-28.md:73` | Prešlo sedem moderných kontrol zisťovania Pythonu; osem testovaných cieľov JS/TS stále používa zastarané nadviazanie spojenia. |
| Zisťovanie a chyby verzií | V príručke a testovanej modernej podmnožine správne | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sedem cieľov odmietlo nepodporovanú verziu s kódom -32022. |
| Hlavičky smerovania a odstránená podpora obnovenia cez GET/požiadaviek | V príručke správne; ostatné vzorky HTTP NEOVERENÉ | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Testy HTTP autentifikácie prešli; neexistuje celorepozitárové tvrdenie o súlade HTTP. |
| Požiadavky a odpovede MRTR input | Nesprávny príklad opravený | `01-CoreConcepts/mcp-2026-07-28.md:106` | Príklad teraz používa metódu/params a objektovú schému; InputRequiredResult bol overený podľa typov MCP 2.3.0. |
| Povinný resultType | Doplnené chýbajúce vysvetlenie; testovaná podmnožina je správna | `01-CoreConcepts/mcp-2026-07-28.md:135` | Všetky pozorované úspešné moderné odpovede zo smoke testov obsahujú complete. |
| Odstránené ping a/setLevel | Doplnené chýbajúce vysvetlenie | `01-CoreConcepts/mcp-2026-07-28.md:151` | Úroveň protokolovania na požiadavku je zdokumentovaná; neprítomnosť týchto metód nebola vyčerpávajúco testovaná. |
| Úlohy a rozšírenia | V príručke správne; opravené označenia študijnej príručky | `01-CoreConcepts/mcp-2026-07-28.md:170` | Experimentálne integrácie Tasks neboli úplne vykonané. |
| Polia vyrovnávacej pamäte a deterministické zoznamy | Opravené neúplné vysvetlenie; testovaná podmnožina bola pozorovaná | `01-CoreConcepts/mcp-2026-07-28.md:144` | Skontrolované moderné odpovede z cacheovateľných smoke testov; opakované zoznamy nástrojov si v rámci každého procesu zachovali poradie. |
| Chyba chýbajúceho zdroja -32602 | V príručke správne; pokrytie chýb za behu NEOVERENÉ | `01-CoreConcepts/mcp-2026-07-28.md:225` | Netvrdí sa, že bola otestovaná vetva chýbajúceho zdroja na každom serveri. |
| 3.14 Vzorkovanie | Správne upozornenie na zastaranie a náhrada | `03-GettingStarted/14-sampling/README.md:4` | Volania náhrady využívajúcej poskytovateľa sú bez prihlasovacích údajov NEOVERENÉ. |
| 5.4 Korene | Správne upozornenie na zastaranie a náhrada | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Korene výslovne nie sú mechanizmom riadenia prístupu. |
| 5.6 Vzorkovanie | Správne upozornenie na zastaranie a náhrada | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ladenie/príklady s poskytovateľom neboli vyčerpávajúco vykonané. |
| Explicitné rukoväti medzi volaniami | V príručke správne; doplnené objasnenie autorizácie | `01-CoreConcepts/mcp-2026-07-28.md:93` | Zdokumentované je naviazanie na volajúceho, autorizácia jednotlivých operácií, expirácia a odvolanie. |
| Hostiteľ/klient/server/terminológia modelu | Správne vo vzorke základných definícií; globálna kontrola NEOVERENÁ | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Hostiteľ vytvára komponenty klienta; zámer modelu sám osebe nepredstavuje implementáciu prenosu MCP. |

<!-- /audit:conformance -->

Sedem cieľov v Pythone prijalo zisťovanie v roku 2026-07-28 a odmietlo nepodporovanú
verziu s `-32022`; osem cieľov v JavaScripte/a TypeScripte namiesto toho vyjednalo zastaranú
ekvivalentnú verziu. Opakované `tools/list` požiadavky mali stabilné poradie v rámci
každého testovaného procesu. To nedokazuje poradie medzi inštanciami ani všetky
scenáre testovacej sady zhody.

## Výsledky vzorky

**PASS** nižšie znamená, že pomenovaná kontrola prešla, nie že prešiel každý požadovaný
scenár od začiatku do konca. **OPRAVENÉ** označuje reprodukovanú a opravenú
chybu. **FAIL** znamená, že vykonaná kontrola zlyhala. **BLOKOVANÉ** znamená, že požadované
pokrytie je neúplné. Nasleduje úplná matica jednotlivých koreňov.

<!-- audit:sample-results -->

| Koreň | Vykonané kontroly | Stav | Kvalifikácia |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm balík PASS | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/vzorky zostáva neúplné |
| `03-GettingStarted/01-first-server/solution/dotnet` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/01-first-server/solution/java` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/01-first-server/solution/typescript` | npm balík PASS; stdio PASS (2025-11-25) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/02-client` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/dotnet` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/java` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/rust` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/server` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/typescript` | npm balík PASS; stdio PASS (2025-11-25) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/java` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/rust` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm balík PASS; stdio PASS (2025-11-25) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm balík PASS; stdio PASS (2025-11-25) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | npm balík FAIL | FAIL | Zostavenie prešlo; deklarovaný test je neúspešný zástupný test |
| `03-GettingStarted/11-simple-auth/code/basic/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm balík PASS | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/vzorky zostáva neúplné |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm balík PASS | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/vzorky zostáva neúplné |
| `03-GettingStarted/11-simple-auth/solution/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm balík PASS | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/vzorky zostáva neúplné |
| `03-GettingStarted/14-sampling/code/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/14-sampling/solution/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm balík FAIL | FAIL | Zostavenie prešlo; deklarovaný test je neúspešný zástupný test |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm balík FAIL | BLOKOVANÉ | Čistú inštaláciu blokuje nedostupný požadovaný artefakt zrkadla |
| `03-GettingStarted/samples/csharp/src` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/samples/java/calculator` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/samples/javascript` | npm balík PASS; stdio PASS (2025-11-25) | OPRAVENÉ | Reprodukované zlyhanie protokolu stdout bolo opravené; regresné testy aritmetiky a delenia nulou prešli |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 testy pytest a priame kontroly funkcií protokolu/PASS | PASS | Kontroly stdio kalkulačky prešli; nejde o všeobecnú certifikáciu zhody |
| `03-GettingStarted/samples/rust` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/samples/typescript` | npm balík PASS; stdio PASS (2025-11-25) | OPRAVENÉ | Reprodukované zlyhanie protokolu stdout bolo opravené; regresné testy aritmetiky a delenia nulou prešli |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/java/containerapp` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/javascript` | npm balík PASS; stdio PASS (2025-11-25) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | npm balík PASS; stdio PASS (2025-11-25) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `05-AdvancedTopics` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `05-AdvancedTopics/mcp-oauth2-demo` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `05-AdvancedTopics/web-search-mcp` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `08-BestPractices/reliability-sidecars/python` | 6 prípadov unittest PASS | PASS | Bola otestovaná zdokumentovaná lokálna skúška spoľahlivosti; integrácia s hostovanou službou sa netvrdí |
| `09-CaseStudy/docs-mcp/solution/python` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOKOVANÉ | Kontrola stdio prešla; nejde o úplnú validáciu README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm balík PASS | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/vzorky zostáva neúplné |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOKOVANÉ (2026-07-28) | BLOKOVANÉ | Zisťovanie/falošné údaje o počasí prešli; externé nástroje Git a VS Code sa zámerne nespustili |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm balík PASS | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/vzorky zostáva neúplné |
| `11-MCPServerHandsOnLabs/00-Introduction` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/01-Architecture` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/02-Security` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/03-Setup` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/04-Database` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | NEOVERENÉ za behu; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba z README, beh za/behu, volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/06-Tools` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/08-Testing` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/10-Deployment` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NEOVERENÉ prostredie runtime; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, volania nástrojov runtime/ani integrácie neboli úplne otestované |

<!-- /audit:sample-results -->

### Príkazy a pozorovaný výstup

| Kontrola | Príkazy | Pozorované dôkazy |
|---|---|---|
| Kontroly projektov npm | V každom zo 17 projektov: `npm ci --ignore-scripts --no-audit --no-fund`, deklarované zostavenie, deklarované testy, ak sú k dispozícii | 14 balíkov príkazov prešlo, 3 zlyhali. Väčšina projektov nemá testy. Skripty životného cyklu boli zámerne vypnuté, takže nejde o doslovné vykonanie každého postupu nastavenia v README. |
| Regresia kalkulačky | JavaScript `npm test`; TypeScript `npm test` zostavenia, po ktorých sa spúšťajú zdieľané testy | Oba prešli. Pred opravou spôsoboval úvodný text na stdout zlyhanie pri analýze JSON. Overené sú všetky štyri aritmetické nástroje aj delenie nulou. |
| Autentifikácia TypeScript | `npm run build` a `npm test` | Zostavenie a 12 testov prešli. Prihlásenie cez externého poskytovateľa autorizácie nebolo otestované. |
| Kalkulačka Python | `python -m pytest -q`; existujúce `test_calculator.py` | Dva testy pytest a priame kontroly funkcií/protokolu prešli. |
| Bočný komponent spoľahlivosti | `python -m unittest discover` v jeho príkladovom adresári | Šesť testov prešlo vrátane prípadov zlyhania/reštartovania/a súbežnosti. |
| Rýchly test protokolu Stdio | Lokálna relácia `smoke-stdio.py` spúšťa každý server a odosiela JSON-RPC | 14 PREŠLO, 1 BLOKOVANÉ. Otestované boli zisťovanie alebo zastaraná inicializácia, opakovaný výpis nástrojov, preskúmané bezpečné volania nástrojov, vystavené zdroje/šablóny a výzvy. Požadované moderné polia `resultType` a vyrovnávacej pamäte boli skontrolované. |
| Syntax Pythonu | Analyzovať všetky sledované anglické súbory Pythonu pomocou `ast.parse` | Analyzovaných 39 súborov. Tým sa nepotvrdzuje správnosť pri spustení. |
| Obnovenie zámkov laboratórneho prostredia | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Oba konečné kanonické zámky boli obnovené; každý obsahuje 38 balíkov. Rýchle kontroly používali presne tieto laboratórne prostredia. |

Pokročilé projekty TypeScript a MCP Apps my-app sa zostavia, ale ich deklarované
testovacie skripty sú zástupné a zlyhávajú. Basic-host nedokáže dokončiť čistú
inštaláciu, pretože nakonfigurované zrkadlo vracia pre požadovaný artefakt chybu 404.
Tieto zlyhania neskrývajte ani neoznačujte vzorky za úplne otestované.

V izolovaných nástrojoch auditu sa použili Node 24.23.0 a Python 3.13.14. Hostiteľský systém
mal runtime .NET, ale nie súpravu SDK .NET, ani nástroje Java/Maven alebo Rust/súpravu Cargo.
Tieto zostavenia, testy, natívne skenery a živé kontroly protokolov sú **NEOVERENÉ**.
Na zdieľanom počítači sa nevykonali žiadne globálne zmeny runtime.

Cloudom podporovaný kód, vyradenie modelov/dostupnosť nasadenia, Azure
konfigurácia, živé postupy OAuth u poskytovateľov, izolácia databázových pravidiel RLS, interakcia vo VS Code
a správanie HTTP mimo testov autentifikácie zostávajú **NEOVERENÉ**.
Neboli poskytnuté žiadne prihlasovacie údaje. Nepredpokladajte, že aliasy nasadenia sú
kanonické ID modelov. Nie každý úryvok z README bol skompilovaný ani porovnaný s
jeho implementáciou a do všetkých laboratórnych prostredí sa nepridali chýbajúce rýchle testy.

## Bezpečnostné zistenia

### Kontrola obsahu

Existujúca [bezpečnostná príručka zdrojového kódu](./02-Security/mcp-security-best-practices.md)
už zahŕňa overovanie publika tokenu, zákaz passthrough, identifikátory viazané na volajúceho,
princíp najmenších oprávnení, hranice vstupov, zmeny definícií nástrojov a súhlas s proxy.
Ukážka [autentifikácie](./02-Security/samples/cimd-dcr-auth/README.md) rozlišuje
overovanie serverom zdrojov od zodpovedností/autorizačného servera,
uprednostňuje CIMD, dokumentuje PKCE a ochranu pred SSRF a zahŕňa testy JWT a
rozsahov. Tieto pozorovania nepredstavujú úplnú kontrolu všetkých bezpečnostných úryvkov.

<!-- audit:security-coverage -->

| Téma | Posúdenie | Súbor/dôkazy s číslami riadkov |
|---|---|---|
| OAuth 2.1 / PKCE | Je súčasťou nastavenia autentifikácie; živý postup u poskytovateľa NEOVERENÝ | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadáta chráneného zdroja a indikátory zdroja | Sú súčasťou pokynov k autentifikácii; interoperabilita medzi poskytovateľmi NEOVERENÁ | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Overovanie publika / zákaz passthrough | Prítomné; testy JWT/rozsahov v ukážke autentifikácie prechádzajú | `02-Security/mcp-security-best-practices.md:42` |
| Overovanie vydavateľa podľa RFC 9207 | Opravené pravidlo pre prípad chýbajúceho vydavateľa; tok prehliadača klienta NEOVERENÝ | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Uprednostňuje sa CIMD / DCR je zastarané | Prítomné; klasifikácia mechanizmov otestovaná | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Zmätený zástupca | Prítomné; úplná implementácia proxy NEOVERENÁ | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Zdokumentované ako zodpovednosť autorizačného servera; rozsah implementácie NEOVERENÝ | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Únos relácie a identifikátora | Prítomné pre identifikátory; všetky zachované staršie relácie NEOVERENÉ | `02-Security/mcp-security-best-practices.md:56` |
| Vkladanie výziev, otrávenie a nenápadné škodlivé zmeny | Hranice/prítomné sú kontroly zmien metadát; účinnosť NEOVERENÁ | `02-Security/mcp-security-best-practices.md:76` |
| Najmenšie oprávnenia a overovanie vstupov | Prítomné; nie je to dôkaz, že ich vynucuje každý vložený príklad | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / Opätovné naviazanie DNS | NEOVERENÉ vo všetkých príkladoch HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Spracovanie tajomstiev a tokenov/zaznamenávanie PII | Čiastočné pokrytie skenermi; história a všetky cesty zaznamenávania NEOVERENÉ | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID a databázové pravidlá RLS | Skontrolovaný vybraný text; izolácia tenantov a živý tok identity NEOVERENÉ | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Opravený výučbový text vysvetľuje podmienené odmietnutie pri chýbajúcom`iss` vydavateľovi,
stav MRTR chránený integritou a autorizáciu pri každej operácii s identifikátorom.
Databáza, pokročilý OAuth, Entra ID a ďalšie rozsiahle vložené príklady
stále vyžadujú kontrolu za behu aj sémantickú kontrolu riadok po riadku. Netvrdíme, že
všetky postupy autorizácie, shellu, SQL, ciest k súborom, Origin, zaznamenávania tokenov ani spracovania PII
sú bezpečné.

### Pokrytie kontroly kódu

Pomocný nástroj na kontrolu zabezpečenia dostupný v tomto prostredí prijímal iba zmenené
súbory a odmietol kontrolu východiskového stavu, keď bol počiatočný diff prázdny. Preto
jeho odpoveď o prázdnom diffe **nie je** posúdením zraniteľností východiskového stavu.
Netvrdíme, že bola nezávisle potvrdená nová zraniteľnosť východiskového zdrojového kódu.

| # | Závažnosť | Súbor | Riadky | Zraniteľnosť | Miera istoty |
|---|----------|------|-------|---------------|------------|

Prázdna tabuľka zaznamenáva **neúplnú kontrolu východiskového stavu,**, nie nulové riziko v repozitári.
Známe upozornenia na závislosti sú úplne uvedené v obmedzenom registri upozornení.
Možné zistenia týkajúce sa citlivého zdrojového kódu treba nahlásiť cez MSRC, nie vo verejných problémoch.

### Skener závislostí a tajomstiev

| Skener | Výsledok | Obmedzenia pokrytia |
|---|---|---|
| `npm audit --package-lock-only --json` | Pokúsili sme sa skontrolovať všetkých 17 manifestov npm; služba auditu na nakonfigurovanej adrese vo všeobecnosti vracala HTTP 429 | Neskorší úspešný audit projektu autentifikácie stále hlási nevyriešené známe upozornenie. Priame pripojenie k registru zlyhalo pri TLS. Zlyhanie neznamená nulový počet zraniteľností; pokrytie nových upozornení zostáva neoverené. |
| `pip-audit` | Všetkých päť súborov manifestu Pythonu neobsahuje známe zraniteľnosti/skontrolované ciele riešenia závislostí | Prostredie kalkulačky, pokročilé požiadavky, požiadavky obmedzeného prípadového prostredia a obe presne uzamknuté laboratórne prostredia. Nástroj pip bol v izolovanom prostredí aktualizovaný z pôvodne zastaranej verzie a znovu skontrolovaný. Ide o čerstvé riešenia závislostí alebo kontroly presne určených prostredí, podľa uvedeného označenia, nie o skenovanie všetkých historických zámkov. |
| Natívny sken NuGet | **NEOVERENÉ** | `dotnet list package --vulnerable --include-transitive` vyžaduje chýbajúcu súpravu SDK. |
| OWASP dependency-check | **NEOVERENÉ** | Nástroje Java/a Maven nie sú k dispozícii. |
| `cargo audit` | **NEOVERENÉ** | Nástroje Rust/Cargo nie sú k dispozícii. Štyri upozornenia Rust sú naďalej zdokumentované. |
| `govulncheck` | Nevzťahuje sa | Súbory manifestu Go sa nenašli. |
| Gitleaks 8.30.1 | Tri redigované kandidáty v pracovnom strome | Súkromná triáž určila jednu náhradu v shelli, ktorá neobsahuje tajomstvo, a dva expirované dokumentačné tokeny JWT. Platnosť podpisov a to, či sú tieto tokeny v súčasnosti akceptované, zostávajú neoverené; žiadny z nich nebol potvrdený ako aktívne prihlasovacie oprávnenie. Vygenerované preklady, závislosti a zostavenia boli vylúčené. História Git sa neskenovala. |

Doplňujúcimi skenmi, ktoré sa dokončili, sa nezistilo žiadne nové potvrdené upozornenie na aplikáciu nad rámec aktívneho registra
upozornení. Neúplné natívne skeny preto nedokazujú, že GitHub našiel každý problém.
Ak je kandidát skutočným prihlasovacím údajom, považujte ho za kompromitovaný: vlastník ho musí
okamžite vymeniť a rozhodnúť o prepísaní histórie.
Hodnoty tokenov nekopírujte do problémov, PR ani tejto správy.

### Bezpečnostné nastavenia repozitára

Skontrolovali sa iba nastavenia; žiadne sa nezmenili.

| Nastavenie | Pozorovanie | Odporúčaná akcia |
|---|---|---|
| Upozornenia Dependabot | Funkčný prístup na čítanie 185 aktívnych upozornení; koncový bod nastavení vrátil HTTP 404 | Správca by mal potvrdiť nastavenia a po zlúčení povoliť prepočítanie. |
| Aktualizácie zabezpečenia | **NEOVERENÉ: HTTP 404** | Vyžaduje sa overenie správcom; skutočnosť, že nie sú otvorené žiadne PR Dependabot, nedokazuje, že sú aktualizácie vypnuté. |
| Aktualizácie verzií | Nenašli sa sledované súbory `.github/dependabot.yml` ani `.yaml` súbory | Po kontrole správcom doplňte pokrytie pre každý adresár manifestov a ekosystém. |
| Predvolené nastavenie CodeQL/jazyky | **NEOVERENÉ: HTTP 403**, vyžaduje sa oprávnenie správcu; nenašiel sa žiadny sledovaný pracovný postup CodeQL | Potvrďte skutočnú konfiguráciu a pokrytie prítomných jazykov. |
| Skenovanie tajomstiev/ochrana pri odosielaní | **NEOVERENÉ**: koncový bod upozornení vrátil 404, nastavenia zabezpečenia repozitára v odpovedi chýbajú | Správca musí rozlíšiť vypnuté funkcie od nedostatočných prístupových oprávnení. |
| Súkromné nahlasovanie zraniteľností | Rozhranie API výslovne vrátilo `enabled: false` | Potvrďte pravidlá so správcami; zdokumentovanou cestou na nahlasovanie je MSRC. Bez schválenia nepovoľujte konkurenčnú cestu nahlasovania. |

## Problémy v dokumentácii

Kontrola odkazov analyzovala **158 anglických súborov Markdown**, a našla **599 miestnych
výskytov odkazov** a **601 jedinečných externých cieľov** pred novou správou.
Našla 583 existujúcich miestnych ciest a 16 výskytov chýbajúcich ciest. Externé
výsledky: 530 dostupných, 34 odpovedí HTTP 404/a 410 kandidátov potvrdených pomocou GET,
27 neoverených odpovedí HTTP, 9 zlyhaní siete a 1 vynechaná ukážková/miestna adresa URL.
Chyba 404 pri overovaní alebo v závislosti od kontextu nemusí znamenať, že zdroj bol zrušený.

<!-- audit:links -->

| Zdroj | Cieľ | Zistenie |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Chýbajúca cesta (4 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Chýbajúca cesta (2 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Chýbajúca cesta (2 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Chýbajúca cesta (4 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Chýbajúca cesta (2 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Chýbajúca cesta (2 výskyty) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET vrátil 404; náhrada NEOVERENÁ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET vrátil 404; náhrada NEOVERENÁ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET vrátil 404; náhrada NEOVERENÁ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET vrátil 404; náhrada NEOVERENÁ |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET vrátil 404; náhrada NEOVERENÁ |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET vrátil 404; náhrada NEOVERENÁ |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET vrátil 404; náhrada NEOVERENÁ |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; náhrada NEOVERENÁ |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; náhrada NEOVERENÁ |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; náhrada NEOVERENÁ |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; náhrada NEOVERENÁ |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; náhrada NEOVERENÁ |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; náhrada NEOVERENÁ |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; náhrada NEOVERENÁ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; náhrada NEOVERENÁ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; náhrada NEOVERENÁ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; náhrada NEOVERENÁ |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; náhrada NEOVERENÁ |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; náhrada NEOVERENÁ |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; náhrada NEOVERENÁ |

<!-- /audit:links -->

Odkazy v surovom HTML, kotvy nadpisov, dynamicky generované URL a URL vnútri
príkladov v ohraničených blokoch neboli vyčerpávajúco skontrolované. Obmedzené dôkazy obsahujú
všetky mapovania zdrojových/URL. Žiadna náhradná URL nebola uhádnutá len preto, aby sa potlačila
kontrola.

Koreňový súbor README a študijná príručka teraz odkazujú na tento audit a rozlišujú staršie
ukážky od aktuálnej dostupnosti SDK. Záznam zmien uvádza tieto opravy.
Súbory README oboch kalkulačiek dokumentujú ich skutočný starší protokol, testovanie a požiadavky na
stderr. Ostatné úryvky a celá tabuľka učebných materiálov neboli
vyčerpávajúco porovnané so všetkými zmenenými závislosťami.

PR #1279 zvyšuje minimálne požiadavky na verziu TypeScriptu v súboroch README prvého servera, klienta a klienta LLM
na Node.js 20, čím zodpovedá uzamknutému adaptéru Hono namiesto sľubovania
kompatibility s Node.js 18. Všetky uzamknuté rozsahy verzií Node v týchto projektoch
akceptujú 20.0.0; ide o kontrolu metadát, nie o spustenie v Node.js 20.

## Prioritizované nápravné opatrenia

| Priorita | Opatrenie | Zodpovedný modul/rola | Náročnosť |
|---|---|---|---|
| Kritická | Skontrolovať a zlúčiť tri vymedzené PR a potom znova načítať upozornenia; nepredpokladať, že sa automaticky uzavrú | Správcovia modulov 02, 03, 10 | M |
| Kritická | Vyriešiť zostávajúce skupiny upozornení a overiť každú dotknutú cestu; prekážky sú uvedené v obmedzenom registri | Správcovia modulov 03, 04, 10 a ukážky Rust | L |
| Vysoká | Dôverne vyhodnotiť kandidátov na tajné údaje a upozornenia skenovania tajných údajov, ku ktorým nie je prístup; rotovať iba po identifikovaní skutočného poverenia | Vlastník zabezpečenia repozitára, vlastníci poverení | M |
| Vysoká | Dokončiť základnú kontrolu zabezpečenia zdrojového kódu, natívne skenovanie ekosystémov, kontroly HTTP, kontroly cloudových/databáz a čisté inštalácie iba podľa súborov README | Všetci vlastníci ukážok | L |
| Vysoká | Migrovať ukážky starších SDK pomocou regresných testov na úrovni protokolu; zachovať výslovné označenia staršej verzie, kým sa migrácia neoverí | Moduly 03, 04, 09, 10 | L |
| Stredná | Nahradiť neúspešné zástupné testy a pridať chýbajúce dymové testy; doplniť dôkazy o spustení jednotlivých ukážok | Modul 03 a zostávajúce laboratórne cvičenia | L |
| Stredná | Pred akýmkoľvek odôvodneným zamietnutím porovnať tri zastarané upozornenia s grafmi závislostí predvolenej vetvy | Správca zabezpečenia repozitára | S |
| Stredná | Potvrdiť nastavenia zabezpečenia a pod dohľadom správcu pridať pokrytie aktualizácií verzií | Správcovia repozitára | M |
| Nízka | Opraviť potvrdené lokálne odkazy a overiť náhrady za externé kandidáty s chybou 404 | Moduly 02 až 12 a koreňová navigácia | M |
| Nízka | Po zlúčení schválených zmien anglického zdroja znova vygenerovať preklady | Vlastníci automatizácie prekladov | S |

## Rozhodnutia vyžadujúce zásah ľudí

- Prideliť zodpovedných vlastníkov nevyriešeným skupinám upozornení a nedokončenému vykonaniu
  ukážok; roly vlastníkov uvedené v tejto správe nie sú priradené konkrétnym osobám.
- Rozhodnúť, či zachovať staršie lekcie alebo financovať plne overené migrácie SDK.
- Obnoviť prístup k nedostupným opraveným artefaktom alebo po kontrole kompatibility vybrať podporované
  náhrady. Neobchádzať kontroly certifikátov.
- O zamietnutí upozornení rozhodnúť až po preskúmaní obmedzených dôkazov o uplatniteľnosti
  upozornení; v rámci tejto kontroly sa žiadne nevykonalo.
- Ak je niektorý kandidát na tajný údaj skutočný, zrotovať ho a rozhodnúť, či je potrebné
  prepísať históriu. Nebola vykonaná rotácia poverení ani deštruktívna operácia s históriou.
- Požiadať správcu, aby overil nastavenia skenerov, ku ktorým nie je prístup, a rozhodol, či
  je vypnuté súkromné nahlasovanie zámerné v súlade so zásadami MSRC.
- Zabezpečiť schválené testovacie prostredia cloudových/databáz a poverenia prostredníctvom
  zabezpečených kanálov na zostávajúce živé overenia.

## Dôkazy a záver

V záznamoch auditnej relácie sú časovo označené exporty upozornení pred zmenami a po nich/chyby API,
oficiálne metadáta vydaní, JSON inventára a pripnutí, záznamy príkazov npm,
`pip-audit` výstupy, presné výsledky kontrol požiadaviek stdio, výsledky kontroly odkazov a
redigovaná správa Gitleaks. Obmedzený sprievodný dokument odkazuje na tieto artefakty
bez ukladania poverení ani nespracovaných autentifikovaných bezpečnostných záznamov.

**Aktuálnosť podľa najnovšej špecifikácie MCP: čiastočná. Fungujú všetky ukážky:
nebolo potvrdené. Zabezpečenie: nebolo potvrdené.** Základný stav je aktuálny a
opravené sú konkrétne nedostatky vo výučbe a v kalkulačkách, no osem zaznamenaných
serverov stále používa starší protokol a značný rozsah testovania spustenia a zabezpečenia/nie je overený. Pri poslednom živom dopyte bolo stále
otvorených **185 upozornení Dependabot:
21 kritických, 45 závažných, 97 stredne závažných a 22 nízkych**. Tri PR lokálne presúvajú 149 pôvodných výskytov
upozornení mimo nahlásených rozsahov; tri ďalšie živé upozornenia
už boli vyriešené v auditovanej vetve main a 33 zostávajú lokálne dotknuté alebo nenapravené
Počty upozornení skenovania tajných údajov nie sú známe, nie sú nulové.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->