# Exemplu de configurare VS Code

Această lecție are ca țintă [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configurează un server local pentru Copilot în VS Code, apoi compară formatul de configurare legacy
gestionat de editor.

## Ce vei învăța

Adaugă un server stdio și verifică rezultatul unui apel de instrument.

## Cerințe preliminare

Folosește VS Code cu Copilot și [Primul server TypeScript](../../01-first-server/solution/typescript/README.md)
construit într-o clonă completă a depozitului.

## Configurarea actuală a Copilot

Construiește [Primul server TypeScript](../../01-first-server/solution/typescript/README.md).
Într-o sesiune Copilot, execută **MCP: Add Server**, alege **Command (stdio)**,
și introdu `node` urmată de calea absolută către `build/index.js`.
Dă-i numele `hello-mcp` și alege **Global** > **Copilot Global**. Roagă-l pe Copilot
să folosească `add` și verifică rezultatul instrumentului. Consultă [lecția](../README.md)
pentru pașii compleți.

## Exemplu de configurare legacy

Configurația de mai jos este un exemplu mai vechi, gestionat de editor, pentru
Local harness, depreciat. Intrările eligibile pot fi redirecționate către Copilot, dar promptul de intrare specific Local din exemplul .NET nu poate fi redirecționat. Consultă
înainte de a o reutiliza.
[referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
înainte de a o reutiliza.

### mcp.json gestionat de editor legacy

Iată un fișier pe care îl poți folosi ca referință, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copiază-l într-un `.vscode` folder din spațiul de lucru pe care îl deschizi în VS Code.

Modifică intrarea serverului după cum este necesar pentru a indica serverul tău, inclusiv comanda completă pentru a-l rula. Folosește o cale absolută sau `${workspaceFolder}`: o cale relativă, precum `build/index.js` funcționează numai dacă spațiul de lucru pe care l-ai deschis este propriul folder al serverului.

În fișierul exemplu menționat mai sus, intrarea serverului arată astfel. Se presupune că ai deschis acest depozit ca spațiu de lucru și pornește serverul TypeScript din [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), așadar construiește mai întâi acel server:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Este posibil să fie necesar să introduci rădăcina depozitului GitHub, care poate fi obținută din comandă, `git rev-parse --show-toplevel`.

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
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Intrarea node.js corespunde executării `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Intrarea .NET funcționează și cu `${workspaceFolder}` în loc de `${input:repository-root}` atunci când ai deschis depozitul ca spațiu de lucru.

- Modifică această intrare a serverului pentru a se potrivi cu locația fișierului serverului tău sau cu ceea ce este necesar pentru a porni serverul, în funcție de runtime-ul ales și de locația serverului.

## Utilizează funcționalitățile serverului legacy

- Fă clic pe `play` pictogramă, după ce ai adăugat *mcp.json* în folderul *.vscode* ,

    Observă că pictograma instrumentelor se schimbă pentru a afișa numărul mai mare de instrumente disponibile. Pictograma instrumentelor se află chiar deasupra câmpului de chat din GitHub Copilot.

## Rulează un instrument în interfața legacy

- Introdu o solicitare în fereastra de chat care corespunde descrierii instrumentului tău. De exemplu, pentru a declanșa instrumentul `add` scrie ceva de genul „adună 3 la 20”.

    Ar trebui să vezi un instrument afișat deasupra casetei de text a chatului, indicându-ți să-l selectezi pentru a-l rula, ca în această imagine:

    ![Interfața anterioară de chat solicitând aprobare pentru rularea instrumentului de adunare.](../../../../../translated_images/ro/vscode-agent.d5a0e0b897331060.webp)

    Selectarea instrumentului ar trebui să producă un rezultat numeric „23” dacă solicitarea ta a fost similară cu cea menționată mai sus.

## Depanare

Dacă Copilot nu poate porni serverul, verifică dacă serverul a fost construit și dacă
calea absolută configurată indică spre `build/index.js`.

## Verifică-ți înțelegerea

La ce se referă `${workspaceFolder}` în exemplul gestionat de editor? Este
folderul pe care l-ai deschis în VS Code, deci calea serverului trebuie să fie relativă la acel
folder. Configurarea nativă Copilot folosește un format diferit.

## Rezumat

Configurarea actuală Copilot și configurația legacy gestionată de editor folosesc formate diferite
pentru înregistrarea unui server.

## Ce urmează

Continuă cu transportul [stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->