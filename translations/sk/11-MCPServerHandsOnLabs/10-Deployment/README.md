# Stratégie nasadenia

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Táto fáza zabalí [zdieľanú lokálnu aplikáciu](../solution/README.md)a potom
definuje samostatné cvičenie na overenie vzdialeného nasadenia.
Vyhraďte si 45–90 minút bez započítania inštalácie a prípravy zdrojov. Najprv si prečítajte
[testovanie](../08-Testing/README.md) Vytvorenie voliteľného obrazu vyžaduje
Docker; prístup k skutočnej databáze vyžaduje laboratórne cvičenie 04. Vzdialené nasadenie je návrhové
cvičenie, ktoré si vyžaduje ďalšiu implementáciu a schválené zdroje Azure.

## Ciele vzdelávania

- Zabaľte server pomocou viacstupňového zostavenia kontajnera.
- Naplánujte nasadenie v Azure Container Apps so zabezpečenou sieťou.
- Nakonfigurujte dostupnosť a obnovu PostgreSQL.
- Navrhnite kanály nasadenia a brány na povýšenie verzie.
- Škálujte podľa nameraných limitov zdrojov.
- Monitorujte nasadenia a precvičte si návrat k predchádzajúcej verzii.

## Zabaľte aplikáciu stdio

Prečítajte si súbor [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) a
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Zostavenie používa CPython 3.13.17,
inštaluje pripnuté priame závislosti do virtuálneho prostredia vo fáze zostavenia
a do výsledného obrazu s neprivilegovaným používateľom kopíruje iba zdrojový kód potrebný za behu. Vynecháva `.env`,
testovacie súbory, vyrovnávacie pamäte a lokálne virtuálne prostredie.

Spustite `solution`, na počítači, na ktorom ste sa rozhodli nainštalovať Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Druhý príkaz spustí proces stdio, ktorý čaká na klienta MCP. Nezverejňuje
port ani nevytvára službu HTTP. Nechajte ho spustiť kompatibilným hostiteľom
`docker run --rm --interactive` so sprístupnenými premennými prostredia alebo mu posielajte požiadavky
prostredníctvom testovacieho klienta. Nepoužívajte pseudo-TTY, pretože môže poškodiť rámcovanie stdio.

Cesta k databáze musí byť dostupná **z kontajnera**; kontajner
`localhost` nie je poslucháčom PostgreSQL na hostiteľovi. Používajte schválené súkromné
pripojenie a správnu konfiguráciu TLS. Nevystavujte zdieľanú databázu na
všetkých rozhraniach len preto, aby sa príklad mohol pripojiť.

Nástroje na kontrolu/schémy/sales nepotrebujú poverenia poskytovateľa. Vyhľadávanie v kontajneri
navyše vyžaduje schválené neinteraktívne poverenie Entra alebo
spravovanú identitu na vhodnom hostiteľovi. Prihlásenie vývojára do Azure CLI na hostiteľskom systéme
sa automaticky neprejaví v obraze. Nikdy nevkladajte poverenia do vrstiev.

Zostavte, spustite a skontrolujte kontajner vo svojom prostredí. Syntakticky platný
Dockerfile nedokazuje, že základný obraz, binárne wheels ani sieť kontajnera
budú fungovať na každej platforme.

## Navrhnite vzdialené nasadenie v Container Apps

Azure Container Apps očakáva pracovnú záťaž s poslucháčom/pre vstupnú komunikáciu; proces stdio
nie je sieťový server. Nenasadzujte tento obraz za verejnú vstupnú bránu a
neoznačujte ho za funkčný koncový bod MCP. **Vstupná brána** je cesta, ktorou sieťové
požiadavky vstupujú do služby; **poslucháč** prijíma tieto požiadavky na porte.

