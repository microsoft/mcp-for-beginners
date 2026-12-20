# Implementácia servera MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Tento [zdieľaný zdrojový kód](../../../../11-MCPServerHandsOnLabs/solution/server.py) používa
vysokoúrovňovú `MCPServer` triedu oficiálneho SDK
Vyhraďte si 45–90 minút bez času na prípravu. Dokončite [laboratórium 04](../04-Database/README.md)
a nakonfigurujte obmedzený databázový účet, aby ste mohli spustiť skutočného klienta. Tieto
offline testy protokolu vyžadujú iba [miestne nastavenie](../solution/README.md#run-without-external-services).

## Ciele vzdelávania

- Vytvoriť organizovaný server MCP pomocou aktuálneho oficiálneho SDK.
- Integrovať združovanie pripojení a explicitné spracovanie chýb.
- Vytvoriť nástroje na introspekciu schémy a vykonávanie dotazov.
- Obmedziť kontext RLS na jednu operáciu.
- Pridať kontroly stavu a pozorovateľnosť.
- Testovať lokálne a pripojiť kompatibilného hostiteľa VS Code.

## Preskúmajte kompozičné korene

Továreň [servera](../../../../11-MCPServerHandsOnLabs/solution/server.py) prijíma `Repository`,
`Embedder`, ako aj dôveryhodný `Principal`a registruje päť nástrojov v stabilnom poradí.
Produkčný `main` vytvára tieto závislosti v rámci životného cyklu SDK;
testy vkladajú externé hranice, no stále používajú skutočný smerovač SDK.

Dva kľúčové importy skopírované z testovaného zdrojového kódu sú:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` je viazaný na požiadavku. Poskytuje aktuálne metadáta protokolu a vstupné odpovede MRTR
Nie je to miesto na uchovávanie používateľovho/výberu predajne
pre budúce volania a jeho pomocné funkcie na odosielanie oznámení protokolu o záznamoch udalostí sú zastarané od
roku 2026-07-28; namiesto toho zapisujte do protokolu pomocou modulu Pythonu `logging` a smerujte výstup na stderr.

`dependencies` V súbore [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) sa otvára a zatvára fond pripojení asyncpg, poverenie Entra a klient HTTP. Pri spustení sa odmietajú roly superpoužívateľa a
rolí
`BYPASSRLS` za behu. Postupujte podľa [laboratória 04](../04-Database/README.md) a overte, že
rola zároveň nie je vlastníkom a má iba zamýšľané oprávnenia.

## Najprv objavte nástroje

Spustite [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), nie zastaranú inicializačnú sekvenciu.
Používa `Client(..., mode="2026-07-28")` a explicitne odosiela
`client.session.send_discover("2026-07-28")` predtým, než `client.call_tool`.
Overuje odpoveď pomocou `types.DiscoverResult.model_validate`, prevezme
tento výsledok a kontroluje, či `client.session.protocol_version` je `2026-07-28`.
V SDK 2.3.0 režim pevne nastavenej konfigurácie vopred načíta syntetické údaje na zisťovanie: samotné volanie
`client.session.discover()` servera môže vrátiť túto vyrovnávaciu pamäť bez kontaktovania
Odoslaním požiadavky explicitne overíte skutočnú podporu servera.

SDK vytvára vyhradené metadáta pre každú požiadavku a serializuje polia Pythonu
snake_case do názvov protokolu. Úspešné odpovede prenášané po sieti obsahujú
`resultType: "complete"`; odpovede MRTR obsahujú `resultType: "input_required"`.
Nepodporované verzie zlyhajú s chybou `-32022`, ako ukazuje test prenosu.

Nepridávajte možnosti inicializácie/relácie pripojenia. Argumenty predajne a dátumu
patria ku každej požiadavke. Aplikácia zámerne používa stdio na miestne cvičenie;
vzdialené pripojenie cez Streamable HTTP vyžaduje samostatnú
[autorizačnú hranicu](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Spustite aplikáciu

Najprv dokončite [nastavenie](../solution/README.md) a pripravte databázu.
V adresári `solution`, s nastavenými dôveryhodnými hodnotami prostredia:

```powershell
.\.venv\Scripts\python.exe client.py
```

Týmto sa server spustí ako podriadený proces, zistia sa jeho možnosti a vyžiada sa
správa pre Seattle za obdobie `[2026-01-01, 2027-01-01)`. Pri syntetických počiatočných údajoch
správa obsahuje bundu do dažďa, dva kusy a výnos `"160.00"`. Chyby spôsobia, že
klient skončí s chybou namiesto toho, aby vytlačil prázdny „úspešný“ výsledok.

Ak má proces spúšťať iný hostiteľ, nakonfigurujte ho tak, aby spustil `server.py`
ho s rovnakým virtuálnym prostredím. Nevypisujte manuálne bannery ani diagnostické
údaje na stdout; prenos stdio spravuje stdout. Záznamy sa zapisujú na stderr.

## Skontrolujte stav a chyby

`health(store_id)` autorizuje predajňu a kontroluje databázu rovnakou cestou s rozsahom jednej transakcie
ako nástroje na prácu s údajmi. Nie je to verejný, neautentifikovaný
koncový bod na správu. `schema(store_id)` vracia metadáta tabuliek/a stĺpcov
viditeľné pre obmedzenú rolu, nie obsah zákazníckych záznamov.

Pred pripojením externých služieb spustite offline testy protokolu:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testy spúšťajú každý nástroj cez smerovanie oficiálneho SDK a nezávisle kontrolujú surový
protokol stdio. Nepotvrdzujú pripravenosť živej databázy.

## Precvičte si

Sledujte `sales_summary` dekorátor, schému, overenie argumentov, kontrolu
hlavnej identity, volanie úložiska a serializovaný výsledok. V adresári `solution`, spustite
existujúci test neplatnej požiadavky:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Skontrolujte prípad rozsahu dátumov a potvrďte, že test overuje nulový počet volaní závislostí.
Porovnajte chybu nástroja s chybou protokolu pri nepodporovanej revízii.

Overte si porozumenie: neplatný rozsah dátumov je chyba nástroja; nepodporovaná
verzia protokolu sa odmietne na hranici protokolu s chybou `-32022`.

## Čo ste sa naučili

SDK zabezpečuje mechaniku protokolu; aplikačný kód poskytuje obmedzené
operácie a autorizáciu. [Predchádzajúca lekcia: návrh databázy](../04-Database/README.md) |
[Nasledujúca lekcia: vývoj nástrojov](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->