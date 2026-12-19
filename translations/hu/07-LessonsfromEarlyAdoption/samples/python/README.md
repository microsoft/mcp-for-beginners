# Futtassa a szemléltető forgatókönyveket

Ez a helyi alkalmazás ügyféltámogatási hivatkozások lekérését,
egészségügyi képzési esetek lekérését és pénzügyi számításokat tesztel a
hivatalos MCP Python SDK-val. Minden tesztadat kitalált. Nem hív meg modellt,
nem küld be jegyet, nem fér hozzá elektronikus egészségügyi nyilvántartáshoz (EHR), nem hoz pénzügyi
döntést, és nem használ külső szolgáltatást.

Ez a lecke az alábbi specifikációt veszi alapul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a helyi gyakorlat a következő leckéhez készült: [A korai bevezetés tanulságai](../../README.md).
Szánjon 10–15 percet a futtatására és áttekintésére, a Python telepítését és
a függőségek letöltését nem számítva.

A kapcsolódó lecke ismerteti a stdio-t, a JSON-RPC-t, a sémákat és az MCP egyéb fogalmait.
Pythonban egy dekorátor függvényt regisztrál a szerveren, egy Pydantic
modell pedig leírja és ellenőrzi a strukturált adatokat.

## Tanulási célok

- Futtassa a klienst, és azonosítsa a három szintetikus eszköz eredményeit.
- Magyarázza el, hogy a lekért prompt miért nem kényszeríti ki önmagában az emberi felülvizsgálatot.

## Követelmények

- Python 3.10 vagy újabb; a példához használt alapverzió a CPython `3.13.17`.
- `mcp==2.3.0`, a verzió rögzítve van a `requirements.txt`.
- `pytest==9.2.0` tesztekhez, a verzió rögzítve van a `requirements-test.txt`.

Az SDK és a protokoll verziója különálló.

## Telepítés és futtatás

Nyisson terminált a repository gyökérkönyvtárában, majd lépjen a mintakönyvtárba:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Windows PowerShellben:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOS vagy Linux rendszeren lépjen a következő könyvtárba: `07-LessonsfromEarlyAdoption/samples/python`,
használja a `python3` parancsot a környezet létrehozásához, futtassa a `export PYTHONUNBUFFERED=1`parancsot, majd
cserélje le a `.\.venv\Scripts\python.exe` értékre `./.venv/bin/python`.
Nincs szükség hitelesítő adatokra. A kliens elindít, majd bezár egy stdio
alfolyamatot; nem hagy hátra figyelő hálózati szolgáltatást.

Sikeres futtatás esetén a kliens többek között az alábbi értékeket tartalmazó JSON-t ad ki:
egyebek mellett:

| Mező | Elvárt érték |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

A tesztparancsnak nullánál több sikeres teszttel és hiba nélkül kell befejeződnie. A
kliens egy futtatás során meghívja a három eszközt, beolvassa az erőforrást, és lekéri
a felülvizsgálati promptot; modellt nem hív meg.

A(z) `server.py` parancsot közvetlenül csak akkor futtassa, ha stdio MCP-klienst csatlakoztat. A parancs
JSON-RPC-t vár a stdin bemeneten; nem interaktív terminálalkalmazás. Soha ne írjon
diagnosztikai üzeneteket a stdout kimenetre, mert az adatfolyam protokollüzeneteket továbbít.

## Hibaelhárítás

- **A Python nem található:** Telepítse a Pythont, majd nyissa meg újra a terminált; a
  `python --version` (vagy a `python3 --version` macOS/Linux) paranccsal ellenőrizheti.
- **Nem telepíthető egy függőség:** Ellenőrizze a hálózati hozzáférést és a csomag
  elérhetőségét, majd futtassa újra a telepítési parancsot a mintakönyvtárban. A
  követelményfájlok rögzítik a közvetlen függőségek verzióját, de nem minden tranzitív csomagét.