V rámci cvičenia s rozšírením pre vzdialené nasadenie najprv implementujte a otestujte
[autorizačnú hranicu HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Použite aktuálnu bezstavovú aplikáciu Streamable HTTP z oficiálnej SDK s identitou
priradenou ku konkrétnej požiadavke. Ponechajte autorizačné metadáta verejné, ako sa vyžaduje, a chráňte trasy nástrojov.
Overte Host/a Origin na príslušnej vrstve. Na prenos oprávnení nepoužívajte priradenie
pripojenia k inštancii, súbor cookie relácie ani globálnu premennú inštancie s identifikátorom nájomníka.

Pomocou schválených nástrojov Azure a skontrolovanej šablóny infraštruktúry:

1. Vyberte zamýšľané predplatné/skupinu prostriedkov, oblasť, súkromnú sieť,
   register a rozpočet. Pred vytvorením prostriedkov skontrolujte navrhované zmeny.
1. Zostavte/a skontrolujte obraz pre rozšírenie s overením HTTP; zaznamenajte jeho nemenný
   digest, rozlíšenie závislostí, revíziu zdrojového kódu a dôkazy o protokole.
1. Zriaďte PostgreSQL Flexible Server so súkromným pripojením a TLS,
   povoľte schválenú verziu rozšírenia pgvector a oddeľte identity na zriaďovanie,
   na príjem dát a na prístup iba na čítanie za behu.
1. Nakonfigurujte spravovanú identitu na prístup k Azure OpenAI a odkazy na tajomstvá pre
   všetky zostávajúce poverenia. Neuchovávajte pripájacie reťazce v správe zdrojového kódu.
1. Nakonfigurujte poslucháča Container Apps/cieľový port, explicitné pravidlá vstupnej komunikácie,
   časové limity požiadaviek, limity zdrojov a metadáta autorizačného servera.
1. Nasaďte do obmedzeného prípravného prostredia a vykonajte testy protokolu, tokenov,
   Origin/Host, izolácie nájomníkov, zrušenia a zlyhania závislostí.
1. Povýšte verziu až po úspešnom absolvovaní týchto kontrol; predchádzajúci obraz/a konfiguráciu
   si ponechajte na návrat k predchádzajúcej verzii. Nepoužívané prostriedky cvičenia odstráňte schváleným postupom.

Ide o úlohy vykonávané s vedením operátora, nie o príkazy na zriaďovanie, ktoré sa vykonali, ani o
infraštruktúrnu šablónu pripravenú na produkčné použitie. Predvolené testy laboratórneho cvičenia nevytvárajú
žiadny prostriedok Azure ani spoplatnené nasadenie.

## Obmedzte škálovanie a zaistite dostupnosť

Celkový potenciálny počet pripojení vypočítajte ako **počet replík vynásobený maximálnou veľkosťou fondu**,
a ponechajte rezervu na správu, migrácie a príjem dát. Škálujte podľa
nameraného súbežného zaťaženia, čakania na pripojenie z fondu, latencie a kvóty poskytovateľa, nie iba
podľa počtu jadier procesora. Po obmedzení požiadaviek poskytovateľom alebo zlyhaní databázy zabráňte nárazom opakovaných pokusov.

Povoľte vysokú dostupnosť PostgreSQL vyžadovanú organizáciou (HA),
obnovu k určitému bodu v čase,
okno údržby a uchovávanie záloh. Otestujte obnovu a prepnutie na zálohu
v skutočnej úrovni služby; vysoká dostupnosť nezaručuje správne fungovanie aplikácie.
Transakcie aplikácie určené iba na čítanie stále vyžadujú bezpečné pravidlá
opakovania a zrušenia.

## Definujte kanál nasadenia

Pomocou CI nainštalujte/závislosti, otestujte aplikáciu, analyzujte konfiguráciu SQL,/zostavte a skontrolujte
obraz a publikujte nemenný artefakt. Nasadenie ponechajte v chránenej fáze
s výslovným schválením prostredia, obmedzenou identitou a kritériami návratu k predchádzajúcej verzii.
Neposkytujte chránené tajomstvá úlohám, ktoré spúšťajú nedôveryhodný kód.

Po nasadení monitorujte mieru chýb nástrojov, latenciu p95, čakanie na pripojenie z fondu databázy,
obmedzovanie požiadaviek poskytovateľom a zamietnutia z dôvodu izolácie úložísk. Znova overte revíziu protokolu
priamo na vstupnej bráne; lokálny test SDK nedokazuje správanie brány.

## Precvičte si

Vytvorte záznam o akceptácii nasadenia v prípravnom prostredí: revíziu zdrojového kódu, digest
obrazu, nastavenia služby, vydavateľa overenia/cieľovú skupinu/rozsahy, rolu databázy, limity replík
a pripojení, vykonané negatívne testy, dôkazy o obnove a vlastníka postupu návratu
k predchádzajúcej verzii. Nasadenie neoznačujte za pripravené na produkčné použitie, kým
nebudú vykonané všetky požadované kontroly.

Overte si svoje porozumenie: dodaný obraz komunikuje cez stdio a nemá poslucháča
HTTP. Samotná verejná vstupná brána z neho nedokáže vytvoriť overený server MCP.

## Voliteľné: vykonajte rovnaké volanie na dvoch skutočných replikách

[Vykonajte rovnaké volanie na dvoch skutočných replikách](two-replicas/README.md) (45 – 60 minút)
spustí dva samostatné procesy servera za proxy serverom s cyklickým rozdeľovaním požiadaviek a jedným
zdieľaným úložiskom. Počas sekvencie reštartujete repliku, bezpečne zopakujete požiadavku pomocou
kľúča operácie, sledujete jednu stopu W3C naprieč oboma replikami a namerané
počty použijete ako vstupy na výpočet nákladov. Šablóna Azure Container Apps je voliteľná a
má stanovený rozpočtový limit; hodnotené kontroly sa vykonávajú lokálne.

## Čo ste sa naučili

Balenie, obsluha sieťových požiadaviek, overovanie a cloudové operácie sú odlišné
úlohy. [Predchádzajúce: integrácia s VS Code](../09-VS-Code/README.md) |
[Ďalej: monitorovanie](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->