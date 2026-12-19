# A példa futtatása

Ez az útmutató a következőkre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a hivatalos C# SDK 2.4.1.

Futtasson egy .NET-klienst, amely egy modellt egy helyi kalkulátorkiszolgálóhoz csatlakoztat.

## Amit megtanulhat

Alakítsa át az MCP-eszközöket modell-eszközdefiníciókká, majd futtasson egy kiválasztott eszközt.

## Előfeltételek

> [!NOTE]
> Telepítsen egy aktív modellt, például `gpt-5.1` a Microsoft Foundryban, és állítsa be
> a végpontját, az API-kulcsát és a telepítés nevét.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Használja a [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (futtatókörnyezetet (10.0.15)).
Használja a teljes adattárklónt, és a parancsokat ebből a könyvtárból futtassa. A szolgáltatóhoz intézett
kérések költségekkel járhatnak. A rögzített aritmetikai prompt és az eszközdefiníciók
elküldésre kerülnek a modell szolgáltatójának; ha módosítja őket, ne használjon érzékeny adatokat tartalmazó példákat.
Az eszközhívás argumentumai megjelennek a kimenetben, ezért megosztás előtt ellenőrizze azt.

Az MCP-kliens rögzíti a protokoll verzióját: `2026-07-28` így az eszközfelderítés és a kérésenkénti metaadatok nem térnek vissza észrevétlenül egy korábbi kézfogáshoz. Az OpenAI-kliens közvetlenül hívja meg a modellt; ez a példa nem használja a szerver által kezdeményezett MCP-mintavételezést.

## A kiszolgáló összeállítása

A kliens innen indítja el a lefordított .NET-kiszolgálót: `02-client/solution/server`ezért előbb fordítsa le:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Könyvtárak telepítése

```sh
dotnet restore
```

Ez telepíti az OpenAI .NET-klienst és a Model Context Protocol SDK-t.

## Futtatás

```sh
dotnet run
```

Ha olyan modellt használ, amely a `add` eszközt választja, ellenőrizze annak nevét és argumentumait, majd
írja be ezt: `y` a jóváhagyásához. Elutasítás vagy nem interaktív bemenet esetén a művelet biztonságosan meghiúsul. A kimenet
az alábbihoz hasonló lehet; a modell választása és válasza eltérhet.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

A kliens felsorolja a kiszolgáló eszközeit, megadja azok definícióit a modellnek,
majd kiírja az eredményt, amikor a modell kiválaszt egy eszközt. Ez a példa nem küldi vissza
az eszköz eredményét a modellnek egy újabb válaszért.

## Tesztelés felhőhitelesítő adatok nélkül

A teljes adattárklónból kövesse [a .NET-tesztekre vonatkozó utasításokat](../../../tests/dotnet/README.md). A tesztcsomag elindít egy helyi, modellt szimuláló végpontot, ellenőrzi a létrehozott eszközdefiníciót, és igazolja, hogy a nem interaktív eszközhívás elutasításra kerül. Nem indít felhőhívásokat, és nincs szükség hitelesítő adatokra.

A Microsoft Foundry éles környezetben történő használatához hitelesítő adatokra és aktív telepítésre van szükség.
A szimulátor nem ellenőrzi a felhőbeli jogosultságokat vagy a modell elérhetőségét.

## Hibaelhárítás

Ha a kliens nem tudja elindítani a kiszolgálót, ellenőrizze, hogy a `dotnet build` művelet sikeresen befejeződött-e
a kiszolgáló könyvtárában. Szolgáltatói hibák esetén ellenőrizze a végpontot, a telepítés nevét
és az API-kulcsot ugyanabban a terminálban; ne ossza meg a kulcsot.

## Ellenőrizze, hogy megértette-e

Ellenőrzi a felhőbeli telepítéshez való hozzáférést az offline szimulátor? Nem. A kliens és az
MCP-kiszolgáló működését teszteli felhőbeli kérés indítása nélkül.

## Összefoglalás

A kliens megadja a modellnek az MCP-eszközdefiníciókat, majd meghívja a kiszolgálót.

## Következő lépések

Folytassa a [kiszolgáló használatával a VS Code-ban](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->