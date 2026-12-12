# Implementácia servera MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Zdieľaný [zdrojový kód](../../../../11-MCPServerHandsOnLabs/solution/server.py) používa oficiálny SDK
vysokoúrovňovú `MCPServer` triedu.
Počítajte s 45–90 minútami bez času na nastavenie. Dokončite [laboratórium 04](../04-Database/README.md)
a nakonfigurujte obmedzené prihlasovacie údaje do databázy, aby ste mohli spustiť skutočného klienta. Na
offline protokolové testy stačí [lokálne nastavenie](../solution/README.md#run-without-external-services).

## Ciele vzdelávania

- Vytvoriť organizovaný server MCP pomocou aktuálneho oficiálneho SDK.
- Integrovať združovanie pripojení a explicitné spracovanie chýb.
- Vytvoriť nástroje na introspekciu schémy a vykonávanie dotazov.
- Obmedziť kontext RLS na jednu operáciu.
- Pridať kontroly stavu a pozorovateľnosť.
- Testovať lokálne a pripojiť kompatibilného hostiteľa VS Code.

## Preskúmajte miesta skladania komponentov

Továreň [servera](../../../../11-MCPServerHandsOnLabs/solution/server.py) prijíma `Repository`,
`Embedder`a dôveryhodný `Principal`. Registruje päť nástrojov v stabilnom poradí.
Produkčný kód `main` vytvára tieto závislosti počas životného cyklu SDK;
testy vkladajú externé hranice, no stále používajú skutočný smerovač SDK.

Dva kľúčové importy, skopírované z testovaného zdrojového kódu, sú:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` je viazaný na požiadavku. Poskytuje aktuálne metadáta protokolu a MRTR
odpovede na vstupné požiadavky. Nie je miestom na uchovávanie výberu používateľa/obchodu pre budúce
volania a jeho pomocné funkcie na odosielanie oznámení o protokolovom logovaní sú zastarané od
2026-07-28; namiesto toho zapisujte logy cez modul Pythonu `logging` do stderr.

`dependencies` V [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) otvára a zatvára fond pripojení asyncpg, poverenie Entra a klienta HTTP. Pri spustení sa odmietnu roly superuser a
runtime. Postupujte podľa
`BYPASSRLS` laboratórium 04 [aby ste sa uistili, že](../04-Database/README.md) rola tiež nie je vlastníkom a má iba zamýšľané oprávnenia.
Objavujte pred volaním nástrojov

## Spustite

client.py [nie](../../../../11-MCPServerHandsOnLabs/solution/client.py)zastaranú inicializačnú sekvenciu.
Používa `Client(..., mode="2026-07-28")` a explicitne odosiela
`client.session.send_discover("2026-07-28")` pred `client.call_tool`.
Odpoveď overuje pomocou `types.DiscoverResult.model_validate`, preberá
tento výsledok a kontroluje, či `client.session.protocol_version` je `2026-07-28`.
V SDK 2.3.0 režim fixed vopred načíta syntetické údaje zisťovania: samotné volanie
`client.session.discover()` môže vrátiť túto vyrovnávaciu pamäť bez kontaktovania
servera. Explicitným odoslaním požiadavky sa potvrdí skutočná podpora servera.

SDK vytvára rezervované metadáta pre každú požiadavku a serializuje polia Pythonu
snake_case na názvy protokolu. Úspešné odpovede po vodiči obsahujú
`resultType: "complete"`; odpovede MRTR obsahujú `resultType: "input_required"`.
Nepodporované verzie spôsobia chybu s `-32022`, ako ukázal test cez vodič.

Nepridávajte možnosti inicializácie pripojenia/ani relácie. Argumenty obchodu a dátumu
patria každej požiadavke. Aplikácia zámerne používa stdio na lokálne cvičenie; vzdialený Streamable HTTP vyžaduje samostatnú
autorizačnú hranicu
[Spustite aplikáciu](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Dokončite

nastavenie [a najprv pripravte databázu.](../solution/README.md) Z
, s dodanými dôveryhodnými hodnotami prostredia: `solution`Týmto sa server spustí ako podriadený proces, vykoná jeho zisťovanie a vyžiada správu pre Seattle pre

```powershell
.\.venv\Scripts\python.exe client.py
```

. Pri syntetických testovacích údajoch
správa obsahuje položku Rain jacket, dva kusy, výnos `[2026-01-01, 2027-01-01)`. Chyby spôsobia, že
klient zlyhá namiesto vypísania prázdneho „úspešného“ výsledku. `"160.00"`Ak chcete umožniť inému hostiteľovi spustiť proces, nakonfigurujte ho tak, aby vykonal
v tom istom virtuálnom prostredí. Nevypisujte manuálne bannery ani diagnostické údaje na stdout; prenos stdio vlastní stdout. Záznamy sa zapisujú na stderr.

Kontrola stavu a zlyhaní `server.py`
autorizuje predajňu a kontroluje databázu tou istou
cestou viazanou na transakciu ako dátové nástroje. Nie je to verejný, neautentifikovaný

## administračný koncový bod.

`health(store_id)` vracia metadáta tabuliek
a stĺpcov
viditeľných obmedzenej role, nie obsah zákazníckych záznamov. `schema(store_id)` Pred pripojením externých služieb spustite offline protokolové testy:/Testy spúšťajú každý nástroj cez oficiálne smerovanie SDK a nezávisle kontrolujú nespracovaný
protokol stdio. Nepotvrdzujú pripravenosť živej databázy.

Precvičte si

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Sledujte
dekorátor, schému, validáciu argumentov, kontrolu identity používateľa, volanie úložiska a serializovaný výsledok. V

## , spustite

existujúci test neplatnej požiadavky: `sales_summary` Skontrolujte prípad rozsahu dátumov a potvrďte, že test overuje, že nedošlo k volaniu závislostí.
Porovnajte chybu nástroja s chybou protokolu pri nepodporovanej revízii. `solution`Overte si porozumenie: neplatný rozsah dátumov je chyba nástroja; nepodporovaná
verzia protokolu sa odmietne na hranici protokolu pomocou

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Čo ste sa naučili
SDK zabezpečuje mechaniku protokolu; kód aplikácie zabezpečuje ohraničené

operácie a autorizáciu.
Predchádzajúce: návrh databázy `-32022`.

## Ďalej: vývoj nástrojov

SDK zabezpečuje mechaniku protokolu; kód aplikácie zabezpečuje ohraničené
operácie a autorizáciu. [Predchádzajúce: návrh databázy](../04-Database/README.md) |
[Ďalej: vývoj nástrojov](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->