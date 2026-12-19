# Integrace sémantického vyhledávání

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Poskytovatel [adaptéry poskytovatele a úložiště](../../../../11-MCPServerHandsOnLabs/solution/retail.py) a
[příkaz pro ingestování](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) jsou spustitelným zdrojem pro tuto část.
Vyhraďte si 45–90 minut bez započítání instalace a zřizování cloudových prostředků. Dokončete
[vývoj nástrojů](../06-Tools/README.md). Živé ingestování a vyhledávání vyžadují
databázi z laboratoře 04 a volitelnou konfiguraci poskytovatele z laboratoře 03;
testy adaptérů nevyžadují ani jednu z těchto služeb.

## Cíle výuky

- Integrujte embeddingy Azure OpenAI v Microsoft Foundry.
- Použijte kosinovou podobnost pgvector.
- Vytvořte vyhledávání produktů v přirozeném jazyce.
- Kombinujte signály fulltextového a vektorového vyhledávání.
- Měřte a optimalizujte vektorové dotazy.
- Generujte doporučení na základě podobnosti produktů.

## Zachovejte kompatibilitu ingestování a načítání

Embedding je číselná reprezentace, nikoli identifikátor dokumentu ani
oprávnění. Vektory porovnávejte pouze tehdy, byly-li vytvořeny pomocí kompatibilních
modelu/a nastavení nasazení a dimenzí. Tento příklad požaduje 1536 dimenzí
a ukládá `vector(1536)`. Vyberte nasazení, které tento požadavek podporuje;
kompatibilitu neodvozujte z uživatelem zvoleného názvu nasazení.

