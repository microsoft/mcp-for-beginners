# Vývoj nástrojov

Táto lekcia je určená pre [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Všetky nástroje sa nachádzajú v [kanonickom serveri](../../../../11-MCPServerHandsOnLabs/solution/server.py); nezostavujte
druhú aplikáciu z čiastkových úryvkov.
Vyhraďte si 45–90 minút bez času na prípravu. Dokončite
[implementáciu servera](../05-MCP-Server/README.md) a nainštalujte
[požiadavky na testovanie](../solution/README.md#run-without-external-services).

## Ciele vzdelávania

- Navrhovať nástroje s overenými parametrami.
- Implementovať prístup k databáze odolný voči SQL injection.
- Sprístupniť užitočné zisťovanie schémy.
- Vytvárať vlastnú analýzu predaja.
- Výslovne sprístupňovať chyby a pri ich výskyte sa vyhnúť vymýšľaniu údajov.
- Obmedzovať prácu nástrojov a merať výkon.

## Vyberte úzko vymedzené rozhranie

| Nástroj | Požadované obchodné argumenty | Výsledok |
| --- | --- | --- |
| `health` | `store_id` | Pripravenosť databázy |
| `schema` | `store_id` | Dostupná tabuľka maloobchodného predaja/metadáta stĺpcov |
| `sales_summary` | `start`, `end`; `store_id` dodané alebo vybraté cez MRTR | Agregované tržby 50 najlepších produktov |
| `search_products` | `store_id`, `query`; voliteľné, s obmedzeným počtom `limit`, `mode` | Sémantické alebo hybridné zhody produktov |
| `recommend_products` | `store_id`, kladné `product_id`; voliteľné, s obmedzeným počtom `limit` | Podobné autorizované produkty okrem východiskového produktu |

Dátumy označujú interval uzavretý zľava a otvorený sprava `[start, end)` s dĺžkou najviac 366 dní. Vyhľadávací
text má 1 až 1 000 znakov; limit výsledkov je 1 až 50. Identifikátory predajní majú
obmedzený formát, ale **zoznam povolených hodnôt používateľa, a nie tento formát,**, udeľuje prístup.

Anotácie nástrojov iba na čítanie pomáhajú hostiteľom pri rozhodovaní. Nevynucujú
oprávnenia. Vynucujú ich autorizácia, transakcie iba na čítanie, oprávnenia SELECT-only, RLS,
a parametrizácia.

## Nahraďte ľubovoľné SQL pomenovanými dotazmi

Aplikácia podporuje zisťovanie schémy a analýzu tržieb prostredníctvom explicitných
operácií. Model nemôže odosielať SQL, vyberať rolu
pripojenia, priamo nastavovať kontext RLS ani zadávať ľubovoľné identifikátory.

Skontrolujte `SALES_SQL` a `SEARCH_SQL` v [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Identifikátory predajní, dátumy, vektory, text a limity sa odovzdávajú ako viazané hodnoty. Blokovací zoznam kľúčových slov
alebo kontrola reťazca „iba SELECT“ nie je analyzátor SQL ani bezpečnostná hranica.

Ak chcete pridať novú zostavu, určte jej obchodné parametre, napíšte pevne definovaný dotaz,
obmedzte jeho spojenia podľa tenanta a pred registráciou
nástroja otestujte autorizáciu a viazanie SQL. Ak sa identifikátory musia meniť,
namapujte malý explicitný enum na pevné fragmenty SQL; zástupné symboly viažu hodnoty, nie syntax SQL.

## Dodržte postup MRTR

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

Toto je objekt parametrov volania nástroja, nie úplná nespracovaná obálka JSON-RPC.
SDK dopĺňa aktuálne metadáta požiadavky.

Server vráti `input_required` s `inputRequests.store` položkou, ktorej
metóda je `elicitation/create` a ktorej `params.requestedSchema` je objektom
schémy. Kompatibilný klient získa voľbu a potom zopakuje rovnaký nástroj
a argumenty s `inputResponses`. Nepriehľadné hodnoty `requestState` odošlite nezmenené, ak ich
vrátilo SDK.

Obslužná funkcia používa `ctx.input_responses` a `types.ElicitResult` v Pythone,
nie odhady atribútov camelCase podľa formátu prenosu. Kontroluje prijatie,/odmietnutie alebo/zrušenie,
overuje vybratú hodnotu a pred dotazovaním znovu vykonáva autorizáciu. K databáze
sa nepristupuje počas kola otázky ani pri zrušení.

Aktuálny postup nepotrebuje aplikačný identifikátor pokračovania: dátumy zostávajú
explicitné a odpoveď s predajňou nie je oprávňovacím tokenom. Nedôverujte opakovaným ani
nevyžiadaným odpovediam na výzvy ako autorizácii. Ak neskoršie cvičenie pridá operácie
citlivé na schválenie, naviažte stav schválenia/na autentifikovaného volajúceho a
presnú akciu; tento príklad výberu predajne nie je schválením vedľajších účinkov.

## Vracajte fakty a užitočné chyby

Zostava používa `CallToolResult` s obsahom zrozumiteľným ľuďom a
`structured_content`. Ostatné nástroje vracajú slovníky, ktoré SDK zabalí do
aktuálnych výsledkov. Zamietnutá predajňa, neplatný rozsah, chýbajúce vkladanie alebo zlyhanie závislosti
je chyba, nikdy úspešná prázdna náhradná odpoveď.

Vyhľadávanie sa pri zlyhaní služby vkladania potichu neprepne na výsledky podľa kľúčových slov.
Zviditeľnite zlyhanie, aby ho hostiteľ mohol vysvetliť, zopakovať pri explicitne
obmedzenej politike alebo zvoliť iný nástroj. Neodhaľujte odpovede poskytovateľa ani
podrobnosti pripojenia k databáze modelu.

## Cvičenie

V `solution`spustite testy MRTR a validácie:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Porovnajte volania bez predajne, so zrušeným výberom predajne a s neautorizovanou predajňou v
[zdrojovom kóde testov](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Potvrďte
že výber Redmondu pri používateľovi s povolením iba pre Seattle sa nedotkne ani
úložiska, ani poskytovateľa.

Navrhnite ohraničenú zostavu zásob pomocou existujúceho stĺpca stavu zásob produktov.
Pred pridaním uveďte zmluvu autorizácie a výstupu. Zmerajte
dotaz na skutočných údajoch, namiesto toho, aby ste časy v malých offline testoch považovali za výsledky
záťažových testov.

Overte si porozumenie: požiadavka na predajňu cez MRTR poskytuje vstup,
nie oprávnenie. Server musí autorizovať vybratú predajňu pred prístupom
k úložisku alebo poskytovateľovi.

## Čo ste sa naučili

Dobré nástroje sprístupňujú obchodné operácie, nie surové oprávnenia.
[Predchádzajúce: implementácia servera](../05-MCP-Server/README.md) |
[Ďalej: sémantické vyhľadávanie](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->