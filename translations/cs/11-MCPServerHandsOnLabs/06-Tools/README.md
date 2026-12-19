# Vývoj nástrojů

Tato lekce se řídí specifikací [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný nástroj Inspector **2.18.0**.
Všechny nástroje jsou v [kanonickém serveru](../../../../11-MCPServerHandsOnLabs/solution/server.py); neskládejte
z dílčích ukázek druhou aplikaci.
Vyhraďte si 45–90 minut, bez času na přípravu. Dokončete
[implementaci serveru](../05-MCP-Server/README.md) a nainstalujte
[závislosti pro testy](../solution/README.md#run-without-external-services).

## Cíle učení

- Navrhněte nástroje s ověřovanými parametry.
- Implementujte přístup k databázi odolný vůči SQL injection.
- Zpřístupněte užitečnou introspekci schématu.
- Vytvořte vlastní analytiku prodeje.
- Explicitně zpřístupňujte chyby a při selhání nepředstírejte data.
- Omezte práci nástrojů a měřte výkon.

## Zvolte úzce vymezené rozhraní

| Nástroj | Požadované obchodní argumenty | Výsledek |
| --- | --- | --- |
| `health` | `store_id` | Připravenost databáze |
| `schema` | `store_id` | Viditelná tabulka maloobchodního prodeje/metadata sloupců |
| `sales_summary` | `start`, `end`; `store_id` dodané nebo vybrané prostřednictvím MRTR | Agregace tržeb 50 nejprodávanějších produktů |
| `search_products` | `store_id`, `query`; volitelný omezený `limit`, `mode` | Sémantické nebo hybridní shody produktů |
| `recommend_products` | `store_id`, kladné `product_id`; volitelný omezený `limit` | Podobné autorizované produkty bez výchozího produktu |

Data vymezují polootevřený interval `[start, end)` o délce nejvýše 366 dnů. Vyhledávací
text má 1–1000 znaků; limity výsledků jsou 1–50. Identifikátory prodejen mají
omezený formát, ale **seznam povolených hodnot daného subjektu**, nikoli tento formát, uděluje přístup.

Anotace nástrojů jen pro čtení pomáhají hostitelům při rozhodování. Nezajišťují
oprávnění. Zajišťují je autorizace, transakce jen pro čtení, oprávnění pouze SELECT, RLS
a parametrizace.

## Nahraďte libovolné SQL pojmenovanými dotazy

Aplikace podporuje zjišťování schématu a analýzu tržeb prostřednictvím explicitních
operací. Model nemůže odesílat SQL, vybírat roli
připojení, přímo nastavovat kontext RLS ani zadávat libovolné identifikátory.

Zkontrolujte `SALES_SQL` a `SEARCH_SQL` v souboru [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID prodejen, data, vektory, text a limity se předávají jako vázané hodnoty. Seznam zakázaných klíčových slov
ani kontrola řetězce „pouze SELECT“ nejsou parser SQL ani bezpečnostní hranice.

Chcete-li přidat novou sestavu, určete její obchodní parametry, napište pevný dotaz,
omezujte propojení podle tenanta a před registrací nástroje otestujte autorizaci i vázání parametrů SQL.
Pokud se identifikátory musí měnit, namapujte malý explicitní výčet na pevné fragmenty SQL
; zástupné symboly vážou hodnoty, nikoli syntaxi SQL.

## Postupujte podle toku MRTR

Zavolejte `sales_summary` s daty, ale bez prodejny:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Jde o objekt parametrů volání nástroje, nikoli o úplnou nezpracovanou obálku JSON-RPC.
SDK přidá aktuální metadata požadavku.

Server vrátí `input_required` s položkou `inputRequests.store` jejíž
metoda je `elicitation/create` a jejíž `params.requestedSchema` je objektové
schéma. Kompatibilní klient získá volbu a poté zopakuje volání téhož nástroje
a argumentů s `inputResponses`. Neprůhledný `requestState` ponechte beze změny, pokud
jej SDK vrátilo.

Obslužná rutina používá `ctx.input_responses` a `types.ElicitResult` v Pythonu,
nikoli odhady názvů atributů ve stylu camelCase používaném ve wire formátu. Ověřuje přijetí/odmítnutí/a zrušení,
ověří vybranou hodnotu a před dotazem znovu provede autorizaci. Během kola s otázkou ani při zrušení
se neprovádí žádná práce s databází.

Současný postup nepotřebuje žádný aplikační identifikátor pro pokračování: data zůstávají
explicitní a odpověď s prodejnou není oprávněním. Nevěřte opakovaným ani
nevyžádaným odpovědím na výzvu jako důkazu autorizace. Pokud pozdější cvičení přidá
práci vyžadující schválení, svázejte stav schválení/s ověřeným volajícím a
přesnou akcí; tento příklad výběru prodejny není schválením vedlejších účinků.

## Vracejte fakta a užitečné chyby

Sestava používá `CallToolResult` s obsahem čitelným pro člověka a
`structured_content`. Jiné nástroje vracejí slovníky, které SDK zabalí do
aktuálních výsledků. Zamítnutá prodejna, neplatný rozsah, chybějící embedding nebo selhání závislosti
je chyba, nikdy úspěšná prázdná náhradní odpověď.

Pokud služba embeddingů selže, vyhledávání tiše nevrací výsledky podle klíčových slov.
Zviditelněte chybu, aby ji hostitel mohl vysvětlit, zopakovat pokus podle explicitní
omezené strategie nebo zvolit jiný nástroj. Modelu nezpřístupňujte odpovědi poskytovatele ani
podrobnosti o databázovém připojení.

## Procvičení

Ve složce `solution`, spusťte testy MRTR a validace:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Porovnejte volání s chybějící prodejnou, zrušenou volbou prodejny a neoprávněnou prodejnou v
[zdrojovém souboru testů](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Ověřte,
že výběr Redmondu uživatelem oprávněným pouze pro Seattle se nedotkne
úložiště ani poskytovatele.

Navrhněte omezenou sestavu zásob pomocí existujícího sloupce skladových zásob produktu.
Než ji přidáte, stanovte smlouvu autorizace a výstupu. Dotaz změřte
na reálných datech, místo abyste časy z malých offline testů považovali za výsledky
zátěžových testů.

Ověřte si své porozumění: požadavek na prodejnu prostřednictvím MRTR poskytuje vstup,
nikoli oprávnění. Server musí před přístupem k úložišti
nebo poskytovateli autorizovat vybranou prodejnu.

## Co jste se naučili

Dobré nástroje zpřístupňují obchodní operace, nikoli neomezenou pravomoc.
[Předchozí: implementace serveru](../05-MCP-Server/README.md) |
[Další: sémantické vyhledávání](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->