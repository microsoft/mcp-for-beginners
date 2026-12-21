# Audit validace kurikula MCP

> **Historický výchozí stav, 2. prosince 2026:** Tato dílčí zpráva zachovává
> původní snímky auditu a výsledky vzorků; nejde o aktuální zprávu o stavu migrace
> ani o bezpečnostní schválení. Následné změny, aktuální
> [zpráva o nápravě](./REMEDIATION_REPORT.md) pokrytí ověřováním a zbývající překážky popisuje
> doprovodná zpráva. Ta je dodávána
> samostatně v [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> její relativní odkaz vyžaduje začlenění tohoto PR.
>
> **Oprava, 3. prosince 2026:** Při kontrole skutečného stavu
> každého záznamu v rámci koordinujícího auditu se zjistilo, že oba exporty se 185 záznamy obsahovaly
> **184 otevřených upozornění** (21 kritických, 45 vysokých, 96 středních, 22 nízkých) a jedno středně závažné
> upozornění již opravené 23. října, před tímto auditem. Nezávislý
> stránkovaný dotaz tyto stavy potvrdil. Banner uvádějící 184 upozornění
> byl správný; 185 vrácených záznamů neznamenalo 185 otevřených upozornění. Navrženým opravám
> se nepřipisuje žádné uzavření upozornění v živém stavu. Původní počty níže jsou zachovány
> jako historické údaje, nikoli jako opravené aktuální součty; konečné vyrovnání uvádí
> [zpráva o nápravě](./REMEDIATION_REPORT.md) .
> Zamítnutá upozornění Dependabot,
> otevřená upozornění skenování kódu i bezpečnostní oznámení repozitáře vrátila
> nulové počty; tyto počty nedokládají pokrytí skenery. Skenování tajných údajů
> vrátilo HTTP 404 a nastavení zabezpečení vrátilo HTTP 403/404, takže tyto oblasti
> zůstávají **NEOVĚŘENÉ**. Opravy v otevřených PR nepředstavují uzavření upozornění v živém stavu.

## Shrnutí pro vedení

**Stav: částečný; nejde o bezpečnostní schválení.** Tento audit vycházel z
`main` na `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` dne 2. prosince
2026. Generované překlady a přeložené obrázky byly vyloučeny.
Popisy oprav se vztahují k připraveným pull requestům, nikoli ke změnám již
sloučeným do `main`.

Aktuální specifikací je stále **2026-07-28**. Několik testovaných příkladů
používá tuto revizi; osm testovaných serverů JavaScript/TypeScript stále vyjednává
2025-11-25. Jde o příklady kompatibility se starší verzí, nikoli o implementace
aktuálního protokolu.

Oba stránkované snímky GitHubu obsahují **185 otevřených upozornění Dependabot**.
Žádná upozornění nebyla zamítnuta, žádné pull requesty nebyly sloučeny a žádný tajný údaj nebyl
obměněn. Skenování tajných údajů bylo nedostupné; prázdná odpověď s upozorněními
skenování kódu nedokládá, že CodeQL pokrývá repozitář.

| Závažnost | V živém stavu před | V živém stavu po | Nově mimo původní rozsah lokálně | Již vyřešeno v auditované větvi main | Stále zasaženo nebo lokálně neaktualizováno |
|---|---:|---:|---:|---:|---:|
| Kritická | 21 | 21 | 4 | 2 | 15 |
| Vysoká | 45 | 45 | 36 | 0 | 9 |
| Střední | 97 | 97 | 89 | 1 | 7 |
| Nízká | 22 | 22 | 20 | 0 | 2 |
| Celkem | 185 | 185 | 149 | 3 | 33 |

Jde o **počty jednotlivých upozornění**, nikoli unikátních zranitelností. Lokální
porovnání rozsahů nejsou vyřešením na GitHubu, novým úplným skenem bezpečnostních oznámení
ani důkazem zneužitelnosti. Počty na GitHubu zůstanou beze změny, dokud
správci nesloučí příslušné změny a GitHub upozornění nepřepočítá.

Doprovodná zpráva s omezeným přístupem obsahuje registr upozornění se 185 řádky, původní
a konečná porovnání verzí, identifikátory bezpečnostních oznámení, skupiny oprav, jednotlivé
překážky a úplný inventář. Surové exporty upozornění získané s autentizací a
redigovaní kandidáti nalezení při skenování tajných údajů záměrně **nejsou commitováni do tohoto
veřejného repozitáře**, v souladu s [SECURITY.md](./SECURITY.md).
Doprovodná zpráva a doklady o příkazech jsou uchovány spolu s auditní relací.

## Výchozí stav

Oficiální zdroje byly zkontrolovány **2026-12-02 UTC**. Verze balíčku není
verzí protokolu a oznámení vydání nedokazuje, že lze příklad sestavit.

| Komponenta | Nejnovější zjištěná stabilní verze | Zdroj a upřesnění |
|---|---|---|
| Specifikace MCP | 2026-07-28 | [Specifikace](https://modelcontextprotocol.io/specification), [vydání](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [přehled změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Úplná stránkovaná historie vydání neobsahovala novější vydání ani RC; 2026-07-28-RC předchází finálnímu vydání. |
| Python `mcp` | 2.3.0 | [Oficiální vydání](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 nebo novější. |
| Rozdělené SDK TypeScript | 2.4.0 | [Oficiální vydání](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core a server-legacy mají samostatné balíčky. Verze adaptéru Node je 2.1.2. |
| Monolitické SDK TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Oficiální vydání](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Neinstalujte neexistující monolitické SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Oficiální vydání](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Spuštění zde zůstává neověřené. |
| Java SDK | 2.2.0 | [Oficiální vydání](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Oficiální vydání](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI a základní Java SDK mají odlišná čísla verzí. |
| Rust `rmcp` | 3.12.1 | [Oficiální vydání](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Není přítomen | V auditovaných anglických modulech nebyly nalezeny žádné sledované manifesty závislostí Go. |
| MCP Inspector | Vydání 2.17.0 | [Oficiální vydání](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Nakonfigurované zrcadlo npm uvádělo 2.16.0; shoda publikovaných verzí a spuštění Inspector 2.17.0 jsou **NEOVĚŘENÉ**. |
| Autorizace | 2026-07-28 | [Oficiální požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Osvědčené bezpečnostní postupy | 2026-07-28 | [Oficiální bezpečnostní pokyny](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registr upozornění

Registr s omezeným přístupem obsahuje jeden řádek pro každé živé upozornění, včetně zdroje,
čísla, GHSA/CVE, závažnosti a uvedeného skóre CVSS, balíčku, ekosystému, manifestu,
modulu, dotčeného rozsahu, opravené verze, vztahu a rozsahu závislosti,
PR Dependabot, stáří ve dnech UTC, výchozích a konečných verzí a způsobu vyřízení.
Chybějící pole jsou označena jako **NEOVĚŘENO**, a nejsou odvozována.

Export zahrnuje všechny stránky otevřených a zamítnutých upozornění Dependabot, otevřených
upozornění skenování kódu a bezpečnostních oznámení repozitáře. Oba snímky vrátily:

| Zdroj | Zjištěný výsledek |
|---|---|
| Otevřená upozornění Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Zamítnutá upozornění Dependabot | 0 |
| Otevřená upozornění skenování kódu | 0; zapnutí skeneru a pokrytí jazyků neověřeno |
| Otevřená upozornění skenování tajných údajů | **NEOVĚŘENO: HTTP 404**, vypnuto nebo nedostupné |
| Bezpečnostní oznámení repozitáře | 0 |
| Otevřené PR Dependabot | 0; žádná PR Dependabot ke kontrole nebo sloučení |

Tři živá upozornění jsou vzhledem k auditovaným souborům zámků v `main` zastaralá. Příloha
s omezeným přístupem zaznamenává přesné důkazy a doporučuje přepočet před
zvážením zamítnutí `inaccurate` . Nepřipisují se těmto opravám.
Ostatní nevyřešené skupiny mají určenou roli odpovědné osoby, výslovně uvedenou překážku
a dočasné zmírňující opatření; repozitář nepřidělil konkrétní odpovědnou osobu.

### Připravené pull requesty

| Rozsah | Pull request | Nově řešená původní jednotlivá upozornění | Omezení |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Všech 12 testů auth prochází; nejde o tvrzení, že npm audit nehlásí problémy. |
| Modul 03 npm a kalkulačky | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dva zástupné testovací příkazy selhávají; čistá instalace basic-host je blokována; migrace staršího SDK není dokončena. |
| Soubory zámků cvičení modulu 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Odstraněny byly také dvě osiřelé položky souborů zámků, které již byly opraveny; externí akce Git/desktop nebyly spuštěny. |

Bylo použito nativní řešení závislostí správci balíčků. Stávající hodnoty integrity SHA512
byly zachovány pro nezměněné artefakty npm. Soubory zámků Pythonu zachovávají původní
veřejné adresy URL a hashe artefaktů; jejich grafy závislostí odpovídají nativnímu `uv`
opětovnému vygenerování. Nebyly záměrně zavedeny žádné adresy URL registrů specifické pro zrcadlo.
Modul 04 nemá žádnou výslednou změnu závislostí: pokus o aktualizaci nevyřešil
jeho zbývající upozornění.

## Inventář

Statický inventář obsahuje **77 kandidátních kořenů příkladů/cvičení** a **46
manifestů závislostí** v modulech 00 až 12. Některé kořeny jsou zastřešující
lekce nebo cvičení s vloženým kódem; nejde o tvrzení, že existuje 77 samostatně spustitelných
aplikací, ani o vyčerpávající výčet všech ohraničených úryvků.

<!-- audit:inventory-summary -->

| Zjištěný typ | Kandidátní kořeny |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/vložené úryvky | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Inventář s omezeným přístupem poskytuje požadovaná pole pro každý kořen: modul, cestu,
jazyk, deklarované běhové prostředí, deklaraci MCP SDK a určenou verzi, je-li
k dispozici, zmíněné a zjištěné verze protokolu, indikace transportu, stav kontroly
autorizace, detekci testů, stav kontroly README/postupu spuštění a počty upozornění
podle závažnosti. Shody klíčových slov výslovně nejsou důkazem správné autorizace
ani chování transportu.

### Připnutí verzí a rozhodnutí o kompatibilitě

- Aktuální modulární balíčky TypeScript v příkladu auth se řeší na SDK 2.4.0;
  rozsahy v jeho manifestu jsou s touto stabilní řadou kompatibilní.
- Testované příklady s monolitickým SDK 1.x zůstávají zastaralé. Ponechte jejich označení, dokud
  nebudou importy, API, manifesty, klienti a kontroly protokolu migrovány společně;
  samotné úspěšné sestavení TypeScriptu nestačí.
- Omezení verze Pythonu v případové studii `<2` chrání kompatibilitu Chainlit/Semantic Kernel
  . Nové řešení závislostí s omezením prošlo `pip-audit`. Odstranění
  tohoto omezení bez vyzkoušení integrace je **NEOVĚŘENÉ**.
- Deklarace Rust `rmcp` ve verzi 2.1.0 zaostávají za stabilní verzí 3.12.1. Příklady Java používající Spring
  AI 2.0.2 zaostávají za verzí 2.1.0. Kompatibilita a náprava za těchto omezení
  vyžadují chybějící sady nástrojů; žádná netestovaná aktualizace hlavní verze nebyla použita.
- Deklarace C# ve verzi 2.4.0 odpovídají zjištěnému výchozímu stavu SDK, ale obnovení balíčků,
  sestavení, testy a provádění protokolu zůstávají **NEOVĚŘENÉ**.
- Závislosti Inspectoru zahrnují starší a předběžné komponenty SDK. Rozpor
  v zrcadle brání tvrzení, že byl nainstalován nejnovější Inspector.

Příloha s omezeným přístupem obsahuje index připnutých verzí po řádcích zdrojového kódu a příslušná rozhodnutí.
Zmínky v textu se automaticky nepovažují za vynucená omezení verzí závislostí.

## Shoda se specifikací

Níže uvedené stavy se vztahují k **citovaným důkazům**, nikoli ke každému výskytu v
repozitáři. Správná dokumentace se liší od shody za běhu.

<!-- audit:conformance -->

| Požadavek | Hodnocení | Soubor/důkaz na řádku | Upřesnění |
|---|---|---|---|
| Bezstavové jádro a metadata požadavků | V příručce správně; starší kód zůstává | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sedm moderních kontrol zjišťování v Pythonu prošlo; osm testovaných cílů JS/TS stále používá starší handshake. |
| Zjišťování a chyby verzí | V příručce a testované moderní podmnožině správně | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sedm cílů odmítlo nepodporovanou verzi s chybou -32022. |
| Směrovací hlavičky a odstraněná možnost obnovení/GET | V příručce správně; ostatní příklady HTTP NEOVĚŘENÉ | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Testy HTTP auth procházejí; shoda HTTP v celém repozitáři se netvrdí. |
| Vstupní požadavky a odpovědi MRTR | Chybný příklad opraven | `01-CoreConcepts/mcp-2026-07-28.md:106` | Příklad nyní používá method/params a objektové schéma; InputRequiredResult ověřen proti typům MCP 2.3.0. |
| Povinné resultType | Chybějící vysvětlení doplněno; testovaná podmnožina správná | `01-CoreConcepts/mcp-2026-07-28.md:135` | Všechny pozorované úspěšné moderní odpovědi v základních testech obsahují complete. |
| Odstraněné ping a logging/setLevel | Chybějící vysvětlení doplněno | `01-CoreConcepts/mcp-2026-07-28.md:151` | Úroveň protokolování pro jednotlivé požadavky je zdokumentována; nepřítomnost těchto metod nebyla vyčerpávajícím způsobem testována. |
| Úlohy a rozšíření | V příručce správně; označení ve studijní příručce opravena | `01-CoreConcepts/mcp-2026-07-28.md:170` | Experimentální integrace Tasks nebyly plně spuštěny. |
| Pole mezipaměti a deterministické seznamy | Neúplné vysvětlení opraveno; testovaná podmnožina pozorována | `01-CoreConcepts/mcp-2026-07-28.md:144` | Prozkoumány moderní odpovědi základních testů vhodné pro ukládání do mezipaměti; opakované seznamy nástrojů zachovaly pořadí v rámci každého procesu. |
| Chyba chybějícího zdroje -32602 | V příručce správně; pokrytí chyb za běhu NEOVĚŘENO | `01-CoreConcepts/mcp-2026-07-28.md:225` | Netvrdí se, že byla vyzkoušena větev pro chybějící zdroj u každého serveru. |
| 3.14 Vzorkování | Správné oznámení o zastarání a náhrada | `03-GettingStarted/14-sampling/README.md:4` | Volání náhrady využívající poskytovatele vrací UNVERIFIED bez přihlašovacích údajů. |
| 5.4 Kořeny | Správné oznámení o zastarání a náhrada | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Kořeny výslovně nejsou mechanismem řízení přístupu. |
| 5.6 Vzorkování | Správné oznámení o zastarání a náhrada | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ladění/příklady poskytovatelů nebyly vyčerpávajícím způsobem spuštěny. |
| Explicitní popisovače napříč voláními | V příručce správně; doplněno upřesnění autorizace | `01-CoreConcepts/mcp-2026-07-28.md:93` | Zdokumentováno je svázání s volajícím, autorizace jednotlivých operací, vypršení platnosti a odvolání. |
| Hostitel/klient/server/terminologie modelu | Ve vzorku základních definic správně; celková kontrola UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Hostitel vytváří komponenty klienta; záměr modelu sám o sobě nepředstavuje implementaci přenosu MCP. |

<!-- /audit:conformance -->

Sedm cílů Pythonu přijalo 2026-07-28 zjišťování a odmítlo nepodporovanou
verzi s `-32022`; osm cílů JavaScriptu/a TypeScriptu vyjednalo místo toho starší
ekvivalent. Opakované `tools/list` požadavky měly v rámci
každého testovaného procesu stabilní pořadí. To nedokazuje pořadí napříč instancemi ani pokrytí všech
scénářů sady testů shody.

## Výsledky vzorku

**PASS** níže znamená, že uvedená kontrola prošla, nikoli že byl úspěšný každý požadovaný
scénář od začátku do konce. **FIXED** označuje reprodukovanou a opravenou
závadu. **FAIL** znamená, že provedená kontrola selhala. **BLOCKED** znamená, že požadované
pokrytí není úplné. Následuje úplná matice podle jednotlivých kořenů.

<!-- audit:sample-results -->

| Kořen | Provedené kontroly | Stav | Upřesnění |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle PASS | BLOCKED | Kontroly sestavení/a instalace prošly; úplné pokrytí integrace/ukázky zůstává neúplné |
| `03-GettingStarted/01-first-server/solution/dotnet` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/01-first-server/solution/java` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/02-client` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/02-client/solution/dotnet` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/02-client/solution/java` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/02-client/solution/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/02-client/solution/rust` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/02-client/solution/server` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/03-llm-client/solution/java` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/03-llm-client/solution/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/03-llm-client/solution/rust` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/06-http-streaming/solution/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FAIL | FAIL | Sestavení prošlo; deklarovaný test je neúspěšná zástupná implementace |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle PASS | BLOCKED | Kontroly sestavení/a instalace prošly; úplné pokrytí integrace/ukázky zůstává neúplné |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle PASS | BLOCKED | Kontroly sestavení/a instalace prošly; úplné pokrytí integrace/ukázky zůstává neúplné |
| `03-GettingStarted/11-simple-auth/solution/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle PASS | BLOCKED | Kontroly sestavení/a instalace prošly; úplné pokrytí integrace/ukázky zůstává neúplné |
| `03-GettingStarted/14-sampling/code/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/14-sampling/solution/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FAIL | FAIL | Sestavení prošlo; deklarovaný test je neúspěšná zástupná implementace |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FAIL | BLOCKED | Čistou instalaci znemožnil nedostupný požadovaný artefakt zrcadla |
| `03-GettingStarted/samples/csharp/src` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/samples/java/calculator` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Reprodukované selhání protokolu stdout opraveno; regresní test aritmetiky a dělení nulou prošel |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 testy pytest a přímé kontroly/funkce protokolu PASS | PASS | Kontroly stdio kalkulačky prošly; nejde o obecnou certifikaci shody |
| `03-GettingStarted/samples/rust` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `03-GettingStarted/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | Reprodukované selhání protokolu stdout opraveno; regresní test aritmetiky a dělení nulou prošel |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `04-PracticalImplementation/samples/java/containerapp` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `04-PracticalImplementation/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `04-PracticalImplementation/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `05-AdvancedTopics` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `05-AdvancedTopics/mcp-oauth2-demo` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `05-AdvancedTopics/web-search-mcp` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `08-BestPractices/reliability-sidecars/python` | 6 případů unittest PASS | PASS | Bylo otestováno zdokumentované lokální cvičení spolehlivosti; integrace s hostovanou službou se netvrdí |
| `09-CaseStudy/docs-mcp/solution/python` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Kontrola stdio prošla; nejde o úplné ověření README/cloudu/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle PASS | BLOCKED | Kontroly sestavení/a instalace prošly; úplné pokrytí integrace/ukázky zůstává neúplné |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Zjišťování/mock počasí prošel; externí nástroje Git a VS Code nebyly záměrně spuštěny |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle PASS | BLOCKED | Kontroly sestavení/a instalace prošly; úplné pokrytí integrace/ukázky zůstává neúplné |
| `11-MCPServerHandsOnLabs/00-Introduction` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `11-MCPServerHandsOnLabs/01-Architecture` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `11-MCPServerHandsOnLabs/02-Security` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `11-MCPServerHandsOnLabs/03-Setup` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `11-MCPServerHandsOnLabs/04-Database` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Provozní prostředí UNVERIFIED; pouze statický inventář | BLOCKED | Požadované čisté nastavení pouze podle README, běhové prostředí,/volání nástrojů nebo integrace nebyly plně otestovány |
| `11-MCPServerHandsOnLabs/06-Tools` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |
| `11-MCPServerHandsOnLabs/08-Testing` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |
| `11-MCPServerHandsOnLabs/09-VS-Code` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |
| `11-MCPServerHandsOnLabs/10-Deployment` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |
| `11-MCPServerHandsOnLabs/11-Monitoring` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | BĚH NEOVĚŘEN; pouze statická inventarizace | BLOKOVÁNO | Požadované čisté nastavení pouze podle README, běhové/volání nástrojů ani integrace nebyly plně ověřeny |

<!-- /audit:sample-results -->

### Příkazy a pozorovaný výstup

| Kontrola | Příkazy | Pozorované důkazy |
|---|---|---|
| Kontroly projektů npm | V každém ze 17 projektů: `npm ci --ignore-scripts --no-audit --no-fund`, deklarované sestavení, deklarované testy, pokud jsou k dispozici | Prošlo 14 sad příkazů, 3 selhaly. Většina projektů nemá testy. Skripty životního cyklu byly záměrně zakázány, takže nejde o doslovné provedení všech postupů nastavení z README. |
| Regresní test kalkulačky | JavaScript `npm test`; TypeScript `npm test` sestavení a následné spuštění sdíleného testu | Obojí prošlo. Před opravou způsoboval úvodní text na stdout selhání parsování JSON. Ověřeny jsou všechny čtyři aritmetické nástroje i dělení nulou. |
| Autentizace TypeScriptu | `npm run build` a `npm test` | Sestavení a 12 testů prošly. Přihlášení přes externího poskytovatele autorizace nebylo ověřeno. |
| Kalkulačka v Pythonu | `python -m pytest -q`; stávající `test_calculator.py` | Dva testy pytest a přímé kontroly funkcí protokolu/prošly. |
| Pomocný proces pro spolehlivost | `python -m unittest discover` v jeho ukázkovém adresáři | Šest testů prošlo, včetně případů selhání/a restartu/a souběžnosti. |
| Kontrola protokolu Stdio | Lokální pro relaci `smoke-stdio.py` spouští každý server a odesílá JSON-RPC | 14 V POŘÁDKU, 1 BLOKOVÁNO. Byly ověřeny zjišťování nebo starší inicializace, opakovaný výpis nástrojů, prověřená bezpečná volání nástrojů a zpřístupněné prostředky/šablony a výzvy. Požadované moderní `resultType` a pole cache byla zkontrolována. |
| Syntaxe Pythonu | Analyzovat všechny sledované anglické soubory Pythonu pomocí `ast.parse` | Bylo analyzováno 39 souborů. To nepotvrzuje správnost za běhu. |
| Obnovení zámků laboratorních prostředí | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Oba finální kanonické zámky byly obnoveny; každý obsahuje 38 balíčků. Kontrolní testy používaly právě tato laboratorní prostředí. |

Pokročilé projekty TypeScript a MCP Apps my-app se sestaví, ale jejich deklarované
testovací skripty jsou nefunkční zástupné příkazy. Basic-host nemůže dokončit čistou
instalaci, protože nakonfigurované zrcadlo vrací 404 pro požadovaný artefakt.
Tato selhání nezamlčujte a neoznačujte ukázky za plně otestované.

V izolovaných nástrojích auditu byly použity Node 24.23.0 a Python 3.13.14. Hostitel
měl běhové prostředí .NET, ale ne SDK .NET, a neměl řetězec nástrojů/pro Java/Maven ani Rust Cargo.
Tato sestavení, testy, nativní skenery a kontroly živého protokolu jsou **NEOVĚŘENÉ**.
Na sdíleném počítači nebyly provedeny žádné globální změny běhových prostředí.

Kód závislý na cloudu, ukončení podpory modelů/dostupnost nasazení, Azure
konfigurace, živé toky poskytovatelů OAuth, izolace RLS databáze, interakce
ve VS Code a chování HTTP mimo testy autentizace zůstávají **NEOVĚŘENÉ**.
Nebyla poskytnuta žádná pověření. Nepředpokládejte, že aliasy nasazení jsou
kanonická ID modelů. Ne každý úryvek z README byl zkompilován nebo porovnán
s implementací a chybějící kontrolní testy nebyly doplněny ve všech laboratořích.

## Bezpečnostní zjištění

### Kontrola obsahu

Stávající [bezpečnostní příručka ke zdrojovému kódu](./02-Security/mcp-security-best-practices.md)
již pokrývá ověřování cílové skupiny tokenu, zákaz předávání dál, handle vázané na volajícího,
princip nejnižších oprávnění, hranice vstupů, změny definic nástrojů a souhlas s proxy.
Ukázka [autentizace](./02-Security/samples/cimd-dcr-auth/README.md) rozlišuje
ověřování na straně serveru prostředků od odpovědností/autorizačního serveru,
upřednostňuje CIMD, dokumentuje kontroly PKCE a SSRF a obsahuje ověřené testy JWT a
rozsahů. Tato zjištění nepředstavují úplnou kontrolu všech bezpečnostních ukázek.

<!-- audit:security-coverage -->

| Téma | Posouzení | Soubor/důkazy s čísly řádků |
|---|---|---|
| OAuth 2.1 / PKCE | Je součástí nastavení autentizace; živý tok poskytovatele NEOVĚŘEN | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata chráněných prostředků a indikátory prostředků | Jsou uvedeny v pokynech k autentizaci; interoperabilita mezi poskytovateli NEOVĚŘENA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Ověřování cílové skupiny / zákaz předávání dál | Je přítomno; testy JWT/a rozsahů v ukázce autentizace prošly | `02-Security/mcp-security-best-practices.md:42` |
| Ověřování vydavatele RFC 9207 | Opravena podmínka pro chybějícího vydavatele; tok klienta v prohlížeči NEOVĚŘEN | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD upřednostňováno / DCR zastaralé | Je přítomno; klasifikace mechanismu otestována | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Zmatený zástupce | Je přítomen; úplná implementace proxy NEOVĚŘENA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentováno jako odpovědnost autorizačního serveru; rozsah implementace NEOVĚŘEN | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Únos relace a handle | Pro handle je ochrana přítomna; všechny zachované starší relace NEOVĚŘENY | `02-Security/mcp-security-best-practices.md:56` |
| Vkládání instrukcí do promptu, otrávení a rug pull útoky | Hranice/jsou přítomny kontroly změn metadat; účinnost NEOVĚŘENA | `02-Security/mcp-security-best-practices.md:76` |
| Nejmenší potřebná oprávnění a ověřování vstupů | Jsou přítomny; nedokládá to, že je vynucují všechny vložené ukázky | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / opětovné navázání DNS | NEOVĚŘENO ve všech ukázkách HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Zacházení s tajnými údaji a tokeny/záznamy PII | Částečné pokrytí skenerem; historie a všechny cesty zápisu do logů NEOVĚŘENY | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID a RLS databáze | Byly zkontrolovány vybrané části textu; izolace tenantů a živý tok identity NEOVĚŘENY | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Opravený výukový text vysvětluje podmíněné odmítnutí při chybějícím`iss` vydavateli,
stav MRTR chráněný integritou a autorizaci při každé operaci s handle.
Databáze, pokročilé OAuth, Entra ID a další rozsáhlé vložené ukázky
stále vyžadují kontrolu za běhu a sémantickou kontrolu řádek po řádku. Netvrdíme, že
veškerá autorizace, shell, SQL, cesty k souborům, Origin, zaznamenávání tokenů nebo nakládání s PII
jsou bezpečné.

### Rozsah kontroly kódu

Pomocný nástroj pro bezpečnostní kontrolu dostupný v tomto prostředí přijímal pouze změněné
soubory a odmítl kontrolu základního stavu, když byl počáteční diff prázdný. Proto
jeho odpověď pro prázdný diff **není** posouzením zranitelností v základním stavu.
Není zde tvrzeno žádné nezávisle potvrzené nové zranitelné místo ve zdrojovém kódu základního stavu.

| # | Závažnost | Soubor | Řádky | Zranitelnost | Jistota |
|---|----------|------|-------|---------------|------------|

Prázdná tabulka zaznamenává **neúplnou kontrolu základního stavu,**, nikoli nulové riziko repozitáře.
Známá upozornění na závislosti jsou úplně vyjmenována v neveřejném registru upozornění.
Potenciálně citlivá zjištění ve zdrojovém kódu se musí hlásit přes MSRC, nikoli ve veřejných issue.

### Skener závislostí a tajných údajů

| Skener | Výsledek | Omezení pokrytí |
|---|---|---|
| `npm audit --package-lock-only --json` | Byl proveden pokus pro všech 17 manifestů npm; většinou jej zablokovala odpověď HTTP 429 konfigurované auditní služby | Pozdější úspěšný audit projektu autentizace stále uvádí nevyřešené známé upozornění. Přímý přístup k registru selhal kvůli TLS. Selhání neznamená nulový počet zranitelností; pokrytí nových upozornění zůstává neověřené. |
| `pip-audit` | Žádné známé zranitelnosti u všech pěti souborů manifestů Pythonu/jejichž cílové verze pro řešení závislostí byly zkontrolovány | Prostředí kalkulačky, pokročilé požadavky, požadavky omezené případové studie a obě přesně zmrazená laboratorní prostředí. Zastaralý pip nástroje byl aktualizován v izolovaném prostředí a znovu auditován. Jde o nová řešení závislostí nebo kontroly přesných prostředí, jak je uvedeno, nikoli o sken všech historických zámků. |
| Nativní sken NuGet | **NEOVĚŘENO** | `dotnet list package --vulnerable --include-transitive` vyžaduje chybějící SDK. |
| OWASP dependency-check | **NEOVĚŘENO** | Nástroje Java/a Maven nejsou k dispozici. |
| `cargo audit` | **NEOVĚŘENO** | Nástroje Rust/pro Cargo nejsou k dispozici. Čtyři upozornění Rust jsou nadále zdokumentována. |
| `govulncheck` | Nevztahuje se | Nebyly zjištěny žádné manifesty Go. |
| Gitleaks 8.30.1 | Tři redigované kandidáty v pracovním stromu | Interní prověření určilo jeden shellový zástupný příkaz, který neobsahuje tajný údaj, a dva expirované JWT z dokumentace. Platnost podpisu a to, zda jsou tyto tokeny nyní přijímány, zůstávají neověřené; žádný z nich není potvrzen jako aktivní přihlašovací údaj. Vygenerované překlady, závislosti a sestavení byly vyloučeny. Historie Git nebyla skenována. |

Doplňkovými dokončenými skeny nebylo zjištěno žádné nové potvrzené upozornění na aplikaci nad rámec aktivního registru
známých upozornění. Neúplnost nativních skenů znamená, že nejde o
důkaz, že GitHub našel všechny problémy. Pokud je kandidát skutečným přihlašovacím údajem, považujte
jej za kompromitovaný: vlastník jej musí okamžitě změnit a rozhodnout o přepsání
historie. Nekopírujte hodnoty tokenů do issue, PR ani této zprávy.

### Bezpečnostní nastavení repozitáře

Nastavení byla pouze zkontrolována; žádná nebyla změněna.

| Nastavení | Pozorování | Doporučený postup |
|---|---|---|
| Upozornění Dependabot | Fungující přístup pro čtení k 185 aktivním upozorněním; koncový bod nastavení HTTP 404 | Správce by měl potvrdit nastavení a po sloučení umožnit přepočítání. |
| Bezpečnostní aktualizace | **NEOVĚŘENO: HTTP 404** | Vyžaduje ověření správcem; skutečnost, že nejsou otevřené žádné PR Dependabot, nedokazuje, že jsou aktualizace zakázány. |
| Aktualizace verzí | Nebyly nalezeny žádné sledované `.github/dependabot.yml` ani `.yaml` nalezené | Po kontrole správcem doplňte pokrytí pro každý adresář manifestů a ekosystém. |
| Výchozí nastavení CodeQL/jazyky | **NEOVĚŘENO: HTTP 403**, je vyžadováno oprávnění správce; nebyl nalezen žádný sledovaný pracovní postup CodeQL | Potvrďte skutečnou konfiguraci a pokrytí přítomných jazyků. |
| Skenování tajných údajů/ochrana při odesílání | **NEOVĚŘENO**: koncový bod upozornění vrací 404, bezpečnostní nastavení repozitáře v odpovědi chybí | Správce musí rozlišit zakázané funkce od nedostatečných přístupových oprávnění. |
| Soukromé hlášení zranitelností | API výslovně vrátilo `enabled: false` | Potvrďte zásady se správci; zdokumentovanou cestou pro hlášení je MSRC. Bez schválení nepovolujte konkurenční způsob hlášení. |

## Problémy s dokumentací

Kontrola odkazů analyzovala **158 anglických souborů Markdown**, a našla **599 místních
výskytů odkazů** a **601 jedinečných externích cílů** před novou zprávou.
Našla 583 existujících místních cest a 16 výskytů chybějících cest. U externích odkazů
bylo 530 dosažitelných, 34 kandidátů s HTTP 404/nebo 410 potvrzených požadavkem GET,
27 neověřených odpovědí HTTP, 9 síťových selhání a 1 vynechaný příklad/místní URL.
Chyba 404 vyžadující ověření nebo závislá na kontextu nemusí znamenat, že byl zdroj odstraněn.

<!-- audit:links -->

| Zdroj | Cíl | Zjištění |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Chybějící cesta (4 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Chybějící cesta (2 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Chybějící cesta (2 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Chybějící cesta (4 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Chybějící cesta (2 výskyty) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Chybějící cesta (2 výskyty) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; náhrada NEOVĚŘENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; náhrada NEOVĚŘENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; náhrada NEOVĚŘENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; náhrada NEOVĚŘENA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; náhrada NEOVĚŘENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; náhrada NEOVĚŘENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; náhrada NEOVĚŘENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; náhrada NEOVĚŘENA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; náhrada NEOVĚŘENA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; náhrada NEOVĚŘENA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; náhrada NEOVĚŘENA |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; náhrada NEOVĚŘENA |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; náhrada NEOVĚŘENA |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; náhrada NEOVĚŘENA |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; náhrada NEOVĚŘENA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; náhrada NEOVĚŘENA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; náhrada NEOVĚŘENA |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; náhrada NEOVĚŘENA |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; náhrada NEOVĚŘENA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; náhrada NEOVĚŘENA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; náhrada NEOVĚŘENA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; náhrada NEOVĚŘENA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; náhrada NEOVĚŘENA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; náhrada NEOVĚŘENA |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; náhrada NEOVĚŘENA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; náhrada NEOVĚŘENA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; náhrada NEOVĚŘENA |

<!-- /audit:links -->

Odkazy v surovém HTML, kotvy nadpisů, dynamicky generované URL a URL uvnitř
příkladů v blocích kódu nebyly zkontrolovány vyčerpávajícím způsobem. Omezené důkazy zachovávají
všechna mapování/zdrojových URL. Žádná náhradní URL nebyla odhadnuta jen proto, aby se umlčela
kontrola.

Kořenový soubor README a studijní příručka nyní odkazují na tento audit a rozlišují starší
ukázky od dostupnosti současných SDK. Protokol změn zaznamenává tyto opravy.
Soubory README obou kalkulaček popisují jejich skutečný starší protokol, testování a požadavky na
stderr. Ostatní úryvky a úplná tabulka učebních materiálů nebyly
vyčerpávajícím způsobem porovnány se všemi změněnými závislostmi.

PR #1279 zvyšuje minimální požadavky na Node.js uvedené v souborech README projektů first-server, client a LLM-client pro TypeScript
na Node.js 20, což odpovídá uzamčenému adaptéru Hono, místo aby se slibovala
kompatibilita s Node.js 18. Všechny uzamčené rozsahy verzí Node v těchto projektech
přijímají 20.0.0; jde o kontrolu metadat, nikoli o spuštění na Node.js 20.

## Nápravná opatření podle priority

| Priorita | Opatření | Odpovědný modul/role | Úsilí |
|---|---|---|---|
| Kritická | Zkontrolovat a sloučit tři konkrétně vymezené PR a poté znovu ověřit upozornění; nepředpokládat jejich automatické uzavření | Správci modulů 02, 03, 10 | M |
| Kritická | Vyřešit zbývající skupiny bezpečnostních upozornění a ověřit všechny dotčené cesty; překážky jsou uvedeny v neveřejném registru | Správci modulů 03, 04, 10 a ukázky v Rustu | L |
| Vysoká | Soukromě prověřit možné úniky tajných údajů a nepřístupná upozornění ze skenování tajných údajů; údaje obměnit pouze tehdy, když se potvrdí skutečné přihlašovací údaje | Vlastník zabezpečení repozitáře, vlastníci přihlašovacích údajů | M |
| Vysoká | Dokončit základní kontrolu zabezpečení zdrojového kódu, nativní skenování ekosystémů, kontroly HTTP, cloudové/a databázové kontroly a čisté instalace vycházející pouze ze souborů README | Všichni vlastníci ukázek | L |
| Vysoká | Migrovat ukázky využívající starší SDK a doplnit regresní testy na úrovni protokolu; ponechat výslovné označení jako starší, dokud nebude migrace ověřena | Moduly 03, 04, 09, 10 | L |
| Střední | Nahradit nefunkční testy se zástupnými hodnotami a doplnit chybějící smoke testy; shromáždit důkazy o spuštění pro každý vzorek | Modul 03 a zbývající praktická cvičení | L |
| Střední | Porovnat tři zastaralá upozornění se závislostními grafy výchozí větve, než se případně rozhodne o jejich zrušení | Správce zabezpečení repozitáře | S |
| Střední | Potvrdit nastavení zabezpečení a po kontrole správci doplnit pokrytí aktualizací verzí | Správci repozitáře | M |
| Nízká | Opravit potvrzené místní odkazy a ověřit náhrady za externí odkazy vracející chybu 404 | Moduly 02 až 12 a kořenová navigace | M |
| Nízká | Po sloučení schválených změn anglického zdrojového textu znovu vygenerovat překlady | Správci automatizace překladů | S |

## Rozhodnutí vyžadující lidský zásah

- Určit odpovědné vlastníky nevyřešených skupin upozornění a nedokončeného spuštění
  ukázek; role vlastníků uvedené v této zprávě nepřiřazují odpovědnost konkrétním jmenovaným osobám.
- Rozhodnout, zda zachovat starší lekce, nebo financovat plně ověřené migrace SDK.
- Znovu získat přístup k nedostupným opraveným artefaktům, nebo po kontrole kompatibility zvolit
  podporované náhrady. Neobcházet kontroly certifikátů.
- O zrušení upozornění rozhodnout až po prozkoumání neveřejných důkazů o jejich použitelnosti;
  zde k žádnému takovému zrušení nedošlo.
- Pokud se potvrdí, že některý z možných tajných údajů je skutečný, obměnit jej a rozhodnout, zda je třeba
  přepsat historii. Nebyla provedena obměna přihlašovacích údajů ani destruktivní operace s historií.
- Požádat správce, aby ověřil nepřístupná nastavení skenerů a rozhodl, zda je
  vypnuté soukromé nahlašování záměrné v souladu se zásadami MSRC.
- Zajistit schválená testovací prostředí pro cloudové/a databázové služby a přihlašovací údaje prostřednictvím
  zabezpečených kanálů pro zbývající živá ověření.

## Důkazy a závěr

Záznam auditu uchovává exporty upozornění před změnami a po nich s časovými razítky,/chyby API,
oficiální metadata vydání, inventář a JSON se zafixovanými verzemi, protokoly příkazů npm,
`pip-audit` výstupy, přesné výsledky kontrol požadavků a odpovědí stdio, výsledky kontroly odkazů a
redigovanou zprávu Gitleaks. Doprovodný neveřejný dokument odkazuje na tyto artefakty
aniž by do repozitáře ukládal přihlašovací údaje nebo nezpracované autentizované bezpečnostní záznamy.

**Aktuální podle nejnovější specifikace MCP: částečně. Fungují všechny ukázky:
nebylo prokázáno. Zabezpečené: nebylo prokázáno.** Základní stav je aktuální a
konkrétní nedostatky ve výukových materiálech a kalkulačkách byly opraveny, ale osm zjištěných
serverů stále používá starší protokol a rozsáhlé pokrytí testy spuštění a/zabezpečení
není ověřeno. Při posledním živém dotazu stále zůstává **185 otevřených upozornění Dependabot:
21 kritických, 45 závažných, 97 středně závažných a 22 nízko závažných**. Tři PR nově přesouvají 149 původních
instancí upozornění mimo jejich nahlášené rozsahy; tři další živá upozornění již byla v auditovaném main vyřešena a 33 zůstává lokálně
dotčených nebo nevyřešených
Počty upozornění ze skenování tajných údajů nejsou známy; nejsou nulové.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->