# Paginarea și seturile mari de rezultate

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp estimat:** 45–90 de minute, fără timpul pentru configurare
și descărcări. Folosiți CPython `3.13.17` și SDK-ul oficial `mcp` SDK `2.3.0`.

Înainte de a începe, parcurgeți [implementarea practică](../README.md) sau fiți
familiarizat cu rularea unui client și a unui server Python prin intrarea standard/ieșirea
(`stdio`). Un cursor este un reper furnizat de server pentru pagina următoare; un
cursor opac este o valoare pe care clientul o tratează ca neinterpretată.

Aflați cum să returnați pagini cu dimensiune limitată, să transmiteți un cursor opac, să păstrați o ordine stabilă
și să respingeți cursorii invalizi. Serverul
[serverul](../../../../04-PracticalImplementation/pagination/server.py) și [clientul](../../../../04-PracticalImplementation/pagination/client.py) folosesc SDK-ul oficial.

## De ce să paginați?

Returnarea unei baze de date sau a unui director întreg poate epuiza memoria, întârzia primul
răspuns util și depăși limita de context sau bugetul de solicitări al clientului. Preluați și
procesați câte o pagină cu dimensiune limitată.

MCP acceptă paginarea cu cursor pentru `tools/list`, `resources/list`,
`prompts/list`și `resources/templates/list`. O pagină conține intrări și,
dacă există o altă pagină, `nextCursor`. Clientul trimite exact această valoare ca
`cursor` în solicitarea următoare. Absența cursorului sau valoarea null `nextCursor` încheie parcurgerea.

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

Clientul pornește propriul subproces și afișează toate cele douăsprezece nume de elemente în JSON.
Suita de teste acoperă acest catalog, o configurație de test cu cursor gol, laboratorul de caching
și exemplul practic Python.
Căutați `"items": ["Item 001", ... "Item 012"]` și
`"supported_versions"` care conține `2026-07-28`. JSON-ul exact este afișat pe
o singură linie. Pentru a opri înainte de final, apăsați Ctrl+C.

Dacă PowerShell blochează activarea, folosiți direct interpretorul:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
apoi `.\.venv\Scripts\python.exe client.py` și
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` după
instalare. Dacă importul eșuează, verificați dacă comanda de instalare a reușit
în mediul activ.

**Depanarea problemelor în Windows:** Descoperirea poate expira chiar și cu
`PYTHONUNBUFFERED=1`. Dacă timpul de așteptare al clientului sau al testelor expiră în așteptarea
`server/discover`, verificați versiunile Python și `mcp` , înregistrați eroarea
și nu presupuneți că s-a parcurs catalogul.

Catalogul este public, imuabil și intenționat de mici dimensiuni: douăsprezece resurse
servite în pagini de câte patru. Nu demonstrează performanța unei baze de date sau
autorizarea. Ambele puncte terminale sunt procese stdio locale, nu servicii la distanță.

## Înțelegeți implementarea

### Funcțiile callback ale serverului

[server.py](../../../../04-PracticalImplementation/pagination/server.py) folosește SDK-ul de nivel inferior `on_list_resources` callback-ul
deoarece trebuie să controleze explicit paginarea. Un callback este o funcție pe care
SDK-ul o apelează la primirea unei solicitări. Acest callback primește parametrii de paginare
și returnează un `ListResourcesResult`. SDK-ul adaugă detaliile
serverului și sugestiile de cache: private înseamnă că rezultatul nu este destinat unui cache partajat,
iar durata zero înseamnă că nu ar trebui reutilizat ca rezultat proaspăt.

Serverul recunoaște doar reperele exacte pe care le poate emite pentru versiunea
catalogului `v1`. Nu transformă niciodată o intrare arbitrară într-un index de listă neverificat.
Un cursor gol, malformat, în afara intervalului sau expirat returnează `-32602`
(`Invalid Params`), în loc să reînceapă în mod silențios de la prima pagină. Acest
server nu emite niciodată `""`, așadar aici un cursor gol este pur și simplu unul pe care nu l-a
emis. Un alt server poate emite `""` ca un cursor real; consultați
[Deosebiți un cursor gol de unul omis](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` rezolvă doar URI-urile prezente în același catalog; un
element necunoscut returnează, de asemenea, `-32602`.

Reprezentarea textuală a acestor repere nu este un API pentru client. Clienții
nu trebuie să o analizeze, să o incrementeze sau să-și creeze propriile repere.

### Parcurgerea de către client

[client.py](../../../../04-PracticalImplementation/pagination/client.py) selectează protocolul curent și trimite
`server/discover` pentru a afla ce acceptă serverul. SDK-ul păstrează și un rezultat de descoperire
precompletat atunci când este selectată o versiune. Acest rezultat local
nu dovedește de unul singur că serverul a primit o solicitare, așadar clientul verifică și
folosește răspunsul efectiv.

Apoi, parcurgerea:

1. Solicită prima pagină fără cursor.
2. Procesează intrările returnate și le citește resursele.
3. Transmite `next_cursor` neschimbat.
4. Se oprește numai când nu mai există un cursor următor. Verificarea este `cursor is None`, astfel încât
   un cursor cu șirul gol continuă parcurgerea.
5. Respinge un cursor repetat, în loc să intre într-o buclă infinită.

