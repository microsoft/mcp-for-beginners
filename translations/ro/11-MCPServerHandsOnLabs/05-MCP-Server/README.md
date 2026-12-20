# Implementarea unui server MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
SDK-ul [codul sursă partajat](../../../../11-MCPServerHandsOnLabs/solution/server.py) utilizează clasa de nivel înalt a SDK-ului oficial
de nivel înalt `MCPServer` .
Alocați 45–90 de minute, fără a include configurarea. Parcurgeți [laboratorul 04](../04-Database/README.md)
și configurați autentificarea restricționată la baza de date pentru a rula clientul real. Pentru
testele de protocol offline este suficientă doar [configurarea locală](../solution/README.md#run-without-external-services).

## Obiective de învățare

- Construiți un server MCP organizat cu SDK-ul oficial actual.
- Integrați gruparea conexiunilor și tratarea explicită a erorilor.
- Creați instrumente pentru introspecția schemei și executarea interogărilor.
- Limitați contextul RLS la o singură operație.
- Adăugați verificări de stare și observabilitate.
- Testați local și conectați o gazdă VS Code compatibilă.

## Analizați rădăcinile compoziției

Fabrica de server [fabrica de server](../../../../11-MCPServerHandsOnLabs/solution/server.py) acceptă un `Repository`, un
`Embedder`și un parametru de încredere `Principal`. Înregistrează cinci instrumente într-o ordine stabilă.
Codul de producție `main` construiește aceste dependențe în cadrul ciclului de viață al SDK-ului;
testele injectează limite externe, dar folosesc în continuare routerul real al SDK-ului.

Cele două importuri-cheie, copiate din sursa testată, sunt:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` are domeniul de aplicare limitat la cererea curentă. Oferă metadatele actuale ale protocolului și MRTR
răspunsuri de intrare. Nu este un loc în care să păstrați selecția unui utilizator/de magazin pentru
apelurile viitoare, iar funcțiile sale auxiliare de notificare a jurnalelor de protocol sunt depreciate în
în 2026-07-28; înregistrați mesajele prin modulul `logging` al Python, în stderr.

`dependencies` în [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) deschide și închide grupul asyncpg
, acreditarea Entra și clientul HTTP. La pornire, aplicația respinge rolurile de superutilizator și
`BYPASSRLS` de execuție. Urmați instrucțiunile din [laboratorul 04](../04-Database/README.md) pentru a vă asigura că
rolul nu este nici proprietar și are doar privilegiile prevăzute.

## Descoperiți înainte de a apela instrumentele

Rulați [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), nu o secvență de inițializare învechită.
Acesta utilizează `Client(..., mode="2026-07-28")` și trimite în mod explicit
`client.session.send_discover("2026-07-28")` înainte de `client.call_tool`.
Validează răspunsul cu `types.DiscoverResult.model_validate`, adoptă
rezultatul și verifică dacă `client.session.protocol_version` este `2026-07-28`.
În SDK-ul 2.3.0, modul fix preîncarcă date de descoperire sintetice: apelarea
`client.session.discover()` de una singură poate returna acea memorie cache fără să contacteze
serverul. Trimiterea explicită a cererii confirmă suportul real al serverului.

SDK-ul creează metadate rezervate pentru fiecare cerere și serializează câmpurile Python
snake_case în nume de protocol. Răspunsurile de succes transmise pe fir conțin
`resultType: "complete"`; răspunsurile MRTR conțin `resultType: "input_required"`.
Versiunile nesuportate eșuează cu `-32022`, după cum arată testul de protocol.

Nu adăugați opțiuni de inițializare a conexiunii/sesiunii. Argumentele pentru magazin și dată
aparțin fiecărei cereri. Aplicația folosește intenționat stdio pentru un exercițiu local;
pentru Streamable HTTP la distanță este necesară o limită separată de
[autorizare](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Rulați aplicația

Parcurgeți [configurarea](../solution/README.md) și configurați mai întâi o bază de date.
Din `solution`, furnizând valori de mediu de încredere:

```powershell
.\.venv\Scripts\python.exe client.py
```

Aceasta pornește serverul ca proces copil, îl supune descoperirii și solicită raportul pentru Seattle din
pentru `[2026-01-01, 2027-01-01)`. Cu datele sintetice de inițializare,
raportul conține Rain jacket, două unități, venituri de `"160.00"`. Erorile determină
eșuarea clientului, în loc să afișeze un rezultat gol „cu succes”.

Pentru a permite unei alte gazde să pornească procesul, configurați-o să execute `server.py`
folosind același mediu virtual. Nu afișați manual bannere sau date de diagnosticare
la ieșirea standard; transportul stdio gestionează ieșirea standard. Jurnalizarea folosește stderr.

## Inspectați starea și erorile

`health(store_id)` autorizează magazinul și verifică baza de date folosind aceeași cale cu domeniul de aplicare al tranzacției ca instrumentele pentru date. Nu este un punct public de administrare fără autentificare.
Nu este un punct public de administrare fără autentificare
punct de administrare. `schema(store_id)` returnează metadatele tabelului/coloanelor
vizibile pentru rolul restricționat, nu conținutul înregistrărilor clienților.

Rulați testele de protocol offline înainte de a conecta servicii externe:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testele execută fiecare instrument prin rutarea oficială a SDK-ului și verifică separat protocolul stdio brut.
Ele nu certifică disponibilitatea bazei de date active.

## Exersați

Urmăriți `sales_summary` decoratorul, schema, validarea argumentelor, verificarea principalului, apelul depozitului de date și rezultatul serializat. Din
rulați testul existent pentru cererile nevalide: `solution`rulați testul
existent pentru cererile nevalide:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Examinați cazul intervalului de date și confirmați că testul verifică absența apelurilor către dependențe.
Comparați o eroare de instrument cu o eroare de protocol pentru o revizie nesuportată.

Verificați ce ați înțeles: un interval de date nevalid este o eroare de instrument; o versiune de protocol nesuportată
este respinsă la limita protocolului cu `-32022`.

## Ce ați învățat

SDK-ul furnizează mecanismele protocolului; codul aplicației furnizează operațiuni bine delimitate
și autorizare. [Anterior: proiectarea bazei de date](../04-Database/README.md) |
[Următorul: dezvoltarea instrumentelor](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->