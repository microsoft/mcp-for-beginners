# Context explicit și handle-uri emise de server

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplul folosește Python **3.13.17** și oficialul `mcp` SDK **2.3.0**.

**Etapa 5 · Avansat · Durată estimată 60–120 de minute**, fără a include configurarea, descărcările,
și provisionarea în cloud. Finalizați [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Un handle este un identificator opac utilizat pentru a face referire la starea păstrată pe server. OS înseamnă
sistem de operare.

## Obiective de învățare

- Transmiteți contextul explicit prin argumentele instrumentelor și URI-urile resurselor.
- Distingeți selectarea contextului de permisiunea de a accesa datele.
- Creați, utilizați, expirați și revocați un token opac de context.
- Proiectați starea între apeluri fără sesiuni de protocol.

## De ce înlocuiește Roots

O aplicație are adesea nevoie de mai multe apeluri care să se refere la același document. Acest lucru
nu impune clientului să anunțe rădăcinile sistemului de fișiere sau serverului să rețină
o conexiune inițializată. Alegeți unul dintre cele trei modele actuale:

| Cerință | Model |
| --- | --- |
| Context restrâns | Transmite ca argument numele unui document din lista de permise |
| Conținut adresabil | Citește `lesson://documents/weather` |
| Stare între apeluri | Transmite ca argument un identificator opac generat de server |

Nici URI-ul, nici handle-ul nu reprezintă o decizie de autorizare. O cale de sistem de fișiere furnizată
nu acordă permisiunea de a citi acea cale.

## Rulați exemplul

Din `05-AdvancedTopics`, instalați cerințele [fixate](../../../../05-AdvancedTopics/requirements.txt)
într-un mediu virtual, apoi rulați:

```powershell
python samples\advanced_client.py
```

Acest [server](../../../../05-AdvancedTopics/samples/advanced_server.py) folosește o listă restrânsă de documente publice
în loc să accepte căi arbitrare din sistemul de fișiere.
[clientul](../../../../05-AdvancedTopics/samples/advanced_client.py) deschide `weather`, transmite valoarea returnată
mânerul către `read_context`, și îl închide într-un `finally` bloc. Folosește
`Client(..., mode="2026-07-28")`; nu există o negociere inițială.

Componenta `ContextStore` leagă fiecare handle de principalul local al sistemului de operare și îl expiră
după 60 de secunde și verifică din nou lista de elemente permise pentru document la fiecare citire. Revocarea
elimină handle-ul. Handle-urile necunoscute, expirate, cu proprietar greșit și revocate generează
aceeași eroare, astfel încât apelanții să nu poată distinge handle-ul altui utilizator.

Acesta este un **exemplu de context exclusiv stdio**. Asocierea sa cu utilizatorul sistemului de operare este potrivită
pentru un subproces lansat local, nu pentru un server HTTP la distanță partajat. O versiune
implementată trebuie să obțină identitatea principalului de la middleware-ul de autentificare validat,
nu dintr-un argument al instrumentului, din metadatele clientului sau dintr-un antet de solicitare arbitrar.
Stocați handle-urile într-un backend partajat autorizat dacă mai multe replici au nevoie de ele.
Păstrați verificările de expirare și de autorizare pentru fiecare operațiune chiar și atunci când handle-ul este
imprevizibil din punct de vedere criptografic.

## Demonstrați că handle-ul apelantului A nu este accesibil apelantului B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` în
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) rulează doi în același proces
clienți împotriva unui singur `ContextStore`, cu identitățile `alice` și `bob`,
și negociază `2026-07-28`. Alice deschide un context și obține un handle. Bob
reutilizează exact acel handle și primește aceeași `Context unavailable` eroare ca
un handle falsificat, așadar eroarea nu dezvăluie că handle-ul există. Apelul lui Bob
`close_context` eșuează și Alice poate citi în continuare după aceea. Eliminați verificarea
`entry.principal != principal` din `ContextStore.read` și acest test
eșuează. Un handle identifică starea; nu autorizează niciodată apelantul.

## MRTR nu este o sesiune

Când un instrument are nevoie de mai multe date de intrare nesensibile, returnează un `InputRequiredResult`
și permite clientului să reîncerce operația inițială cu `inputResponses`.
Lecția despre [protocol](../mcp-protocol-features/README.md) exersează acest flux.
Dacă folosești `requestState`, asociază starea protejată prin integritate cu principalul,
operația, parametrii și un termen scurt de expirare; impune utilizarea unică pe partea serverului atunci când
operația o impune. Acest exemplu nu necesită `requestState` deoarece
alegerea audienței sale afectează doar un rezumat scurt, disponibil doar pentru citire.

## Exercițiu

Rulează testele de context, apoi adaugă un al treilea document pe lista de permisiuni a serverului.
Verifică dacă un nume necunoscut, un șir de traversare, un proprietar greșit, un handle expirat,
și un handle închis dau greș. Explică unde ar furniza autentificarea identitatea într-o
implementare la distanță.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Istoric: cum funcționau Roots înainte

> [!NOTE]
> Înainte de `2026-07-28`, un server putea trimite o solicitare nesolicitată de tipul `roots/list` cerere
> pentru a afla ce directoare expunea clientul. Roots este depreciat în
> `2026-07-28` și devine eligibil pentru eliminare începând cu sau după 2027-07-28; acea
> dată nu reprezintă o promisiune de eliminare. Un server care încă are nevoie de Roots pentru
> compatibilitate le solicită într-un rezultat MRTR `input_required` rezultat, nu ca o
> solicitare inițiată de server. Roots nu au fost niciodată o limită de control al accesului: clientul
> nu le aplică, așadar serverul autorizează în continuare fiecare cale.
> În schimb, învățați argumente explicite, URI-uri de resurse și identificatori creați de server,
> așa cum face această lecție.

## Verificare și recapitulare

Deținerea unui handle dovedește că apelantul poate citi un document? Nu. Serverul
trebuie să verifice apelantul și expirarea la fiecare citire. Acest exemplu local asociază
handle-urile cu utilizatorul sistemului de operare; un serviciu partajat are nevoie de un
principal autentificat și de spațiu de stocare partajat adecvat.

## Referințe

- [Funcționalități depreciate și înlocuitori](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Ciclul de viață fără stare](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Solicitări cu mai multe runde de comunicare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Ce urmează

**Anterior:** [conținut multimodal](../mcp-multi-modality/README.md) ·
**Următorul:** [rutare](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->