Adaptér poskytovatele aplikace používá koncový bod prostředku a
`/openai/v1/embeddings`. Hodnota požadavku `model` je skutečný název nasazení.
Získá samostatný přístupový token Entra pro poskytovatele a nepředává dál
token MCP. Viz [oficiální průvodce embeddingy](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Neexistuje žádná náhradní možnost, která by používala náhodné vektory nebo vymyšlené pořadí. Chyby HTTP se
zobrazují; chybně formátované, nekonečné, nulové nebo nesprávně dlouhé vektory se odmítají.
Test s vloženým poskytovatelem ověřuje tvar odchozího požadavku a odpovědi,
ověření skutečného nasazení a identity však vyžaduje živé volání s
odpovídajícími přihlašovacími údaji.

## Generování vektorů produktů

Dokončete [nastavení databáze](../04-Database/README.md) a
[konfiguraci poskytovatele](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Než popisy odešlete jakémukoli externímu poskytovateli, zkontrolujte je. Zahrnuté
záznamy jsou syntetické; skutečná data katalogu/nebo zákazníků mohou podléhat dalším
požadavkům na umístění dat a důvěrnost.

Předejte `INGEST_DATABASE_URL` pouze procesu ingestování, který provozuje správce, a použijte k tomu
samostatné omezené přihlášení, které dědí oprávnění `mcp_ingest` z laboratoře 04. Může číst
popisy produktů a přidávat či aktualizovat embeddingy v rámci zásad omezených na obchod, nikoli
upravovat údaje o prodeji nebo zákaznících. Toto přihlášení je oddělené od přihlášení za běhu. Proces ingestování
nepřijímá libovolný text od volajícího MCP a není zpřístupněn jako nástroj.

V adresáři `solution`, spusťte:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Předejte také `DATABASE_URL` a `ALLOWED_STORES` podle pokynů v části
[nastavení řešení](../solution/README.md#run-against-real-dependencies), a
nastavení poskytovatele z laboratoře 03. Program pro ingestování nezobrazuje oznámení o úspěchu:
běžné ukončení znamená, že úloha skončila; při chybě se vypíše chybová zpráva. Poté z terminálu odstraňte
DSN pro ingestování pomocí `Remove-Item Env:INGEST_DATABASE_URL`.

Proces ingestování omezuje každou transakci na konkrétní obchod, volá skutečného poskytovatele mimo
transakci a následně předává vrácený vektor jako hodnotu SQL. Během čekání na externí požadavek na vytvoření embeddingu
nedrží otevřenou databázovou transakci.
Opakované spuštění aktualizuje stávající `(store_id, product_id)` embeddingy.

Malá laboratorní úloha používá jedno nakonfigurované nasazení a žádnou mezipaměť embeddingů. Při migraci
modelu znovu sestavte korpus vektorů ve verzované tabulce/nebo indexu a
dotazy přepněte atomicky; nemíchejte staré/a nové vektory. Klíč mezipaměti pro produkční prostředí
musí zahrnovat tenanta/klasifikaci dat, verzi modelu, dimenze a
normalizovaný text; mezipaměť musí mít omezenou velikost, dobu platnosti a mechanismus zneplatnění.

## Porovnání sémantického a hybridního načítání

Zavolejte `search_products` prostřednictvím kompatibilního hostitele, například volitelného
[nastavení VS Code](../09-VS-Code/README.md), pomocí:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Jde o objekt argumentů nástroje. Nástroj kontroluje autorizaci **před**
voláním poskytovatele, takže požadavky na nepovolené obchody nespotřebují prostředky poskytovatele ani
nevyvolají čtení z databáze. Dodaný `client.py` ukazuje `sales_summary` pouze;
toto vyhledávání nespouští. Nemáte-li kompatibilního hostitele, použijte místo toho offline
testy poskytovatele a protokolu; neověřují živé vyhledávání.

Sémantický režim řadí výsledky podle `1 - cosine_distance`. Hybridní režim kombinuje toto skóre
s hodnocením fulltextového vyhledávání PostgreSQL pomocí výslovně nastavených vah 0,7 a 0,3.
Tato skóre nejsou kalibrovanými pravděpodobnostmi relevance a váhy nejsou
optimem podloženým důkazy. Deterministické rozhodování podle ID produktu stabilizuje
pořadí výsledků při shodném skóre.

Pevně stanovený hybridní dotaz upřednostňuje srozumitelnost a přesné vyhodnocení na malé datové sadě.
Netvrdí, že efektivně načítá kandidáty pomocí HNSW. U větších dat porovnejte
množiny kandidátů filtrované podle tenanta, fúzi reciprokých pořadí a přesné referenční výsledky
a teprve potom měňte chování načítání. Fúze reciprokých pořadí kombinuje pořadí
podle pozice každé položky v seznamech; úplnost vyhledávání měří, kolik relevantních
položek vyhledávání najde. Úplnost vyhodnocujte až po filtrování pomocí RLS.

## Doporučování souvisejících produktů

`recommend_products(store_id, product_id, limit)` načte vektor výchozího produktu
ve stejném kontextu obchodu, vyhledá podobné produkty a vynechá výchozí produkt.
ID produktu z jiného obchodu neobejde RLS ani kontrolu obchodu v aplikaci.
Chybějící embeddingy vedou k výslovné chybě.

Vyhledávání vrací ID zdrojových produktů, názvy, popisy a míru podobnosti. Hostitel
může tato fakta použít jako kontext pro generování rozšířené načítáním, s citacemi
a oddělením instrukcí/od dat. Tento příklad nevymýšlí nasazení chatovacího modelu
ani tiše neposílá výsledky vyhledávání druhému poskytovateli.

## Procvičení

Připravte malou sadu pro hodnocení relevance: text dotazu, autorizovaný obchod, očekávané produkty
a záměrně nerelevantní položky. Porovnejte úplnost sémantického a hybridního vyhledávání při
pevně stanoveném limitu, latenci a nákladech na poskytovatele. Zahrňte prázdné výsledky i obchod bez
vektorů. Tato měření nikdy neprezentujte jako naměřená na základě napodobených odpovědí poskytovatele.

Nejprve spusťte testy adaptéru poskytovatele z `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testy by měly proběhnout bez chyb; používají vloženého poskytovatele.
Po živém ingestování ověřte počet vektorů/a dimenze v každém obchodě a spusťte vyhledávání
s použitím role za běhu. Zaznamenejte skutečný model/nasazení/a verzi i data spolu s
naměřenými hodnotami.

Ověřte si porozumění: pokud embeddingy poskytovatele selžou, vyhledávání vrátí
chybu, nikoli smyšlené výsledky. Živé porovnání relevance vyžaduje
skutečné vektory vytvořené pomocí kompatibilního modelu a nastavení dimenzí.

## Co jste se naučili

Užitečné načítání vyžaduje kompatibilní vektory, izolaci tenantů a změřenou
relevanci. [Předchozí: vývoj nástrojů](../06-Tools/README.md) |
[Další: testování a ladění](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->