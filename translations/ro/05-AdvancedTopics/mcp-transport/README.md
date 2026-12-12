# Adaptați un transport fără a schimba MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17** și SDK-ul oficial `mcp` SDK **2.3.0**, fixat în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și provisionarea în cloud. Finalizați [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Un transport transmite mesaje MCP între un client și un server.
Un mesaj toxic eșuează în mod repetat la procesare și necesită o politică deliberată de
gestionare, nu o buclă de reîncercări fără sfârșit.
O operațiune idempotentă poate fi repetată fără a produce un efect suplimentar.
Evenimentele trimise de server (SSE) sunt o modalitate prin care un server trimite evenimente prin HTTP.
JSON-RPC este formatul de mesaje folosit pentru solicitări și răspunsuri.
O solicitare cu mai multe runde de comunicare (MRTR) permite unui server să solicite informații înainte ca clientul să
reîncerce operațiunea cu un răspuns.

## Obiective de învățare

- Separați semantica JSON-RPC/și MCP de mecanismul de livrare al unui transport.
- Implementați cozi cu capacitate limitată, corelarea răspunsurilor și curățarea la anulare.
- Păstrați metadatele pentru fiecare solicitare și comportamentul actual de descoperire.
- Evaluați proiectele Event Grid/și Event Hubs fără a inventa interfețe SDK.
- Preferați transporturile standard atunci când un client interoperabil trebuie să se conecteze.

## Rulați exemplul

