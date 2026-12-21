# Funkce protokolu ve stavové aplikaci MCP

Tato lekce se vztahuje ke [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Všechny spustitelné příklady v Pythonu používají **3.13.17** a oficiální `mcp` SDK
**2.3.0**. Nainstalujte [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) pro
`pytest` **9.2.0** a připnutou sadu závislostí.

**Fáze 5 · Pokročilá úroveň · Odhadovaná doba 60–120 minut**, bez započtení přípravy, stahování
a zřizování cloudových prostředků. Dokončete [Modul 09](../../09-CaseStudy/README.md),
a poté připravte [místní testovací prostředí](../README.md#run-and-validate).
Doba života (TTL) udává, jak dlouho lze výsledek z mezipaměti znovu použít.
JSON-RPC je formát zpráv používaný pro požadavky, odpovědi a chyby.
Události odesílané serverem (SSE) přenášejí události serveru přes HTTP.

## Cíle výuky

- Zjišťovat schopnosti serveru bez inicializačního handshaku.
- Ověřit nástroje, zdroje, šablony zdrojů a prompty.
- Oznamovat průběh v rámci požadavku a uklízet po zrušené práci.
- Dokončit požadavek s více výměnami (MRTR).
- Rozlišovat chyby protokolu od selhání při vykonávání nástroje.
- Používat aktuální nápovědy k mezipaměti, pravidla protokolování a hranice rozšíření.

## Spuštění skutečných příkladů

Z `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Tento [server](../../../../05-AdvancedTopics/samples/advanced_server.py) a
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) jsou spustitelným zdrojovým kódem této
lekce. Klient spouští skutečný dílčí proces stdio pomocí `sys.executable`,
používá `Client(..., mode="2026-07-28")`, a provádí zjišťování, výpis nástrojů,
čtení zdrojů, načítání promptů a volání nástroje vyžadujícího doplňující vstup. Nevolá
`initialize()` ani neinzeruje Roots, Sampling ani Logging.

Klient vypisuje `Protocol: 2026-07-28 complete`, seznam nástrojů, zdroj
a výsledky nástrojů brief a observation. Testovací příkaz vypíše souhrn
úspěchů/neúspěchů. Pokud `mcp` import selže, aktivujte prostředí z
nastavení [modulu](../README.md#run-and-validate) a spusťte příkazy znovu.

## Zjišťování a metadata požadavků

`server/discover` inzeruje podporované verze, schopnosti a identitu serveru. Každý požadavek samostatně nese svou verzi a schopnosti klienta
klienta
v `_meta`; identifikace klienta se doporučuje. SDK
tato pole doplňuje. Zjišťování není ověřenou relací ani udělením oprávnění. Metadata identity klienta nepovažujte za důkaz totožnosti volajícího.
Nejde o

Klient výslovně volá `client.session.send_discover("2026-07-28")`,
ověří vrácené `DiscoverResult`a převezme je. V SDK 2.3.0 může vynucení
moderního režimu předvyplnit syntetická data zjišťování; samotné zavolání
`session.discover()` poté nedokazuje, že proběhl průzkum na úrovni přenosu.
Převzetí skutečného výsledku aktualizuje místní metadata, aniž by vytvořilo protokolovou
relaci.

Úspěšné běžné výsledky obsahují `resultType: "complete"`. Zjišťování,
výpisy, čtení zdrojů a výpisy šablon zdrojů obsahují také `ttlMs`
a `cacheScope`. TTL rovné nule znamená, že se nepoužívá opětovné využití podle aktuálnosti. Soukromá data z mezipaměti
musí zůstat omezena na oprávněného volajícího, i když se URI zdroje shoduje.
Vracejte deterministické pořadí nástrojů; nemusí být abecední.

## MRTR

Nástroj `prepare_brief` vyžaduje volbu publika, která neobsahuje citlivé údaje:

1. Klient zavolá nástroj s tématem.
2. Server ověří schopnost klienta používat elicitation a vrátí
   `InputRequiredResult` s `elicitation/create` požadavkem a schématem objektu.
3. Klient zjistí publikum a zopakuje volání téhož nástroje s
   `inputResponses`, přičemž použije nové ID požadavku JSON-RPC.
4. Server přečte `ctx.input_responses`, ověří odpověď a vrátí
   dokončený brief.

Rozhraní vyšší úrovně `Client` zpracovává opakované pokusy pomocí svého callbacku. Test také
používá `client.session.call_tool(..., allow_input_required=True)` ke kontrole
průběžného výsledku a výslovnému předání odpovědi. Zastaralá pomocná funkce SDK 2.3.0 pro zpětný kanál se záměrně
`ctx.elicit()` ne **používá** v moderním
serveru. Před ověřením odpovědi se neprovádí žádná práce s vedlejšími účinky.

Neprůhledný údaj `requestState`, pokud je přítomen, musí být beze změny předán zpět. Chraňte
stav serveru ovlivňující přístup nebo obchodní logiku pomocí vazby na integritu, identitu,
parametry požadavku a dobu platnosti. Jednorázové akce vyžadují také ochranu proti
opakovanému přehrání na straně serveru. Tento příklad s publikem pouze pro čtení nepotřebuje stav pokračování
a nepovažuje elicitation za ověření totožnosti ani za schválení akce.

## Průběh a zrušení

`stream_observations` zpracuje omezenou syntetickou dávku. Po každém dokončeném
záznamu se vytvoří `ctx.report_progress(...)`; výsledek se vrátí až po dokončení dávky. Klient poskytne callback průběhu, který přijímá tato
oznámení vázaná na požadavek.
Klient předává tato oznámení vázaná na požadavek.

Používejte awaity reagující na zrušení, omezené dávky, časové limity a `finally`
úklid. Nezachytávejte `BaseException` zrušení ani ho nepotlačujte. Zrušení požadavku
MCP nevrátí zpět zápis do navazujícího systému. Před opakováním neúspěšného
požadavku rozhodněte, zda aplikace potřebuje klíč idempotence.

Dlouhodobá oznámení o změnách patří do `subscriptions/listen`, volitelného
proudu odpovědi POST, nikoli do samostatného GET ani do kanálu SSE pro celou relaci.
Průběh jedné operace zůstává v proudu odpovědi této operace.

## Zdroje, prompty a chyby

Server poskytuje `lesson://catalog`, šablonu
`lesson://documents/{document}`a `review_evidence`. Parametr dokumentu
je omezen seznamem povolených hodnot, nikoli interpretován jako cesta k souboru. Prompt
vytváří doporučený vstup pro model; nejde o vykonávatelnou zásadu autorizace.

| Selhání | Aktuální zpracování |
| --- | --- |
| Nepodporovaná verze | JSON-RPC `-32022`, včetně podporovaných verzí |
| Neshoda směrování HTTP/a hlavičky | JSON-RPC `-32020` |
| Chybějící požadovaná schopnost | JSON-RPC `-32021` |
| Chybějící zdroj nebo neplatné parametry | JSON-RPC `-32602` |
| Neznámá metoda | JSON-RPC `-32601` |
| Ověření nástroje/selhání poskytovatele | Výsledek nástroje s `isError: true` |

Při použití Streamable HTTP nese stavový kód část odpovědi:

- Nepodporovaná metoda, například odstraněná metoda `ping`, vrací HTTP `404` s
  `-32601`. To se liší od samotného `404` z koncového bodu, který vůbec nepodporuje
  MCP.
- Přijatý POST s oznámením vrací `202 Accepted` bez těla. Základní specifikace z července
  nedefinuje oznámení klienta, které by klient HTTP musel odesílat; pro zrušení
  požadavku HTTP zavřete jeho odpověď.
- Když volání před dokončením vyšle informace o průběhu, server odešle
  `text/event-stream` odpověď. Servery BY MĚLY posílat `X-Accel-Buffering: no` aby
  proxy odpověď nebufferovaly; pravidelné komentáře SSE ji udržují aktivní. Volání, které
  nic nevyšle, vrátí prostý JSON.

`test_http_request_contract_and_boundary` a
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
v [testech/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) ověřují každý případ.

U očekávaných selhání nástrojů vyvolejte výjimku SDK `ToolError` ; nevracejte řetězec, který zdánlivě signalizuje úspěch, ale začíná slovem „Error“. Nevystavujte adresy URL poskytovatelů
obsahující klíče, tokeny ani surové výjimky.
Nezveřejňujte adresy URL poskytovatelů, které obsahují klíče, tokeny ani surové výjimky.

## Protokolování a rozšíření

Provozní protokoly pro stdio zapisujte na stderr, nikdy na stdout. Pro nasazenou telemetrii upřednostňujte
OpenTelemetry. Protokolové Logging je zastaralé; pokud ho
udržujete, nastavte `io.modelcontextprotocol/logLevel` u každého **požadavku** volajícího
a při požadavcích, které ho neuvádějí, neodesílejte žádnou protokolovou zprávu. `logging/setLevel`
a `ping` byly odstraněny.

Dlouhotrvající Tasks byly přesunuty mimo základní protokol do rozšíření
[Tasks](https://modelcontextprotocol.io/extensions/tasks).
Podporu rozšíření sjednávejte výslovně. Nekopírujte dřívější experimentální
`tasks/result` ani `tasks/list` příklady do aktuální implementace. Tento
omezený ukázkový příklad základního protokolu rozšíření Tasks neinzeruje.

## Procvičení

V testu prozkoumejte nezpracovaný výsledek MRTR. Odmítněte elicitation a ověřte, že se nevrátí žádný brief.
Přidejte test zrušení během operace poskytovatele, kterou ovládáte, včetně úklidu jejích zdrojů,
místo abyste předpokládali, že zrušení
vrátí zpět externí akci.

## Kontrola a shrnutí

Opravňuje výsledek `input_required` k vedlejšímu účinku? Ne. Vyžaduje
doplňující vstup; autorizace a případné schválení zůstávají oddělené.
Zjišťování popisuje schopnosti a každý aktuální požadavek nese vlastní
metadata, místo aby se spoléhal na protokolovou relaci.

## Odkazy

- [Záznam změn revizí](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Zdrojový kód Python SDK ve verzi v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Co dál

**Předchozí:** [vlastní transport](../mcp-transport/README.md) ·
**Následující:** [adverzariální uvažování více agentů](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->