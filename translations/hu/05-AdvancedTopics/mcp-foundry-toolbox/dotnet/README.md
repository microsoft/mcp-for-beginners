# .NET-minta: Foundry Toolboxot használó üzemeltetett ügynök

**Opcionális – felhő szükséges.** Ez a minta a következőhöz tartozik:
[5.18. lecke](../README.md), amely nem része az ingyenes kezdő tananyagnak.

> [!WARNING]
> **Azure szükséges (fizetős erőforrások).** Szükséged lesz egy Azure-előfizetésre, egy
> Microsoft Foundry-projektre, egy eszköztárral és egy üzembe helyezett modellel. Ezek az
> erőforrások pénzbe kerülhetnek, amíg léteznek. Ha végeztél, kövesd a
> [Takarítás](#clean-up) útmutatót.

<!-- Separate callouts. -->

> Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Megjegyzés az üzemeltetett végpontról:** Ez a célkitűzés a kurzus helyi kódjára
és eszközeire vonatkozik, nem az üzemeltetett Foundry Toolbox-végpontra. Ez a minta nem
tanúsítja, hogy a végpont az MCP melyik verzióját használja. Mielőtt bármilyen
[5.18. leckében](../README.md) viselkedésre hagyatkoznál, olvasd el a megjegyzést, és `2026-07-28` viselkedésre, valamint
kövesd a haladást itt: [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Tartalom

| Projekt | Cél |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Üzemeltetett ügynök a(z) `http://localhost:8088`. Eszközeit egy olyan eszköztárból szerzi be, amelynek `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Kérdést küld az ügynöknek, majd jóváhagyást kér, mielőtt elindítana egy jóváhagyást igénylő eszközt. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | A jóváhagyás ellenőrzése. Nincsenek csomagfüggőségek, ezért könnyű tesztelni. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline füsttesztek a jóváhagyás ellenőrzéséhez. Nincs szükség Azure-ra. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Sablon a beállításaidhoz. Másold ide: `.env`; soha ne véglegesítsd `.env`. |

`HostedAgent` a következőket használja: `Microsoft.Agents.AI.Foundry` és
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, amelyek előzetes kiadású csomagok
.

## Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Egy Azure-előfizetés, egy Foundry-projekt, egy üzembe helyezett csevegési modell és egy
  eszköztár. A jóváhagyási bemutatóhoz jelöld meg az eszköztár egyik eszközét
  `require_approval=always`. Lásd:
  [Az eszköztár végpontjának lekérése](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Az [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  bejelentkezve a következővel: `az login`, hozzáféréssel a projekthez.

## Beállítás

Futtasd ezeket a parancsokat ebből a `dotnet` mappából:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Szerkeszd a következőt: `.env` , és állítsd be:

- `FOUNDRY_PROJECT_ENDPOINT`: a projekt végpontja,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: a modelltelepítés neve.
- `TOOLBOX_NAME`: az eszköztár neve.

Az ügynök hibával leáll, ha ezek közül bármelyik hiányzik. `AddFoundryToolboxes`
az eszköztár fogyasztói végpontjához csatlakozik, ezért ez a minta mindig az eszköztár
alapértelmezett verzióját használja. Új verzió használatához léptesd elő; lásd:
[Eszköztár-verzió rögzítése](../README.md#pin-a-toolbox-version).

## Offline tesztek futtatása

```bash
dotnet run --project tests
```

A futtatás minden ellenőrzésnél kiírja a következőt: `PASS` értéket, és nem nulla kilépési kóddal zárul, ha bármelyik
ellenőrzés sikertelen.

## Az ügynök és a hívó futtatása

1. Indítsd el az üzemeltetett ügynököt az egyik terminálban:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Egy másik terminálban tegyél fel egy olyan kérdést, amelyhez szükség van a jóváhagyást igénylő eszközre:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Amikor az ügynök egy jóváhagyást igénylő eszközt akar használni, a hívó megjeleníti az eszköz
   nevét és argumentumait, majd megkérdezi, hogy `Approve this MCP tool call? (y/N):`. Írd be ezt: `n`
   (vagy nyomd meg az Enter billentyűt) , és ellenőrizd, hogy az eszköz nem indul el. Futtasd újra a hívót,
   majd írd be ezt: `y` , hogy elinduljon.

Ha a bemenetet átirányítod a hívóhoz, az minden jóváhagyási kérést elutasít
kérdezés nélkül. A hívó soha nem küldi el a következőt: `"store": false`, mert a gazdagépnek szüksége van az
eltárolt állapotra, hogy a válaszodat a kéréshez rendelje. Lásd:
[A jóváhagyás a te kódod feladata](../README.md#approval-is-your-codes-job).

## Takarítás

1. Állítsd le az ügynököt a Ctrl+C billentyűkombinációval, majd töröld a következőt: `.env`.
2. Töröld az eszköztárat és az összes többi létrehozott erőforrást. Ha végeztél, kövesd a
   [Takarítás útmutatót](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->