Transportul cu [coadă](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrează
limita adaptorului. Folosește apeluri inverse publice de nivel inferior `Server` , fluxuri de memorie ale SDK-ului oficial și
de la `ClientSession`.

Exemplul cu coada afișează un `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

instrument și afișează `echo` rezumatul testelor reușite și `Bounded queue transport`.
eșuate. Dacă/nu poate fi importat, activați `mcp` mediul din configurarea
modulului [Două cozi limitate, cu câte un mesaj, transmit](../README.md#run-and-validate).

obiecte între client și server. SDK-ul gestionează ID-urile solicitărilor, descoperirea, metadatele versiunii, `SessionMessage` schemele și plicurile de răspuns. Adaptorul pornește serverul într-un grup de
sarcini și îl anulează, apoi îl
așteaptă la închiderea conexiunii. Validarea conținutului
limitează intrarea pentru ecou la 1.000 de caractere./Acesta este un transport didactic
într-un singur proces, nu un format de transmisie pentru broker, o coadă persistentă sau un mecanism de autorizare distribuită. Nu pretinde că oferă conectivitate la Event Grid, Event Hubs, Kafka sau Pulsar. Un adaptor de rețea real

trebuie să serializeze și să valideze cadrele și să-și autentifice separat omologii. **Acesta este un transport didactic**, într-un singur proces, nu un format de transmisie pentru broker,
o coadă persistentă sau un mecanism de autorizare distribuită. Nu pretinde că oferă conectivitate la
Event Grid, Event Hubs, Kafka sau Pulsar. Un adaptor de rețea real
trebuie să serializeze și să valideze cadrele și să-și autentifice separat omologii.

## Păstrați contractul actual

Fiecare solicitare este autonomă; descoperirea nu creează o sesiune.
Folosiți `server/discover`, versiunea și capacitățile clientului pentru fiecare solicitare, precum și
`resultType` pentru rezultate. Listele stabile includ indicațiile actuale despre cache. Păstrați identitatea mesajului de transport distinctă de ID-ul solicitării JSON-RPC.
identitatea mesajului de transport distinctă de ID-ul solicitării JSON-RPC.

Transmiteți notificările de progres și diagnosticare asociate solicitării împreună cu
Returnați rezultatele `input_required` MRTR și procesați reîncercarea clientului, în loc să inițiați apeluri RPC inverse nesolicitate. Validați orice stare de continuare și nu deduceți autorizarea dintr-o partiție de coadă.
reîncercarea clientului, în loc să inițiați apeluri RPC inverse nesolicitate. Validați orice stare de continuare și nu deduceți autorizarea dintr-o partiție de coadă.
reîncercarea clientului, în loc să inițiați apeluri RPC inverse nesolicitate. Validați orice stare de continuare și nu deduceți autorizarea dintr-o partiție de coadă.

Livrarea cel puțin o dată a unui broker persistent nu garantează că un instrument cu efecte secundare va fi executat exact o dată. Definiți idempotenta aplicației, suprimarea duplicatelor, retenția limitată, termenele-limită, anularea și gestionarea mesajelor toxice. Retransmiterea după un rezultat incert nu trebuie să execute în tăcere de două ori o operațiune contra cost.
Definiți idempotenta aplicației, suprimarea duplicatelor, retenția limitată, termenele-limită, anularea și gestionarea mesajelor toxice. Retransmiterea
după un rezultat incert nu trebuie să execute în tăcere de două ori o operațiune contra cost.
după un rezultat incert nu trebuie să execute în tăcere de două ori o operațiune contra cost.

## Alternativă HTTP standard

Exemplul [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) folosește transportul Streamable HTTP oficial și verificările Host
și Origin pentru loopback. Rulați-l din directorul modulului:/și Origin pentru loopback. Rulați-l din directorul modulului:

```powershell
python samples\http_server.py
```

Solicitările POST actuale includ `Mcp-Method` și `Mcp-Name` acolo unde este necesar.
`MCP-Protocol-Version` iar metadatele corpului trebuie să fie în concordanță. Fluxurile GET, ID-urile evenimentelor SSE,
retransmiterea `Last-Event-ID` și antetele sesiunii de protocol nu fac parte din transportul actual. Notificările de modificare de lungă durată folosesc un flux POST
Transportul actual nu include fluxuri GET, ID-uri de evenimente SSE, retransmiterea și antete de sesiune de protocol. Notificările de modificare de lungă durată folosesc un flux POST
`subscriptions/listen` opțional.

Serverul aritmetic local este intenționat neautentificat și nu conține date
protejate. Folosiți exemplul [OAuth](../mcp-oauth2-demo/README.md) înainte de a
proiecta o implementare la distanță protejată.

## Exercițiu de proiectare pentru Event Grid și Event Hubs

Păstrați un punct final MCP standard la margine și folosiți brokerul în spatele unui instrument,
cu excepția cazului în care atât clientul, cât și serverul implementează intenționat același transport personalizat. Astfel se păstrează interoperabilitatea clientului și se izolează semantica livrării brokerului de comportamentul protocolului.
Astfel se păstrează interoperabilitatea clientului și se izolează semantica livrării brokerului de comportamentul protocolului.
Astfel se păstrează interoperabilitatea clientului și se izolează semantica livrării brokerului de comportamentul protocolului.

Pentru Event Grid, stabiliți cum confirmă un webhook primirea separat de finalizarea instrumentului, cum sunt detectate evenimentele duplicate și unde poate fi preluat un răspuns. Pentru Event Hubs, definiți cheile de partiție, punctele de control ale consumatorilor, ordonarea și retenția. În ambele proiecte, folosiți acreditări gestionate, privilegii minime, criptare, telemetrie sigură și autorizare pentru fiecare operațiune.
cum sunt detectate evenimentele duplicate și unde poate fi preluat un răspuns. Pentru Event Hubs, definiți cheile de partiție, punctele de control ale consumatorilor, ordonarea și retenția. În ambele proiecte, folosiți acreditări gestionate, privilegii minime, criptare, telemetrie sigură și autorizare pentru fiecare operațiune.
Pentru Event Hubs, definiți cheile de partiție, punctele de control ale consumatorilor, ordonarea și retenția. În ambele proiecte, folosiți acreditări gestionate, privilegii minime, criptare, telemetrie sigură și autorizare pentru fiecare operațiune.
În ambele proiecte, folosiți acreditări gestionate, privilegii minime, criptare, telemetrie sigură și autorizare pentru fiecare operațiune.
În ambele proiecte, folosiți acreditări gestionate, privilegii minime, criptare, telemetrie sigură și autorizare pentru fiecare operațiune.

Testați livrarea în ordine greșită, livrarea duplicată, mesajele supradimensionate, anularea, solicitările expirate și răspunsurile pierdute. Măsurați latența și adâncimea cozii în condiții de sarcină limitată. Testele exemplului cu coada nu demonstrează livrarea, implementarea sau performanța unui broker Azure activ; acestea necesită resurse provisionate și teste separate.
Măsurați latența și adâncimea cozii în condiții de sarcină limitată. Testele exemplului cu coada nu demonstrează livrarea, implementarea sau performanța unui broker Azure activ; acestea necesită resurse provisionate și teste separate.
Testele exemplului cu coada nu demonstrează livrarea, implementarea sau performanța unui broker Azure activ; acestea necesită resurse provisionate și teste separate.
acestea necesită resurse provisionate și teste separate.
acestea necesită resurse provisionate și teste separate.

## Verificare și recapitulare

Exemplul cu coada într-un singur proces oferă livrare persistentă? Nu. Cozile sale cu capacitate limitată demonstrează schimbul de mesaje și curățarea într-un singur proces. Un adaptor distribuit necesită autentificare, livrare și comportament de reluare verificate independent, păstrând în același timp contractul MCP pentru solicitări și răspunsuri.
Cozile sale cu capacitate limitată demonstrează schimbul de mesaje și curățarea într-un singur proces. Un adaptor distribuit necesită autentificare, livrare și comportament de reluare verificate independent, păstrând în același timp contractul MCP pentru solicitări și răspunsuri.
Un adaptor distribuit necesită autentificare, livrare și comportament de reluare verificate independent, păstrând în același timp contractul MCP pentru solicitări și răspunsuri.
păstrând în același timp contractul MCP pentru solicitări și răspunsuri.

## Referințe

- [Cerințe privind transportul](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ce urmează

**Anterior:** [ingineria contextului](../mcp-contextengineering/README.md) ·
**Următorul:** [caracteristicile protocolului](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->