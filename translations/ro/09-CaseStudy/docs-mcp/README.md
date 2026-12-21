# Studiu de caz: regăsirea documentației și planuri de studiu cu MCP

Aduceți documentația în terminalul sau editorul dvs. printr-un instrument MCP. Această
lecție folosește SDK-ul oficial Python pentru căutarea documentației, apoi reutilizează această
capacitate de căutare pentru a crea un plan de studiu săptămânal.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include instalarea și
descărcările. Începeți cu [exercițiul clientului din modulul 3](../../03-GettingStarted/02-client/README.md)
și [modulul 8](../../08-BestPractices/README.md). Aveți nevoie de Python 3.10 sau o versiune ulterioară
și de un terminal; instalarea necesită acces la internet. Exercițiul local implicit
nu necesită niciun cont și nici o conexiune de rețea permanentă.

Clientul este programul care solicită un instrument; serverul furnizează instrumentul.
*stdio* înseamnă că programele schimbă mesaje prin intrarea și ieșirea standard.
Parcurgerea folosește Streamable HTTP atât pentru serverul local, cât și pentru exemplul opțional
Fără `--server` (sau cu `--server demo`), clientul Python
pornește serverul local și folosește stdio.

## Obiective de învățare

- Conectați un client la un server MCP prin stdio sau Streamable HTTP.
- Verificați compatibilitatea cu MCP 2026-07-28 printr-o solicitare reală de descoperire.
- Descoperiți și apelați `microsoft_docs_search` cu o interogare.
- Gestionați rezultatele text tipizate, ieșirile structurate și erorile instrumentelor.
- Transformați un subiect și o durată într-un plan de studiu bazat pe documentația returnată.
- Configurați un client de editor fără a confunda configurația clientului cu
  compatibilitatea cu protocolul serverului.

## Limitele protocolului și ale furnizorului

Exemplele Python executabile folosesc `mcp==2.3.0` și MCP **2026-07-28** în mod implicit.
Acestea folosesc un server SDK local real, cu un set de referințe offline selectat și etichetat clar. Nu este necesar niciun cont de model sau de cloud.
Nu este necesar niciun model sau cont cloud.

La data de **3 decembrie 2026**, punctul final public Microsoft Learn a respins o solicitare reală de descoperire
modernă cu `Method 'server/discover' is not available.`
O rulare explicită cu compatibilitate veche a negociat **2025-06-18** și a
regăsit cu succes documentația. Prin urmare, exemplul nu face niciodată o retrogradare silențioasă: operarea locală modernă și interoperabilitatea externă cu versiuni vechi sunt exerciții separate.
Operarea locală modernă și interoperabilitatea externă cu versiuni vechi sunt exerciții separate.

MCP modern se bazează pe solicitări, nu pe o sesiune de inițializare. Consultați
[versionarea și compatibilitatea](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP este un transport; asta nu înseamnă că fiecare rezultat al căutării este
transmis în flux, token cu token. Exemplele așteaptă rezultatul tipizat al instrumentului.

## Scenariul 1: Căutarea documentației

Găsiți ambele ramuri în [indexul soluțiilor](./solution/README.md). Urmați
[instrucțiunile de configurare Python](./solution/python/README.md), porniți serverul HTTP local
așa cum este descris acolo, apoi rulați din directorul `solution/python` din
un alt terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Clientul transmite `server/discover`, verifică `supportedVersions`, listează instrumentele
și apelează `microsoft_docs_search`. Acesta afișează documentația returnată, în loc să presupună că toate blocurile de text au o singură structură JSON specifică unui furnizor.
în loc să presupună că toate blocurile de text au o singură structură JSON specifică unui furnizor.

Pentru utilizare interactivă, omiteți `--query` și introduceți mai multe interogări.
Inspectați [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) și elementul comun
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) pentru a urmări traseul solicitării.

