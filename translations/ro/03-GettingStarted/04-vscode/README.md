# Utilizarea unui server din modul Agent GitHub Copilot

Această lecție are ca obiectiv [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Durată estimată:** 45–90 de minute, fără a include configurarea.
**Condiție prealabilă:** [Crearea unui client](../02-client/README.md), un server MCP local
Visual Studio Code și extensia GitHub Copilot.
Exercițiul folosește Node.js 26.14.0 LTS și o clonă completă a depozitului.

**Parcurs:** [Anterior: Client cu un LLM](../03-llm-client/README.md) |
[Următorul: transport stdio](../05-stdio-server/README.md).

Visual Studio Code cu GitHub Copilot este o gazdă MCP. Gazda creează un
client MCP pentru fiecare server, punând la dispoziție instrumentele acelui server în
editorul dvs. De exemplu, un server GitHub MCP vă poate permite să lucrați cu GitHub prin
prompturi, în loc să introduceți fiecare comandă într-un terminal.

## Prezentare generală

Această lecție prezintă modul în care se conectează un server MCP la o sesiune Copilot în
Visual Studio Code.

## Obiective de învățare

La finalul acestei lecții, veți putea să:

- Utilizați un server MCP prin Visual Studio Code.
- Rulați capabilități precum instrumentele prin GitHub Copilot.
- Configurați Visual Studio Code pentru a găsi și gestiona serverul MCP.

## Utilizare

Folosiți interfața VS Code pentru a adăuga serverul la o sesiune Copilot. Verificați
comanda și permisiunile serverului înainte de a-l porni.

### Exemple anterioare ale interfeței

Aceste capturi de ecran ilustrează o interfață anterioară. Urmați pașii actuali
de mai jos pentru sesiunile Copilot.

![Meniul anterior al modurilor de chat, cu Agent selectat.](../../../../translated_images/ro/chat-mode-agent.729a22473f822216.webp)
![Selectorul anterior de instrumente, care afișează instrumentele serverelor fetch și memory.](../../../../translated_images/ro/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Lista anterioară de servere, care afișează serverele fetch și memory oprite.](../../../../translated_images/ro/mcp-list-servers.fce89eefe3f30032.webp)

În secțiunile următoare, vom discuta mai mult despre folosirea interfeței vizuale.

## Abordare

Iată abordarea generală pe care trebuie să o urmăm:

- Configurați un fișier pentru a găsi serverul MCP.
- Porniți/Conectați-vă la serverul respectiv pentru a-i lista capabilitățile.
- Folosiți capabilitățile respective prin interfața GitHub Copilot Chat.

Acum că înțelegem fluxul, să încercăm să folosim un server MCP prin Visual Studio Code, într-un exercițiu.

## Exercițiu: Utilizarea unui server

În acest exercițiu, vom configura Visual Studio Code pentru a găsi serverul MCP, astfel încât să poată fi folosit din interfața GitHub Copilot Chat.

### -1- Compilați serverul

Acest exemplu presupune că ați deschis acest depozit în VS Code și începe cu primul server
[TypeScript](../01-first-server/solution/typescript/README.md).
Mai întâi compilați serverul respectiv, în propriul dosar de proiect:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Adăugați serverul la Copilot

1. Într-o sesiune de chat VS Code, selectați **Copilot** ca țintă a sesiunii.
1. Deschideți Command Palette, rulați **MCP: Add Server**, și alegeți **Command
   (stdio)**.
1. Introduceți `node` urmat de calea absolută către fișierul compilat
   `01-first-server/solution/typescript/build/index.js` din copia locală a depozitului.
   Puneți calea între ghilimele dacă include spații.
1. Denumiți serverul `hello-mcp`, apoi alegeți **Global** > **Copilot Global**.
   Verificați solicitarea de confirmare a încrederii în server înainte de a o accepta.

Configurarea ghidată folosește configurația nativă Copilot. Formatul mai vechi
`.vscode/mcp.json` `servers` este gestionat de editor și aparține
mediului Local învechit; intrările existente eligibile pot fi redirecționate, dar
nu ar trebui folosit ca opțiune implicită pentru o nouă configurare Copilot. Consultați
[referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru partajarea în spațiul de lucru și compatibilitate.

### -3- Rulați un instrument

1. Cereți-i lui Copilot să folosească instrumentul `hello-mcp` de adunare pentru a aduna 22 și 1.
1. Verificați și aprobați apelul instrumentului, dacă vi se solicită. Verificați detaliile apelului
   pentru a confirma că a folosit instrumentul `add` și a returnat 23.

Dacă serverul nu pornește, verificați calea absolută, confirmați că `node` se află în
PATH și examinați rezultatul serverului prin **MCP: List Servers**. Pentru
mai mult ajutor, consultați [depanarea MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Temă

Adăugați serverul la Copilot, apelați instrumentul său `add` și examinați rezultatul.
Apoi dezactivați serverul când nu mai aveți nevoie de el.

## Soluție

[Soluție](./solution/README.md)

## Idei-cheie

Ideile-cheie ale acestui capitol sunt următoarele:

- Visual Studio Code cu GitHub Copilot este o gazdă care creează un client pentru
  fiecare server MCP la care se conectează.
- Interfața GitHub Copilot Chat este modalitatea prin care interacționați cu serverele.
- Configurația nativă Copilot diferă de formatul mai vechi, gestionat de editor.
  Nu includeți chei API în fișiere de configurare partajate.

## Verificați-vă înțelegerea

De ce trebuie verificat apelul instrumentului, precum și răspunsul din chat? Detaliile apelului instrumentului
arată ce instrument MCP a fost invocat și ce a returnat.

## Exemple

- [Calculator Java](../samples/java/calculator/README.md)
- [Calculator .NET](../samples/csharp/README.md)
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