# Implementarea serverului MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Codul sursă [partajat](../../../../11-MCPServerHandsOnLabs/solution/server.py) utilizează
de nivel înalt `MCPServer` clasa.
Alocați 45–90 de minute, fără a include configurarea. Parcurgeți [laboratorul 04](../04-Database/README.md)
și configurați autentificarea restricționată la baza de date pentru a rula clientul real. Testele de protocol
offline necesită doar configurarea [locală](../solution/README.md#run-without-external-services).

## Obiective de învățare

- Construiți un server MCP organizat, folosind SDK-ul oficial actual.
- Integrați gruparea conexiunilor și tratarea explicită a erorilor.
- Creați instrumente pentru introspecția schemei și executarea interogărilor.
- Limitați contextul RLS la o singură operațiune.
- Adăugați verificări de sănătate și observabilitate.
- Testați local și conectați-vă la o gazdă VS Code compatibilă.

## Examinați punctele de compunere

Fabrica [serverului](../../../../11-MCPServerHandsOnLabs/solution/server.py) acceptă `Repository`, un
`Embedder`, și un `Principal`. Înregistrează cinci instrumente într-o ordine stabilă.
Codul de producție `main` construiește aceste dependențe în cadrul ciclului de viață al SDK-ului;
testele injectează limitele externe, dar folosesc în continuare routerul real al SDK-ului.

Cele două importuri esențiale, copiate din sursa testată, sunt:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` este limitat la o singură solicitare. Oferă metadatele curente ale protocolului și MRTR
pentru răspunsurile de intrare. Nu este un loc în care să păstrați o selecție de/stocare a utilizatorului pentru
apeluri viitoare, iar funcțiile sale ajutătoare pentru notificările de jurnal ale protocolului sunt depreciate începând cu
2026-07-28; înregistrați jurnalele prin modulul Python `logging` la stderr.

`dependencies` din [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) deschide și închide pool-ul asyncpg, acreditarea Entra și clientul HTTP.
La pornire, respinge rolurile de superutilizator și cele de execuție. Urmați
`BYPASSRLS` instrucțiunile din [laboratorul 04](../04-Database/README.md) pentru a vă asigura
că rolul nu este nici proprietar și are numai privilegiile acordate în mod intenționat.

## Descoperiți înainte de a apela instrumentele

Rulați [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), nu o secvență de inițializare învechită.
Acesta utilizează `Client(..., mode="2026-07-28")` și trimite explicit
`client.session.send_discover("2026-07-28")` înainte de `client.call_tool`.
Validează răspunsul folosind `types.DiscoverResult.model_validate`, adoptă
acel rezultat și verifică dacă `client.session.protocol_version` este `2026-07-28`.
În SDK 2.3.0, modul fix preîncarcă date sintetice pentru descoperire: apelarea doar a
`client.session.discover()` acestuia poate returna acea memorie cache fără a contacta
serverul. Trimiterea explicită a solicitării confirmă suportul real al serverului.

SDK-ul construiește metadatele rezervate pentru fiecare solicitare și serializează câmpurile Python
snake_case în numele protocolului. Răspunsurile reușite de pe fir conțin
`resultType: "complete"`; răspunsurile MRTR conțin `resultType: "input_required"`.
Versiunile nesuportate eșuează cu `-32022`, după cum a constatat testul de pe fir.

Nu adăugați opțiuni de inițializare a sesiunii/conexiunii. Argumentele pentru magazin și dată
aparțin fiecărei solicitări. Aplicația folosește intenționat stdio pentru un exercițiu local;
pentru Streamable HTTP la distanță este necesară o limită separată de
[autorizare](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Rulați aplicația

Finalizați [configurarea](../solution/README.md) și asigurați mai întâi o bază de date.
Din `solution`, cu valorile de încredere furnizate prin mediu:

```powershell
.\.venv\Scripts\python.exe client.py
```

Aceasta lansează serverul ca proces copil, îl descoperă și solicită raportul pentru
Seattle pentru `[2026-01-01, 2027-01-01)`. Cu datele sintetice de inițializare,
raportul conține o geacă de ploaie, două unități și venituri de `"160.00"`. Erorile determină
eșecul clientului, în loc să afișeze un rezultat „reușit” gol.

Pentru a permite unei alte gazde să lanseze procesul, configurați-o să execute `server.py`
folosind același mediu virtual. Nu afișați manual bannere sau date de diagnosticare
la stdout; transportul stdio gestionează stdout. Jurnalele folosesc stderr.

## Inspectați starea de sănătate și erorile

`health(store_id)` autorizează magazinul și verifică baza de date folosind aceeași cale cu domeniul de aplicare al tranzacției
ca instrumentele de date. Nu este un punct final de administrare public, neautentificat
. `schema(store_id)` returnează metadatele tabelelor/și ale coloanelor
vizibile pentru rolul cu acces restricționat, nu conținutul înregistrărilor clienților.

Rulați testele de protocol offline înainte de a conecta servicii externe:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testele execută fiecare instrument prin rutarea oficială a SDK-ului și verifică independent protocolul stdio
brut. Ele nu certifică disponibilitatea unei baze de date active.

## Exersați

Urmăriți `sales_summary` decoratorul, schema, validarea argumentelor, verificarea
principalului, apelul depozitului și rezultatul serializat. Din `solution`, rulați testul
existent pentru solicitări nevalide:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Examinați cazul intervalului de date și confirmați că testul verifică faptul că nu se apelează nicio dependență.
Comparați o eroare a instrumentului cu o eroare de protocol pentru o revizie nesuportată.

Verificați-vă înțelegerea: un interval de date nevalid este o eroare a instrumentului; o versiune de protocol nesuportată
este respinsă la limita protocolului cu `-32022`.

## Ce ați învățat

SDK-ul furnizează mecanismele protocolului; codul aplicației furnizează operațiuni delimitate
și autorizarea. [Anterior: proiectarea bazei de date](../04-Database/README.md) |
[Următorul: dezvoltarea instrumentelor](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->