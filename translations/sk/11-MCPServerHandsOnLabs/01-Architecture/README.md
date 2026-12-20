# Základné pojmy architektúry

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Ide o lekciu architektúry pre [zdieľanú aplikáciu](../solution/README.md),
nie o druhý samostatný server.
Vyhraďte si 45–90 minút bez času na nastavenie a sťahovanie. Najprv si prečítajte
[úvod](../00-Introduction/README.md) ; offline cvičenie
vyžaduje aj [nastavenie riešenia](../solution/README.md#run-without-external-services).

## Ciele vzdelávania

- Analyzovať vrstvy protokolu, obchodnej logiky, dát a infraštruktúry.
- Vysvetliť zodpovednosť jednotlivých komponentov.
- Navrhnúť relačnú schému pre viacerých nájomníkov.
- Implementovať združovanie spojení a správu životného cyklu zdrojov.
- Použiť vzory spracovania chýb a zaznamenávania udalostí.
- Vyhodnotiť kompromisy architektúry.

## Postupujte podľa grafu závislostí

| Súbor | Zodpovednosť | Prečítajte si ho kvôli |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, nástrojom, kontrolám identity a MRTR | Hranice požiadaviek |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Nastaveniam, protokolom úložiska a embeddera, skutočným adaptérom | Životnému cyklu zdrojov a SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabuľkám maloobchodu, kľúčom, RLS a indexom | Integrite údajov |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Oficiálnemu klientovi, explicitnému zisťovaniu a volaniam | Toku protokolu na strane hostiteľa |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Vkladaniu embeddingov určenému iba pre operátora | Oddeleniu oprávnení na čítanie a zápis |

`create_server(repository, embedder, principal)` spája oficiálne SDK s
vloženými externými závislosťami. Produkcia vytvára skutočné adaptéry v
`dependencies`; testy vytvárajú falošné implementácie v testovacom balíku. V produkcii nie je
premenná prostredia, ktorá vypína zabezpečenie alebo nahrádza databázu falošnými údajmi.

Produkčný životný cyklus otvorí jeden fond spojení a jedného HTTP klienta a pri
vypnutí ich zatvorí. Každá databázová operácia si vyžiada vlastné spojenie a transakciu.
Nikdy neuchovávajte vypožičané spojenie, výber úložiska ani token nositeľa v
globálnom objekte procesu typu „aktuálny používateľ“.

## Oddeľte životný cyklus prenosu od oprávnení

Požiadavky MCP 2026-07-28 sú samostatné. Opätovné použitie HTTP spojenia alebo rúry stdio
neautentifikuje novú operáciu. Identitu lokálneho procesu
určuje jeho dôveryhodný operátor, zatiaľ čo každé volanie nástroja poskytuje svoje úložisko a
parametre dotazu.

Pri vzdialenej prevádzke pre viacerých používateľov odvoďte identitu z tokenu overeného
**pri každej HTTP požiadavke**, a potom použite identitu priradenú k danej požiadavke v rovnakej hranici
služby. Nedovoľte, aby ju určoval `ALLOWED_STORES` klient alebo hlavička preposlaná cez sprostredkovateľa
bez zmluvy s chránenou a autentifikovanou bránou.

Pri týchto ohraničených dotazoch netreba medzi volaniami uchovávať aplikačný objekt. Ak
pridáte stránkovanie alebo úlohu generovania zostavy, urobte tento objekt explicitným, nepriehľadným, s krátkou platnosťou,
odvolateľným a viazaným na autentifikovaného volajúceho, nájomníka, operáciu a
normalizované argumenty. Pri každom vyhľadaní znova overte oprávnenia. Takýto objekt nie je prihlasovacím údajom nositeľa
ani oprávnením zmeniť úložisko.

## Navrhnite databázovú vrstvu

Každá tabuľka patriaca nájomníkovi obsahuje `store_id`. Zložené cudzie kľúče zabraňujú tomu, aby
riadok položky v jednom úložisku odkazoval na produkt alebo predaj z iného úložiska.
Dotazy obsahujú explicitnú podmienku pre úložisko **a** používajú RLS ako ďalšiu vrstvu ochrany.

`PostgresRepository.connection` otvára `transaction(readonly=True)` a volá
`set_config('app.store_id', $1, true)`. Záverečné `true` zabezpečí, že kontext bude
lokálny pre transakciu. Potvrdenie, vrátenie späť aj zrušenie musia uvoľniť
spojenie bez toho, aby úložisko predchádzajúceho volajúceho zostalo priradené ďalšiemu.

Rola za behu nie je vlastníkom tabuliek, superpoužívateľom ani `BYPASSRLS` rolou. Má iba oprávnenia
SELECT. Fond obmedzuje počet súbežných spojení na päť a
vynucuje desaťsekundový časový limit príkazu/SQL príkazu. Ide o ukážkové limity,
nie o univerzálne odporúčania na dimenzovanie.

## Vyberte vhodné chyby a telemetriu

Očakávané zlyhania vstupu, autorizácie a závislostí sa vracajú ako chyby nástrojov,
a nie ako úspešné prázdne zostavy. Podrobnosti/databázy/poskytovateľa zostávajú v diagnostike operátora iba ako očistené typy zlyhania. Názvy nástrojov a uplynutý čas sú
bezpečné prevádzkové označenia; nespracované výzvy, hodnoty SQL, tokeny a riadky zákazníkov
sa nezaznamenávajú.
nie sú.

Nástroj na tvorbu zostáv zapisuje očistený počet riadkov do stderr prostredníctvom modulu Pythonu
`logging` modul
(`logging/setLevel`, `notifications/message`) je v 2026-07-28 zastarané, preto
ukážka nezávisí od zastaraného pomocného nástroja na zaznamenávanie udalostí v SDK. Požiadavka, ktorá
poskytuje kľúč `io.modelcontextprotocol/logLevel` metadát, napriek tomu nedostane žiadne oznámenie protokolu o zaznamenaní udalosti.
Záznamy operátora zostávajú na stderr, aby stdout naďalej obsahoval MCP
JSON-RPC.

## Cvičenie

Spustite [offline testovaciu sadu](../solution/README.md#run-without-external-services).
Sledujte v zdrojovom kóde a testoch priebeh jednej úspešnej zostavy a jedného zlyhania databázy.
Potom si načrtnite vlastnú hranicu vrstvy pre vzdialenú identitu autentifikovanú tokenom
bez zmeny rozhrania úložiska.

Porovnajte návrh RLS so zdieľanou schémou a samostatné databázy pre jednotlivých nájomníkov. Rozoberte
počet spojení, migrácie, obnovu zo záloh, chyby operátorov a rozsah dosahu
incidentu. Vysvetlite, prečo vynucovanie skenovania indexov alebo zväčšovanie fondu bez meraní
môže zhoršiť výkon.

Skontrolujte si odpoveď: nastavenie úložiska lokálne pre transakciu zanikne spolu s transakciou,
zatiaľ čo fond môže spojenie použiť znova. Samostatná databáza pre každého nájomníka poskytuje
inú hranicu izolácie, ale vyžaduje viac práce pri zriaďovaní a migráciách.

## Čo ste sa naučili

Zdieľajte infraštruktúru, nie implicitné oprávnenia používateľa.
[Predchádzajúce: úvod](../00-Introduction/README.md) |
[Nasledujúce: zabezpečenie a viacnájomnícke prostredie](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->