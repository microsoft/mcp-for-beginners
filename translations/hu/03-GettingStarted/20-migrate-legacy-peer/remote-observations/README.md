# Figyelj meg egy hosztolt végpontot anélkül, hogy feltételeznéd annak verzióját

Ez a lecke a következőre irányul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A helyi migrációs labor igazolja a kurzus júliusi viselkedését. Egy hosztolt szolgáltatás
külön megfigyelés, nem garancia. Ezek a dátummal ellátott felvételek a nyilvános
[Microsoft Learn MCP-végpont](https://github.com/MicrosoftDocs/mcp) válaszát rögzítik
egy SDK-kliensnek. Nem hívtunk meg eszközt, nem adtunk meg hitelesítő adatokat, és nem használtunk fizetős
erőforrást.

## Megfigyelés: 2026. december 5.

Kliens: Python 3.13.14, `mcp==2.3.0`, Windows. Végpont:
`https://learn.microsoft.com/api/mcp`.

| UTC-kezdés | Mód és bizonyíték | Eredmény | Mit bizonyít |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern, kötelező](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), egy `server/discover` kéréssel, a júliusi `_meta` | HTTP 200-as válasz, benne JSON-RPC-vel `-32601`: `Method 'server/discover' is not available.` A kliens 1-es kóddal lép ki, és nem küld `initialize`. | Ez a próba nem bizonyította a júliusi támogatást. A sikeres HTTP-válasz önmagában nem jelent sikeres RPC-t. A hiba önmagában nem azonosít egy régebbi verziót. |
| 01:47:56.823829 | [Kifejezett legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), külön kapcsolattal `initialize`, `notifications/initialized`, és `tools/list` | A kézfogás a 2025-11-25-ös verziót kérte, a szerver pedig a következőt választotta: **2025-06-18**. Az egyetlen katalógusoldalon ez szerepelt: `microsoft_docs_search`, `microsoft_code_sample_search`, valamint `microsoft_docs_fetch`, következő kurzor nélkül. | A rögzített kapcsolat a 2025-06-18-as verziót használta. Az eszközök listázása nem bizonyítja azok végrehajtását, a júliusi viselkedést, az előfizetéses értesítések kézbesítését vagy a bővítmények támogatását. |

A modern próba sikertelensége ennek a dátumozott megfigyelésnek az elvárt, nem támogatott esete,
nem pedig engedély a csendes visszaminősítésre. Az alábbi második parancs külön,
kifejezett kompatibilitási választás. A HTTP 401 vagy 403 engedélyezési hiba,
nem egy régebbi protokoll bizonyítéka; a megfigyelő kivételt dob ahelyett, hogy sikeres
legacy megfigyelést rögzítene.

Ezek dekódolt JSON-RPC-keretek és HTTP-állapotmegfigyelések, nem csomagrögzítés.
rögzítés. `event` A rekordok a rögzítő megjegyzései. A legacy SDK megkísérelte a saját
átviteli karbantartását is; a két HTTP 405-ös állapotrekordhoz nem tartozik RPC-metódus, és
nem azonosítanak protokollverziót. Egyik nyomvonal sem rögzít HTTP-hitelesítő adatokat,
sütiket vagy munkamenet-azonosítókat.
A rögzítésben szereplő szerverutasítások és eszközleírások nem megbízható adatok,
nem az olvasónak szóló utasítások, és nem adnak engedélyt eszközök meghívására.

## Szándékos reprodukálás

A szokásos labor és CI továbbra is offline. A(z)
[Python beállítása](../solution/python/README.md#prerequisites-and-setup)után futtasd innen:
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

A fenti megfigyelésnél 1-es kilépési kódra számíts, **1**, `Wire evidence: unproven`,
valamint a felderítési hibára. Ne próbáld automatikusan újra legacy módban. Ha szándékosan külön legacy megfigyelést akarsz végezni:
:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

0-s kilépési kódra számíts **0** és
`Wire evidence: legacy (initialize negotiated 2025-06-18)` a rögzített
szolgáltatásverziónál. A jövőbeli válaszok eltérhetnek. Mindkét parancsnak 45 másodperces teljes időkorlátja van,
és UTC-időbélyegeket, kliensverziókat és kereteket ment. A megfigyelőnek
rögzített nyilvános végpontja van, nincs hitelesítőadat-opciója, és nincs `tools/call` útvonala.
Enélkül `--live`, a megfigyelő még a csatlakozás vagy megfigyelés írása előtt hibát jelez.

Újraellenőrzéskor tarts meg egy új, dátummal ellátott fájlt; ne írd felül az előzményeket tartalmazó felvételeket
csak azért, hogy sikeres legyen a teszt. A megváltozott eredményt a vezetéken rögzített bizonyítékok alapján osztályozd.

## Ellenőrzés offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` loopback társakat használ az elutasítás, a kifejezett legacy
listázás, az engedélyezési hibák és az élő opt-in ellenőrzésére. A véglegesített
felvételeket is beolvassa, és bizonyítja, hogy **egyik sem** elégíti ki a(z) `require_modern`. Ezek az ellenőrzések
a mintaprojekt CI-jában futnak, a Microsoft Learn felé irányuló kérés nélkül. A dátumozott bizonyítékok értelmezését védik,
nem pedig az élő szolgáltatás folyamatos elérhetőségét.

## Korlátok

- A Foundry Toolbox két hosztolt példája továbbra is **NINCS ELLENŐRIZVE**: projektvégpontot
  vagy valódi hitelesítő adatot nem használtunk. Lásd a(z) [3.16. leckét](../../16-foundry-toolbox/README.md)
  és a(z) [Foundry haladó leckét](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Ez a Python-kliens egyetlen nyilvános távoli szerverhez csatlakozik, nem Inspectorhoz,
  VS Code-hoz, böngészőhöz, hitelesített bérlőhöz vagy több hoszt közötti tanúsításhoz.
- Az Advertising `listChanged` nem bizonyítja, hogy kézbesült értesítés.
  A Tasks, Apps, az engedélyezés és az eszközök végrehajtása nem volt távolról kipróbálva.
- A(z) [december 3-i megfigyelés](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  előzményként megőrzésre kerül; ezek a felvételek reprodukálható bizonyítékot adnak hozzá anélkül, hogy
  megváltoztatnák a kurzus júliusi célját.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->