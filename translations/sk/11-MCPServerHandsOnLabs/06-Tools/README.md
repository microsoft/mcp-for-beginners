# Vývoj nástrojov

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Všetky nástroje sú v [kanonickom serveri](../../../../11-MCPServerHandsOnLabs/solution/server.py); nezostavujte
druhú aplikáciu z čiastkových úryvkov.
Vyhraďte si 45–90 minút bez času na prípravu. Dokončite
[implementáciu servera](../05-MCP-Server/README.md) a nainštalujte
[testovacie požiadavky](../solution/README.md#run-without-external-services).

## Ciele vzdelávania

- Navrhovať nástroje s overenými parametrami.
- Implementovať prístup k databáze odolný voči SQL injection.
- Sprístupniť užitočné zisťovanie schémy.
- Vytvárať vlastnú analytiku predaja.
- Výslovne sprístupňovať chyby a pri zlyhaní nepoužívať vymyslené údaje.
- Obmedzovať prácu nástrojov a merať výkon.

## Vyberte úzky kontrakt

| Nástroj | Povinné obchodné argumenty | Výsledok |
| --- | --- | --- |
| `health` | `store_id` | Pripravenosť databázy |
| `schema` | `store_id` | Tabuľka viditeľných maloobchodných údajov/metadáta stĺpcov |
| `sales_summary` | `start`, `end`; `store_id` zadané alebo vybrané prostredníctvom MRTR | Agregácie tržieb 50 najlepších produktov |
| `search_products` | `store_id`, `query`; voliteľné, s obmedzeným `limit`, `mode` | Sémantické alebo hybridné zhody produktov |
| `recommend_products` | `store_id`, kladné `product_id`; voliteľné, s obmedzeným `limit` | Podobné autorizované produkty s vylúčením vstupného produktu |

Dátumy určujú polootvorený interval `[start, end)` s dĺžkou najviac 366 dní. Hľadaný
text má 1 až 1000 znakov; limit výsledkov je 1 až 50. Identifikátory predajní majú
obmedzený formát, ale **zoznam povolených hodnôt principalu**, udeľuje prístup, nie tento formát.

Anotácie nástrojov určené na čítanie pomáhajú hostiteľom pri rozhodovaní. Nevynucujú
oprávnenia. Vynucujú ich autorizácia, transakcie iba na čítanie, oprávnenia iba na SELECT, RLS
a parametrizácia.

## Nahraďte ľubovoľné SQL pomenovanými dotazmi

Aplikácia podporuje zisťovanie schémy a analýzu tržieb prostredníctvom explicitných
operácií. Model nemôže odosielať SQL, vyberať rolu
pripojenia, priamo nastavovať kontext RLS ani zadávať ľubovoľné identifikátory.

Prezrite si `SALES_SQL` a `SEARCH_SQL` v [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID predajne, dátumy, vektory, text a limity sa odovzdávajú ako viazané hodnoty. Blokovací zoznam kľúčových slov
ani kontrola reťazca typu „iba SELECT“ nie sú parserom SQL ani bezpečnostnou hranicou.

Ak chcete pridať nový prehľad, určte jeho obchodné parametre, napíšte pevne daný dotaz,
obmedzte spojenia podľa tenanta a pred registráciou nástroja otestujte autorizáciu a viazanie parametrov
. Ak sa identifikátory musia meniť, namapujte malý explicitný enum na pevne dané fragmenty SQL
; zástupné symboly viažu hodnoty, nie syntax SQL.

## Postupujte podľa toku MRTR

Zavolajte `sales_summary` s dátumami, ale bez predajne:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Ide o objekt parametrov volania nástroja, nie o úplnú surovú obálku JSON-RPC.
SDK pridá aktuálne metadáta požiadavky.

Server vráti `input_required` s `inputRequests.store` položkou, ktorej
metóda je `elicitation/create` a ktorej `params.requestedSchema` je objektom
schémy. Kompatibilný klient zhromaždí výber a potom zopakuje volanie toho istého nástroja
a argumentov s `inputResponses`Nepriehľadné `requestState` zopakujte bez zmeny, ak
ho SDK vrátilo.

Obslužná funkcia používa `ctx.input_responses` a `types.ElicitResult` v jazyku Python,
nie odhady atribútov v štýle camelCase podľa prenosového formátu. Kontroluje prijatie/odmietnutie/zrušenie,
overuje vybranú hodnotu a pred dotazovaním znovu vykoná autorizáciu. K databáze sa
nepristupuje počas kola s otázkou ani pri zrušení.

Aktuálny tok nevyžaduje obslužný identifikátor pokračovania aplikácie: dátumy zostávajú
explicitné a odpoveď s predajňou nie je oprávňujúcim tokenom. Nepovažujte zopakované ani
nevyžiadané vstupné odpovede za autorizáciu. Ak neskoršie cvičenie pridá prácu citlivú na
schválenie, naviažte stav schválenia/na overeného volajúceho a
presnú akciu; tento príklad výberu predajne nie je schválením vedľajších účinkov.

## Vracajte fakty a užitočné chyby

Prehľad používa `CallToolResult` s obsahom zrozumiteľným pre ľudí a
`structured_content`. Ostatné nástroje vracajú slovníky, ktoré SDK zabalí do
aktuálnych výsledkov. Zamietnutý prístup k predajni, neplatný rozsah, chýbajúci embedding alebo zlyhanie závislosti
je chyba, nikdy nie úspešný prázdny náhradný výsledok.

Pri zlyhaní služby embeddingov vyhľadávanie potichu nevracia výsledky podľa kľúčových slov.
Zviditeľnite zlyhanie, aby ho hostiteľ mohol vysvetliť, zopakovať v rámci výslovne obmedzenej
politiky alebo vybrať iný nástroj. Modelu nesprístupňujte odpovede poskytovateľa ani
podrobnosti o pripojení k databáze.

## Cvičenie

Z adresára `solution`spustite testy MRTR a validácie:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Porovnajte volania s chýbajúcou predajňou, zrušeným výberom predajne a neautorizovanou predajňou v
[zdrojovom kóde testu](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Potvrďte
že výber predajne Redmond pri principalovi oprávnenom iba pre Seattle sa nedotkne ani
repozitára, ani poskytovateľa.

Navrhnite obmedzený prehľad zásob pomocou existujúceho stĺpca skladových zásob produktu.
Pred pridaním určte autorizáciu a výstupný kontrakt. Zmerajte
dotaz na reálnych údajoch, namiesto toho, aby ste malé časy offline testov považovali za výsledky záťažových
testov.

Overte si porozumenie: vyžiadanie predajne prostredníctvom MRTR poskytuje vstup,
nie oprávnenie. Server musí autorizovať vybranú predajňu pred prístupom
k repozitáru alebo poskytovateľovi.

## Čo ste sa naučili

Dobré nástroje sprístupňujú obchodné operácie, nie surové oprávnenia.
[Predchádzajúce: implementácia servera](../05-MCP-Server/README.md) |
[Ďalej: sémantické vyhľadávanie](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->