# MCP-folyamatjelentések streamelése HTTP-n keresztül

Ez a lecke a következő specifikációhoz igazodik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass egy helyi HTTP-szervert és klienst, amelyek egy eszközhívás során folyamatjelentéseket küldenek.

## Amit megtanulsz

Kérésspecifikus folyamatértesítések fogadása Streamable HTTP-n keresztül.
Ezek az értesítések ahhoz az eszközkéréshez tartoznak, amely kiváltotta őket.

## Előfeltételek

Használd a CPython **3.13.17** és **mcp==2.3.0**.

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS vagy Linux rendszeren ezzel aktiváld a környezetet: `source .venv/bin/activate`.
Egy második terminálban, ugyanazt a környezetet használva futtasd ezt: `python client.py`.
A végpont: `http://127.0.0.1:8000/mcp`.
Növekvő folyamatjelentésekre számíts `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, amelyeket a
feldolgozott fájlnevek és az üzenet követ `hello`.

## Amit megtanulsz

`process_files` munkát szimulál; nem olvas fájlokat a lemezről.
`ctx.report_progress` értesítéseket küld Server-Sent Events formájában (SSE) a
HTTP POST-válaszban. Egy hagyományos FastAPI `/stream` útvonal nem MCP-
megvalósítás, és itt nem használjuk. A régi `welcome.html` nem kerül kiszolgálásra
ebben a példában.

A szerver állapotmentes: minden kérés saját protokollkontextust hordoz. A
kizárólag a loopback interfészhez kapcsolódik ((a helyi gépen)) és ellenőrzi a Host és Origin
fejléceket, hogy korlátozza az általa elfogadott címeket és böngésző-eredeteket.
A kliens modern felderítést és kérésenkénti metaadatokat használ. Nem küld
`initialize`, nem használ munkamenetfejlécet, és nem nyit önálló GET-adatfolyamot.
Ne engedélyezd `json_response=True` ha streamelt folyamatjelentésekre van szükséged.
Ez a hitelesítés nélküli helyi lecke nem internetes telepítésre való; folytasd a
hitelesítési leckével, mielőtt a végpontot más felhasználók számára elérhetővé tennéd.

Futtasd a [közös Python-teszteket](../../../tests/python/README.md) az
adattár gyökeréből. Ezek valódi HTTP-folyamatjelentéseket, útválasztási fejléceket és verzióval kapcsolatos
hibákat, valamint az elutasított Host/és Origin értékeket ellenőriznek.

Forrásminták: [SDK-folyamatjelentések](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
és [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Hibaelhárítás

Ha a kliens nem tud csatlakozni, ellenőrizd, hogy a szerver még fut-e az
első terminálban, és hogy a 8000-es port nincs-e már használatban. Ha az importok hibát jeleznek,
aktiváld azt a környezetet, ahová telepítetted a követelményeket.

## Ellenőrizd, hogy megértetted-e

Olvas `process_files` fájlokat a lemezről? Nem. Munkát szimulál, és a megadott nevekről ad
folyamatjelentéseket.

## Összefoglalás

A kliens kérésspecifikus folyamatjelentéseket kap, miközben a helyi HTTP-szerver fut.

## Mi következik

Folytasd ezzel: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->