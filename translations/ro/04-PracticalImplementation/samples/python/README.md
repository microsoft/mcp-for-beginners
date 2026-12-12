# Server și client practic în Python

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilizați CPython `3.13.17`, oficialul `mcp` SDK `2.3.0`, și pytest `9.2.0`.
Aceasta este o opțiune în cadrul [lecției practice de implementare](../../README.md):
alocați 60–120 de minute lecției, fără a include configurarea și descărcările. Ar trebui
să vă simțiți confortabil rulând Python și să înțelegeți instrumentele și resursele.
Veți rula clientul, urmări un apel de instrument și deosebi un prompt de un
răspuns al modelului.
Un SDK este o bibliotecă pentru construirea unei aplicații MCP. Un șablon de resursă
descrie o familie de adrese de resurse, precum `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) expune aceste funcționalități:

| Tip | Nume sau URI | Scop |
| --- | --- | --- |
| Instrument | `completion` | Returnează un răspuns simulat de la `demo-model` |
| Instrument | `add` | Adună două numere întregi |
| Resursă | `models://` | Descrie modelul demonstrativ local |
| Șablon de resursă | `greeting://{name}` | Returnează un salut personalizat |
| Prompt | `review_code` | Creează un prompt pentru revizuirea codului |

Nu se contactează niciun furnizor de modele. Parametrii de temperatură și tokeni sunt
valori ilustrative de intrare, nu dovezi ale unei generări sau utilizări reale de către model.
Tokenii sunt fragmente de text utilizate de un model; temperatura influențează de obicei
cât de variate sunt răspunsurile unui model. Niciuna dintre setări nu modifică această simulare.

## Instalare și rulare

Din acest director, folosind interpretorul Python țintă:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) pornește și închide propriul subprocess de server folosind
același interpretor Python. Nu porniți un alt server într-un terminal separat.
Afișează JSON care conține versiunea descoperită, numele instrumentelor, suma `12`,
completarea simulată, descrierea modelului, salutul și promptul de revizuire.
De exemplu, găsiți `"sum": "12"` și `"greeting": "Hello, MCP Explorer!"`.

Dacă activarea este blocată, rulați
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
apoi `.\.venv\Scripts\python.exe client.py` fără activare. Folosiți acel
același interpretor pentru testele de mai jos. Dacă importul eșuează, verificați dacă
instalarea a reușit pentru interpretorul care rulează clientul.

**Limitare Windows:** Detectarea a expirat în timpul testării cu Python
`3.13.14` și `mcp` `2.3.0`. Setarea de mai sus dezbufferizează clientul, dar SDK-ul
nu transmite `PYTHONUNBUFFERED` către subprocessul serverului. Pentru a dezbufferiza
acel proces, configurați explicit `env={"PYTHONUNBUFFERED": "1"}` în
`StdioServerParameters` sau adăugați `-u` înaintea scriptului serverului în argumentele sale Python
argumente. Niciuna dintre aceste modificări nu reprezintă o soluție verificată pentru expirările de timp la paginare.

Pentru a permite unui alt client stdio să lanseze serverul, configurați `python server.py`.
Pornirea directă a acelei comenzi așteaptă mesaje MCP prin intrarea standard
intrare/ieșire (stdio). Jurnalele serverului sunt trimise la ieșirea de eroare standard (stderr), niciodată la
ieșirea standard (stdout), care transportă mesajele protocolului. Nu există un
ascultător la distanță sau OAuth în acest exemplu. OAuth este un cadru pentru acordarea accesului la
servicii.

## Înțelegerea descoperirii protocolului actual

Descoperirea permite unui client să afle ce acceptă serverul. Clientul selectează
`mode="2026-07-28"` astfel încât să nu poată utiliza în mod tacit o versiune mai veche
de protocol. În SDK `2.3.0`, selectarea unei versiuni completează în prealabil un rezultat local de descoperire
Apelarea `session.discover()` singură poate returna acel rezultat salvat
fără a interoga serverul. Pentru a verifica serverul real, clientul trimite
`session.send_discover`, validează răspunsul, verifică versiunea oferită,
apoi utilizează acel răspuns.

Cererile ulterioare includ versiunea protocolului și metadatele clientului,
informații care identifică clientul. Nu există un `initialize` /
`notifications/initialized` schimb în acest flux modern.

## Rulați testele

```powershell
python -m pytest -q tests
```

Cele cinci verificări lansează servere SDK reale, testează fiecare funcționalitate, resping modelele neacceptate și argumentele malformate, execută ambii clienți documentați,
și verifică metadatele brute ale rezultatelor stdio și erorile pentru versiunile neacceptate.
Suita acoperă și
serverul și clientul de paginare
[serverul și clientul de paginare](../../pagination/README.md), inclusiv toate
paginile, cursorii învechiți și nevalizi și resursele lipsă.

## Inspectați serverul

Urmați [instrucțiunile de configurare Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Păstrați activ mediul virtual, astfel încât Inspector să lanseze același interpretor
și SDK-ul instalat.

## Verificați și continuați

Găsiți `add` în [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) și apelul acestuia în [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
De ce nu este `review_code` în sine o revizuire a codului? Returnează un prompt; nu
apelează un model.

Clientul descoperă serverul și utilizează instrumentele, resursele și promptul acestuia.
Răspunsul de completare este simulat, nu generat de un model. Reveniți la
acel [exercițiu al lecției](../../README.md#exercise) sau încercați
[paginarea](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->