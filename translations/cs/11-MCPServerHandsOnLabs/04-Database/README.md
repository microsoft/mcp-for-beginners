# Návrh databáze a schématu

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelně Inspector **2.18.0**.
SQL v této lekci slouží k nastavení databáze, nejde o samostatný server MCP.
Vyhraďte si 45–90 minut, bez instalace a přípravy prostředí. Dokončete
[nastavení](../03-Setup/README.md); praktické cvičení navíc vyžaduje
dočasnou instalaci PostgreSQL, pgvector `psql`a účet pro přípravu prostředí.

## Cíle výuky

- Navrhnout schéma maloobchodního systému s více tenanty.
- Používat PostgreSQL s pgvector.
- Nakonfigurovat RLS pro izolaci dat.
- Generovat syntetická testovací data.
- Optimalizovat maloobchodní dotazy na základě naměřených plánů.
- Implementovat a ověřit postupy zálohování/a obnovy.

## Vytvořte ucelený model maloobchodního systému

Než použijete [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) přečtěte si ho celý od začátku do konce.
Vytváří šest tabulek s klíči tenantů:

| Tabulka | Účel | Důležitá relace |
| --- | --- | --- |
| `stores` | Registr tenantů | `store_id` primární klíč |
| `products` | Katalog, ceny a zásoby | `(store_id, product_id)` |
| `customers` | Syntetické záznamy zákazníků | `(store_id, customer_id)` |
| `sales` | Nákupy zákazníků s datem | Složený cizí klíč zákazníka |
| `sale_items` | Množství a cena produktu v okamžiku prodeje | Složené cizí klíče pro prodej a produkt |
| `product_embeddings` | Vektory pro vyhledávání | Složený cizí klíč produktu |

Cena v okamžiku prodeje patří k položce prodeje, takže pozdější změny cen v katalogu nepřepisují
historické tržby. Číselná omezení brání záporným cenám, záporným hodnotám
zásob a nekladným množstvím prodaného zboží. Složené klíče zabraňují odkazům mezi obchody,
i když obchody používají stejné číselné identifikátory produktů/a zákazníků.

U všech šesti tabulek je povoleno a vynuceno RLS. Politika SELECT porovnává `store_id`
s transakčně lokálním nastavením a nevrátí žádné řádky, pokud toto nastavení chybí
nebo je/prázdné. Roli `mcp_reader` je uděleno pouze oprávnění SELECT.

## Připravte dočasnou testovací databázi

Použijte izolovanou instalaci PostgreSQL, ve které je k dispozici pgvector, a
naslouchající službu chráněnou heslem, omezenou na loopback, nebo schválenou privátní službu. Nepovolujte
ověřování trust, nevystavujte sdílený hostitel a znovu nepoužívejte produkční databázi.

Jako správce vytvořte **novou prázdnou vyhrazenou databázi** pomocí schválených
nástrojů pro práci s databází. Pokud máte nainstalované nástroje `createdb` PostgreSQL `psql` a
nejprve vyberte zamýšlený hostitel a uživatele pro přípravu prostředí pomocí
chráněné konfigurace libpq. Účet pro přípravu prostředí potřebuje oprávnění
vytvářet databáze, role a rozšíření. Ve sdíleném clusteru nejprve ověřte, zda
názvy rolí `mcp_reader` nejsou `mcp_ingest` již používány: role jsou
platné v celém clusteru.

