# Unde a fost mutată lecția 3.14: cereți-i unui utilizator sau unui model

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exemplele independente de rezumate pentru blog și descrieri de produse au fost
eliminate. Eșantionarea este depreciată conform SEP-2577, chiar și atunci când sarcina utilă este transmisă
printr-o solicitare cu mai multe dus-întorsuri (MRTR). Implementările noi ar trebui să folosească
API-uri directe ale furnizorilor de modele. Consultați registrul [funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
și [jurnalul reviziilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Ce le-a înlocuit

Alegeți rândul care corespunde obiectivului dumneavoastră:

| Doriți să… | Accesați | De ce |
| --- | --- | --- |
| **Cereți-i unui utilizator** o valoare lipsă, nesensibilă | [3.18 Solicitări cu mai multe dus-întorsuri](../18-multi-round-trip/README.md) | Serverul returnează un `input_required` rezultat cu o solicitare de elicitare, iar clientul reîncearcă folosind răspunsul utilizatorului. Exemplele pentru Python, TypeScript și C# pot fi rulate. |
| **Cereți-i unui model** să genereze text de la serverul dumneavoastră | [5.6 Apelați direct un model](../../05-AdvancedTopics/mcp-sampling/README.md) | Serverul gestionează configurarea furnizorului, limitele de cost și acreditările. Aceasta înlocuiește și comparația directă cu LLM, eliminată. |
| **Cereți-i unui model** de la clientul sau gazda dumneavoastră | [3.3 Clienți LLM](../03-llm-client/README.md) | Clientul păstrează acreditările furnizorului, selecția modelului și aprobarea instrumentelor. Exemplele sunt pentru Python, TypeScript, C#, Java și Rust. |
| **Furnizați context serverului**, cum ar fi documentul de utilizat | [3.17 nucleu fără stare](../17-stateless-core/README.md) și [5.4 context explicit](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Folosiți argumente dintr-o listă de permisiuni, URI-uri de resurse și identificatori asociați apelantului în locul unei capabilități Roots. |

Păstrați opac starea de continuare și retransmiteți-o nemodificată. Integritatea stării și
expirarea nu înlocuiesc autorizarea apelantului și nu împiedică scrierile duplicate:
autorizați fiecare reîncercare și folosiți idempotentă durabilă, asociată apelantului, pentru modificări.
Verificările Python [partajate](../tests/python/README.md#protocol-and-security-checks)
păstrează acoperirea pentru modificări neautorizate, expirare, asocierea solicitării/cu apelantul și reluare, folosind un set de teste dedicat
exclusiv elicitării.

Această rută rămâne ca notă de înlocuire pentru marcajele existente. Aici nu mai există nicio atribuire Sampling
și niciun exemplu Sampling care să poată fi rulat.

## Ce urmează

Continuați cu [MCP Apps](../15-mcp-apps/README.md) sau reveniți la
[traseul de învățare](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->