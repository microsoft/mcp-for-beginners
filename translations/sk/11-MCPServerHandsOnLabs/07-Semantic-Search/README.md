# Integrácia sémantického vyhľadávania

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Poskytovateľské [a repozitárové adaptéry](../../../../11-MCPServerHandsOnLabs/solution/retail.py) a
[príkaz na ingestovanie](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sú spustiteľným zdrojom pre túto fázu.
Vyhraďte si 45–90 minút bez času na nastavenie a zriadenie cloudových služieb. Dokončite
[vývoj nástrojov](../06-Tools/README.md). Živé ingestovanie a vyhľadávanie vyžadujú
databázu z laboratória 04 a voliteľnú konfiguráciu poskytovateľa z laboratória 03;
testy adaptérov nevyžadujú ani jednu z týchto služieb.

## Ciele vzdelávania

- Integrujte vkladania Azure OpenAI v Microsoft Foundry.
- Použite kosínusovú podobnosť pgvector.
- Vytvorte vyhľadávanie produktov v prirodzenom jazyku.
- Kombinujte signály fulltextového a vektorového vyhľadávania.
- Merajte a optimalizujte vektorové dotazy.
- Generujte odporúčania na základe podobnosti produktov.

## Zachovajte kompatibilitu ingestovania a vyhľadávania

Vektorové vloženie (embedding) je číselná reprezentácia, nie identifikátor dokumentu ani
oprávnenie. Porovnávajte vektory iba vtedy, ak boli vytvorené pomocou kompatibilných
modelu/a nastavení nasadenia a dimenzií. Táto ukážka požaduje 1536 dimenzií
a ukladá `vector(1536)`. Vyberte nasadenie, ktoré túto požiadavku podporuje;
nepredpokladajte kompatibilitu na základe názvu nasadenia, ktorý si zvolil používateľ.

Adaptér poskytovateľa v aplikácii používa koncový bod zdroja spolu s
`/openai/v1/embeddings`. Názov nasadenia v požiadavke `model` je skutočný názov nasadenia.
Získa samostatný prístupový token Entra pre poskytovateľa a nepreposiela
token MCP. Pozrite si [oficiálnu príručku k vkladaniam](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Neexistuje náhradné riešenie s náhodnými vektormi ani vymyslenými hodnoteniami. Chyby HTTP sa
zobrazujú ako chyby; chybné, nekonečné, nulové alebo nesprávne dlhé vektory sa odmietnu.
Test s vloženým poskytovateľom overuje odchádzajúcu požiadavku a tvar odpovede,
no kontrola skutočného nasadenia a identity si vyžaduje živé volanie s
príslušnými povereniami.

## Generovanie vektorov produktov

Dokončite [nastavenie databázy](../04-Database/README.md) a
[konfiguráciu poskytovateľa](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Pred odoslaním externému poskytovateľovi si prečítajte opisy. Záznamy
v tejto ukážke sú syntetické; skutočné údaje z katalógu/a zákaznícke údaje môžu podliehať ďalším požiadavkám na
umiestnenie údajov a dôvernosť.

Poskytnite `INGEST_DATABASE_URL` iba operátorovmu procesu ingestovania pomocou
samostatného obmedzeného prihlásenia, ktoré dedí oprávnenia `mcp_ingest` z laboratória 04. Môže čítať
opisy produktov a vkladať vektory pomocou politík obmedzených na konkrétny obchod, ale nemôže
meniť údaje o predaji ani zákazníkoch. Toto prihlásenie sa líši od prihlasovacích údajov za behu. Ingestovanie
nedostáva ľubovoľný text od volajúceho MCP a nie je sprístupnené ako nástroj.

V adresári `solution`spustite:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Poskytnite aj `DATABASE_URL` a `ALLOWED_STORES` podľa pokynov v časti
[nastavenie riešenia](../solution/README.md#run-against-real-dependencies), a
nastavenia poskytovateľa z laboratória 03. Program na ingestovanie nezobrazuje hlásenie o úspechu:
bežné ukončenie znamená, že proces sa dokončil; pri zlyhaní sa vypíše chyba. Potom z terminálu odstráňte
DSN na ingestovanie pomocou `Remove-Item Env:INGEST_DATABASE_URL`.

Ingestovanie obmedzuje každú transakciu na konkrétny obchod, volá skutočného poskytovateľa mimo
transakcie a potom naviaže vrátený vektor ako hodnotu SQL. Počas čakania na externú požiadavku na vytvorenie vektora
neponecháva otvorenú databázovú transakciu.
Opätovné spustenie aktualizuje existujúce `(store_id, product_id)` vektory.

V tomto malom laboratórnom cvičení sa používa jedno nakonfigurované nasadenie a žiadna vyrovnávacia pamäť vkladania. Pri migrácii
modelu znova vytvorte korpus vektorov v tabuľke s verziou,/index
a/prepnite dotazy atómovo; nemiešajte staré a
nové vektory. Kľúč vyrovnávacej pamäte v produkčnom prostredí/musí zahŕňať nájomníka, klasifikáciu údajov, verziu modelu, dimenzie a
normalizovaný text, s obmedzenou veľkosťou, časom platnosti a možnosťou zneplatnenia.

## Porovnanie sémantického a hybridného vyhľadávania

Zavolajte `search_products` prostredníctvom kompatibilného hostiteľa, napríklad voliteľného nastavenia
[VS Code](../09-VS-Code/README.md), s použitím:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Toto je objekt argumentov nástroja. Nástroj overí oprávnenie **pred**
volaním poskytovateľa, takže zamietnuté obchody nevyužívajú služby poskytovateľa ani
čítania z databázy. Dodaný `client.py` predvádza `sales_summary` iba;
toto vyhľadávanie sa nevykonáva. Ak nemáte kompatibilného hostiteľa, použite radšej offline
testy poskytovateľa a protokolu; neoverujú živé vyhľadávanie.

Sémantický režim zoraďuje podľa `1 - cosine_distance`. Hybridný režim kombinuje toto skóre
s hodnotením fulltextového vyhľadávania PostgreSQL pomocou výslovne zadaných váh v ukážke 0,7 a 0,3.
Tieto skóre nie sú kalibrované pravdepodobnosti relevancie a váhy nie sú
optimálne na základe dôkazov. Deterministické rozhodovanie podľa ID produktu stabilizuje
poradie pri rovnakom skóre.

Pevne nastavený hybridný dotaz uprednostňuje zrozumiteľnosť a presné vyhodnotenie malej množiny údajov.
Netvrdí, že efektívne získava kandidátov pomocou HNSW. Pri väčšom množstve údajov porovnajte
množiny kandidátov filtrované podľa nájomníka, fúziu recipročných poradí a presné základné hodnoty
pred zmenou správania vyhľadávania. Fúzia recipročných poradí kombinuje poradia
podľa pozície každej položky v zoznamoch; úplnosť vyhľadávania meria, koľko relevantných
položiek vyhľadávanie nájde. Úplnosť vyhodnocujte až po filtrovaní pomocou RLS.

## Odporúčanie súvisiacich produktov

`recommend_products(store_id, product_id, limit)` načíta vektor východiskového produktu
v kontexte toho istého obchodu, vyhľadá podobné produkty a východiskový produkt vylúči.
ID produktu z iného obchodu neobíde RLS ani kontrolu obchodu v aplikácii.
Chýbajúce vektory sa oznamujú ako explicitné chyby.

Vyhľadávanie vracia ID zdrojových produktov, názvy, opisy a podobnosť. Hostiteľ
môže tieto fakty použiť ako kontext na generovanie podporené vyhľadanými informáciami, s citáciami
a oddelením pokynov/od údajov. Táto ukážka nevymýšľa nasadenie chatovacieho modelu
ani potichu neposiela výsledky vyhľadávania druhému poskytovateľovi.

## Precvičenie

Pripravte malú množinu na posúdenie relevancie: text dotazu, oprávnený obchod, očakávané produkty
a zámerne nerelevantné položky. Porovnajte úplnosť sémantického a hybridného vyhľadávania pri
pevne stanovenej hranici výsledkov, latenciu a náklady na poskytovateľa. Zahrňte prázdne výsledky a obchod bez
vektorov. Nikdy neuvádzajte merania založené na simulovaných odpovediach poskytovateľa.

Najprv spustite testy adaptéra poskytovateľa z `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testy by sa mali dokončiť bez zlyhaní; používajú vloženého poskytovateľa.
Po živom ingestovaní overte počet vektorov/a dimenzie pre každý obchod a spustite vyhľadávanie
pomocou roly za behu. Skutočný model/nasadenia/a verziu a dátumy zaznamenajte spolu s
vašimi meraniami.

Overte si, čo ste sa naučili: ak vkladania poskytovateľa zlyhajú, vyhľadávanie vráti
chybu, nie vymyslené výsledky. Živé porovnanie relevancie vyžaduje
skutočné vektory vytvorené pomocou kompatibilných nastavení modelu a dimenzií.

## Čo ste sa naučili

Užitočné vyhľadávanie si vyžaduje kompatibilné vektory, izoláciu nájomníkov a meranie
relevancie. [Predchádzajúce: vývoj nástrojov](../06-Tools/README.md) |
[Nasledujúce: testovanie a ladenie](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->