# Stratégie nasadzovania

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Táto etapa zabalí [zdieľanú lokálnu aplikáciu](../solution/README.md), potom
definuje samostatné cvičenie na overenie prijatia vzdialeného nasadenia.
Vyhraďte si 45 až 90 minút, bez času na prípravu a zriaďovanie prostriedkov. Najprv si prečítajte
[testovanie](../08-Testing/README.md) . Na zostavenie voliteľného obrazu potrebujete
Docker; prístup k reálnej databáze vyžaduje laboratórne cvičenie 04. Vzdialené nasadenie je návrhové
cvičenie, ktoré si vyžaduje dodatočnú implementáciu a schválené prostriedky Azure.

## Ciele vzdelávania

- Zabaľte server pomocou viacstupňového zostavenia kontajnera.
- Naplánujte nasadenie do Azure Container Apps so zabezpečenou sieťou.
- Nakonfigurujte dostupnosť a obnovu PostgreSQL.
- Navrhnite nasadzovacie kanály a kontrolné brány pri propagácii.
- Škálujte podľa nameraných limitov prostriedkov.
- Monitorujte nasadenia a precvičte si návrat k predchádzajúcej verzii.

## Zabaľte aplikáciu stdio

Prečítajte si súbory [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) a
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Zostavenie používa CPython 3.13.17,
nainštaluje pripnuté priame závislosti do virtuálneho prostredia v zostavovacej fáze
a do výsledného obrazu s používateľom bez oprávnení root skopíruje iba zdrojový kód potrebný za behu. Vylúči `.env`,
testovacie súbory, vyrovnávacie pamäte a lokálne virtuálne prostredie.

Nasledujúce príkazy spustite `solution`, na počítači, na ktorom ste sa rozhodli nainštalovať Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Druhý príkaz spustí proces stdio, ktorý čaká na klienta MCP. Nezverejňuje
port ani nevytvára službu HTTP. Nechajte ho spustiť kompatibilného hostiteľa
`docker run --rm --interactive` s odovzdávaním premenných prostredia alebo mu posielajte požiadavky
prostredníctvom testovacieho klienta. Nepoužívajte pseudo-TTY, pretože môže poškodiť rámcovanie stdio.

Databázová trasa musí byť dostupná **z kontajnera**; Kontajner
`localhost` nepoužíva poslucháč PostgreSQL hostiteľa. Použite schválené súkromné
pripojenie a správnu konfiguráciu TLS. Nevystavujte zdieľanú databázu na
všetkých rozhraniach len preto, aby sa príklad mohol pripojiť.

sales/schema/nástroje na kontrolu stavu
vyžadujú aj schválené neinteraktívne poverenie Entra alebo
spravovanú identitu na vhodnom hostiteľovi. Prihlásenie vývojára do Azure CLI na hostiteľskom počítači
sa automaticky neprenesie do obrazu. Nikdy nevkladajte poverenia do vrstiev.

Zostavte, spustite a skontrolujte kontajner vo svojom prostredí. Syntakticky platný
súbor Dockerfile nedokazuje, že základný obraz, binárne kolesá alebo sieť kontajnera
budú fungovať na každej platforme.

## Navrhnite vzdialené nasadenie do Container Apps

Azure Container Apps očakáva úlohu s poslucháčom/prichádzajúcich požiadaviek; proces stdio
nie je sieťový server. Nenasadzujte tento obraz za verejný vstupný bod a
neoznačujte ho za funkčný koncový bod MCP. **Vstupný bod** je trasa, cez ktorú sieťové
požiadavky vstupujú do služby; **poslucháč** prijíma tieto požiadavky na porte.

