# Samostojni primeri odjemalcev MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ti samostojni primeri dopolnjujejo [vadnico za odjemalce](./README.md).
Izberite jezik in si oglejte, kako odjemalec odkrije strežnik ter pokliče njegova orodja.
Vsi primeri ne ponujajo enakih operacij.

## Kaj se boste naučili

Prepoznati prenos, zagnati odjemalca in pregledati rezultate njegovih orodij.

## Predpogoji

Dokončajte lekciji [prvi strežnik](../01-first-server/README.md) in
[prvi odjemalec](./README.md) Namestite izvajalno okolje za jezik in
odvisnosti, navedene za izbrani primer. Java se poveže z že
delujočim strežnikom; drugi primeri zaženejo strežnik prek standardnega vhoda in
izhoda (stdio).

## Odjemalci, ki so na voljo

### 1. Odjemalec Java (`client_example_java.java`)

- **Prenos**: Streamable HTTP
- **Ciljni strežnik**: `http://127.0.0.1:8080/mcp`
- **Funkcije**:
  - Sodobno odkrivanje in zmogljivosti strežnika
  - Prikaz seznama orodij
  - Operacije kalkulatorja (seštevanje, odštevanje, množenje, deljenje, pomoč)
  - Izpiše rezultate orodij

**Zagon:**

Datoteka deklarira `SDKClient` in uporablja uradni sodobni Java SDK 2.2.0.
Zaženite prvi strežnik Java, nato pa iz tega imenika prevedite to samostojno kopijo z Java 25
in Maven 3.9.16. Ta primer za PowerShell uporablja začasni
izhodni imenik, ne da bi zamenjal izvorno rešitev:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Ko končate, odstranite ta določen začasni imenik.
Izhod vsebuje razpoložljiva orodja in rezultate za operacije
kalkulatorja ter orodje za pomoč.

### 2. C# odjemalec (`client_example_csharp.cs`)

- **Prenos**: Stdio (Standardni vhod/Izhod)
- **Ciljni strežnik**: Prevedeni prvi strežnik .NET, zagnan z `dotnet`
- **Funkcije**:
  - Samodejni zagon strežnika prek prenosa stdio
  - Prikaz seznama orodij
  - Orodje `add` orodje (C# SDK objavi metodo `Add` kot `add`)
  - Pridobivanje besedilnega rezultata iz `CallToolResult`

**Zagon:** uporabite .NET SDK 10.0.404. V tem imeniku zgradite strežnik,
nato pa poleg primera ustvarite konzolni projekt:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Seznam orodij in `Add 5 + 3 = Sum 8` sta prikazana v izhodu.
Izberite nov `csharp-example` imenik, da ne prepišete obstoječih datotek.

### 3. Odjemalec TypeScript (`client_example_typescript.ts`)

- **Prenos**: Stdio (Standardni vhod/Izhod)
- **Ciljni strežnik**: Strežnik TypeScript iz projekta `01-first-server/solution/typescript`
- **Funkcije**:
  - Prikaz seznama orodij in orodje `add` orodje
  - Prikaz seznama predlog virov in njihovo branje `greeting://World`
  - Prikaz seznama pozivov in poziv `review-code` poziv
  - Zapre povezavo, da se proces zaključi

**Zagon:** Z Node.js 26.14.0 odjemalec zažene strežnik z
`node build/index.js`, zato ga zaženite iz projekta TypeScript prvega strežnika.
Preverite, ali `src/client_example_typescript.ts` ne obstaja, preden kopirate:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Izhod vsebuje `Add 5 + 3 = 8`, pozdravni vir in poziv za pregled.
Kopija ostane v imeniku `src` projekta prvega strežnika.

### 4. Odjemalec Python (`client_example_python.py`)

- **Prenos**: Stdio (Standardni vhod/Izhod)  
- **Ciljni strežnik**: Strežnik Python iz projekta `01-first-server/solution/python`
- **Funkcije**:
  - Vzorec Async/await za operacije
  - Odkrivanje orodij ter orodji `add` in `subtract` orodji
  - Prikaz seznama predlog virov in njihovo branje `greeting://World`

**Zagon:** V tem imeniku uporabite CPython 3.13.17 in navidezno okolje
z nameščenim Python SDK za MCP. Oglejte si
[vodnik za prvi strežnik Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Izhod izpiše orodja, rezultate seštevanja in odštevanja ter pozdrav.
Natančna predstavitev strukturiranih rezultatov je odvisna od SDK-ja.

## Ključne razlike med implementacijami

| Jezik | Prenos | Zagon strežnika | Izvajanje | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Zunanji | Sinhrono | Java MCP SDK |
| C# | Stdio | Samodejno | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Samodejno | Async/await | Node MCP SDK |
| Python | Stdio | Samodejno | AsyncIO | Python MCP SDK |

## Preverite razumevanje

Pri katerem primeru je treba strežnik zagnati ločeno? Pri odjemalcu Java; odjemalci stdio
zaženejo svoje strežnike.

## Povzetek

Ti odjemalci prikazujejo odkrivanje in klice orodij prek HTTP ali stdio.

## Kaj sledi

Nadaljujte na [lekcijo o odjemalcih LLM](../03-llm-client/README.md).

## Odpravljanje težav

### Pogoste težave

1. **Povezava je zavrnjena**: Pri Javi preverite strežnik in končno točko.
2. **Modula ni mogoče najti**: Namestite zahtevani MCP SDK za svoj jezik
3. **Dostop zavrnjen**: Preverite dovoljenja za datoteke pri prenosu stdio
4. **Orodja ni mogoče najti**: Preverite, ali strežnik implementira pričakovana orodja

### Nasveti za odpravljanje napak

1. **Omogočite podrobno beleženje** v svojem MCP SDK-ju
2. **Preverite dnevnike strežnika** za sporočila o napakah
3. **Preverite, ali se imena in podpisi orodij** ujemajo med odjemalcem in strežnikom
4. **Najprej preizkusite z MCP Inspectorjem** in preverite delovanje strežnika

## Povezana dokumentacija

- [Glavna vadnica za odjemalce](./README.md)
- [Primeri strežnikov MCP](../01-first-server/README.md)
- [MCP z integracijo LLM](../03-llm-client/README.md)
- [Uradna dokumentacija MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->