Funcția `iter_pages(client)` ajutătoare din [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementează pașii 1,
3, 4 și 5 și furnizează câte o pagină pe rând.

Această demonstrație simplă acumulează numele celor douăsprezece elemente pentru a obține o ieșire ușor de citit.
Pentru seturi mari de date, procesați sau furnizați fiecare pagină în cadrul buclei, în loc să
păstrați toate intrările. De asemenea, limitați numărul total de pagini, timpul scurs și citirile
de resurse ulterioare conform bugetului aplicației.

## Deosebiți un cursor gol de unul omis

O solicitare fără `cursor` cere prima pagină. O solicitare cu
`cursor: ""` cere pagina indicată de server prin șirul gol.
Acestea sunt solicitări diferite, așadar tratați-le diferit.

Specificația de [paginare](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
spune:

- Clienții **TREBUIE** să trateze cursorii ca pe niște tokenuri opace.
- Șirul gol este un cursor valid și, prin urmare, **NU TREBUIE** tratat ca
  sfârșitul rezultatelor.
- Clienții **AR TREBUI** să trateze un `nextCursor` lipsă ca sfârșitul rezultatelor.
- Cursorii invalizi **AR TREBUI** să ducă la o eroare cu codul `-32602`.
- Clienții **NU TREBUIE** să presupună o dimensiune fixă a paginii.

Specificația de [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
adaugă că serverele **TREBUIE** să aplice același `cacheScope` tuturor paginilor de răspuns
pentru o anumită solicitare de listare.

Exercițiu: în Python, comparați cursorul cu `None`. `if not cursor` și
`if cursor:` ambele tratează `""` ca „nu mai există pagini”, așadar parcurgerea se oprește înainte de vreme
și omite în mod silențios restul listei. În TypeScript, comparați cu
`undefined` în loc să verificați valoarea de adevăr.

Testele de [paginare](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) folosesc un server de test simplu, al cărui prim
răspuns este `nextCursor` astfel. Testele verifică separat `""`fiecare caz:
în mod distinct:

| Test | Solicitare | Ce demonstrează |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Fără cursor | Serverul returnează prima pagină, iar valoarea sa `nextCursor` este `""`, ceea ce înseamnă că există mai multe rezultate. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Serverul returnează a doua pagină, nu prima. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Parcurgerea nu trimite niciun cursor, apoi `""`, apoi `page-3`, returnează toate cele cinci elemente, iar fiecare pagină are același `ttlMs` și `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Prima pagină din cache, apoi `cursor: ""` | Clientul SDK a memorat în cache doar pagina fără cursor. Solicitarea cu `""` cursor ajunge totuși la server. |

Pentru a verifica singur testele, schimbați `if cursor is None` din `iter_pages` în
`if not cursor` și rulați-le. Testul de parcurgere eșuează deoarece este preluată doar prima
pagină. Anulați modificarea după aceea.

## Alegeți o strategie pentru cursor

| Date | Abordare potrivită | Limitare importantă |
| --- | --- | --- |
| Catalog imuabil | Repere exacte, cu versiune | Respingeți versiunile expirate |
| Tabel în schimbare | Cheie stabilă plus criteriu de departajare | Definiți comportamentul pentru inserări și/ștergeri |
| Raport instantaneu, fixat într-un anumit moment | ID-ul instantaneului și ultima cheie | Expirați instantaneele păstrate |
| Interogare privată | Stare protejată și asociată apelantului | Reautorizați fiecare pagină |

Când rândurile au aceeași valoare de sortare, criteriul de departajare este o valoare unică suplimentară,
cum ar fi ID-ul unui element, care le oferă o ordine consecventă.

Opac nu înseamnă criptat sau imposibil de ghicit. Un cursor nu este o dovadă de autentificare
și nici permisiunea de a citi un element. Base64 reprezintă datele ca text și se poate
decoda ușor; nu este criptare. Base64 nu oferă nici integritate, nici
confidențialitate. Pentru date sensibile, asociați starea cursorului verificată cu
apelantul, interogarea, ordinea de sortare, versiunea setului de date și expirarea. Respingeți starea modificată sau
expirată și evitați să includeți secrete în cursori.

Pentru bazele de date, aplicați ordonarea, filtrarea și limitele paginilor la sursa de date.
Încărcarea tuturor rândurilor și apoi selectarea unei porțiuni nu rezolvă presiunea asupra memoriei.
Nu presupuneți că ordinea de iterare a unui director rămâne stabilă între solicitările de pagini.

## Validați comportamentul

Testele de [protocol](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) folosesc clienți SDK
și subprocese reale. Acestea verifică:

- Toate cele trei pagini au dimensiuni limitate, sunt ordonate, complete și fără suprapuneri.
- Ultima pagină nu are cursor de continuare.
- O solicitare repetată pentru prima pagină produce un rezultat determinist.
- Cursorii invalizi și expirați eșuează în loc să returneze o pagină cu aspect de succes.
- Resursele listate pot fi citite; resursele necunoscute eșuează.
- Sunt prezente tipurile actuale de rezultate și câmpurile de cache.

Testele de [paginare](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verifică
separat cursorii omiși și pe cei cu șirul gol, conform descrierii din
[Deosebiți un cursor gol de unul omis](#tell-an-empty-cursor-from-an-omitted-one).
Din acest director, rulați ambele fișiere:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Cu [configurarea CLI Inspector](../README.md#inspector-cli-setup), rulați:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Comanda list din Inspector poate parcurge automat cursorii și poate afișa toate
cele douăsprezece intrări. Folosiți testele SDK pentru a examina paginile individuale de câte patru intrări.

## Continuați să învățați

**Verificați:** De ce trebuie clientul să transmită `nextCursor` neschimbat? Serverul
definește semnificația reperului; construirea sau modificarea acestuia poate selecta
pagina greșită sau poate genera o eroare de cursor invalid.

Ați parcurs trei pagini cu dimensiune limitată și ați aflat că un cursor nu este o
autorizație. Reveniți la [implementarea practică](../README.md), sau
continuați la [cele mai bune practici](../../08-BestPractices/README.md) și
[studii de caz](../../09-CaseStudy/README.md). Pentru un context mai aprofundat despre gestionare,
consultați lecția opțională despre [ingineria contextului](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->