# Bezstavové požiadavky a explicitné identifikátory

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvorte košík na serveri A a potom pridajte dokument na serveri B. Obyčajná
brána s round-robin strieda požiadavky bez smerovania s afinitou. Košík je
aplikačný údaj, nie protokolová relácia.

## Ciele vzdelávania

- Objavte server cez STDIO a vyberte podporovanú revíziu protokolu.
- Odosielajte nezávislé metadáta požiadaviek a zodpovedajúce hlavičky smerovania HTTP.
- Prenášajte identifikátor vytvorený serverom medzi volaniami a pri každom použití overte oprávnenie.
- Nahraďte Roots argumentom dokumentu z povoleného zoznamu.
- Sledujte `resultType`, súkromné nápovedy pre vyrovnávaciu pamäť a chyby verzií v prenose.

## Predpoklady

Dokončite [svoj prvý server](../01-first-server/README.md) a
[svojho prvého klienta](../02-client/README.md). Vyberte jednu lokálnu implementáciu:

| Jazyk | Behové prostredie | Verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulárne balíky 2.4.0; adaptér Node 2.1.2 | [Riešenie v TypeScripte](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` a integrácia ASP.NET Core 2.4.1 | [C# riešenie](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (moderné API) | [Riešenie v Jave](solution/java/README.md) |
| Rust | Rust 1.100.1, edícia 2024 | `rmcp` 3.12.1 | [Riešenie v Ruste](solution/rust/README.md) |

Nie sú potrebné cloudové zdroje, API modelu ani súkromné poverenia. Prvé
stabilné vydania podporných SDK sú uvedené v
[tabuľke minimálnych podporovaných verzií](../../working/mcp-2026-07-28-migration.md#sdk-support).
Tieto ukážky používajú novšie ciele repozitára namiesto návratu k uvedeným
minimálnym verziám. Všetkých päť serverov prejde rovnakými `test_protocol.py` a
`test_transcript.py` kontrolami prenosu. Porty pre Javu a Rust pokrývajú iba základnú
výmenu: zisťovanie, metadáta pre každú požiadavku `_meta`, `-32022`, zoradené `tools/list`,
a identifikátor košíka. Súbory README uvádzajú, čo nepokrývajú.

## Spustenie cvičenia

V priečinku zvoleného riešenia postupujte podľa pokynov na nastavenie. Najprv spustite klienta:
spustí skutočný server STDIO a overí zisťovanie namiesto toho, aby predpokladal, že
verzia balíka zaručuje kompatibilitu. V režime HTTP spustite server v jednom termináli
a v inom spustite klienta s `--url http://127.0.0.1:8017/mcp` v ďalšom.

Program HTTP spúšťa v jednom procese dva nezávislé listenery MCP a bránu.
Oba listenery zdieľajú obmedzené úložisko aplikácie. Vypíše:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klient vytvorí košík a odovzdá jeho nepredvídateľný `basket_id` do
`add_document` s `document: "guide"`. Výstup obsahuje `guide`; Python navyše
vypíše `Created on A; continued on B` (poradie možno obrátiť).
Protokolové testy overujú, že vytvorenie a pokračovanie sa v každom jazyku dostanú
k rôznym replikám.

Každá požiadavka HTTP obsahuje `Mcp-Method`, `MCP-Protocol-Version`a v prípade
`tools/call`, `Mcp-Name`. Brána tieto hlavičky zachová; SDK ich kontroluje
voči obálke JSON-RPC. Metadáta obsahujú verziu protokolu, možnosti klienta
a informácie o klientovi pri **každom** volaní.

## Dôležité hranice

> [!WARNING]
> Verejné reťazce `Bearer local-alice` a `Bearer local-bob` sú výukové
> identity, nie produkčné overovacie údaje. Každý miestny používateľ, ktorý ich pozná, sa môže
> vydávať za ktorúkoľvek identitu. Všetky listenery sú naviazané na loopback, obmedzujú hlavičku Host
> a prijímajú iba hlavičky `http` Origin pre `localhost` alebo `127.0.0.1`.
> Prázdne, nesprávne naformátované a ostatné hlavičky Origin sa odmietajú. Tieto
> koncové body nevystavujte ani netunelujte.

Hranica procesu STDIO poskytuje pevnú identitu `local-process`.
Ani `clientInfo` ani argument nástroja neurčuje identitu. Neznáme
výukové poverenie HTTP sa odmietne ešte pred obslužným kódom SDK.

Košík patrí svojmu tvorcovi, vyprší po piatich minútach a obsahuje iba
kľúče dokumentov z povoleného zoznamu. Iná identita ho nemôže použiť. Predstavte si
`basket_id` ho ako lístok s nárokom, nie ako kľúč ku košíku niekoho iného: serveru hovorí,
ktorý košík máte na mysli, ale nedokazuje, že ho smiete použiť. Server pri každom
volaní kontroluje, či sa identita volajúceho zhoduje s vlastníkom košíka.
`../private.txt`
nie je cesta k súboru, ktorý treba otvoriť: ide o neznámy kľúč. Opakované pridanie nevytvára
duplikáty. Úložisko obsahuje najviac 100 aktívnych košíkov a po reštarte zanikne.

Toto **nie je** príklad distribuovaného trvalého ukladania: samostatné procesy by
potrebovali zdieľanú databázu s atómovým overovaním oprávnení a aktualizáciami. Vytvorenie identifikátora
nie je idempotentné; po neistom výsledku ho bez rozmyslu neopakujte.

## Pozorovanie kompatibility, vyrovnávacej pamäte a zlyhaní

Bežné výsledky obsahujú `resultType: "complete"`Výsledky zisťovania/zoznamov sprístupňujú
nápovedy vyrovnávacej pamäte SDK; toto cvičenie ponecháva zoznamy nástrojov na hodnote `ttlMs: 0`,
`cacheScope: "private"`. Neimplementuje vyrovnávaciu pamäť ani netvrdí, že izoluje zásahy do nej.
Nikdy nezdieľajte údaje špecifické pre volajúceho len preto, že názov metódy
sa zhoduje.

Testy odošlú nepodporovanú revíziu v novom procese STDIO a očakávajú
`-32022`, potom po odmietnutí verzie predvedú platnú požiadavku HTTP.
Klient Python navyše priamo demonštruje toto obnovenie po zlyhaní pri operácii iba na čítanie.
Automatické vyjednávanie v TypeScripte povoľuje iba `2026-07-28`; C# pripína túto revíziu.
Žiadna implementácia potichu neprechádza na zastarané nadviazanie spojenia.

Rovnaké testy kontrolujú stabilné poradie nástrojov, chýbajúce metadáta (`-32602`),
a nezhodujúce sa pomenované hlavičky (`-32020`), súkromné vlastníctvo, nepovolené kľúče dokumentov
a opakované pridania, ako aj metadáta HTTP skutočných klientov SDK. Transparentný
testovací záznamník preposiela požiadavky skutočným serverom SDK; nenahrádza
falošný server MCP. Samostatné požiadavky rozdelené na bloky prechádzajú priamo
cez bránu bez záznamníka. Pri ukladaní požiadavky do vyrovnávacej pamäte brána
TypeScriptu odstráni prichádzajúce hlavičky rámcovania, aby `fetch` rámcovala ďalší prenos.

## Inspector a pôvod zdrojového kódu

Použite príkazy Inspector 2.18.0 uvedené v súbore README daného jazyka. Výslovne
vyberte moderný režim: predvolený režim Inspectora je zastaraný. `tools/list` by malo zobrazovať
`create_basket` a `add_document`; `tools/call create_basket` vráti identifikátor.
Príkaz Inspectora spustí nový proces STDIO, takže identifikátor nepretrvá
medzi samostatnými vyvolaniami CLI. Na tento postup použite klienta SDK alebo testy.

Zdroje API, o ktoré sa ukážka opiera:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` a
  `src/mcp/server/mcpserver/server.py`
  ([vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([zdrojový kód](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([zdrojový kód](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Pozrite si [pravidlá verziovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
a [register zastaraných funkcií](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Zaznamenané spustenia a obmedzenia nájdete v [správe o migrácii](../../working/mcp-2026-07-28-migration.md).

## Čo ďalej

Pokračujte témou [vstup používateľa vo viacerých kolách](../18-multi-round-trip/README.md),
alebo sa vráťte k [vzdelávacej trase modulu](../README.md#your-learning-path)alebo si preštudujte
[klientov priameho poskytovateľa](../03-llm-client/README.md) na integráciu modelu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->