V rámci cvičenia s rozšírením na vzdialené použitie najprv implementujte a otestujte
[hranicu autorizácie HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Použite aktuálnu bezstavovú aplikáciu Streamable HTTP oficiálnej súpravy SDK s identitou
v rozsahu jednej požiadavky. Metadáta autorizácie ponechajte verejné, ako sa vyžaduje, a chráňte trasy nástrojov,
a overujte Host/a Origin na príslušnej vrstve. Na prenášanie oprávnení nepoužívajte afinitu
pripojenia, súbor cookie relácie ani nájomníka globálneho pre inštanciu.

Pomocou schválených nástrojov Azure a skontrolovanej šablóny infraštruktúry:

1. Vyberte zamýšľané predplatné/skupinu prostriedkov, oblasť, súkromnú sieť,
   register a rozpočet. Pred vytvorením prostriedkov skontrolujte navrhované zmeny.
1. Zostavte/a skontrolujte obraz rozšírenia HTTP s overením; zaznamenajte jeho nemenný
   digest, rozlíšenie závislostí, revíziu zdrojového kódu a dôkazy o protokole.
1. Zriaďte PostgreSQL Flexible Server so súkromným pripojením a TLS,
   povoľte schválenú verziu rozšírenia pgvector a oddeľte identity na zriaďovanie,
   príjem údajov a prevádzku iba na čítanie.
1. Nakonfigurujte spravovanú identitu na prístup k Azure OpenAI a odkazy na tajomstvá pre
   všetky zostávajúce poverenia. Neukladajte pripájacie reťazce do správy zdrojového kódu.
1. Nakonfigurujte poslucháča Container Apps,/cieľový port, explicitnú politiku vstupného bodu,
   časové limity požiadaviek, limity prostriedkov a metadáta autorizačného servera.
1. Nasaďte do obmedzeného prípravného prostredia a vykonajte testy protokolu, tokenov,
   Origin/Host, izolácie nájomníkov, zrušenia a zlyhania závislostí.
1. Nasadenie posuňte ďalej až po úspešnom absolvovaní týchto kontrol; predchádzajúcu verziu obrazu/a konfiguráciu
   ponechajte na návrat späť. Nepoužívané prostriedky cvičenia odstráňte schváleným postupom.

Ide o úlohy vedené operátorom, nie o vykonané príkazy na zriaďovanie ani
o šablónu infraštruktúry pripravenú na produkčné použitie. Predvolené testy laboratórneho cvičenia nevytvárajú
žiadny prostriedok Azure ani spoplatnené nasadenie.

## Obmedzte škálovanie a zabezpečte dostupnosť

Celkový možný počet pripojení vypočítajte ako **počet replík krát maximálny počet pripojení v poole**,
a ponechajte rezervu na správu, migrácie a príjem údajov. Škálujte podľa
nameraného súbežného zaťaženia, čakania na pripojenie v poole, latencie a kvóty poskytovateľa, nie iba podľa
počtu jadier CPU. Po obmedzení požiadaviek poskytovateľom alebo zlyhaní databázy predíďte búrkam opakovaných pokusov.

Povoľte požadovanú vysokú dostupnosť PostgreSQL v organizácii (HA),
obnovu k určitému časovému bodu,
okno údržby a uchovávanie záloh. Obnovu a prepnutie pri zlyhaní otestujte na
skutočnej úrovni služby; dostupnosť HA nezaručuje správnosť aplikácie.
Transakcie aplikácie určené iba na čítanie stále vyžadujú bezpečné pravidlá opakovania pokusov a
zrušenia.

## Definujte kanál nasadzovania

Pomocou CI nainštalujte/závislosti, otestujte aplikáciu a analyzujte konfiguráciu SQL,/zostavte a skontrolujte obraz
a zverejnite nemenný artefakt. Nasadzovanie ponechajte v chránenej fáze
s výslovným schválením prostredia, obmedzenou identitou a kritériami návratu späť.
Nepredávajte chránené tajomstvá úlohám, ktoré spúšťajú nedôveryhodný kód.

Po nasadení monitorujte mieru chýb nástrojov, latenciu p95, čakanie na pripojenie v databázovom poole,
obmedzovanie požiadaviek poskytovateľom a zamietnutia spôsobené izoláciou úložísk. Znova overte revíziu protokolu
na skutočnom vstupnom bode; lokálny test SDK nedokazuje správanie brány.

## Precvičenie

Vytvorte záznam o prijatí nasadenia do prípravného prostredia: revízia zdrojového kódu, digest
obrazu, nastavenia služby, vydavateľ overenia/cieľová skupina/rozsahy, rola databázy, limit replík
a pripojení, vykonané negatívne testy, dôkazy o obnove a osoba zodpovedná za návrat späť. Nasadenie neoznačujte za pripravené na produkčné použitie, kým
nebudú dokončené požadované
kontroly.

Overte si porozumenie: dodaný obraz komunikuje cez stdio a nemá poslucháča
HTTP. Samotný verejný vstupný bod z neho nemôže vytvoriť overený server MCP.

## Voliteľné: vykonajte rovnaké volanie na dvoch skutočných replikách

[Vykonajte rovnaké volanie na dvoch skutočných replikách](two-replicas/README.md) (45 – 60 min)
spustí dva samostatné serverové procesy za proxy serverom s cyklickým rozdeľovaním požiadaviek a jedným
zdieľaným úložiskom. Počas postupnosti reštartujete repliku, bezpečne zopakujete pokus pomocou
kľúča operácie, prenesiete jednu stopu W3C cez obe repliky a premeníte namerané
počty na vstupy pre výpočet nákladov. Šablóna Azure Container Apps je voliteľná a
má obmedzený rozpočet; hodnotené kontroly sa vykonávajú lokálne.

## Čo ste sa naučili

Balenie, poskytovanie cez sieť, overovanie a cloudová prevádzka sú odlišné
úlohy. [Predchádzajúce: integrácia s VS Code](../09-VS-Code/README.md) |
[Ďalej: monitorovanie](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->