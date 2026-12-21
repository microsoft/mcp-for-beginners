# Návrh kontextově orientovaného vyhledávání v reálném čase

Tato lekce je určena pro [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17** a `mcp` **2.3.0**. Zjistěte `httpx` verzi v souboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minut**, bez započítání nastavení, stahování
a zajištění cloudových prostředků. Dokončete [Modul 09](../../09-CaseStudy/README.md)
a [lekci vyhledávání na webu](../web-search-mcp/README.md). Živé vyhledávání vyžaduje
účet SerpAPI; jeho testy s náhradními daty jej nepotřebují.
Sémantické řazení porovnává význam; hybridní řazení kombinuje sémantické a
signály založené na klíčových slovech.
Falšování požadavků na straně serveru (SSRF) způsobí, že server načte nezamýšlenou
síťovou adresu.

## Cíle výuky

- Připojte poskytovatele vyhledávání pomocí aktuálních nástrojů MCP.
- Rozlišujte čas dotazu, datum publikace, zpoždění indexování a důvěryhodnost zdroje.
- Vytvářejte vícestupňová vyhledávání zohledňující kontext a s výslovně uvedenými vstupy.
- Vyhodnocujte latenci, pokrytí, původ informací, náklady a odolnost vůči vkládání škodlivých instrukcí.

## Spuštění příkladu

Použijte [server pro vyhledávání na webu](../../../../05-AdvancedTopics/web-search-mcp/server.py) a
[klienta](../../../../05-AdvancedTopics/web-search-mcp/client.py) místo nich. Zachovávají obecné vyhledávání, zprávy,
produkty a získávání důkazů pro odpovědi ze SerpAPI, přičemž využívají moderní
vyhledávání a oficiální MCP SDK.

Postupujte podle pokynů pro [nastavení vyhledávání](../web-search-mcp/README.md) a zadejte klíč poskytovatele
aniž byste jej zahrnuli do repozitáře. Z adresáře `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Hostitel spustí vlastní stdio server. Nevolá `initialize()` ani
nepředstírá, že relace protokolu MCP uchovává kontext výzkumu uživatele.

## Vyhledávací proces

Začněte otázkou uživatele a výslovnými omezeními, například tématem, časovým
rozsahem a přijatelnými typy zdrojů. Zavolejte vhodný povolený vyhledávací
nástroj, prozkoumejte vrácené důkazy a upřesněte dotaz pouze tehdy, když
první sada výsledků ponechá konkrétní mezeru.

Zaznamenejte dotaz, čas získání, adresu URL zdroje, dostupné datum publikace
a tvrzení, které každý zdroj podporuje. Pořadí výsledků vyhledávání nedokazuje
aktuálnost ani správnost. Chybějící data by měla zůstat neznámá, nikoli být
nahrazena časem získání. Odpověď v informačním poli poskytovatele je důkaz,
nikoli nezávisle ověřená konečná odpověď.

Pro zachování stavu výzkumu mezi voláními použijte výslovné argumenty nebo
[autorizovaný identifikátor](../mcp-root-contexts/README.md). Předvolby ukládejte pouze
s náležitým souhlasem a po stanovenou dobu; samotné MCP se od uživatele neučí
ani neudržuje profil.

## Výkon a federace

Omezte délku dotazu, počet výsledků, časový limit požadavku a celkový počet
kol upřesňování. Znovu používejte připojení k poskytovateli a oznamujte překročení kvóty
místo tichého nahrazování zastaralými daty. Pokud přidáte mezipaměť, zahrňte do jejího klíče
parametry dotazu, zásady aktuálnosti a oprávnění volajícího.

Federované vyhledávání vyžaduje normalizaci a deduplikaci podle kanonického zdroje,
nikoli pouhé spojení pořadí výsledků od poskytovatelů. Zachovejte identitu poskytovatele a
časová razítka. Pomalý nebo nedostupný poskytovatel by měl být označen jako chybějící pokrytí;
nenahrazujte jej vymyšlenými důkazy.

Vyhodnocujte sémantické nebo hybridní řazení na označených otázkách, včetně
obtížných negativních příkladů. Porovnávejte úplnost, správnost citací, aktuálnost, latenci
a náklady. Otestujte vícestupňový proces na stejné pevné datové sadě, aby další
kolo vyhledávání ospravedlnilo svou složitost.

## Hranice důvěry

S úryvky a odkazovanými stránkami zacházejte jako s nedůvěryhodným obsahem, včetně instrukcí
žádajících agenta, aby ignoroval zásady. Vyhledávací server odesílá dotazy pouze na pevně stanovený
koncový bod poskytovatele; nenačítá libovolné adresy URL z výsledků. Pokud přidáte načítání stránek,
vynucujte zásady týkající se velikosti, MIME, přesměrování, DNS a cílových síťových adres,
abyste zabránili SSRF.

Nikdy nezaznamenávejte klíč poskytovatele, úplnou adresu URL požadavku obsahující přihlašovací údaje ani nezpracovanou
výjimku poskytovatele. Bez výslovného oprávnění neposílejte soukromé dokumenty uživatele
poskytovateli vyhledávání.

## Procvičení a důkazy

```powershell
python -m pytest tests\test_search.py -q
```

Testy s náhradním poskytovatelem procvičují všechny vyhledávací nástroje prostřednictvím skutečného klienta MCP,
včetně omezení, chybných odpovědí, časových limitů, limitů četnosti a
redakce citlivých údajů. Testy nepotvrzují výsledky živého vyhledávání SerpAPI ani skutečné
řazení a aktuálnost. Vyhodnoťte je pomocí přihlašovacích údajů a evaluační sady.

Přidejte otestovaný filtr data, proveďte dvoufázové šetření a citujte dva
nezávislé zdroje. Vysvětlete, která tvrzení zůstávají nejistá i po
úspěšném volání nástroje.

## Kontrola a shrnutí

Může čas získání nahradit chybějící datum publikace? Ne. Zaznamenejte
datum publikace jako neznámé a zachovejte adresu URL zdroje. Testy s náhradními daty
procvičují hranici vyhledávání MCP, nikoli aktuálnost živých výsledků.

## Co dál

**Předchozí:** [streamování v reálném čase](../mcp-realtimestreaming/README.md) ·
**Další:** [integrace agenta Foundry](../mcp-foundry-agent-integration/README.md).
Chcete-li si zopakovat autorizaci, vraťte se k [Fázi 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->