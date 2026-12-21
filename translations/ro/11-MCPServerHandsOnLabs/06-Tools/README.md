# Dezvoltarea instrumentelor

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Toate instrumentele se află în [serverul canonic](../../../../11-MCPServerHandsOnLabs/solution/server.py); nu asamblați
o a doua aplicație din fragmente parțiale.
Alocați 45–90 de minute, fără a include configurarea. Parcurgeți
[implementarea serverului](../05-MCP-Server/README.md) și instalați
[cerințele de testare](../solution/README.md#run-without-external-services).

## Obiective de învățare

- Proiectați instrumente cu parametri validați.
- Implementați acces la baza de date rezistent la injecții SQL.
- Expuneți introspecția utilă a schemei.
- Construiți analize personalizate ale vânzărilor.
- Semnalați explicit erorile și limitați funcționalitatea fără a inventa date.
- Limitați volumul de lucru al instrumentelor și măsurați performanța.

## Alegeți un contract restrâns

| Instrument | Argumente de afaceri obligatorii | Rezultat |
| --- | --- | --- |
| `health` | `store_id` | Starea de pregătire a bazei de date |
| `schema` | `store_id` | Tabelul vizibil de retail/metadatele coloanelor |
| `sales_summary` | `start`, `end`; `store_id` furnizate sau selectate prin MRTR | Agregări ale veniturilor pentru primele 50 de produse |
| `search_products` | `store_id`, `query`; opțional, cu limită `limit`, `mode` | Potriviri semantice sau hibride ale produselor |
| `recommend_products` | `store_id`, pozitive `product_id`; opțional, cu limită `limit` | Produse similare autorizate, cu excluderea produsului de referință |

Datele descriu un interval semi-deschis `[start, end)` de cel mult 366 de zile. Căutarea
textuală are 1–1000 de caractere; limitele rezultatelor sunt 1–50. Identificatorii magazinelor au o
formă limitată, dar **lista de autorizare a principalului**, și nu forma respectivă acordă acces.

Adnotările instrumentelor cu acces doar pentru citire ajută gazdele să ia decizii. Ele nu impun
permisiuni. Autorizația, tranzacțiile doar pentru citire, drepturile SELECT, RLS
și parametrizarea sunt cele care le impun.

## Înlocuiți SQL-ul arbitrar cu interogări denumite

Aplicația acceptă descoperirea schemei și analiza veniturilor prin operațiuni
explicite. Modelul nu poate trimite SQL, alege un rol de
conexiune, seta direct contextul RLS sau furniza identificatori arbitrari.

Consultați `SALES_SQL` și `SEARCH_SQL` din [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID-urile magazinelor, datele, vectorii, textul și limitele sunt valori parametrizate. O listă de blocare a cuvintelor-cheie
sau o verificare textuală de tipul „doar SELECT” nu este un analizor SQL și nici o limită de securitate.

Pentru a adăuga un raport nou, specificați parametrii de afaceri, scrieți o interogare fixă,
limitați îmbinările la nivel de chiriaș și testați autorizarea și parametrizarea SQL înainte de a înregistra
instrumentul. Dacă identificatorii trebuie să varieze, mapați o enumerare explicită restrânsă la fragmente SQL fixe
; substituenții parametrizați acceptă valori, nu sintaxă SQL.

## Urmați fluxul MRTR

Apelați `sales_summary` cu datele, dar fără un magazin:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Acesta este un obiect de parametri pentru apelul instrumentului, nu un plic JSON-RPC brut complet.
SDK-ul adaugă metadatele curente ale solicitării.

Serverul returnează `input_required` cu o `inputRequests.store` intrare a cărei
metodă este `elicitation/create` și ai cărei `params.requestedSchema` parametri au o schemă de obiect
compatibilă. Un client compatibil solicită alegerea, apoi reîncearcă același instrument
și argumentele cu `inputResponses`. Redați valoarea opacă `requestState` neschimbată dacă
SDK-ul a returnat una.

Handlerul folosește `ctx.input_responses` și `types.ElicitResult` în Python,
acceptarea/refuzul/anularea,
validează valoarea selectată și reautorizează înainte de interogare. Nu se efectuează nicio operațiune asupra bazei de date
în timpul rundei de solicitare sau al anulării.

Fluxul actual nu are nevoie de un identificator de continuare la nivel de aplicație: datele rămân
explicite, iar răspunsul privind magazinul nu este o capabilitate. Nu considerați răspunsurile de intrare reluate sau
nesolicitate drept autorizare. Dacă un exercițiu ulterior adaugă operațiuni care necesită
aprobare, legați starea aprobării/de apelantul autentificat și de
acțiunea exactă; acest exemplu de selectare a magazinului nu reprezintă o aprobare pentru efecte secundare.

## Returnați fapte și mesaje de eroare utile

Raportul folosește un `CallToolResult` cu conținut lizibil pentru oameni și
`structured_content`. Celelalte instrumente returnează dicționare pe care SDK-ul le învelește în
rezultatele curente. Un magazin neautorizat, un interval nevalid, o încorporare lipsă sau o dependență
care nu funcționează generează o eroare, niciodată un rezultat gol prezentat ca succes.

Căutarea nu returnează în tăcere rezultate după cuvinte-cheie dacă serviciul de încorporare eșuează.
Faceți eșecul vizibil, astfel încât gazda să îl poată explica, să reîncerce conform unei politici explicite cu limite
sau să aleagă alt instrument. Nu dezvăluiți modelului răspunsurile furnizorului sau
detaliile conexiunii la baza de date.

## Exercițiu

Din `solution`, rulați testele MRTR și de validare:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Comparați apelurile cu magazin lipsă, magazin anulat și magazin neautorizat din
[codul sursă al testului](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Confirmați
că selectarea Redmond pentru un principal autorizat numai pentru Seattle nu accesează nici
depozitul de date, nici furnizorul.

Proiectați un raport de inventar cu limite, folosind coloana existentă pentru stocul produselor.
Precizați contractul de autorizare și de ieșire înainte de a-l adăuga. Măsurați
interogarea pe date reale, în loc să considerați timpii măsurați în teste offline restrânse drept rezultate ale unui
test de încărcare.

Verificați-vă înțelegerea: solicitarea unui magazin prin MRTR furnizează intrări,
nu permisiuni. Serverul trebuie să autorizeze magazinul selectat înainte de a accesa
depozitul de date sau furnizorul.

## Ce ați învățat

Instrumentele bune expun operațiuni de afaceri, nu autoritate brută.
[Anterior: implementarea serverului](../05-MCP-Server/README.md) |
[Următorul: căutare semantică](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->