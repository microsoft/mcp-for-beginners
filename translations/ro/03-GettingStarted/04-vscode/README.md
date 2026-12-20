# Utilizarea unui server din modul Agent GitHub Copilot

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Estimare de timp:** 45–90 de minute, fără timpul de configurare.
**Cerință prealabilă:** [Creează un client](../02-client/README.md), un server MCP
local, Visual Studio Code și extensia GitHub Copilot.
Exercițiul folosește Node.js 26.14.0 LTS și o clonă completă a depozitului.

**Parcurs:** [Anterior: Client cu un LLM](../03-llm-client/README.md) |
[Următorul: transport stdio](../05-stdio-server/README.md).

Visual Studio Code cu GitHub Copilot este o gazdă MCP. Gazda creează un
client MCP pentru fiecare server, punând la dispoziție instrumentele acelui server în
editorul tău. De exemplu, un server GitHub MCP îți poate permite să lucrezi cu GitHub prin
prompturi, în loc să tastezi fiecare comandă într-un terminal.

## Prezentare generală

În această lecție vei afla cum să conectezi un server MCP la o sesiune Copilot în
Visual Studio Code.

## Obiective de învățare

La sfârșitul acestei lecții, vei putea să:

- Folosești un server MCP prin Visual Studio Code.
- Rulezi capabilități precum instrumentele prin GitHub Copilot.
- Configurezi Visual Studio Code pentru a găsi și gestiona serverul MCP.

## Utilizare

Folosește interfața VS Code pentru a adăuga serverul la o sesiune Copilot. Verifică
comanda și permisiunile serverului înainte de a-l porni.

### Exemple de interfață anterioară

Aceste capturi de ecran ilustrează o interfață anterioară. Pentru sesiunile Copilot, urmează pașii actuali
de mai jos.

![Meniu anterior pentru modul de chat, cu Agent selectat.](../../../../translated_images/ro/chat-mode-agent.729a22473f822216.webp)
![Selector anterior de instrumente, cu instrumentele serverelor fetch și memory.](../../../../translated_images/ro/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Listă anterioară de servere, cu serverele fetch și memory oprite.](../../../../translated_images/ro/mcp-list-servers.fce89eefe3f30032.webp)

În secțiunile următoare, vom discuta mai pe larg despre utilizarea interfeței vizuale.

## Abordare

Iată, la nivel general, cum trebuie să procedăm:

- Configurăm un fișier pentru a găsi serverul MCP.
- Pornim//Ne conectăm la serverul respectiv pentru a-i lista capabilitățile.
- Folosim capabilitățile respective prin interfața GitHub Copilot Chat.

Acum că am înțeles fluxul, hai să încercăm să folosim un server MCP prin Visual Studio Code, cu ajutorul unui exercițiu.

## Exercițiu: utilizarea unui server

În acest exercițiu, vom configura Visual Studio Code pentru a găsi serverul MCP, astfel încât să poată fi folosit din interfața GitHub Copilot Chat.

### -1- Construirea serverului

Acest exemplu presupune că ai deschis acest depozit în VS Code și începe cu
[primul server TypeScript](../01-first-server/solution/typescript/README.md).
Mai întâi construiește serverul în propriul dosar de proiect:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Adăugarea serverului la Copilot

1. Într-o sesiune de chat VS Code, selectează **Copilot** ca țintă a sesiunii.
1. Deschide Command Palette, execută **MCP: Add Server**, și alege **Command
   (stdio)**.
1. Introdu `node` urmat de calea absolută către fișierul compilat
   `01-first-server/solution/typescript/build/index.js` din copia ta de lucru.
   Pune calea între ghilimele dacă include spații.
1. Denumește serverul `hello-mcp`, apoi alege **Global** > **Copilot Global**.
   Verifică solicitarea de confirmare a încrederii în server înainte de a o accepta.

Configurarea ghidată folosește configurația nativă a Copilot. Formatul mai vechi
`.vscode/mcp.json` `servers` este gestionat de editor și aparține
mecanismului Local învechit; intrările existente eligibile pot fi redirecționate, dar
nu ar trebui folosit ca opțiune implicită pentru o configurare Copilot nouă. Consultă
[referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru partajarea în spațiul de lucru și compatibilitate.

### -3- Rularea unui instrument

1. Cere-i lui Copilot să folosească instrumentul `hello-mcp` de adunare pentru a aduna 22 și 1.
1. Verifică și aprobă apelul instrumentului dacă ți se solicită. Consultă detaliile apelului
   pentru a confirma că a folosit instrumentul `add` și a returnat 23.

Dacă serverul nu pornește, verifică calea absolută și confirmă că `node` se află în
PATH-ul tău; apoi inspectează ieșirea serverului prin **MCP: List Servers**. Pentru
mai mult ajutor, consultă [Depanarea MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Temă

Adaugă serverul la Copilot, apelează instrumentul său `add` și inspectează rezultatul.
Apoi dezactivează serverul când nu mai ai nevoie de el.

## Soluție

[Soluție](./solution/README.md)

## Idei principale

Iată ideile principale ale acestui capitol:

- Visual Studio Code cu GitHub Copilot este o gazdă care creează un client pentru
  fiecare server MCP la care se conectează.
- Interfața GitHub Copilot Chat este modul în care interacționezi cu serverele.
- Configurația nativă Copilot diferă de formatul mai vechi, gestionat de editor.
  Nu include chei API în fișiere de configurare partajate.

## Verifică-ți înțelegerea

De ce să verifici apelul instrumentului, pe lângă răspunsul din chat? Detaliile apelului
arată ce instrument MCP a fost invocat și ce rezultat a returnat.

## Exemple

- [Calculator Java](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [Calculator JavaScript](../samples/javascript/README.md)
- [Calculator TypeScript](../samples/typescript/README.md)
- [Calculator Python](../samples/python/README.md)

## Resurse suplimentare

- [Documentația Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Ce urmează

- Următorul: [Crearea unui server stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->