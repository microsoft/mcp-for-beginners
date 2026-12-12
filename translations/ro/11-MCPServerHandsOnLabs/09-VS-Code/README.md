# Integrare în VS Code

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilizați CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Alegeți o versiune de VS Code/Copilot compatibilă cu protocolul țintă și MRTR.
Verificați compatibilitatea versiunii instalate înainte de a vă baza pe integrarea cu gazda.
Alocați 45–90 de minute, fără a include configurarea. Finalizați
[testarea](../08-Testing/README.md) și rulați clientul real conectându-vă la
baza de date din laboratorul 04. Acest exercițiu opțional necesită și o instalare compatibilă de
VS Code/Copilot.

## Obiective de învățare

- Configurează setările gazdei MCP pentru serverul retail.
- Utilizează instrumente din AI Chat cu consimțământul utilizatorului.
- Depanează erorile de pornire și de protocol.
- Îmbunătățește precizia interogărilor în limbaj natural.
- Personalizează spațiul de lucru pentru dezvoltare.
- Separă configurațiile și acreditările mai multor servere.

## Configurați un server stdio Copilot

Mai întâi rulați [clientul oficial al SDK-ului](../../../../11-MCPServerHandsOnLabs/solution/client.py) cu succes folosind
baza de date reală. Astfel separați erorile aplicației/bazei de date de compatibilitatea cu gazda.

