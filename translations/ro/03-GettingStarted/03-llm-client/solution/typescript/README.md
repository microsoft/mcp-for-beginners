# Rularea acestui exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest client utilizează un model lingvistic de mari dimensiuni (LLM) de la un furnizor: enumeră
instrumentele serverului MCP, le transmite modelului și apelează instrumentul ales de model.

## Ce vei învăța

Transmite definițiile instrumentelor MCP unui model și execută instrumentul selectat de acesta.

## Cerințe preliminare

Ai nevoie de [Node.js](https://nodejs.org/) 26.14.0 LTS și de o implementare de model în
Microsoft Foundry (Azure OpenAI). Utilizează o versiune LTS acceptată de Node.js.
Execută comenzile de mai jos din acest director. Solicitările către furnizor pot genera costuri.

## -1- Instalează dependențele

```bash
npm ci
```

## -2- Configurează Microsoft Foundry

Pentru o verificare offline, execută `npm test`. Compilează exemplul, simulează endpointul modelului
de pe localhost și testează aprobarea și refuzul în modul non-interactiv. Acest lucru
nu verifică o implementare Microsoft Foundry activă.

Implementează un model activ, cum ar fi `gpt-5.1` în Microsoft Foundry, apoi setează:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

În PowerShell, setează aceleași valori cu:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Înlocuiește substituenții cu propriile valori. `AZURE_OPENAI_DEPLOYMENT` este
numele implementării, care poate fi diferit de numele modelului. Nu include cheile în commit.
Furnizorul primește solicitarea și descrierile instrumentelor. Utilizează
exemple care nu conțin informații sensibile și consultă politicile furnizorului privind tratarea datelor.

## -3- Compilează exemplul

```bash
npm run build
```

## -4- Rulează clientul

```sh
npm run client
```

Clientul pornește serverul (`build/index.js`) prin intrarea standard și
ieșirea (stdio) și se închide după terminare. Ar trebui să vezi un rezultat similar cu:
Dacă modelul selectează un instrument, verifică-i numele și argumentele și introdu `y` pentru
a-l aproba. Un refuz sau o intrare non-interactivă determină eșecul în mod sigur. Este posibil ca modelul să
răspundă fără să selecteze un instrument.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Acest exemplu afișează rezultatul instrumentului; nu îl trimite înapoi modelului
pentru un răspuns final. Jurnalele includ argumentele și rezultatele instrumentului, așa că utilizează
intrări care nu conțin informații sensibile și verifică jurnalele înainte de a le distribui.

## Depanare

Dacă clientul raportează că `AZURE_OPENAI_ENDPOINT` și
`AZURE_OPENAI_API_KEY` sunt necesare, setează-le pe ambele în terminalul în care rulezi
clientul. Dacă implementarea nu este găsită, verifică endpointul și
`AZURE_OPENAI_DEPLOYMENT` în raport cu implementarea ta din Foundry.

## Verifică-ți înțelegerea

Testul offline demonstrează că implementarea Foundry funcționează? Nu. Simulează endpointul
modelului și nu verifică autorizarea în cloud.

## Rezumat

Modelul selectează un instrument, iar clientul MCP îl execută.

## Ce urmează

Continuă cu [utilizarea unui server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->