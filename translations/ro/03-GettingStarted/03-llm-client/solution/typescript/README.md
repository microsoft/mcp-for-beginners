# Rularea acestui exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest client folosește un model lingvistic de mari dimensiuni (LLM) de la un furnizor: enumeră instrumentele serverului
MCP, le transmite modelului și apelează instrumentul ales de model.

## Ce veți învăța

Să transmiteți definițiile instrumentelor MCP unui model și să executați instrumentul selectat de acesta.

## Cerințe preliminare

Aveți nevoie de [Node.js](https://nodejs.org/) 26.14.0 LTS și de o implementare a unui model în
Microsoft Foundry (Azure OpenAI). Folosiți o versiune LTS acceptată de Node.js.
Rulați comenzile de mai jos din acest director. Solicitările către furnizor pot genera costuri.

## -1- Instalați dependențele

```bash
npm ci
```

## -2- Configurați Microsoft Foundry

Pentru o verificare offline, rulați `npm test`. Acesta compilează exemplul, simulează modelul
de la endpointul local și testează aprobarea și refuzul în modul non-interactiv. Acest lucru
nu verifică o implementare Microsoft Foundry activă.

Implementați un model activ, precum `gpt-5.1` în Microsoft Foundry, apoi setați:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

În PowerShell, setați aceleași valori cu:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Înlocuiți substituenții cu propriile valori. `AZURE_OPENAI_DEPLOYMENT` este
numele implementării, care poate fi diferit de numele modelului. Nu publicați cheile în depozit.
Furnizorul primește promptul și descrierile instrumentelor. Folosiți exemple
care nu conțin date sensibile și consultați politicile furnizorului privind gestionarea datelor.

## -3- Compilați exemplul

```bash
npm run build
```

## -4- Rulați clientul

```sh
npm run client
```

Clientul pornește serverul (`build/index.js`) prin intrarea standard și
ieșirea (stdio) și se închide când termină. Ar trebui să vedeți un rezultat similar cu:
Dacă modelul selectează un instrument, verificați-i numele și argumentele și introduceți `y` pentru a
aproba. Un refuz sau o intrare non-interactivă determină oprirea în siguranță. Modelul poate
răspunde fără să selecteze un instrument.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Acest exemplu afișează rezultatul instrumentului; nu îl trimite înapoi modelului
pentru a genera un răspuns final. Jurnalele includ argumentele și rezultatele instrumentului, așa că folosiți
date de intrare care nu sunt sensibile și consultați jurnalele înainte de a le partaja.

## Depanare

Dacă clientul indică faptul că `AZURE_OPENAI_ENDPOINT` și
`AZURE_OPENAI_API_KEY` sunt necesare, setați-le pe ambele în terminalul din care rulați
clientul. Dacă implementarea nu este găsită, verificați endpointul și
`AZURE_OPENAI_DEPLOYMENT` implementarea dvs. din Foundry.

## Verificați ce ați înțeles

Demonstrează testul offline că implementarea dvs. Foundry funcționează? Nu. Acesta simulează
endpointul modelului și nu verifică autorizarea în cloud.

## Rezumat

Modelul selectează un instrument, iar clientul MCP îl execută.

## Ce urmează

Continuați cu [utilizarea unui server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->