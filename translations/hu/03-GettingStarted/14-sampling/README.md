# Hová került a 3.14. lecke: kérdezzen meg egy felhasználót vagy egy modellt

Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Az önálló blog-összefoglaló- és termékleírás-példákat
eltávolítottuk. A mintavételezés elavulttá vált a SEP-2577 szerint, még akkor is, ha a hasznos adata
egy több oda-vissza fordulós kérésen keresztül halad (MRTR). Az új implementációk használjanak
közvetlen modell-szolgáltatói API-kat. Lásd az [elavult funkciók nyilvántartását](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
és a [módosítási naplót](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Mi váltotta fel ezt?

Válassza ki a célnak megfelelő sort:

| Ezt szeretné… | Ugrás ide | Miért |
| --- | --- | --- |
| **Kérdezzen meg egy felhasználót** egy hiányzó, nem érzékeny értékért | [3.18. Több oda-vissza fordulós kérések](../18-multi-round-trip/README.md) | A szerver egy `input_required` eredménnyel tér vissza, amely adatbekérési kérést tartalmaz, majd az ügyfél újrapróbálkozik a felhasználó válaszával. A Python-, TypeScript- és C-# példák futtathatók. |
| **Kérjen meg egy modellt** szöveg létrehozására a szerveréről | [5.6. Modell közvetlen meghívása](../../05-AdvancedTopics/mcp-sampling/README.md) | A szerver kezeli a szolgáltató konfigurációját, a költségkorlátokat és a hitelesítő adatokat. Ez a törölt, közvetlen LLM-összehasonlítást is helyettesíti. |
| **Kérjen meg egy modellt** az ügyféltől vagy a gazdagéptől | [3.3. LLM-ügyfelek](../03-llm-client/README.md) | Az ügyfél kezeli a szolgáltató hitelesítő adatait, a modell kiválasztását és az eszközök jóváhagyását. A példák Python-, TypeScript- és C-#-, Java- és Rust-példákat tartalmaznak. |
| **Adjon kontextust a szervernek**, például azt, hogy melyik dokumentumot használja | [3.17. Állapot nélküli mag](../17-stateless-core/README.md) és [5.4. Explicit kontextus](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Roots-képesség helyett használjon engedélyezőlistán szereplő argumentumokat, erőforrás-URI-kat és hívóhoz kötött fogantyúkat. |

A folytatás állapotát kezelje átlátszatlan adatként, és változatlanul küldje vissza. Az állapot sértetlensége és
lejárata nem helyettesíti a hívó jogosultságának ellenőrzését, és nem akadályozza meg a duplikált írásokat:
minden újrapróbálkozásnál ellenőrizze a jogosultságot, módosításoknál pedig használjon tartós, hívóhoz kötött idempotenciát.
A [közös Python-ellenőrzések](../tests/python/README.md#protocol-and-security-checks)
megőrzik a manipuláció, a lejárat, a kérés/hívóhoz kötésének és az újrajátszás elleni védelemnek az ellenőrzését egy
kizárólag adatbekérésre szolgáló tesztkörnyezetben.

Ez az útvonal a meglévő könyvjelzőkhöz készült helyettesítő megjegyzésként marad meg. Sampling-
feladatkiosztás és futtatható Sampling-példa már nem található itt.

## Mi következik?

Folytassa itt: [MCP Apps](../15-mcp-apps/README.md) vagy térjen vissza a
[tanulási útvonalhoz](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->