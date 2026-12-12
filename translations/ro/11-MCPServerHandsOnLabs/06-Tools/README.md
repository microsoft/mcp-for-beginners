# Dezvoltarea instrumentelor

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspectorul opțional **2.18.0**.
Toate instrumentele se află în [serverul canonic](../../../../11-MCPServerHandsOnLabs/solution/server.py); nu asamblați
o a doua aplicație din fragmente incomplete.
Rezervați 45–90 de minute, fără a include configurarea. Finalizați
[implementarea serverului](../05-MCP-Server/README.md) și instalați
[dependențele pentru teste](../solution/README.md#run-without-external-services).

## Obiective de învățare

- Proiectați instrumente cu parametri validați.
- Implementați accesul la baza de date rezistent la injecții SQL.
- Expuneți introspecția utilă a schemei.
- Creați analize personalizate ale vânzărilor.
- Semnalați explicit erorile și degradați funcționalitatea fără a fabrica date.
- Limitați volumul de lucru al instrumentelor și măsurați performanța.

## Alegeți un contract restrâns

| Instrument | Argumente de business obligatorii | Rezultat |
| --- | --- | --- |
| `health` | `store_id` | Starea de disponibilitate a bazei de date |
| `schema` | `store_id` | Tabelul vizibil pentru comerțul cu amănuntul/metadatele coloanelor |
| `sales_summary` | `start`, `end`; `store_id` furnizate sau selectate prin MRTR | Agregate ale veniturilor celor mai bine vândute 50 de produse |
| `search_products` | `store_id`, `query`; limitate opțional `limit`, `mode` | Potriviri semantice sau hibride pentru produse |
| `recommend_products` | `store_id`, pozitive `product_id`; limitate opțional `limit` | Produse similare autorizate, cu excluderea celui de referință |

Datele definesc un interval semideschis `[start, end)` de cel mult 366 de zile. Textul de căutare
are între 1 și 1000 de caractere; limitele rezultatelor sunt între 1 și 50. Identificatorii magazinelor au o
formă limitată, dar **lista de permisiuni a principalului**, —nu forma respectivă—acordă acces.

Adnotările instrumentelor doar în citire ajută gazdele să ia decizii. Ele nu impun
permisiuni. Acest lucru este asigurat de autorizare, tranzacții doar în citire, drepturi SELECT-only, RLS
și parametrizare.

## Înlocuiți SQL arbitrar cu interogări denumite

Aplicația permite descoperirea schemei și analiza veniturilor prin operații
explicite. Modelul nu poate trimite SQL, alege un rol de conexiune
, seta direct contextul RLS sau furniza identificatori arbitrari.

Consultați `SALES_SQL` și `SEARCH_SQL` în [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID-urile magazinelor, datele, vectorii, textul și limitele sunt valori parametrizate. O listă de blocare a cuvintelor-cheie
sau o verificare a șirului „SELECT-only” nu reprezintă un analizor SQL și nici o limită de securitate.

Pentru a adăuga un raport nou, specificați parametrii săi de business, scrieți o interogare fixă,
limitați asocierile între entități la nivel de locatar și testați autorizarea și parametrizarea SQL înainte de a înregistra
instrumentul. Dacă identificatorii trebuie să varieze, asociați o enumerare explicită restrânsă cu fragmente SQL fixe
; substituenții parametrizați acceptă valori, nu sintaxă SQL.

## Urmați fluxul MRTR

Apelați `sales_summary` cu date, dar fără a specifica un magazin:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Acesta este un obiect cu parametrii apelului unui instrument, nu un plic JSON-RPC brut complet.
SDK-ul adaugă metadatele curente ale cererii.

Serverul returnează `input_required` cu o `inputRequests.store` intrare al cărei
metodă este `elicitation/create` și al cărei `params.requestedSchema` este o schemă de tip obiect
. Un client compatibil solicită alegerea, apoi reîncearcă apelul aceluiași instrument
și aceiași argumente, cu `inputResponses`. Redați valorile opace `requestState` neschimbate, dacă
SDK-ul a returnat una.

Handlerul folosește `ctx.input_responses` și `types.ElicitResult` în Python,
nu presupuneri despre atribute în camelCase, specifice formatului wire. Acesta verifică dacă utilizatorul acceptă/refuză/sau anulează,
validează valoarea selectată și reautorizează înainte de interogare. Nu se efectuează nicio operațiune asupra bazei de date
în timpul rundei de clarificare sau al anulării.

Fluxul actual nu necesită un identificator de continuare al aplicației: datele rămân
explicite, iar răspunsul privind magazinul nu este o capabilitate. Nu considerați răspunsurile reluate sau
nesolicitate drept autorizare. Dacă un exercițiu ulterior adaugă operațiuni care necesită
aprobare, asociați starea aprobării/cu apelantul autentificat și
acțiunea exactă; acest exemplu de selectare a magazinului nu reprezintă o aprobare pentru efecte secundare.

## Returnați informații concrete și erori utile

Raportul folosește un `CallToolResult` cu conținut ușor de înțeles și
`structured_content`. Celelalte instrumente returnează dicționare pe care SDK-ul le încadrează în
rezultatele curente. Un magazin refuzat, un interval nevalid, o încorporare lipsă sau o eroare a unei dependențe
reprezintă o eroare, niciodată un rezultat gol prezentat ca succes.

Căutarea nu returnează pe ascuns rezultate bazate pe cuvinte-cheie dacă serviciul de încorporare eșuează.
Faceți eroarea vizibilă, astfel încât gazda să o poată explica, să reîncerce conform unei politici explicite
cu limite sau să aleagă alt instrument. Nu divulgați modelului răspunsurile furnizorului sau
detaliile conexiunii la baza de date.

## Exersați

Din `solution`, rulați testele MRTR și de validare:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Comparați apelurile fără magazin, cu magazinul anulat și cu magazinul neautorizat din
[codul sursă al testelor](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Confirmați
că selectarea orașului Redmond de către un principal autorizat doar pentru Seattle nu accesează nici
depozitul de date, nici furnizorul.

Proiectați un raport de inventar cu limite, folosind coloana existentă pentru stocul produselor.
Stabiliți contractul de autorizare și de rezultat înainte de a-l adăuga. Măsurați
interogarea pe date reale, în loc să considerați timpii scurți din testele offline drept rezultate
ale testelor de încărcare.

Verificați-vă înțelegerea: solicitarea unui magazin prin MRTR furnizează date de intrare,
nu permisiune. Serverul trebuie să autorizeze magazinul selectat înainte de a accesa
depozitul de date sau furnizorul.

## Ce ați învățat

Instrumentele bune expun operațiuni de business, nu autoritate brută.
[Anterior: implementarea serverului](../05-MCP-Server/README.md) |
[Următorul: căutarea semantică](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->