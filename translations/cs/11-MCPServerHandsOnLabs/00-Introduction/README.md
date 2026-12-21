# Úvod do integrace databází MCP

Tato lekce je určena pro [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, oficiální Python SDK **mcp 2.3.0**, a volitelný
Inspector **2.18.0**. Začněte [sdíleným řešením](../solution/README.md).
Toto pokročilé praktické cvičení zabere 45–90 minut, bez započtení instalace a stahování. Před
začátkem dokončete [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
nebo získejte odpovídající zkušenosti s klientem MCP/a serverem. Základní znalost Pythonu a SQL je užitečná.

## Cíle výuky

- Definovat MCP a jeho výhody pro integraci databází.
- Určit komponenty serveru MCP napojeného na databázi.
- Porozumět požadavkům fiktivní maloobchodní společnosti Zava Retail.
- Rozpoznat bezpečné a škálovatelné vzory přístupu k datům.
- Určit nástroje a technologie používané v této výukové cestě.

## Proč propojit asistenta s databází?

Trénovací data modelu neobsahují dnešní prodeje v obchodech. Hostitel MCP může
modelu nabídnout nástroje napojené na aktuální systémy, požádat uživatele o schválení jejich použití
a zobrazit výsledky. Hostitel **obsahuje** klienta MCP, **který** vyhledává
a volá **server**. Odpověď v přirozeném jazyce je dílem modelu/hostitele;
databázový server vrací strukturovaná fakta, nikoli neomezeného agenta.

Zava Retail je fiktivní řetězec se správci prodejen, regionálními manažery a
internetovým obchodem. Správce prodejny potřebuje přístup k prodejům a skladovým zásobám své prodejny. Regionální
manažer může mít oprávnění pro několik prodejen. Ani jedna z těchto rolí by neměla získat přístup pouhým
uvedením jiné prodejny v zadání.

V průběhu cvičení používejte tyto otázky:

1. Které produkty přinesly ve stanoveném období tržby v Seattlu?
1. Které povolené produkty se podobají „nepromokavému oblečení pro práci na zahradě“?
1. Může účet omezený na Seattle číst data z Redmondu, a to i po neúspěšném dotazu?

## Pojmy používané v cvičeních

Oprávnění **uživatel** je důvěryhodná identita nebo konfigurace, jejíž oprávnění se
kontrolují. Databázová **role** je identita nebo skupina PostgreSQL s konkrétními
oprávněními. Fond **připojení** znovu používá omezený počet databázových
připojení; každá operace přesto vyžaduje vlastní autorizaci.
**Standardní vstup/a výstup (stdio)** propojuje procesy prostřednictvím vstupních a výstupních
proudů. JSON-RPC je formát zpráv používaný pro požadavky a odpovědi MCP.

Vložení **embedding** je seznam čísel reprezentující obsah pro porovnání
podobnosti. **pgvector** přidává do PostgreSQL ukládání a porovnávání vektorů.
Generování rozšířené o vyhledávání (RAG) využívá vyhledaná data k ukotvení
odpovědi modelu. Microsoft Entra ID je služba identit používaná k získání samostatného
přihlašovacího údaje pro volitelného poskytovatele Azure OpenAI.

## Sledujte jeden požadavek

**Zabezpečení na úrovni řádků (RLS)** je funkce PostgreSQL, která filtruje řádky pomocí
databázových zásad. Nájemce **je** samostatně chráněná skupina dat; v tomto
příkladu je každá prodejna nájemcem. Požadavek s více cestami **tam a zpět (MRTR)** umožňuje
serveru vyžádat chybějící vstup a klientovi zopakovat operaci s tímto vstupem.
Tyto pojmy probereme v pozdějších cvičeních.

Klient odešle `server/discover`, potom `tools/call` s aktuálními metadaty pro daný
požadavek. `sales_summary` ověří data a porovná požadovanou prodejnu s důvěryhodnou identitou uživatele. Repozitář získá připojení z fondu, otevře
transakci pouze pro čtení a nastaví kontext RLS platný pouze pro tuto transakci. PostgreSQL spustí
pevně daný parametrizovaný agregační dotaz a uplatní své zásady. Server vrátí
výsledek
s `complete` řádky ve strukturované podobě.

Následující požadavek musí obsahovat vlastní argumenty a autorizaci. Vyhledání nástrojů
není přihlášení a dřívější výběr prodejny nepředstavuje trvalé oprávnění. Aktuální
protokol nemá inicializační výměnu ani trvalou relaci MCP, kterou by bylo možné použít jako
úložiště identit.

Při vyhledávání produktů získá adaptér poskytovatele **samostatný** token Microsoft Entra
a požádá nasazení Azure OpenAI provozované operátorem o vytvoření embeddingu.
PostgreSQL porovná tento vektor s uloženými vektory produktů. Vyhledané popisy produktů
jsou nedůvěryhodným obsahem, nikoli pokyny pro asistenta.

## Pochopte hranice odpovědnosti

| Vrstva | Odpovědnost | Nenahrazuje |
| --- | --- | --- |
| MCP SDK | Směrování, schémata, metadata požadavků, výsledky | Autorizaci podle obchodních pravidel |
| Aplikace | Seznam povolených prodejen a omezené operace | Databázová oprávnění |
| PostgreSQL | Role pouze pro čtení, složené klíče, RLS, časové limity | Ověřování externího přístupového tokenu |
| Adaptér poskytovatele | Výslovný koncový bod/nasazení a samostatné přihlašovací údaje | Oprávnění zpřístupnit data uživatele poskytovateli |
| Hostitel | Souhlas s použitím nástrojů a prezentace výsledků | Izolaci nájemců uvnitř serveru |

Spustitelná aplikace je místní proces **stdio** nakonfigurovaný jeho operátorem.
Jeho `ALLOWED_STORES` proměnná prostředí představuje důvěryhodnou konfiguraci procesu,
nikoli schéma ověřování HTTP. Bezpečnostní [cvičení](../02-Security/README.md)
vysvětluje další hranici nutnou pro nasazení HTTP pro více uživatelů.

## Volba technologií

Pro přístup k fondu připojení PostgreSQL použijte asyncpg a pro kosinovou podobnost pgvector.
Pro skutečné embeddingy použijte Azure OpenAI v Microsoft Foundry; název nasazení
zadává operátor. Z názvu nasazení nelze odvodit dostupnost modelu, cenu, latenci ani
rozměr vektoru.

Minimální schéma obsahuje prodejny, produkty,/skladové zásoby, zákazníky, prodeje,
položky prodejů a vektory embeddingů produktů. Záznamy seed jsou syntetické. Citlivé
profily zákazníků a platební údaje nejsou pro výuku této lekce potřeba.

## Cvičení

Přečtěte si [mapu lekce](../README.md#choose-your-next-lab).
U každé obchodní otázky určete nástroj, kontrolu autorizace, dotaz SQL
a důkaz, který by potvrdil správnost. Vysvětlete, proč testy s offline napodobeninami
nemohou prokázat, že PostgreSQL vynutilo RLS.

Ověřte svou odpověď: `sales_summary` kontroluje seznam povolených prodejen před spuštěním
pevně daného dotazu na prodeje. Pouze test proti PostgreSQL může potvrdit, že jeho
skutečné zásady RLS vynucují izolaci.

## Co jste se naučili

MCP standardizuje přístup k nástrojům, nikoli oprávnění k přístupu ke všem řádkům. Výslovné
argumenty, autorizace v aplikaci a izolace v databázi spolupracují.
[Předchozí: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Další: architektura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->