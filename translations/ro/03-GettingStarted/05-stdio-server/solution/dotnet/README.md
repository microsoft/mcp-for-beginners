# Server MCP stdio - soluție .NET

Această lecție se concentrează pe [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu C# SDK oficial 2.4.1.

## Prezentare generală

Această soluție comunică prin intrarea și ieșirea standard, în loc să deschidă un ascultător HTTP. SDK-ul implementează descoperirea, metadatele versiunii și capabilităților pentru fiecare solicitare și `resultType` câmpurile.

## Ce veți învăța

Porniți un server stdio și inspectați cele patru instrumente ale sale.

## Cerințe preliminare

- [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) pentru Inspector 2.18.0
- Cunoștințe de bază despre injecția de dependențe în .NET
- Consultați [lecția despre stdio](../../README.md).

## Instrucțiuni de configurare

Rulați aceste comenzi din acest director.

### Pasul 1: Restaurați dependențele

```bash
dotnet restore
```

### Pasul 2: Compilați proiectul

```bash
dotnet build
```

## Rularea serverului

Serverul stdio rulează diferit față de vechiul server bazat pe HTTP. În loc să pornească un server web, comunică prin stdin/stdout:

```bash
dotnet run
```

**Important**: Serverul va părea că s-a blocat — acest lucru este normal! Așteaptă mesaje JSON-RPC de la stdin.
Serverul înregistrează numele și numerele furnizate în stderr. Folosiți exemple
care nu conțin date sensibile și examinați jurnalele înainte de a le partaja.

## Testarea serverului

Pentru verificări automate, urmați [instrucțiunile de testare .NET](../../../tests/dotnet/README.md) dintr-o clonă completă a depozitului. Acestea fixează versiunea protocolului `2026-07-28` și testează descoperirea și toate cele patru instrumente.

### Metoda 1: Utilizarea MCP Inspector (Recomandat)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Aceasta va:
1. Lansa serverul ca proces secundar
2. Deschide o interfață web pentru testare
3. Permite testarea interactivă a tuturor instrumentelor serverului

### Metoda 2: Testare directă din linia de comandă

Afișați instrumentele fără a deschide interfața interactivă:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Dacă registrul npm nu conține versiunea Inspector fixată,
[instrucțiunile de testare .NET](../../../tests/dotnet/README.md) explică cum să îl
compilați din sursă. Păstrați `--protocol-era modern` pentru a evita valoarea implicită
veche a CLI-ului.

### Instrumente disponibile

Serverul oferă următoarele instrumente:

- **add_numbers(a, b)**: Adună două numere
- **multiply_numbers(a, b)**: Înmulțește două numere
- **get_greeting(name)**: Generează o formulă de salut personalizată
- **get_server_info()**: Obține informații despre server

Metodele C# se numesc `AddNumbers`, `MultiplyNumbers`, și așa mai departe; SDK-ul MCP C# le publică în snake_case, așadar folosiți aceste nume când apelați instrumentele.

### Testarea cu Claude Desktop

Pentru a utiliza acest server cu Claude Desktop, adăugați această configurație în `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Mai întâi compilați proiectul și folosiți calea absolută către DLL-ul compilat, deoarece Claude
Desktop nu pornește serverul din acest director. Astfel, rezultatul compilării este de asemenea ținut
în afara fluxului protocolului stdio.

## Structura proiectului

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Alegerea transportului

Această aplicație de consolă folosește `Host.CreateApplicationBuilder()` și `WithStdioServerTransport()`. Pentru un serviciu de rețea, folosiți exemplul separat [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), care folosește ASP.NET Core și `app.MapMcp()`.

**Notă despre varianta veche:** HTTP+SSE este depreciat. Streamable HTTP este în continuare acceptat; nu este același transport ca abordarea HTTP+SSE depreciată.

## Funcționalități pentru dezvoltare

- **Injecția de dependențe**: Suport complet DI pentru servicii și înregistrarea în jurnal
- **Înregistrare structurată**: Înregistrare corectă în stderr folosind `ILogger<T>`
- **Atribute pentru instrumente**: Definirea clară a instrumentelor folosind `[McpServerTool]` atribute
- **Suport asincron**: Toate instrumentele acceptă operații asincrone
- **Gestionarea erorilor**: Gestionarea elegantă a erorilor și înregistrarea lor în jurnal

## Sfaturi pentru dezvoltare

- Folosiți `ILogger` pentru înregistrarea în jurnal (nu scrieți niciodată direct în stdout)
- Compilați cu `dotnet build` înainte de testare
- Testați cu Inspector pentru depanare vizuală
- Toate jurnalele sunt trimise în stderr: `Program.cs` setează `LogToStandardErrorThreshold = LogLevel.Trace` în jurnalizatorul de consolă, a cărui destinație implicită este stdout
- Serverul gestionează elegant semnalele de oprire

Această soluție demonstrează transportul stdio folosind .NET și specificația MCP
actuală.

## Depanare

Dacă Inspector nu poate porni serverul, verificați dacă `dotnet build` s-a încheiat cu succes și dacă
DLL-ul compilat există la calea indicată mai sus.

## Verificați-vă înțelegerea

De ce ar trebui jurnalele serverului să fie trimise în stderr? Stdout transportă mesajele MCP către client.

## Rezumat

Serverul gestionează apelurile instrumentelor prin stdio, fără să deschidă un port HTTP.

## Ce urmează

Continuați cu [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->