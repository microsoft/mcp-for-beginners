# Praktická implementácia

[![Vytváranie, testovanie a nasadzovanie aplikácií MCP](../../../translated_images/sk/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Ak video používa staršiu syntax súpravy SDK, riaďte sa nižšie uvedeným zdrojovým kódom s uvedenou verziou.

V tejto kapitole premeníte koncepty MCP na funkčné nástroje, zdroje, výzvy a
klientov. Začnite lokálnym príkladom, otestujte správanie jeho protokolu a potom
zvážte ďalšie opatrenia potrebné pri vzdialenom nasadení.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas na precvičenie:** 60–120 minút,
bez započítania prípravy, sťahovania a zriaďovania cloudových zdrojov.

## Skôr než začnete

Najprv absolvujte lekcie o [testovaní](../03-GettingStarted/08-testing/README.md) a
[nasadzovaní](../03-GettingStarted/09-deployment/README.md) .
Mali by ste vedieť spustiť lokálny server, použiť klienta na zavolanie nástroja a
vysvetliť, prečo vzdialený prístup vyžaduje autentifikáciu a autorizáciu. Vyberte si
jazyk, ktorému rozumiete; nemusíte inštalovať každé prostredie.

Súprava **SDK** (súprava na vývoj softvéru) je kolekcia knižníc na vytváranie
softvéru. **stdio** (štandardný vstup/výstup) umožňuje klientovi vymieňať si správy
s procesom, ktorý spustí. A **vyrovnávacia pamäť** uchováva výsledok na prípadné opätovné použitie;
metadáta vyrovnávacej pamäte informujú klienta, či a ako dlho ju môže opätovne použiť. Brána
**gateway** sa nachádza medzi klientom a serverom a môže kontrolovať alebo smerovať sieťové
požiadavky.

## Ciele výučby

Na konci tejto lekcie budete vedieť:

- Implementovať funkcie MCP pomocou oficiálnej súpravy SDK.
- Ladiť a testovať skutočnú komunikáciu medzi klientom a serverom.
- Vytvárať opakovane použiteľné nástroje, zdroje a výzvy.
- Navrhnúť pracovný postup, ktorý spája viacero nástrojov.
- Vysvetliť stránkovanie, spracovanie zlyhaní a hranice vzdialeného nasadenia.

## Precvičenie: vyberte si jeden príklad

1. Vyberte jeden riadok a postupujte podľa pokynov na nastavenie a testovanie. Python je
   vhodný začiatok, ak chcete vidieť server aj klienta spolu.
2. Nájdite jeden zaregistrovaný nástroj a sledujte jeho vstupy v rámci volania klienta
   a výsledok. Potom nájdite zdroj alebo výzvu, ak ich daný príklad obsahuje.
3. Spustite v testoch príkladu kontrolu neplatného vstupu. Zistite, či ide o
   chybu overenia, chybu nástroja alebo problém s pripojením.
4. Potom sa vráťte sem k cvičeniu a nižšie uvedenému overeniu znalostí.

Súbory README príkladov obsahujú príkazy PowerShellu; spúšťajte ich z uvedených
adresárov. Nastavenie a závislosti sa líšia podľa jazyka.

| Príklad | Cieľová súprava SDK | Cieľové prostredie | Zameranie |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | súprava SDK pre .NET `10.0.404` | HTTP server a lokálna orchestrácia Aspire |
| [Java](samples/java/containerapp/README.md) | súprava SDK pre Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrácia Spring a hranice poskytovateľa |
| [JavaScript](samples/javascript/README.md) | Modulárny server/klient `2.4.0` | Node.js `26.14.0` | Nástroj dokončovania, šablóna zdroja, udalosti |
| [TypeScript](samples/typescript/README.md) | Modulárny server/klient `2.4.0` | Node.js `26.14.0` | Typovo bezpečný ekvivalent a zdieľané testy protokolu |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Nástroje, zdroje, výzvy, kompletný klient |
| [Stránkovanie](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Obmedzené strany katalógu a overené kurzory |
| [Ukladanie do vyrovnávacej pamäte](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` a `cacheScope` tipy, režimy vyrovnávacej pamäte, zdieľané úložiská |

Sú to ciele overenia, nie záruka, že každá externá platforma alebo
služba podporuje túto revíziu. Verzie súprav SDK a revízie protokolu sú
odlišné čísla verzií. Riaďte sa pokynmi a dôkazmi v súbore README každého príkladu.

Nástroje dokončovania v Node a Pythone používajú `demo-model` a simulované odpovede.
Nekontaktujú poskytovateľa a nedokazujú skutočnú kvalitu modelu, latenciu ani
spotrebu tokenov. Testy podľa potreby simulujú hranice poskytovateľa; živé volania
do cloudu sa kontrolujú samostatne.

Oficiálne referencie:

- [Prehľad súprav SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# súprava SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [súprava SDK pre Java](https://github.com/modelcontextprotocol/java-sdk)
- [súprava SDK pre TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [súprava SDK pre Python](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuálna špecifikácia](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementácia primitív servera

**Zdroje** sprístupňujú kontext prostredníctvom URI. Vypíšte zdroje alebo šablóny zdrojov
a potom načítajte konkrétne URI. Príklad v Pythone sprístupňuje `models://` a
`greeting://{name}` šablónu. Prístup k zdrojom aj tak vyžaduje autorizáciu, ak
údaje nie sú verejné.

**Výzvy** poskytujú opakovane použiteľné správy, ktoré môže aplikácia predložiť
modelu. Výzva v Pythone `review_code` vloží dodaný kód do požiadavky na kontrolu;
kód nespúšťa ani samotnú kontrolu nevykonáva.

**Nástroje** sprístupňujú volateľné operácie so vstupnými schémami. Model môže navrhnúť
volanie, no hostiteľ riadi vykonanie, schválenie používateľom a prístup. Overujte
argumenty, autorizujte požadovanú operáciu a pri
zlyhaní vráťte viditeľnú chybu. Samotné overenie schémy neautorizuje akciu.

Pozrite si prepojený zdrojový kód namiesto kopírovania starších úryvkov `.tool(...)`, inicializácie
alebo spätných volaní zo servera klientovi. Príklady v Node používajú modulárnu registráciu SDK
a moderný vstupný bod `serveStdio` . Klient v Pythone pripína
revíziu a explicitne odosiela zisťovanie, čím obchádza syntetickú vyrovnávaciu pamäť
pripnutého zisťovania v jeho súprave SDK.

## Testovanie správania protokolu

Moderný protokol nepoužíva `initialize`,
`notifications/initialized`, ani `Mcp-Session-Id`. Každá požiadavka obsahuje svoju
verziu a metadáta klienta. Servery implementujú `server/discover`, vracajú
metadáta servera a odmietajú nepodporované revízie.

Testy spúšťajú skutočných klientov a servery. Niektoré si vymieňajú správy medzi
procesmi cez stdio; iné odosielajú požiadavky HTTP na adresu spätnej slučky, ktorá
zostáva na vašom počítači. Niektoré testy kontrolujú aj pôvodné správy,
vrátane typu výsledku a metadát vyrovnávacej pamäte, nielen ich
naformátované zobrazenie v nástroji Inspector.

Zdieľaná súprava testov Node nainštaluje oba jazykové varianty, zostaví TypeScript
a spustí sa raz z JavaScriptu. Súprava testov Python spúšťa aj programy stránkovania
a ukladania do vyrovnávacej pamäte. Presné príkazy nájdete v príslušných súboroch README.

V prípade serverov stdio nevypisujte protokoly na stdout. Pred opakovaním pokusu diagnostikujte zlyhanie;
opakované vykonanie zápisu bez aplikačného kľúča operácie a zosúladenia môže
zopakovať jeho vedľajší účinok. Kľúč operácie je identifikátor, ktorý aplikácia
používa na rozpoznanie opakovaných pokusov o ten istý zápis; server ho musí kontrolovať a zaznamenať,
aby táto ochrana fungovala. Zosúladenie znamená zistiť, či sa zápis už
vykonal, a až potom rozhodnúť, čo ďalej. Pri rozsiahlejších
výpisoch postupujte podľa cvičenia o [stránkovaní](pagination/README.md).

## Nastavenie Inspector CLI

Inspector je voliteľný nástroj na odosielanie požiadaviek na server MCP; testy
príkladov ho nevyžadujú. Postupujte podľa pokynov na [zostavenie zo zdrojového kódu](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a zostavte Inspector `2.18.0`, potom v PowerShelli nastavte cestu k rozhraniu CLI:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Vráťte sa do adresára vybraného príkladu a spustite zdokumentované príkazy CLI.
Vždy zadajte `--protocol-era modern`: jednorazové príkazy inak predvolene používajú
staršiu verziu. `--connect-timeout 15000` trvá milisekundy. Pre viacero argumentov použite jeden variadický
`--tool-arg` prepínač pre niekoľko `key=value` argumentov.

Týmto sa zostaví rozhranie CLI, nie interaktívna webová aplikácia. Používajte iba
nesenzitívne ukážkové údaje a pred použitím súkromných údajov skontrolujte závislosti.

## Zabezpečenie vzdialeného nasadenia

Lokálne príklady stdio sa spoliehajú na dôveryhodné spustenie procesu. Presunutie
za sieťový listener automaticky nepridá autentifikáciu ani autorizáciu.
Pri Streamable HTTP musí každá požiadavka obsahovať zodpovedajúce `Mcp-Method` a v prípade
potreby aj `Mcp-Name` hlavičky. Brána musí zachovať telo a požadované
metadáta, overiť alebo preposlať príslušnú výzvu na autentifikáciu a
nesmie znovu zaviesť odstránený identifikátor relácie ani starší tok `/sse` .

Jedným príkladom brány je Azure API Management. Môže uplatňovať politiky a
obmedzovať frekvenciu požiadaviek, no server musí aj naďalej overiť, že token bol vydaný
preň a že volajúci smie vykonať požadovanú operáciu. Nepreposielajte priamo ďalšej službe token
určený pre iný zdroj.
Z protokolov odstráňte poverenia a citlivé telá požiadaviek.

Toto cvičenie nasadenia vykonajte po úspešnom dokončení lokálneho príkladu:

1. Vyberte príklad HTTP a zdokumentujte jeho skutočný port, koncový bod a prostredie.
2. Zabaľte aktuálny zdrojový kód, nie zastaranú externú šablónu, o ktorej sa predpokladá, že je
   kompatibilná s protokolom. Tajomstvá uchovávajte v úložisku tajomstiev platformy.
3. Pred sprístupnením verejnosti nakonfigurujte HTTPS a autorizáciu. Overte, že
   token je určený pre tento server a udeľuje iba oprávnenia, ktoré
   volajúci potrebuje.
4. Nakonfigurujte spracovanie hlavičiek/požiadaviek bránou a obmedzené veľkosti požiadaviek,
   čas vykonávania a frekvencie.
5. Pomocou skutočného klienta SDK overte cez bránu zisťovanie a povolenú operáciu.
   Overte tiež, že požiadavky bez tokenu, s nesprávnym publikom, s nedostatočnými
   oprávneniami a s konfliktnými hlavičkami názvu/metódy zlyhajú.
6. Vyskúšajte čistenie, rotáciu poverení a monitorovateľnosť bez zaznamenávania
   tokenov ani surového súkromného obsahu.

Lokálne príklady nekonfigurujú vzdialené nasadenie, poskytovateľa identity
ani politiku brány. Pred sprístupnením služby každú zložku samostatne overte.
Zriaďovanie zdrojov môže byť spoplatnené; použite testovacie predplatné a odstráňte
zdroje.

Pozrite si [špecifikáciu autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [lekcie o zabezpečení](../02-Security/README.md) pred nasadením.

## Cvičenie

Navrhnite pracovný postup pre problém z vašej oblasti:

1. Určte tri alebo štyri užitočné operácie a požadované oprávnenia.
2. Znázornite interakcie medzi hostiteľom, poskytovateľom modelu, klientom MCP a serverom.
3. Implementujte jednu operáciu podľa skutočného vzoru SDK v spustiteľnom príklade.
4. Pridajte výzvu, ktorá opisuje použitie bez udeľovania ďalších oprávnení.
5. Otestujte úspešné vykonanie, neplatný vstup, zamietnutie a opakovanú požiadavku.
6. Rozhodnite, ktorý stav potrebuje explicitný identifikátor, dobu platnosti alebo kľúč operácie.

## Overte si porozumenie

1. Aký je rozdiel medzi nástrojom, zdrojom a výzvou?
2. Prečo samotné overenie schémy neautorizuje volanie nástroja?
3. Čo musí klient urobiť so stránkovacím kurzorom?

**Kontrola:** Nástroj vykonáva operáciu, zdroj poskytuje kontext a
výzva poskytuje opakovane použiteľné správy. Autorizácia samostatne rozhoduje, či
volajúci smie vykonať operáciu. Kurzoru odovzdávajte späť bez zmien, kým
server nevráti prázdny kurzor nasledujúcej strany.

## Zhrnutie a ďalšie kroky

Sledovali ste lokálnu operáciu MCP a zvážili, čo sa mení na sieťovej
hranici. Pokračujte témami [stránkovanie](pagination/README.md) a
[ukladanie do vyrovnávacej pamäte](caching/README.md) v rámci cielených voliteľných cvičení a potom uplatnite, čo
ste sa naučili, v témach
[osvedčené postupy](../08-BestPractices/README.md) a
[prípadové štúdie](../09-CaseStudy/README.md). Ak chcete pokračovať do väčšej hĺbky, pozrite si
[pokročilé témy](../05-AdvancedTopics/README.md).

**Predchádzajúca lekcia:** [Nasadzovanie serverov MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->