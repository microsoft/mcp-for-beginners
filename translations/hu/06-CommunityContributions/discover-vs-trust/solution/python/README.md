# A felfedezés nem ugyanaz, mint a bizalom a Pythonban

> Ez a lecke a következőt célozza meg: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ellenőrizd a helyi regiszterlistát, rögzítsd az ember által jóváhagyott eszközdefiníciókat,
és kezeld az eszközkimenetet idézett adatként. Először olvasd el a [labor áttekintését](../../README.md)
először.

## Előfeltételek és beállítás

Használd a Python 3.13.17-es verzióját. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en//Linuxon ezzel aktiváld `source .venv/bin/activate` helyette. Az egyetlen
rögzített verziójú függőség az MCP SDK 2.3.0. A sémaellenőrzés a `jsonschema`, amelyet az SDK
már telepít.

## Futtatás

```powershell
python -W error client.py
```

Az ügyfél ellenőrzi a(z) `fixtures`fájlban található három listát, elindítja a(z) `server.py` -t
háromszor stdio-n keresztül, és JSON-jelentést ír ki. Hasonlítsd össze a következővel:
[elvárt kimenet](../../README.md#run-the-lab).

A Beta választható feladat opcionális. Minden futtatás egy szabad
`127.0.0.1` porton indítja el a tesztkörnyezetet, majd leállítja:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Fájlok

| Fájl | Cél |
| --- | --- |
| `trust_gate.py` | A listák ellenőrzése, a csomagok egyeztetése, az eredethez kötött engedélyezési lista, a definíciók hash-értékének kiszámítása, az eszközkapu és az idézett kimenet |
| `server.py` | A `MCPServer` tesztkörnyezet. Futtasd a következővel: `--variant trusted` vagy `--variant changed` stdio-n keresztül. A választható feladathoz a `loopback_http` ezen szolgálja ki `127.0.0.1` egy AI Catalog és egy Server Card használatával. |
| `client.py` | háromfutásos útmutató |
| `server_card.py` | A Beta választható feladatának kártyalekérése, ellenőrzése és összehasonlítása a következővel: `server/discover` |
| `server_card_elective.py` | A választható feladatot egy kártyaváltozattal futtatja |
| `skill_gate.py` | A Skills választható feladat gazdagépoldali kapuja: jegyzékellenőrzések, eredethez kötött jóváhagyások, lusta, ellenőrzött beolvasások és `allowed-tools` jogosultságokat ad |
| `fixtures/skills.json` | Három rögzített `skills/list` pillanatfelvétel: megbízható állapot, egy hozzáadott fájl és egy módosított leírás |
| `test_discover_vs_trust.py` | A 37 offline teszt |
| `fixtures/` | Egy érvényes lista, egy érvénytelen lista, egy hibás névterű lista, valamint a helyi csomag metaadatai a hozzájuk tartozó `mcp-name` jelölővel |
| `schema/` | A rögzített regiszter- és Server Card-sémák, a licenceik, valamint [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL-ekkel, commitokkal és SHA-256-kivonatokkal |

## Ellenőrzés

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

A tesztek közül 37 sikeres futását várjuk. A következővel is futtathatod őket:
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

A tesztek nem használnak hálózatot a(z) `127.0.0.1` címen kívül, hitelesítő adatokat sem használnak, és a tesztkörnyezet
sehová sem ír. A legtöbb teszt egy folyamaton belüli szerverhez csatlakozik. A választható feladat
tesztjei egy szabad loopback porton indítják el a HTTP-tesztkörnyezetet, a dokumentált szkriptek
tesztjei futtatják a `client.py` és a `server_card_elective.py` parancsokat alfolyamatként, a figyelmeztetéseket pedig hibaként kezelik.
figyelmeztetések hibaként kezelve.

| Tesztosztály | Mit bizonyít |
| --- | --- |
| `ListingTests` | Az érvényes lista átmegy az ellenőrzésen. Az érvénytelen lista nem felel meg a rögzített sémának, a hibás névterű lista pedig a névtér és a tulajdonjog ellenőrzésén bukik el. A hasonló nevű névtereket, a csomageltéréseket, a hibás npm- vagy OCI-jelölőket, a verziótartományokat és a módosított sémabájtokat a rendszer elutasítja. |
| `DiscoveryIsNotPermissionTests` | Egy felfedezett eszköz csak akkor hívható meg, ha szerepel az engedélyezési listán. `readOnlyHint` nem jelent jóváhagyást. A jóváhagyás a beállított eredethez kötődik, nem `serverInfo`. |
| `ToolPoisoningTests` | A változatlan definíció átmegy az ellenőrzésen. A módosított leírás, az új eszköz vagy a csak megjegyzést érintő változtatás mindaddig blokkolva marad, amíg egy ember jóvá nem hagyja. A módosított kimenet és a beszúrt szöveg az eredetével együtt idézett adat marad. |
| `ServerCardElectiveTests` | Beta választható feladat: a pontos kártya megfelel a(z) `server/discover` és nem ad semmilyen jogosultságot; az eltérő kártya pedig alulmarad a(z) `server/discover`, az érvénytelen kártya nem felel meg a sémának, a loopbacken kívüli sima HTTP-t a rendszer elutasítja, és egy katalógusbejegyzésnek pontosan az alábbiak egyikét kell tartalmaznia: `url` vagy `data`. |
| `DocumentedScriptsTests` | Mindkét szkript fut a(z) `-W error`használatával, semmit sem ír a stderr kimenetre, és kiírja a legfontosabb eredményeket. |

Vissza a [labor áttekintéséhez](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->