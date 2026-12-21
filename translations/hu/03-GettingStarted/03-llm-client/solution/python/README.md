# Modell csatlakoztatása MCP-eszközökhöz

Ez a lecke a következőre épül [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Csatlakoztass egy modellt egy helyi MCP-számológéphez egy Python-ügyfélen keresztül.

## Amit megtanulsz

A modell kiválaszt egy eszközt, és visszaadja az eredményét a végső válaszhoz.

## Előfeltételek

Használj CPythont **3.13.17**, **mcp==2.3.0**, és **openai==3.44.0**.
Szükséged lesz egy OpenAI-kompatibilis szolgáltatóra és egy beállított modellre.
Tekintsd át a [Python-ügyfél példáját](../../../02-client/solution/python/README.md)
a felderítéshez és a stdio használatához (szabványos bemenet és kimenet).

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS vagy Linux alatt használd a `source .venv/bin/activate` és
`[ -e .env ] || cp .env.example .env`. A másolási lépés megőrzi a már létező
`.env` fájlt.
Töltsd ki a `OPENAI_BASE_URL`, `OPENAI_API_KEY`és a `OPENAI_MODEL` értékét `.env`.
Használj OpenAI-kompatibilis végpontot, például az Azure OpenAI-erőforrásod
`https://<resource>.openai.azure.com/openai/v1/`, valamint az üzembe helyezett modell nevét.
Soha ne véglegesítsd a `.env` fájlt, és ne küldd el a szolgáltató hitelesítő adatát az MCP-kiszolgálónak.
Tartsd bizalmasan a fájlt; a szolgáltatónak küldött kérések díjkötelesek lehetnek.
A szolgáltató megkapja a promptot, az eszközök leírását és az eszközök eredményeit. Használj
nem érzékeny példákat, és tekintsd át a szolgáltató adatkezelési szabályzatát.

```powershell
python client.py
```

Ellenőrizd a javasolt eszköz nevét és argumentumait, majd írd be a `y` jóváhagyásához szükséges értéket
híváshoz. Elutasítás vagy nem interaktív bemenet esetén a művelet biztonságosan leáll, az eszköz meghívása nélkül.
Az ügyfél a modell végső válaszát írja ki ide: `Add 2 to 20`. A helyes
számtani eredmény `22`, de a modell megfogalmazása és viselkedése változhat.

Az ügyfél elindítja a `server.py` stdio-n keresztül, kifejezetten felderíti a modern
kiszolgálót, ismerteti az eszközök sémáit a modellel, jóváhagyást kér a kiválasztott MCP-
eszköz végrehajtása előtt, majd visszaküldi az eszköz eredményét a szolgáltatónak a végső válaszhoz.
Az ismeretlen eszköznevek és a hibás JSON-argumentumok egyértelmű hibát okoznak.

## Hibaelhárítás

Ha hiányzik egy szükséges `OPENAI_` változó, ellenőrizd, hogy a `.env` ebben a
könyvtárban van-e, és tartalmazza-e a végpontot, az API-kulcsot és az üzembe helyezett modell nevét. Ha
a szolgáltató elutasít egy kérést, ellenőrizd ezeket az értékeket és az üzembe helyezés
elérhetőségét anélkül, hogy megosztanád a kulcsodat.

## Amit megtanulsz és ellenőrzöl

A modell választja ki az eszközt, az MCP-ügyfél pedig végrehajtja. Az eszköz sémája leírja
a bemeneti paramétereit. Ha megőrizzük az eredeti asszisztensi eszközhívást és annak
`tool_call_id` (azonosítóját, amely az eredményt a híváshoz kapcsolja) a szolgáltatóval folytatott
beszélgetésben, a modell felhasználhatja az eredményt ahelyett, hogy találgatna.

Futtasd a [közös Python-teszteket](../../../tests/python/README.md) a
tároló gyökeréből. Az offline szolgáltatói tesztdupla ezen keresztül küld kéréseket `add(2, 20)` egy
valódi SDK-ügyfélnek, és ellenőrzi, hogy az eredmény `22` visszakerül-e a szolgáltatóhoz.
Az éles felhőbeli futtatáshoz szolgáltatói hitelesítő adatok és üzembe helyezett modell szükséges.

Forrásminta: [hivatalos SDK-ügyfél](https://py.sdk.modelcontextprotocol.io/client/).

## Ellenőrizd a megértésedet

Ki hajtja végre a modell által kiválasztott eszközt? Az MCP-ügyfél hívja meg az MCP-kiszolgálót,
majd visszaküldi az eredményt a modellnek.

## Összefoglalás

Az ügyfél végrehajtja a modell által kiválasztott eszközt, és visszaküldi annak eredményét a modellnek.

## Mi következik

Folytasd a [kiszolgáló használatával a VS Code-ban](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->