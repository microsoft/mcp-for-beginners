# Testează local exemplele .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește versiunea oficială C a# SDK 2.4.1.

## Ce vei învăța

Folosește această referință opțională, de nivel intermediar, împreună cu
[Testare și depanare](../../08-testing/README.md).
Aceasta face parte din estimarea de 45–90 de minute pentru lecția respectivă, fără timpul de configurare.
Vei compila exemplele, vei efectua o verificare locală pentru cinci servere și vei deosebi un rezultat al unui
instrument de un test efectuat de un model activ.

## Cerințe preliminare

Parcurge [Primul server .NET](../../01-first-server/solution/dotnet/README.md).
Pentru o recapitulare despre clienți, instrumente și transporturi, consultă
[Concepte de bază](../../../01-CoreConcepts/README.md).
Folosește o clonă completă a depozitului, PowerShell 7 și
[SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime-ul 10.0.15). Runtime-ul singur nu poate compila exemplele.

Dacă SDK-ul nu este în `PATH`, setează `DOTNET_HOST_PATH` la `dotnet`
executabilul său și `DOTNET_ROOT` la directorul său de instalare.

## Cum funcționează verificarea

Un *test de verificare rapidă* verifică de la un capăt la altul câteva operații esențiale. Acesta pornește
ansamblurile compilate pentru Debug (fișierele DLL), descoperă funcționalitățile fiecărui server și
apelează instrumentele acestuia. Un substitut local răspunde solicitării modelului; nu sunt necesare
acreditări pentru servicii cloud.

## Compilare și rulare

### Pasul 1: Compilează exemplele

Din rădăcina depozitului, execută acest bloc PowerShell:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Pasul 2: Rulează testul de verificare rapidă

În același terminal, execută:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Ultimele două rânduri ale unei rulări reușite sunt:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Dacă PowerShell nu găsește un SDK, execută `& $dotnet --list-sdks` și caută
`10.0.404`. Dacă lipsește un DLL, repetă pasul 1 din rădăcina depozitului:
programul de rulare caută `bin/Debug/net10.0`, nu o compilare Release.

## Ce acoperă testele

Clientul solicită `2026-07-28` fără a reveni la o versiune mai veche.
Folosește `server/discover` pentru a afla ce acceptă fiecare server, `tools/list`
pentru a lista instrumentele sale și `tools/call` pentru a le apela pe fiecare. Testele verifică și
tipurile de rezultate, informațiile din cache, ordonarea repetabilă și eroarea de versiune
nesuportată (`-32022`). Solicitările HTTP conțin propriile informații de rutare;
nu au nevoie de o secvență veche de inițializare sau de un antet de sesiune.

Testele unitare pentru aritmetică verifică direct calculatorul, inclusiv numerele prime
și împărțirea la zero. Clientul de bază trebuie să afișeze `Result: Sum 4`. Pentru
clientul cu model, substitutul solicită apelarea `add`; fără aprobare interactivă,
clientul respinge apelul înainte de a-l trimite către serverul MCP.

Programul de rulare compilează și `02-client/client_example_csharp.cs`
într-un proiect temporar și îl execută împotriva serverului stdio real.

Trei verificări contractuale fixează comportamentul SDK-ului, care s-ar putea schimba la o actualizare de versiune.
Fiecare rulează un server și un client în același proces și citește JSON-ul transmis:

- **Versiune de protocol fixată.** Un client cu `McpClientOptions.ProtocolVersion` setat la
  `2026-07-28` trimite acea versiune în câmpul `_meta`al fiecărei solicitări. În fața unui server
  care acceptă doar `2025-11-25`, acesta eșuează în loc să revină la
  `initialize`.
- **Ieșire structurată cu valori null.** Un `null` câmp pe care schema de ieșire a instrumentului îl
  impune este transmis ca `null`, iar un rezultat scalar `null` este
  acceptat. O schemă care nu permite `null` îl respinge.
- **Conținut adnotat.** Conținutul `annotations` (cu publicul-țintă și prioritatea) și conținutul cu
  link către resursă `icons` parcurg întregul ciclu. Un rol de public-țintă necunoscut este respins.

Verificările pentru valorile null și conținutul adnotat eșuează cu C# SDK 2.4.0, care a eliminat câmpurile
obligatorii `null` și a returnat `-32603` pentru conținutul adnotat. Versiunea
2.4.1 a remediat ambele probleme.

Aceste servere anunță instrumente, nu resurse sau solicitări. Suita nu
verifică apeluri cloud reale, Docker, implementarea, editorii interactivi sau publicarea
ahead-of-time (compilarea unui executabil independent).
Nu sunt necesare acreditări sau servicii contra cost.

## Verificări cu Inspector CLI

Pentru a inspecta singur un rezultat individual, folosește Node.js 26.14.0 LTS și
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Acest pas opțional este separat de testele SDK-ului.

Transmite `--protocol-era modern` pentru a testa protocolul acestei lecții. Lansează un
DLL compilat, nu `dotnet run` astfel încât rezultatul compilării să nu apară
în conexiune. Dacă registrul tău nu conține versiunea fixată a Inspector,
folosește versiunea corespunzătoare a codului sursă, nu una mai veche.

Urmează [ghidul pentru compilarea din sursă a Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
până la verificarea versiunii. În acea sesiune PowerShell, `$inspector` conține
calea absolută către fișierul CLI compilat. Revino la rădăcina acestui depozit,
apoi listează instrumentele primului server și apelează `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Lista conține `add`; apelul returnează textul `Sum 6`. Pentru HTTP, pornește mai întâi exemplul
HTTP și înlocuiește argumentele pentru executabil și DLL cu
`http://127.0.0.1:3001/mcp --transport http`. Folosește numele instrumentului `add_numbers`;
textul rezultatului său este `6`. Rezultatul JSON al CLI-ului încadrează datele instrumentului în `result`.
Aceste comenzi nu verifică interfața interactivă Inspector.

## Scanarea dependențelor native

Pentru a verifica proiectele și pachetele de care depind, folosește aceeași
sesiune PowerShell ca la pasul 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Consultă rezultatul scanării, precum și codul de ieșire. O comandă reușită poate
semnala totuși pachete vulnerabile; o sursă de avize indisponibilă nu înseamnă că scanarea este
curată.

## Verifică-ți înțelegerea

De ce apelul simulat al modelului nu rulează instrumentul? Testul se execută fără
aprobare interactivă, așa că clientul respinge apelul propus.

## Rezumat și pasul următor

Verificările locale conectează un client real la exemple fără a apela un model
activ. Revino la [Testare și depanare](../../08-testing/README.md) pentru a
alege o verificare pentru propriul server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->