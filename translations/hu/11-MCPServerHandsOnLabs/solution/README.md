# Kiskereskedelmi adatbázis- és lekérdezési megoldás

Ez a lecke a következőkre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a következőket: **CPython 3.13.17**, **mcp 2.3.0**, és opcionálisan **Inspector 2.18.0**.
Ez a közös, futtatható alkalmazás a következőkhöz készült:
[a 11. modul mind a 13 laborjához](../README.md). Kezdje a
[bevezetővel](../00-Introduction/README.md), majd ezt az útmutatót használja a beállításhoz.
A laborok egyenként 45–90 percet vesznek igénybe, a beállítást, letöltéseket és az erőforrások létrehozását nem számítva.

## Mit fog létrehozni

Az alkalmazás csak olvasható állapot-, séma-, értékesítési összesítő- és szemantikus/hibrid keresési
és ajánlási eszközöket tesz elérhetővé. A kiszolgáló a hivatalos `MCPServer` routert használja.
A kliensek kifejezetten felderítik az eszközöket a következővel: `mode="2026-07-28"`. Ha nincs kiválasztva áruház,
több oda-vissza fordulós kérést használ (MRTR): a kiszolgáló bemenetet kér, a kliens pedig
a válasszal próbálkozik újra. A tesztek a befejezett és a bemenetet igénylő eredményeket vizsgálják
a tényleges stdio-kapcsolaton.

Éles környezetben PostgreSQL-t használ/pgvectorral és Azure OpenAI-jal a Microsoft Foundryban.
A tesztek konstruktorinjektálással csak ezeket a külső határokat helyettesítik.
Nincs éles környezetre szánt mockkapcsoló, álvektoros tartalékmegoldás, tetszőleges SQL-eszköz,
vagy hitelesítés nélküli HTTP-figyelő.

## Futtatás külső szolgáltatások nélkül

A tárház gyökeréből, PowerShellben:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Ellenőrizze, hogy a Python ezt jelzi: `3.13.17`macOS-en és/Linuxon cserélje le a következőre:
`.venv/bin/python` és használja a megfelelő shellszintaxist.

A tesztkövetelmények a futásidejű követelményeket is tartalmazzák. Minden közvetlen futásidejű
verzió rögzítve van a következő fájlban: [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). A tesztkövetelmények
egy PostgreSQL-elemzőt is telepítenek az SQL-szintaxis ellenőrzéséhez. Nincs szükség felhőbe való bejelentkezésre,
adatbázisra, Docker-démonra, fizetős szolgáltatásra vagy asztali gazdagépre.

Ha nincs megadva `TEST_DATABASE_URL` egyértelműen kihagyja az élő adatbázis-tesztet. Egy
sikeres offline futásban nincs sikertelen teszt; a kihagyás nem ellenőrzi az RLS-t.
Az offline álmegvalósítások kizárólag tesztkódok a következő fájlokban: `tests/fakes.py` és
`tests/stdio_server.py`; ezeket ne indítsa el éles kiszolgálóként.

## A valódi alkalmazás konfigurálása

