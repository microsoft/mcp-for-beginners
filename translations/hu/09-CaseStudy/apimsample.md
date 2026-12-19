# Esettanulmány: REST API közzététele az API Managementben MCP-kiszolgálóként

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Időtartam:** 20–40 perc, a fiók beállítása és a
felhő-erőforrások üzembe helyezése nélkül. Végezze el az [dokumentációs esetet](./docs-mcp/README.md)
és először tekintse át a [biztonsági](../02-Security/README.md) tudnivalókat. Az ingyenes gyakorlat
alább csak a példahelyzetet igényli; az opcionális portálon végigvezető útmutatóhoz
Azure-előfizetésre, egy API Management-példányra, egy importált REST
API-ra, a VS Code-ra és Copilot-hozzáférésre van szükség. Az Azure-erőforrások költségekkel járhatnak.

Az API-végpont egy művelet címe. Az átjáró az API elé kerül, és konfigurált szabályokat alkalmaz a kérésekre. A JSON Web Token
API elé kerül, és konfigurált szabályokat alkalmaz a kérésekre. A JSON Web Token (JWT) jogosultság-ellenőrzéshez használt
jogosultsági adatokat tartalmazhat; a sebességkorlátozás egy adott időablakban korlátozza a kérések számát.

## Tanulási célok

- Magyarázza el, hogyan válik egy API-műveletből MCP-eszköz egy átjárón keresztül.
- Válasszon egy csak olvasási műveletet, és azonosítsa a hozzáférési és sebességkorlátozási igényeit.

