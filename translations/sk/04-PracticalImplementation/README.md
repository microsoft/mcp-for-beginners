# Praktická implementácia

[![Vytváranie, testovanie a nasadzovanie aplikácií MCP](../../../translated_images/sk/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Ak video používa staršiu syntax SDK, použite nižšie uvedený zdrojový kód s verziou.

V tejto kapitole premeníte koncepty MCP na funkčné nástroje, zdroje, výzvy a
klientov. Začnite lokálnym príkladom, otestujte správanie jeho protokolu a potom
zvážte ďalšie bezpečnostné opatrenia potrebné pri vzdialenom nasadení.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas na precvičenie:** 60–120 minút,
bez započítania nastavovania, sťahovania a zriaďovania cloudových zdrojov.

## Skôr než začnete

Najprv si prejdite lekcie o [testovaní](../03-GettingStarted/08-testing/README.md) a
[nasadzovaní](../03-GettingStarted/09-deployment/README.md) .
Mali by ste vedieť spustiť lokálny server, použiť klienta na zavolanie nástroja a
vysvetliť, prečo vzdialený prístup vyžaduje autentifikáciu a autorizáciu. Vyberte si
jazyk, ktorému rozumiete; nemusíte inštalovať každé prostredie.

Skratka **SDK** ((súprava na vývoj softvéru)) označuje súbor knižníc na vytváranie
softvéru. **stdio** (štandardný vstup/a výstup) umožňuje klientovi vymieňať si správy
s procesom, ktorý spustí. Skratka **cache** označuje vyrovnávaciu pamäť, ktorá uchováva výsledok na prípadné opätovné použitie;
metadáta vyrovnávacej pamäte informujú klienta, či a ako dlho ju môže opätovne použiť. Komponent
**brána** sa nachádza medzi klientom a serverom a môže kontrolovať alebo smerovať sieťové
požiadavky.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Implementovať funkcie MCP pomocou oficiálneho SDK.
- Ladiť a testovať skutočnú komunikáciu medzi klientom a serverom.
- Vytvárať opakovane použiteľné nástroje, zdroje a výzvy.
- Navrhnúť pracovný postup, ktorý kombinuje viacero nástrojov.
- Vysvetliť stránkovanie, spracovanie zlyhaní a hranice vzdialeného nasadenia.

## Precvičenie: vyberte si jeden príklad

1. Vyberte jeden riadok a postupujte podľa pokynov na nastavenie a testovanie. Python je
   vhodný začiatok, ak chcete vidieť server aj klienta spolu.
2. Nájdite jeden zaregistrovaný nástroj a sledujte jeho vstupy počas volania klientom
   a spracovanie výsledku. Potom nájdite zdroj alebo výzvu, ak ich daný príklad poskytuje.
3. V testoch daného príkladu vyskúšajte neplatný vstup. Zistite, či ide o
   chybu overenia, chybu nástroja alebo problém s pripojením.
4. Potom sa vráťte k nižšie uvedenému cvičeniu a overeniu znalostí.

Súbory README príkladov používajú príkazy PowerShell; spúšťajte ich z uvedených
adresárov. Nastavenie a závislosti sa líšia podľa jazyka.

| Príklad | Cieľové SDK | Cieľové prostredie | Zameranie |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP server a lokálna orchestrácia Aspire |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrácia Spring a hranice poskytovateľa |
| [JavaScript](samples/javascript/README.md) | Modulárny server/a klient `2.4.0` | Node.js `26.14.0` | Nástroj na dokončovanie, šablóna zdroja, udalosti |
| [TypeScript](samples/typescript/README.md) | Modulárny server/a klient `2.4.0` | Node.js `26.14.0` | Typovaná obdoba a spoločné testy protokolu |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Nástroje, zdroje, výzvy, úplný klient |
| [Stránkovanie](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Stránky katalógu s obmedzenou veľkosťou a overenými kurzormi |
| [Ukladanie do vyrovnávacej pamäte](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` a `cacheScope` rady, režimy vyrovnávacej pamäte, zdieľané úložiská |

Ide o ciele overovania, nie o prísľub, že každá externá služba alebo
služba podporuje túto revíziu. Verzie SDK a revízie protokolu sú
odlišné čísla verzií. Riaďte sa pokynmi na nastavenie a dôkazmi v každom príklade.

Nástroje na dokončovanie v Node a Pythone používajú `demo-model` a simulované odpovede.
Nekontaktujú poskytovateľa ani nedokazujú skutočnú kvalitu modelu, latenciu či
spotrebu tokenov. Testy podľa potreby nahrádzajú hranice poskytovateľa; živé volania do cloudu
sa kontrolujú samostatne.

Oficiálne referencie:

- [Prehľad SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Aktuálna špecifikácia](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementácia základných prvkov servera

**Zdroje** sprístupňujú kontext prostredníctvom URI. Vypíšte zdroje alebo šablóny zdrojov
a potom načítajte konkrétne URI. Príklad v Pythone sprístupňuje `models://` a
`greeting://{name}` šablónu. Prístup k zdrojom si stále vyžaduje autorizáciu, ak
údaje nie sú verejné.

**Výzvy** poskytujú opakovane použiteľné správy, ktoré môže aplikácia predložiť
modelu. Výzva v Pythone `review_code` vloží zadaný kód do požiadavky na jeho kontrolu;
kód sama nespustí ani kontrolu nevykoná.

**Nástroje** sprístupňujú volateľné operácie so schémami vstupov. Model môže navrhnúť
volanie, no hostiteľ riadi vykonanie, schválenie používateľom a prístup. Overujte
argumenty, povoľujte požadovanú operáciu a pri
zlyhaní vráťte viditeľnú chybu. Samotné overenie schémy nepovoľuje vykonanie akcie.

Prečítajte si prepojený zdrojový kód namiesto kopírovania starších úryvkov `.tool(...)`na inicializáciu,
alebo spätné volania zo servera klientovi. Príklady v Node používajú modulárnu registráciu SDK
a moderný vstupný bod `serveStdio` . Klient v Pythone pripína
revíziu a výslovne odosiela požiadavku na zisťovanie, čím obchádza syntetickú
vyrovnávaciu pamäť zisťovania s pripnutou verziou v SDK.

## Testovanie správania protokolu

Moderný protokol nepoužíva `initialize`,
`notifications/initialized`, ani `Mcp-Session-Id`. Každá požiadavka obsahuje svoju
verziu a metadáta klienta. Servery implementujú `server/discover`, vracajú
metadáta servera a odmietajú nepodporované revízie.

Testy spúšťajú skutočných klientov a servery. Niektoré si vymieňajú správy medzi
procesmi cez stdio; iné odosielajú HTTP požiadavky na adresu loopback, ktorá
zostáva vo vašom počítači. Niektoré testy kontrolujú aj pôvodné správy
vrátane typu výsledku a metadát vyrovnávacej pamäte, nielen ich naformátované zobrazenie v Inspectore.
zobrazenie v Inspectore.

Zdieľaná sada testov Node inštaluje oba jazykové varianty, zostavuje TypeScript
a spúšťa sa z JavaScriptu. Sada testov Pythonu spúšťa aj programy na stránkovanie
a ukladanie do vyrovnávacej pamäte. Presné príkazy nájdete v súboroch README.

V prípade serverov stdio nenechávajte logy na stdout. Pred opakovaním pokusu diagnostikujte zlyhanie;
opakované vykonanie zápisu bez aplikačného kľúča operácie a zosúladenia môže
zopakovať jeho vedľajší účinok. Kľúč operácie je identifikátor, ktorý aplikácia
používa na rozpoznanie opakovaných pokusov o ten istý zápis; server ho musí kontrolovať a zaznamenávať,
aby táto ochrana fungovala. Zosúladenie znamená overiť, či sa zápis už
uskutočnil, a až potom rozhodnúť, čo ďalej. Pri väčších
zoznamoch si pozrite cvičenie o [stránkovaní](pagination/README.md).

## Nastavenie Inspector CLI

Inspector je voliteľný nástroj na odosielanie požiadaviek serveru MCP; testy
príkladov ho nevyžadujú. Postupujte podľa pokynov na [zostavenie zo zdrojového kódu](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a zostavte Inspector `2.18.0`, potom v PowerShell nastavte cestu k CLI:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Vráťte sa do adresára vybraného príkladu a spustite zdokumentované príkazy CLI.
Vždy zadajte `--protocol-era modern`: jednorazové príkazy inak predvolene používajú
staršiu verziu. `--connect-timeout 15000` trvá milisekundy. Pre viacero argumentov použite jedinú variadickú
`--tool-arg` možnosť pre niekoľko `key=value` argumentov.

Týmto sa zostaví CLI, nie interaktívna webová aplikácia. Používajte iba
necitatlivé vzorové údaje a pred použitím súkromných údajov skontrolujte závislosti.

## Zabezpečenie vzdialeného nasadenia

Lokálne príklady stdio sa spoliehajú na dôveryhodné spúšťanie procesov. Presunutie jedného z nich za
sieťový listener samo osebe nepridá autentifikáciu ani autorizáciu.
Pri Streamable HTTP musí každá požiadavka obsahovať zodpovedajúce `Mcp-Method` a podľa
potreby aj `Mcp-Name` hlavičky. Brána musí zachovať telo a požadované
metadáta, overiť alebo preposlať príslušnú výzvu na autentifikáciu a
nesmie znova zaviesť odstránené ID relácie ani starší tok `/sse` .

Jedným z príkladov brány je Azure API Management. Môže uplatňovať politiky a
obmedzovať frekvenciu požiadaviek, ale server musí stále overiť, že token bol vydaný
preň a že volajúci môže vykonať požadovanú operáciu. Neposielajte ďalej službe token
určený pre iný prostriedok.
Z logov odstráňte poverenia a citlivé telá požiadaviek.

Toto cvičenie nasadenia vykonajte po úspešnom prechode lokálneho príkladu:

1. Vyberte HTTP príklad a zdokumentujte jeho skutočný port, koncový bod a prostredie.
2. Zabaľte aktuálny zdrojový kód, nie starú externú šablónu, o ktorej sa predpokladá, že je
   kompatibilná s protokolom. Tajomstvá uchovávajte v úložisku tajomstiev platformy.
3. Pred sprístupnením verejnosti nakonfigurujte HTTPS a autorizáciu. Overte, že
   token je určený pre tento server a udeľuje iba oprávnenia, ktoré
   volajúci potrebuje.
4. Nakonfigurujte spracovanie hlavičiek požiadaviek na bráne a obmedzte veľkosť/požiadaviek,
   čas vykonávania a frekvenciu.
5. Pomocou skutočného klienta SDK overte zisťovanie a povolenú operáciu cez
   bránu. Overte tiež, že chýbajúce tokeny, nesprávne publiká, nedostatočné
   oprávnenia a konfliktné hlavičky s názvom/metódy spôsobia zlyhanie.
6. Vyskúšajte čistenie, rotáciu poverení a monitorovateľnosť bez zaznamenávania
   tokenov alebo nespracovaného súkromného obsahu.

Lokálne príklady nekonfigurujú vzdialené nasadenie, poskytovateľa identity
ani pravidlá brány. Pred sprístupnením služby overte každú z týchto súčastí samostatne.
Zriaďovanie zdrojov môže byť spoplatnené; použite testovacie predplatné a po skončení zdroje
odstráňte.

Pred nasadením si pozrite [špecifikáciu autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [lekcie o zabezpečení](../02-Security/README.md) .

## Cvičenie

Navrhnite pracovný postup pre problém vo vašej oblasti:

1. Určte tri alebo štyri užitočné operácie a požadované oprávnenia.
2. Nakreslite, ako spolu komunikujú hostiteľ, poskytovateľ modelu, klient MCP a server.
3. Implementujte jednu operáciu podľa skutočného vzoru SDK v spustiteľnom príklade.
4. Pridajte výzvu, ktorá opisuje, ako nástroj používať bez udeľovania ďalších oprávnení.
5. Otestujte úspešné vykonanie, neplatný vstup, zamietnutie a opakovanú požiadavku.
6. Rozhodnite, ktorý stav potrebuje výslovný identifikátor, dobu platnosti alebo kľúč operácie.

## Overte si svoje znalosti

1. Aký je rozdiel medzi nástrojom, zdrojom a výzvou?
2. Prečo samotné overenie schémy nepovoľuje volanie nástroja?
3. Čo musí klient urobiť so stránkovacím kurzorom?

**Kontrola:** Nástroj vykonáva operáciu, zdroj poskytuje kontext a
výzva poskytuje opakovane použiteľné správy. Autorizácia samostatne rozhoduje, či
volajúci môže vykonať operáciu. Kurzor odovzdávajte späť bez zmien, kým
server nevráti informáciu, že ďalší kurzor neexistuje.

## Zhrnutie a ďalšie kroky

Sledovali ste lokálnu operáciu MCP a zvážili, čo sa mení na hranici
siete. Pokračujte témami [stránkovania](pagination/README.md) a
[ukladania do vyrovnávacej pamäte](caching/README.md) v rámci cielených voliteľných cvičení a potom uplatnite, čo
ste sa naučili, v
[odporúčaných postupoch](../08-BestPractices/README.md) a
[prípadových štúdiách](../09-CaseStudy/README.md). Ak chcete pokračovať vo voliteľnej podrobnejšej téme, pozrite si
[pokročilé témy](../05-AdvancedTopics/README.md).

**Predchádzajúca lekcia:** [Nasadzovanie serverov MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->