Tekintse át a következőt: [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Ha szeretné, másolja a helyi környezetébe, de vegye figyelembe, hogy
a Python nem tölti be `.env` automatikusan. Az értékeket a shellen
vagy a gazdagépen keresztül adja meg. Soha ne véglegesítsen kitöltött kapcsolati karakterláncokat vagy tokeneket.

| Beállítás | Jelentés |
| --- | --- |
| `DATABASE_URL` | Korlátozott, jelszóval védett aszinkron asyncpg PostgreSQL DSN; nem üzembe helyezői/superuser-bejelentkezés |
| `ALLOWED_STORES` | A megbízható helyi operátor által kiválasztott, vesszővel elválasztott áruházazonosítók, például `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opcionális a keresési/adatbetöltésig: HTTPS-erőforrás-végpont projektútvonal nélkül |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | A tényleges, kompatibilis beágyazási üzembe helyezés neve |
| `EMBEDDING_DIMENSIONS` | `1536`, a sémának és az adapternek megfelelően |
| `INGEST_DATABASE_URL` | Kizárólag operátori adatbetöltési DSN; soha ne adja meg MCP-hosztnak |
| `TEST_DATABASE_URL` | Opcionálisan használt, előre feltöltött, eldobható adatbázis a korlátozott futásidejű bejelentkezéssel |

Ez egy **helyi stdio bizalmi határ**. Ne fogadjon el `ALLOWED_STORES` értékeket a
eszközhívóktól, kliensmetaadatokból vagy nem ellenőrzött HTTP-fejlécekből. Távoli/többfelhasználós
kiszolgálás esetén fejezze be a [kiegészítő hitelesítési tervet](../02-Security/README.md)
mielőtt figyelőt tenne elérhetővé.

## PostgreSQL üzembe helyezése

Használjon új, dedikált, eldobható adatbázist, amelyben elérhető a pgvector, és állítsa be a megfelelő
jelszó-,/TLS- és/hálózati konfigurációt. Üzembe helyező operátorként alkalmazza a
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) fájlt egyszer, majd a [seed.sql fájlt](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Kövesse [az adatbázis-labort](../04-Database/README.md) a szerepkörök/és jelszavak beállításának lépéseihez.

A séma csak SELECT jogosultságú `mcp_reader` szerepkört hoz létre, és minden bérlőtáblán kikényszeríti az RLS-t
táblákon. Adjon az alkalmazásnak külön, nem tulajdonosi bejelentkezést, amely örökli ezt a szerepkört. Soha ne
adjon neki superuser-, `BYPASSRLS`írási jogosultságot vagy tetszőleges séma létrehozására vonatkozó jogot.
Az indítás megtagadja a nyilvánvaló megkerülő szerepköröket; az adatbázis-jogosultságok/tulajdonosi beállítását továbbra is
operátori felülvizsgálatnak és éles ellenőrzésnek kell megelőznie.

A kezdőadatok szintetikusak, az összegek ismertek: a seattle-i esőkabátok bevétele
`"160.00"` két darab esetén; a redmondi kerti kesztyűk bevétele `"36.00"` három darab esetén.
A kezdőszkript nem talál ki beágyazásokat.

## Futtatás valódi függőségekkel

Ha a `DATABASE_URL` és a `ALLOWED_STORES=seattle` rendelkezésre áll, futtassa:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Adja meg a teljes futásidejű DSN-t a maszkolt promptnál, például
`postgresql://zava_app:<password>@<host>:5432/zava_lab` a tényleges
jelszóval és hoszttal. A jelszó fenntartott karaktereit százalékkódolja
a PostgreSQL-kapcsolati URI-k által megkövetelt módon. Ne illesszen be hitelesítő adatokat verziókövetett
fájlba vagy hibajegybe.
Az így létrejövő környezeti változó olvasható ennek a folyamatnak és a
gyermekeinek; megbízható terminált használjon, és ha végzett, törölje a változót a következővel:
`Remove-Item Env:DATABASE_URL`.

A kliens ennek a környezetnek a Pythonját használja az indításhoz `server.py`, kifejezetten
felderíti az eszközöket, és lekéri a seattle-i értékesítési jelentést. A
kiszolgáló parancsa `python server.py` ezzel a virtuális környezettel.
MCP stdio-bemenetre vár; ez nem böngésző-URL.

Csak a kereséshez és az adatbetöltéshez szükséges Foundry-konfiguráció. Használja
[a keresési labort](../07-Semantic-Search/README.md) a külön szolgáltatói
identitás hozzáférésének megadásához, valódi vektorok létrehozásához a következővel: `python ingest.py`, majd hasonlítsa össze a
szemantikus,/hibrid és/ajánlási eredményeket. A modell módosítása kompatibilis
újratöltést igényel a vektorterek keverése helyett.

## A valódi PostgreSQL-izoláció ellenőrzése

Állítsa be a `TEST_DATABASE_URL` értékét a korlátozott futásidejű bejelentkezésre a már előre feltöltött
dedikált adatbázishoz. Ezután futtassa innen: `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Először állítsa be a `DATABASE_URL` értékét a fenti maszkolt prompt használatával. Az éles tesztnek szüksége van
engedélyre mindkét előre feltöltött áruház eléréséhez, ezért a 04. laborban ismertetett korlátozott adatbázis-bejelentkezést
használja, ne üzembe helyezői bejelentkezést. Ha végzett, törölje mindkét környezeti változót.
az éles gyakorlatok befejezése után.

A teszt nem helyez üzembe,/nem dob el adatbázisokat, nem hoz létre szerepköröket és nem telepít semmit.
Valódi RLS-megtagadást ellenőriz kontextus nélkül, mindkét áruházat újrafelhasznált kapcsolaton, párhuzamos műveleteket, visszagörgetés utáni takarítást és megtagadott írásokat. DSN nélkül a
pytest kihagyja ezeket az ellenőrzéseket; a mockok nem bizonyítják a valódi RLS-viselkedést.
a mockok nem bizonyítják a valódi RLS-viselkedést.

## A tanultak

Egyetlen összefüggő alkalmazással megtanulható a protokoll útválasztása, a biztonságos adatbázis-hozzáférés, az adat-visszakeresés,
és az üzemeltetési határok, anélkül hogy hiányos kódrészleteket kellene megkettőzni.
Térjen vissza a [lecketérképhez](../README.md) vagy kezdje a
[bevezetővel](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->