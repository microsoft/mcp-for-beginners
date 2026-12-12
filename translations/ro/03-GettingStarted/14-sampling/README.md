# Unde a fost mutată lecția 3.14: întreabă un utilizator sau un model

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exemplele independente de rezumate pentru blog și descrieri de produse au fost
eliminate. Sampling este depreciat conform SEP-2577, chiar și atunci când payloadul este transmis
printr-o cerere cu mai multe dus-întors (MRTR). Implementările noi ar trebui să utilizeze
API-uri directe ale furnizorilor de modele. Consultați [registrul funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
și [jurnalul de revizii](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Ce le-a înlocuit

Alegeți rândul care corespunde scopului dvs.:

| Vreți să… | Accesați | De ce |
| --- | --- | --- |
| **Întrebați un utilizator** pentru o valoare lipsă, care nu este sensibilă | [3.18 Cereri cu mai multe dus-întors](../18-multi-round-trip/README.md) | Serverul returnează un `input_required` rezultat cu o solicitare de elicitare, iar clientul reîncearcă folosind răspunsul utilizatorului. Exemplele în Python, TypeScript și C# pot fi executate. |
| **Întrebați un model** să genereze text de pe serverul dvs. | [5.6 Apelați direct un model](../../05-AdvancedTopics/mcp-sampling/README.md) | Serverul gestionează configurația furnizorului, limitele de cost și acreditările. Aceasta înlocuiește și comparația directă cu LLM, eliminată. |
| **Întrebați un model** de pe clientul sau gazda dvs. | [3.3 Clienți LLM](../03-llm-client/README.md) | Clientul păstrează acreditările furnizorului, selectarea modelului și aprobarea instrumentelor. Exemplele acoperă Python, TypeScript, C#, Java și Rust. |
| **Furnizați context serverului**, cum ar fi documentul de utilizat | [3.17 Nucleu fără stare](../17-stateless-core/README.md) și [5.4 Context explicit](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Folosiți argumente dintr-o listă de permisiuni, URI-uri de resurse și identificatori asociați apelantului, în locul unei capabilități Roots. |

Păstrați starea de continuare opacă și retransmiteți-o neschimbată. Integritatea și
expirarea stării nu înlocuiesc autorizarea apelantului și nu împiedică scrierile duplicate:
autorizați fiecare reîncercare și folosiți idempotență persistentă, asociată apelantului, pentru mutații.
Verificările Python [comune](../tests/python/README.md#protocol-and-security-checks)
păstrează acoperirea pentru modificări neautorizate, expirare, asocierea solicitării/cu apelantul și reluare, folosind un
mediu de testare dedicat exclusiv elicitării.

Această cale rămâne ca notă de înlocuire pentru marcajele existente. Aici nu mai există nicio temă despre Sampling
sau niciun exemplu Sampling executabil.

## Ce urmează

Continuați cu [MCP Apps](../15-mcp-apps/README.md) sau reveniți la
[traseul de învățare.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->