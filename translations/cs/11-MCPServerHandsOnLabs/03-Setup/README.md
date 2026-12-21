# Nastavení prostředí

Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Nastavení [řešení](../solution/README.md) je závazným návodem ke spuštění.
Na cvičení si vyhraďte 45–90 minut, bez započítání stahování a zřizování cloudových služeb.
Nejprve si přečtěte [informace o zabezpečení](../02-Security/README.md) a připravte si Python, Git a
editor. Databáze a Azure jsou pro offline cvičení volitelné.

## Cíle výuky

- Nainstalovat a nakonfigurovat vývojové nástroje.
- Zřídit prostředky Azure potřebné pro volitelná cvičení s poskytovatelem.
- Nastavit PostgreSQL a volitelné kontejnery.
- Ověřit připojení před použitím MCP.
- Řešit potíže s konfigurací a závislostmi.
- Porozumět struktuře souborů a vývojovému postupu.

## Začněte offline

Nainstalujte podporovanou verzi CPythonu ze stránky
[stažení Pythonu](https://www.python.org/downloads/release/python-31317/).
Použijte Git a editor. V kořenovém adresáři úložiště spusťte v PowerShellu:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Ověřte, že interpret vypisuje `3.13.17`. Offline sada používá testovací
externí závislosti se skutečným SDK MCP. Nepotřebuje databázové/cloudové
přihlašovací údaje. Pokud nemáte
`TEST_DATABASE_URL`, očekává se, že se živý test RLS přeskočí; neznamená to, že RLS funguje.

V systému macOS/Linux použijte stejné příkazy s `.venv/bin/python` místo
cesty ke spustitelnému souboru pro Windows a syntaxe proměnných prostředí/vašeho shellu.
Při řešení problémů se stahováním balíčků nevypínejte ověřování certifikátů.

## Nakonfigurujte skutečnou databázi

Použijte **vyhrazenou databázi určenou k odstranění** PostgreSQL s nainstalovaným pgvector.
Dostupnost verzí PostgreSQL a pgvector se liší podle poskytovatele a
instalace. Použijte
[laboratoř s databází](../04-Database/README.md) k vytvoření schématu, naplnění počátečními daty a
vytvoření omezeného přihlašovacího účtu. Zabezpečení na úrovni transportní vrstvy (TLS) chrání síťový
provoz mezi aplikací a databázovou službou.

Zkopírujte `.env.example` do `.env` jako vlastní referenci konfigurace. Python
tento soubor nenačítá automaticky. Hodnoty zadejte v shellu nebo použijte
mechanismus pro tajné údaje vašeho hostitele/. `.env` je soubor ignorovaný systémem Git a vyloučený z kontextu sestavení
kontejneru. Proměnná prostředí je pojmenovaná hodnota předaná
procesu; název zdroje dat (DSN) je připojovací řetězec identifikující
databázi a přihlašovací účet.

Nastavte `DATABASE_URL` na DSN omezeného přihlašovacího účtu pro běhové prostředí a nastavte
`ALLOWED_STORES=seattle` v důvěryhodné konfiguraci procesu. Hesla nevkládejte
do historie příkazů ani do souboru sledovaného systémem Git. Ve VS Code použijte konfiguraci s výzvami
v [laboratoři 09](../09-VS-Code/README.md).

## Microsoft Foundry přidejte, jen když je potřeba

prodejní/schéma/nástroje pro kontrolu stavu nepotřebují nasazení modelu pro vektorizaci. Vyhledávání a
načítání dat ano. Použijte schválený proces zřizování ve vaší organizaci:

1. Vyberte zamýšlené předplatné Azure, oblast, skupinu prostředků a rozpočet.
1. Zřiďte prostředek Azure OpenAI v Microsoft Foundry a nasaďte
   model pro vektorizaci, který podporuje požadovaných 1536 dimenzí v ukázce.
1. Udělte běhové identitě pro/načítání dat nejnižší potřebná oprávnění, například
   `Cognitive Services OpenAI User`, s rozsahem omezeným na tento prostředek.
1. Nastavte `AZURE_OPENAI_ENDPOINT` na koncový bod prostředku a
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` na **název vašeho nasazení**.
1. Přihlaste se místně pomocí schválené identity Azure CLI nebo použijte spravovanou
   identitu ve schváleném prostředí Azure.

Koncový bod prostředku není adresa URL projektu Foundry. Neodhadujte název
nasazení modelu, jeho dostupnost, limity tokenů ani cenu podle příkladu.
Postupujte podle [aktuálního průvodce pro embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Zřizování cloudových prostředků a zpoplatněná volání jsou volitelná cvičení, nikoli součást
výchozího testovacího příkazu.

## Volitelný postup s kontejnery

Použijte [poskytnutý Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) jako místní cvičení s balením aplikace pro stdio
Před spuštěním si přečtěte [omezení nasazení](../10-Deployment/README.md)
Instalace Dockeru, povolení virtualizace ani nasazení
cloudové infrastruktury nejsou pro offline postup nutné.

## Řešte potíže po jednotlivých vrstvách

| Příznak | Kontrola |
| --- | --- |
| Chyba při importu SDK | Ověřte vybraný interpret a `mcp==2.3.0` v daném prostředí. |
| Chybí proměnná prostředí | Zadejte důvěryhodné hodnoty `DATABASE_URL` a `ALLOWED_STORES`; nepřidávejte příliš benevolentní výchozí hodnoty. |
| Přístup k databázi selhává | Nezávisle ověřte heslo, TLS, síťovou trasu, členství v rolích, schéma a instalaci pgvector. |
| Prázdný přehled | Ověřte syntetická počáteční data, data a oprávněnou prodejnu. Nevypínejte RLS. |
| Poskytovatel 401/403 | Zkontrolujte samostatné cílové publikum tokenu poskytovatele a roli identity omezenou na daný prostředek. |
| Poskytovatel 404 | Zkontrolujte koncový bod prostředku a skutečný název nasazení. |
| Chyba dimenze vektoru | Slaďte schéma, načítání dat, vektory dotazu a konfiguraci nasazení. Po změně modelu data načtěte znovu. |
| Hostitel používá starý protokol | Aktualizujte hostitele nebo použijte oficiálního klienta; nevracejte tento příklad k handshake. |

## Cvičení

Spusťte offline postup v novém virtuálním prostředí. Zaznamenejte interpret,
verzi SDK, výsledek příkazu a výslovně přeskočené testy. Pak se rozhodněte, zda
zřídíte externí služby; výsledky těchto služeb evidujte odděleně od offline důkazů.

Ověřte výsledek: pytest by měl skončit bez chyb. Bez
`TEST_DATABASE_URL`, se živý test databáze přeskočí; toto přeskočení nedokazuje,
že izolace PostgreSQL funguje.

## Co jste se naučili

Užitečné nastavení začíná reprodukovatelnou místní kontrolou, nikoli nasazením do cloudu.
[Předchozí: zabezpečení](../02-Security/README.md) |
[Další: návrh databáze](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->