- **Nem található egy modul:** A telepítési és a kliensparancsot is a
  virtuális környezet Pythonjával futtassa, ne a rendszerinterpreterrel.
- **Úgy tűnik, a szerver várakozik:** Állítson le egy közvetlenül elindított `server.py` folyamatot a
  Ctrl+C billentyűkombinációval, és inkább a `client.py` parancsot futtassa. A szerver protokollüzeneteket vár a
  stdin bemeneten, nem begépelt parancsokat.
- **`server/discover` időtúllépés történik:** Ellenőrizze, hogy a `PYTHONUNBUFFERED=1` be van-e állítva a
  terminálban, majd próbálja újra futtatni a klienst. Nem ismert, hogy ez segít-e: az SDK
  nem adja át ezt a változót a szerver alfolyamatának, és akkor is előfordult időtúllépés,
  amikor be volt állítva. Ha a probléma továbbra is fennáll, jegyezze fel a teljes hibaüzenetet, a Python verzióját,
  valamint a telepített csomagok verzióit. A nem rögzített tranzitív függőségek eltérhetnek
  az egyes telepítések között.
- **Egy teszt sikertelen, vagy eltér a kimenet:** Ellenőrizze a Python és a telepített SDK
  verzióját, és olvassa el a jelentett hibaüzenetet.

## A megvalósítás áttekintése

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) eszközöket, egy erőforrást és egy promptot regisztrál a
`MCPServer` dekorátorokkal. A Pydantic-modellek strukturált eszközkimeneti sémákat állítanak elő.
A Python `Literal` típusok meghatározott értékekre korlátozzák a támogatási és egészségügyi bemeneteket; a decimális karakterlánc-sémák korlátozzák a pénzügyi bemeneteket. A szerver
érvénytelen bemenet esetén explicit eszközhibákat ad vissza. Az eszközannotációk leírják a működést,
de nem biztosítanak és nem kényszerítenek ki engedélyeket.
azonban nem adnak engedélyt és nem kényszerítik ki azt.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) a környezet saját `sys.executable` modulját használja az
alfolyamhoz. Ebben az SDK-ban csak a rögzített kliensmód biztosít szintetikus felderítést,
ezért explicit módon elküldi a(z) `server/discover`értéket, ellenőrzi a visszakapott verziókat,
és átveszi a valódi eredményt. A gyorsítótárazott felderítést nem fogadja el bizonyítékként.

[tesztek/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) mindkét támogatási témát,
az egészségügyi esetet, az összes meghirdetett primitívet, a pontos veszteség- és kerekítési
határokat, az érvénytelen argumentumokat, a hiányzó erőforrás- `-32602`hibát, a dokumentált
klienst, a nyers modern eredmény metaadatait és a nem támogatott verzióval kapcsolatos hibát `-32022`.

## Eredet és korlátozások

A regisztráció az alábbi hivatalos forrás alapján történik:
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Eszköz- és erőforráspélda](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Prompt-példa](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Kliensmegvalósítás](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [A felderítési és átvételi folyamat megvalósítása](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

A tartományhoz tartozó tesztadatok és számítások eredeti oktatási példák, nem másolt
ügyfélmegvalósítások vagy klinikai/pénzügyi modellek. Csak a helyi stdio működését
teszteltük. A HTTP-t, a hitelesítést, az üzembe helyezést, a modellirányítást, a megfelelőséget, a külső
szervereket és a nem Windows rendszeren történő futtatást nem teszteltük. Az SDK régi
kompatibilitása nincs letiltva, és ezek a tesztek nem fedik le.

## Összefoglalás és következő lépések

Térjen vissza a(z) [három forgatókönyvhöz](../../README.md#three-illustrative-scenarios)
és vesse össze a leírásukat a kimenettel. A minta szintetikus adatokat és egy felülvizsgálati
promptot kér le; nem kényszeríti ki a jóváhagyást, és nem hív meg modellt. Ezután
próbálja ki a kapcsolódó leckében található tudásellenőrző feladatot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->