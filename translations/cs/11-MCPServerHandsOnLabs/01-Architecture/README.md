# Základní pojmy architektury

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Tato lekce o architektuře se týká [sdílené aplikace](../solution/README.md),
nikoli druhého samostatného serveru.
Vyhraďte si 45–90 minut, bez času na nastavení a stahování. Nejprve si přečtěte
[úvod](../00-Introduction/README.md) a teprve potom offline cvičení
které také vyžaduje [nastavení řešení](../solution/README.md#run-without-external-services).

## Cíle výuky

- Analyzovat vrstvy protokolu, obchodní logiky, dat a infrastruktury.
- Vysvětlit odpovědnost jednotlivých komponent.
- Navrhnout relační schéma pro více tenantů.
- Implementovat správu sdružování připojení a jejich životního cyklu.
- Používat vzory pro zpracování chyb a protokolování.
- Vyhodnotit kompromisy v architektuře.

## Postupujte podle grafu závislostí

| Soubor | Odpovědnost | Zaměřte se na |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, nástroje, kontroly principalu, MRTR | Hranice požadavků |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Nastavení, protokoly repozitáře a embedderu, skutečné adaptéry | Životní cyklus prostředků a SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Maloobchodní tabulky, klíče, RLS a indexy | Integrita dat |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Oficiální klient, explicitní zjišťování a volání | Tok protokolu na straně hostitele |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Vkládání vektorových reprezentací pouze operátorem | Oddělení oprávnění ke čtení a zápisu |

`create_server(repository, embedder, principal)` kombinuje oficiální SDK s
vloženými externími závislostmi. Produkční prostředí vytváří skutečné adaptéry v
`dependencies`; testy vytvářejí náhradní implementace v testovacím balíčku. V produkčním prostředí neexistuje
proměnná prostředí, která vypíná zabezpečení nebo nahrazuje databázi falešnými daty.

Produkční životní cyklus otevře jednou fond připojení a klienta HTTP a při
ukončení je zavře. Každá databázová operace získá vlastní připojení a transakci.
Nikdy neukládejte vypůjčené připojení, výběr prodejny ani token nositele do
procesově globálního objektu „aktuální uživatel“.

## Oddělte životní cyklus přenosu od oprávnění

Požadavky MCP 2026-07-28 jsou soběstačné. Opětovné použití připojení HTTP nebo kanálu stdio
neověřuje novou operaci. Principal místního procesu určuje
důvěryhodný operátor, zatímco každé volání nástroje předává prodejnu a
parametry dotazu.

Pro vzdálený provoz s více uživateli odvoďte principal z tokenu ověřeného při
**každém požadavku HTTP**, a pak použijte principal omezený na tento požadavek ve stejné hranici
služby. Nedělejte jej `ALLOWED_STORES` řízeným klientem ani nepoužívejte předávanou hlavičku
jako identitu bez chráněné, ověřené smlouvy s bránou.

Pro tyto omezené dotazy není potřeba aplikační handle sdílený mezi voláními. Pokud
přidáte stránkování nebo úlohu vytvářející sestavu, musí být handle explicitní, neprůhledný, s krátkou platností,
odvolatelný a svázaný s ověřeným volajícím, tenantem, operací a
normalizovanými argumenty. Při každém vyhledání znovu ověřte oprávnění. Handle není přihlašovací údaj
typu bearer ani oprávnění ke změně prodejny.

## Navrhněte databázovou vrstvu

Každá tabulka vlastněná tenantem obsahuje `store_id`. Složené cizí klíče brání tomu, aby
položka v jednom obchodě odkazovala na produkt nebo prodej z jiného obchodu.
Dotazy obsahují explicitní podmínku prodejny **a** využívají RLS jako další vrstvu ochrany.

`PostgresRepository.connection` otevře `transaction(readonly=True)` a zavolá
`set_config('app.store_id', $1, true)`. Závěrečný `true` nastaví kontext
lokálně pro transakci. Potvrzení, vrácení zpět i zrušení musí uvolnit
připojení, aniž by prodejna zůstala přiřazená následujícímu volajícímu.

Běhová role není vlastníkem tabulek, superuživatelem ani `BYPASSRLS` rolí. Má pouze oprávnění
SELECT. Fond omezuje počet souběžných připojení na pět a
vynucuje desetisekundový limit příkazu/na provedení příkazu. Jde o ukázkové limity,
nikoli o univerzální doporučení pro dimenzování.

## Zvolte užitečné chyby a telemetrii

Očekávané chyby vstupu, autorizace a závislostí se projeví jako chyby nástroje,
nikoli jako prázdné úspěšné sestavy. Podrobnosti o databázovém/poskytovateli zůstávají v diagnostice operátora
pouze jako sanitizované typy selhání. Názvy nástrojů a doba jejich provádění jsou
bezpečné provozní štítky; nezpracované prompty, hodnoty SQL, tokeny a řádky se zákaznickými údaji
nikoli.

Nástroj pro sestavy zapisuje sanitizovaný počet řádků na stderr prostřednictvím modulu
`logging` Pythonu. Neodesílá oznámení protokolu MCP: protokolování na úrovni protokolu
(`logging/setLevel`, `notifications/message`) je ve verzi 2026-07-28 zastaralé, takže
ukázka nezávisí na zastaralé pomocné funkci SDK pro protokolování. Požadavek, který
zadá klíč `io.modelcontextprotocol/logLevel` metadat, přesto neobdrží žádné oznámení
o protokolování na úrovni protokolu. Protokoly operátora zůstávají na stderr, aby stdout obsahoval pouze MCP
JSON-RPC.

## Cvičení

Spusťte [offline sadu testů](../solution/README.md#run-without-external-services).
Sledujte v kódu a testech průběh jednoho úspěšného sestavení a jednoho selhání databáze.
Poté nakreslete vlastní hranici vrstev pro vzdáleného principala ověřeného tokenem,
aniž byste měnili rozhraní repozitáře.

Porovnejte návrh RLS se sdíleným schématem s oddělenými databázemi pro jednotlivé tenanty. Proberte
počet připojení, migrace, obnovu ze záloh, chyby operátorů a rozsah dopadů.
Vysvětlete, proč vynucování prohledávání indexů nebo zvětšování fondu bez měření
může výkon zhoršit.

Kontrola odpovědi: nastavení prodejny platné pouze v rámci transakce s jejím koncem zaniká,
zatímco fond může připojení znovu použít. Samostatná databáze pro každého tenanta poskytuje
jinou hranici izolace, ale přidává práci s vytvářením a migracemi.

## Co jste se naučili

Sdílejte infrastrukturu, nikoli implicitní oprávnění uživatelů.
[Předchozí: úvod](../00-Introduction/README.md) |
[Další: zabezpečení a více tenantů](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->