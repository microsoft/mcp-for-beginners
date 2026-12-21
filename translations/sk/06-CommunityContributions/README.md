# Komunita a príspevky

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 20–40 minút, bez času na nastavenie.
Voliteľné [praktické cvičenie s CSV](samples/python/README.md) trvá odhadovaných
45–90 minút, bez času na nastavenie.

**Pred začiatkom:** Dokončite [Pokročilé témy modulu 05](../05-AdvancedTopics/README.md),
alebo si podľa potreby zopakujte jeho lekcie. Mali by ste vedieť, ako klient MCP volá
nástroj servera, a mali by ste sa vedieť orientovať vo funkciách Pythonu a v JSON. Na
nepovinné cvičenie potrebujete aj terminál a Python; ukážkový súbor README
obsahuje pokyny na nastavenie.

[![Ako prispieť k MCP: nástroje, dokumentácia, kód a ďalšie](../../../translated_images/sk/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Vyberte obrázok, ak si chcete pozrieť lekciu. Nižšie uvedený zdroj s uvedenou verziou použite, keď
video zobrazuje staršiu syntax SDK alebo postupy prispievania.

## Prehľad

Prispejte k protokolu Model Context Protocol (MCP) prostredníctvom dokumentácie, hlásení o
problémoch, opráv pre súpravu na vývoj softvéru (SDK) a nezávisle udržiavaných
serverov. Táto lekcia spája odporúčania komunity so spustiteľným nástrojom na
hodnoty oddelené čiarkami (CSV), textový formát pre tabuľkové údaje.

SDK je knižnica, ktorá vám pomáha implementovať protokol. Ukážka používa
Python SDK `mcp==2.3.0` a CPython `3.13.17`. Jeho verzia balíka a
revízia protokolu sú odlišné identifikátory.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Nájdite vhodnú komunitu MCP a kanál na prispievanie.
- Rozlišujte medzi zmenami špecifikácie a príspevkami do SDK a serverov.
- Spustite a preskúmajte vlastný nástroj MCP.
- Pripravte cielený príspevok s reprodukovateľnými dôkazmi.
- Vysvetlite, ako zdieľať server bez vymýšľania API balíka na úrovni protokolu.

## Ekosystém komunity MCP

Správcovia protokolu, správcovia SDK, autori serverov, poskytovatelia integrácií,
a používatelia prispievajú v rôznych repozitároch. Začnite podľa príručky
na prispievanie daného projektu namiesto predpokladu, že všade platí rovnaký postup.
Jedno **hlásenie** opisuje problém alebo návrh; **žiadosť o začlenenie (PR)** navrhuje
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

Komunitou udržiavané katalógy, ako napríklad
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) a
[PulseMCP](https://www.pulsemcp.com/) vám pomôžu objavovať projekty. Nie sú
dôkazom, že server je bezpečný, udržiavaný alebo kompatibilný s vaším hostiteľským prostredím.
Skontrolujte jeho zdrojový kód, históriu vydaní, požadované oprávnenia a dôkazy z testovania.
Na vyhľadanie aktuálnych diskusných kanálov použite oficiálnu komunikačnú stránku
namiesto spoliehania sa na neoverenú pozvánku alebo označenie.

## Prispievanie do MCP

### Vyberte si správny príspevok

Táto **schéma** opisuje štruktúru údajov. Regresný **test** zachytí
predtým zaznamenaný problém, ak sa znovu objaví.

| Príspevok | Dôkazy, ktoré treba priložiť |
| --- | --- |
| Špecifikácia alebo schéma | Problém, revízia, skupinová diskusia, prototyp |
| Oprava chyby v SDK | Presné vydanie, reprodukcia, zlyhávajúci regresný test |
| Dokumentácia | Oprava podložená zdrojmi, odkazy, spustiteľné príklady |
| Nový nástroj alebo server | Verzie, schémy, limity, testy, inštalácia |
| Podpora komunity | Podrobnosti reprodukcie bez súkromných údajov |

Pri zmenách protokolu použite príručku pre prispievanie, príslušný
sledovač problémov SDK pri chybách v SDK a príručku v repozitári dokumentácie
pre opravy dokumentácie. Nové servery môžu byť vo vlastných repozitároch.

Aj dokumentácia, triedenie hlásení o problémoch, testovanie, mentoring a zlepšovanie prístupnosti
sú tiež hodnotnými príspevkami. Dodržiavajte kódex správania každého repozitára,
licenciu, požiadavky na prispievanie a pravidlá zverejňovania využitia AI.

### Proces prispievania k špecifikácii

Oficiálna [príručka pre prispievanie](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
vyžaduje konkrétne dôkazy o implementácii a usmerňuje návrhy prostredníctvom
[návrhu na vylepšenie špecifikácie (SEP) ako procesu](https://modelcontextprotocol.io/community/sep-guidelines).
Pred vypracovaním návrhu ho prediskutujte s príslušnou pracovnou skupinou a
pred označením SEP pull requestu ako pripraveného na kontrolu získajte podporu sponzora.

K dátumu kontroly môžu iba členovia z `modelcontextprotocol` GitHub
organizácie otvárať pull requesty do repozitára špecifikácie.
Nečlenovia by mali použiť jej šablóny na nahlasovanie problémov alebo pracovné skupiny, aby sa zmena
zvážila. Toto obmedzenie nie je všeobecným pravidlom pre SDK ani nezávislé
serverové repozitáre; riaďte sa ich vlastnými pokynmi.

### Nastavte cieľový repozitár

Pri práci na špecifikácii postupujte podľa aktuálnych
[pokynov na nastavenie](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Použite jeho `.nvmrc` (verziu Node) a uzamykací súbor (verzie závislostí), nie
požiadavky na behové prostredie nesúvisiacej súpravy SDK. Nižšie uvedené názvy skriptov boli overené voči
[`package.json` v `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Úloha | Zdrojový skript z upstreamu |
| --- | --- |
| Overiť zdrojový kód schémy TypeScript | `npm run check:schema:ts` |
| Znova vygenerovať artefakty schémy | `npm run generate:schema` |
| Skontrolovať dokumentáciu | `npm run check:docs` |
| Formátovať zdrojový kód a dokumentáciu | `npm run format` |
| Zobraziť ukážku dokumentácie | `npm run serve:docs` |

Lokálne cvičenie s CSV nespúšťa tieto upstream príkazy. Niektoré vyžadujú
shell kompatibilný s POSIX, napríklad Bash; príručku upstream projektu si pozrite pre svoje
prostredie. Manuálne neupravujte vygenerované artefakty schémy.

## Cvičenie na prispievanie: lokálny server CSV

Nástroj MCP je operácia sprístupnená serverom, nie podtrieda z
protokolom definovanej „štandardnej knižnice“. Táto vzorka vytvorená pre učebné osnovy používa
oficiálneho Python SDK `MCPServer` a `@mcp.tool()` rozhrania.

Otvorte [spustiteľnú ukážku a pokyny na nastavenie](samples/python/README.md).
Cvičenie je nepovinné: môžete si prečítať pokyny na prispievanie a pokračovať
do modulu 07 bez toho, aby ste čokoľvek inštalovali. Komunikuje cez štandardný
vstup a výstup (stdio), lokálny kanál medzi procesmi.
Úplné zdrojové kódy sú:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): sumarizovať CSV, filtrovať riadky podľa doslovného
  podreťazca alebo konvertovať riadky na záznamy kompatibilné s JSON.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): spustiť server cez stdio, odoslať
  požiadavku na zisťovanie, vypísať jeho nástroj a otestovať každú operáciu.
- [Testy](../../../06-CommunityContributions/samples/python/test_csv_server.py): overiť správanie CSV, obmedzené
  vstupy, viditeľné zlyhania a skutočné požiadavky protokolu.

Cvičenie prijíma iba text CSV. Nenačítava URL, nečíta lokálne súbory,
nenačítava modely ani nevyžaduje pandas. Vstup je obmedzený na 16 384 bajtov UTF-8
(kódovanie znakov), 100 dátových riadkov a 32 stĺpcov. Odmieta
duplicitné alebo prázdne hlavičky a nekonzistentnú šírku riadkov. Hodnoty CSV zostávajú
reťazcami: konverzia neodvodzuje
číselné typy, nevykonáva vzorce ani nemení súbory.

### Prispejte opravou chyby

Predstavme si, že filter CSV nesprávne považuje hľadanú hodnotu používateľa za regulárny
výraz. Doslovný znak `.` by potom zodpovedal takmer každému riadku namiesto
bodky. Ukážka
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) zachytáva zamýšľané
správanie pomocou skutočného volania nástroja. Ide o cvičenie v rámci učebných osnov, nie o tvrdenie
že oficiálne SDK obsahuje túto chybu.

Pre príspevok do existujúceho projektu:

1. Reprodukujte nahlásené správanie v presnej verzii.
2. Pridajte cielený regresný test, ktorý pred opravou zlyhá.
3. Urobte najmenšiu potrebnú opravu a spustite predpísané kontroly projektu.
4. V PR opíšte príčinu, očakávané správanie a pozorované výsledky.

### Rozšíriť nástroj

Vyberte jedno vylepšenie, napríklad výber podmnožiny stĺpcov. Definujte
vstupný/výstupný kontrakt, zachovajte existujúce limity, odmietajte neznáme stĺpce,
a pred zmenou implementácie pridajte skutočný test klienta. Nevracajte
správu o úspechu pri operácii, ktorá ešte nebola implementovaná.

Server už implementuje sumarizáciu, filtrovanie a konverziu. Transformačná
operácia sa zámerne neponúka; jej pridanie je úlohou rozšírenia,
nie nedokončenou cestou skrytou za úspešnou odpoveďou.

### Porozumieť aktuálnemu správaniu protokolu

MCP `2026-07-28` prenáša pri každej požiadavke verziu, identitu a schopnosti;
nepoužíva inicializačné nadviazanie spojenia ani ID relácie MCP. Pozrite si
[verziovanie a kompatibilitu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Ukážkový klient požaduje `server/discover` na zistenie od servera, ktoré verzie protokolu
a funkcie podporuje. Overí odpoveď a vyberie
cieľovú revíziu. Klient Pythonu s pripnutou verziou môže inak použiť lokálne vytvorený
výsledok zisťovania, takže explicitná požiadavka overí skutočný server. Potom
vypíše nástroj a uskutoční skutočné volania cez stdio.

SDK generuje a overuje vstupnú schému nástroja (opis
prijatých argumentov) z jeho anotovaného podpisu funkcie. Aplikačná
validácia stále vynucuje limity počtu bajtov UTF-8 a počtu riadkov.
Neplatný súbor CSV vráti chybový výsledok nástroja, nie vymyslené údaje ani úspešnú
prázdnu odpoveď. Testy tiež overujú odmietnutie nepodporovanej revízie protokolu.

## Vytváranie a zdieľanie serverov MCP

### Použite oficiálne SDK

Tento [prehľad SDK](https://modelcontextprotocol.io/docs/sdk) odkazuje na jazykové
implementácie a ich úrovne podpory. Pri inom jazyku začnite s
jeho aktuálnymi príkladmi a manifestmi balíkov namiesto prekladania názvov tried Pythonu
na odhadované API.

Spustiteľný príklad tohto modulu je v jazyku Python. V prípade iného jazyka postupujte podľa jeho
príručky na prispievanie do SDK a pred zverejnením overte zvolené vydanie.

### Zdieľajte kód a pokyny na inštaláciu

Zdieľajte repozitár servera s licenciou, pripnutými závislosťami a spustiteľným
zdrojovým kódom, testami a súborom README. Zdokumentujte jeho prenos a podporované revízie protokolu
revízie, vstupné/výstupné schémy, prípady chýb, oprávnenia a limity zdrojov.
Odlišujte lokálny proces stdio od vzdialenej služby.

Ak distribuujete balík Pythonu, riaďte sa
[Používateľskou príručkou k balíkom Pythonu](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Použite jeho aktuálny `pyproject.toml` pracovný postup a otestujte inštaláciu zostaveného
artefaktu v čistom prostredí. Nepredpokladajte, že importovanie fiktívneho
`mcp_tools` alebo `mcp_server` balíka implementuje MCP SDK. Oficiálna závislosť SDK
použitá tu je `mcp`.

Toto cvičenie nezverejňuje balík, neodosiela záznam do registra ani nenasadzuje
vzdialenú službu. Zverejnenie vyžaduje vlastnú identitu balíka, prihlasovacie údaje,
a kontrolu vydania. Nikdy nevkladajte prihlasovacie údaje do zdrojového kódu ani do protokolov.

### Použite existujúci register MCP

Tento [oficiálny register MCP](https://modelcontextprotocol.io/registry/about)
už poskytuje zisťovanie metadát serverov. Odkazuje na balíky alebo vzdialené
servery; nejde o hostiteľa balíkov ani o register jednotlivých volaní nástrojov.
V súčasnosti je dokumentovaný ako ukážková verzia, preto si overte aktuálnu schému a
[sprievodcu publikovaním](https://modelcontextprotocol.io/registry/quickstart)
pred odoslaním metadát.

Pri komunitnom projekte zvážte zlepšenie dokumentácie alebo vytvorenie
adresára iba na čítanie podľa jeho zdokumentovaného API. Nezamieňajte si ukážku
CRUD v pamäti za produkčný register. Zverejňovanie a odstraňovanie vyžadujú overenie
identity, autorizáciu, trvalé úložisko, ochranu pred zneužívaním a
zodpovednú osobu za prevádzku. Záznam v registri nenahrádza kontrolu servera.

### Lab: objaviť neznamená dôverovať

[Objavovanie nie je to isté ako dôvera](discover-vs-trust/README.md) (45 – 60 min,
plus 15-minútová voliteľná doplnková aktivita) porovnáva záznam v registri, serverovú
kartu, `server/discover`, a `tools/list`. `server.json`
voči pripnutej schéme a jej metadátam balíka, pripnete definície nástrojov, aby
zmenený opis vyžadoval nové schválenie a aby ste držali objavovanie oddelene od
oprávnení. [Porovnanie rozšírení](discover-vs-trust/extensions-comparison.md)
označuje zručnosti, serverové karty a udalosti podľa ich zverejnenej fázy životného cyklu.
Nič sa nezverejňuje v skutočnom registri.

## Osvedčené postupy pri spolupráci a zdieľaní

Udržujte pull requesty zamerané a na pripomienky reagujte konštruktívne. Užitočná
kontrola zahŕňa:

- **Zrozumiteľnosť:** dokáže si iný prispievateľ ukážku nainštalovať a porozumieť jej?
- **Správnosť:** pokrývajú testy skutočné správanie protokolu a chybové stavy?
- **Kompatibilita:** sú SDK, runtime a revízia protokolu uvedené jednoznačne?
- **Oprávnenia:** sú prístup k údajom, externé volania a vedľajšie účinky jasne opísané?
- **Úplnosť:** sú zdokumentované závislosti, obmedzenia a príkazy?

Nahlasujte bezpečnostné problémy súkromne cez bezpečnostnú
politiku cieľového projektu. Neuvádzajte nezverejnené podrobnosti, tokeny, súkromné údaje CSV ani citlivé
záznamy o reprodukcii vo verejnom issue alebo PR.

## Kľúčové poznatky

- Vyberte správny repozitár a riaďte sa aktuálnym postupom prispievania.
- Používajte oficiálne API SDK a príklady z učebných osnov označujte poctivo.
- Testujte úspešné operácie aj zlyhania cez skutočný transport.
- Zdieľajte reprodukovateľné dôkazy, nie tvrdenia, že nespustené príklady fungujú.
- Oddeľte distribúciu balíka, zisťovanie serverov a volanie nástrojov.

## Overte si, čo ste sa naučili

1. Server vracia nesprávne riadky pri doslovnom filtri. Kde by ste nahlásili
   problém a aké dôkazy by pomohli správcovi reprodukovať ho?
2. Prečo výpis registra nedokazuje, že je bezpečné spustiť server?
3. Prečo ukážka výslovne požaduje `server/discover`?

<details>
<summary>Navrhované odpovede</summary>

1. Použite systém sledovania problémov daného servera a uveďte jeho verziu, malý vstup neobsahujúci citlivé údaje,
   očakávaný výsledok, skutočný výsledok a kroky na reprodukciu.
2. Položka v zozname opisuje server; sama osebe neoveruje jeho kód,
   oprávnenia, údržbu ani kompatibilitu.
3. Požiadavka kontroluje verzie a možnosti inzerované skutočným serverom,
   namiesto toho, aby sa spoliehala na výsledok zisťovania vytvorený lokálne klientom.

</details>

Na precvičenie spustite [voliteľné cvičenie s CSV](samples/python/README.md), potom
skúste vylepšenie v časti [Rozšírte nástroj](#extend-the-tool). Ak zverejníte
zmenu, riaďte sa pravidlami pre prispievanie do cieľového projektu.

## Ďalšie zdroje

- [Python SDK `v2.3.0` zdroj](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Príručka prispievania do Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Komunitné projekty MCP](https://github.com/topics/model-context-protocol)

## Čo ďalej

Predchádzajúce: [Pokročilé témy](../05-AdvancedTopics/README.md) |
Voliteľné cvičenie: [Príklad lokálneho súboru CSV](samples/python/README.md) |
Nasledujúce: [Poučenia z raného zavádzania](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->