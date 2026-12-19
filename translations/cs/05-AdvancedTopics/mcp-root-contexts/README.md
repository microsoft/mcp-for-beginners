# Explicitní kontext a handly vydávané serverem

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Příklad používá Python **3.13.17** a oficiální `mcp` SDK **2.3.0**.

**Etapa 5 · Pokročilá · Odhadovaná doba 60–120 minut**, bez započítání nastavení, stahování,
a zřizování cloudu. Dokončete [Modul 09](../../09-CaseStudy/README.md)
a připravte [místní testovací prostředí](../README.md#run-and-validate).
Handle je neprůhledný identifikátor používaný k odkazování na stav uchovávaný serverem. OS znamená
operační systém.

## Cíle učení

- Předávejte kontext explicitně prostřednictvím argumentů nástrojů a URI zdrojů.
- Rozlišujte výběr kontextu od oprávnění přistupovat k datům.
- Vytvářejte a používejte neprůhledný identifikátor kontextu, nechte ho vypršet a zneplatněte ho.
- Navrhujte stav mezi voláními bez protokolových relací.

## Proč to nahrazuje Roots

Aplikace často potřebuje několik volání, která odkazují na tentýž dokument. To
nevyžaduje, aby klient oznamoval kořenové adresáře systému souborů nebo aby si server pamatoval
inicializované připojení. Vyberte si jeden ze tří současných vzorů:

| Požadavek | Vzor |
| --- | --- |
| Malý kontext | Předat název dokumentu z povoleného seznamu jako argument |
| Adresovatelný obsah | Číst `lesson://documents/weather` |
| Stav napříč voláními | Předat neprůhledný identifikátor vytvořený serverem jako argument |

Ani URI, ani handle nepředstavují rozhodnutí o autorizaci. Zadaná cesta v souborovém systému
neopravňuje ke čtení této cesty.

## Spusťte příklad

Z `05-AdvancedTopics`, nainstalujte [požadavky s pevně určenými verzemi](../../../../05-AdvancedTopics/requirements.txt)
ve virtuálním prostředí a potom spusťte:

```powershell
python samples\advanced_client.py
```

Samotný [server](../../../../05-AdvancedTopics/samples/advanced_server.py) používá malý veřejný seznam
povolených dokumentů místo přijímání libovolných cest k souborům.
[Klient](../../../../05-AdvancedTopics/samples/advanced_client.py) otevře `weather`, předá vrácený
handle funkci `read_context`, a uzavře jej v `finally` bloku. Používá
`Client(..., mode="2026-07-28")`; není zde žádné inicializační navázání komunikace.

Tento `ContextStore` přiřadí každý handle místní bezpečnostní identitě operačního systému a nechá jej vypršet
po 60 sekundách a při každém čtení znovu ověří seznam povolených dokumentů. Odvolání
handle odstraní. Neznámé, prošlé, s nesprávným vlastníkem a odvolané handly vyvolají
stejnou chybu, takže volající nemohou poznat handle jiného uživatele.

Toto je **příklad kontextu pouze se stdio**. Jeho vazba na uživatele operačního systému je vhodná
pro lokálně spuštěný podproces, nikoli pro sdílený vzdálený HTTP server. Nasazená
verze musí získávat identitu z ověřeného autentizačního middleware,
nikoli z argumentu nástroje, metadat klienta nebo libovolné hlavičky požadavku.
Pokud identifikátory potřebuje používat více replik, ukládejte je do autorizovaného sdíleného backendu.
Zachovejte dobu platnosti a kontroly autorizace při každé operaci, i když je identifikátor
kryptograficky nepředvídatelný.

## Prokažte, že volajícímu B je odepřen přístup k handle volajícího A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` v
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) spouští dva
klienty v jednom procesu vůči jednomu sdílenému `ContextStore`, s principály `alice` a `bob`,
a vyjednává `2026-07-28`. Alice otevře kontext a získá úchyt. Bob
znovu použije přesně tentýž úchyt a obdrží stejnou `Context unavailable` chybu jako u
podvrženého úchytu, takže chyba neprozrazuje, že úchyt existuje. Bobův
`close_context` také selže a Alice může i poté dál číst. Odstraňte
`entry.principal != principal` kontrolu v `ContextStore.read` a tento test
selže. Úchyt označuje stav; volajícího nikdy neopravňuje.

## MRTR není relace

Když nástroj potřebuje další necitlivé vstupy, vraťte `InputRequiredResult`
a nechte klienta zopakovat původní operaci s `inputResponses`.
Toto [poučení z protokolu](../mcp-protocol-features/README.md) procvičuje tento postup.
Pokud použijete `requestState`, navažte stav chráněný integritou na hlavní subjekt,
operaci, parametry a krátkou dobu platnosti; vynucujte jednorázové použití na straně serveru, když
to operace vyžaduje. Tento příklad nepotřebuje `requestState` protože jeho
volba publika ovlivňuje pouze stručné shrnutí určené ke čtení.

## Cvičení

Spusťte testy kontextu a poté přidejte třetí dokument na seznam povolených dokumentů serveru.
Ověřte, že neznámý název, řetězec pro průchod adresářovou strukturou, nesprávný vlastník, prošlý handle,
a uzavřený handle selžou. Vysvětlete, kde by autentizace poskytla identitu ve
vzdáleném nasazení.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historie: jak Roots dříve fungoval

> [!NOTE]
> Před `2026-07-28`, mohl server odeslat nevyžádaný `roots/list` požadavek
> aby zjistil, které adresáře klient zpřístupnil. Funkce Roots je zastaralá od
> `2026-07-28` a od ... ji lze odstranit; toto
> datum není příslibem odstranění. Server, který funkci Roots stále potřebuje kvůli
> kompatibilitě, žádá o ně jako součást MRTR `input_required` výsledku, nikoli jako
> požadavek iniciovaný serverem. Funkce Roots nikdy nebyla hranicí řízení přístupu: klient
> je nevynucuje, takže server i nadále autorizuje každou cestu.
> Místo toho používejte explicitní argumenty, URI prostředků a identifikátory vytvořené serverem,
> jak je tomu v této lekci.

## Kontrola a shrnutí

Dokazuje držení handle, že volající smí číst dokument? Ne. Server musí
při každém čtení ověřit volajícího a dobu platnosti. Tento lokální příklad váže
handly na uživatele operačního systému; sdílená služba potřebuje ověřenou
identitu a odpovídající sdílené úložiště.

## Reference

- [Zastaralé funkce a jejich náhrady](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Bezstavový životní cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Požadavky s více zpátečními cestami](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Co dál

**Předchozí:** [multimodální obsah](../mcp-multi-modality/README.md) ·
**Další:** [směrování](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->