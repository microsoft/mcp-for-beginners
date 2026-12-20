# Adaptați un transport fără a schimba MCP

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17** și SDK-ul oficial `mcp` SDK **2.3.0**, fixat în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și furnizarea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Un transport transmite mesaje MCP între un client și un server.
Un mesaj problematic eșuează în mod repetat la procesare și necesită o politică de
gestionare deliberată, nu o buclă de reîncercare fără sfârșit.
O operație idempotentă poate fi repetată fără a produce un efect suplimentar.
Evenimentele trimise de server (SSE) sunt o modalitate prin care un server trimite evenimente prin HTTP.
JSON-RPC este formatul de mesaje folosit pentru solicitări și răspunsuri.
O solicitare cu mai multe schimburi (MRTR) permite unui server să solicite informații înainte ca clientul să
reîncerce operația cu un răspuns.

## Obiective de învățare

- Separați semantica JSON-RPC și/MCP de mecanismul de livrare al unui transport.
- Implementați cozi cu limite, corelarea răspunsurilor și curățarea la anulare.
- Păstrați metadatele per solicitare și comportamentul actual de descoperire.
- Evaluați proiectele Event Grid/și Event Hubs fără a inventa interfețe SDK.
- Preferați transporturile standard atunci când un client interoperabil trebuie să se conecteze.

## Rulați exemplul

Transportul [cu coadă](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrează
limita adaptorului. Folosește funcții de nivel inferior publice, precum `Server` callback-uri,
fluxuri de memorie din SDK-ul oficial și `ClientSession`.

Din `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Exemplul cu coadă enumeră un instrument și afișează `echo` un instrument și afișează `Bounded queue transport`.
Testele afișează rezumatul rezultatelor/reușite și eșuate. Dacă `mcp` nu poate fi importat, activați
mediul din configurarea [modulului](../README.md#run-and-validate).

Două cozi cu un singur mesaj și capacitate limitată transportă `SessionMessage` obiecte între
client și server. SDK-ul gestionează ID-urile solicitărilor, descoperirea, metadatele versiunii,
schemele și anvelopele răspunsurilor. Adaptorul pornește serverul într-un grup de activități
și îl anulează și/așteaptă terminarea acestuia la închiderea conexiunii. Validarea conținutului
limitează intrarea pentru ecou la 1.000 de caractere.

Acesta este un transport didactic **în cadrul aceluiași proces,**, nu un format de transmisie al unui broker,
o coadă durabilă sau un mecanism de autorizare distribuită. Nu pretinde că oferă
conectivitate cu Event Grid, Event Hubs, Kafka sau Pulsar. Un adaptor de rețea real
trebuie să serializeze și să valideze cadrele și să-și autentifice în mod independent entitățile omoloage.

## Păstrați contractul actual

Fiecare solicitare este autonomă; descoperirea nu creează o sesiune.
Folosiți `server/discover`, versiunea și capabilitățile clientului pentru fiecare solicitare și
`resultType` pentru rezultate. Listele stabile includ indiciile actuale de cache. Păstrați distinctă
identitatea mesajului de transport de ID-ul solicitării JSON-RPC.

Livrați notificările de progres și diagnostic asociate solicitării împreună cu
operația inițiatoare. Returnați rezultatele MRTR și procesați `input_required` reîncercarea clientului, în loc să inițiați apeluri RPC inverse nesolicitate. Validați orice
stare de continuare și nu deduceți autorizarea dintr-o partiție a cozii.
stare de continuare și nu deduceți autorizarea dintr-o partiție a cozii.

Livrarea cel puțin o dată de către un broker durabil nu face ca un instrument cu efecte secundare să fie executat
exact o dată. Definiți idempotenta la nivelul aplicației, suprimarea duplicatelor și o perioadă limitată
de păstrare, termene-limită, anulare și gestionarea mesajelor problematice. Retrimiterea
după un rezultat incert nu trebuie să execute pe ascuns de două ori o operație contra cost.

## Alternativă HTTP standard

Exemplul [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) folosește transportul oficial Streamable HTTP
și verificările Host pentru loopback/și Origin. Rulați-l din directorul modulului:

```powershell
python samples\http_server.py
```

Solicitările POST actuale includ `Mcp-Method` și `Mcp-Name` acolo unde este necesar.
`MCP-Protocol-Version` Metadatele corpului trebuie să coincidă. Fluxurile GET, ID-urile evenimentelor SSE,
retransmiterea `Last-Event-ID` și antetele sesiunii de protocol nu fac parte din
transportul actual. Notificările de modificare cu durată lungă folosesc un flux POST
`subscriptions/listen` activat în mod explicit.

Serverul local de aritmetică nu este autentificat în mod deliberat și nu conține date
protejate. Folosiți exemplul [OAuth](../mcp-oauth2-demo/README.md) înainte de a
proiecta o implementare la distanță protejată.

## Exercițiu de proiectare pentru Event Grid și Event Hubs

Păstrați un punct final MCP standard la margine și folosiți brokerul în spatele unui instrument,
cu excepția cazului în care atât clientul, cât și serverul implementează în mod intenționat același transport
personalizat. Astfel se păstrează interoperabilitatea clientului și se izolează semantica de
livrare a brokerului de comportamentul protocolului.

Pentru Event Grid, stabiliți cum confirmă un webhook primirea separat de
finalizarea instrumentului, cum sunt detectate evenimentele duplicate și unde poate fi
recuperat un răspuns. Pentru Event Hubs, definiți cheile de partiție, punctele de control ale consumatorilor,
ordinea și perioada de păstrare. În ambele proiecte, folosiți acreditări gestionate, privilegii minime,
criptare, telemetrie sigură și autorizare pentru fiecare operație.

Testați livrarea în afara ordinii, livrarea duplicată, mesajele supradimensionate,
anularea, solicitările expirate și răspunsurile pierdute. Măsurați latența și adâncimea cozii
la o sarcină de lucru cu limite. Testele exemplului cu coadă nu demonstrează livrarea în timp real printr-un broker
Azure, implementarea sau performanța; acestea necesită resurse furnizate
și teste separate.

## Verificare și recapitulare

Exemplul cu coadă din cadrul aceluiași proces oferă livrare durabilă? Nu. Cozile cu capacitate limitată
demonstrează schimbul de mesaje și curățarea într-un singur proces. Un adaptor distribuit
necesită comportamente de autentificare, livrare și redare verificate independent,
păstrând în același timp contractul MCP pentru solicitări și răspunsuri.

## Referințe

- [Cerințe privind transportul](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ce urmează

**Anterior:** [Ingineria contextului](../mcp-contextengineering/README.md) ·
**Următorul:** [Funcționalități de protocol](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->