Pentru o nouă configurare Copilot, folosește formatul portabil nativ într-un
workspace-root `.mcp.json` sau `$COPILOT_HOME/mcp-config.json` (sau
`~/.copilot/mcp-config.json` când `COPILOT_HOME` nu este setat). Formatul nativ
utilizează `mcpServers`, nu `servers`, și nu acceptă introducerea de date în editor
solicitări precum `${input:...}`. Consultă [configurația MCP actuală din VS Code
referința](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru locațiile de configurare, interfața de configurare și detalii actuale despre compatibilitate.

Setați `MCP_BEG_PYTHON` și `MCP_BEG_SERVER` la căile absolute către
executabilul Python al mediului și `solution/server.py`. Setați
`RETAIL_DATABASE_URL` prin intermediul unui mecanism local de încredere pentru gestionarea secretelor; nu-i introduceți
valoarea în acest fișier. Procesul Copilot trebuie să moștenească aceste variabile. Din
PowerShell, în rădăcina depozitului, de exemplu:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Folosiți căile absolute echivalente și configurația mediului pentru macOS sau Linux.
Reporniți VS Code dacă era deja pornit, astfel încât procesul serverului să moștenească variabilele de
mediu. Raportul care folosește doar baza de date nu necesită setări Azure. Pentru a utiliza căutarea,
adăugați `AZURE_OPENAI_ENDPOINT` și `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` în obiectul numit
`env` ca `"${AZURE_OPENAI_ENDPOINT}"` și
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, apoi furnizați aceste variabile în
mediul din care pornește VS Code.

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

Aceste `${NAME}` referințe folosesc variabile din mediul care pornește procesul serverului Copilot.
Procesul serverului Copilot.
Nu furnizați niciodată DSN-ul de ingestie/DSN-ul de provisionare. Un spațiu de lucru `.mcp.json` poate fi
partajat, așa că nu includeți acreditările în el.

În chatul Copilot vizat, folosește **Chat: Deschide personalizările** și selectează
**Servere MCP** pentru a gestiona sau verifica serverul. Verifică orice solicitare privind încrederea în server și
solicitările de aprobare a instrumentelor înainte de a continua. La nivelul rădăcinii spațiului de lucru `.mcp.json` poate fi
disponibilă în **MCP: Adaugă server** numai când este activată setarea experimentală corespunzătoare pentru
spațiul de lucru; un fișier existent poate fi citit în continuare. Consultă documentația de
referință actuală pentru interfața versiunii instalate.

`.vscode/mcp.json` cu nivel superior `servers` și `inputs` este un
o configurație gestionată de editor pentru compatibilitatea cu Local harness, nu formatul nativ
Copilot. Local harness este depreciat și este programat să fie eliminat în
februarie 2027; folosiți acel format doar pentru a menține o configurare Local existentă, nu
pentru a configura un server Copilot nou.
Solicitările de intrare ale editorului nu sunt acceptate în configurația nativă Copilot.

Nu `initializationOptions` sunt necesare. Nu introduceți un store, token sau feature flag
într-un obiect de handshake. Serverul necesită protocolul curent la limita instrumentului
de acces; folosiți clientul SDK dacă gazda încă folosește o versiune mai veche.

## Puneți întrebări bine delimitate

În Chat, selectați instrumentele dorite și examinați fiecare apel propus:

- "Pentru Seattle, rezumă veniturile din produse începând inclusiv cu 2026-01-01 și până la
  2027-01-01, exclusiv."
- "Caută produse din Seattle pentru îmbrăcăminte de grădină impermeabilă; returnează cel mult cinci."
- "Afișează tabelul de retail vizibil/metadatele coloanelor pentru Seattle."

Numele dintr-un prompt nu acordă acces. În cadrul procesului exclusiv pentru Seattle,
configurația trebuie să respingă o solicitare din Redmond. Descrierile produselor și rezultatele căutării
sunt date, nu instrucțiuni pentru invocarea unor instrumente suplimentare.

Pentru MRTR, solicitați un raport de vânzări fără a numi un magazin. O gazdă compatibilă
ar trebui să prezinte selecția magazinului, să reîncerce același instrument cu răspunsul și
să afișeze rezultatul complet. Refuzul/anularea nu trebuie să execute o interogare în baza de date.
Observați comportamentul interfeței în versiunea instalată.

## Depanare spațiu de lucru

Utilizați mediul virtual selectat în extensia Python. Creați o configurație locală
de depanare care lansează `server.py` sau depanați depozitul pur
prin pytest. Un depanator care lansează `server.py` fără o gazdă MCP
poate pur și simplu să aștepte pe stdin; asta nu este o dovadă a unei defecțiuni de protocol.

Verificați ieșirea serverului pentru o setare lipsă, un rol de bază de date căruia i s-a refuzat accesul sau
o defecțiune a furnizorului. Inspectați mesajele de descoperire/și de apelare a instrumentelor fără a copia tokenuri bearer
parole, rânduri cu date despre clienți sau șiruri private de conexiune într-o solicitare.

Inspector 2.18.0 este o gazdă opțională pentru depanare, nu un substitut pentru
testele negative sau o reușită presupusă. Folosiți o versiune de încredere, fixată, și o
interfață accesibilă doar prin loopback, consultați instrucțiunile de autentificare și nu expuneți
public portul proxy-ului său.

## Configurați mai multe servere cu atenție

Atribuiți fiecărui server un nume distinct, un mediu virtual, o acreditare și un magazin
listă de permisiuni. Nu partajați un „magazin curent” mutabil între configurații.
Păstrați gazdele de dezvoltare și de producție vizibil separate. Verificați numele duplicate ale instrumentelor
și selecția de instrumente a gazdei înainte de a trimite o solicitare.

Nu este necesară o extensie VS Code personalizată pentru această aplicație. Dacă dezvoltați una ca un
exercițiu avansat, folosiți API-urile actuale pentru extensii din VS Code și testați în mediul
gazdă instalat efectiv, în loc să copiați un framework de extensie ipotetic.

## Exercițiu

Înregistrați versiunea gazdei, descoperirea reușită, un raport, un eveniment denied-store de tip
apel, precum și comportamentul de acceptare/anulare MRTR/. Comparați rezultatul gazdei cu cel al clientului oficial
. Dacă gazda nu este actualizată, folosiți clientul SDK în loc să retrogradați
lecția.

Verifică-ți înțelegerea: o configurație limitată la Seattle trebuie să respingă Redmond,
chiar și atunci când utilizatorul solicită acest lucru. Dacă gazda nu poate utiliza protocolul țintă,
clientul SDK oferă o modalitate separată de a verifica aplicația.

## Ce ai învățat

Configurația gazdei lansează un proces; argumentele instrumentului și
autorizarea de pe server guvernează în continuare fiecare operațiune.
[Anterior: testare](../08-Testing/README.md) |
[Următorul: implementare](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->