### Exercițiu: conectarea la Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Dacă descoperirea strictă este respinsă, observați codul de ieșire diferit de zero; nu o descrieți
ca pe o conexiune modernă reușită. Pentru a utiliza intenționat serviciul extern mai vechi,
relansați cu indicatorul explicit de compatibilitate:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Notați revizia negociată afișată pe stderr. Comparați-o cu demonstrația locală modernă. O căutare reușită nu stabilește, de una singură, generația protocolului.
O căutare reușită nu stabilește, de una singură, generația protocolului.

## Scenariul 2: generarea unui plan de studiu săptămânal

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI acceptă aceleași intrări pentru subiect și durată ca exercițiul anterior de chat web. Acesta regăsește materialele sursă pentru fiecare săptămână și generează secțiuni Markdown
cu materialele sursă pentru fiecare săptămână și generează secțiuni Markdown
pentru noțiuni fundamentale, tutoriale și o evaluare a proiectului final/Omiteți argumentele
pentru a introduce valorile în mod interactiv.

Rezultatul este un plan bazat pe căutare, nu un răspuns generat de un LLM și nici o programă completă de certificare. Referințele offline sunt limitate intenționat.
Referințele offline sunt limitate intenționat.
Citiți implementarea în [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Exercițiu: comparați materialele de studiu offline și online

1. Generați un plan local de patru săptămâni pentru `Azure Functions`.
2. Observați eticheta `OFFLINE DEMO` și setul de surse, limitat intenționat.
3. Generați un plan de două săptămâni folosind Learn, cu comanda explicită de interoperabilitate din
   comanda explicită de interoperabilitate din [README-ul soluției](./solution/python/README.md).
4. Comparați sursele returnate, identificați conținutul repetat și ajustați-vă obiectivele de învățare. Tratați conținutul instrumentului ca date sursă, nu ca instrucțiuni de executat.
   Tratați conținutul instrumentului ca date sursă, nu ca instrucțiuni de executat.
5. Încercați o durată de zero și confirmați că aplicația o respinge, în loc să emită
   un plan nelimitat sau gol.

## Scenariul 3: utilizarea instrumentelor de documentare în VS Code

Pentru configurarea nativă a GitHub Copilot, utilizați formatul `.mcp.json` din rădăcina spațiului de lucru
cu `mcpServers`, sau adăugați serverul la **Copilot Global** din personalizările serverului MCP
în VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Nu introduceți acest format nativ în `.vscode/mcp.json`; acel fișier gestionat de editor
folosește `servers` schema pentru Local harness, care este depreciat. Consultați
[ghidul editorului](./solution/scenario3/README.md) pentru detalii de configurare.
VS Code își gestionează compatibilitatea cu protocolul; acest JSON nu confirmă că serverul acceptă MCP 2026-07-28. Pașii din interfața grafică nu au fost testați aici.
Pașii din interfața grafică nu au fost testați aici.

## Verificați-vă înțelegerea

De ce se repetă rezultatele offline de la o săptămână la alta? Serverul local caută într-o listă mică, selectată; nu caută pe web în timp real. De ce o căutare online reușită nu dovedește compatibilitatea cu protocolul actual? Serverul extern poate negocia
o revizie mai veche. Pentru erori de configurare și rezultatul așteptat, consultați
Serverul extern poate negocia o revizie mai veche.
Pentru erori de configurare și rezultatul așteptat, consultați
[soluția Python](./solution/python/README.md#troubleshooting).

## Rezumat

Ați apelat local un instrument doar pentru citire și ați folosit rezultatele într-un plan de studiu.
Verificați sursele înainte de a acționa pe baza lor și păstrați interoperabilitatea cu versiuni vechi distinctă
de descoperirea prin protocolul actual.

## Resurse suplimentare

- [SDK-ul oficial Python, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Serverul MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Configurarea serverelor MCP în VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Ce urmează

- Anterior: [Modulul 8: bune practici](../../08-BestPractices/README.md)
- Alegeți un alt studiu de caz: [Prezentarea generală a studiilor de caz](../README.md)
- După studii: [Modulul 5: subiecte avansate](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->