# Context explicit și identificatori generați de server

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplul utilizează Python **3.13.17** și oficialul `mcp` SDK **2.3.0**.

**Etapa 5 · Avansat · Durată estimată 60–120 de minute**, fără configurare, descărcări,
și furnizarea resurselor cloud. Finalizați [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul de testare local](../README.md#run-and-validate).
Un handle este un identificator opac folosit pentru a face referire la starea păstrată pe server. OS înseamnă
sistem de operare.

## Obiective de învățare

- Transmiteți contextul explicit prin argumentele instrumentelor și URI-urile resurselor.
- Distingeți selectarea contextului de permisiunea de a accesa datele.
- Creați, utilizați, lăsați să expire și revocați un identificator opac de context.
- Proiectați starea între apeluri fără sesiuni de protocol.

## De ce înlocuiește Roots

O aplicație are adesea nevoie de mai multe apeluri pentru a face referire la același document. Asta
nu impune ca un client să anunțe rădăcinile sistemului de fișiere sau ca un server să rețină
o conexiune inițializată. Alegeți unul dintre cele trei modele actuale:

| Cerință | Tipar |
| --- | --- |
| Context restrâns | Transmiteți un nume de document din lista permisă ca argument |
| Conținut accesibil | Citire `lesson://documents/weather` |
| Stare între apeluri | Transmiteți un identificator opac generat de server ca argument |

Nici un URI, nici un handle nu constituie o decizie de autorizare. O cale de sistem de fișiere furnizată
nu acordă permisiunea de a citi acea cale.

## Rulează exemplul

Din `05-AdvancedTopics`, instalați [cerințele cu versiuni fixate](../../../../05-AdvancedTopics/requirements.txt)
într-un mediu virtual, apoi rulați:

```powershell
python samples\advanced_client.py
```

Acest [server](../../../../05-AdvancedTopics/samples/advanced_server.py) utilizează o mică listă publică de documente permise
în loc să accepte căi arbitrare din sistemul de fișiere.
[clientul](../../../../05-AdvancedTopics/samples/advanced_client.py) deschide `weather`, transmite
descriptorul returnat către `read_context`, și îl închide într-un `finally` bloc. Utilizează
`Client(..., mode="2026-07-28")`; nu există o negociere inițială de configurare.

Acest `ContextStore` asociază fiecare handle cu identitatea locală a sistemului de operare și îl face să expire
după 60 de secunde și reverifică lista de autorizare a documentului la fiecare citire. Revocarea
elimină handle-ul. Handle-urile necunoscute, expirate, cu proprietar greșit și revocate generează
aceeași eroare, astfel încât apelanții nu pot distinge handle-ul altui utilizator.

Acesta este un **exemplu de context exclusiv stdio**. Legarea sa de utilizatorul sistemului de operare este potrivită
pentru un subproces lansat local, nu pentru un server HTTP partajat la distanță. O versiune
implementată trebuie să obțină principalul din middleware-ul de autentificare validat,
nu dintr-un argument al instrumentului, din metadatele clientului sau dintr-un antet de solicitare arbitrar.
Stocați handle-urile într-un backend partajat autorizat dacă mai multe replici au nevoie de ele.
Păstrați expirarea și verificările de autorizare pentru fiecare operație, chiar și atunci când handle-ul este
imprevizibil din punct de vedere criptografic.

## Demonstrați că handle-ul apelantului A este refuzat apelantului B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` în
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) rulează doi
clienți în același proces care folosesc un singur `ContextStore`, cu identitățile `alice` și `bob`,
și negociază `2026-07-28`. Alice deschide un context și obține un identificator. Bob
reutilizează exact acel identificator și primește aceeași `Context unavailable` eroare ca
un identificator falsificat, astfel încât eroarea nu dezvăluie că identificatorul există. Cererea lui Bob
`close_context` eșuează și ea, iar Alice poate citi în continuare ulterior. Eliminați
`entry.principal != principal` verificarea din `ContextStore.read` iar acest test
eșuează. Un identificator desemnează starea; nu autorizează niciodată apelantul.

## MRTR nu este o sesiune

Când un instrument are nevoie de mai multe informații nesensibile, returnați un `InputRequiredResult`
și permiteți clientului să reîncerce operațiunea inițială cu `inputResponses`.
Lecția [despre protocol](../mcp-protocol-features/README.md) exersează acest flux.
Dacă utilizați `requestState`, legați starea protejată prin integritate de principal,
operațiune, parametri și un termen scurt de expirare; impuneți utilizarea unică pe server atunci când
operațiunea o cere. Acest exemplu nu necesită `requestState` deoarece alegerea
publicului său afectează doar un scurt rezumat disponibil numai pentru citire.

## Exercițiu

Rulați testele de context, apoi adăugați un al treilea document pe lista de documente permise a serverului.
Verificați că un nume necunoscut, un șir de traversare, un proprietar incorect, un handle expirat,
și un handle închis eșuează. Explicați unde ar furniza autentificarea identitatea într-o
implementare la distanță.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Istoric: cum funcționau Roots înainte

> [!NOTE]
> Înainte de `2026-07-28`, un server putea trimite, fără să i se solicite, o `roots/list` solicitare
> pentru a afla ce directoare expunea clientul. Roots este depreciat în
> `2026-07-28` și devine eligibil pentru eliminare începând cu 2027-07-28; această
> dată nu înseamnă o promisiune de eliminare. Un server care încă are nevoie de roots pentru
> compatibilitate le solicită în cadrul unui MRTR `input_required` rezultat, nu ca o
> cerere inițiată de server. Roots nu au fost niciodată o limită de control al accesului: clientul
> nu le impune, așa că serverul autorizează în continuare fiecare cale.
> Prezintă în schimb argumente explicite, URI-uri de resurse și handle-uri emise de server,
> așa cum face această lecție.

## Verificare și recapitulare

Deținerea unui handle dovedește că apelantul poate citi un document? Nu. Serverul
trebuie să verifice apelantul și expirarea la fiecare citire. Acest exemplu local asociază
handle-urile cu utilizatorul sistemului de operare; un serviciu partajat are nevoie de un
principal autentificat și de stocare partajată adecvată.

## Referințe

- [Funcționalități depreciate și înlocuitori](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Ciclu de viață fără stare](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Solicitări cu mai multe schimburi dus-întors](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Ce urmează

**Anterior:** [conținut multimodal](../mcp-multi-modality/README.md) ·
**Următorul:** [rutare](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->