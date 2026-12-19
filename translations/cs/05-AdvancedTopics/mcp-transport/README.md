# Přizpůsobte transport bez změny MCP

Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17** a oficiální `mcp` SDK **2.3.0**, připnuté v souboru
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá úroveň · Odhadovaná délka 60–120 minut**, bez času na přípravu, stahování a zřizování cloudových prostředků. Dokončete
a připravte [Modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Transport přenáší zprávy MCP mezi klientem a serverem.
Chybně vytvořená zpráva opakovaně selhává při zpracování a vyžaduje promyšlenou
politiku zpracování namísto nekonečného opakování pokusů.
Idempotentní operaci lze opakovat, aniž by došlo k dalšímu účinku.
Události odesílané serverem (SSE) umožňují serveru odesílat události přes HTTP.
JSON-RPC je formát zpráv používaný pro požadavky a odpovědi.
Požadavek s více koly komunikace (MRTR) umožňuje serveru požádat o vstup, než klient
zopakuje operaci s odpovědí.

## Cíle výuky

- Oddělit sémantiku JSON-RPC/a MCP od mechanismu doručování transportu.
- Implementovat omezené fronty, párování odpovědí a úklid při rušení.
- Zachovat metadata jednotlivých požadavků a stávající chování zjišťování.
- Vyhodnotit návrhy pro Event Grid/a Event Hubs, aniž by se vymýšlela rozhraní SDK.
- Pokud se má interoperabilní klient připojit, upřednostnit standardní transporty.

## Spuštění příkladu

Transport [s frontou](../../../../05-AdvancedTopics/samples/queue_transport.py) ukazuje
hranici adaptéru. Používá veřejná nízkoúrovňová `Server` zpětná volání,
paměťové streamy oficiálního SDK a `ClientSession`.

Zde `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Příklad s frontou vypisuje `echo` nástroj a zobrazuje `Bounded queue transport`.
testy souhrn úspěšných/a neúspěšných výsledků. Pokud `mcp` nelze importovat, aktivujte
prostředí podle [nastavení modulu](../README.md#run-and-validate).

Dvě omezené fronty s kapacitou jedné zprávy přenášejí `SessionMessage` objekty mezi
klientem a serverem. SDK zajišťuje ID požadavků, zjišťování, metadata verze,
schémata a obálky odpovědí. Adaptér spouští server v úloze ve skupině úloh a ruší
a po uzavření připojení ji spojí. Ověřování datové části/omezuje vstup pro echo na 1 000 znaků.
Toto je

výukový transport v rámci jednoho procesu **nikoli drátový formát zprostředkovatele zpráv,**, trvalá fronta ani mechanismus distribuované autorizace. Netvrdí, že umožňuje
připojení k Event Grid, Event Hubs, Kafka nebo Pulsar. Skutečný síťový adaptér
musí nezávisle serializovat a ověřovat rámce a autentizovat své protějšky.
Zachování stávajícího kontraktu

## Každý požadavek je samostatný; zjišťování nevytváří relaci.

Používejte
pro každý požadavek `server/discover`, verzi a možnosti klienta a
`resultType` u výsledků.
Zachovejte stabilní seznamy včetně aktuálních nápověd z mezipaměti. Identitu zprávy transportu odlišujte od ID požadavku JSON-RPC.

Doručujte oznámení o průběhu a diagnostice vázaná na požadavek spolu s
původní operací. Vraťte výsledky MRTR `input_required` a zpracujte
opakovaný pokus klienta, místo abyste iniciovali nevyžádaná zpětná volání RPC. Ověřujte veškerý stav pokračování a nevyvozujte oprávnění z oddílu fronty.
Doručení přes trvalý zprostředkovatel zpráv alespoň jednou nezaručuje, že operace s vedlejšími účinky proběhne právě jednou. Definujte aplikační idempotenci, potlačení duplicit, omezenou dobu uchování, lhůty, rušení a zpracování chybných zpráv. Opětovné doručení po nejistém výsledku nesmí bez upozornění spustit placenou operaci dvakrát.

Alternativa se standardním HTTP
Ukázka
používá oficiální transport Streamable HTTP
a kontroly loopback Host

## a Origin. Spusťte ji z adresáře modulu:

Aktuální požadavky POST obsahují [a](../../../../05-AdvancedTopics/samples/http_server.py) tam, kde je to vyžadováno.
Metadata těla požadavku si musí odpovídat. Streamy GET, ID událostí SSE,/opakované doručení a hlavičky relací protokolu nejsou součástí

```powershell
python samples\http_server.py
```

aktuálního transportu. Dlouhotrvající oznámení o změnách používají stream POST, jehož použití bylo výslovně povoleno. `Mcp-Method` Místní aritmetický server záměrně nevyžaduje autentizaci a neobsahuje žádná `Mcp-Name` chráněná data. Použijte
`MCP-Protocol-Version` příklad OAuth
před `Last-Event-ID` návrhem chráněného vzdáleného nasazení.
Návrhové cvičení pro Event Grid a Event Hubs
`subscriptions/listen` Standardní koncový bod MCP ponechte na okraji systému a zprostředkovatele zpráv využijte za nástrojem,

pokud klient i server záměrně neimplementují tentýž vlastní
transport. Zachová se tím interoperabilita klientů a sémantika doručování zprostředkovatele zpráv se oddělí [od chování protokolu.](../mcp-oauth2-demo/README.md) V případě Event Grid rozhodněte, jak webhook potvrdí přijetí odděleně od
dokončení nástroje, jak se zjišťují duplicitní události a kde lze získat

## odpověď. V případě Event Hubs definujte klíče oddílů, kontrolní body konzumentů,

pořadí a dobu uchování. V obou návrzích používejte spravované přihlašovací údaje, nejnižší potřebná oprávnění,
šifrování, bezpečnou telemetrii a autorizaci pro každou operaci.
Testujte doručení mimo pořadí, duplicitní doručení, příliš velké zprávy,
rušení, vypršené požadavky a ztracené odpovědi. Měřte latenci a hloubku fronty

při omezeném zatížení. Testy ukázkové fronty neověřují doručení přes aktivní
zprostředkovatele zpráv Azure, nasazení ani výkon; k tomu jsou zapotřebí zřízené
prostředky a samostatné testy.
Kontrola a shrnutí
Zajišťuje příklad fronty v rámci jednoho procesu trvalé doručování? Ne. Jeho omezené

fronty předvádějí výměnu zpráv a úklid v rámci jednoho procesu. Distribuovaný
adaptér potřebuje nezávisle ověřené chování autentizace, doručování a opakovaného přehrávání
a zároveň musí zachovat kontrakt požadavků a odpovědí MCP.
Reference
Požadavky na transport

## Streamable HTTP

Python SDK v2.3.0
Co dál
Předchozí
inženýrství kontextu

## Další

- [funkce protokolu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Předchozí](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Další](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Další

**Předchozí:** [inženýrství kontextu](../mcp-contextengineering/README.md) ·
**Další:** [funkce protokolu](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->