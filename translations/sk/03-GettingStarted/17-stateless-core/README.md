# Bezstavové požiadavky a explicitné identifikátory

Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvorte košík na serveri A a potom pridajte dokument na serveri B. Obyčajná
brána s round-robin strieda požiadavky bez smerovania s pripnutím. Košík sú
aplikačné údaje, nie protokolová relácia.

## Ciele výučby

- Objavte server cez STDIO a vyberte podporovanú revíziu protokolu.
- Odosielajte nezávislé metadáta požiadaviek a zodpovedajúce hlavičky smerovania HTTP.
- Odovzdávajte identifikátor vytvorený serverom medzi volaniami a pri každom použití ho autorizujte.
- Nahraďte Roots argumentom dokumentu zo zoznamu povolených.
- Sledujte `resultType`, súkromné rady pre vyrovnávaciu pamäť a chyby verzie na prenosovej vrstve.

## Predpoklady

Dokončite [svoj prvý server](../01-first-server/README.md) a
[svojho prvého klienta](../02-client/README.md). Vyberte jednu lokálnu implementáciu:

| Jazyk | Prostredie | Uzamknutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulárne balíky 2.4.0; adaptér Node 2.1.2 | [Riešenie v TypeScripte](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` a integrácia ASP.NET Core 2.4.1 | [Riešenie v C# riešenie](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderné API) | [Riešenie v Jave](solution/java/README.md) |
| Rust | Rust 1.100.1, edícia 2024 | `rmcp` 3.12.1 | [Riešenie v Ruste](solution/rust/README.md) |

Nie sú potrebné cloudové zdroje, API modelu ani súkromné poverenia. Prvé
stabilné vydania podporných SDK sú uvedené v
[tabuľke minimálnych podporovaných verzií](../../working/mcp-2026-07-28-migration.md#sdk-support).
Tieto ukážky používajú novšie ciele repozitára a neprechádzajú na tieto
minimálne verzie. Všetkých päť serverov úspešne prejde rovnakými `test_protocol.py` a
`test_transcript.py` kontrolami prenosovej vrstvy. Porty pre Javu a Rust pokrývajú iba základnú
výmenu: zisťovanie, metadáta pre každú požiadavku `_meta`, `-32022`, usporiadané `tools/list`,
a identifikátor košíka. Ich súbory README uvádzajú, čo nepokrývajú.

## Spustenie cvičenia

V priečinku zvoleného riešenia postupujte podľa príkazov na nastavenie. Najprv spustite klienta:
spustí skutočný server STDIO a overí zisťovanie, namiesto toho, aby predpokladal, že
uzamknutá verzia balíka zaručuje kompatibilitu. V režime HTTP spustite server v jednom termináli
a v druhom spustite klienta pomocou `--url http://127.0.0.1:8017/mcp` .

Program HTTP spustí v jednom procese dva nezávislé poslucháče MCP a bránu.
Oba poslucháče zdieľajú obmedzené úložisko aplikačných údajov. Vypíše:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klient vytvorí košík a odovzdá jeho nepredvídateľný `basket_id` do
`add_document` pomocou `document: "guide"`. Výstup obsahuje `guide`; Python vypíše aj
vypíše `Created on A; continued on B` (poradie možno obrátiť).
Testy protokolu overujú, že vytvorenie a pokračovanie sa v každom jazyku dostanú na
rôzne repliky.

Každá požiadavka HTTP obsahuje `Mcp-Method`, `MCP-Protocol-Version`, a v prípade
`tools/call`, `Mcp-Name`. Brána zachováva tieto hlavičky; SDK ich kontroluje
voči obálke JSON-RPC. Metadáta obsahujú verziu protokolu, možnosti klienta
a informácie o klientovi pri **každom** volaní.

## Dôležité hranice

> [!WARNING]
> Verejné reťazce `Bearer local-alice` a `Bearer local-bob` predstavujú výučbové
> identity, nie produkčné overenie totožnosti. Každý miestny používateľ, ktorý ich pozná, sa môže
> vydávať za ktorúkoľvek z týchto identít. Všetky poslucháče sú naviazané na loopback, obmedzujú Host
> a prijímajú iba hlavičky `http` Origin pre `localhost` alebo `127.0.0.1`.
> . Prázdne, nesprávne naformátované a ostatné hodnoty Origin sa odmietajú. Tieto koncové body nevystavujte ani
> netunelujte.

Procesná hranica STDIO poskytuje pevnú identitu `local-process`.
Ani `clientInfo` ani argument nástroja neurčuje identitu. Neznáme
prihlasovacie údaje výučbového režimu HTTP sa odmietnu ešte pred obslužnou funkciou SDK.

Košík patrí svojmu tvorcovi, jeho platnosť vyprší po piatich minútach a obsahuje iba
kľúče dokumentov zo zoznamu povolených. Iná identita ho nemôže použiť. Považujte
`basket_id` za nárokovací lístok, nie za kľúč ku košíku niekoho iného: serveru oznamuje, ktorý
košík máte na mysli, ale nedokazuje, že ho smiete použiť. Server pri každom volaní
overuje identitu volajúceho voči vlastníkovi košíka.
`../private.txt`
nie je cesta na otvorenie súboru: ide o neznámy kľúč. Opakované pridanie nevytvorí
duplikáty. Úložisko obsahuje najviac 100 aktívnych košíkov a po reštarte zanikne.

Toto **nie je** príklad distribuovaného trvalého úložiska: samostatné procesy by
potrebovali zdieľanú databázu s atómovou autorizáciou a aktualizáciami. Vytvorenie identifikátora
nie je idempotentné; po neistom výsledku požiadavku slepo neopakujte.

## Sledovanie kompatibility, ukladania do vyrovnávacej pamäte a chýb

Bežné výsledky obsahujú `resultType: "complete"`. Výsledky/zoznamov zisťovania sprístupňujú
rady SDK pre vyrovnávaciu pamäť; toto cvičenie ponecháva zoznamy nástrojov na `ttlMs: 0`,
`cacheScope: "private"`. Neimplementuje vyrovnávaciu pamäť ani netvrdí, že izoluje zásahy do nej.
Nikdy nezdieľajte údaje špecifické pre volajúceho uložené vo vyrovnávacej pamäti len preto, že sa zhoduje
názov metódy.

Testy v novom procese STDIO odosielajú nepodporovanú revíziu a očakávajú
`-32022`, a potom demonštrujú platnú požiadavku HTTP po odmietnutí verzie.
Klient Python navyše priamo demonštruje toto obnovenie iba na čítanie.
Automatické vyjednávanie v TypeScripte povoľuje iba `2026-07-28`; C# uzamkne túto revíziu.
Žiadna implementácia potichu neprechádza späť na starší handshake.

Rovnaké testy kontrolujú stabilné poradie nástrojov, chýbajúce metadáta (`-32602`),
nezhodujúce sa pomenované hlavičky (`-32020`), súkromné vlastníctvo, nepovolené kľúče dokumentov
, opakované pridania a metadáta HTTP skutočných klientov SDK. Záznamník
testov transparentne preposiela požiadavky skutočným serverom SDK; nenahrádza
server MCP napodobneninou. Samostatné požiadavky s deleným prenosom smerujú priamo cez
bránu bez záznamníka. Pri ukladaní požiadavky do vyrovnávacej pamäte brána
TypeScript odstráni prichádzajúce hlavičky rámcovania, aby `fetch` rámcovala ďalší skok.

## Inspector a pôvod zdrojového kódu

Použite príkazy Inspector 2.18.0 uvedené v súbore README pre daný jazyk. Výslovne vyberte moderný režim
: predvoleným režimom nástroja Inspector je starší režim. `tools/list` by malo zobraziť
`create_basket` a `add_document`; `tools/call create_basket` vráti identifikátor.
Príkaz Inspector spúšťa nový proces STDIO, takže identifikátor neprežije
medzi samostatnými vyvolaniami CLI. Na tento postup použite klienta SDK alebo testy.

Zdroje potvrdené v API:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` a
  `src/mcp/server/mcpserver/server.py`
  ([vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([zdrojový kód](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([zdrojový kód](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Pozrite si [pravidlá správy verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
a [register zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Zaznamenané spustenia a obmedzenia nájdete v [správe o migrácii](../../working/mcp-2026-07-28-migration.md).

## Čo ďalej

Pokračujte témou [vstup používateľa s viacerými kolami komunikácie](../18-multi-round-trip/README.md),
vráťte sa na [učebnú cestu modulu](../README.md#your-learning-path), alebo si preštudujte
[klientov pre priameho poskytovateľa](../03-llm-client/README.md) na integráciu modelu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->