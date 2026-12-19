<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Zpráva o nápravě kurikula MCP

## Závěr a rozsah

**Stav aktualizován 3. prosince 2026 podle `main` ve větvi
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Níže popsané migrační PR
(#1277 až #1302) a PR pro cestu začátečníka (#1318 až #1332) jsou
sloučena do `main`; při kontrole tohoto stavu nebyla otevřená žádná další PR. Příklady první strany cílí na MCP
; v rozsazích níže jsou doloženy nativní offline běhy. `2026-07-28`s nativním offline během
Toto **není bezpečnostní prověrka ani certifikace každého
SDK, nasazení, externí integrace či ukázky dokumentace**.

Původní audit začínal na revizi `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Kombinovaná revize ověření zdrojů je
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Níže uvedené důkazy pro jednotlivé moduly byly
zaznamenány vůči těmto revizím před sloučením a jsou **historické**; ; aktuální
hostované důkazy jsou v [CI, pokrytí aktualizací a
reprodukci](#ci-update-coverage-and-reproduction). Tato zpráva nahrazuje
tvrzení o stavu migrace v datovaném [historickém auditu](AUDIT_REPORT.md);
nepřepisuje původní výsledky tohoto auditu.

Moduly **00 až 12** jsou pokryty. Generované `translations/` a
`translated_images/` nebyly upraveny ani započítány jako programy první strany.
Nezpracované ověřené exporty bezpečnostních údajů, úplný registr upozornění, důkazy o bezpečnosti zdrojového kódu
a podrobné protokoly příkazů zůstávají v omezeně přístupných artefaktech relace, nikoli v
tomto veřejném repozitáři.

## Oficiální výchozí stav

Oficiální vydání/Zdroje specifikace byly ověřeny 2.–3. prosince 2026. V
úplné historii vydání specifikace nebyla nalezena novější stabilní revize ani
novější RC. Starší `2026-07-28-RC` není konečnou revizí.

| Komponenta                            | Zjištěný cíl                                          | Oficiální důkazy                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, finální                                      | [Specifikace][spec], [vydání][spec-release], [protokol změn][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Vydání][python-release]                                                                  |
| TypeScript SDK                       | Modulární klient/server/jádro `2.4.0`; adaptér Node `2.1.2` | [Vydání][typescript-release]                                                              |
| Starší monolitický balíček TypeScript | `@modelcontextprotocol/sdk` vydání `1.32.2`             | [Vydání][legacy-typescript-release]; nejde o monolitické SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Vydání][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Vydání][rust-release]                                                                    |
| Go                                   | Nevztahuje se                                           | Žádný sledovaný zdrojový kód Go ani `go.mod` v rozsahu                                                  |
| MCP Inspector                        | Oficiální zdrojové vydání `2.17.0`                         | [Vydání][inspector-release]; spuštění ze zdrojového kódu, nikoli úspěšná instalace artefaktu npm |
| Bezpečnost / autorizace             | Revize `2026-07-28`                                    | [Bezpečnostní pokyny][security-spec], [autorizace][authorization-spec]                    |

Testované nástrojové řetězce: Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`a Rust `1.100.1`.
Jde o **testované verze**, , nikoli o důkaz, že funguje každá deklarovaná minimální verze runtime.
Nástroje a prostředí byly izolované; nebyly změněny globální runtime, přihlašovací údaje,
bezpečnostní nastavení ani ověřování certifikátů.

## Historický snímek bezpečnostních upozornění a místní použitelnost

> **Historický snímek, nikoli aktuální stav upozornění.** Vše v této části
> bylo shromážděno 3. prosince 2026 přibližně od 02:00 do 02:32 UTC, před
> sloučením migračních PR. Aktuální stav upozornění nebyl pro tuto
> zprávu znovu ověřen a zde se o něm nic netvrdí. Sloučené změny nedokládají, že by některé
> upozornění GitHubu bylo uzavřeno. Oprávněný správce by měl zkontrolovat kartu Security
> a znovu spustit stránkované dotazy (viz [zbývající úkoly
> provozovatele](#documentation-and-remaining-operator-work)).

Konečný stránkovaný sběr přes API z **3. prosince 2026, přibližně v 02:00
UTC**, zpočátku vrátil stejných **185 ID záznamů** jako původní
sběr. Byly načteny všechny stránky. Důležité je, že endpoint dotazovaný s parametrem
`state=open` zahrnoval **jeden záznam, který už byl 23. října označen jako opravený**. .
Nezávislý opakovaný dotaz tento nesoulad potvrdil. Počty podle skutečných stavů záznamů
činily **184 otevřených upozornění**, , nikoli 185. Historický export je zachován
bez tichého odstranění opraveného záznamu. Konečný dotaz v **02:32 UTC**
vrátil **182 otevřených záznamů a jeden již opravený záznam**. Přímá jednotlivá
čtení přes API potvrdila, že další dva kritické záznamy, jejichž stav byl zastaralý již ve výchozím stavu, byly opraveny
v 02:28 UTC. Žádné uzavření se nepřipisuje migračním PR, která v té době ještě nebyla
sloučena.

| Závažnost  | Dříve otevřené | Nakonec otevřené | Nově mimo původní rozsah lokálně | Ve výchozím stavu již opravené během auditu | Stále v původním rozsahu lokálně |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritické  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Vysoké      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Střední    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Nízké       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Celkem** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Jde o **počty instancí upozornění**, , nikoli jedinečných bezpečnostních doporučení nebo prokázaných cest zneužití
Srovnání ověřilo rozsah uvedený u každého bezpečnostního doporučení vůči původním
a odevzdaným integračním souborům zámků:

- **75** instance mají zachované balíčky mimo původní rozsah.
- **98** instance mají balíčky, které v regenerovaných stromech závislostí chybí.
- **9** instancí se týká odstraněných zastaralých manifestů přibalených závislostí.
- **2 záznamy, původně otevřené,** byly již ve výchozím stavu vyřešené a GitHub je během snímání
  označil jako opravené.
- **1 další opravený záznam** byl rovněž již ve výchozím stavu vyřešený.

Nepřítomnost není výsledkem testu: důkazy o náhradních programech jsou zaznamenány
samostatně. Místní porovnání rozsahů není nové prověření všech bezpečnostních doporučení, uzavření upozornění
ani uzavření na GitHubu. Počty na banneru push odpovídaly příslušným
skutečným otevřeným stavům, nikoli nefiltrovanému počtu vrácených řádků.

| Zdroj nebo nastavení                  | Zjištěný výsledek ((snímek))                   | Zbývající akce                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Otevřená upozornění Dependabot / zamítnutá        | `182` / `0`; vrácen byl jeden další opravený záznam | Po sloučení PR znovu spusťte stránkovaný dotaz a zkontrolujte aktuální stavy                  |
| Otevřená upozornění skenování kódu          | `0`                                          | Z prázdného seznamu nelze vyvozovat úplnou konfiguraci skeneru                            |
| Doporučení v repozitáři              | `0`                                          | Nejde o důkaz, že nejsou žádné nezveřejněné vady                                               |
| Upozornění skenování tajných údajů             | **NEOVĚŘENO**, HTTP `404`                   | Správce musí rozlišit nedostupný přístup od vypnutého skenování                  |
| Otevřená PR vytvořená Dependabotem       | `0`                                          | Nápravné PR byla připravena ručně, nikoli robotem                                   |
| Konfigurace výchozího nastavení CodeQL | **NEOVĚŘENO**, HTTP `403`                   | Správce musí zkontrolovat účinná nastavení                                             |
| Bezpečnostní aktualizace / nastavení upozornění | **NEOVĚŘENO**, HTTP `404`                   | Žádná nastavení nebyla změněna                                                                  |
| Soukromé hlášení                  | API vrátilo `enabled: false`                | Postupujte podle [SECURITY.md](SECURITY.md) a MSRC; bez schválení nepovolujte alternativní možnost |

Soukromý **registr 185 upozornění** zachovává všech 182 záznamů otevřených v době
snímku a tři záznamy, které již byly ve výchozím stavu opravené. Obsahuje zdrojové/ID,
GHSA/CVE, CVSS, balíček/ekosystém, manifest a řádky výchozího stavu, ukázku, dotčený
rozsah, první opravenou verzi, vztah závislosti, stav PR robota, stáří v UTC,
verze ve/výchozím a aktuálním stavu, stav GitHubu, skupinu oprav a vyřízení. Chybějící údaje API
jsou výslovně označeny jako **NEOVĚŘENO**. Tyto tři záznamy, které již byly ve výchozím stavu opravené, se
změnám nepřipisují a nebyly zamítnuty. Tato práce nezapočítává žádné aktuální uzavření.
Tato práce nezapočítává žádné aktuální uzavření.

### Skupiny nápravy závislostí

Všech osm níže uvedených PR bylo sloučeno do `main` 3. prosince 2026.

| Rozsah                     | Nově řešené instance z původního rozsahu | Bezpečnostní PR     | Aktuální migrace |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03 včetně Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Úplná migrace modulu 04 (#1301) nahrazuje minimální aktualizaci starší závislosti
závislosti (#1282); obě PR byla sloučena. Počty instancí odpovídají porovnání s původním rozsahem
zaznamenanému ve výše uvedeném snímku, nikoli aktuálnímu počtu upozornění.

## Sledování migrace a nativního spouštění

Všechna PR v této tabulce byla sloučena do `main` (3. prosince 2026). Místní
důkazy byly zaznamenány pro zdrojový kód každé PR před sloučením, nikoli pro `main`; pozdější
hostované spuštění dne `main` je popsáno v části [CI, pokrytí aktualizací a
reprodukce](#ci-update-coverage-and-reproduction). **ÚSPĚCH** znamená, že uvedená
místní kontrola prošla na zaznamenaném zdrojovém kódu. Mocky poskytovatelů ověřují integraci SDK,
nikoli však přístup k živému poskytovateli. Sdílené sady a překrývající se
nativní/kontroly Inspectoru se nesmějí sčítat jako nezávislé počty aplikací
.

| Modul | Akce a důkazy                                                                                                                                                                                                                   | Sloučené PR       | Výslovné omezení                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Opravený hostitel/klient/role modelů, zjišťování, MRTR, federace a tvrzení o správě dat; čtyři místní reference a kontrola rozsahu Markdown lint prošly                                                                                           | [#1293][pr1293] | Tři diagramy byly zkontrolovány podle zdroje, nikoli vykresleny                                                                                  |
| 01     | Nahrazeny smyšlené/zastaralé API pro čtyři jazyky; kompilace C#/Java, načtení Python/a kontrola syntaxe JS prošly; 36 omezených výměn přes skutečné připojení; závěrečné kontroly schématu JSON/prošly                                                                                | [#1302][pr1302] | Vložené příklady testovány samostatně; úplná shoda s upstreamem není certifikována                                                    |
| 02     | Aktuální bezpečnostní poznatky OAuth/a zabezpečený vzorek oficiálního SDK; čistá instalace npm/sestavení, 21 testů, samostatný chráněný seznam Inspectoru/dvě volání                                                                                      | [#1284][pr1284] | Prohlížeč/poskytovatel/CIMD/cloudová integrace a závěrečná aktualizace bezpečnostních doporučení zůstávají neověřeny                                          |
| 03     | Všech 14 kořenových balíčků npm bylo obnoveno; 13 sestavení a kontrola syntaxe JS, šest cílených sad a 14 centrálních kontrol protokolu; sedm sestavení .NET/sdílený smoke test; šest kořenových projektů Java/19 testů; šest nativních skupin Rust; 46 kontrol Python                              | [#1289][pr1289] | U jednoho spuštění podprocesu Python došlo k vypršení časového limitu; opakované spuštění celého testu beze změn prošlo; živé modely/identita/editor/nasazení neověřeno |
| 04     | JS/TS: čtyři skutečné testy protokolu; Python/stránkování: pět testů a oba zdokumentovaní klienti; samostatný HTTP smoke test .NET a smoke test pod správou Aspire; tři testy Java a čisté ověření; osm operací Inspectoru                                | [#1301][pr1301] | Údaje o dokončení jsou výslovně simulované; cloudové nasazení a závěrečná aktualizace npm-audit nejsou ověřeny                              |
| 05     | Starší postranní kanály nahrazeny výslovnými aktuálními toky, voláními spravovanými poskytovatelem a spustitelnými příklady; 31 kontrol Python, čtyři testy Java, offline kontroly notebooků a pět operací Inspectoru                                      | [#1285][pr1285] | Azure Live/Foundry/Search/zprostředkovatelé/kvalita a sken NVD nejsou ověřeny                                                             |
| 06     | Vymyšlená API standardní knihovny pro/příspěvky nahrazena omezeným skutečným serverem CSV; šest testů, zdokumentovaný klient a výpis Inspectoru/a volání filtru prošly                                                                                   | [#1296][pr1296] | Bez přístupu k URL/ani k souborům; publikování a další platformy nejsou ověřeny                                                                 |
| 07     | Nahrazeny nepodporované API/statistiky/tvrzení o souladu třemi syntetickými scénáři opřenými o zdrojový kód; devět testů, seznam klienta a Inspector/průchod voláním bez ztráty desetinných míst                                                                  | [#1298][pr1298] | Žádná klinická validita ani živý EHR/financí/tvrzení poskytovatele; podpora revizí externího serveru nebyla ověřena                          |
| 08     | Nahrazen neúplný pseudokód aktuálním vyhledáváním dokumentů a pracovním postupem klienta; sedm nových testů, šest zachovaných testů postranní databáze SQLite a seznam Inspector/průchod vyhledávacím voláním                                                               | [#1297][pr1297] | Postranní databáze je běžný pomocný skript v Pythonu, nikoli koncový bod MCP                                                                     |
| 09     | Odstraněn Chainlit/Semantic Kernel `mcp<2` překážka; aktuální výchozí nastavení stdio/HTTP a omezené CLI pro studijní plány; 11 kontrol unittest, kompilace a zdokumentované příkazy procházejí                                                           | [#1286][pr1286] | Veřejný koncový bod Learn odmítl moderní zjišťování; volitelná explicitní interoperabilita se staršími verzemi je samostatná                        |
| 10     | Sjednoceny aktuální laboratorní úlohy SDK a odstraněny zastaralé přibalené stromy Inspector; 17 testů v prostředích pip s uzamčenými hashi a zmrazených prostředích uv; skutečné naslouchající procesy, Chromium, dočasný Git a zachycené spuštění editoru; úspěšný důkaz pro CLI i skutečné grafické rozhraní Inspector | [#1290][pr1290] | Živé odvozování, ověřený Toolkit/Rozhraní Copilot, externí klonování a skutečné grafické rozhraní editoru nebyly ověřeny                             |
| 11     | Přidána jedna kanonická databázová/aplikace RAG pro 13 lekcí; 39 testů prochází, jeden test živé databáze přeskočen; regresní test skutečného zjišťování a kontroly nástrojů Inspector                                                                                 | [#1283][pr1283] | Živý PostgreSQL/RLS, identita, vektory embeddingů, nasazení a zátěž nebyly ověřeny                                                     |
| 12     | Opravena konfigurace nástrojů a kompatibilita/bezpečnostní hranice; místní i externí cíle procházejí; stávající kontroly kalkulačky a surové moderní kontroly procházejí                                                                                   | [#1288][pr1288] | Aktuální uživatelské rozhraní aplikace/OAuth/cloudové kroky nebyly provedeny                                                                                 |

Omezený aktuální inventář doplňuje původních 77 kandidátních kořenových adres
nově zavedenými sdílenými sadami a náhradními příklady. Eviduje
deklarované závislosti odděleně od testovaných běhových prostředí a pozorovaného chování
protokolu. Dokumentační lekce, souhrnné kořeny, notebooky, pomocné skripty, klienti a
odstraněné balíčky pro spouštění nejsou uváděny jako samostatně běžící servery.
Aktuální deklarace SDK a soubory zámků jsou zachovány pro reprodukovatelnost ve vztahu k
zaznamenaným nativním důkazům, nikoli jako trvalé záruky kompatibility. Omezení
starého výchozího nastavení modulu 09 `mcp<2` bylo odstraněno. Žádná zachovaná deklarace
nebrání opravě původních rozsahů upozornění; tento závěr nenahrazuje
zablokované nové skenování upozornění. Soukromý inventář rozhodnutí o připnutí
rozlišuje skutečné deklarace SDK od výsledků širokého vyhledávání názvů projektů či
vlastností.

## Změny protokolu a bezpečnostních pokynů

| Požadavek             | Implementováno nebo ověřeno                                                                                                             | Omezení                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Bezstavové jádro          | Skutečné zjišťování; požadavek `_meta`, identita serveru, úplné výsledky; bez staršího navázání spojení/hlavička relace v testovaných moderních cestách        | Nejde o vyčerpávající sadu testů shody s upstream SDK                                                            |
| Přenos               | Nativní klienti stdio a Streamable HTTP/servery; moderní směrování HTTP/kontroly výsledků                                                  | Produkční proxy, prohlížeč, nasazení a zásady původu vyžadují ověření specifické pro dané prostředí              |
| MRTR                    | Skutečné rozlišení vstupů řízené klientem/integrace poskytovatele, typované odpovědi a chráněný stav v příslušných ukázkách                 | Integrita neznamená jednorázové použití ani idempotenci účinků; přesné autorizované opakování může účinek zopakovat |
| Důkazy o zjišťování      | Klienti Python explicitně odesílají požadavek na zjištění, ověřují `DiscoverResult`, a poté jej přijmou                                                   | Pouze vynucený režim `discover()` může vracet syntetická data z mezipaměti a není důkazem komunikace po síti                       |
| Chování/mezipaměti výsledků   | Surové kontroly zahrnují `resultType`, pole mezipaměti, identitu serveru, deterministické výpisy a neplatné/chybějící vstupy v pojmenovaných sadách       | Normalizace v Inspectoru není důkazem pro každé surové pole                                                 |
| Stránkování              | Neměnný katalog 12 prostředků, stránky po čtyřech položkách, ověření kurzoru, čitelné záznamy a neplatné či zastaralé/chyby neplatného kurzoru                  | Bez tvrzení o produkční sémantice snímků při zápisu více uživateli                                                      |
| Zastaralé funkce     | Vzorkování/Kořeny/Rozlišení protokolování, aktuální náhrady, odběry se souhlasem uživatele/označení průběhu a rozšíření Tasks                | Bez tvrzení, že bylo nasazeno nebo ověřeno každé volitelné rozšíření                                            |
| OAuth a autorizace | Odpovědnosti poskytovatele prostředku versus klienta/poskytovatele, publikum/vydavatel/kontroly rozsahu oprávnění, žádné předávání tokenu, CIMD/PKCE/pokyny SSRF | Interaktivní integrace vydavatele a produkční řízení více tenantů nebyly ověřeny                              |
| Důvěra a vedlejší účinky  | Autorizace vázaná na volajícího, omezené vstupy, nejnižší oprávnění, nedůvěryhodný obsah nástrojů a pokyny k nápravě                      | Bez obecného tvrzení, že identifikátory, anotace nebo filtry obsahu vynucují autorizaci                         |

Vyhledávání zastaralých vzorů ve sledovaném zdrojovém kódu přineslo **19** výsledků, které byly klasifikovány, nikoli bezhlavě odstraněny: čtyři platná volání C
stdio-builder, šest tvrzení, že# hlavičky relace chybějí, jedno tvrzení o metodě vzorkování MRTR vložené přímo v kódu, inicializace generátoru klíčů RSA
a sedm použití
testů třídy SDK/SDK. Tyto výsledky nedokládají chování staršího protokolu. Historická srovnání, `ClientSession`
explicitní režimy externí kompatibility, aliasy CLI a vysvětlení zastaralých funkcí
zůstávají záměrně takto označeny.
Zůstávají tak záměrně označeny.

Cílená nezávislá statická kontrola změněných produkčních hranic důvěry
oznámila **žádné nové zdrojové zranitelnosti s vysokou mírou jistoty v rámci posuzovaného
rozsahu**. Nešlo o celkový audit základního stavu, běhového prostředí, závislostí, nasazení ani formální bezpečnostní audit. Omezené důkazy zachovávají omezení okrajových případů SDK; žádné
citlivé zjištění nebylo zveřejněno jako veřejné bezpečnostní upozornění.
Nebyla zveřejněna žádná citlivá zjištění.

## Důkazy skenerů a mezery

| Kontrola                           | Aktuální důkazy                                                                                                              | Upřesnění                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Původní rozsahy upozornění GitHub    | Všech 185 původních ID bylo sladěno ke snímku z 3. prosince: 182 otevřených a tři již opravená upozornění zastaralá vůči výchozímu stavu; 182 nově lokálně vyřešeno       | Historický, nikoli aktuální stav upozornění; nejde o pokrytí novými upozorněními ani o uzavření započítané této práci         |
| Audity npm                      | Několik auditů s omezeným rozsahem prošlo; několik závěrečných obnovení skončilo chybou HTTP `429`; selhání TLS přímého koncového bodu byla zachována            | **NEOVĚŘENO** tam, kde selhaly; dřívější grafy zaměřené pouze na zabezpečení nejsou výsledky auditů moderní migrace             |
| NuGet                           | Dvanáct skenů projektů nehlásilo známé zranitelnosti v kontrolách zkompilovaných vlastníků                                           | Není důkazem úplné bezpečnosti aplikace                                                                        |
| Cargo                           | Šest nativních auditů prošlo po nápravě; informativní upozornění na údržbu zůstala zachována                                       | Shody s upozorněními a počty instancí upozornění GitHub jsou různé metriky                                     |
| Java dependency-check           | Databáze NVD/Přístup k API nebyl úplný                                                                                            | **NEOVĚŘENO**, nejde o čistý sken                                                                             |
| Python                          | Zachovány dřívější důkazy nativního auditu; nová připnutá prostředí se obnoví a projdou `pip check`                                  | Konzistence závislostí není skenování zranitelností; dřívější výsledky nepotvrzují každé konečné prostředí |
| Volitelné sestavení zdrojového kódu Inspector | Explicitní přepsání v modulu 10: audity rootu, webu a launcheru vykázaly nulu; obnovení samostatného dílčího projektu CLI selhalo `429`/TLS | Vydání zdrojového kódu, publikace npm, CLI, grafické rozhraní a audit celého stromu jsou samostatná tvrzení                           |
| CodeQL                          | Kontroly PR v modulu 03 úspěšně prošly analýzami pěti jazyků; [`main` běh na `5fea3b7`][main-codeql] úspěšně prošel všemi šesti (přidává Actions)   | Pozorované běhy nejsou důkazem konfigurace celého repozitáře; nastavení výchozího režimu zůstává **NEOVĚŘENO**       |
| Tajemství                         | Závěrečný sken pracovního stromu s redakcí našel jeden nezměněný, prošlý laboratorní JWT; žádné potvrzené platné přihlašovací údaje; API nedostupné         | Nejde o ověření platnosti živých přihlašovacích údajů ani o úplný sken historie; nebyla provedena rotace ani přepsání historie                      |

Kontroly CLI Inspector použily oficiální revizi zdrojového kódu
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Spuštění verze `2.17.0` bylo
potvrzeno na základě tohoto zdrojového kódu. Shoda s publikací npm zůstala nedostupná.
Modul 10 dokumentuje úzká a reprodukovatelná přepsání volitelných nástrojů a samostatný
důkaz pro grafické rozhraní; tyto výsledky nepotvrzují původní strom CLI použitý jinde.

## CI, pokrytí aktualizací a reprodukce

[PR #1281][pr1281] přidal nativní ověřování filtrované podle cest, zjišťování manifestů,
závislostní vazby sdílených sad a pokrytí Dependabotem. Sloučen je do
`main`.

### Aktuální důkazy z hostované služby k `main`

Při `main` revizi `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, která zahrnuje všechny
PR migrace a začátečnické cesty:

- Běh [ověřování ukázky][main-ci] (při události push; [definice
  pracovního postupu](.github/workflows/samples-ci.yml)) **uspěla: 29 z 29 úloh
  prošlo**. Jde o úlohu výběru a **28 nativních jednotek spuštění**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet a 9 pip). Žádná nebyla přeskočena.
- Běh [CodeQL][main-codeql] úspěšně prošel všemi **šesti** úlohami analýzy: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin a C#. GitHub uvedl
  událost jako `dynamic`; účinná konfigurace výchozího režimu zůstává
  **NEOVĚŘENO** (viz [tabulka nastavení](#historical-security-alert-snapshot-and-local-applicability)).
- Místní opakované spuštění ve stejné revizi prošlo **50** regrese infrastruktury
  (dřívější snímek níže zaznamenal 49). Úplná zpráva o výběru znovu
  zjistila **71** položek adresářů ekosystémů/zahrnujících **99** sledované
  soubory manifestů a zámků, **28** spustitelné jednotky a **43** členy pokryté sdílenou sadou.
  Členové pokrytí sdílenou sadou.

Pozdější PR začátečnické cesty se týkají převážně dokumentace, ale čtyři z nich
(#1323, #1325, #1329 a #1332) také změnily notebooky, kód nebo testy a
PR #1332 změnil registr ukázek. Tyto změny následovaly po důkazech sledování modulů před sloučením; úspěšný hostovaný běh na
pokrývá je. `main` Tento běh nedokládá živý přístup k poskytovatelům, chování grafických nástrojů ani
asistenčních technologií, soukromí souborů tokenů ve Windows ani všechny vložené
příklady dokumentace.
Moduly 00, 01 a 12 nemají hostovanou jednotku spuštění; jejich důkazy tvoří
dřívější místní a vložené kontroly zaznamenané výše, nikoli hostovaná matice.
Dřívější místní a vložené kontroly zaznamenané výše, nikoli hostovaná matice.

### Historické důkazy před sloučením

Na dřívějším integrovaném snímku zdrojového kódu (`a76d99d1…`):

- **77** si původní kandidáti auditu zachovávají výslovné klasifikace.
- **71** zjištěných položek adresářů ekosystémů/pokrývá **99** sledované manifesty
  a soubory zámků.
- **28** nativních jednotek spuštění pokrývá samy sebe a **43** členy
  sdílené sady; žádná z těchto 71 položek nebyla potichu vynechána.
- **49** regrese infrastruktury prošly, včetně skutečného pokrytí YAML Dependabota
  samostatného klienta/stránkování/směrování pomocného skriptu a sledovaných cest
  řešení.
- Znovu vytvořený statický inventář nalezl **72** deklarace závislostí a
  analyzované **96** soubory Python. Syntaktická analýza není spuštění programu.

Počty používají různé, výslovně uvedené jmenovatele. Sdílená sada se neopakuje
pro každý produkční projekt. Vložené příklady Markdownu se v pracovním postupu nespouštějí všechny; samostatné důkazy ze čtyř jazyků v modulu 01 se nesmějí
prezentovat jako pokrytí hostovanou maticí.
Jako pokrytí hostovanou maticí.

Přesná pole argumentů pro instalaci/sestavení/a testování každé jednotky jsou udržována v
[registru ukázek](../../.github/samples.json) a vysvětlena v
[dokumentaci spouštěče](.github/scripts/README.md). Chybějící příkazy, nenulové
návratové kódy a prázdné zjištění testů způsobí selhání, nikoli přeskočení.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Výše uvedený příkaz vytvoří místní zprávu o výběru; negenerované protokoly
ani ověřené exporty neukládejte do repozitáře. Kompilace syntaxe Pythonu není sestavením balíčku
a úspěšný výběr neznamená úspěšnou matici aplikací.

První [integrační běh][initial-ci] selhal kvůli nesprávné cestě k řešení modulu 04
a chybějícím manifestům modulů 08/10. Ty byly dodány jejich migracemi. Druhý běh potvrdil chybu v cestě k řešení. Byla
opravena v
PR #1281, s regresním testem, který před opravou selhává. Druhý
běh prošel zbývajícími 28 úlohami, včetně náhrad za modul 08/10.
Opravený [běh kombinovaného zdrojového kódu][final-ci] ověřil revizi před sloučením
`a76d99d1…`: **ÚSPĚCH, 29 z 29 úloh prošlo**. Tvořily je úloha zjišťování
a infrastruktury spolu se všemi **28 nativními jednotkami spuštění**. Žádná úloha nebyla
čekající, zrušená, neúspěšná ani přeskočená v době zjištění konečného výsledku. Zdokumentovaná
přeskočení testovacích případů, například testu živé databáze, stále platí; úspěšné úlohy
nedokládají živé integrační pokrytí ani všechny vložené příklady dokumentace.

### Historie integrace

PR modulů byly připraveny jako nativní sady a nezávislé PR a poté sloučeny
do `main` 3. prosince 2026. Původní pořadí kontroly je zachováno pro
referenci:

- Nativní sada **1287**: [#1278][pr1278] poté [#1284][pr1284].
- Nativní sada **1299**: [#1279][pr1279], [#1289][pr1289], poté [#1301][pr1301];
  Sada .NET v modulu 04 používá pomocný skript z modulu 03.
- Nativní sada **1300**: [#1277][pr1277] poté [#1290][pr1290].
- Zbývající PR modulů byla nezávislá. Aktualizace historické dokumentace v kořeni
  jsou v [#1280][pr1280]; tato zpráva a infrastruktura CI jsou v
  [#1281][pr1281].

Základ sady/pořadí/hlava/před registrací byly zkontrolovány ochrany fronty a poté ověřeny přesné
následné podmínky. Registrace sady **sama o sobě** nesloučila
PR, nepovolila automatické sloučení, nezavřela upozornění, nepřebasovala větve jiných vlastníků ani nezměnila
nastavení. Následná sloučení jsou zaznamenána v historii PR.

## Dokumentace a zbývající práce provozovatelů

Původně potvrzené chybějící místní odkazy a zastaralé cíle byly
opraveny nebo odstraněny prostřednictvím PR příslušných modulů. Náhradní odkazy byly
ověřeny, nikoli odhadnuty. Cíle s omezeným přístupem/a podmíněné cíle zůstávají
výslovně neověřené. Výsledky lintování v omezeném rozsahu nejsou tvrzením, že je čistý celý repozitář:
zjištěné problémy s formátováním, zejména dlouhé řádky v modulech 01/02/04 a
některých pokročilých materiálech, jsou uvedeny v jednotlivých PR. Před sloučením úplná kontrola
odkazů v Markdownu vyřešila **818 místních odkazů** v **174
dokumentech**. Z **449 externích cílů**, **441** bylo úspěšně dosaženo; osm zůstává
neověřených kvůli zamítnutým/podmíněným odpovědím, vypršení časového limitu sítě nebo dvěma
stránkám sociální navigace GitHubu, které anonymním požadavkům vracejí HTTP 404. Kotvy, nezpracované HTML,
běhové adresy URL a chování přihlášeného uživatelského rozhraní nebyly ověřeny. Samostatná kontrola pouze místních odkazů
v anglických dokumentech při této aktualizaci (mimo `translations/` a
`translated_images/`) našla **1 520 místních odkazů na soubory** v **175 dokumentech**
a žádný skutečně chybějící cíl; jediná označená položka je falešně pozitivní nález týkající se bloku kódu
v `03-GettingStarted/10-advanced/README.md`. Použila jiný
způsob počítání než historické údaje výše, takže tyto dvě sady nejsou
srovnatelné, a externí odkazy znovu nekontrolovala; ty zůstávají **NEOVĚŘENÉ**
pro sloučený stav.

Každý změněný anglický zdrojový soubor Markdown je po kontrole nutné znovu přeložit. V každém
PR modulu a úvodní cesty pro začátečníky jsou uvedeny přesné cesty ke zdrojovým souborům; omezený
závěrečný `retranslation-paths.json` obsahuje sjednocený seznam pro PR migrace. Tato
aktualizace mění také `README.md`, `changelog.md` a `REMEDIATION_REPORT.md`.
Neupravujte ručně automaticky generované překlady. K datu `main` commitu `5fea3b7`, žádný commit
se nedotkl `translations/` od 2. prosince 2026, takže přeložené kopie zaostávají za
sloučenými anglickými změnami. Sleduje se pouze `samples-ci.yml` v rámci
`.github/workflows/`; pracovní postup překladu, který `AGENTS.md` na něj odkazuje,
v této pokladně chybí. Správci musí ověřit používaný
proces Co-op Translator, nikoli předpokládat, že proběhlo opětovné generování.

Zbývající kroky vyžadují oprávněného správce nebo schválené prostředí:

1. Nyní, když jsou PR sloučeny, znovu spusťte exporty všech stránkovaných upozornění a nové
   nativní kontroly bezpečnostních doporučení a porovnejte je s výše uvedeným historickým snímkem.
   Nepovažujte sloučené opravy za uzavřená upozornění. Před jakýmkoli zamítnutím vyřešte
   tři záznamy označené jako zastaralé vůči výchozímu stavu.
2. Ověřte skenování tajných údajů, ochranu při pushování, nastavení bezpečnostních aktualizací a
   skutečné pokrytí CodeQL. V případě citlivých oznámení postupujte podle MSRC.
3. Dokončete živé kontroly vydavatele/PKCE/CIMD, databázového/RLS, modelu, cloudového/proxy, uživatelského rozhraní a
   nasazení za použití schválených prostředků a přihlašovacích údajů. Nepovažujte simulace
   ani testovací prostředí se zpětnou smyčkou za tyto integrace.
4. Prověřte omezení nadřazených sad SDK a blokované důkazy ze skenerů a ověřte
   úplnou sadu testů shody, než budete tvrdit, že je dosaženo plné shody.
5. Znovu vygenerujte překlady zavedeným procesem a ověřte, že se skutečně
   spustil, protože sloučené anglické změny se v překladech dosud neprojevily.

**Shrnutí:** změny migrace a úvodní cesty pro začátečníky jsou sloučeny do
`main`. K datu `5fea3b7`, proběhlo ověřování hostovaného Sample: (29 z 29 úloh) a CodeQL
(šest ze šesti analýz) skončilo úspěšně, výukové příklady první strany mají aktuální
funkční náhrady pro offline použití a zbývající mezery jsou zaznamenány. Aktuální
stav karty Security nebyl pro tuto zprávu znovu ověřen: 182 otevřených upozornění
v historickém snímku předchází sloučením a nejde o aktuální počet.
Úplné ověření nasazení, skenerů a protokolů **není potvrzeno**.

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
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->