Az Azure API Management átjárót helyez az API-k elé. A konfigurációtól
függően ellenőrizheti a hitelesítő adatokat, korlátozhatja a kérések gyakoriságát, és továbbíthatja a
kéréseket a háttér-végpontokhoz. Emellett
[AI-átjárófunkciókat](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Miért MCP + Azure API Management?

Egy MCP-eszköz használhat meglévő API-műveletet. Az API Management kiválasztott
műveleteket tesz elérhetővé egy MCP-kiszolgálón keresztül, miközben alkalmazza a konfigurált átjárószabályokat.

## Áttekintés

Ez az eset azt mutatja be, hogyan tehetők elérhetővé kiválasztott API-műveletek MCP-eszközként.

Az opcionális portálon végigvezető folyamat a következő
[API Management-útmutatót](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
A telepítés célverzió-támogatását külön kell tesztelni.
A Streamable HTTP-végpont MCP 2026-07-28-támogatásának ellenőrzéséhez
használjon szigorú, modern SDK-ügyfelet
a továbbításhoz `server/discover`a vizsgálathoz `supportedVersions`és a kipróbáláshoz
`tools/list` és egy csak olvasási `tools/call`műveletet.
[A dokumentációs ügyfél](./docs-mcp/solution/python/README.md) bemutatja ezt
a felderítés határát; az APIM-telepítéshez saját hitelesítési beállítás is szükséges.

## Főbb funkciók

- Válassza ki, mely műveletek legyenek eszközként elérhetők.
- Konfiguráljon szabályzatokat, például sebességkorlátozást ezekhez a műveletekhez.

## Gyakorlás telepítés nélkül

Képzeljen el egy API-t a következőkkel: `GET /orders/{id}` és `DELETE /orders/{id}`. Válassza ki a
csak olvasási `GET` műveletet első eszközként. Jegyezze fel a szükséges rendelésazonosítót,
a hívó szükséges jogosultságát, és azt, hogy mi történjen, ha a rendelés
nem található. A sebességkorlátozás védi a kapacitást, de nem ad hozzáférési jogosultságot; ne
tegye elérhetővé a törlési műveletet kifejezett üzleti igény és jóváhagyás nélkül.

## Opcionális: API importálása

Ha az API Management-példány nem tartalmaz API-t, kövesse a
[Háttér-API importálása és közzététele](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opcionális: API közzététele MCP-kiszolgálóként

Az API-végpontok közzétételéhez kövesse az alábbi lépéseket:

1. Nyissa meg az Azure Portalt és a következő címet <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Nyissa meg az API Management-példányt.

1. A bal oldali menüben válassza az APIs > MCP Servers > + Create new MCP Server lehetőséget.

1. Az API listában válasszon ki egy REST API-t, amelyet MCP-kiszolgálóként szeretne közzétenni.

1. Válasszon ki egy vagy több API-műveletet, amelyeket eszközként szeretne elérhetővé tenni. Az összes műveletet vagy csak bizonyos műveleteket is kiválaszthat.

    ![Válassza ki a közzétenni kívánt metódusokat](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Válassza a **Létrehozás**.

1. Nyissa meg a menüpontot: **APIs** és **MCP Servers**, ; az alábbiakat kell látnia:

    ![Az MCP-kiszolgáló megjelenik a fő panelen](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Az MCP-kiszolgáló létrejött, és az API-műveletek eszközként érhetők el. Az MCP-kiszolgáló az MCP Servers panelen szerepel. Az URL oszlopban látható az MCP-kiszolgáló végpontja, amelyet teszteléshez vagy ügyfélalkalmazásból hívhat meg.

## Opcionális: Szabályzatok konfigurálása

A szabályzatok a kérésekre alkalmazott XML-szabályok. Az alábbi példa korlátozza a hívásokat
az ügyfél IP-címe alapján. A sebességkorlátozás nem helyettesíti a hitelesítést vagy a jogosultság-ellenőrzést.

Így állíthat be sebességkorlátozási szabályzatot az MCP-kiszolgálóhoz:

1. A portálon, az APIs alatt válassza ki a **MCP Servers**.

1. lehetőséget, majd válassza ki a létrehozott MCP-kiszolgálót.

1. A bal oldali menüben, az MCP alatt válassza a **Policies**.

1. lehetőséget. A szabályzatszerkesztőben adja hozzá vagy szerkessze az MCP-kiszolgáló eszközeire alkalmazni kívánt szabályzatokat. A szabályzatok XML-formátumban vannak megadva. Például hozzáadhat egy szabályzatot az MCP-kiszolgáló eszközeire irányuló hívások korlátozására (ebben a példában ügyfél-IP-címenként 30 másodpercenként 5 hívásra). Az alábbi XML sebességkorlátozást alkalmaz:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Íme a szabályzatszerkesztő képe:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Próbálja ki

Ellenőrizzük, hogy az MCP-kiszolgálónk a kívánt módon működik-e.

> [!NOTE]
> Az Azure API Management jelenleg a Streamable
> HTTP `/mcp` végponton keresztül teszi elérhetővé ezt a kiszolgálót. A régebbi HTTP+SSE `/sse` átvitel elavult, és
> csak régi ügyfelekkel használható.

A VS Code a GitHub Copilottal együtt a gazdaalkalmazás; minden konfigurált kiszolgálóhoz létrehoz egy MCP-ügyfelet. Natív beállításhoz használja a következőt:
és mentse a **MCP: Add Server** paranccsal, majd mentse
a kiszolgálót ide: **Copilot Global** vagy – ha felkínálja a rendszer – a munkaterület gyökérkönyvtárába. `.mcp.json`.
Ezek a natív célhelyek a következő `mcpServers` sémát használják:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Új Copilot-beállításhoz ne használja a `.vscode/mcp.json` lehetőséget. Ezt a fájlt a szerkesztő kezeli, és
az elavult Local harness `servers` sémáját használja. Lásd:
[a VS Code MCP-konfigurációs útmutatója](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
az aktuális célhelyekről és kompatibilitási részletekről.

Ha az APIM-termék előfizetési kulcsot igényel, konfigurálja az
**Ocp-Apim-Subscription-Key fejlécet.**. Ez az APIM-specifikus hozzáférési mechanizmus nem
OAuth bearer token. Adja meg a kulcsot `Bearer` előtag nélkül, és ne tárolja
megosztott konfigurációs fájlban. A natív konfiguráció hivatkozhat egy
környezeti változóra:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Állítsa be a `APIM_KEY` Copilot gazdaalkalmazás számára elérhető környezetben. Ha
OAuth által védett MCP-telepítést használ, kövesse az
[APIM MCP-biztonsági útmutatóját](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
és az [aktuális MCP-hitelesítési specifikációt](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; az előfizetési kulcs nem helyettesíti a felhasználói jogosultság-ellenőrzést.

A hivatkozott APIM-képernyőképek egy korábbi, szerkesztő által kezelt beállítást mutatnak, ezért eltérhetnek a jelenlegi Copilot-felülettől.
A VS Code felületén végzett lépéseket és a távoli végpontot nem teszteltük
ebben a leckében.

### Az Agent mód használata

Miután natív Copilot-célhelyen keresztül hozzáadta a kiszolgálót, nyissa meg az Agent módot,
és ellenőrizze, hogy megjelennek-e az eszközei. A jelenlegi felület eltérhet a
hivatkozott képernyőképektől, amelyek egy korábbi beállítási folyamatot mutatnak.

Az alábbihoz hasonló Eszközök ikonnak kell megjelennie, amely felsorolja a kiszolgálóról elérhető eszközöket:

![A kiszolgáló eszközei](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Kattintson az eszközök ikonjára; az alábbihoz hasonló eszközlistát kell látnia:

    ![Eszközök](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Írjon be egy kérést a csevegésbe az eszköz meghívásához. Ha például olyan eszközt választott, amely egy rendelés adatait kéri le, megkérdezheti az ügynöktől, hogy mit tud a rendelésről. Íme egy példa kérés:

    ```text
    get information from order 2
    ```

    Ekkor megjelenik egy eszközikon, amely a folytatáshoz engedélyt kér az eszköz meghívására. Válassza a folytatást; ekkor az alábbihoz hasonló kimenetet kell látnia:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Ellenőrzés és hibaelhárítás

Egy csak olvasási rendelési eszköznek választ kell adnia olyan rendelés esetén, amelyet a hívó
jogosult megtekinteni, vagy egyértelmű hibát kell jeleznie, ha a rendelés nem létezik. A pontos válasz
a háttérrendszertől függ; nem garantált, hogy a példában szereplő rendelésazonosító létezik.
Ha a kiszolgáló nem jelenik meg a VS Code-ban, ellenőrizze az URL-t és a konfigurációt a
[VS Code MCP-konfigurációs útmutatójában](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
elutasított kérés esetén pedig ellenőrizze az APIM-előfizetést és a jogosultság-ellenőrzési szabályzatot;
soha ne illesszen be kulcsokat verziókövetés alatt álló fájlokba. Ha a felderítés sikertelen, ellenőrizze
a telepített átjáró által támogatott protokollverziót, ahelyett hogy feltételezné: egy HTTP-
végpont naprakész.

## Összefoglalás

Az átjáró a kiválasztott API-műveleteket eszközként teszi elérhetővé, és alkalmazza a konfigurált
szabályzatokat. A kiválasztás, a jogosultság-ellenőrzés és a sebességkorlátozás külön döntések.
Ha már nincs szükség a gyakorlat során létrehozott erőforrásokra, távolítsa el őket a
szervezet takarítási és adatmegőrzési szabályzatának megfelelően.


## Hivatkozások

További információk:

- [Oktatóanyag az Azure API Managementről és az MCP-ről](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-példa: Távoli MCP-kiszolgálók biztonságossá tétele az Azure API Management használatával (kísérleti)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP-ügyfelek hitelesítési gyakorlata](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Az Azure API Management VS Code-bővítmény használata API-k importálásához és kezeléséhez](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Távoli MCP-kiszolgálók regisztrálása és felderítése az Azure API Centerben](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Kiváló adattár, amely számos Azure API Management AI-funkciót mutat be
- [AI Gateway-műhelyek](https://azure-samples.github.io/AI-Gateway/)  Azure Portalt használó műhelyeket tartalmaz; remek kiindulópont az AI-funkciók kipróbálásához.

## Mi következik?

- Előző opcionális eset: [Azure DevOps és YouTube](./UpdateADOItemsFromYT.md)
- Következő opcionális eset: [Közösségi médiás közzététel](./publora-social-publishing.md)
- Vissza ide: [Esettanulmányok áttekintése](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->