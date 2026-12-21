# Microsoft Entra ID a autorizace MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Místní cvičení v Pythonu používají Python **3.13.17**, `mcp` **2.3.0**, a
`azure-identity` **1.27.0**. Chráněný
[příklad v Javě](../mcp-oauth2-demo/README.md) používá Javu **25.0.5.1+2**,
Spring AI **2.1.0**, a MCP Java SDK **2.2.0**.

**Stupeň 3 · Středně pokročilá úroveň · Odhadovaná doba 60–120 minut**, bez času na nastavení,
stahování a zřizování cloudových prostředků. Nejprve dokončete [zabezpečení modulu 02](../../02-Security/README.md),
[jednoduché ověřování](../../03-GettingStarted/11-simple-auth/README.md),
a [místní lekci OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID je poskytovatel identity. Vydává tokeny, které může samostatně
nakonfigurovaný server MCP ověřit; pouhá registrace aplikace však
koncový bod nechrání.

Níže uvedený postup používá tyto pojmy:

| Pojem | Význam |
| --- | --- |
| Vydavatel | Autorizační server, který vydal token |
| Cílová skupina | Prostředek, pro který je token určen |
| Rozsah nebo role | Oprávnění požadované nebo udělené pro operaci |
| JWT | JSON Web Token obsahující podepsaná tvrzení, například vydavatele a cílovou skupinu |
| OIDC | OpenID Connect, vrstva identity postavená na protokolu OAuth |
| SSRF | Podvržení požadavku ze strany serveru, při kterém je server přiměn načíst nezamýšlený cíl |
| PKCE | Proof Key for Code Exchange, který svazuje autorizační kód s klientem, jenž o něj požádal |
| CIMD | Dokumenty metadat ID klienta, způsob zveřejnění informací o registraci klienta |
| DCR | Dynamická registrace klienta, mechanismus registrace, který je v aktuální specifikaci MCP zastaralý |

## Cíle výuky

- Rozlišit veřejné a důvěrné klienty OAuth od serverů MCP.
- Naplánovat registrace v Entra pro vzdálený prostředek MCP.
- Ověřovat cílovou skupinu, vydavatele, rozsahy a aplikační role při každé operaci.
- Oddělit autorizaci MCP od přihlašovacích údajů Foundry pro navazující služby.
- Otestovat hranice místní autorizace ještě před nasazením závislým na přihlašovacích údajích.

## Role a postup

Server MCP je chráněný prostředek. Klient MCP získá přístupový token
pro tento prostředek. Entra ID je externí poskytovatel identity a
autorizace; model není žádnou z těchto součástí.

Desktopová nebo webová aplikace je obvykle **veřejný klient**, bez ohledu na to, zda je její
server MCP místní, nebo vzdálený. Nemůže bezpečně uchovávat tajný klíč klienta.
Démon s chráněnými přihlašovacími údaji je **důvěrný klient**. Samotné
umístění serveru neurčuje typ klienta.

Pro interaktivního klienta HTTP:

1. Přečtěte si výzvu serveru 401 a metadata chráněného prostředku podle RFC 9728.
2. Vyhledejte vybraný autorizační server pomocí ověřených metadat OAuth/OIDC.
3. Použijte předem zaregistrovaného klienta nebo CIMD, pokud je poskytovatel podporuje.
4. Vyžádejte si autorizační kód s PKCE S256, ochranou stavu a
   indikátorem `resource` RFC 8707 pro tento prostředek MCP.
5. Před uplatněním kódu porovnejte případnou autorizační odpověď
   `iss` přesně se zaznamenaným vydavatelem. Pokud metadata oznamují podporu vydavatele,
   odmítněte i chybějící `iss` .
6. Do požadavku na token zahrňte stejný indikátor prostředku.
7. Při každém požadavku HTTP MCP odešlete přístupový token vázaný na cílovou skupinu.

Před porovnáním normalizaci vydavatele v autorizační odpovědi neprovádějte.
Ukládejte přihlašovací údaje pod autorizační server, který je vydal, nikoli pouze pod
zobrazovaný název serveru. DCR je zastaralé; pokud jej kvůli kompatibilitě zachováváte,
použijte správnou hodnotu `application_type` a registraci vázanou na vydavatele.

Registrace aplikací Entra a podporované parametry tokenů závisí na vašem
tenantovi a zvoleném postupu. Ověřte integraci podle aktuálních pokynů
Entra a MCP; netvrďte, že protokol vyhovuje specifikaci, jen proto, že funguje
obecný token OAuth typu bearer.

## Vzdálený prostředek nakonfigurujte záměrně

Zaregistrujte aplikaci prostředku a zpřístupněte úzce vymezená delegovaná
oprávnění a/nebo aplikační role. Zaregistrujte klienta samostatně jako
odpovídající veřejný/nebo důvěrný typ s přesnými identifikátory URI přesměrování. Používejte
důvěryhodného vydavatele určeného pro konkrétního tenanta, pokud jste výslovně neimplementovali a
neotestovali zásady důvěryhodnosti pro více tenantů.

Server prostředku musí ověřovat podpis JWT pomocí důvěryhodných klíčů vydavatele,
vydavatele, očekávanou cílovou skupinu, časová tvrzení a rozsahy nebo role
vyžadované jednotlivými nástroji. Přijímat jakýkoli token od známého tenanta je
nedostatečné. Klíče bezpečně ukládejte do mezipaměti a podporujte jejich rotaci; při selhání načítání metadat
nevypínejte ověřování podpisu ani platnosti tokenu.

Zveřejněte správná metadata chráněného prostředku a užitečnou výzvu prostřednictvím
své aplikace MCP nebo brány. Samotná registrace aplikace Entra
metadata RFC 9728 pro váš koncový bod MCP nezveřejňuje.

## Ovládací prvky přenosu a aplikace

Vzdálené koncové body zpřístupňujte přes HTTPS. U místního HTTP se navážete na `127.0.0.1` a
ověřujte hlavičky Host a Origin podle výslovných seznamů povolených hodnot, abyste omezili útoky typu DNS
rebinding. Načítání metadat OAuth/a CIMD považujte za hranici SSRF, včetně kontrol
přesměrování a opětovného překladu DNS.

Nepředávejte příchozí token Foundry nebo Graph do MCP ani token MCP
beze změny navazujícímu prostředku. Získejte samostatné autorizované přihlašovací
údaje pro navazující službu. Pokud fungujete jako proxy OAuth, vynucujte souhlas uživatele pro každého klienta
před navazujícím tokem; existující souhlasový soubor cookie navazující služby nestačí.

MCP je bezstavový: metadata klienta nejsou identitou. Pokud aplikace uchovává
stav mezi požadavky, svažte přístup s ověřeným volajícím a znovu zkontrolujte
autorizaci při každém použití. Kontrolní seznam zabezpečení ve fázi 5 [zabezpečení](../mcp-security/README.md)
se podrobněji zabývá identifikátory a požadavky zahrnujícími několik výměn.

## Procvičte si hranici autorizace

Použijte [ukázku pozdravu MCP chráněného protokolem OAuth](../mcp-oauth2-demo/README.md) a seznamte se s metadaty,
tokeny vázanými na prostředek, vynucováním vydavatele a/cílové skupiny i moderními voláními nástrojů.
Její autorizační server běžící v procesu slouží jako místní prostředí pro testování komunikace mezi stroji,
**nikoli Microsoft Entra ID**, a neimplementuje PKCE prohlížeče ani CIMD.

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
používá `DefaultAzureCredential` pro samostatné cloudové připojení a
oficiálního moderního klienta MCP pro místní podproces. Jeho testy simulují Foundry
a ověřují hranice schvalování a úklidu bez přihlašovacích údajů.

Místní cvičení nepokrývá živé přihlášení Entra, souhlas tenanta, zjišťování externího
autorizačního serveru ani nasazení do Azure. Tyto činnosti vyžadují
nakonfigurovaného tenanta a prostředky. Dokončete tyto testy, než budete nasazení popisovat jako
zabezpečené pomocí Entra ID.

## Cvičení

Zdokumentujte zamýšleného vydavatele, identifikátor URI prostředku MCP/a cílovou skupinu, delegované rozsahy nebo
aplikační role, identifikátor URI přesměrování a typ klienta. Otestujte nesprávného vydavatele, nesprávnou
cílovou skupinu, vypršelý token, chybějící rozsah, změněná metadata a zamítnutý souhlas.
Nikdy nevkládejte skutečné tokeny do zdrojového kódu, notebooků, testovacích dat ani textu hlášení.

Při místní kontrole se vraťte k `mvn clean verify` příkazu
ukázky OAuth. Její testy by měly skončit `BUILD SUCCESS` a demonstrovat autorizaci vázanou na prostředek
bez tenanta Entra. Pokud místní kontrola selže, před pokračováním použijte chybové hlášení Maven
a postupy řešení problémů z lekce OAuth.

## Ověřte si porozumění

Opravňuje platný token z vašeho tenanta automaticky k použití všech nástrojů MCP?
Ne. Server musí také ověřit zamýšlenou cílovou skupinu a zkontrolovat rozsahy
nebo role vyžadované pro každou operaci. Místní cvičení neověřuje
živé nasazení Entra.

## Odkazy

- [Autorizace MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Doporučené postupy zabezpečení MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platforma Microsoft Identity](https://learn.microsoft.com/entra/identity-platform/)
- [Ověřování Entra ve Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Co dál

**Předchozí:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Další:** [testování implementací MCP](../../03-GettingStarted/08-testing/README.md),
a poté nasazení.
Vraťte se k [integraci agenta Foundry](../mcp-foundry-agent-integration/README.md)
ve fázi 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->