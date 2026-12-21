# Scalarea unei aplicații MCP fără stare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplele executabile folosesc Python **3.13.17**, `mcp` **2.3.0**, și
[dependențele fixate ale modulului](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și pregătirea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Scalarea mărește capacitatea prin adăugarea de resurse sau de copii ale serviciului (replici).
De exemplu, latența p95 este timpul de răspuns în care sau sub care s-au încheiat 95% dintre
cererile măsurate.
Timpul de viață (TTL) este intervalul în care un rezultat din cache poate fi reutilizat.
O operație idempotentă poate fi repetată fără să producă un efect suplimentar.
Evenimente trimise de server (SSE) transmit evenimentele serverului prin HTTP. JSON-RPC este
formatul de mesaje folosit pentru cereri și răspunsuri.

## Obiective de învățare

- Scalați replicile fără să vă bazați pe starea conexiunii MCP.
- Limitați utilizarea CPU și I/O, concurența și costurile furnizorului.
- Folosiți indicii de cache fără a încălca limitele de autorizare.
- Proiectați gestionarea erorilor și măsurați debitul și latența de coadă.

## Începeți cu protocolul real

Folosiți [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Acesta expune un instrument de calcul aritmetic
folosește Streamable HTTP și
se leagă doar de interfața loopback, cu verificări Host și Origin.

Din `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Serverul ascultă pe `http://127.0.0.1:8000` și continuă să ruleze până când
apăsați Ctrl+C. Faptul că un proces rulează nu demonstrează, de unul singur, scalarea. Dacă
portul este deja folosit, opriți celălalt serviciu local sau alegeți un port liber într-o
copie a exemplului, apoi încercați din nou.

Acesta este un **exemplu local**, cu date publice, nu o implementare autentificată.
Pentru sarcini de lucru protejate, începeți cu
[exemplul OAuth](../mcp-oauth2-demo/README.md) și consultați
[cerințele de securitate](../mcp-security/README.md) înainte de a expune un serviciu.

## Scalare orizontală și verticală

Fiecare cerere curentă transportă versiunea protocolului și capabilitățile clientului;
nu există un schimb de inițializare și nici `Mcp-Session-Id`. Replicile fără stare
pot gestiona cereri independente. Descoperirea nu creează sesiuni persistente,
iar listele de catalog nu variază în funcție de conexiune.

Păstrați starea aplicației într-un serviciu partajat autorizat, referit prin
identificatori expliciți generați de server. Exemplul de
[context](../../../../05-AdvancedTopics/samples/advanced_server.py) stochează intenționat identificatorii cu durată scurtă de viață
într-un singur proces: demonstrează proprietatea și expirarea,
**nu** un sistem de stocare distribuit. Mutarea sa în spatele unui balansator de încărcare fără
înlocuirea acelui spațiu de stocare ar face identificatorii indisponibili pe celelalte replici.

Pentru scalare verticală, reutilizați conexiunile furnizorului, faceți anularea I/O conștientă de anulare,
evitați blocarea buclei de evenimente și limitați volumul de lucru per apel. Serverul de căutare
reutilizează un singur client HTTP; `stream_observations` acceptă doar 1–10 înregistrări.
Folosiți un grup de lucrători cu limite pentru sarcinile intensive în CPU, în loc să creați un număr nelimitat de
sarcini.

## Memorarea în cache

Descoperirea, listele și citirile resurselor includ `ttlMs` și `cacheScope`.
Respectați un TTL zero și distincția dintre datele publice și cele private din cache.
Cheile cache-ului pentru conținutul protejat trebuie să includă contextul de autorizare și
parametrii relevanți; un URI partajat nu este suficient.

Returnați instrumentele într-o ordine stabilă și invalidați datele din cache în mod deliberat.
Nu stocați niciodată în cache un rezultat de succes gol pentru o expirare a timpului de așteptare din partea unui furnizor sau pentru o eroare de autorizare.
Respectați prospețimea datelor și condițiile de licențiere ale furnizorului.

## Fiabilitate și observabilitate

Stabiliți termene-limită de la un capăt la altul și limite de timp pentru fiecare furnizor. Limitați reîncercările, adăugați variație aleatorie
acolo unde este cazul și impuneți idempotenta la nivelul aplicației pentru efectele secundare reîncercate. Un răspuns
deconectat nu dovedește că operația nu a fost executată.
ID-urile evenimentelor SSE și `Last-Event-ID` retransmiterea nu fac parte din transportul curent;
retrimiteți o cerere adecvată cu un ID JSON-RPC nou.

Măsurați rata cererilor, rata erorilor, adâncimea cozii, utilizarea resurselor și latențele p50,/p95/p99
Latență. Nu includeți tokenuri și date private ale instrumentelor în telemetrie. Separați
erorile de admitere, erorile furnizorului și erorile de protocol.

## Testare și dovezi

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Acestea sunt verificări funcționale, nu un test de capacitate. Proiectați un test de încărcare
cu un volum de lucru fix, o limită de concurență, o latență țintă și un buget de erori.
Rulați-l pe două replici protejate și un spațiu de stocare partajat pentru context. Verificările locale
nu demonstrează încărcarea distribuită, scalarea automată sau comutarea în caz de avarie în cloud; acestea
necesită o implementare provisionată și măsurători.

## Verificare și recapitulare

Pot două replici să partajeze în siguranță identificatorii de context ai acestui exemplu, așa cum este scris? Nu.
Identificatorii sunt păstrați într-un singur proces. O implementare cu mai multe replici necesită un
spațiu de stocare partajat autorizat, verificări la fiecare utilizare și măsurarea capacității, în loc să
presupună că testele funcționale demonstrează atingerea unei ținte de debit.

## Ce urmează

**Anterior:** [apelați direct un model](../mcp-sampling/README.md) ·
**Următorul:** [securitate](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->