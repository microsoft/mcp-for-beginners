# Paginare și seturi mari de rezultate

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată estimată:** 45–90 de minute, fără a include configurarea
și descărcările. Folosiți CPython `3.13.17` și SDK-ul oficial `mcp` SDK `2.3.0`.

Înainte de a începe, parcurgeți [implementarea practică](../README.md) sau familiarizați-vă cu
rularea unui client și a unui server Python prin intrarea standard/ieșirea standard
(`stdio`). Un cursor este un marcaj furnizat de server pentru pagina următoare; un
cursor opac este o valoare pe care clientul o tratează ca pe un șir neinterpretat.

Aflați cum să returnați pagini limitate, să transmiteți un cursor opac, să păstrați o ordine stabilă
și să respingeți cursorii invalizi. Exemplele executabile de
[server](../../../../04-PracticalImplementation/pagination/server.py) și [client](../../../../04-PracticalImplementation/pagination/client.py) folosesc SDK-ul oficial.

## De ce să folosiți paginarea?

Returnarea unei baze de date sau a unui director întreg poate epuiza memoria, poate întârzia primul
răspuns util și poate depăși limita de context sau bugetul de solicitări al clientului. Preluați și
procesați câte o pagină limitată.

MCP acceptă paginarea cu cursor pentru `tools/list`, `resources/list`,
`prompts/list`, și `resources/templates/list`. O pagină conține înregistrări și,
atunci când există o altă pagină, `nextCursor`. Clientul trimite acea valoare exactă ca
`cursor` în solicitarea următoare. Un cursor absent sau null `nextCursor` încheie parcurgerea.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Rulați exemplul complet

Din acest director, folosiți Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Clientul pornește propriul subproces și afișează numele tuturor celor douăsprezece elemente în JSON.
Suita de teste acoperă acest catalog, un dispozitiv de testare cu cursor gol, laboratorul de memorare în cache
și exemplul practic în Python.
Căutați `"items": ["Item 001", ... "Item 012"]` și
`"supported_versions"` care conțin `2026-07-28`. JSON-ul exact este afișat pe
o singură linie. Pentru a opri mai devreme, apăsați Ctrl+C.

Dacă PowerShell blochează activarea, folosiți direct interpretorul:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
apoi `.\.venv\Scripts\python.exe client.py` și
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` după
instalare. Dacă un import eșuează, verificați dacă instalarea s-a încheiat cu succes
în mediul activ.

**Depanarea problemelor în Windows:** Detectarea poate expira chiar și cu
`PYTHONUNBUFFERED=1`. Dacă clientul sau testele expiră în așteptarea
`server/discover`, verificați versiunile Python și `mcp` , înregistrați eroarea
și nu presupuneți că s-a parcurs catalogul.

Catalogul este public, imuabil și intenționat de mici dimensiuni: douăsprezece resurse
servite în pagini de câte patru. Nu demonstrează performanța unei baze de date sau
autorizarea. Ambele puncte finale sunt procese locale stdio, nu servicii la distanță.

## Înțelegeți implementarea

### Funcțiile de callback ale serverului

[server.py](../../../../04-PracticalImplementation/pagination/server.py) folosește `on_list_resources` funcția callback
de nivel inferior a SDK-ului, deoarece trebuie să controleze explicit paginarea. O funcție callback este o funcție pe care
SDK-ul o apelează la sosirea unei solicitări. Această funcție callback primește parametrii de paginare
și returnează un `ListResourcesResult`. SDK-ul adaugă detaliile
serverului și sugestiile de memorare în cache: private înseamnă că rezultatul nu este destinat unei memorii cache partajate,
iar durata zero înseamnă că nu trebuie reutilizat ca rezultat nou.

Serverul recunoaște doar marcajele exacte pe care le poate emite pentru versiunea
catalogului `v1`. Nu transformă niciodată o intrare arbitrară într-un decalaj de listă neverificat.
Un cursor gol, malformat, în afara intervalului sau învechit returnează `-32602`
(`Invalid Params`), în loc să reia în tăcere prima pagină. Acest
server nu emite niciodată `""`, așadar aici un cursor gol este pur și simplu unul pe care nu l-a
emis. Un alt server poate emite `""` ca un cursor real; consultați
[Deosebiți un cursor gol de unul omis](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` rezolvă doar URI-urile prezente în același catalog; un element
necunoscut returnează, de asemenea, `-32602`.

