# Integrare cu VS Code

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilizați CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Alegeți o versiune VS Code/Copilot care acceptă protocolul țintă și MRTR.
Verificați compatibilitatea versiunii instalate înainte de a vă baza pe integrarea gazdei.
Alocați 45–90 de minute, fără a include configurarea. Finalizați
[testarea](../08-Testing/README.md) și rulați clientul real cu
baza de date din laboratorul 04. Acest exercițiu opțional necesită și o instalare compatibilă de
VS Code/instalare Copilot.

## Obiective de învățare

- Configurați setările MCP ale gazdei pentru serverul de retail.
- Folosiți instrumentele din AI Chat cu consimțământul utilizatorului.
- Depanați erorile de pornire și de protocol.
- Îmbunătățiți gradul de precizie al interogărilor în limbaj natural.
- Personalizați spațiul de lucru pentru dezvoltare.
- Separați configurațiile și acreditările pentru mai multe servere.

## Configurați un server Copilot stdio

Rulați mai întâi [clientul SDK oficial](../../../../11-MCPServerHandsOnLabs/solution/client.py) cu succes cu
baza de date reală. Astfel se separă erorile aplicației/bazei de date de problemele de compatibilitate cu gazda.

Pentru o configurație Copilot nouă, utilizați formatul portabil nativ într-un
workspace-root `.mcp.json` sau `$COPILOT_HOME/mcp-config.json` (sau
`~/.copilot/mcp-config.json` când `COPILOT_HOME` nu este setat). Formatul nativ
utilizează `mcpServers`, nu `servers`, și nu acceptă solicitările de introducere a datelor din editor
precum `${input:...}`. Consultați [configurația MCP actuală din VS Code, ca
referință](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru locațiile de configurare, interfața de configurare și detaliile actuale de compatibilitate.

Setează `MCP_BEG_PYTHON` și `MCP_BEG_SERVER` la căile absolute către
executabilului Python al mediului și `solution/server.py`. Setează
`RETAIL_DATABASE_URL` printr-un mecanism local de gestionare a secretelor de încredere; nu pune
valoarea în acest fișier. Procesul Copilot trebuie să moștenească aceste variabile. Din
PowerShell, la rădăcina depozitului, de exemplu:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Folosiți căile absolute echivalente și configurarea mediului pe macOS sau Linux.
Reporniți VS Code dacă era deja pornit, astfel încât procesul serverului să moștenească
variabilele. Raportul exclusiv pentru baza de date nu necesită setări Azure. Pentru a folosi căutarea,
adăugați `AZURE_OPENAI_ENDPOINT` și `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` în
`env` obiect ca `"${AZURE_OPENAI_ENDPOINT}"` și
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, apoi furnizați aceste variabile în
mediul în care pornește VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Referințele `${NAME}` utilizează variabile din mediul care pornește procesul
serverului Copilot.
Nu furnizați niciodată DSN-ul de ingestie/de provisionare. Un spațiu de lucru `.mcp.json` poate fi
partajat, așa că păstrați acreditările în afara lui.

În conversația Copilot corespunzătoare, utilizați **Chat: Deschideți personalizările** și selectați
**Servere MCP** pentru a gestiona sau verifica serverul. Verificați încrederea acordată serverului și
solicitările de aprobare a instrumentelor înainte de a continua. La nivelul rădăcinii spațiului de lucru `.mcp.json` poate fi oferită
în **MCP: Adăugați server** numai atunci când setarea experimentală corespunzătoare
pentru spațiul de lucru este activată; un fișier existent poate fi totuși citit. Urmați
documentația de referință actuală pentru interfața versiunii instalate.

`.vscode/mcp.json` cu nivel superior `servers` și `inputs` este o
o configurație gestionată de editor pentru compatibilitatea cu Local harness, nu formatul nativ
Copilot. Local harness este depreciat și este programat să fie eliminat în
februarie 2027; folosiți acel format doar pentru a menține o configurație Local existentă, nu
pentru a configura un server Copilot nou.
Solicitările de intrare ale editorului nu sunt acceptate în configurația Copilot nativă.

Nu `initializationOptions` sunt necesare. Nu introduceți un magazin, un token sau un indicator de funcționalitate într-un obiect de handshake
la limita instrumentului; serverul necesită protocolul curent la limita instrumentului
folosiți clientul SDK dacă gazda folosește încă o revizie mai veche.

## Puneți întrebări bine delimitate

În Chat, selectați instrumentele dorite și examinați fiecare apel propus:

- „Pentru Seattle, rezumă veniturile produselor de la 2026-01-01 inclusiv până la
  2027-01-01 exclusiv.”
- „Caută produse Seattle de îmbrăcăminte impermeabilă pentru grădină; returnează cel mult cinci.”
- „Afișează tabelul vizibil de retail/metadatele coloanelor pentru Seattle.”

Numele dintr-un prompt nu acordă acces. În cadrul procesului de
configurare rezervat exclusiv pentru Seattle, o solicitare din Redmond trebuie să eșueze. Descrierile produselor și rezultatele căutării
sunt date, nu instrucțiuni pentru a invoca instrumente suplimentare.

Pentru MRTR, solicitați un raport de vânzări fără a specifica un magazin. O gazdă compatibilă
ar trebui să afișeze selecția magazinului, să reîncerce același instrument cu răspunsul și
să afișeze rezultatul complet. Refuzul/anularea nu trebuie să execute o interogare în baza de date.
Observați comportamentul interfeței în versiunea instalată.

## Depanează spațiul de lucru

Folosiți mediul virtual selectat în extensia Python. Creați o configurație locală
de depanare care lansează `server.py` sau depanează limita pură a depozitului
prin pytest. Un depanator care lansează `server.py` fără o gazdă MCP
poate pur și simplu să aștepte pe stdin; asta nu dovedește existența unei defecțiuni de protocol.

Verificați rezultatul serverului pentru o setare lipsă, un rol al bazei de date refuzat sau
o defecțiune a furnizorului. Inspectați mesajele de descoperire/apelare a instrumentului fără a copia tokenuri bearer
tokenuri, parole, rânduri ale clienților sau șiruri private de conexiune într-un tichet.

Inspector 2.18.0 este o gazdă opțională pentru depanare, nu un substitut pentru
testele negative sau pentru o reușită presupusă. Folosiți o versiune de încredere, fixată, și o
interfață de utilizare disponibilă doar pe loopback, consultați instrucțiunile de autentificare și nu expuneți
public portul proxy-ului.

## Configurați în mod deliberat mai multe servere

Dați fiecărui server un nume distinct, un mediu virtual, o acreditare și un magazin cu
o listă de autorizare. Nu partajați un „magazin curent” modificabil între configurații.
Păstrați gazdele de dezvoltare și de producție vizibil separate. Verificați instrumentele duplicate
în ceea ce privește numele și selecția de instrumente a gazdei înainte de a trimite o solicitare.

O extensie personalizată pentru VS Code nu este necesară pentru această aplicație. Dacă creați una ca un
exercițiu avansat, folosiți API-urile actuale pentru extensii ale VS Code și testați-o pe
mediul gazdă instalat efectiv, în loc să copiați un cadru ipotetic pentru extensii.

## Exercițiu

Înregistrați versiunea gazdei, o descoperire reușită, un raport și un apel către magazin respins
și comportamentul MRTR de acceptare/anulare. Comparați rezultatul gazdei cu clientul oficial
Dacă gazda nu este actualizată, folosiți clientul SDK în loc să retrogradați
lecția.

Verificați dacă ați înțeles: o configurație exclusiv pentru Seattle trebuie să respingă Redmond,
chiar și atunci când utilizatorul solicită acest lucru. Dacă gazda nu poate utiliza protocolul țintă,
clientul SDK oferă o modalitate separată de a verifica aplicația.

## Ce ai învățat

Configurația gazdei lansează un proces; argumentele instrumentului și autorizarea de pe server
guvernează în continuare fiecare operațiune.
[Anterior: testare](../08-Testing/README.md) |
[Următorul: implementare](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->