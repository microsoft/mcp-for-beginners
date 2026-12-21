# Škálování bezstavové aplikace MCP

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spustitelné příklady používají Python **3.13.17**, `mcp` **2.3.0**, a
[uzamčené závislosti modulu](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaná doba 60–120 minut**, bez započítání instalace, stahování
a dokončete [Modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Škálování zvyšuje kapacitu přidáváním prostředků nebo kopií služby (replik).
Například p95 latence je doba odezvy, během níž nebo dříve bylo dokončeno 95 %
měřených požadavků.
Doba platnosti (TTL) je interval, po který lze znovu použít výsledek uložený v mezipaměti.
Idempotentní operaci lze opakovat, aniž by došlo k dalšímu účinku.
Události odesílané serverem (SSE) přenášejí události serveru přes HTTP. JSON-RPC je
formát zpráv používaný pro požadavky a odpovědi.

## Cíle výuky

- Škálujte repliky, aniž byste se spoléhali na stav připojení MCP.
- Omezte CPU, I/O, souběžnost a náklady na poskytovatele.
- Používejte pokyny pro ukládání do mezipaměti, aniž byste překračovali hranice autorizace.
- Navrhněte zpracování selhání a měřte propustnost i latenci v horním chvostu rozdělení.

## Začněte skutečným protokolem

Použijte [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Zpřístupňuje aritmetický
nástroj, používá Streamable HTTP a
naslouchá pouze na rozhraní loopback a kontroluje Host a Origin.

Ze souboru `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Server naslouchá na `http://127.0.0.1:8000` a běží dál, dokud
nestisknete Ctrl+C. Samotný běžící proces škálování nedokazuje. Pokud je
port už obsazený, zastavte jinou místní službu nebo ve
kopii příkladu zvolte volný port a zkuste to znovu.

Jde o veřejně přístupnou **místní testovací instanci**, nikoli o nasazení s ověřováním uživatelů.
Pro chráněné úlohy začněte
[ukázkou OAuth](../mcp-oauth2-demo/README.md) a před zpřístupněním služby si prostudujte
[bezpečnostní požadavky](../mcp-security/README.md) .

## Horizontální a vertikální škálování

Každý aktuální požadavek obsahuje verzi protokolu a schopnosti klienta;
neprobíhá žádné inicializační navázání spojení ani `Mcp-Session-Id`. Bezstavové
repliky mohou zpracovávat nezávislé požadavky. Zjišťování nevytváří připnutou relaci
a seznamy katalogu se podle připojení nemění.

Stav aplikace uchovávejte v autorizované sdílené službě a odkazujte na něj pomocí
explicitních identifikátorů vytvořených serverem. Ukázka
[kontextu](../../../../05-AdvancedTopics/samples/advanced_server.py) záměrně ukládá své krátkodobé
identifikátory v jediném procesu: demonstruje vlastnictví a vypršení platnosti,
**nikoli** distribuované úložiště. Přesunutí za nástroj pro vyrovnávání zátěže bez
nahrazení tohoto úložiště by způsobilo, že identifikátory nebudou dostupné na jiných replikách.

Při vertikálním škálování znovu používejte připojení k poskytovatelům, zajistěte, aby rušení I/O bylo respektováno,
neblokujte smyčku událostí a omezte množství práce na jedno volání. Vyhledávací server
znovu používá jednoho klienta HTTP; `stream_observations` přijímá pouze 1–10 záznamů.
Pro práci náročnou na CPU použijte omezený fond pracovních vláken namísto vytváření neomezeného počtu
úloh.

## Ukládání do mezipaměti

Zjišťování, seznamy a čtení prostředků obsahují `ttlMs` a `cacheScope`.
Dodržujte TTL s hodnotou nula i rozdíl mezi veřejnými a soukromými daty v mezipaměti.
Klíče mezipaměti pro chráněný obsah musí zahrnovat kontext autorizace a
relevantní parametry; samotná sdílená URI nestačí.

Vracejte nástroje ve stabilním pořadí a záměrně zneplatňujte data uložená v mezipaměti.
Nikdy neukládejte vypršení časového limitu upstreamu ani selhání autorizace jako prázdný
úspěšný výsledek. Respektujte aktuálnost dat poskytovatele a licenční omezení.

## Spolehlivost a pozorovatelnost

Nastavte celkové lhůty pro vyřízení požadavku i časové limity pro jednotlivé poskytovatele. Omezte opakování a podle potřeby přidejte náhodnou odchylku
a u opakovaných vedlejších účinků vyžadujte idempotenci na úrovni aplikace.
Odpojená odpověď nedokazuje, že operace neproběhla.
ID událostí SSE a `Last-Event-ID` opětovné doručení nejsou součástí současného
transportu; znovu odešlete vhodný požadavek s novým ID JSON-RPC.

Měřte četnost požadavků, chybovost, hloubku fronty, využití prostředků a latenci p50/p95/p99
. Z telemetrie vylučte tokeny a soukromá data nástrojů. Rozlišujte
chyby při přijímání požadavků, chyby poskytovatele a chyby protokolu.

## Ověření a důkazy

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Jde o funkční kontroly, nikoli o zátěžový test kapacity. Navrhněte zátěžový test
s pevně stanovenou zátěží, limitem souběžnosti, cílovou latencí a rozpočtem na selhání.
Spusťte jej proti dvěma chráněným replikám a sdílenému úložišti kontextu. Místní
kontroly neprokazují distribuovanou zátěž, automatické škálování ani převzetí provozu v cloudu; to vyžaduje
nasazené prostředí a měření.

## Kontrola a shrnutí

Mohou dvě repliky bezpečně sdílet identifikátory kontextu z této ukázky v současné podobě? Ne.
Identifikátory jsou uloženy v jediném procesu. Nasazení s více replikami vyžaduje
autorizované sdílené úložiště, kontroly při každém použití a měřenou kapacitu, nikoli
předpoklad, že funkční testy prokazují cílovou propustnost.

## Co dál

**Předchozí:** [přímo zavolat model](../mcp-sampling/README.md) ·
**Další:** [zabezpečení](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->