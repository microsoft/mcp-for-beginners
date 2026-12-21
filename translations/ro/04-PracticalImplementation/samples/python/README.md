# Server practic Python și client

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosește CPython `3.13.17`, oficialul `mcp` SDK `2.3.0`, și pytest `9.2.0`.
Aceasta este o opțiune pentru [lecția practică de implementare](../../README.md):
rezervă 60–120 de minute pentru lecție, fără a include configurarea și descărcările. Ar trebui
să te descurci să rulezi Python și să înțelegi instrumentele și resursele.
Vei rula clientul, vei urmări un apel de instrument și vei deosebi un prompt de un
răspuns al modelului.
Un SDK este o bibliotecă pentru crearea unei aplicații MCP. Un șablon de resursă
descrie o familie de adrese de resurse, precum `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) expune aceste funcționalități:

| Tip | Nume sau URI | Scop |
| --- | --- | --- |
| Instrument | `completion` | Returnează un răspuns simulat de la `demo-model` |
| Instrument | `add` | Adună două numere întregi |
| Resursă | `models://` | Descrie modelul demonstrativ local |
| Șablon de resursă | `greeting://{name}` | Returnează un salut personalizat |
| Prompt | `review_code` | Construiește un prompt pentru revizuirea codului |

Nu se contactează niciun furnizor de modele. Parametrii temperature și token sunt
valori de intrare ilustrative, nu dovezi ale generării sau utilizării efective a modelului.
Tokenurile sunt fragmente de text utilizate de un model; în mod normal, temperatura influențează
cât de variate sunt răspunsurile unui model. Niciuna dintre setări nu modifică această simulare.

## Instalare și rulare

Din acest director, folosind interpretorul Python vizat:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) lansează și închide propriul proces secundar al serverului, folosind
același interpretor Python. Nu porni alt server într-un terminal separat.
Afișează JSON care conține versiunea descoperită, numele instrumentelor, suma, `12`,
completarea simulată, descrierea modelului, salutul și promptul de revizuire.
De exemplu, găsește `"sum": "12"` și `"greeting": "Hello, MCP Explorer!"`.

Dacă activarea este blocată, rulează
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
apoi `.\.venv\Scripts\python.exe client.py` fără activare. Folosește același
interpretor pentru testele de mai jos. Dacă importul eșuează, verifică dacă instalarea
a reușit pentru interpretorul care rulează clientul.

**Limitare în Windows:** Descoperirea a expirat în timpul testării cu Python
`3.13.14` și `mcp` `2.3.0`. Setarea de mai sus dezactivează bufferul clientului, însă
SDK-ul nu transmite `PYTHONUNBUFFERED` către procesul secundar al serverului. Pentru a dezactiva bufferul
acelui proces, configurează explicit `env={"PYTHONUNBUFFERED": "1"}` în
`StdioServerParameters` sau adaugă `-u` înaintea scriptului serverului, în
argumentele Python. Niciuna dintre modificări nu este o soluție verificată pentru expirările de timp la paginare.

Pentru a permite unui alt client stdio să lanseze serverul, configurează `python server.py`.
Pornirea directă a acelei comenzi așteaptă mesaje MCP prin intrarea standard
de intrare/de ieșire (stdio). Jurnalele serverului ajung la ieșirea standard de eroare (stderr), niciodată la
ieșirea standard (stdout), care transportă mesajele protocolului. În acest exemplu nu există niciun
serviciu de ascultare la distanță sau OAuth. OAuth este un cadru pentru acordarea accesului la
servicii.

## Înțelegerea descoperirii în protocolul actual

Descoperirea permite unui client să afle ce acceptă serverul. Clientul selectează
`mode="2026-07-28"` astfel încât să nu poată folosi pe ascuns o versiune mai veche
În SDK `2.3.0`, selectarea unei versiuni precompletează și un rezultat local de descoperire
Doar apelul `session.discover()` poate returna acel rezultat salvat
fără a interoga serverul. Pentru a verifica serverul real, clientul trimite
`session.send_discover`, validează răspunsul, verifică versiunea oferită,
apoi folosește acel răspuns.

Cererile ulterioare includ versiunea protocolului și metadatele clientului,
informații care identifică clientul. În acest flux modern nu există un schimb de `initialize` /
`notifications/initialized` handshake.

## Rularea testelor

```powershell
python -m pytest -q tests
```

Cele cinci verificări lansează servere SDK reale, testează fiecare funcționalitate, resping
modelele nesuportate și argumentele malformate, execută ambii clienți documentați
și verifică metadatele rezultatului stdio brut și erorile pentru versiunile nesuportate.
Suita acoperă și
[serverul și clientul de paginare](../../pagination/README.md), inclusiv toate
paginile, cursorii expirați și nevalizi, precum și resursele lipsă.

## Inspectarea serverului

Urmează [configurarea CLI-ului Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Păstrează activ mediul virtual, astfel încât Inspector să lanseze același interpretor
și SDK-ul instalat.

## Verificare și continuare

Găsește `add` în [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) și apelul său din [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
De ce nu este `review_code` în sine o revizuire de cod? Returnează un prompt; nu
apelează un model.

Clientul descoperă serverul și folosește instrumentele, resursele și promptul acestuia.
Răspunsul de completare este simulat, nu generat de un model. Revino la
exercițiul [lecției](../../README.md#exercise) sau încearcă
[paginarea](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->