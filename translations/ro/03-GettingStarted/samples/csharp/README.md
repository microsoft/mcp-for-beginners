# Serviciul MCP Calculator de bază

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul C oficial# 2.4.1.

Acest serviciu oferă operații de calcul de bază prin Model Context Protocol (MCP). Este conceput ca un exemplu simplu pentru începătorii care învață despre implementările MCP.

Pentru mai multe informații, consultați [SDK-ul# C](https://github.com/modelcontextprotocol/csharp-sdk)

## Ce veți învăța

Conectați o gazdă la un calculator local și examinați rezultatul unui instrument.

## Cerințe preliminare și teste automate

Folosiți [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15). Dintr-o clonă completă a depozitului, urmați [instrucțiunile pentru testarea .NET](../../tests/dotnet/README.md) pentru a compila exemplul și a rula teste unitare aritmetice și un test strict `2026-07-28` de verificare stdio.
Consultați [lecția despre primul server](../../01-first-server/README.md).

SDK-ul gestionează descoperirea, metadatele per solicitare și plicurile de rezultate. Testul de verificare apelează fiecare instrument și confirmă că împărțirea la zero returnează o eroare a instrumentului.

## Caracteristici

Acest serviciu de calculator oferă următoarele capabilități:

1. **Operații aritmetice de bază**:
   - Adunarea a două numere
   - Scăderea unui număr din altul
   - Înmulțirea a două numere
   - Împărțirea unui număr la altul (cu verificarea împărțirii la zero)

## Configurare

Pentru o sesiune Copilot nouă, urmați [lecția VS Code](../../04-vscode/README.md)
pentru a adăuga un server **Command (stdio)** . Folosiți `dotnet run --project` urmat de
calea absolută către `03-GettingStarted/samples/csharp/src/calculator.csproj`
din copia dvs. locală. Puneți calea între ghilimele dacă include spații.

Următoarea configurație gestionată de editor este destinată harness-ului Local învechit.
Promptul său de intrare nu poate fi transmis către Copilot. Consultați
[referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
înainte de a o reutiliza.

1. **Configurați un server MCP vechi**:
   - Deschideți spațiul de lucru în VS Code.
   - Creați un `.vscode/mcp.json` fișier în dosarul spațiului de lucru pentru a configura serverele MCP. Exemplu de configurație:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Vi se va cere să introduceți rădăcina depozitului GitHub, care poate fi obținută din comandă, `git rev-parse --show-toplevel`.

## Utilizarea serviciului

Serviciul expune următoarele puncte finale API prin protocolul MCP:

- `add(numberA, numberB)`: Adună două numere
- `subtract(numberA, numberB)`: Scade al doilea număr din primul
- `multiply(numberA, numberB)`: Înmulțește două numere
- `divide(numberA, numberB)`: Împarte primul număr la al doilea (cu verificarea împărțirii la zero)
- `is_prime(number)`: Verifică dacă un număr este prim

## Testarea cu Github Copilot Chat în VS Code

1. Încercați să trimiteți o solicitare serviciului folosind protocolul MCP. De exemplu, puteți cere:
   - „Adună 5 și 3”
   - „Scade 10 din 4”
   - „Înmulțește 6 cu 7”
   - „Împarte 8 la 2”
   - „Este 37854 număr prim?”
2. Selectați în Copilot instrumentele serverului de calculator configurat. Examinați
   detaliile apelului instrumentului și rezultatul pentru a confirma că instrumentul a fost rulat.


## Versiunea containerizată

Soluția anterioară este excelentă atunci când aveți instalat SDK-ul .NET și toate dependențele sunt pregătite. Totuși, dacă doriți să partajați soluția sau să o rulați într-un alt mediu, puteți folosi versiunea containerizată.

1. Porniți Docker și asigurați-vă că rulează.
1. Într-un terminal, navigați la dosar `03-GettingStarted\samples\csharp\src` 
1. Pentru a compila o imagine Docker locală pentru serviciul de calculator, rulați:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publicarea unei imagini este opțională și necesită un registru și accesul corespunzător.
Exemplul local nu necesită încărcarea imaginii.

## Utilizarea versiunii Docker cu configurația veche

Următorul `servers` și `envFile` exemplu este gestionat de editor și nu este o configurație
Copilot nativă. Pentru o sesiune Copilot nouă, adăugați comanda
`docker run --rm -i mcp-calculator` folosind **MCP: Add Server** în schimb.

1. În `.vscode/mcp.json` fișier, înlocuiți configurația serverului cu următoarea:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Indicatorul `--rm` elimină containerul după oprire, iar `-i` menține
   intrarea standard deschisă pentru mesajele MCP. Ultimul argument este imaginea locală.

## Testarea versiunii Docker

În configurația veche gestionată de editor, porniți serverul folosind acțiunea
**Start** . Într-o sesiune Copilot, folosiți în schimb comanda configurată.
Apoi cereți calculatorului să efectueze o operație și examinați rezultatul instrumentului.

## Depanare

Dacă serverul nu pornește, verificați calea proiectului și SDK-ul .NET selectat.
Pentru opțiunea containerizată, verificați dacă Docker rulează și dacă imaginea locală
a fost compilată cu succes.

## Verificați-vă înțelegerea

De ce folosește comanda Docker `-i`? Menține intrarea standard deschisă pentru mesajele MCP
.

## Rezumat

Calculatorul local expune instrumente pentru operații aritmetice și verificarea numerelor prime prin stdio.

## Ce urmează

Continuați cu [primul client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->