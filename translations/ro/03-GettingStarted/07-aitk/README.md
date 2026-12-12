# Utilizarea unui server cu Microsoft Foundry Toolkit pentru Visual Studio Code

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător; opțional. **Durată estimată:** 45–90 de minute, fără
configurare. **Condiție prealabilă:** [Primul dvs. server](../01-first-server/README.md).

**Parcurs opțional:** Începeți de la [primul dvs. server](../01-first-server/README.md);
apoi reveniți la [parcursul de învățare](../README.md#your-learning-path).

Când construiți un agent AI, nu este vorba doar despre generarea unor răspunsuri inteligente; este vorba și despre capacitatea agentului de a acționa. Aici intervine Model Context Protocol (MCP) Acesta le permite agenților să acceseze cu ușurință instrumente și servicii externe într-un mod consecvent. Gândiți-vă la acesta ca la conectarea agentului la o trusă de instrumente pe care o poate *folosi cu adevărat* .
Aceasta este doar o analogie, nu produsul Microsoft Foundry Toolbox; consultați
[Toolkit vs Toolbox vs bridge](#toolkit-vs-toolbox-vs-bridge).

Să presupunem că conectați un agent la serverul dvs. MCP de calculator. Dintr-odată, agentul poate efectua operații matematice doar primind o solicitare precum „Cât fac 47 înmulțit cu 89?” — fără să fie nevoie să codificați logica direct sau să construiți API-uri personalizate.

## Prezentare generală

Această lecție explică modul de conectare a unui server MCP de calculator la un agent cu
[Microsoft Foundry Toolkit pentru Visual Studio Code](https://aka.ms/AIToolkit),
permițând agentului să efectueze operații matematice folosind limbajul natural.

Microsoft Foundry Toolkit simplifică dezvoltarea și testarea aplicațiilor de inteligență artificială generativă
cu modele locale și găzduite în cloud.

*Notă*: În prezent, Toolkit acceptă șabloane MCP pentru Python și TypeScript.

## Toolkit vs Toolbox vs bridge

Trei denumiri asemănătoare înseamnă lucruri diferite
([glosar](../../00-Introduction/glossary.md#foundry-toolkit)).

| Denumire | Ce este | Când se utilizează | Aflați mai multe |
| --- | --- | --- | --- |
| **Foundry Toolkit** | O extensie VS Code, utilizată în această lecție | Dezvoltați agenți și servere MCP în editorul dvs. | [Prezentare generală Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Un endpoint MCP gestionat într-un proiect Foundry pentru numeroase instrumente: servere MCP, OpenAPI, A2A, căutare pe web și altele | Mai mulți agenți au nevoie de un singur endpoint guvernat; necesită Azure (resurse cu plată) | [Prezentare generală Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Punte MCP** | Un model de curs: codul gazdă oferă instrumente MCP unui agent Foundry sub formă de instrumente pentru apelarea funcțiilor | Doriți ca propriul cod să aprobe și să execute fiecare apel | [Lecția 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) și [apelarea funcțiilor](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit poate genera scheletul de cod pentru un toolbox. Un instrument Toolbox marcat
`require_approval=always` nu blochează `tools/call`, așadar codul agentului dvs. trebuie să
[întrebe mai întâi utilizatorul](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Notă despre protocol:** Compatibilitatea Toolbox cu MCP 2026-07-28 nu a fost
> testată; acest curs nu face nicio afirmație privind compatibilitatea. Urmăriți situația în
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Utilizați un server MCP cu Microsoft Foundry Toolkit.
- Configurați o configurație de agent astfel încât acesta să poată descoperi și utiliza instrumentele oferite de serverul MCP.
- Utilizați instrumentele MCP prin limbaj natural.

## Abordare

Iată abordarea generală pe care trebuie să o urmăm:

- Creați un agent și definiți-i solicitarea de sistem.
- Creați un server MCP cu instrumente de calculator.
- Conectați Agent Builder la serverul MCP.
- Testați invocarea instrumentelor de către agent prin limbaj natural.

Acum, după ce am înțeles fluxul, să configurăm un agent AI care să utilizeze instrumente externe prin MCP, sporindu-și astfel capacitățile!

## Cerințe preliminare

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit pentru Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 și un proiect Microsoft Foundry cu o implementare de model.
  Solicitările către model pot genera costuri.

## Exercițiu: Utilizarea unui server

În acest exercițiu, veți construi, rula și îmbunătăți un agent AI cu instrumente de la
un server MCP în Visual Studio Code, folosind Microsoft Foundry Toolkit.

### -0- Pas preliminar: adăugați o implementare Microsoft Foundry GPT-5.1

Creați o resursă Microsoft Foundry, implementați **GPT-5.1**, și adăugați implementarea
la **My Models**. Consultați
[calendarul de retragere a modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
atunci când alegeți o implementare.

1. Deschideți **Microsoft Foundry Toolkit** din **bara de activități**.
1. În secțiunea **Catalog** selectați **Models** pentru a deschide **Model Catalog**. Selectarea opțiunii **Models** deschide **Model Catalog** într-o filă nouă a editorului.
1. Conectați proiectul Microsoft Foundry și selectați implementarea **GPT-5.1** dvs.
1. Faceți clic pe **+ Add** pentru a adăuga implementarea la lista **My Models** .
1. În **bara de activități**, confirmați că implementarea apare în listă.

### -1- Creați un agent

Agent **Agent (Prompt) Builder** vă permite să creați și să personalizați propriii agenți bazați pe inteligență artificială. În această secțiune, veți crea un agent nou și îi veți atribui un model care să susțină conversația.

1. Deschideți **Microsoft Foundry Toolkit** din **bara de activități**.
1. În secțiunea **Tools** selectați **Agent (Prompt) Builder**. Selectarea opțiunii **Agent (Prompt) Builder** deschide **Agent (Prompt) Builder** într-o filă nouă a editorului.
1. Faceți clic pe butonul **+ New Agent** . Extensia va lansa un expert de configurare prin intermediul **Command Palette**.
1. Introduceți numele **Calculator Agent** și apăsați **Enter**.
1. În **Agent (Prompt) Builder**, selectați implementarea Foundry **GPT-5.1** dvs.

### -2- Creați o solicitare de sistem pentru agent

După generarea scheletului agentului, este timpul să-i definiți personalitatea și scopul. În această secțiune, veți folosi caracteristica **Generate system prompt** pentru a descrie comportamentul dorit al agentului — în acest caz, al unui agent de calculator — și pentru a solicita modelului să redacteze solicitarea de sistem în locul dvs.

1. În secțiunea **Prompts** faceți clic pe butonul **Generate system prompt** . Acest buton deschide generatorul de solicitări, care folosește inteligența artificială pentru a genera o solicitare de sistem pentru agent.
1. În fereastra **Generate a prompt** introduceți următoarele: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Faceți clic pe butonul **Generate** . În colțul din dreapta jos va apărea o notificare care confirmă generarea solicitării de sistem. După finalizarea generării, solicitarea va apărea în câmpul **System prompt** din **Agent (Prompt) Builder**.
1. Examinați **System prompt** și modificați-o dacă este necesar.

### -3- Creați un server MCP

Acum că ați definit solicitarea de sistem a agentului — care îi ghidează comportamentul și răspunsurile — este timpul să-i oferiți capacități practice. În această secțiune, veți crea un server MCP de calculator cu instrumente pentru efectuarea operațiilor de adunare, scădere, înmulțire și împărțire. Acest server îi va permite agentului să efectueze operații matematice în timp real ca răspuns la solicitări în limbaj natural.

![Captură de ecran a secțiunii de jos a interfeței Calculator Agent din Microsoft Foundry Toolkit pentru Visual Studio Code.](../../../../translated_images/ro/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit include șabloane pentru crearea serverelor MCP. Vom
folosi șablonul Python pentru serverul MCP de calculator.

Păstrați serverul legat de loopback pentru acest exercițiu local. Nu trimiteți informații sensibile
în solicitări și nu partajați acreditări; furnizorul modelului primește solicitările.

*Notă*: În prezent, Toolkit acceptă șabloane MCP pentru Python și TypeScript.

1. În secțiunea **Tools** din **Agent (Prompt) Builder**, faceți clic pe butonul **+ MCP Server** . Extensia va lansa un expert de configurare prin intermediul **Command Palette**.
1. Selectați **+ Add Server**.
1. Selectați **Create a New MCP Server**.
1. Selectați **python-weather** ca șablon.
1. Selectați **Default folder** pentru a salva șablonul serverului MCP.
1. Introduceți următorul nume pentru server: **Calculator**
1. Se va deschide o fereastră nouă Visual Studio Code. Selectați **Yes, I trust the authors**.
1. Folosind terminalul (**Terminal** > **New Terminal**), creați un mediu virtual: `python -m venv .venv`
1. Folosind terminalul, activați mediul virtual:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Deschideți **pyproject.toml** și asigurați-vă că `mcp` dependența este fixată la SDK-ul Python 2.x utilizat în această lecție: `"mcp[cli]>=2.3.0,<3"`.
1. Folosind terminalul, instalați dependențele: `pip install -e .[dev]`
1. În vizualizarea **Explorer** din **bara de activități**, extindeți directorul **src** și selectați **server.py** pentru a deschide fișierul în editor.
1. Înlocuiți codul din fișierul **server.py** cu următorul cod și salvați:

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

1. Deschideți **src/\_\_init\_\_.py**. În mcp 2.x, `host` și `port` sunt transmise către `server.run()` în loc să fie setate pe `server.settings`. Dacă șablonul conține `server.settings.port = port` și `server.settings.host = "127.0.0.1"`, eliminați aceste două linii și modificați apelul `server.run(...)` din aceeași ramură, astfel încât serverul să utilizeze transportul HTTP Streamable (pentru endpoint `/mcp`) în locul transportului SSE învechit:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Deschideți **.aitk/mcp.json**. Dacă intrarea serverului utilizează `"type": "sse"` cu un URL care se termină în `/sse`, modificați-o astfel încât Agent Builder să se conecteze la endpointul HTTP Streamable (păstrați numele serverului și portul generate de șablon):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Rulați agentul cu serverul MCP de calculator

Acum că agentul are instrumente, este timpul să le folosiți! În această secțiune, veți trimite solicitări agentului pentru a testa și valida dacă acesta folosește instrumentul potrivit de pe serverul MCP de calculator.

![Captură de ecran a agentului Calculator Agent care invocă instrumentele MCP de calculator în Microsoft Foundry Toolkit.](../../../../translated_images/ro/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Veți rula serverul MCP de calculator pe mașina locală. Componenta **Agent
Builder** găzduiește un client MCP care se conectează la acesta.

1. Apăsați `F5` pentru a începe depanarea serverului MCP. Componenta **Agent (Prompt) Builder** se va deschide într-o filă nouă a editorului. Starea serverului este vizibilă în terminal.
1. În câmpul **User prompt** din **Agent (Prompt) Builder**, introduceți următoarea solicitare: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Faceți clic pe butonul **Run** pentru a genera răspunsul agentului.
1. Examinați rezultatul agentului. Rezultatul aritmetic corect este **$55**.
1. Verificați detaliile apelurilor de instrumente. Modelul poate alege alte instrumente sau poate răspunde
   fără să folosească vreun instrument. O execuție bazată pe instrumente ar putea urma acești pași:
    - Agentul selectează instrumentele **de înmulțire** și **de scădere** .
    - Valorile corespunzătoare `a` și `b` sunt atribuite instrumentului de **înmulțire** .
    - Valorile corespunzătoare `a` și `b` sunt atribuite instrumentului de **scădere** .
    - Răspunsul fiecărui instrument este furnizat în câmpul corespunzător **Tool Response**.
    - Rezultatul final al modelului este furnizat în câmpul final **Model Response**.
1. Trimiteți solicitări suplimentare pentru a testa agentul în continuare. Puteți modifica solicitarea existentă din câmpul **User prompt** făcând clic în câmp și înlocuind solicitarea existentă.
1. După ce terminați testarea agentului, puteți opri serverul din **terminal** introducând **CTRL/CMD+C** pentru a ieși.

## Depanare

Dacă instalarea dependențelor eșuează, verificați versiunea Python și rezultatul
din terminal, apoi încercați din nou după activarea mediului virtual. Dacă agentul
nu se poate conecta, verificați portul generat și rezultatul din terminalul serverului.

## Temă

Încercați să adăugați o intrare de instrument suplimentară în fișierul **server.py** dvs. (de exemplu: returnarea rădăcinii pătrate a unui număr). Trimiteți solicitări suplimentare care ar determina agentul să utilizeze noul instrument (sau instrumentele existente). Nu uitați să reporniți serverul pentru a încărca instrumentele nou adăugate.

## Soluție

[Soluție](./solution/README.md)

## Idei principale

Ideile principale ale acestui capitol sunt următoarele:

- Microsoft Foundry Toolkit poate utiliza servere MCP și instrumentele acestora.
- Puteți adăuga instrumente noi la serverele MCP, extinzând capacitățile agentului pentru a răspunde cerințelor în schimbare.
- Microsoft Foundry Toolkit include șabloane de servere MCP pentru crearea de instrumente personalizate.

## Verificați-vă înțelegerea

Ce ar trebui să faceți după ce adăugați un instrument la un server aflat în execuție? Reporniți serverul
apoi verificați dacă gazda descoperă și invocă noul instrument.

## Resurse suplimentare

- [Documentația Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Ce urmează

Reveniți la [parcursul de învățare](../README.md#your-learning-path) pentru a continua
lecțiile fundamentale și etapa de securitate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->