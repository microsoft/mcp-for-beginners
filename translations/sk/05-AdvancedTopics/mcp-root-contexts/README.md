# Explicitný kontext a serverom vydané handles

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Príklad používa Python **3.13.17** a oficiálny `mcp` SDK **2.3.0**.

**Fáza 5 · Pokročilá · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania,
a prípravy cloudového prostredia. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Handle je nepriehľadný identifikátor používaný na odkazovanie na stav uchovávaný na serveri. OS znamená
operačný systém.

## Ciele vzdelávania

- Kontext odovzdávajte explicitne prostredníctvom argumentov nástrojov a URI zdrojov.
- Rozlišujte výber kontextu od oprávnenia pristupovať k údajom.
- Vytvárajte, používajte, nechajte vypršať a odvolávajte nepriehľadný identifikátor kontextu.
- Navrhujte stav naprieč volaniami bez protokolových relácií.

## Prečo toto nahrádza Roots

Aplikácia často potrebuje, aby sa na ten istý dokument odkazovalo vo viacerých volaniach. To
nevyžaduje, aby klient oznamoval korene súborového systému alebo aby si server pamätal
inicializované pripojenie. Vyberte si jeden z troch aktuálnych vzorov:

| Požiadavka | Vzor |
| --- | --- |
| Malý kontext | Odovzdajte názov dokumentu zo zoznamu povolených ako argument |
| Adresovateľný obsah | Čítať `lesson://documents/weather` |
| Stav medzi volaniami | Odovzdajte nepriehľadný identifikátor vytvorený serverom ako argument |

Ani URI, ani handle nepredstavujú rozhodnutie o autorizácii. Poskytnutá cesta v súborovom
systéme neudeľuje povolenie na čítanie tejto cesty.

## Spustite príklad

Z `05-AdvancedTopics`, nainštalujte [závislosti s pevne určenými verziami](../../../../05-AdvancedTopics/requirements.txt)
vo virtuálnom prostredí a potom spustite:

```powershell
python samples\advanced_client.py
```

Tento [server](../../../../05-AdvancedTopics/samples/advanced_server.py) používa malý verejný dokumentový
zoznam povolených položiek namiesto prijímania ľubovoľných ciest k súborom. Tento
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) otvorí `weather`, odovzdá vrátený
identifikátor funkcii `read_context`a zatvorí ho v `finally` bloku. Používa
`Client(..., mode="2026-07-28")`; neprebieha žiadny inicializačný handshake.

Tento `ContextStore` viaže každý handle na lokálny subjekt operačného systému a nechá ho vypršať
po 60 sekundách a pri každom čítaní znova kontroluje zoznam povolených dokumentov. Odvolanie
odstráni handle. Neznáme, expirované, patriace inému vlastníkovi a odvolané handles vyvolajú
rovnakú chybu, takže volajúci nedokáže rozlíšiť handle iného používateľa.

Toto je **príklad kontextu určeného iba pre stdio**. Jeho väzba na používateľa operačného systému je vhodná
pre lokálne spustený podproces, nie pre zdieľaný vzdialený server HTTP. Nasadená
verzia musí získať identitu používateľa z overeného autentifikačného middleware,
nie z argumentu nástroja, metadát klienta ani ľubovoľnej hlavičky požiadavky.
Ak viacero replík potrebuje prístup k handle, ukladajte ich v zdieľanom backendovom úložisku s riadením prístupu.
Zachovajte expiráciu a kontroly oprávnení pri každej operácii, aj keď je handle
kryptograficky nepredvídateľný.

## Dokážte, že volajúci B nemá povolený prístup k handle-u volajúceho A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` v
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) spúšťa dvoch v rámci jedného procesu
klientov voči jednému spoločnému `ContextStore`, s princípmi `alice` a `bob`,
a vyjednáva `2026-07-28`. Alice otvorí kontext a získa identifikátor. Bob
zopakuje presne ten istý identifikátor a dostane rovnakú `Context unavailable` chybu ako
sfalšovaný identifikátor, takže chyba neprezrádza, že identifikátor existuje. Bobov
`close_context` tiež zlyhá a Alice môže potom stále čítať. Odstráňte
`entry.principal != principal` kontrolu v `ContextStore.read` a tento test
zlyhá. Identifikátor označuje stav; nikdy neudeľuje volajúcemu oprávnenie.

## MRTR nie je relácia

Keď nástroj potrebuje ďalší necitlivý vstup, vráťte `InputRequiredResult`
a umožnite klientovi zopakovať pôvodnú operáciu s `inputResponses`.
Táto [lekcia o protokole](../mcp-protocol-features/README.md) precvičuje tento postup.
Ak použijete `requestState`, naviažte stav chránený integritou na subjekt,
operáciu, parametre a krátku dobu platnosti; vynucujte jednorazové použitie na strane servera, keď
to operácia vyžaduje. Tento príklad nevyžaduje `requestState` pretože jeho
voľba publika ovplyvňuje iba stručný prehľad určený na čítanie.

## Cvičenie

Spustite testy kontextu a potom pridajte tretí dokument do zoznamu povolených dokumentov servera.
Overte, že neznámy názov, reťazec s prechodom cez adresáre, nesprávny vlastník, expirovaný handle,
a zatvorený handle zlyhajú. Vysvetlite, kde by autentifikácia poskytovala identitu vo
vzdialenom nasadení.

```powershell
python -m pytest tests\test_advanced.py -q
```

## História: ako Roots kedysi fungoval

> [!NOTE]
> Pred `2026-07-28`, server mohol odoslať nevyžiadanú `roots/list` požiadavku
> aby zistil, ktoré adresáre klient sprístupnil. Roots je vo verzii
> `2026-07-28` zastarané a možno ho odstrániť od 2027-07-28; tento
> dátum však nie je prísľubom odstránenia. Server, ktorý stále potrebuje roots na
> zachovanie kompatibility, si ich vyžiada v rámci MRTR `input_required` výsledku, nie ako
> požiadavku iniciovanú serverom. Roots nikdy neboli hranicou riadenia prístupu: klient
> ich nevynucuje, takže server stále autorizuje každú cestu.
> Namiesto toho používajte explicitné argumenty, URI zdrojov a handly vytvorené serverom,
> ako to robí táto lekcia.

## Kontrola a zhrnutie

Dokazuje vlastníctvo handle, že volajúci môže čítať dokument? Nie.
Server musí pri každom čítaní overiť volajúceho a platnosť. Tento lokálny príklad viaže
handle na používateľa operačného systému; zdieľaná služba potrebuje autentifikovanú
identitu a vhodné zdieľané úložisko.

## Referencie

- [Zastarané funkcie a ich náhrady](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Bezstavový životný cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Požiadavky s viacerými komunikačnými cyklami](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Čo ďalej

**Predchádzajúce:** [multimodálny obsah](../mcp-multi-modality/README.md) ·
**Nasledujúce:** [smerovanie](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->