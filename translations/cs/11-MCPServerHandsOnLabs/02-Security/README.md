# Zabezpečení a víceklientská architektura

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Přečtěte si aktuální [požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [osvědčené postupy zabezpečení](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
spolu se [spustitelnou aplikací](../solution/README.md).
Vyhraďte si 45–90 minut bez času na instalaci a stahování. Nejprve si přečtěte
[laboratoř architektury](../01-Architecture/README.md) ; praktická kontrola izolace navíc vyžaduje vyhrazenou databázi z
laboratoře [04](../04-Database/README.md).

## Cíle vzdělávání

- Implementovat a ověřit RLS pro izolaci dat mezi tenanty.
- Navrhnout autentizaci a autorizaci pomocí Microsoft Entra ID.
- Nakonfigurovat protokolování auditu s odpovídající ochranou dat.
- Uplatnit vícevrstvou ochranu v celé aplikaci i databázi.
- Ověřit bezpečnostní opatření systematickými testy.
- Monitorovat bezpečnostní události a definovat postup reakce.

## Vymezte hranici důvěry

Dodávaná aplikace používá pouze **stdio**. Důvěryhodný místní provozovatel jí předává
`DATABASE_URL` a `ALLOWED_STORES`. Argumenty nástrojů, odpovědi na vyžádání údajů,
metadata klienta a načtený text produktů jsou nedůvěryhodné. Nic z toho nemůže přidat prodejnu
do seznamu povolených pro daný subjekt. Pro každou místní hranici zabezpečení použijte samostatný proces a omezené databázové
přihlašovací údaje.

`Principal.authorize` se spouští před každou operací nástroje, ještě než dojde k přístupu k databázi přes/poskytovatele
. MRTR pouze získá chybějící volbu prodejny; přístup nikdy neuděluje.
Volající může poslat libovolnou odpověď na vyžádání údajů, proto se autorizace
po výběru znovu ověřuje. Žádné předchozí volání nástroje, odpověď zjišťování, připojení
ani neprůhledný stav pokračování nejsou důkazem totožnosti.

## Vrstvěte databázová bezpečnostní opatření

Projděte si [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) a
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Použijte běhové přihlášení, které není vlastníkem ani superuživatelem a dědí `mcp_reader`,
   nemá žádná `BYPASSRLS`a nemá oprávnění k zápisu ani vytváření schémat.
1. Povolte a vynuťte RLS u každé tabulky vlastněné tenantem, včetně tabulek s vektory
   a položkami řádků. Složené cizí klíče zahrnují klíč tenanta.
1. Používejte zásady SELECT s výchozím zamítnutím při chybějícím nastavení/prázdné prodejny.
1. Před nastavením kontextu otevřete transakci pouze pro čtení pomocí
   `set_config('app.store_id', $1, true)`.
1. Každou hodnotu dotazu předávejte jako parametr. Zpřístupněte pojmenované operace, nikoli SQL od volajícího nebo libovolné identifikátory
   tabulek/sloupců.
1. Omezte časové rozmezí, počet výsledků, velikost fondu připojení a dobu provádění.

Vlastní nastavení PostgreSQL **není mechanismem autentizace**. Kdokoli, kdo má přístup k
přihlašovacím údajům databáze, je může nastavit. Aplikace musí chránit své
databázové přihlašovací údaje, odmítat neoprávněné prodejny a neposkytovat žádnou cestu k libovolnému
SQL. Chcete-li zajistit silnější ochranu před napadenou aplikací, použijte
samostatné přihlašovací údaje pro tenanty,/databáze nebo mapování identity vynucované databází.

`FORCE ROW LEVEL SECURITY` neomezuje superuživatele ani `BYPASSRLS` role.
Zřizování a příjem dat používají samostatná oprávnění provozovatele. Tyto
přihlašovací údaje nikdy nevkládejte do konfigurace hostitele MCP. Ukázka čte pouze syntetická jména zákazníků; přidání osobních údajů vyžaduje kontrolu klasifikace a doby uchovávání dat.
Do konfigurace hostitele MCP tyto přihlašovací údaje nikdy nevkládejte. Ukázka čte pouze syntetická jména zákazníků; přidání osobních údajů vyžaduje kontrolu klasifikace a doby uchovávání dat.

## Navrhněte autorizační hranici pro vzdálený přístup přes HTTP

Místní identita volajícího nestačí pro Azure Container Apps ani sdílený server HTTP.
OAuth zprostředkovává přístup pomocí tokenů; **vydavatel** vytváří token a
jeho **cílová skupina** určuje zamýšleného příjemce. Proof Key for Code
Exchange (PKCE) váže autorizační kód na klienta, který o něj požádal.
Falšování požadavků napříč weby (CSRF) oklame prohlížeč, aby odeslal nežádoucí požadavek;
falšování požadavků na straně serveru (SSRF) oklame server, aby načetl nežádoucí
cíl. Opětovné navázání DNS mění výsledky překladu názvů a přesměrovává
požadavek na nezamýšlenou adresu. Zabezpečení transportní vrstvy (TLS) chrání
síťový provoz. Před zpřístupněním koncového bodu zaveďte tato opatření:

| Oblast | Požadovaný návrh |
| --- | --- |
| Zjišťování chráněných prostředků | Zveřejněte metadata podle RFC 9728 a užitečný `WWW-Authenticate` výzvový požadavek; klienti zjišťují metadata důvěryhodného autorizačního serveru prostřednictvím RFC 8414 nebo zjišťování OpenID Connect. |
| Tok autorizačního kódu | Použijte OAuth 2.1, PKCE se S256, přesnou shodu URI přesměrování, ochranu proti CSRF a krátkodobý stav použitelný pouze jednou. |
| Indikátory prostředků | Zahrňte RFC 8707 `resource` do autorizačních i tokenových požadavků a uveďte kanonické URI serveru MCP. |
| Ověřování tokenů | U každého požadavku ověřte podpis,/algoritmus, důvěryhodného vydavatele, cílovou skupinu serveru MCP, dobu platnosti,/čas, před kterým token není platný, a rozsahy platné pro konkrétní operaci; ověřenou identitu mapujte na prodejny na straně serveru. |
| Ověřování odpovědi vydavatele | Při požadavku PKCE zaznamenejte očekávaného ověřeného vydavatele. Každou uvedenou hodnotu `iss` porovnejte přesně, a to i u chybových odpovědí, ještě před odesláním kódu koncovému bodu tokenu. Pokud chybí `iss` a metadata ji uvádějí `authorization_response_iss_parameter_supported=true`; pokud uvedena není a chybí, specifikace dovoluje pokračovat. Řetězec vydavatele nenormalizujte. |
| Registrace klientů | Upřednostňujte Client ID Metadata Documents (CIMD) nebo předběžnou registraci podle toho, co je podporováno. Dynamická registrace klientů je zastaralá, nikoli výchozí volbou nové ukázky. Načtená metadata považujte za nedůvěryhodná a chraňte se před SSRF a opětovným navázáním DNS. |
| Přihlašovací údaje pro navazující služby | Nikdy nepředávejte přístupový token klienta MCP do PostgreSQL ani Foundry. Získejte samostatný token pro navazující službu s odpovídajícím rozsahem oprávnění/. |
| Síťová hranice | Používejte TLS, ověřujte Host a Origin vůči výslovným seznamům povolených hodnot, odmítejte neplatné zdroje, chraňte překlad DNS a ponechávejte místní naslouchající procesy pouze na rozhraní loopback. Chybějící Origin není autentizace. |
| Souhlas a rozsah oprávnění | Požadujte nejnižší potřebná oprávnění a jejich úroveň zvyšujte pouze pro aktuální operaci. Proxy potřebuje před autorizací třetí strany souhlas uživatele pro každého klienta. |

Použijte aktuální podporu SDK pro bezstavový Streamable HTTP a klienty aktuálního protokolu.
Požadavky HTTP odesílané přímo musí obsahovat odpovídající směrovací hlavičky (`Mcp-Method`,
a `Mcp-Name` metadata verze pro pojmenované operace), a také hlavičku Authorization
v každém požadavku. Nezavádějte znovu navázání spojení, ID relace, starší koncový bod SSE
ani trvalé nastavení `logging/setLevel` .

Tato lekce popisuje vzdálenou hranici; aplikace neobsahuje ověřovač tokenů
ani cloudový koncový bod. Kompatibilitu autorizačního serveru, brány a Entra
ověřte při skutečném nasazení, včetně negativních testů.

## Provádějte audit a ověřování

Uchovávejte provozní auditní události týkající se zamítnutí autorizace, výsledku nástroje, doby trvání
a nekonfliktního identifikátoru pro korelaci. Omezte přístup a dobu uchovávání.
Nezaznamenávejte tokeny nositele, připojovací řetězce, úplné argumenty, vektory produktů
ani údaje o zákaznících. Záznam události je podkladem pro vyšetřování,
nikoli důkazem, že PostgreSQL přístup zamítlo.

Spusťte [offline testy](../solution/README.md#run-without-external-services)
pro zamítnuté prodejny a zrušení MRTR. Spusťte
[test se živou databází](../solution/README.md#verify-real-postgresql-isolation)
pro ověření skutečného RLS, opětovného použití připojení z fondu, vrácení změn a oprávnění pouze pro čtení. Mocky ověřují pouze aplikační kontrakt; testy parsování SQL ověřují pouze syntaxi.
Mocky ověřují pouze aplikační kontrakt; testy parsování SQL ověřují pouze syntaxi.

## Procvičte si

Vytvořte tabulku hrozeb, která zahrnuje nedůvěryhodného volajícího nástroje, napadeného hostitele, škodlivý
popis produktu, uniklé databázové přihlašovací údaje a nesprávnou roli provozovatele.
U každé hrozby určete prevenci, detekci, zbytkové riziko a odpovědnou osobu.

Pro vzdálenou autorizaci přidejte plány negativních testů pro nesprávnou cílovou skupinu, prošlý
token, nesprávného vydavatele, přítomnou, ale neshodující se hodnotu `iss`, chybějící hodnotu, jejíž zveřejnění metadata uvádějí `iss`,
nedůvěryhodný Origin, odvolaný přístup k prodejně a opakované použití identifikátoru napříč tenanty. Zaznamenejte
očekávané selhání protokolu HTTP/a potvrďte, že nedošlo k žádnému volání navazující služby.

Zkontrolujte tabulku hrozeb: únik přihlašovacích údajů databáze používaných za běhu je zbytkovým
rizikem, protože samotné nastavení databáze neověřuje identitu prodejny. Zamítnuté
volání nástroje by se nemělo dostat k úložišti ani poskytovateli.

Při incidentu omezte přístup, uchovejte sanitizované důkazy, zrušte dotčené
přihlašovací údaje/a identifikátory prostřednictvím schváleného postupu, ověřte hranice tenantů
a postupujte podle [bezpečnostních zásad](../../SECURITY.md)úložiště kódu. Nezveřejňujte
veřejně dosud neodhalené podrobnosti o zranitelnostech.

## Co jste se naučili

Autentizace určuje, kdo volá; autorizace omezuje povolené operace;
RLS představuje další bezpečnostní opatření na úrovni databáze.
[Předchozí: architektura](../01-Architecture/README.md) |
[Další: nastavení prostředí](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->