Reprezentarea textuală a acestor marcaje nu este un API pentru clienți. Clienții
nu trebuie să le analizeze, să le incrementeze sau să-și creeze propriile marcaje.

### Parcurgerea de către client

[client.py](../../../../04-PracticalImplementation/pagination/client.py) selectează versiunea de protocol curentă și trimite
`server/discover` pentru a afla ce acceptă serverul. SDK-ul păstrează și un rezultat de detectare
precompletat atunci când este selectată o versiune. Numai acel rezultat local
nu dovedește că serverul a primit o solicitare, așa că clientul verifică și
folosește răspunsul efectiv.

Parcurgerea apoi:

1. Solicită prima pagină fără cursor.
2. Procesează înregistrările returnate și le citește resursele.
3. Transmite `next_cursor` neschimbat.
4. Se oprește doar când nu există niciun cursor următor. Verificarea este `cursor is None`, astfel încât
   un cursor sub formă de șir gol continuă parcurgerea.
5. Respinge un cursor repetat în loc să intre într-o buclă infinită.

Funcția de `iter_pages(client)` ajutor din [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementează pașii 1,
3, 4 și 5 și furnizează câte o pagină.

Această demonstrație minusculă acumulează numele a douăsprezece elemente, pentru o ieșire ușor de citit.
Pentru seturi mari de date, procesați sau furnizați fiecare pagină în interiorul buclei în loc să
păstrați toate înregistrările. De asemenea, limitați numărul total de pagini, timpul scurs și citirile de resurse
din aval, în funcție de bugetul aplicației.

## Deosebiți un cursor gol de unul omis

O solicitare fără `cursor` cere prima pagină. O solicitare cu
`cursor: ""` cere pagina indicată de server prin șirul gol.
Acestea sunt solicitări diferite, așa că tratați-le diferit.

Specificația de [paginare](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
spune:

- Clienții **TREBUIE** să trateze cursorii ca pe niște tokenuri opace.
- Șirul gol este un cursor valid și, prin urmare, **NU TREBUIE** tratat ca
  sfârșitul rezultatelor.
- Clienții **AR TREBUI** să trateze un `nextCursor` absent ca sfârșitul rezultatelor.
- Cursorii invalizi **AR TREBUI** să genereze o eroare cu codul `-32602`.
- Clienții **NU TREBUIE** să presupună o dimensiune fixă a paginii.

Specificația de [memorare în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
adaugă că serverele **TREBUIE** să aplice aceeași `cacheScope` tuturor paginilor de răspuns
pentru o anumită solicitare de listă.

Exercițiu: în Python, comparați cursorul cu `None`. `if not cursor` și
`if cursor:` ambele tratează `""` ca „nu mai există pagini”, astfel încât parcurgerea se oprește mai devreme
și omite în tăcere restul listei. În TypeScript, comparați cu
`undefined` în loc să verificați valoarea de adevăr.

Testele de [paginare](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) folosesc un mic
server de testare al cărui prim `nextCursor` este `""`. Fiecare caz este verificat
separat:

| Test | Solicitare | Ce demonstrează |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Fără cursor | Serverul returnează prima pagină, iar valoarea sa `nextCursor` este `""`, ceea ce înseamnă că urmează mai multe rezultate. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Serverul returnează a doua pagină, nu prima. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Parcurgerea nu trimite niciun cursor, apoi `""`, apoi `page-3`, returnează toate cele cinci elemente, iar fiecare pagină are aceeași valoare `ttlMs` și `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Prima pagină din cache, apoi `cursor: ""` | Clientul SDK a memorat în cache doar pagina fără cursor. Solicitarea `""` a ajuns totuși la server. |

Pentru a verifica singur testele, modificați `if cursor is None` din `iter_pages` în
`if not cursor` și rulați-le. Testul de parcurgere eșuează, deoarece este preluată doar prima
pagină. Anulați apoi modificarea.

## Alegeți o strategie pentru cursor

| Date | Abordare potrivită | Limitare importantă |
| --- | --- | --- |
| Catalog imuabil | Marcaje exacte, cu versiune | Respingeți versiunile învechite |
| Tabel în schimbare | Cheie stabilă plus criteriu de departajare | Definiți comportamentul la inserare/și ștergere |
| Raport instantaneu, fixat la un anumit moment | ID-ul instantaneului și ultima cheie | Expirați instantaneele păstrate |
| Interogare privată | Stare protejată și asociată apelantului | Reautorizați fiecare pagină |

Când rândurile au aceeași valoare de sortare, un criteriu de departajare este o valoare unică suplimentară,
cum ar fi ID-ul unui element, care le asigură o ordine consecventă.

Opac nu înseamnă criptat sau imposibil de ghicit. Un cursor nu este o autentificare
sau o permisiune de a citi un element. Base64 reprezintă datele ca text și se poate
decodifica ușor; nu este criptare. Base64 singur nu oferă nici integritate, nici
confidențialitate. Pentru date sensibile, asociați starea oricărui cursor apelantului
verificat, interogării, ordinii de sortare, versiunii setului de date și expirării. Respingeți stările
modificate sau expirate și evitați includerea secretelor în cursor.

Pentru bazele de date, aplicați sortarea, filtrarea și limitele paginilor la sursa de date.
Încărcarea tuturor rândurilor și apoi extragerea unei porțiuni nu rezolvă presiunea asupra memoriei.
Nu presupuneți că ordinea de iterare a unui director rămâne stabilă între solicitările de pagină.

## Validați comportamentul

Testele de [protocol](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) folosesc clienți SDK reali
și subprocese. Acestea verifică:

- Toate cele trei pagini sunt limitate, ordonate, complete și fără suprapuneri.
- Ultima pagină nu are cursor de continuare.
- O solicitare repetată pentru prima pagină este deterministă.
- Cursorii invalizi și învechiți eșuează în loc să returneze o pagină cu aspect de succes.
- Resursele listate pot fi citite; resursele necunoscute eșuează.
- Sunt prezente tipurile de rezultat curente și câmpurile de memorare în cache.

Testele de [paginare](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verifică
separat cursorii omiși și cei sub formă de șir gol, după cum se descrie în
[Deosebiți un cursor gol de unul omis](#tell-an-empty-cursor-from-an-omitted-one).
Din acest director, rulați ambele fișiere:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Cu [configurarea Inspector CLI](../README.md#inspector-cli-setup), rulați:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Comanda de listare din Inspector poate parcurge automat cursorii și afișa toate
cele douăsprezece elemente. Folosiți testele SDK pentru a inspecta paginile individuale de câte patru elemente.

## Continuați să învățați

**Verificați:** De ce trebuie clientul să transmită `nextCursor` neschimbat? Serverul
definește semnificația marcajului; crearea sau modificarea lui poate selecta
pagina greșită sau poate produce o eroare de cursor invalid.

Ați parcurs trei pagini limitate și ați învățat că un cursor nu este o
autorizație. Reveniți la [implementarea practică](../README.md), sau
continuați la [cele mai bune practici](../../08-BestPractices/README.md) și
[studii de caz](../../09-CaseStudy/README.md). Pentru un context mai amplu privind gestionarea contextului,
consultați lecția opțională despre [ingineria contextului](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->