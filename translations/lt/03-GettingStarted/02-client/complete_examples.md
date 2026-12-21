# Atskiri MCP kliento pavyzdžiai

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šie atskiri pavyzdžiai papildo [kliento vadovą](./README.md).
Pasirinkite kalbą ir sužinokite, kaip klientas aptinka serverį ir iškviečia jo įrankius.
Pavyzdžiuose siūlomos ne visai tos pačios operacijos.

## Ką išmoksite

Nustatyti transportą, paleisti klientą ir peržiūrėti jo įrankių rezultatus.

## Būtinosios sąlygos

Užbaikite [pirmojo serverio](../01-first-server/README.md) ir
[pirmojo kliento](./README.md) pamokas. Įdiekite pasirinktam pavyzdžiui skirtą kalbos vykdymo aplinką ir
priklausomybes. Java jungiasi prie jau
veikiančio serverio; kiti pavyzdžiai paleidžia serverį per standartinę įvestį ir
išvestį (stdio).

## Galimi klientai

### 1. Java klientas (`client_example_java.java`)

- **Transportas**: Streamable HTTP
- **Tikslinis serveris**: `http://127.0.0.1:8080/mcp`
- **Funkcijos**:
  - Šiuolaikinis aptikimas ir serverio galimybės
  - Įrankių sąrašo sudarymas
  - Skaičiuotuvo operacijos (sudėti, atimti, dauginti, dalyti, žinynas)
  - Išveda įrankių rezultatus

**Paleidimas:**

Faile deklaruojamas `SDKClient` ir naudojamas oficialus modernusis Java SDK 2.2.0.
Paleiskite Java pirmąjį serverį, tada šiame kataloge sukompiliuokite šią atskirą kopiją naudodami Java 25
ir Maven 3.9.16. Ši PowerShell pavyzdžio komanda naudoja laikiną
išvesties katalogą, nepakeisdama sprendimo šaltinio kodo:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Baigę pašalinkite būtent šį laikiną katalogą.
Išvestyje pateikiami prieinami įrankiai ir skaičiuotuvo
operacijų bei žinyno įrankio rezultatai.

### 2. C# klientas (`client_example_csharp.cs`)

- **Transportas**: Stdio (Standartinė įvestis/išvestis)
- **Tikslinis serveris**: Sukompiliuotas .NET pirmasis serveris, paleidžiamas su `dotnet`
- **Funkcijos**:
  - Automatinis serverio paleidimas naudojant stdio transportą
  - Įrankių sąrašo sudarymas
  - Įrankis `add` įrankis (C# SDK pateikia metodą `Add` kaip `add`)
  - Teksto rezultato ištraukimas iš `CallToolResult`

**Paleidimas:** naudokite .NET SDK 10.0.404. Šiame kataloge sukurkite serverį,
tada šalia pavyzdžio sukurkite konsolės projektą:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Įrankių sąrašas ir `Add 5 + 3 = Sum 8` pateikiami išvestyje.
Pasirinkite naują `csharp-example` katalogą, kad neperrašytumėte esamų failų.

### 3. TypeScript klientas (`client_example_typescript.ts`)

- **Transportas**: Stdio (Standartinė įvestis/išvestis)
- **Tikslinis serveris**: TypeScript serveris iš `01-first-server/solution/typescript`
- **Funkcijos**:
  - Įrankių sąrašo sudarymas ir `add` įrankis
  - Išteklių šablonų sąrašo sudarymas ir skaitymas `greeting://World`
  - Užklausų sąrašo sudarymas ir `review-code` užklausa
  - Užveria ryšį, kad procesas baigtųsi

**Paleidimas:** su Node.js 26.14.0, klientas paleidžia serverį naudodamas
`node build/index.js`, todėl paleiskite jį iš first-server TypeScript projekto.
Patikrinkite, ar `src/client_example_typescript.ts` neegzistuoja, prieš kopijuodami:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Išvestyje pateikiama `Add 5 + 3 = 8`, pasisveikinimo išteklius ir peržiūros užklausa.
Kopija lieka first-server projekto `src` kataloge.

### 4. Python klientas (`client_example_python.py`)

- **Transportas**: Stdio (Standartinė įvestis/išvestis)  
- **Tikslinis serveris**: Python serveris iš `01-first-server/solution/python`
- **Funkcijos**:
  - Asinchroninis/await modelis operacijoms
  - Įrankių aptikimas ir `add` ir `subtract` įrankiai
  - Išteklių šablonų sąrašo sudarymas ir skaitymas `greeting://World`

**Paleidimas:** šiame kataloge naudokite CPython 3.13.17 ir virtualią aplinką
su įdiegtu MCP Python SDK. Žr.
[Python pirmojo serverio vadovą](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Išvestyje pateikiami įrankiai, sudėties ir atimties rezultatai bei pasisveikinimas.
Tiksli struktūrizuotų rezultatų forma priklauso nuo SDK.

## Pagrindiniai įgyvendinimų skirtumai

| Kalba | Transportas | Serverio paleidimas | Vykdymas | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Išorinis | Sinchroninis | Java MCP SDK |
| C# | Stdio | Automatinis | Asinchroninis/await | .NET MCP SDK |
| TypeScript | Stdio | Automatinis | Asinchroninis/await | Node MCP SDK |
| Python | Stdio | Automatinis | AsyncIO | Python MCP SDK |

## Pasitikrinkite, ar supratote

Kurio pavyzdžio serverį reikia paleisti atskirai? Java kliento; stdio
klientai paleidžia savo serverius.

## Santrauka

Šie klientai demonstruoja aptikimą ir įrankių iškvietimus naudojant HTTP arba stdio.

## Kas toliau

Pereikite prie [LLM kliento pamokos](../03-llm-client/README.md).

## Trikčių šalinimas

### Dažnos problemos

1. **Ryšys atmestas**: Java atveju patikrinkite serverį ir galinį punktą.
2. **Modulis nerastas**: Įdiekite reikalingą jūsų kalbai skirtą MCP SDK
3. **Prieiga uždrausta**: Patikrinkite failų teises naudojant stdio transportą
4. **Įrankis nerastas**: Patikrinkite, ar serveris įgyvendina reikiamus įrankius

### Derinimo patarimai

1. **Įjunkite išsamų registravimą** savo MCP SDK
2. **Patikrinkite serverio žurnalus** ar nėra klaidų pranešimų
3. **Patikrinkite, ar įrankių pavadinimai ir signatūros** sutampa kliente ir serveryje
4. **Pirmiausia išbandykite su MCP Inspector** kad patikrintumėte serverio veikimą

## Susijusi dokumentacija

- [Pagrindinė kliento pamoka](./README.md)
- [MCP serverio pavyzdžiai](../01-first-server/README.md)
- [MCP integravimas su LLM](../03-llm-client/README.md)
- [Oficiali MCP dokumentacija](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->