# MCP-kiszolgáló megvalósítása

Ez a lecke a következőt célozza [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPython **3.13.17**, **mcp 2.3.0**, és az opcionális Inspector **2.18.0**.
A [megosztott forráskód](../../../../11-MCPServerHandsOnLabs/solution/server.py) a hivatalos SDK
magas szintű `MCPServer` osztályát használja.
A beállítási időt nem számítva 45–90 percet szánjon rá. Végezze el a következőt: [lab 04](../04-Database/README.md)
és állítsa be a korlátozott adatbázis-bejelentkezést a valódi kliens futtatásához. Az
offline protokolltesztekhez csak a [helyi beállítás](../solution/README.md#run-without-external-services).

## Tanulási célok

- Készítsen rendezett MCP-kiszolgálót az aktuális hivatalos SDK-val.
- Integrálja a kapcsolatkészletezést és a kifejezett hibakezelést.
- Készítsen sémavizsgálati és lekérdezés-végrehajtási eszközöket.
- Korlátozza az RLS-kontextust egyetlen műveletre.
- Adjon hozzá állapotellenőrzéseket és megfigyelhetőséget.
- Tesztelje helyben, majd csatlakozzon egy kompatibilis VS Code-gazdagéphez.

## Ismerje meg a kompozíciós gyökereket

A [kiszolgálógyár](../../../../11-MCPServerHandsOnLabs/solution/server.py) a következőt fogadja el `Repository`, egy
`Embedder`és egy megbízható `Principal`. Öt eszközt regisztrál rögzített sorrendben.
Az éles `main` az SDK élettartama alatt hozza létre ezeket a függőségeket; a
tesztek külső határolókat injektálnak, de továbbra is a valódi SDK-útválasztót használják.

A két fontos import, átvéve a tesztelt forráskódból:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` kéréshez kötött. Aktuális protokoll-metaadatokat és MRTR
bemeneti válaszokat biztosít. Nem alkalmas arra, hogy egy felhasználó/tárolóválasztását megőrizze a későbbi
hívásokhoz, a protokoll naplóértesítési segédfüggvényei pedig elavultak a
2026-07-28-as verzióban; naplózáshoz használja a Python `logging` modulját, amely az stderr-re ír.

`dependencies` A [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) megnyitja és lezárja az asyncpg-kapcsolatkészletet, az
Entra-hitelesítő adatot és a HTTP-klienst. Indításkor elutasítja a superuser és a
`BYPASSRLS` futásidejű szerepköröket. Kövesse a [lab 04](../04-Database/README.md) útmutatását annak biztosításához,
hogy a szerepkör ne legyen tulajdonos, és csak a szándékolt jogosultságokkal rendelkezzen.

## Felfedezés az eszközök meghívása előtt

Futtassa a [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)fájlt, ne egy örökölt inicializálási sorrendet.
A `Client(..., mode="2026-07-28")` parancsot használja, és kifejezetten elküldi a
`client.session.send_discover("2026-07-28")` kérést a `client.call_tool`.
válaszát ellenőrzi a következővel: `types.DiscoverResult.model_validate`, átveszi
az eredményt, majd ellenőrzi, hogy a `client.session.protocol_version` értéke `2026-07-28`.
Az SDK 2.3.0-ban a rögzített mód előre betölti a szintetikus felfedezési adatokat: a
`client.session.discover()` önmagában visszaadhatja ezt a gyorsítótárat anélkül, hogy kapcsolatba lépne a
kiszolgálóval. A kérés kifejezett elküldése igazolja a kiszolgáló tényleges támogatását.

Az SDK kérésenként hozza létre a fenntartott metaadatokat, és a Python
snake_case mezőket protokollnevekre szerializálja. A sikeres wire-válaszok a következőt tartalmazzák:
`resultType: "complete"`; az MRTR-válaszok pedig a következőt tartalmazzák: `resultType: "input_required"`.
A nem támogatott verziók hibát adnak `-32022`formában, ahogy azt a wire-teszt is megfigyelte.

Ne adjon hozzá kapcsolati/munkamenet-inicializálási beállításokat. A tároló- és dátumargumentumok
minden egyes kéréshez tartoznak. Az alkalmazás szándékosan stdio-t használ a helyi gyakorlathoz;
a távoli Streamable HTTP-hez külön
[engedélyezési határ](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Az alkalmazás futtatása

Először végezze el a [beállítást](../solution/README.md) és készítsen elő egy adatbázist.
A `solution`parancsból, megbízható környezeti értékeket megadva:

```powershell
.\.venv\Scripts\python.exe client.py
```

Ez gyermekfolyamatként indítja el a kiszolgálót, felderítést végez, majd lekéri a
Seattle-i jelentést a következőhöz: `[2026-01-01, 2027-01-01)`. A szintetikus kezdőadatokkal
a jelentésben Rain jacket szerepel, két darabban, a bevétel pedig `"160.00"`. Hiba esetén
a kliens hibával leáll, ahelyett hogy üres „sikeres” eredményt írna ki.

Ahhoz, hogy egy másik gazdagép elindíthassa a folyamatot, állítsa be úgy, hogy a következőt futtassa: `server.py`
ugyanazzal a virtuális környezettel. Ne írjon ki kézzel bannereket vagy diagnosztikai
adatokat a stdout-ra; a stdio-átvitel kezeli a stdout-ot. A naplózás az stderr-re ír.

## Állapot és hibák vizsgálata

`health(store_id)` engedélyezi az áruházat, és az adatbázist ugyanazon az
tranzakció hatókörébe tartozó útvonalon ellenőrzi, mint az adatkezelő eszközök. Ez nem nyilvános, hitelesítés nélküli
adminisztrációs végpont. `schema(store_id)` táblák/oszlopainak metaadatait adja vissza
amelyek a korlátozott szerepkör számára láthatók, nem pedig az ügyfélrekordok tartalmát.

A külső szolgáltatások csatlakoztatása előtt futtassa az offline protokollteszteket:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

A tesztek minden eszközt a hivatalos SDK-útválasztáson keresztül futtatnak, és külön ellenőrzik a nyers
stdio-protokollt. Nem igazolják az éles adatbázis készenlétét.

## Gyakorlás

Kövesse végig a `sales_summary` dekorátort, a sémát, az argumentum-ellenőrzést, a principal
ellenőrzést, a repository-hívást és a szerializált eredményt. A `solution`helyről futtassa a
meglévő érvénytelenkérés-tesztet:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Vizsgálja meg a dátumtartomány esetét, és erősítse meg, hogy a teszt ellenőrzi: nem történik függőséghívás.
Hasonlítsa össze az eszközhibát a nem támogatott revízió miatti protokollhibával.

Ellenőrizze a tudását: az érvénytelen dátumtartomány eszközhiba; a nem támogatott
protokollverziót a protokollhatáron a következővel utasítja el: `-32022`.

## A tanultak

Az SDK biztosítja a protokollmechanikát; az alkalmazáskód biztosítja a korlátozott
műveleteket és az engedélyezést. [Előző: adatbázis-tervezés](../04-Database/README.md) |
[Következő: eszközfejlesztés](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->