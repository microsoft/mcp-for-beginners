# Exemplu de configurare VS Code

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configurează un server local pentru Copilot în VS Code, apoi compară formatul vechi de configurare gestionat de
editor.

## Ce vei învăța

Adaugă un server stdio și verifică rezultatul unui apel de instrument.

## Cerințe preliminare

Folosește VS Code cu Copilot și [Primul server TypeScript](../../01-first-server/solution/typescript/README.md)
construit într-o clonă completă a depozitului.

## Configurarea actuală a Copilot

Construiește [Primul server TypeScript](../../01-first-server/solution/typescript/README.md).
Într-o sesiune Copilot, rulează **MCP: Add Server**, selectează **Command (stdio)**,
și introdu `node` urmat de calea absolută către fișierul compilat `build/index.js`.
Denumește-l `hello-mcp` și alege **Global** > **Copilot Global**. Cere-i lui Copilot
să-i folosească `add` instrumentul și verifică rezultatul acestuia. Consultă [lecția](../README.md)
pentru pașii compleți.

## Exemplu de configurare veche

Configurația de mai jos este un exemplu mai vechi, gestionat de editor, pentru
Local harness depreciat. Intrările eligibile pot fi redirecționate către Copilot, dar
promptul de intrare specific Local din exemplul .NET nu poate fi redirecționat. Consultă
[referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
înainte de a o reutiliza.

### mcp.json gestionat de editorul vechi

Iată un fișier pe care îl poți folosi ca referință, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copiază-l într-un `.vscode` folder din spațiul de lucru pe care îl deschizi în VS Code.

Modifică intrarea serverului după cum este necesar pentru a indica serverul tău, inclusiv comanda completă pentru a-l rula. Folosește o cale absolută sau `${workspaceFolder}`: o cale relativă, precum `build/index.js` funcționează numai când spațiul de lucru deschis este chiar folderul serverului.

În fișierul exemplu menționat mai sus, intrarea serverului arată astfel. Presupune că ai deschis acest depozit ca spațiu de lucru și pornește serverul TypeScript din [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), așadar compilează mai întâi serverul respectiv:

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

Este posibil să trebuiască să introduci rădăcina depozitului GitHub, care poate fi preluată din comandă, `git rev-parse --show-toplevel`.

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

Intrarea node.js corespunde rulării `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Intrarea .NET funcționează și cu `${workspaceFolder}` în loc de `${input:repository-root}` când ai deschis depozitul ca spațiu de lucru.

- Modifică această intrare de server astfel încât să corespundă locației fișierului serverului tău sau cerințelor de pornire a serverului, în funcție de runtime-ul și locația serverului alese.

## Folosește funcționalitățile serverului vechi

- Fă clic pe pictograma `play` , după ce ai adăugat *mcp.json* în folderul *.vscode* ,

    Observă că pictograma instrumentelor se schimbă pentru a indica numărul mai mare de instrumente disponibile. Pictograma instrumentelor se află chiar deasupra câmpului de chat din GitHub Copilot.

## Rulează un instrument în interfața veche

- Introdu în fereastra de chat un prompt care corespunde descrierii instrumentului tău. De exemplu, pentru a declanșa instrumentul `add` scrie ceva precum „adaugă 3 la 20”.

    Ar trebui să vezi un instrument afișat deasupra casetei de text a chatului, pe care îl poți selecta pentru a-l rula, ca în această imagine:

    ![Interfața de chat anterioară solicitând aprobarea rulării instrumentului de adunare.](../../../../../translated_images/ro/vscode-agent.d5a0e0b897331060.webp)

    Selectarea instrumentului ar trebui să producă un rezultat numeric „23”, dacă promptul tău a fost precum cel menționat anterior.

## Depanare

Dacă Copilot nu poate porni serverul, verifică dacă serverul a fost compilat și dacă
calea absolută configurată indică spre `build/index.js`.

## Verifică-ți înțelegerea

La ce se referă `${workspaceFolder}` în exemplul gestionat de editor? Este
folderul deschis în VS Code, așadar calea serverului trebuie să fie relativă la acel
folder. Configurarea nativă Copilot folosește un format diferit.

## Rezumat

Configurarea actuală Copilot și configurația veche gestionată de editor folosesc
formate diferite pentru înregistrarea unui server.

## Ce urmează

Continuă cu transportul [stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->