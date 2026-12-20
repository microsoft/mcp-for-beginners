# Audit validácie kurikula MCP

> **Historická základná línia, 2. decembra 2026:** Táto čiastková správa zachováva
> pôvodné snímky auditu a výsledky vzoriek; nejde o aktuálnu správu o stave migrácie
> ani o potvrdenie bezpečnosti. Pozrite si
> [správu o nápravných opatreniach](./REMEDIATION_REPORT.md) pre následné zmeny, aktuálne
> pokrytie overovaním a zostávajúce prekážky. Správa, ktorá ju dopĺňa, sa
> doručuje samostatne v [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> jej relatívny odkaz bude funkčný až po zlúčení tohto PR.
>
> **Oprava, 3. decembra 2026:** Kontrola každého záznamu v rámci koordinačného auditu zistila, že
> oba exporty obsahujúce 185 záznamov mali
> **184 otvorených upozornení** (21 kritických, 45 závažných, 96 stredne závažných, 22 nízkych) a jedno stredne závažné
> upozornenie, ktoré už bolo opravené 23. októbra, ešte pred týmto auditom. Nezávislý
> stránkovaný dotaz tieto stavy potvrdil. Banner uvádzajúci 184 upozornení pri odoslaní bol
> správny; 185 vrátených záznamov neznamenalo 185 otvorených upozornení. Žiadne živé uzavretie
> sa nepripisuje navrhovaným opravám. Pôvodné počty uvedené nižšie sa zachovávajú
> ako historické údaje, nie ako opravené súčty aktuálneho stavu; pozrite si
> [správu o nápravných opatreniach](./REMEDIATION_REPORT.md) konečné zosúladenie.
> Odmietnuté upozornenia Dependabotu
> otvorené upozornenia skenovania kódu a bezpečnostné upozornenia repozitára mali všetky počet
> nula; tieto počty nepotvrdzujú pokrytie skenovaním. Skenovanie tajomstiev
> vrátilo HTTP 404 a bezpečnostné nastavenia vrátili HTTP 403/404, takže tieto údaje
> zostávajú **NEOVERENÉ**. Opravy v otvorených PR nie sú živým uzavretím upozornení.

## Zhrnutie pre vedenie

**Stav: čiastočný; nejde o potvrdenie bezpečnosti.** Tento audit vychádzal z
`main` v čase `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. decembra,
2026. Vygenerované preklady a preložené obrázky boli vylúčené.
Opisy opráv sa vzťahujú na pripravené požiadavky na zlúčenie, nie na zmeny už
zlúčené do `main`.

Aktuálna špecifikácia je stále **2026-07-28**. Niekoľko testovaných príkladov
používa túto revíziu; osem testovaných serverov JavaScript/a TypeScript stále dojednáva
protokol z 25. 11. 2025. Ide o príklady spätnej kompatibility so staršou verziou, nie o implementácie
aktuálneho protokolu.

Obe stránkované snímky GitHubu obsahujú **185 otvorených upozornení Dependabotu**.
Žiadne upozornenia neboli odmietnuté, žiadne požiadavky na zlúčenie neboli zlúčené a žiadne tajomstvo nebolo
vymenené. Skenovanie tajomstiev nebolo prístupné; prázdna odpoveď na otvorené upozornenia skenovania kódu
nepotvrdzuje, že CodeQL pokrýva repozitár.

| Závažnosť | Aktuálne predtým | Aktuálne potom | Nové upozornenia mimo pôvodného rozsahu lokálne | Už odstránené v auditovanej hlavnej vetve | Stále dotknuté alebo lokálne neaktualizované |
|---|---:|---:|---:|---:|---:|
| Kritické | 21 | 21 | 4 | 2 | 15 |
| Závažné | 45 | 45 | 36 | 0 | 9 |
| Stredne závažné | 97 | 97 | 89 | 1 | 7 |
| Nízke | 22 | 22 | 20 | 0 | 2 |
| Spolu | 185 | 185 | 149 | 3 | 33 |

Ide o počty **jednotlivých upozornení**, nie jedinečných zraniteľností. Lokálne
porovnania rozsahov nepredstavujú vyriešenia na GitHube, nové úplné skenovanie upozornení
ani dôkaz zneužiteľnosti. Počty na GitHube sa nezmenia, kým
správcovia nezlúčia príslušné zmeny a GitHub upozornenia neprepočíta.

Obmedzený sprievodný prehľad obsahuje register upozornení s 185 riadkami, pôvodné
a konečné porovnania verzií, identifikátory upozornení, skupiny opráv, jednotlivé
prekážky a úplný inventár. Nespracované autentifikované exporty upozornení a
redigované nálezy skenovania tajomstiev sa zámerne **nezverejňujú v tomto
verejnom repozitári**, v súlade so súborom [SECURITY.md](./SECURITY.md).
Sprievodný prehľad a dôkazy z príkazov sa uchovávajú spolu s reláciou auditu.

## Základná línia

Oficiálne zdroje boli skontrolované **2. 12. 2026 UTC**. Verzia balíka nie je
verziou protokolu a oznámenie o vydaní nedokazuje, že sa vzorka zostaví.

| Komponent | Najnovšia zistená stabilná verzia | Zdroj a kvalifikácia |
|---|---|---|
| Špecifikácia MCP | 2026-07-28 | [Špecifikácia](https://modelcontextprotocol.io/specification), [vydanie](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Úplná stránkovaná história vydaní neobsahovala novšie vydanie ani RC; verzia 2026-07-28-RC predchádza finálnemu vydaniu. |
| Python `mcp` | 2.3.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 alebo novší. |
| Rozdelená súprava SDK pre TypeScript | 2.4.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); klient, server, core a server-legacy sú samostatné balíky. Vydaná verzia adaptéra Node je 2.1.2. |
| Monolitická súprava SDK pre TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Neinštalujte neexistujúcu monolitickú súpravu SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Vykonávanie za behu zostáva tu neoverené. |
| Súprava SDK pre Java | 2.2.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Oficiálne vydanie](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI a základná súprava SDK pre Java majú odlišné čísla verzií. |
| Rust `rmcp` | 3.12.1 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nie je prítomný | V auditovaných anglických moduloch sa nenašli žiadne sledované súbory manifestov závislostí Go. |
| MCP Inspector | vydanie 2.17.0 | [Oficiálne vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Nakonfigurované zrkadlo npm uvádzalo verziu 2.16.0; zhoda publikovaných vydaní a vykonanie Inspector 2.17.0 sú **NEOVERENÉ**. |
| Autorizácia | 2026-07-28 | [Oficiálne požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Osvedčené bezpečnostné postupy | 2026-07-28 | [Oficiálne bezpečnostné pokyny](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Register upozornení

Obmedzený register obsahuje jeden riadok pre každé živé upozornenie vrátane zdroja,
čísla, GHSA/CVE, závažnosti a uvedeného skóre CVSS, balíka, ekosystému, manifestu,
modulu, dotknutého rozsahu, opravenej verzie, vzťahu a rozsahu závislosti,
PR Dependabotu, veku v dňoch UTC, základných a konečných verzií a výsledného stavu.
Chýbajúce polia sú označené ako **NEOVERENÉ**, a ich hodnoty sa neodvodzujú.

Export zahŕňa všetky strany otvorených a odmietnutých upozornení Dependabotu, otvorené
upozornenia skenovania kódu a bezpečnostné upozornenia repozitára. Obe snímky vrátili:

| Zdroj | Zistený výsledok |
|---|---|
| Otvorené upozornenia Dependabotu | 185: 179 npm, 2 pip, 4 Rust |
| Odmietnuté upozornenia Dependabotu | 0 |
| Otvorené upozornenia skenovania kódu | 0; povolenie skenera a pokrytie jazykov neoverené |
| Otvorené upozornenia skenovania tajomstiev | **NEOVERENÉ: HTTP 404**, zakázané alebo neprístupné |
| Bezpečnostné upozornenia repozitára | 0 |
| Otvorené PR Dependabotu | 0; neexistujú PR Dependabotu na kontrolu ani zlúčenie |

Tri živé upozornenia sú zastarané vzhľadom na auditované `main` súbory zámku. V
obmedzenej prílohe sú zaznamenané presné dôkazy a odporúča sa prepočet predtým, ako sa začne uvažovať o
odmietnutí. Tieto upozornenia sa nepripisujú týmto opravám. `inaccurate` Ostatné nevyriešené skupiny majú určenú rolu zodpovednej osoby, výslovne uvedenú prekážku a
dočasné zmierňujúce opatrenie; repozitár nepridelil zodpovednosť žiadnej konkrétnej osobe.
Pripravené požiadavky na zlúčenie

### Rozsah

| Požiadavka na zlúčenie | Počet pôvodných upozornení, ktoré sa novo riešia | Obmedzenia | Modul 02 npm |
|---|---|---:|---|
| Všetkých 12 testov autentifikácie prešlo; nejde o tvrdenie, že npm-audit nenašiel nič. | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Modul 03 npm a kalkulačky |
| Dva zástupné testovacie príkazy zlyhávajú; čistú inštaláciu basic-host blokuje prekážka; migrácia zo staršej súpravy SDK nie je dokončená. | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Zámky laboratória modulu 10 |
| Odstránili sa aj dve osirelé položky zámku, ktoré už boli opravené; externé akcie Git | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | desktopu sa nevykonali./Použilo sa natívne rozlíšenie správcu balíkov. Existujúce hodnoty integrity SHA512 |

sa zachovali pre nezmenené artefakty npm. Zámky Pythonu zachovávajú svoje pôvodné
verejné adresy URL artefaktov a hodnoty hash; grafy závislostí zodpovedajú natívnemu
opätovnému generovaniu. Zámerne sa nezaviedli adresy URL registrov špecifické pre zrkadlá. `uv`
Modul 04 nemá žiadnu čistú zmenu závislostí: pokus o aktualizáciu nevyriešil
jeho zostávajúce upozornenia.
Inventár

## Statický inventár obsahuje

77 kandidátnych koreňových adresárov vzoriek **laboratórií/a manifestov závislostí** naprieč modulmi 00 až 12. Niektoré koreňové adresáre sú zastrešujúce **46
lekcie alebo laboratóriá s vloženým kódom; nejde o tvrdenie, že existuje 77 samostatne spustiteľných** aplikácií ani o úplný výpis každého ohraničeného úryvku kódu.
Zistený typ
Kandidátne koreňové adresáre

<!-- audit:inventory-summary -->

| C | C |
|---|---|
| , Java, Python, Rust, TypeScript# | 10 |
| Java#JavaScript | 1 |
| Markdown | 8 |
| vložené úryvky | 2 |
| Notebook/Python | 16 |
| Rust | 1 |
| TypeScript | 19 |
| Obmedzený inventár obsahuje požadované polia pre každý koreňový adresár: modul, cestu, | 6 |
| jazyk, deklarované prostredie behu, deklaráciu súpravy SDK MCP a vyriešenú verziu, ak | 14 |

<!-- /audit:inventory-summary -->

je dostupná, uvedené a zistené verzie protokolu, signály prenosu, stav kontroly
autentifikácie, detekciu testov, stav kontroly krokov spustenia v súbore README
a počty upozornení podľa závažnosti. Zhody kľúčových slov výslovne nie sú dôkazom správnej autorizácie
ani správania prenosu./Uzamknuté verzie a rozhodnutia o kompatibilite
Aktuálne modulárne balíky TypeScript vo vzorke autentifikácie sa vyriešia na SDK 2.4.0;
rozsahy uvedené v jej manifeste sú kompatibilné s touto stabilnou verziou.

### Testované príklady monolitickej súpravy SDK 1.x zostávajú staršou verziou. Zachovajte ich označenia, kým

- sa súčasne nemigrujú importy, API, manifesty, klienti a kontroly protokolu; samotné úspešné zostavenie
  TypeScriptu nestačí.
- Kryt prípadovej štúdie v Pythone
  zachováva kompatibilitu Chainlit
  Semantic Kernel
- súčasťou kompatibility. Čerstvé obmedzené rozlíšenie prešlo `<2` . Odstránenie/krytu bez otestovania integrácie je
  NEOVERENÉ `pip-audit`Deklarácie Rust
  2.1.0 zaostávajú za stabilnou verziou 3.12.1. Príklady Java používajúce Spring **AI 2.0.2 zaostávajú za verziou 2.1.0. Kompatibilita a náprava pri týchto obmedzeniach**.
- vyžadujú chýbajúce sady nástrojov; bez testovania sa neuskutočnila žiadna aktualizácia na hlavnú verziu. `rmcp` Deklarácie C
  vo verzii 2.4.0 zodpovedajú zistenej základnej verzii SDK, ale obnovenie balíkov,
  zostavenia, testy a vykonanie protokolu zostávajú
- NEOVERENÉ# Závislosti Inspector zahŕňajú staršie a predbežné komponenty SDK. Nezhoda
  zrkadla neumožňuje tvrdiť, že bola nainštalovaná najnovšia verzia Inspector. **Obmedzená príloha obsahuje index pripnutí verzií podľa zdrojového riadka a príslušné rozhodnutia.**.
- Výskyty v texte sa automaticky nepovažujú za vynútené obmedzenia závislostí.
  Súlad so špecifikáciou

Nižšie uvedené stavy sa vzťahujú na
citované dôkazy

## a nie na každý výskyt v

repozitári. Správna dokumentácia je odlišná od súladu pri behu. **Požiadavka**, Hodnotenie
Súbor

<!-- audit:conformance -->

| dôkazy v riadkoch | Kvalifikácia | Bezstavové jadro a metadáta požiadavky/V príručke správne; v kóde zostáva staršia verzia | Prešlo sedem moderných kontrol zisťovania v Pythone; osem testovaných cieľov JS |
|---|---|---|---|
| a TS stále používa starší postup nadviazania spojenia. | Zisťovanie a chyby verzií | `01-CoreConcepts/mcp-2026-07-28.md:73` | V príručke a testovanej modernej podmnožine správne/Sedem cieľov odmietlo nepodporovanú verziu s kódom -32022. |
| Hlavičky smerovania a odstránený GET | možnosť obnovenia | `01-CoreConcepts/mcp-2026-07-28.md:73` | V príručke správne; ostatné vzorky HTTP NEOVERENÉ |
| Testy HTTP autentifikácie prešli; neexistuje tvrdenie o súlade HTTP v celom repozitári./Vstupné požiadavky a odpovede MRTR | Nesprávny príklad opravený | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Príklad teraz používa metódu |
| params a objektovú schému; InputRequiredResult overené oproti typom MCP 2.3.0. | Povinný resultType | `01-CoreConcepts/mcp-2026-07-28.md:106` | Chýbajúce vysvetlenie doplnené; testovaná podmnožina správna/Všetky pozorované úspešné odpovede moderných dymových testov obsahujú úplné údaje. |
| Odstránené metódy ping a logging | setLevel | `01-CoreConcepts/mcp-2026-07-28.md:135` | Chýbajúce vysvetlenie doplnené |
| Úroveň protokolovania pre každú požiadavku je zdokumentovaná; neprítomnosť týchto metód nebola vyčerpávajúco testovaná./Úlohy a rozšírenia | V príručke správne; označenia v študijnej príručke opravené | `01-CoreConcepts/mcp-2026-07-28.md:151` | Experimentálne integrácie Tasks neboli úplne vykonané. |
| Polia vyrovnávacej pamäte a deterministické zoznamy | Neúplné vysvetlenie opravené; pozorovaná testovaná podmnožina | `01-CoreConcepts/mcp-2026-07-28.md:170` | Skontrolovali sa moderné odpovede dymových testov s vyrovnávateľným obsahom; opakované zoznamy nástrojov zachovali poradie v rámci každého procesu. |
| Chyba chýbajúceho zdroja -32602 | V príručke správne; pokrytie chyby za behu NEOVERENÉ | `01-CoreConcepts/mcp-2026-07-28.md:144` | Netvrdí sa, že bola otestovaná vetva chýbajúceho zdroja na každom serveri. |
| Գ | Գ | `01-CoreConcepts/mcp-2026-07-28.md:225` | Գ |
| 3.14 Vzorkovanie | Správne upozornenie na zastaranie a náhrada | `03-GettingStarted/14-sampling/README.md:4` | Volania náhrady závislej od poskytovateľa sú bez prihlasovacích údajov NEOVERENÉ. |
| 5.4 Korene | Správne upozornenie na zastaranie a náhrada | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Korene výslovne nie sú mechanizmom riadenia prístupu. |
| 5.6 Vzorkovanie | Správne upozornenie na zastaranie a náhrada | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ladenie/príklady poskytovateľov neboli vyčerpávajúco spustené. |
| Explicitné identifikátory naprieč volaniami | V príručke správne; doplnené objasnenie autorizácie | `01-CoreConcepts/mcp-2026-07-28.md:93` | Zdokumentované sú naviazanie na volajúceho, autorizácia jednotlivých operácií, uplynutie platnosti a odvolanie. |
| Hostiteľ/klient/server/terminológia modelu | V kontrolovaných základných definíciách správne; celková kontrola NEOVERENÁ | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Hostiteľ vytvára komponenty klienta; zámer modelu sám osebe nepredstavuje implementáciu prenosu MCP. |

<!-- /audit:conformance -->

Sedem cieľov Pythonu prijalo zisťovanie z 2026-07-28 a odmietlo nepodporovanú
verziu s `-32022`; osem cieľov JavaScriptu/a TypeScriptu namiesto toho dohodlo zastaranú
ekvivalentnú verziu. Opakované `tools/list` požiadavky mali v rámci
každého testovaného procesu stabilné poradie. To nedokazuje poradie medzi inštanciami ani všetky
scenáre sady testov zhody.

## Výsledky vzorky

**ÚSPEŠNÉ** nižšie znamená, že pomenovaná kontrola prešla, nie že prešiel každý požadovaný
scenár od začiatku do konca. **OPRAVENÉ** označuje reprodukovanú a opravenú
chybu. **ZLYHANIE** znamená, že vykonaná kontrola zlyhala. **BLOKOVANÉ** znamená, že požadované
pokrytie je neúplné. Nasleduje úplná matica pre jednotlivé korene.

<!-- audit:sample-results -->

| Koreň | Vykonané kontroly | Stav | Kvalifikácia |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Balík npm ÚSPEŠNÉ | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/ukážky zostáva neúplné |
| `03-GettingStarted/01-first-server/solution/dotnet` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/01-first-server/solution/java` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/01-first-server/solution/python` | stdio ÚSPEŠNÉ (2026-07-28) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/01-first-server/solution/typescript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/02-client` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/dotnet` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/java` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/rust` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/server` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/02-client/solution/typescript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/java` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/rust` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/03-llm-client/solution/typescript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio ÚSPEŠNÉ (2026-07-28) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/10-advanced/code/python` | stdio ÚSPEŠNÉ (2026-07-28) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | Balík npm ZLYHANIE | ZLYHANIE | Zostavenie prešlo; deklarovaný test je neúspešný zástupný test |
| `03-GettingStarted/11-simple-auth/code/basic/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Balík npm ÚSPEŠNÉ | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/ukážky zostáva neúplné |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Balík npm ÚSPEŠNÉ | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/ukážky zostáva neúplné |
| `03-GettingStarted/11-simple-auth/solution/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Balík npm ÚSPEŠNÉ | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/ukážky zostáva neúplné |
| `03-GettingStarted/14-sampling/code/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/14-sampling/solution/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Balík npm ZLYHANIE | ZLYHANIE | Zostavenie prešlo; deklarovaný test je neúspešný zástupný test |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Balík npm ZLYHANIE | BLOKOVANÉ | Čistú inštaláciu znemožnil nedostupný povinný artefakt zrkadla |
| `03-GettingStarted/samples/csharp/src` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/samples/java/calculator` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/samples/javascript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | OPRAVENÉ | Reprodukované zlyhanie protokolu stdout opravené; regresný test aritmetiky a delenia nulou prešiel |
| `03-GettingStarted/samples/python` | stdio ÚSPEŠNÉ (2026-07-28); 2 testy pytest a priame kontroly protokolových/funkcií ÚSPEŠNÉ | ÚSPEŠNÉ | Kontroly stdio kalkulačky prešli; nejde o všeobecnú certifikáciu zhody |
| `03-GettingStarted/samples/rust` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `03-GettingStarted/samples/typescript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | OPRAVENÉ | Reprodukované zlyhanie protokolu stdout opravené; regresný test aritmetiky a delenia nulou prešiel |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/java/containerapp` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `04-PracticalImplementation/samples/javascript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | stdio ÚSPEŠNÉ (2026-07-28) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | Balík npm ÚSPEŠNÉ; stdio ÚSPEŠNÉ (2025-11-25) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `05-AdvancedTopics` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `05-AdvancedTopics/mcp-oauth2-demo` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `05-AdvancedTopics/web-search-mcp` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `08-BestPractices/reliability-sidecars/python` | 6 testov unittest ÚSPEŠNÉ | ÚSPEŠNÉ | Bolo otestované zdokumentované lokálne cvičenie spoľahlivosti; integrácia s hostovanou službou sa netvrdí |
| `09-CaseStudy/docs-mcp/solution/python` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio ÚSPEŠNÉ (2026-07-28) | BLOKOVANÉ | Test stdio prešiel; nejde o úplnú validáciu README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Balík npm ÚSPEŠNÉ | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/ukážky zostáva neúplné |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOKOVANÉ (2026-07-28) | BLOKOVANÉ | Zisťovanie/falošné údaje o počasí prešli; externé nástroje Git a VS Code neboli zámerne spustené |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Balík npm ÚSPEŠNÉ | BLOKOVANÉ | Kontroly zostavenia/a inštalácie prešli; úplné pokrytie integrácie/ukážky zostáva neúplné |
| `11-MCPServerHandsOnLabs/00-Introduction` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/01-Architecture` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/02-Security` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/03-Setup` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/04-Database` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | NEOVERENÉ spustenie; iba statický súpis | BLOKOVANÉ | Požadované čisté nastavenie iba z README, spustenie,/volania nástrojov alebo integrácie neboli úplne otestované |
| `11-MCPServerHandsOnLabs/06-Tools` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |
| `11-MCPServerHandsOnLabs/08-Testing` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |
| `11-MCPServerHandsOnLabs/10-Deployment` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NEOVERENÉ spustenie; iba statický inventár | BLOKOVANÉ | Požadované čisté nastavenie iba podľa README, spustenie/volaní nástrojov alebo integrácií nebolo úplne otestované |

<!-- /audit:sample-results -->

### Príkazy a pozorovaný výstup

| Kontrola | Príkazy | Pozorované dôkazy |
|---|---|---|
| Kontroly projektov npm | V každom zo 17 projektov: `npm ci --ignore-scripts --no-audit --no-fund`, deklarované zostavenie, deklarované testy, ak sú k dispozícii | Prešlo 14 skupín príkazov, 3 zlyhali. Väčšina projektov nemá testy. Skripty životného cyklu boli zámerne vypnuté, takže nejde o doslovné spustenie všetkých postupov nastavenia z README. |
| Regresná kontrola kalkulačky | JavaScript `npm test`; TypeScript `npm test` zostavenia, po ktorých sa spustia spoločné testy | Obe kontroly prešli. Pred opravou úvodný text na stdout spôsoboval zlyhanie pri parsovaní JSON. Otestované sú všetky štyri aritmetické nástroje aj delenie nulou. |
| Autentifikácia v TypeScripte | `npm run build` a `npm test` | Zostavenie a 12 testov prešlo. Prihlásenie cez externého poskytovateľa autorizácie nebolo otestované. |
| Kalkulačka v Pythone | `python -m pytest -q`; existujúce `test_calculator.py` | dva testy pytest a priame kontroly funkcií/protokolu prešli. |
| Bočný proces na zvýšenie spoľahlivosti | `python -m unittest discover` v jeho ukážkovom adresári | Prešlo šesť testov vrátane prípadov zlyhania,/reštartu/a súbežnosti. |
| Kontrola protokolu Stdio | Lokálne v relácii `smoke-stdio.py` spustí každý server a odošle JSON-RPC | 14 PREŠLO, 1 BLOKOVANÉ. Otestované bolo zisťovanie alebo zastaraná inicializácia, opakované vypisovanie nástrojov, bezpečné skontrolované volania nástrojov, sprístupnené zdroje,/šablóny a výzvy. Požadované moderné `resultType` a polia vyrovnávacej pamäte boli skontrolované. |
| Syntax Pythonu | Parsovanie všetkých sledovaných anglických súborov Pythonu pomocou `ast.parse` | Parsovaných 39 súborov. Nedokazuje to správnosť za behu. |
| Obnovenie zámku laboratória | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Obnovené oba finálne kanonické súbory zámku; každý obsahuje 38 balíkov. Kontroly dymovým testom použili presne tieto laboratórne prostredia. |

Projekty advanced TypeScript a MCP Apps my-app sa zostavia, ale ich deklarované
testovacie skripty sú nefunkčné zástupné prvky. Projekt basic-host nedokáže dokončiť čistú
inštaláciu, pretože nakonfigurované zrkadlo vracia pri požadovanom artefakte stav 404.
Tieto zlyhania nezamlčujte ani neoznačujte ukážky za úplne otestované.

V izolovaných nástrojoch auditu boli použité Node 24.23.0 a Python 3.13.14. Hostiteľ
mal runtime .NET, ale nie súpravu SDK pre .NET, a nemal nástroje Java/Maven ani Rust/Cargo.
Tieto zostavenia, testy, natívne skenery a živé kontroly protokolu sú **NEOVERENÉ**.
Na zdieľanom počítači sa nevykonali žiadne globálne zmeny runtime.

Kód závislý od cloudu, vyradenie modelu/dostupnosť nasadenia, Azure
konfigurácia, živé toky poskytovateľov OAuth, izolácia RLS databázy, interakcia s VS Code
a správanie HTTP mimo testov autentifikácie zostávajú **NEOVERENÉ**.
Neboli poskytnuté žiadne poverenia. Aliasy nasadenia sa nesmú považovať za
kanonické ID modelov. Nie každý úryvok z README bol skompilovaný ani porovnaný s
jeho implementáciou a chýbajúce dymové testy neboli doplnené do všetkých laboratórnych projektov.

## Zistenia v oblasti bezpečnosti

### Kontrola obsahu

Už existujúca [príručka zabezpečenia zdrojového kódu](./02-Security/mcp-security-best-practices.md)
sa venuje overovaniu publika tokenov, zákazu passthrough, identifikátorom naviazaným na volajúceho,
minimálnym oprávneniam, hraniciam vstupov, zmenám definícií nástrojov a súhlasu s proxy.
Ukážka [autentifikácie](./02-Security/samples/cimd-dcr-auth/README.md) rozlišuje
overovanie servera zdrojov od zodpovedností/autorizačného servera,
uprednostňuje CIMD, dokumentuje kontroly PKCE a SSRF a má otestované testy JWT a
rozsahov. Tieto zistenia nepredstavujú úplnú kontrolu každého úryvku týkajúceho sa bezpečnosti.

<!-- audit:security-coverage -->

| Téma | Posúdenie | Súbor/dôkazy s číslami riadkov |
|---|---|---|
| OAuth 2.1 / PKCE | Je uvedené v nastavení autentifikácie; živý tok poskytovateľa NEOVERENÝ | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadáta chráneného zdroja a indikátory zdroja | Uvedené v pokynoch k autentifikácii; interoperabilita medzi poskytovateľmi NEOVERENÁ | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Overovanie publika / žiadny passthrough | Prítomné; testy JWT/a rozsahov v ukážke autentifikácie prešli | `02-Security/mcp-security-best-practices.md:42` |
| Overovanie vydavateľa podľa RFC 9207 | Opravené podmienené pravidlo chýbajúceho vydavateľa; tok klienta v prehliadači NEOVERENÝ | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Uprednostňuje sa CIMD / DCR je zastarané | Prítomné; klasifikácia mechanizmu otestovaná | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Zmätený zástupca | Prítomné; úplná implementácia proxy NEOVERENÁ | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentované ako zodpovednosť autorizačného servera; rozsah implementácie NEOVERENÝ | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Únos relácie a identifikátora | Prítomné pre identifikátory; všetky zachované staršie relácie NEOVERENÉ | `02-Security/mcp-security-best-practices.md:56` |
| Vkladanie škodlivých pokynov, otrávenie a rug pull | Hranice/kontroly zmien metadát sú prítomné; účinnosť NEOVERENÁ | `02-Security/mcp-security-best-practices.md:76` |
| Minimálne oprávnenia a overovanie vstupov | Prítomné; nedokazuje to, že ich uplatňuje každý vložený príklad | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / Opätovné naviazanie DNS | NEOVERENÉ vo všetkých príkladoch HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Spracovanie tajomstiev a tokenov/zaznamenávanie PII | Čiastočné pokrytie skenerom; história a všetky cesty zaznamenávania NEOVERENÉ | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID a RLS databázy | Skontrolovaný vybraný text; izolácia nájomníkov a živý tok identity NEOVERENÉ | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Opravený výukový text vysvetľuje podmienené odmietnutie pri chýbajúcom`iss` vydavateľovi,
stav MRTR chránený integritou a autorizáciu pri každej operácii s identifikátorom.
Databáza, pokročilé OAuth, Entra ID a ďalšie rozsiahle vložené príklady
stále vyžadujú kontrolu za behu a sémantickú kontrolu riadok po riadku. Netvrdíme, že
všetka autorizácia, práca so shellom, SQL, cestami k súborom, Origin, zaznamenávanie tokenov ani spracovanie PII
sú bezpečné.

### Rozsah kontroly kódu

Pomocný nástroj na kontrolu zabezpečenia dostupný v tomto prostredí akceptoval iba zmenené
súbory a odmietol kontrolu základnej verzie, keď bol počiatočný rozdiel prázdny. Preto
jeho odpoveď o prázdnom rozdiele **nie je** posúdením zraniteľností základnej verzie.
Netvrdíme, že bola nezávisle potvrdená nová zraniteľnosť zdrojového kódu základnej verzie.

| # | Závažnosť | Súbor | Riadky | Zraniteľnosť | Spoľahlivosť |
|---|----------|------|-------|---------------|------------|

Prázdna tabuľka znamená **neúplnú kontrolu základnej verzie,**, nie nulové riziko v repozitári.
Známe upozornenia na závislosti sú úplne uvedené v obmedzenom registri upozornení.
Potenciálne citlivé zistenia v zdrojovom kóde sa musia nahlásiť cez MSRC, nie prostredníctvom verejných problémov.

### Skener závislostí a tajomstiev

| Skener | Výsledok | Obmedzenia pokrytia |
|---|---|---|
| `npm audit --package-lock-only --json` | Pokus o kontrolu všetkých 17 manifestov npm; konfigurácia auditovacej služby ju vo veľkej miere blokovala chybou HTTP 429 | Neskorší úspešný audit projektu autentifikácie stále hlási nevyriešené známe upozornenie. Priamy prístup do registra zlyhal pri TLS. Zlyhanie neznamená nulový počet zraniteľností; pokrytie nových upozornení zostáva neoverené. |
| `pip-audit` | Žiadne známe zraniteľnosti vo všetkých piatich cieľoch riešenia závislostí z manifestov Pythonu/ktoré boli skontrolované | Prostredie kalkulačky, pokročilé požiadavky, požiadavky obmedzenej prípadovej štúdie a obe presné zmrazené laboratórne prostredia. Zastaraný nástroj pip bol v izolovanom prostredí aktualizovaný a opätovne skontrolovaný. Ide o nové riešenia závislostí alebo kontroly presných prostredí, ako je uvedené, nie o skenovanie všetkých historických súborov zámku. |
| Natívne skenovanie NuGet | **NEOVERENÉ** | `dotnet list package --vulnerable --include-transitive` vyžaduje chýbajúcu súpravu SDK. |
| OWASP dependency-check | **NEOVERENÉ** | Nástroje Java/a Maven nie sú k dispozícii. |
| `cargo audit` | **NEOVERENÉ** | Nástroje Rust/a Cargo nie sú k dispozícii. Štyri upozornenia Rust sú stále zdokumentované. |
| `govulncheck` | Neuplatňuje sa | Nenašli sa žiadne manifesty Go. |
| Gitleaks 8.30.1 | Tri kandidáty v pracovnom strome s redigovanými údajmi | Súkromná triáž identifikovala jednu náhradu príkazu shellu, ktorá neobsahuje tajomstvo, a dva expirované dokumentačné JWT. Platnosť podpisov a súčasné prijímanie týchto tokenov zostávajú neoverené; žiadny z nich nie je potvrdený ako aktívne poverenie. Vygenerované preklady, závislosti a zostavenia boli vylúčené. História Git sa neskenovala. |

Dokončené doplnkové skenovania nepotvrdili žiadne nové upozornenie týkajúce sa aplikácie nad rámec aktívneho registra
zistení. Neúplné natívne skenovania znamenajú, že to nie je
dôkaz, že GitHub našiel všetky problémy. Ak je kandidát skutočným poverením, považujte
ho za kompromitovaný: vlastník ho musí okamžite vymeniť a rozhodnúť o prepísaní
histórie. Nekopírujte hodnoty tokenov do problémov, PR ani tejto správy.

### Nastavenia zabezpečenia repozitára

Nastavenia sa iba skontrolovali; žiadne sa nezmenili.

| Nastavenie | Pozorovanie | Odporúčaná akcia |
|---|---|---|
| Upozornenia Dependabot | Funkčný prístup na čítanie 185 aktívnych upozornení; koncový bod nastavení HTTP 404 | Správca by mal potvrdiť nastavenia a po zlúčení povoliť prepočet. |
| Aktualizácie zabezpečenia | **NEOVERENÉ: HTTP 404** | Vyžaduje sa overenie správcom; absencia otvorených PR Dependabot nedokazuje, že sú aktualizácie vypnuté. |
| Aktualizácie verzií | Žiadny sledovaný `.github/dependabot.yml` alebo `.yaml` nájdený | Po kontrole správcom doplňte pokrytie pre každý adresár manifestov a ekosystém. |
| Predvolené nastavenie CodeQL/jazyky | **NEOVERENÉ: HTTP 403**, vyžaduje sa oprávnenie správcu; nenašiel sa žiadny sledovaný pracovný postup CodeQL | Potvrďte skutočnú konfiguráciu a pokrytie prítomných jazykov. |
| Skenovanie tajomstiev/ochrana pri odoslaní | **NEOVERENÉ**: koncový bod upozornení 404, nastavenia zabezpečenia repozitára v odpovedi chýbajú | Správca musí rozlíšiť vypnuté funkcie od nedostatočných prístupových práv. |
| Súkromné nahlasovanie zraniteľností | Rozhranie API výslovne vrátilo `enabled: false` | Potvrďte pravidlá s hlavnými správcami; zdokumentovanou cestou na nahlasovanie je MSRC. Bez schválenia nepovoľujte konkurenčný spôsob nahlasovania. |

## Problémy v dokumentácii

Kontrola odkazov spracovala **158 súborov Markdown v angličtine**, a našla **599 miestnych
výskytov odkazov** a **601 jedinečných externých cieľov** pred novou správou.
Našla 583 existujúcich miestnych ciest a 16 výskytov chýbajúcich ciest. Externé
výsledky zahŕňali 530 dostupných, 34 odpovedí HTTP 404/kandidátov 410 potvrdených metódou GET,
27 neoverených odpovedí HTTP, 9 zlyhaní siete a 1 preskočenú ukážkovú/miestnu URL.
Overenie vyžadujúca alebo od kontextu závislá odpoveď 404 nemusí znamenať, že zdroj bol vyradený.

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
uzavretých blokov príkladov neboli vyčerpávajúco skontrolované. Obmedzené dôkazy zachovávajú
všetky mapovania zdrojových/URL. Náhradná URL nebola uhádnutá len preto, aby sa umlčala
kontrola.

Koreňový README a študijná príručka teraz odkazujú na tento audit a rozlišujú staršie
ukážky od dostupnosti aktuálneho SDK. Záznam zmien uvádza tieto opravy.
README oboch kalkulačiek dokumentujú ich skutočný starší protokol, testovanie a požiadavky na
stderr. Ostatné úryvky a celá tabuľka učebných materiálov neboli
vyčerpávajúco porovnané so všetkými zmenenými závislosťami.

PR #1279 zvyšuje minimálne požiadavky na TypeScript v README pre first-server, client a LLM-client
na Node.js 20, čo zodpovedá uzamknutému adaptéru Hono, namiesto sľubovania
kompatibility s Node.js 18. Všetky uzamknuté rozsahy verzií Node v týchto projektoch
akceptujú 20.0.0; ide o kontrolu metadát, nie o spustenie na Node.js 20.

## Prioritizovaná náprava

| Priorita | Opatrenie | Vlastnícky modul/rola | Náročnosť |
|---|---|---|---|
| Kritická | Skontrolovať a zlúčiť tri PR s vymedzeným rozsahom a potom znova načítať upozornenia; nepredpokladať ich automatické uzavretie | Správcovia modulov 02, 03, 10 | M |
| Kritická | Vyriešiť zostávajúce skupiny upozornení a overiť všetky dotknuté cesty; prekážky sú uvedené v obmedzenom registri | Správcovia modulov 03, 04, 10 a ukážky Rust | L |
| Vysoká | Súkromne preveriť kandidátov na tajné údaje a neprístupné upozornenia skenovania tajných údajov; rotovať ich len po identifikovaní skutočného poverenia | Vlastník zabezpečenia repozitára, vlastníci poverení | M |
| Vysoká | Dokončiť základnú kontrolu zabezpečenia zdrojového kódu, natívne skenovania ekosystémov, kontroly HTTP a cloudu,/kontroly databázy a čisté inštalácie iba podľa README | Všetci vlastníci ukážok | L |
| Vysoká | Migrovať ukážky staršieho SDK pomocou regresných testov na úrovni protokolu; zachovať výslovné označenia staršej verzie až do overenia | Moduly 03, 04, 09, 10 | L |
| Stredná | Nahradiť neúspešné zástupné testy a doplniť chýbajúce dymové testy; dokončiť dôkazy o vykonaní pre každú ukážku | Modul 03 a zostávajúce laboratórne cvičenia | L |
| Stredná | Pred akýmkoľvek odôvodneným zamietnutím zosúladiť tri zastarané upozornenia s grafmi závislostí predvolenej vetvy | Správca zabezpečenia repozitára | S |
| Stredná | Potvrdiť nastavenia zabezpečenia a doplniť pokrytie aktualizácií verzií pod dohľadom správcov | Správcovia repozitára | M |
| Nízka | Opraviť potvrdené lokálne odkazy a overiť náhrady za externé kandidátske adresy s chybou 404 | Moduly 02 až 12 a koreňová navigácia | M |
| Nízka | Po zlúčení schválených zmien anglického zdrojového textu znova vygenerovať preklady | Vlastníci automatizácie prekladov | S |

## Rozhodnutia vyžadujúce ľudské posúdenie

- Prideliť zodpovedných vlastníkov nevyriešeným skupinám upozornení a nedokončenému vykonaniu
  ukážok; roly vlastníkov v tejto správe nie sú priradené konkrétnym osobám.
- Rozhodnúť, či zachovať staršie lekcie alebo financovať plne overené migrácie SDK.
- Obnoviť prístup k nedostupným opraveným artefaktom alebo po kontrole kompatibility zvoliť podporované
  náhrady. Neobchádzať kontroly certifikátov.
- O zamietnutí upozornení rozhodnúť až po preskúmaní obmedzených dôkazov o uplatniteľnosti
  ; tu sa žiadne nevykonalo.
- Ak je ktorýkoľvek kandidát na tajný údaj skutočný, rotovať ho a rozhodnúť, či treba prepísať
  históriu. Nepokúšali sme sa o rotáciu poverení ani o deštruktívnu operáciu s históriou.
- Požiadať správcu, aby overil neprístupné nastavenia skenera a rozhodol, či je
  vypnuté súkromné nahlasovanie zámerné podľa zásad MSRC.
- Zabezpečiť schválené testovacie prostredia pre cloudové/a databázové služby a poverenia prostredníctvom
  zabezpečených kanálov na zostávajúce živé overenia.

## Dôkazy a záver

V auditnej relácii sú uchované časovo označené exporty upozornení pred/a po zmene, chyby API,
oficiálne metadáta vydaní, inventár a JSON s pripnutými verziami, protokoly príkazov npm,
`pip-audit` výstupy, presné výsledky kontrol požiadaviek stdio, výsledky kontroly odkazov a
redigovaná správa Gitleaks. Obmedzený sprievodný dokument odkazuje na tieto artefakty
bez uloženia poverení alebo nespracovaných autentifikovaných bezpečnostných záznamov.

**Aktuálnosť podľa najnovšej špecifikácie MCP: čiastočná. Všetky ukážky fungujú:
nebolo potvrdené. Zabezpečenie: nebolo potvrdené.** Základný stav je aktuálny a
konkrétne nedostatky vo výučbových materiáloch a kalkulačkách sú opravené, ale osem zistených
serverov stále používa starší protokol a rozsiahle pokrytie zabezpečenia/vykonávania
nie je overené. Pri poslednom živom dopyte je stále **185 otvorených upozornení Dependabot:
21 kritických, 45 vysokých, 97 stredných a 22 nízkych**. Tri PR novo presúvajú 149 pôvodných
inštancií upozornení mimo ich nahlásených rozsahov lokálne; tri ďalšie živé upozornenia
už boli v auditovanej hlavnej vetve vyriešené a 33 zostáva lokálne dotknutých alebo nenapravených
Počty upozornení skenovania tajných údajov nie sú známe, nejde o nulu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->