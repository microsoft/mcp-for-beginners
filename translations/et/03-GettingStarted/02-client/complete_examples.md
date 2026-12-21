# Eraldiseisvad MCP-kliendi näited

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Need eraldiseisvad näited täiendavad [kliendiõpetust](./README.md).
Vali keel, et näha, kuidas klient serveri avastab ja selle tööriistu kutsub.
Kõik näited ei paku samu toiminguid.

## Mida õpid

Tuvasta transport, käivita klient ja vaata selle tööriistade tulemusi.

## Eeltingimused

Läbi [esimese serveri](../01-first-server/README.md) ja
[esimese kliendi](./README.md) õppetunnid. Paigalda valitud näite jaoks vajalik keele käituskeskkond ja
sõltuvused. Java loob ühenduse juba
töötava serveriga; teised näited käivitavad oma serveri standardse sisendi ja
väljundi kaudu (stdio).

## Saadaolevad kliendid

### 1. Java klient (`client_example_java.java`)

- **Transport**: Voogedastatav HTTP
- **Sihtserver**: `http://127.0.0.1:8080/mcp`
- **Funktsioonid**:
  - Kaasaegne avastamine ja serveri võimalused
  - Tööriistade loetlemine
  - Kalkulaatori toimingud (liida, lahuta, korruta, jaga, abi)
  - Prindib tööriistade tulemused

**Käivitamine:**

Failis deklareeritakse `SDKClient` ja kasutatakse ametlikku kaasaegset Java SDK-d 2.2.0.
Käivita Java esimene server ja kompileeri seejärel selles kataloogis see eraldiseisev koopia Java 25
ja Maven 3.9.16 abil. Selles PowerShelli näites kasutatakse ajutist
väljundikataloogi, asendamata lahenduse lähtekoodi:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Kui oled lõpetanud, eemalda see konkreetne ajutine kataloog.
Väljund sisaldab saadaolevaid tööriistu ning kalkulaatori toimingute ja
abitööriista tulemusi.

### 2. C# klient (`client_example_csharp.cs`)

- **Transport**: Stdio (Standardne sisend/Väljund)
- **Sihtserver**: Kompileeritud .NET-i esimene server, mis käivitatakse käsuga `dotnet`
- **Funktsioonid**:
  - Serveri automaatne käivitamine stdio transpordi kaudu
  - Tööriistade loetlemine
  - Tööriist `add` tööriist (C# SDK avaldab meetodi `Add` kujul `add`)
  - Tekstitulemuse eraldamine `CallToolResult`

**Käivitamine:** kasuta .NET SDK-d 10.0.404. Ehita selles kataloogis server
ja loo seejärel näite kõrvale konsooliprojekt:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Tööriistade loend ja `Add 5 + 3 = Sum 8` kuvatakse väljundis.
Vali uus `csharp-example` kataloog, et mitte olemasolevaid faile üle kirjutada.

### 3. TypeScripti klient (`client_example_typescript.ts`)

- **Transport**: Stdio (Standardne sisend/Väljund)
- **Sihtserver**: TypeScripti server asukohast `01-first-server/solution/typescript`
- **Funktsioonid**:
  - Tööriistade loetlemine ja `add` tööriist
  - Ressursimallide loetlemine ja lugemine `greeting://World`
  - Viipade loetlemine ja `review-code` viip
  - Sulgeb ühenduse, et protsess lõpetataks

**Käivitamine:** kasuta Node.js-i 26.14.0; klient käivitab serveri käsuga
`node build/index.js`, seega käivita see esimese serveri TypeScripti projektist.
Enne kopeerimist kontrolli, et `src/client_example_typescript.ts` pole olemas:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Väljund sisaldab `Add 5 + 3 = 8`, tervitusressurssi ja ülevaatuse viipa.
Koopia jääb esimese serveri projekti `src` kataloogi.

### 4. Pythoni klient (`client_example_python.py`)

- **Transport**: Stdio (Standardne sisend/Väljund)  
- **Sihtserver**: Pythoni server asukohast `01-first-server/solution/python`
- **Funktsioonid**:
  - Asünkroonne/toimingute await-muster
  - Tööriistade avastamine ning `add` ja `subtract` tööriistad
  - Ressursimallide loetlemine ja lugemine `greeting://World`

**Käivitamine:** kasuta selles kataloogis CPythonit 3.13.17 ja virtuaalkeskkonda
kuhu on paigaldatud MCP Pythoni SDK. Vaata
[Pythoni esimese serveri juhendit](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Väljundis on tööriistade loend, liitmise ja lahutamise tulemused ning tervitus.
Struktureeritud tulemuste täpne esitus sõltub SDK-st.

## Rakenduste peamised erinevused

| Keel | Transport | Serveri käivitamine | Täitmine | SDK |
| --- | --- | --- | --- | --- |
| Java | Voogedastatav HTTP | Väline | Sünkroonne | Java MCP SDK |
| C# | Stdio | Automaatne | Asünkroonne/await | .NET MCP SDK |
| TypeScript | Stdio | Automaatne | Asünkroonne/await | Node MCP SDK |
| Python | Stdio | Automaatne | AsyncIO | Python MCP SDK |

## Kontrolli arusaamist

Millise näite puhul tuleb server eraldi käivitada? Java kliendi puhul; stdio
kliendid käivitavad oma serverid ise.

## Kokkuvõte

Need kliendid demonstreerivad avastamist ja tööriistade kutsumist HTTP või stdio kaudu.

## Mis järgmiseks

Jätka [LLM-kliendi õppetunniga](../03-llm-client/README.md).

## Tõrkeotsing

### Levinud probleemid

1. **Ühendusest keelduti**: Java puhul kontrolli serverit ja lõpp-punkti.
2. **Moodulit ei leitud**: Paigalda oma keele jaoks vajalik MCP SDK
3. **Juurdepääs keelatud**: Kontrolli stdio transpordi failide õigusi
4. **Tööriista ei leitud**: Veendu, et server rakendab oodatud tööriistu

### Silumisnõuanded

1. **Luba üksikasjalik logimine** oma MCP SDK-s
2. **Kontrolli serveri logisid** veateadete leidmiseks
3. **Veendu, et tööriistade nimed ja signatuurid** ühtivad kliendi ja serveri vahel
4. **Testi esmalt MCP Inspectoriga** serveri toimimise valideerimiseks

## Seotud dokumentatsioon

- [Kliendi põhiõpetus](./README.md)
- [MCP serveri näited](../01-first-server/README.md)
- [MCP integreerimine LLM-iga](../03-llm-client/README.md)
- [Ametlik MCP dokumentatsioon](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->