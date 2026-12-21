# Önálló MCP-klienspéldák

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezek az önálló példák kiegészítik a következőt: [kliensoktatóanyag](./README.md).
Válasszon egy nyelvet annak megtekintéséhez, hogyan derít fel egy kliens egy szervert, és hogyan hívja meg annak eszközeit.
A példák nem mind ugyanazokat a műveleteket kínálják.

## Amit megtanul

Azonosítsa az átviteli módot, indítson el egy klienst, és vizsgálja meg az eszközök eredményeit.

## Előfeltételek

Végezze el az [első szerver](../01-first-server/README.md) és az
[első kliens](./README.md) leckéket. Telepítse a választott példához szükséges nyelvi futtatókörnyezetet és
függőségeket. A Java egy már futó
szerverhez csatlakozik; a többi példa szabványos bemeneten és kimeneten keresztül indítja el a szervert:
kimenet (stdio).

## Elérhető kliensek

### 1. Java-kliens (`client_example_java.java`)

- **Átviteli mód**: Streamelhető HTTP
- **Célszerver**: `http://127.0.0.1:8080/mcp`
- **Funkciók**:
  - Modern felderítés és szerverképességek
  - Eszközök listázása
  - Számológépes műveletek (összeadás, kivonás, szorzás, osztás, súgó)
  - Kiírja az eszközök eredményeit

**Futtatás:**

A fájl deklarálja a következőt: `SDKClient` és a hivatalos, modern Java SDK 2.2.0-t használja.
Indítsa el az első Java-szervert, majd fordítsa le ezt az önálló példányt Java 25-tel
és Maven 3.9.16-tal ebből a könyvtárból. Ez a PowerShell-példa ideiglenes
kimeneti könyvtárat használ a megoldás forrásfájljának felülírása nélkül:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Ha végzett, távolítsa el ezt a konkrét ideiglenes könyvtárat.
A kimenet tartalmazza az elérhető eszközöket, valamint a számológépes műveletek és
a súgóeszköz eredményeit.

### 2. C# kliens (`client_example_csharp.cs`)

- **Átviteli mód**: Stdio (Szabványos bemenet/kimenet)
- **Célszerver**: A lefordított .NET-es első szerver, amely a következővel indul: `dotnet`
- **Funkciók**:
  - Automatikus szerverindítás stdio átviteli móddal
  - Eszközök listázása
  - A `add` eszköz (a C# SDK a metódust a következőként teszi közzé: `Add` ként `add`)
  - Szöveges eredmény kinyerése a következőből: `CallToolResult`

**Futtatás:** használja a .NET SDK 10.0.404-et. Ebből a könyvtárból készítse el a szervert,
majd hozzon létre egy konzolprojektet a példa mellett:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Az eszközlista és az `Add 5 + 3 = Sum 8` eredmény megjelenik a kimenetben.
Válasszon egy új `csharp-example` könyvtárat, hogy ne írja felül a meglévő fájlokat.

### 3. TypeScript-kliens (`client_example_typescript.ts`)

- **Átviteli mód**: Stdio (Szabványos bemenet/kimenet)
- **Célszerver**: A TypeScript-szerver innen: `01-first-server/solution/typescript`
- **Funkciók**:
  - Eszközök listázása és a következő: `add` eszköz
  - Erőforrássablonok listázása és olvasása `greeting://World`
  - Üzenetsablonok listázása és a következő: `review-code` üzenetsablon
  - Lezárja a kapcsolatot, hogy a folyamat kilépjen

**Futtatás:** Node.js 26.14.0-val; a kliens a következővel indítja el a szervert:
`node build/index.js`, ezért az első-szerver TypeScript-projektből futtassa.
Ellenőrizze, hogy a `src/client_example_typescript.ts` nem létezik-e a másolás előtt:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

A kimenet tartalmazza a következőt: `Add 5 + 3 = 8`, egy üdvözlő erőforrást és a felülvizsgálati üzenetsablont.
A másolat az első-szerver projekt `src` könyvtárában marad.

### 4. Python-kliens (`client_example_python.py`)

- **Átviteli mód**: Stdio (Szabványos bemenet/kimenet)  
- **Célszerver**: A Python-szerver innen: `01-first-server/solution/python`
- **Funkciók**:
  - Aszinkron/await minta a műveletekhez
  - Eszközfelderítés, valamint a következő: `add` és `subtract` eszközök
  - Erőforrássablonok listázása és olvasása `greeting://World`

**Futtatás:** ebből a könyvtárból a CPython 3.13.17-tel és egy virtuális környezettel
telepített MCP Python SDK-val. Lásd a következőt:
[Python: az első szerver útmutatója](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

A kimenet felsorolja az eszközöket, az összeadás és kivonás eredményeit, valamint egy üdvözlést.
A strukturált eredmények pontos megjelenítése az SDK-tól függ.

## Az implementációk közötti főbb különbségek

| Nyelv | Átviteli mód | Szerverindítás | Végrehajtás | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamelhető HTTP | Külső | Szinkron | Java MCP SDK |
| C# | Stdio | Automatikus | Aszinkron/await | .NET MCP SDK |
| TypeScript | Stdio | Automatikus | Aszinkron/await | Node MCP SDK |
| Python | Stdio | Automatikus | AsyncIO | Python MCP SDK |

## Ellenőrizze, mit tanult

Melyik példánál kell külön elindítani a szervert? A Java-kliensnél; a stdio
kliensek maguk indítják el a szervereiket.

## Összefoglalás

Ezek a kliensek a felderítést és az eszközhívásokat mutatják be HTTP vagy stdio használatával.

## Mi következik?

Folytassa a következővel: [LLM-kliens lecke](../03-llm-client/README.md).

## Hibaelhárítás

### Gyakori problémák

1. **A kapcsolat visszautasítva**: Java esetén ellenőrizze a szervert és a végpontot.
2. **A modul nem található**: Telepítse a nyelvéhez szükséges MCP SDK-t
3. **Hozzáférés megtagadva**: Ellenőrizze a stdio átviteli módhoz tartozó fájljogosultságokat
4. **Az eszköz nem található**: Ellenőrizze, hogy a szerver megvalósítja-e a várt eszközöket

### Hibakeresési tippek

1. **Engedélyezze a részletes naplózást** az MCP SDK-ban
2. **Ellenőrizze a szervernaplókat** hibaüzenetekért
3. **Ellenőrizze, hogy az eszköznevek és aláírások** megegyeznek-e a kliensen és a szerveren
4. **Először teszteljen az MCP Inspectorral** a szerver működésének ellenőrzéséhez

## Kapcsolódó dokumentáció

- [Fő kliensoktatóanyag](./README.md)
- [MCP-szerverpéldák](../01-first-server/README.md)
- [MCP-integráció LLM-mel](../03-llm-client/README.md)
- [Hivatalos MCP-dokumentáció](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->