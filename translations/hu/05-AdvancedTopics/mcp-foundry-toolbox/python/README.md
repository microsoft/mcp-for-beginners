# Python-példa: hosztolt ügynök Foundry Toolboxszal

**Nem kötelező – felhő szükséges.** Ez a példa a következő lecke része:
[5.18. lecke](../README.md), amely kívül esik az ingyenes kezdő tananyagon.

> [!WARNING]
> **Azure szükséges (fizetős erőforrások).** Azure-előfizetésre, egy
> toolboxszal rendelkező Microsoft Foundry-projektre és üzembe helyezett modellre van szükséged. Ezek az
> erőforrások pénzbe kerülhetnek, amíg léteznek. Kövesd a
> [Takarítás](#clean-up) amikor befejezted.

<!-- Separate callouts. -->

> A lecke célja a [MCP 2026-07-28-as specifikációja](https://modelcontextprotocol.io/specification/2026-07-28).

**Megjegyzés a hosztolt végpontról:** Ez a célkitűzés a kurzus helyi kódjára
és eszközeire vonatkozik, nem a hosztolt Foundry Toolbox-végpontra. Ez a példa nem
tanúsítja, hogy a végpont az MCP melyik verzióját használja. Olvasd el a megjegyzést a
[5.18. leckében](../README.md) mielőtt bármilyen `2026-07-28` viselkedésre hagyatkoznál, és
kövesd a haladást itt: [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Mi található itt

| Fájl | Rendeltetés |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hosztolt ügynök a(z) `http://localhost:8088`. Az eszközeit egy toolboxból szerzi be, amelynek `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Kérdést küld az ügynöknek, és minden jóváhagyást igénylő eszköz futtatása előtt rákérdez. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | A jóváhagyás ellenőrzése csak a standard könyvtárat használja, ezért könnyű tesztelni. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | A jóváhagyás ellenőrzésének offline tesztjei. Azure nem szükséges. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Beállítási sablon. Másold ide: `.env`; soha ne véglegesítsd `.env`. |

## Előfeltételek

- Python 3.13 vagy újabb.
- Azure-előfizetés, Foundry-projekt, üzembe helyezett chatmodell és egy
  toolbox. A jóváhagyási bemutatóhoz jelölj meg egy toolbox-eszközt
  `require_approval=always`. Lásd:
  [A toolbox végpontjának lekérése](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- A [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  legyen bejelentkezve a következővel: `az login`, és legyen hozzáférése a projekthez.

## Beállítás

Futtasd ezeket a parancsokat ebből a `python` mappából:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Szerkeszd a(z) `.env` fájlt, és állítsd be a következőket:

- `FOUNDRY_PROJECT_ENDPOINT`: a projektvégpontod,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: a modelltelepítés neve.
- `TOOLBOX_NAME`: a toolbox neve. Az ügynök a toolbox alapértelmezett
  verzióját követi.
- Nem kötelező `TOOLBOX_ENDPOINT`: állítsd be egy verziózott végpontra
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) egy verzió rögzítéséhez
  verzió. Ez elsőbbséget élvez a `TOOLBOX_NAME`.

## Offline tesztek futtatása

Ezek a tesztek Azure nélkül ellenőrzik a jóváhagyási szabályokat:

```bash
python -m pytest -q
```

## Az ügynök és a hívóprogram futtatása

1. Indítsd el a hosztolt ügynököt egy terminálban:

   ```bash
   python main.py
   ```

2. Egy második terminálban (ugyanazzal az aktív virtuális környezettel), tegyél fel egy
   jóváhagyást igénylő kérdést az eszközöddel:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Amikor az ügynök jóváhagyást igénylő eszközt akar használni, a hívóprogram megjeleníti az eszköz
   nevét és argumentumait, majd megkérdezi `Approve this MCP tool call? (y/N):`. Írd be ezt: `n`
   (vagy nyomj Entert) és erősítsd meg, hogy az eszköz nem fut le. Futtasd újra a hívóprogramot
   majd írd be ezt: `y` az eszköz futtatásához.

Ha a hívóprogram bemenetét csővezetéken adod meg, vagy terminál nélkül futtatod, minden
jóváhagyási kérést kérdés nélkül elutasít. A hívóprogram soha nem küldi el a(z) `"store": false`,
értéket, mert a gazdagépnek tárolt állapotra van szüksége ahhoz, hogy a válaszodat a kéréséhez társítsa. Lásd:
[A jóváhagyás a te kódod feladata](../README.md#approval-is-your-codes-job).

## Takarítás

1. Állítsd le az ügynököt a Ctrl+C billentyűkombinációval, töröld a(z) `.env`, és
   kapcsold ki, majd töröld a(z) `.venv` ha nincs rá szükséged.
2. Töröld a toolboxot és az összes többi általad létrehozott erőforrást. Kövesd a(z)
   [Takarítás, amikor befejezted](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->