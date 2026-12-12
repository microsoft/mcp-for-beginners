# Komunita a príspevky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 20–40 minút, bez času na nastavenie.
Voliteľné [praktické cvičenie s CSV](samples/python/README.md) trvá odhadovaných
45–90 minút, bez času na nastavenie.

**Pred začatím:** Dokončite [pokročilé témy modulu 05](../05-AdvancedTopics/README.md),
alebo si podľa potreby zopakujte jeho lekcie. Mali by ste vedieť, ako klient MCP volá nástroj
servera a mali by ste sa cítiť pohodlne pri čítaní funkcií Pythonu a JSON-u. Na
voliteľné cvičenie budete potrebovať aj terminál a Python; vzorový súbor README
obsahuje pokyny na nastavenie.

[![Ako prispieť k MCP: nástroje, dokumentácia, kód a ďalšie](../../../translated_images/sk/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Vyberte obrázok na sledovanie lekcie. Použite nižšie uvedený verzovaný zdroj, keď
video zobrazuje staršiu syntax SDK alebo postupy prispievania.

## Prehľad

Prispievajte k Model Context Protocol (MCP) prostredníctvom dokumentácie, hlásení o
problémoch, opráv súpravy na vývoj softvéru (SDK) a nezávisle udržiavaných
serverov. Táto lekcia spája odporúčania pre komunitu so spustiteľným nástrojom na
hodnoty oddelené čiarkami (CSV), textový formát pre tabuľkové údaje.

SDK je knižnica, ktorá vám pomáha implementovať protokol. Ukážka používa
SDK pre Python `mcp==2.3.0` a CPython `3.13.17`. Verzia jeho balíka a
revízia protokolu sú odlišné identifikátory.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Nájdite vhodnú komunitu MCP a kanál na prispievanie.
- Rozlišujte zmeny špecifikácie od príspevkov do SDK a serverov.
- Spustite a preskúmajte vlastný nástroj MCP.
- Pripravte cielený príspevok s reprodukovateľnými dôkazmi.
- Vysvetlite, ako zdieľať server bez vymýšľania API balíka na úrovni protokolu.

## Ekosystém komunity MCP

Správcovia protokolu, správcovia SDK, autori serverov, poskytovatelia integrácií,
a používatelia prispievajú v rôznych repozitároch. Začnite podľa sprievodcu projektu
pre prispievanie namiesto predpokladu, že všade platí rovnaký postup.
Jedno **hlásenie** opisuje problém alebo návrh; jedna **požiadavka na zlúčenie (PR)** navrhuje
konkrétnu zmenu, ktorú môžu ostatní skontrolovať. Server sprístupňuje operácie nazývané
**nástroje**, a klient požaduje tieto operácie v mene svojho hostiteľa.

### Oficiálne kanály a zdroje

- [Organizácia MCP na GitHube](https://github.com/modelcontextprotocol)
- [Dokumentácia MCP](https://modelcontextprotocol.io/)
- [Špecifikácia MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Komunikačné kanály MCP](https://modelcontextprotocol.io/community/communication)
- [Pracovné a záujmové skupiny](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referenčné servery](https://github.com/modelcontextprotocol/servers)
- [Prehľad oficiálnych SDK](https://modelcontextprotocol.io/docs/sdk)
- [Register MCP](https://modelcontextprotocol.io/registry/about)

### Zdroje komunity

Komunitou udržiavané adresáre, ako napríklad
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) a
[PulseMCP](https://www.pulsemcp.com/) vám pomáhajú objavovať projekty. Nie sú
dôkazom, že server je bezpečný, udržiavaný alebo kompatibilný s vaším hostiteľom.
Preskúmajte jeho zdrojový kód, históriu vydaní, požadované povolenia a dôkazy o testovaní.
Na nájdenie aktuálnych diskusných kanálov použite oficiálnu stránku komunikácie
namiesto spoliehania sa na neoverenú pozvánku alebo označenie.

## Prispievanie do MCP

### Vyberte správny príspevok

Jedna **schéma** opisuje štruktúru údajov. Jeden **regresný test** zachytí
predtým pozorovaný problém, ak sa znovu objaví.

| Príspevok | Podklady, ktoré treba zahrnúť |
| --- | --- |
| Špecifikácia alebo schéma | Problém, revízia, diskusia skupiny, prototyp |
| Oprava chyby v SDK | Presné vydanie, postup reprodukcie, neúspešný regresný test |
| Dokumentácia | Oprava podložená zdrojmi, odkazy, spustiteľné príklady |
| Nový nástroj alebo server | Verzie, schémy, limity, testy, inštalácia |
| Podpora komunity | Podrobnosti o reprodukcii bez súkromných údajov |

Pri zmenách protokolu použite sprievodcu prispievaním k špecifikácii, pri chybách SDK použite sledovač problémov dotknutého
SDK a sprievodcu v repozitári dokumentácie
na opravy dokumentácie. Nové servery môžu byť umiestnené vo vlastných repozitároch.

Dokumentácia, triedenie hlásení problémov, testovanie, mentoring a zlepšovanie prístupnosti
sú tiež hodnotnými príspevkami. Dodržiavajte kódex správania každého repozitára,
licenciu, požiadavky na prispievanie a pravidlá zverejňovania použitia pomoci AI.

### Proces prispievania k špecifikácii

Táto [oficiálna príručka pre prispievanie](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
vyžaduje konkrétne dôkazy o implementácii a návrhy smeruje cez špecifikačno-vylepšovací
[návrh na zlepšenie špecifikácie (SEP) proces](https://modelcontextprotocol.io/community/sep-guidelines).
Pred vypracovaním návrhu ho prediskutujte s príslušnou pracovnou skupinou a
pred označením požiadavky na zlúčenie SEP ako pripravenej na kontrolu si zaistite podporu sponzora.

K dátumu kontroly môžu iba členovia z `modelcontextprotocol` GitHub
organizácie otvárať pull requesty do repozitára špecifikácie.
Nečlenovia by mali použiť jej šablóny hlásení problémov alebo pracovné skupiny, aby bola zmena
posúdená. Toto obmedzenie sa všeobecne nevzťahuje na SDK ani nezávislé
serverové repozitáre; prečítajte si ich vlastné príručky.

### Nastavte cieľový repozitár

Pri práci na špecifikácii postupujte podľa aktuálnych
[pokynov na nastavenie](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Použite ich `.nvmrc` (verziu Node.js) a súbor lockfile (verzie závislostí), nie
požiadavky na behové prostredie nesúvisiaceho SDK. Názvy skriptov nižšie boli overené voči
[`package.json` pri `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Úloha | Skript upstream |
| --- | --- |
| Overiť zdroj schémy TypeScriptu | `npm run check:schema:ts` |
| Znovu vygenerovať artefakty schémy | `npm run generate:schema` |
| Skontrolovať dokumentáciu | `npm run check:docs` |
| Formátovať zdrojový kód a dokumentáciu | `npm run format` |
| Zobraziť ukážku dokumentácie | `npm run serve:docs` |

Lokálne cvičenie s CSV nespúšťa tieto príkazy z upstreamu. Niektoré vyžadujú
shell kompatibilný s POSIX, napríklad Bash; informácie o vašom prostredí nájdete v
príručke upstreamu. Neupravujte ručne vygenerované artefakty schémy.

## Cvičenie na prispievanie: lokálny CSV server

Nástroj MCP je operácia sprístupnená serverom, nie trieda odvodená od
„štandardnej knižnice“ definovanej protokolom. Táto ukážka vytvorená v rámci učebných osnov používa
oficiálneho Python SDK `MCPServer` a `@mcp.tool()` API.

Otvorte [spustiteľnú ukážku a pokyny na nastavenie](samples/python/README.md).
Cvičenie je nepovinné: môžete si prečítať pokyny pre prispievateľov a pokračovať
do modulu 07 bez toho, aby ste čokoľvek inštalovali. Komunikuje cez štandardný
vstup a výstup (stdio), lokálny kanál na komunikáciu medzi procesmi.
Kompletné zdrojové kódy sú:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): sumarizovať CSV, filtrovať riadky podľa
  doslovného podreťazca alebo konvertovať riadky na záznamy kompatibilné s JSON.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): spustiť server cez stdio, odoslať
  požiadavku na zisťovanie, vypísať jeho nástroj a otestovať každú operáciu.
- [Testy](../../../06-CommunityContributions/samples/python/test_csv_server.py): overiť správanie CSV, obmedzené
  vstupy, viditeľné zlyhania a skutočné požiadavky protokolu.

Cvičenie prijíma iba text CSV. Nenačítava URL adresy, nečíta lokálne súbory,
nenačítava modely ani nevyžaduje pandas. Vstup je obmedzený na 16 384 bajtov UTF-8
(kódovanie znakov), 100 riadkov údajov a 32 stĺpcov. Odmieta
duplicitné alebo prázdne hlavičky a nekonzistentné počty polí v riadkoch. Hodnoty CSV zostávajú
reťazcami: konverzia automaticky neurčuje
číselné typy, nevykonáva vzorce ani neupravuje súbory.

### Prispejte opravou chyby

Predstavme si, že filter CSV nesprávne považuje hľadanú hodnotu používateľa za regulárny
výraz. Doslovný znak `.` by potom zodpovedal takmer každému riadku namiesto
bodky. Ukážka
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) zachytáva zamýšľané
správanie pomocou skutočného volania nástroja. Ide o cvičenie v rámci učebného plánu, nie o tvrdenie
že oficiálne SDK obsahuje túto chybu.

Pri prispievaní do existujúceho projektu:

1. Reprodukujte nahlásené správanie v konkrétnom vydaní.
2. Pridajte cielený regresný test, ktorý pred opravou zlyhá.
3. Vykonajte čo najmenšiu opravu a spustite kontroly predpísané projektom.
4. Opíšte príčinu, očakávané správanie a pozorované výsledky vo svojom PR.

### Rozšíriť nástroj

Vyberte jedno vylepšenie, napríklad výber podmnožiny stĺpcov. Definujte
vstupný/výstupný kontrakt, zachovajte existujúce limity, odmietajte neznáme stĺpce,
a pred zmenou implementácie pridajte skutočný test klienta. Nevracajte
správu o úspechu pri operácii, ktorá nebola implementovaná.

Server už implementuje sumarizáciu, filtrovanie a konverziu. Transformačná
operácia sa zámerne neponúka; jej pridanie je úlohou rozšírenia,
nie nedokončenou implementáciou skrytou za úspešnou odpoveďou.

### Porozumieť aktuálnemu správaniu protokolu

MCP `2026-07-28` prenáša pri každej požiadavke verziu, identitu a možnosti;
nepoužíva inicializačné nadviazanie spojenia ani ID relácie MCP. Pozrite si
[verzovanie a kompatibilita](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Ukážkový klient požaduje `server/discover` na zistenie, ktoré verzie protokolu
a ktoré možnosti server podporuje. Overí odpoveď a vyberie
cieľovú revíziu. Klient Python s pripnutou verziou môže inak použiť lokálne vytvorený
výsledok zisťovania, takže explicitná požiadavka overí skutočný server. Potom
vypíše nástroj a vykonáva skutočné volania cez stdio.

Súprava SDK generuje a overuje vstupnú schému nástroja (opis
akceptovaných argumentov) na základe jeho funkčnej signatúry s anotáciami. Aplikačné
overovanie naďalej vynucuje limity veľkosti v bajtoch UTF-8 a počtu riadkov.
Neplatný súbor CSV vracia chybový výsledok nástroja, nie vymyslené údaje ani úspešnú
prázdnu odpoveď. Testy tiež overujú odmietnutie nepodporovanej revízie protokolu.

## Tvorba a zdieľanie serverov MCP

### Použite oficiálnu súpravu SDK

V [prehľade SDK](https://modelcontextprotocol.io/docs/sdk) nájdete odkazy na jazykové
implementácie a ich úrovne podpory. V prípade iného jazyka začnite
jeho aktuálnymi príkladmi a manifestmi balíkov namiesto prekladania názvov tried Pythonu
na vymyslené API.

Spustiteľný príklad tohto modulu je v jazyku Python. Pre iný jazyk postupujte podľa jeho
príručky pre prispievanie do SDK a pred zverejnením overte vybrané vydanie.

### Zdieľajte kód a pokyny na inštaláciu

Zdieľajte úložisko servera s licenciou, pripnutými závislosťami a spustiteľným
zdrojovým kódom, testami a súborom README. Zdokumentujte jeho transport, podporované revízie protokolu, vstupné
revízie, vstupné/výstupné schémy, prípady chýb, oprávnenia a limity zdrojov.
Rozlišujte lokálny proces stdio od vzdialenej služby.

Ak distribuujete balík Pythonu, riaďte sa
[Príručkou používateľa na balenie Pythonu](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Použite jeho aktuálny `pyproject.toml` postup a otestujte inštaláciu zostaveného
artefaktu v čistom prostredí. Nepredpokladajte, že importovanie fiktívneho
`mcp_tools` alebo `mcp_server` balík implementuje MCP SDK. Oficiálnou závislosťou SDK
použitou tu je `mcp`.

Toto cvičenie nezverejňuje balík, neodosiela záznam do registra ani nenasadzuje
vzdialenú službu. Zverejnenie si vyžaduje vlastnú identitu balíka, prihlasovacie údaje,
a kontrolu vydania. Nikdy nevkladajte prihlasovacie údaje do zdrojového kódu ani protokolov.

### Použite existujúci register MCP

Oficiálny [register MCP](https://modelcontextprotocol.io/registry/about)
už poskytuje vyhľadávanie metadát serverov. Odkazuje na balíky alebo vzdialené
servery; nie je hostiteľom balíkov ani registrom jednotlivých volaní nástrojov.
V súčasnosti je zdokumentovaný ako ukážková verzia, preto si overte aktuálnu schému a
[príručku na publikovanie](https://modelcontextprotocol.io/registry/quickstart)
pred odoslaním metadát.

V rámci komunitného projektu zvážte zlepšenie dokumentácie alebo vytvorenie
adresára iba na čítanie podľa jeho zdokumentovaného API. Nepovažujte ukážku CRUD bežiacu v pamäti
za produkčný register. Zverejňovanie a mazanie vyžadujú overenie identity
autorizáciu, trvalé úložisko, ochranu pred zneužitím a
osobu zodpovednú za prevádzku. Záznam v registri nenahrádza kontrolu servera.

### Laboratórium: objaviť neznamená dôverovať

[Objavenie nie je to isté ako dôvera](discover-vs-trust/README.md) (45 – 60 min,
plus voliteľný 15-minútový doplnkový modul) porovnáva záznam v registri, serverovú
kartu, `server/discover`, a `tools/list`. Overíte miestnu `server.json`
voči pripnutej schéme a jej metadátam balíka, pripnete definície nástrojov tak, aby
zmenený opis vyžadoval nové schválenie a objavovanie ste oddelili od
Porovnanie [rozšírení](discover-vs-trust/extensions-comparison.md)
označuje položky Skills, Server Cards a Events podľa ich zverejneného štádia životného cyklu.
Nič sa nezverejňuje v skutočnom registri.

## Osvedčené postupy pri spolupráci a zdieľaní

Udržujte pull requesty zamerané a na pripomienky pri kontrole reagujte konštruktívne. Užitočná
kontrola kódu preveruje:

- **Zrozumiteľnosť:** dokáže si iný prispievateľ ukážku nainštalovať a pochopiť?
- **Správnosť:** pokrývajú testy skutočné správanie protokolu a chybové scenáre?
- **Kompatibilita:** sú SDK, runtime a revízia protokolu uvedené jednoznačne?
- **Oprávnenia:** sú prístup k údajom, externé volania a vedľajšie účinky jasné?
- **Úplnosť:** sú zdokumentované závislosti, obmedzenia a príkazy?

Oznámte bezpečnostné problémy súkromne prostredníctvom bezpečnostnej
politiky cieľového projektu. Nezverejňujte nezverejnené podrobnosti, tokeny, súkromné údaje CSV ani citlivé
záznamy potrebné na reprodukciu vo verejnom issue alebo PR.

## Kľúčové poznatky

- Vyberte správny repozitár a dodržiavajte jeho aktuálny postup prispievania.
- Používajte oficiálne API SDK a poctivo označujte príklady z kurikula.
- Testujte úspešné operácie aj zlyhania cez skutočný prenos.
- Zdieľajte reprodukovateľné dôkazy, nie tvrdenia, že nespustené príklady fungujú.
- Oddeľte distribúciu balíka, zisťovanie servera a vyvolanie nástroja.

## Overte si, čo ste pochopili

1. Server vráti nesprávne riadky pri doslovnom filtri. Kam by ste nahlásili
   problém a aké dôkazy by pomohli správcovi reprodukovať ho?
2. Prečo samotný záznam v registri nedokazuje, že je bezpečné server spustiť?
3. Prečo ukážka výslovne požaduje `server/discover`?

<details>
<summary>Navrhované odpovede</summary>

1. Použite systém na sledovanie problémov daného servera a uveďte jeho verziu, malý necitlivý
   vstup, očakávaný výsledok, skutočný výsledok a kroky na zopakovanie.
2. Záznam opisuje server; nezávisle neoveruje jeho kód,
   oprávnenia, údržbu ani kompatibilitu.
3. Požiadavka kontroluje verzie a možnosti, ktoré skutočný server deklaruje,
   namiesto toho, aby sa spoliehala na výsledok zisťovania vytvorený lokálne klientom.

</details>

Na precvičenie spustite [voliteľné cvičenie s CSV](samples/python/README.md), potom
vyskúšajte vylepšenie v časti [Rozšírenie nástroja](#extend-the-tool). Ak zdieľate
zmenu, riaďte sa pravidlami prispievania cieľového projektu.

## Ďalšie zdroje

- [Python SDK `v2.3.0` zdrojový kód](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Príručka pre prispievanie do Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Komunitné projekty MCP](https://github.com/topics/model-context-protocol)

## Čo ďalej

Predchádzajúce: [Pokročilé témy](../05-AdvancedTopics/README.md) |
Voliteľné cvičenie: [Lokálny príklad CSV](samples/python/README.md) |
Ďalej: [Poučenia z počiatočného zavádzania](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->