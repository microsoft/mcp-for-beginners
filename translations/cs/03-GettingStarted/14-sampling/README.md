# Kam se přesunula lekce 3.14: zeptejte se uživatele nebo modelu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Samostatné příklady abstraktu blogového příspěvku a popisu produktu byly
odstraněny. Sampling je podle SEP-2577 zastaralý, i když jeho datová část putuje
požadavkem s více výměnami (MRTR). Nové implementace by měly používat
přímá API poskytovatelů modelů. Viz [registr zastaralých funkcí](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
a [protokol změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Co jej nahradilo

Vyberte řádek, který odpovídá tomu, co chcete dělat:

| Chcete… | Přejděte na | Proč |
| --- | --- | --- |
| **Zeptat se uživatele** na chybějící necitlivou hodnotu | [3.18 požadavky s více výměnami](../18-multi-round-trip/README.md) | Server vrátí `input_required` výsledek s požadavkem na vyžádání údajů a klient požadavek zopakuje s odpovědí uživatele. Příklady v Pythonu, TypeScriptu a C# lze spustit. |
| **Zeptat se modelu** na vygenerování textu na vašem serveru | [5.6 Přímé volání modelu](../../05-AdvancedTopics/mcp-sampling/README.md) | Server spravuje konfiguraci poskytovatele, limity nákladů a přihlašovací údaje. Tím se také nahrazuje odstraněné přímé srovnání LLM. |
| **Zeptat se modelu** z klienta nebo hostitele | [3.3 Klienti LLM](../03-llm-client/README.md) | Klient spravuje přihlašovací údaje poskytovatele, výběr modelu a schvalování nástrojů. Příklady jsou v Pythonu, TypeScriptu a C#, Javě a Rustu. |
| **Poskytnout serveru kontext**, například který dokument použít | [3.17 Bezstavové jádro](../17-stateless-core/README.md) a [5.4 Explicitní kontext](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Místo schopnosti Roots používejte argumenty ze seznamu povolených hodnot, identifikátory URI prostředků a úchyty svázané s volajícím. |

Stav pokračování ponechte neprůhledný a vraťte jej beze změny. Integrita stavu a
vypršení platnosti nenahrazují autorizaci volajícího ani nezabraňují duplicitním zápisům:
autorizujte každý opakovaný pokus a pro změny používejte trvalou idempotenci svázanou s volajícím.
Sdílené [testy v Pythonu](../tests/python/README.md#protocol-and-security-checks)
zachovávají kontroly manipulace, vypršení platnosti a vazby požadavku/na volajícího i opakovaného přehrání pomocí
testovacího přípravku pouze pro vyžádání údajů.

Tato cesta zůstává jako poznámka o náhradě pro stávající záložky. Žádné přiřazení Sampling ani
spustitelný příklad Sampling zde nezůstává.

## Co dál

Pokračujte na [MCP Apps](../15-mcp-apps/README.md) nebo se vraťte na
[studijní cestu.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->