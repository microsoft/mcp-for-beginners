# Explicitný kontext a identifikátory vytvorené serverom

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Príklad používa Python **3.13.17** a oficiálny `mcp` SDK **2.3.0**.

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez nastavenia, sťahovania,
a prípravy cloudového prostredia. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Handle je nepriehľadný identifikátor používaný na odkazovanie na stav uložený na serveri. OS znamená
operačný systém.

## Ciele vzdelávania

- Prenášajte kontext explicitne prostredníctvom argumentov nástrojov a identifikátorov URI zdrojov.
- Odlišujte výber kontextu od oprávnenia pristupovať k údajom.
- Vytvorte, používajte, nechajte vypršať a zneplatnite nepriehľadný identifikátor kontextu.
- Navrhujte stav naprieč volaniami bez protokolových relácií.

## Prečo to nahrádza Roots

Aplikácia často potrebuje, aby sa viaceré volania odkazovali na ten istý dokument. To
nevyžaduje, aby klient oznamoval korene súborového systému alebo aby si server pamätal
inicializované spojenie. Vyberte si jeden z troch aktuálnych vzorov:

| Požiadavka | Vzor |
| --- | --- |
| Malý kontext | Odovzdajte názov dokumentu zo zoznamu povolených ako argument |
| Obsah s adresou | Čítať `lesson://documents/weather` |
| Stav medzi volaniami | Odovzdajte ako argument nepriehľadný identifikátor vytvorený serverom |

Ani URI, ani handle nie sú rozhodnutím o autorizácii. Zadaná cesta v súborovom systéme
neudeľuje oprávnenie na jej čítanie.

## Spustite príklad

Z `05-AdvancedTopics`, nainštalujte [požiadavky s pevne určenými verziami](../../../../05-AdvancedTopics/requirements.txt)
vo virtuálnom prostredí a potom spustite:

```powershell
python samples\advanced_client.py
```

Na strane [servera](../../../../05-AdvancedTopics/samples/advanced_server.py) sa používa malý verejný zoznam povolených dokumentov
namiesto prijímania ľubovoľných ciest v súborovom systéme. Na strane
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) otvorí `weather`, odovzdá vrátený
objekt do `read_context`a zatvorí ho v rámci `finally` bloku. Používa
`Client(..., mode="2026-07-28")`; nevyžaduje sa žiadne úvodné nadviazanie spojenia.

Tento `ContextStore` viaže každý identifikátor na lokálneho používateľa operačného systému a jeho platnosť vyprší
po 60 sekundách a pri každom čítaní znova kontroluje zoznam povolených dokumentov. Odvolanie
odstráni identifikátor. Neznáme, expirované, identifikátory nesprávneho vlastníka a odvolané identifikátory spôsobia
rovnakú chybu, takže volajúci nedokážu rozlíšiť identifikátor iného používateľa.

Toto je **príklad kontextu iba pre stdio**. Jeho väzba na používateľa operačného systému je vhodná
pre lokálne spustený podproces, nie pre zdieľaný vzdialený HTTP server. Nasadená
verzia musí získať identitu používateľa z overeného autentifikačného middleware,
nie z argumentu nástroja, metadát klienta ani ľubovoľnej hlavičky požiadavky.
Ak ich potrebuje viacero replík, ukladajte identifikátory v autorizovanom zdieľanom backende.
Zachovajte dobu platnosti a kontroly autorizácie pri každej operácii, aj keď je identifikátor
kryptograficky nepredvídateľný.

## Dokážte, že volajúcemu B je odopretý prístup k handle volajúceho A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` v
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) spúšťa dvoch v jednom procese bežiacich
klientov voči jednému zdieľanému `ContextStore`, s identitami `alice` a `bob`,
a vyjednáva `2026-07-28`. Alice otvorí kontext a získa handle. Bob
znovu použije presne ten istý handle a dostane rovnakú `Context unavailable` chybu ako pri
sfalšovanom handle, takže chyba neprezrádza, že handle existuje. Bobov
`close_context` tiež zlyhá a Alice môže aj naďalej čítať. Odstráňte
`entry.principal != principal` kontrolu v `ContextStore.read` a tento test
zlyhá. Handle označuje stav; nikdy neoprávňuje volajúceho.

## MRTR nie je relácia

Keď nástroj potrebuje ďalšie necitlivé vstupy, vráťte `InputRequiredResult`
a nechajte klienta zopakovať pôvodnú operáciu s `inputResponses`.
Táto [lekcia protokolu](../mcp-protocol-features/README.md) cvičenia, ktoré nadväzujú na tento postup.
Ak použijete `requestState`, previažte stav chránený integritou s hlavným subjektom,
operáciou, parametrami a krátkou dobou platnosti; na strane servera vynucujte jednorazové použitie, keď
to operácia vyžaduje. Tento príklad nepotrebuje `requestState` pretože jeho
voľba cieľovej skupiny ovplyvňuje iba stručný obsah určený na čítanie.

## Cvičenie

Spustite testy kontextu a potom pridajte tretí dokument do zoznamu povolených dokumentov servera.
Overte, že neznámy názov, reťazec na prechádzanie adresárov, nesprávny vlastník, expirovaný handle,
a uzavretý handle zlyhajú. Vysvetlite, kde by autentifikácia poskytovala identitu pri
vzdialenom nasadení.

```powershell
python -m pytest tests\test_advanced.py -q
```

## História: ako Roots fungoval kedysi

> [!NOTE]
> Pred `2026-07-28`, server mohol odoslať nevyžiadanú `roots/list` požiadavku
> a Roots sú zastarané od verzie
> `2026-07-28` a odstránenie je možné od 2027-07-28 alebo neskôr; tento
> dátum nie je prísľubom odstránenia. Server, ktorý stále potrebuje Roots na
> kompatibilitu, žiada si ich v rámci MRTR `input_required` výsledku, nie ako
> požiadavku iniciovanú serverom. Roots nikdy neboli hranicou riadenia prístupu:
> klient ich nevynucuje, takže server stále autorizuje každú cestu.
> Namiesto toho používajte explicitné argumenty, URI zdrojov a identifikátory vytvorené serverom,
> ako to robí táto lekcia.

## Kontrola a zhrnutie

Preukazuje držba identifikátora oprávnenie volajúceho čítať dokument? Nie. Server
musí pri každom čítaní overiť volajúceho a čas vypršania platnosti. Tento lokálny príklad viaže
identifikátory na používateľa operačného systému; zdieľaná služba potrebuje autentifikovaný
bezpečnostný subjekt a vhodné zdieľané úložisko.

## Referencie

- [Zastarané funkcie a náhrady](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Bezstavový životný cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Požiadavky s viacerými spiatočnými cestami](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Čo ďalej

**Predchádzajúce:** [multimodálny obsah](../mcp-multi-modality/README.md) ·
**Nasledujúce:** [smerovanie](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->