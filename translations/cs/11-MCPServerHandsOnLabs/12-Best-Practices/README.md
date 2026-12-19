# Osvědčené postupy a optimalizace

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Dokončete [společné řešení](../solution/README.md) před závěrečným projektem.
Vyhraďte si 45–90 minut bez započítání nastavení a zprovoznění. Nejprve si projděte předchozí
laboratoře. Úlohy s živým vyhledáváním, databází, balením a cloudem vyžadují
příslušné volitelné závislosti.

## Cíle výuky

- Uplatňujte optimalizace výkonu podložené měřením.
- Zabezpečte hranice aplikace, identity, sítě a databáze.
- Navrhujte škálovatelné vzory nasazení.
- Zaveďte postupy monitorování, údržby a obnovy.
- Řiďte náklady, aniž byste zakrývali selhání.
- Přispívejte komunitě MCP reprodukovatelnými vylepšeními.

## Optimalizujte na základě důkazů

Při ladění zachovejte hranice pojmenovaných dotazů a tenantů. Začněte s
plány dotazů, čekáním ve fondu připojení a latencí poskytovatele na známé datové sadě. Zachovejte přesné
výsledky a izolaci tenantů při porovnávání změny indexu, cache nebo řazení.

Globálně nevypínejte sekvenční skenování, nenastavujte privilegovaná serverová nastavení při
běžném vypůjčení připojení z poolu ani nezvyšujte limity poolu pouze podle počtu CPU. Zohledněte
každou repliku, proces příjmu dat, úlohu údržby i kvótu navazujících systémů.
Při vypršení časového limitu a zrušení operace je nutné vrátit změny zpět a uvolnit připojení.

Cacheování přidává novou datovou hranici. Výsledky klíčujte podle tenanta a autorizačně relevantní
identity,/verze zásad, argumentů dotazu a verze korpusu modelu/podle potřeby.
Omezte velikost a dobu uchovávání cache. Odvolání oprávnění a aktualizace dat vyžadují zneplatnění cache.
Výuková aplikace záměrně nepoužívá procesově globální cache výsledků/embeddingů,
aby žádná skrytá cache nemohla způsobit únik výsledků jednoho úložiště do jiného.

## Zachovejte bezpečnostní model nedotčený

Projděte si [bezpečnostní laboratoř](../02-Security/README.md) před vystavením jakéhokoli síťového
koncového bodu. Produkční kontrolní seznam zahrnuje aktuální metadata OAuth/PKCE/zdrojových
indikátorů, přesné ověřování odpovědi vydavatele, kontroly publika, žádné
předávání tokenů, ochrana Host/Origin/DNS, nejnižší oprávnění, parametrizované SQL,
klíče bezpečné pro tenanty a skutečné negativní testy RLS.

Žádný model/ani argument nástroje neposkytuje přístup k úložišti. Identifikátor pokračování musí být
explicitní, vázaný na volajícího, omezený na určitý rozsah, časově omezený a odvolatelný, přičemž oprávnění
se znovu ověřuje při každém použití. Nikdy z requestState, zjišťování, nastavení databáze
ani trvalého připojení nedělejte identifikační údaj.

Udržujte identity běhového prostředí, příjmu dat, migrace, zálohování a nasazení oddělené.
Rotujte přihlašovací údaje podle schváleného pracovního postupu operátora a ověřte, že staré
přihlašovací údaje/identifikátory už nefungují. Neměňte skutečné přihlašovací údaje ani neoslabujte
bezpečnostní nastavení jako součást výchozího testovacího příkazu návodu.

## Plánujte spolehlivý provoz

Povyšujte neměnné artefakty spolu s jejich zdrojovou revizí, vyřešenými závislostmi,
doklady o provedených testech a známými nedostatky. Po aktualizacích SDK znovu ověřte chování protokolu:
detekci, požadované typy výsledků, chyby verzí, MRTR a metadata požadavků
jsou pozorovatelným chováním, nikoli pouhým zaškrtávacím políčkem verze balíčku.

Udržujte otestovanou zálohu/postup obnovy, plán převzetí provozu při výpadku, artefakt pro návrat změn,
pohotovostní odpovědnou osobu, zásady uchovávání a politiku omezeného počtu opakování. Počítejte s náklady na protokoly,
úložiště databáze/indexy, vektorové reprezentace, síťové připojení a nevyužitou kapacitu. Poskytovatel
chyba není důvodem k vrácení smyšlených vektorových reprezentací ani k tvrzení, že prázdný
výsledek je úspěšný.

Nasazení v cloudu, interoperabilita hostitelů a cíle na úrovni služeb vyžadují
kontroly v odpovídajícím prostředí.

## Závěrečné hodnocení

| Úloha | Důkazy o akceptaci |
| --- | --- |
| Spustit oficiálního klienta | Aktuální zjištění a strukturovaná zpráva s očekávanými počty seedovaných záznamů |
| Předvést MRTR | Kolo dotazů bez práce s DB; výsledky přijetí a zrušení |
| Odmítnout neoprávněné úložiště | Žádné volání repozitáře/ani poskytovatele; explicitní chyba |
| Ověřit vazbu SQL/kontext | Offline testy kontraktu a skutečný test RLS s fondem o jednom připojení |
| Porovnat načítání | Autorizované sémantické/hybridní výsledky a změřená sada relevance s využitím skutečných embeddingů |
| Vyladit dotaz | Před/a po plánech, stejná správnost a realistická data o latenci |
| Zabalit aplikaci | Zkontrolovaný obsah image, běh pod uživatelem bez oprávnění root, žádné vložené přihlašovací údaje |
| Navrhnout vzdálené nasazení | Otestovaný token/Origin/hranice tenanta před vystavením ingressu |
| Procvičit provozní postupy | Výsledek obnovy, kritéria návratu k předchozí verzi, vlastník upozornění a telemetrie s odstraněnými citlivými údaji |

Před dokončením závěrečného projektu proveďte všechny příslušné kontroly.
Samotné úspěšné absolvování offline sady neprokazuje chování živé databáze/chování cloudu
ani připravenost pro produkční prostředí.

## Přispívejte zodpovědně

Otevírejte změny s minimální reprodukcí, aktuální revizí SDK/specifikace, výslovnými
testovacími příkazy a zdrojem každého příkladu. Použijte repozitářového
[průvodce přispíváním](../../CONTRIBUTING.md) a
[zásady zabezpečení](../../SECURITY.md) pro příslušný kanál pro hlášení.

Pro další práci přidejte jeden jasně vymezený obchodní přehled nebo vyhodnoťte jinou
strategii načítání. Nerozšiřujte server o podporu libovolného SQL jen proto, aby byl
ukázkový příklad flexibilnější.

## Co jste se naučili

Úplná cesta kombinuje aktuální mechanismy MCP, výslovné oprávnění, ucelený
databázový model, skutečné adaptéry pro načítání a operace založené na důkazech.
[Předchozí: monitorování](../11-Monitoring/README.md) |
[Další: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->