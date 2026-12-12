# Testați local exemplele .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosește oficialul C# SDK 2.4.1.

## Ce veți învăța

Folosiți această referință opțională, de nivel intermediar, împreună cu
[Testarea și depanarea](../../08-testing/README.md).
Aceasta face parte din estimarea de 45–90 de minute pentru lecție, fără a include configurarea.
Veți compila exemplele, veți rula o verificare locală pentru cinci servere și veți distinge un
rezultat al unui instrument de un test efectuat de un model live.

## Cerințe preliminare

Parcurgeți [Primul server .NET](../../01-first-server/solution/dotnet/README.md).
Pentru o recapitulare despre clienți, instrumente și transporturi, consultați
[Concepte de bază](../../../01-CoreConcepts/README.md).
Folosiți o clonă completă a depozitului, PowerShell 7 și
[SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime-ul 10.0.15). Numai runtime-ul nu poate compila exemplele.

Dacă SDK-ul nu se află în `PATH`, setați `DOTNET_HOST_PATH` la `dotnet`
executabilul său și `DOTNET_ROOT` la directorul său de instalare.

## Cum funcționează verificarea

Un *test de verificare rapidă* verifică de la un capăt la altul câteva operațiuni esențiale. Acesta pornește
asamblările Debug compilate (fișierele DLL), descoperă funcționalitățile fiecărui server și
apelează instrumentele acestuia. Un substitut local răspunde solicitării modelului; nu sunt necesare
date de autentificare în cloud.

## Compilare și rulare

### Pasul 1: Compilați exemplele

Din rădăcina depozitului, rulați acest bloc PowerShell:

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

### Pasul 2: Rulați testul de verificare rapidă

În același terminal, rulați:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Ultimele două linii ale unei rulări reușite sunt:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Dacă PowerShell nu poate găsi un SDK, rulați `& $dotnet --list-sdks` și căutați
`10.0.404`. Dacă lipsește un DLL, reluați pasul 1 din rădăcina depozitului:
programul de rulare caută `bin/Debug/net10.0`, nu o compilare Release.

## Ce acoperă testele

Clientul solicită `2026-07-28` fără a reveni la o versiune mai veche.
Folosește `server/discover` pentru a afla ce acceptă fiecare server, `tools/list`
pentru a lista instrumentele sale și `tools/call` pentru a le invoca pe fiecare. Testele verifică și
tipurile rezultatelor, informațiile cache-ului, ordonarea repetabilă și eroarea pentru versiunea
nesuportată (`-32022`). Solicitările HTTP conțin propriile informații de rutare;
nu au nevoie de o secvențiere de inițializare veche sau de un antet de sesiune.

Testele unitare aritmetice verifică direct calculatorul, inclusiv numerele prime
și împărțirea la zero. Clientul de bază trebuie să afișeze `Result: Sum 4`. Pentru
clientul de model, substitutul solicită apelarea `add`; fără aprobare interactivă,
clientul respinge apelul înainte de a-l trimite serverului MCP.

Programul de rulare compilează și `02-client/client_example_csharp.cs`
într-un proiect temporar și îl execută împotriva serverului stdio real.

Trei verificări contractuale fixează comportamentul SDK-ului care s-ar putea schimba la o actualizare de versiune.
Fiecare rulează un server și un client în același proces și citește JSON-ul transmis:

- **Fixarea protocolului.** Un client cu `McpClientOptions.ProtocolVersion` setat la
  `2026-07-28` trimite acea versiune în fiecare solicitare, în câmpul `_meta`. În raport cu un server
  care acceptă doar `2025-11-25`, eșuează în loc să revină la
  `initialize`.
- **Ieșire structurată anulabilă.** Un `null` membru pe care schema de ieșire a instrumentului îl
  cere este scris ca `null`, iar un rezultat `null` scalar este
  acceptat. O schemă care nu permite `null` îl respinge.
- **Conținut adnotat.** Conținutul `annotations` (audiență și prioritate) și
  link către resursă `icons` fac obiectul unei verificări de tip round-trip. Un rol de audiență necunoscut este respins.

Verificările pentru valori anulabile și conținut adnotat eșuează în C# SDK 2.4.0, care a omis membrii
obligatorii `null` și a returnat `-32603` pentru conținutul adnotat. Versiunea
2.4.1 le-a remediat pe amândouă.

Aceste servere anunță instrumente, nu resurse sau solicitări. Suita nu
verifică apeluri live în cloud, Docker, implementarea, editori interactivi sau
publicarea ahead-of-time (compilarea unui executabil autonom).
Nu sunt necesare date de autentificare sau servicii contra cost.

## Verificări cu Inspector CLI

Pentru a inspecta personal un rezultat individual, folosiți Node.js 26.14.0 LTS și
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Acest pas opțional este separat de testele SDK-ului.

Transmiteți `--protocol-era modern` pentru a testa protocolul acestei lecții. Lansați un
DLL compilat, nu `dotnet run` astfel încât rezultatul compilării să nu apară
în conexiune. Dacă registrul dvs. nu conține versiunea Inspector fixată,
folosiți versiunea sursă corespunzătoare, nu o versiune mai veche.

Urmați [ghidul de compilare din surse pentru Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
până la verificarea versiunii. În acea sesiune PowerShell, `$inspector` conține
calea absolută către fișierul CLI compilat. Reveniți la rădăcina acestui depozit,
apoi listați instrumentele primului server și apelați `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Lista conține `add`; apelul returnează text `Sum 6`. Pentru HTTP, porniți mai întâi
exemplul HTTP și înlocuiți argumentele executabilului și DLL-ului cu
`http://127.0.0.1:3001/mcp --transport http`. Folosiți numele instrumentului `add_numbers`;
textul rezultatului său este `6`. Rezultatul JSON al CLI-ului include datele instrumentului în `result`.
Aceste comenzi nu verifică interfața interactivă Inspector.

## Scanarea dependențelor native

Pentru a verifica proiectele și pachetele de care depind, folosiți aceeași
sesiune PowerShell ca la pasul 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Citiți rezultatul scanerului, precum și codul său de ieșire. O comandă reușită poate
raporta totuși pachete vulnerabile; o sursă de avertizări indisponibilă nu înseamnă o
scanare fără probleme.

## Verificați-vă înțelegerea

De ce apelul modelului simulat nu execută instrumentul? Testul rulează fără
aprobare interactivă, așadar clientul respinge apelul propus.

## Rezumat și pasul următor

Verificările locale conectează un client real la exemple fără a apela un model
live. Reveniți la [Testarea și depanarea](../../08-testing/README.md) pentru a
alege o verificare pentru propriul server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->