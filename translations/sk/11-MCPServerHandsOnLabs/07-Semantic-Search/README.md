# Integrácia sémantického vyhľadávania

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Poskytovateľské [adaptéry poskytovateľa a úložiska](../../../../11-MCPServerHandsOnLabs/solution/retail.py) a
[príkaz na ingestiu](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sú spustiteľným zdrojom pre túto fázu.
Vyhraďte si 45–90 minút bez započítania prípravy a zriaďovania cloudových služieb. Dokončite
[vývoj nástrojov](../06-Tools/README.md). Živá ingestia a vyhľadávanie vyžadujú
databázu z laboratória 04 a voliteľnú konfiguráciu poskytovateľa z laboratória 03;
testy adaptérov nevyžadujú ani jednu z týchto služieb.

## Ciele vzdelávania

- Integrujte vektory reprezentujúce text pomocou Azure OpenAI v Microsoft Foundry.
- Použite kosínusovú podobnosť pgvector.
- Vytvorte vyhľadávanie produktov v prirodzenom jazyku.
- Kombinujte signály z fulltextu a vektorov.
- Merajte a optimalizujte vektorové dotazy.
- Generujte odporúčania na základe podobnosti produktov.

## Zachovajte kompatibilitu ingestie a vyhľadávania

Vektorová reprezentácia je číselné vyjadrenie, nie identifikátor dokumentu ani
oprávnenie. Porovnávajte iba vektory vytvorené s kompatibilnými nastaveniami
modelu/nasadenia a rozmermi. Táto ukážka požaduje 1536 rozmerov
a ukladá `vector(1536)`. Vyberte nasadenie, ktoré túto požiadavku podporuje;
kompatibilitu neodvodzujte z názvu nasadenia zvoleného používateľom.

Adaptér poskytovateľa aplikácie používa koncový bod prostriedku a
`/openai/v1/embeddings`. V požiadavke je `model` skutočný názov nasadenia.
Získava samostatný prístupový token Entra pre poskytovateľa a nepreposiela
token MCP. Pozrite si [oficiálnu príručku k vektorovým reprezentáciám](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Neexistuje náhradné riešenie s náhodnými vektormi ani vymysleným poradím výsledkov. Chyby HTTP sú
viditeľné chyby; nesprávne formátované, nekonečné, nulové alebo nesprávne dlhé vektory sa odmietnu.
Test s vloženým poskytovateľom overuje tvar odchádzajúcej požiadavky a odpovede,
no overenie skutočného nasadenia a identity si vyžaduje živé volanie s
príslušnými prihlasovacími údajmi.

## Generovanie vektorov produktov

Dokončite [nastavenie databázy](../04-Database/README.md) a
[konfiguráciu poskytovateľa](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Pred odoslaním externému poskytovateľovi si popisy prečítajte. Zahrnuté
záznamy sú syntetické; skutočné údaje z katalógu/zákaznícke údaje môžu podliehať ďalším
požiadavkám na umiestnenie údajov a dôvernosť.

Zadajte `INGEST_DATABASE_URL` iba procesu ingestie operátora pomocou
samostatného obmedzeného prihlasovacieho účtu, ktorý dedí oprávnenia `mcp_ingest` z laboratória 04. Môže čítať
popisy produktov a vkladať alebo aktualizovať vektorové reprezentácie v rámci zásad obmedzených na obchod, nie
upravovať údaje o predaji ani zákazníkoch. Tento účet je oddelený od prihlasovacieho účtu aplikácie za behu. Proces ingestie
nedostáva ľubovoľný text od volajúceho MCP a nie je sprístupnený ako nástroj.

V adresári `solution`, spustite:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Zadajte tiež `DATABASE_URL` a `ALLOWED_STORES` podľa pokynov v časti
[nastavenie riešenia](../solution/README.md#run-against-real-dependencies), ako aj
nastavenia poskytovateľa z laboratória 03. Program ingestie nezobrazí správu o úspechu:
bežné ukončenie znamená, že proces skončil; v prípade zlyhania sa vypíše chyba. Potom z terminálu odstráňte
DSN ingestie pomocou `Remove-Item Env:INGEST_DATABASE_URL`.

Proces ingestie obmedzuje každú transakciu na konkrétny obchod, volá skutočného poskytovateľa mimo
transakcie a následne odovzdáva vrátený vektor ako hodnotu SQL. Počas čakania na externú požiadavku na vytvorenie vektorovej reprezentácie
nenecháva otvorenú databázovú transakciu.
Opätovné spustenie aktualizuje existujúce `(store_id, product_id)` vektorové reprezentácie.

Malé laboratórne cvičenie používa jedno nakonfigurované nasadenie a nemá vyrovnávaciu pamäť vektorových reprezentácií. Pri migrácii
modelu znova vytvorte korpus vektorov v tabuľke s verziou,/indexe a
atomicky prepnite dotazy; nemiešajte staré a/nové vektory. Kľúč produkčnej vyrovnávacej pamäte
musí obsahovať nájomcu,/klasifikáciu údajov, verziu modelu, rozmery a
normalizovaný text, pričom veľkosť musí byť obmedzená a položky musia mať nastavené uplynutie platnosti a zneplatňovanie.

## Porovnanie sémantického a hybridného vyhľadávania

Zavolajte `search_products` prostredníctvom kompatibilného hostiteľa, napríklad voliteľného nastavenia
[VS Code](../09-VS-Code/README.md), pomocou:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Toto je objekt argumentov nástroja. Nástroj skontroluje oprávnenie **pred**
volaním poskytovateľa, takže zamietnuté obchody nespotrebujú prácu poskytovateľa ani
čítanie z databázy. Dodaná `client.py` ukazuje `sales_summary` iba;
táto ukážka vyhľadávanie nevykoná. Ak nemáte kompatibilného hostiteľa, použite offline
testy poskytovateľa a protokolu; nevykonávajú živé vyhľadávanie.

Sémantický režim zoraďuje podľa `1 - cosine_distance`. Hybridný režim kombinuje toto skóre
s poradím podľa fulltextového vyhľadávania PostgreSQL s výslovne uvedenými ukážkovými váhami 0,7 a 0,3.
Tieto skóre nie sú kalibrovanými pravdepodobnosťami relevantnosti a váhy nie sú
optimom podloženým dôkazmi. Deterministické rozhodovanie rovnakých skóre podľa ID produktu stabilizuje
poradie.

Pevne daný hybridný dotaz uprednostňuje zrozumiteľnosť a presné vyhodnotenie na malej množine údajov.
Netvrdí, že efektívne získava kandidátov pomocou HNSW. Pri väčšom množstve údajov porovnajte
množiny kandidátov filtrované podľa nájomcu, fúziu recipročného poradia a presné základné
porovnania pred zmenou správania vyhľadávania. Fúzia recipročného poradia kombinuje poradia
pomocou pozície každej položky v zoznamoch; úplnosť meria, koľko relevantných
položiek vyhľadávanie nájde. Úplnosť vyhodnocujte po filtrovaní pomocou RLS.

## Odporúčanie súvisiacich produktov

`recommend_products(store_id, product_id, limit)` načíta vektor reprezentujúci východiskový produkt
v kontexte toho istého obchodu, vyhľadá podobné produkty a vylúči východiskový produkt.
ID produktu z iného obchodu neobíde RLS ani kontrolu obchodu v aplikácii.
Chýbajúce vektorové reprezentácie sa výslovne označia ako chyby.

Vyhľadávanie vráti ID zdrojových produktov, názvy, popisy a podobnosť. Hostiteľ
môže tieto údaje použiť ako kontext generovania rozšíreného vyhľadávaním s citáciami
a oddelením pokynov od/údajov. Táto ukážka nevymýšľa nasadenie chatovacieho modelu
ani potichu neposiela výsledky vyhľadávania druhému poskytovateľovi.

## Precvičenie

Pripravte malú množinu na hodnotenie relevantnosti: text dotazu, oprávnený obchod, očakávané produkty
a zámerne nerelevantné položky. Pri pevne stanovenom limite porovnajte úplnosť sémantického a hybridného vyhľadávania,
latenciu a náklady na poskytovateľa. Zahrňte prázdne výsledky a obchod bez
vektorov. Nikdy netvrďte, že tieto merania pochádzajú z falošných odpovedí poskytovateľa.

Najprv spustite testy adaptéra poskytovateľa z `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testy by sa mali dokončiť bez zlyhaní; používajú vloženého poskytovateľa.
Po živej ingestii overte počet vektorov,/rozmery v jednotlivých obchodoch a spustite vyhľadávanie
pomocou roly aplikácie za behu. Zaznamenajte skutočný/model/verziu nasadenia a dátumy spolu s
vašimi meraniami.

Overte si porozumenie: ak zlyhá vytváranie vektorových reprezentácií u poskytovateľa, vyhľadávanie vráti
chybu, nie vymyslené výsledky. Živé porovnanie relevantnosti si vyžaduje
skutočné vektory vytvorené s kompatibilným modelom a nastaveniami rozmerov.

## Čo ste sa naučili

Užitočné vyhľadávanie si vyžaduje kompatibilné vektory, izoláciu nájomcov a meranie
relevantnosti. [Predchádzajúce: vývoj nástrojov](../06-Tools/README.md) |
[Nasledujúce: testovanie a ladenie](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->