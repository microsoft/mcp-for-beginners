# Koncepty základnej architektúry

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Toto je lekcia o architektúre pre [zdieľanú aplikáciu](../solution/README.md),
nie druhý samostatný server.
Vyhraďte si 45–90 minút, bez času na nastavenie a sťahovanie. Najprv si prečítajte
[úvod](../00-Introduction/README.md) ; offline cvičenie
vyžaduje aj [nastavenie riešenia](../solution/README.md#run-without-external-services).

## Ciele učenia

- Analyzovať vrstvy protokolu, obchodnej logiky, údajov a infraštruktúry.
- Vysvetliť zodpovednosť jednotlivých komponentov.
- Navrhnúť relačnú schému s viacerými nájomníkmi.
- Implementovať združovanie pripojení a správu životného cyklu prostriedkov.
- Použiť vzory spracovania chýb a zaznamenávania udalostí.
- Vyhodnotiť architektonické kompromisy.

## Sledujte graf závislostí

| Súbor | Zodpovednosť | Čítajte kvôli |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, nástrojom, kontrolám bezpečnostného subjektu, MRTR | Hranice požiadaviek |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Nastavenia, protokoly úložiska a embeddera, skutočné adaptéry | Životný cyklus prostriedkov a SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabuľky maloobchodných údajov, kľúče, RLS a indexy | Integrita údajov |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Oficiálny klient, explicitné zisťovanie a volania | Tok protokolu na strane hostiteľa |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Vkladanie embeddingov len pre operátora | Oddelenie oprávnení na čítanie a zápis |

`create_server(repository, embedder, principal)` kombinuje oficiálne SDK s
vloženými externými závislosťami. Produkčné prostredie vytvára skutočné adaptéry v
`dependencies`; testy vytvárajú falošné objekty v testovacom balíku. V produkčnom prostredí neexistuje
premenná prostredia, ktorá vypína zabezpečenie alebo nahrádza databázu falošnými údajmi.

Produkčný životný cyklus otvorí fond pripojení a HTTP klienta raz a zatvorí ich pri
vypnutí. Každá databázová operácia si vyžiada vlastné pripojenie a transakciu.
Nikdy neuchovávajte pripojenie vyzdvihnuté z fondu, výber predajne ani prístupový token na
globálnom objekte procesu „aktuálny používateľ“.

## Oddeľte životný cyklus transportu od oprávnení

Požiadavky MCP 2026-07-28 sú samostatné. Opätovné použitie HTTP pripojenia alebo kanála stdio
neautentifikuje novú operáciu. Identitu lokálneho procesu
určuje dôveryhodný operátor, zatiaľ čo každé volanie nástroja poskytuje svoju predajňu a
parametre dopytu.

Pri vzdialenej prevádzke s viacerými používateľmi odvoďte identitu zo tokenu overeného pri
**každej HTTP požiadavke**, a potom použite identitu v rozsahu danej požiadavky v tej istej servisnej
hranici. Nerobte ju `ALLOWED_STORES` ovládateľnou klientom ani nepovažujte preposlanú hlavičku
za identitu bez chráneného a autentifikovaného kontraktu brány.

Pre tieto ohraničené dopyty netreba aplikačný objekt zdieľaný medzi volaniami. Ak
pridáte stránkovanie alebo úlohu na vytvorenie zostavy, zabezpečte, aby bol identifikátor explicitný, nepriehľadný, krátkodobý,
odvolateľný a viazaný na autentifikovaného volajúceho, nájomníka, operáciu a
normalizované argumenty. Pri každom vyhľadaní znova overte oprávnenia. Identifikátor nie je prístupový
údaj ani oprávnenie zmeniť predajňu.

## Navrhnite databázovú vrstvu

Každá tabuľka vlastnená nájomníkom obsahuje `store_id`. Zložené cudzie kľúče bránia tomu, aby
položka v jednej predajni odkazovala na produkt alebo predaj z inej predajne.
Dopyty obsahujú explicitný predikát predajne **a** používajú RLS ako ďalšiu vrstvu ochrany.

`PostgresRepository.connection` otvorí `transaction(readonly=True)` a zavolá
`set_config('app.store_id', $1, true)`Záverečný `true` nastaví kontext
pre danú transakciu. Potvrdenie, vrátenie späť aj zrušenie musia uvoľniť
pripojenie tak, aby výber predajne nezostal nastavený pre ďalšieho volajúceho.

Rola používaná za behu programu nie je vlastníkom tabuliek, superpoužívateľom ani `BYPASSRLS` rolou. Má iba oprávnenia
SELECT. Fond obmedzuje počet súbežných pripojení na päť a
vynucuje desaťsekundový časový limit pre príkazy/. Ide o ukážkové limity,
nie o univerzálne odporúčanie na dimenzovanie.

## Vyberte vhodné chyby a telemetriu

Očakávané zlyhania vstupu, autorizácie a závislostí sa menia na chyby nástroja,
nie na prázdne úspešné zostavy. Podrobnosti o databáze a/poskytovateľovi zostávajú v diagnostike operátora
iba ako sanitizované typy zlyhania. Názvy nástrojov a uplynutý čas sú
bezpečné prevádzkové označenia; nespracované prompty, hodnoty SQL, tokeny a riadky zákazníkov
nie sú.

Nástroj na zostavy zapisuje sanitizovaný počet riadkov do stderr prostredníctvom modulu Pythonu
`logging` . Neposiela oznámenia o protokolovaní MCP: protokolovanie na úrovni protokolu
(`logging/setLevel`, `notifications/message`) je v MCP 2026-07-28 zastarané, takže
ukážka nezávisí od zastaraného pomocného nástroja na protokolovanie v SDK. Požiadavka, ktorá
poskytne kľúč metadát `io.modelcontextprotocol/logLevel` stále nedostane žiadne oznámenie o protokolovaní na úrovni protokolu. Záznamy operátora zostávajú na stderr, aby stdout obsahoval len
MCP
JSON-RPC.

## Cvičenie

Spustite [offline testovaciu súpravu](../solution/README.md#run-without-external-services).
Sledujte v zdrojovom kóde a testoch priebeh jednej úspešnej zostavy a jedného zlyhania databázy.
Potom načrtnite vlastnú hranicu vrstvy pre vzdialenú, autentifikovanú tokenom
identitu bez zmeny rozhrania úložiska.

Porovnajte návrh RLS so zdieľanou schémou a samostatné databázy pre jednotlivých nájomníkov. Rozoberte
počet pripojení, migrácie, obnovu zo záloh, chyby operátorov a rozsah
dopadu. Vysvetlite, prečo nútené prehľadávanie indexov alebo zväčšovanie fondu bez meraní
môže zhoršiť výkon.

Kontrola odpovede: nastavenie predajne platné len pre transakciu zaniká spolu s transakciou,
zatiaľ čo fond môže pripojenie použiť znova. Samostatná databáza pre každého nájomníka poskytuje
inú hranicu izolácie, ale vyžaduje viac práce pri zriaďovaní a migráciách.

## Čo ste sa naučili

Zdieľajte infraštruktúru, nie implicitné oprávnenia používateľa.
[Predchádzajúce: úvod](../00-Introduction/README.md) |
[Ďalej: zabezpečenie a prostredie s viacerými nájomníkmi](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->