Následující příkazy spusťte z `solution`. Místo vložení hesla přímo do příkazu použijte výzvu k zadání hesla nebo chráněný
soubor s přihlašovacími údaji:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` při úspěchu obvykle nic nevypíše; každý `psql` příkaz končí znakem
`COMMIT`. Pokud některý příkaz selže, zastavte se. Soubory vytvářejí objekty; nemažou
existující databáze ani potichu nepřepisují předchozí testovací prostředí. Seed vyžaduje
superuživatele pro přípravu prostředí, protože vynucené RLS platí i pro běžné vlastníky.

V tomto vyhrazeném clusteru vytvořte přihlašovací roli, která není vlastníkem a dědí
`mcp_reader`. Použijte interaktivní výzvu k zadání hesla, nevkládejte heslo do SQL, které bude commitnuto:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

V psql spusťte `\password zava_app`, poté podle potřeby udělte oprávnění CONNECT k vyhrazené testovací
databázi v souladu se zásadami přístupu k databázi. Roli pro přípravu prostředí a roli
pro ingestování dat držte odděleně od `zava_app`. Ověřte, že běhové přihlášení nemůže
vytvářet objekty v `public` ani v `retail`; pokud výchozí nastavení clusteru stále uděluje oprávnění k vytváření objektů ve schématu public, odeberte je
.

Pro fázi vytváření embeddingů vytvořte **jiné** přihlášení, které dědí `mcp_ingest`
, a interaktivně nastavte jeho heslo:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schéma této skupině uděluje přístup pro čtení a také INSERT/a UPDATE, pouze pro embeddingy,
s politikami zápisu omezenými na obchod. Neuděluje oprávnění k zápisu do prodejů/ani zákazníků ani
členství v této skupině běhovému přihlášení. Toto přihlášení používejte pouze pro `INGEST_DATABASE_URL`.

Soubor seed obsahuje dva obchody, tři produkty, syntetické zákazníky a
prodeje se známými součty. Neobsahuje **vymyšlené embeddingy**. Spusťte jej jako
vyhrazený superuživatel pro přípravu prostředí; vynucené RLS není důvodem
udělovat běhové roli oprávnění k zápisu.

## Ověřte skutečnou izolaci

Nakonfigurujte `TEST_DATABASE_URL` pomocí omezeného běhového přihlášení a spusťte
[živý test RLS](../solution/README.md#verify-real-postgresql-isolation).
Kontroluje chybějící kontext, oba obchody v rámci jednoho připojení z poolu, souběžné
požadavky, vyčištění po rollbacku a zamítnutí zápisů.

Offline simulace transakcí neprokazují funkčnost RLS. Parser PostgreSQL neprokazuje,
že rozšíření pgvector existuje ani že oprávnění rolí a politiky fungují. Spusťte
živý test ve vlastní databázi a ověřte tyto vlastnosti.

## Seznamte se s ukládáním vektorů a indexy

Ukázka používá `vector(1536)`, kosinovou vzdálenost a index HNSW. Jde o
výslovnou volbu schématu, nikoli o tvrzení, že každý model vytváří stejný výstup. Embeddingy při ingestování
a dotazování musí používat stejné nastavení nasazeného/modelu a dimenzi.
Než začnete vytvářet vektory, projděte si [sémantické vyhledávání](../07-Semantic-Search/README.md) .
Kosinová vzdálenost porovnává směry vektorů. Hierarchical Navigable Small World
((HNSW)) je index pro efektivní vyhledávání blízkých vektorů.

Omezený dotaz na prodeje má `(store_id, sold_on)` index. Popisy produktů
mají index Generalized Inverted Index ((GIN)) pro fulltextové vyhledávání. Jednoduchý
kombinovaný dotaz pro hybridní řazení nemusí
optimálně využívat textový ani vektorový/index; pro malé testovací prostředí ponechte přesné řazení,
poté vyhodnoťte slučování kandidátních výsledků/a plány selektivní podle tenantů na reálných datech.

Na reprezentativních dotazech pouze pro čtení v testovací `EXPLAIN (ANALYZE, BUFFERS)` databázi použijte
. Před a/po vytvoření indexů porovnejte plány a výsledky. Nevynucujte
`enable_seqscan=off`, nenastavujte privilegovaná nastavení serveru pro běžná připojení z poolu
ani netvrďte, že bylo dosaženo určité propustnosti, pokud jste ji nezměřili.

## Cvičení: zálohování a obnova

Pomocí schválených `pg_dump`nástrojů zálohujte pouze svou vyhrazenou testovací databázi ve vlastním
formátu. Obnovte ji do **jiné prázdné dočasné databáze** a při chybách práci zastavte. `pg_restore`
Role jsou objekty na úrovni clusteru; členství omezené role znovu vytvořte záměrně
a po obnově zkontrolujte oprávnění.

Ověřte počty řádků, známé součty tržeb, dimenze vektorů, zamítnutí RLS bez
kontextu a výsledky pro povolený obchod oproti obnovené databázi. Pouhá existence souboru
na disku neznamená úspěšně otestovanou obnovu. Záložní soubory chraňte jako
citlivá data a dodržujte zásady uchovávání dat své organizace.

Ověřte své znalosti: běhové přihlášení nesmí vlastnit tabulky ani obcházet
RLS. Seed zahrnuje tržby ze Seattlu ve výši `"160.00"` za dvě pláštěnky;
živý test to ověřuje v reálné databázi.

## Co jste se naučili

Integrita schématu, nejnižší potřebná oprávnění, RLS a rozsah transakcí se vzájemně
podporují. [Předchozí: nastavení](../03-Setup/README.md) |
[Další: implementace serveru](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->