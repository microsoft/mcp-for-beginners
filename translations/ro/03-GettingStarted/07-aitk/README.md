# Utilizarea unui server cu Microsoft Foundry Toolkit pentru Visual Studio Code

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător; opțional. **Durată estimată:** 45–90 de minute, fără a include
configurarea. **Cerință preliminară:** [Primul tău server](../01-first-server/README.md).

**Parcurs opțional:** Începe cu [primul tău server](../01-first-server/README.md);
apoi revino la [parcursul de învățare](../README.md#your-learning-path).

Când construiești un agent AI, nu este vorba doar despre generarea unor răspunsuri inteligente; este vorba și despre a-i oferi agentului tău capacitatea de a acționa. Aici intervine Model Context Protocol (MCP) . MCP le permite agenților să acceseze cu ușurință instrumente și servicii externe într-un mod consecvent. Gândește-te la acest protocol ca la conectarea agentului tău la o trusă de instrumente pe care o poate *folosi* .
Aceasta este doar o analogie, nu produsul Microsoft Foundry Toolbox; consultă
[Toolkit vs Toolbox vs bridge](#toolkit-vs-toolbox-vs-bridge).

Să presupunem că conectezi un agent la serverul tău MCP pentru calculator. Dintr-odată, agentul poate efectua operații matematice doar primind o solicitare precum „Cât face 47 înmulțit cu 89?” — fără să fie nevoie să codifici logica direct sau să creezi API-uri personalizate.

## Prezentare generală

Această lecție prezintă modul în care poți conecta un server MCP pentru calculator la un agent cu ajutorul
[Microsoft Foundry Toolkit pentru Visual Studio Code](https://aka.ms/AIToolkit),
permițându-i agentului să efectueze operații matematice prin intermediul limbajului natural.

Microsoft Foundry Toolkit simplifică dezvoltarea și testarea aplicațiilor
AI generative cu modele locale și găzduite în cloud.

*Notă*: În prezent, Toolkit acceptă șabloane MCP Python și TypeScript.

## Toolkit vs Toolbox vs bridge

Trei denumiri asemănătoare, cu semnificații diferite
([glosar](../../00-Introduction/glossary.md#foundry-toolkit)).

| Denumire | Ce este | Când se utilizează | Aflați mai multe |
| --- | --- | --- | --- |
| **Foundry Toolkit** | O extensie VS Code, utilizată în această lecție | Dezvolți agenți și servere MCP în editorul tău | [Prezentare generală Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Un punct final MCP gestionat într-un proiect Foundry pentru numeroase instrumente: servere MCP, OpenAPI, A2A, căutare web și altele | Mai mulți agenți au nevoie de un singur punct final guvernat; necesită Azure (resurse plătite) | [Prezentare generală Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Un tipar de curs: codul gazdă oferă instrumente MCP unui agent Foundry sub formă de instrumente de funcție | Vrei ca propriul cod să aprobe și să execute fiecare apel | [Lecția 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) și [apelarea funcțiilor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit poate genera cod de pornire pentru un toolbox. Un instrument Toolbox marcat ca
`require_approval=always` nu blochează `tools/call`, așadar codul agentului tău trebuie să
[întrebe mai întâi utilizatorul](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Notă despre protocol:** Compatibilitatea Toolbox cu MCP 2026-07-28 nu a fost
> testată; acest curs nu face nicio afirmație privind compatibilitatea. Urmărește problema în
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Obiective de învățare

La sfârșitul acestei lecții, vei putea să:

- Utilizezi un server MCP cu Microsoft Foundry Toolkit.
- Configurezi un agent pentru a-i permite să descopere și să utilizeze instrumentele oferite de serverul MCP.
- Utilizezi instrumente MCP prin limbaj natural.

## Abordare

Iată, la nivel înalt, cum trebuie să procedăm:

- Creăm un agent și definim solicitarea sa de sistem.
- Creăm un server MCP cu instrumente pentru calculator.
- Conectăm Agent Builder la serverul MCP.
- Testăm apelarea instrumentelor de către agent folosind limbaj natural.

Acum că înțelegem fluxul, să configurăm un agent AI pentru a utiliza instrumente externe prin MCP și a-și îmbunătăți capacitățile!

## Cerințe preliminare

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit pentru Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 și un proiect Microsoft Foundry cu o implementare de model.
  Solicitările către model pot genera costuri.

## Exercițiu: Utilizarea unui server

În acest exercițiu, vei construi, rula și îmbunătăți un agent AI cu instrumente din
un server MCP în Visual Studio Code, folosind Microsoft Foundry Toolkit.

### -0- Pas preliminar: adaugă o implementare Microsoft Foundry GPT-5.1

Creează o resursă Microsoft Foundry, implementează **GPT-5.1**, și adaugă implementarea
la **My Models**. Consultă
[programul de retragere a modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
atunci când alegi o implementare.

1. Deschide **Microsoft Foundry Toolkit** din **bara de activități**.
1. În secțiunea **Catalog** , selectează **Models** pentru a deschide **Model Catalog**. Dacă selectezi **Models** , se deschide **Model Catalog** într-o filă nouă a editorului.
1. Conectează-te la proiectul Microsoft Foundry și selectează implementarea **GPT-5.1** .
1. Fă clic pe **+ Add** pentru a adăuga implementarea la lista **My Models** .
1. În **bara de activități**, , confirmă că implementarea apare în listă.

### -1- Creează un agent

Agent **Agent (Prompt) Builder** îți permite să creezi și să personalizezi propriii agenți bazați pe inteligență artificială. În această secțiune, vei crea un agent nou și îi vei atribui un model care va genera conversația.

1. Deschide **Microsoft Foundry Toolkit** din **bara de activități**.
1. În secțiunea **Tools** , selectează **Agent (Prompt) Builder**. Dacă selectezi **Agent (Prompt) Builder** , se deschide **Agent (Prompt) Builder** într-o filă nouă a editorului.
1. Fă clic pe butonul **+ New Agent** . Extensia va lansa un expert de configurare prin intermediul **Command Palette**.
1. Introdu numele **Calculator Agent** și apasă **Enter**.
1. În **Agent (Prompt) Builder**, , selectează implementarea Foundry **GPT-5.1** .

### -2- Creează o solicitare de sistem pentru agent

După ce ai generat structura agentului, e timpul să-i definești personalitatea și scopul. În această secțiune, vei folosi funcția **Generate system prompt** pentru a descrie comportamentul dorit al agentului — în acest caz, al unui agent pentru calculator — și vei solicita modelului să redacteze solicitarea de sistem în locul tău.

1. În secțiunea **Prompts** , fă clic pe butonul **Generate system prompt** . Acest buton deschide generatorul de solicitări, care folosește inteligența artificială pentru a genera o solicitare de sistem pentru agent.
1. În fereastra **Generate a prompt** , introdu următoarele: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Fă clic pe butonul **Generate** . În colțul din dreapta jos va apărea o notificare care confirmă generarea solicitării de sistem. După finalizarea generării, solicitarea va apărea în câmpul **System prompt** din **Agent (Prompt) Builder**.
1. Revizuiește **System prompt** și modifică-l dacă este necesar.

### -3- Creează un server MCP

Acum că ai definit solicitarea de sistem a agentului — care îi ghidează comportamentul și răspunsurile — este timpul să-i oferi capabilități practice. În această secțiune, vei crea un server MCP pentru calculator, cu instrumente care efectuează adunări, scăderi, înmulțiri și împărțiri. Serverul îi va permite agentului să efectueze operații matematice în timp real ca răspuns la solicitări în limbaj natural.

![Captură de ecran a secțiunii de jos a interfeței Calculator Agent din Microsoft Foundry Toolkit pentru Visual Studio Code.](../../../../translated_images/ro/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit include șabloane pentru crearea serverelor MCP. Vom
folosi șablonul Python pentru serverul MCP al calculatorului.

Pentru acest exercițiu local, menține serverul legat de interfața loopback. Nu trimite informații sensibile
în solicitări și nu partaja acreditări; furnizorul modelului primește solicitările.

*Notă*: În prezent, Toolkit acceptă șabloane MCP Python și TypeScript.

1. În secțiunea **Tools** din **Agent (Prompt) Builder**, , fă clic pe butonul **+ MCP Server** . Extensia va lansa un expert de configurare prin intermediul **Command Palette**.
1. Selectează **+ Add Server**.
1. Selectează **Create a New MCP Server**.
1. Selectează **python-weather** ca șablon.
1. Selectează **Default folder** pentru a salva șablonul serverului MCP.
1. Introdu următorul nume pentru server: **Calculator**
1. Se va deschide o nouă fereastră Visual Studio Code. Selectează **Yes, I trust the authors**.
1. Folosind terminalul, (**Terminal** > **New Terminal**), creează un mediu virtual: `python -m venv .venv`
1. Folosind terminalul, activează mediul virtual:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Deschide **pyproject.toml** și asigură-te că `mcp` dependența este fixată la SDK-ul Python 2.x folosit în această lecție: `"mcp[cli]>=2.3.0,<3"`.
1. Folosind terminalul, instalează dependențele: `pip install -e .[dev]`
1. În vizualizarea **Explorer** din **bara de activități**, , extinde directorul **src** și selectează **server.py** pentru a deschide fișierul în editor.
1. Înlocuiește codul din fișierul **server.py** cu următorul cod și salvează:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Deschide **src/\_\_init\_\_.py**. În mcp 2.x, `host` și `port` se transmit către `server.run()` în loc să fie setate în `server.settings`. Dacă șablonul conține `server.settings.port = port` și `server.settings.host = "127.0.0.1"`, elimină aceste două linii și modifică apelul `server.run(...)` din aceeași ramură, astfel încât serverul să folosească transportul Streamable HTTP (al punctului final `/mcp`) în locul transportului SSE depreciat:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Deschide **.aitk/mcp.json**. Dacă intrarea serverului folosește `"type": "sse"` cu un URL care se termină în `/sse`, modific-o astfel încât Agent Builder să se conecteze la punctul final Streamable HTTP (păstrează numele serverului și portul generate de șablon):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Rulează agentul cu serverul MCP pentru calculator

Acum că agentul tău are instrumente, e timpul să le folosești! În această secțiune, vei trimite solicitări agentului pentru a testa și a valida dacă acesta folosește instrumentul corespunzător de pe serverul MCP pentru calculator.

![Captură de ecran a Calculator Agent care invocă instrumentele MCP ale calculatorului în Microsoft Foundry Toolkit.](../../../../translated_images/ro/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Vei rula local serverul MCP pentru calculator. Componenta **Agent
Builder** găzduiește un client MCP care se conectează la acesta.

1. Apasă `F5` pentru a începe depanarea serverului MCP. Se va deschide **Agent (Prompt) Builder** într-o filă nouă a editorului. Starea serverului este vizibilă în terminal.
1. În câmpul **User prompt** din **Agent (Prompt) Builder**, , introdu următoarea solicitare: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Fă clic pe butonul **Run** pentru a genera răspunsul agentului.
1. Verifică rezultatul agentului. Rezultatul aritmetic corect este **$55**.
1. Verifică detaliile apelării instrumentelor. Modelul poate alege instrumente diferite sau poate răspunde
   fără să folosească vreun instrument. O rulare bazată pe instrumente ar putea urma acești pași:
    - Agentul selectează instrumentele **multiply** și **subtract** .
    - Valorile corespunzătoare `a` și `b` sunt atribuite instrumentului **multiply** .
    - Valorile corespunzătoare `a` și `b` sunt atribuite instrumentului **subtract** .
    - Răspunsul fiecărui instrument este furnizat în câmpul corespunzător **Tool Response**.
    - Rezultatul final al modelului este furnizat în câmpul final **Model Response**.
1. Trimite solicitări suplimentare pentru a testa mai amănunțit agentul. Poți modifica solicitarea existentă din câmpul **User prompt** făcând clic în câmp și înlocuind solicitarea existentă.
1. După ce ai terminat de testat agentul, poți opri serverul din **terminal** introducând **CTRL/CMD+C** pentru a ieși.

## Depanare

Dacă instalarea dependențelor eșuează, verifică versiunea Python și rezultatul
din terminal, apoi încearcă din nou după activarea mediului virtual. Dacă agentul
nu se poate conecta, verifică portul generat și rezultatul din terminalul serverului.

## Temă

Încearcă să adaugi o intrare pentru un instrument suplimentar în fișierul **server.py** al tău (de exemplu, să returneze rădăcina pătrată a unui număr). Trimite solicitări suplimentare care ar necesita ca agentul să utilizeze noul instrument (sau instrumentele existente). Nu uita să repornești serverul pentru a încărca instrumentele adăugate.

## Soluție

[Soluție](./solution/README.md)

## Idei principale

Ideile principale ale acestui capitol sunt următoarele:

- Microsoft Foundry Toolkit poate utiliza servere MCP și instrumentele acestora.
- Poți adăuga instrumente noi la serverele MCP, extinzând capacitățile agentului pentru a răspunde cerințelor în schimbare.
- Microsoft Foundry Toolkit include șabloane de server MCP pentru crearea de instrumente personalizate.

## Verifică-ți cunoștințele

Ce ar trebui să faci după ce adaugi un instrument la un server în execuție? Repornește
serverul, apoi verifică dacă gazda descoperă și invocă noul instrument.

## Resurse suplimentare

- [Documentația Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Ce urmează

Revino la [parcursul de învățare](../README.md#your-learning-path) pentru a continua cu
lecțiile esențiale și etapa de securitate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->