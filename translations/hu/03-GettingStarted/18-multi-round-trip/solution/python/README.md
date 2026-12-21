# Többfordulós oda-vissza adatforgalom Pythonban

Ez a lecke az [MCP specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tanuld meg visszaadni `input_required`, megőrizni az állapotot, felhasználói döntést kérni, és
pontos állapot-visszhanggal újrapróbálkozni. Olvasd el a
[lecke identitás- és visszajátszási határait](../../README.md#protect-continuation-state).

## Előfeltételek és beállítás

Használd a Python 3.13.17-et. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en//Linuxon aktiváld a `source .venv/bin/activate` helyett.
A rögzített verziók: MCP SDK 2.3.0, Uvicorn 0.54.0 és httpx2 2.17.0.
Az SDK által támogatott legkorábbi verzió a 2.0.0; ez a példa az adattárban megadott újabb célt használja.

## Futtasd

```powershell
python -W error client.py
```

Erre számíts: `input_required: original request has ended`. Írd be `brief` amikor
a rendszer kéri, majd erre számíts: `complete: brief note about MCP`. Ismételd meg ezzel: `decline`
vagy `cancel`; ekkor nem jelenik meg jegyzet. Az ügyfél soha nem adja meg automatikusan a hozzájárulást.

HTTP esetén hagyd futni ezt a szervert:

```powershell
python -W error server.py --http
```

Egy másik terminálban, ugyanazzal a környezettel:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Az interakció ugyanaz. A szervert a Ctrl+C billentyűkombinációval állítsd le.

## Futtasd az URL-módú labort

`url_server.py` elérhetővé teszi a `demo_forecast`, amely egy kitalált API-kulcsot gyűjt a
saját loopback-oldalán. `url_client.py` megjeleníti a pontos URL-t, és rákérdez, mielőtt
megnyitná a böngészőt, maga soha nem kéri le az URL-t, és az eredményért újrapróbálja az eredeti hívást
az eredményért. Először olvasd el a
[lecke útmutatóját](../../README.md#ask-in-the-browser-without-exposing-credentials)
először.

```powershell
python -W error url_client.py
```

Írd be `open`, majd jelentkezz be az oldalon ezzel: `local-process`, majd adj meg egy ehhez hasonló kulcsot:
`demo-key-12345`, majd nyomd meg az Entert a terminálban. Erre számíts:
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Írd be `decline` helyette, ha ezt szeretnéd látni:
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Add hozzá a `--no-browser` beállítást, hogy a böngésző megnyitása helyett kiírja az URL-t.

HTTP esetén hagyd `python -W error url_server.py --http` futni, majd futtasd:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Jelentkezz be az oldalon ezzel: `local-alice`, ez az azonosító, amelyet az ügyfél elküld.

Mindkét ügyfél elutasít egy `resultType` általa fel nem ismert értéket, ahelyett hogy teljesnek tekintené; lásd:
lásd:
[A resultType ellenőrzése művelet előtt](../../README.md#check-resulttype-before-you-act).

## Ellenőrizd

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Öt sikeres protokolltesztre számíts, `Ran 27 tests` az URL-módú `OK` tesztekhez
és a `resultType` tesztekhez, valamint a `preview_note` eszközhöz. A tesztek elindítják és leállítják
a saját szervereiket, és megvárják, hogy minden HTTP-szerver válaszoljon, mielőtt elindítják őket.
Az Inspector ellenőrzi a felfedezést; az SDK-ügyféltesztek a teljes oda-vissza folyamatot vizsgálják.
Lásd: [API-források és bizonyítékok](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->