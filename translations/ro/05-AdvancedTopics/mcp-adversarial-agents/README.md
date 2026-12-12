# Raționament adversarial multi-agent cu MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilizați Python **3.13.17**, `mcp` **2.3.0**, și `openai` **3.44.0**, fixate în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără configurare inițială, descărcări
și configurarea serviciilor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Aici, „adversarial” înseamnă că agenții iau în considerare în mod deliberat argumente opuse;
nu le permite să ocolească măsurile de protecție ale instrumentelor.
O abordare de referință este o metodă de comparație, cum ar fi răspunsul la aceleași întrebări
cu un singur agent, cu care evaluați dezbaterea.

## Obiective de învățare

- Atribuiți agenților independenți roluri de raționament opuse, folosind dovezi MCP comune.
- Păstrați proveniența, menținând separat istoricul conversației fiecărui agent.
- Adăugați o etapă de evaluare cu limite definite, care raportează incertitudinea.
- Deosebiți acordul din dezbatere de corectitudine și aplicați centralizat politica privind instrumentele.

## Explorați exemplul

Funcția [de dezbatere](../../../../05-AdvancedTopics/samples/debate.py) utilizează SDK-ul actual al furnizorului și un
MCP oficial `Client`. Preia aceleași dovezi doar în citire prin intermediul
`route_query`, apoi le transmite către două apeluri independente Responses:

| Rol | Instrucțiune |
| --- | --- |
| Pentru | Argumentați în favoarea afirmației, citând sursa și incertitudinea |
| Împotrivă | Argumentați împotriva afirmației folosind aceleași dovezi |
| Evaluator | Comparați ambele argumente cu dovezile; acordul nu este o dovadă |

`asyncio.TaskGroup` limitează cele două sarcini paralele de argumentare și anulează
sarcina asociată dacă una eșuează. Un al treilea apel separat către furnizor evaluează rezultatele.
Fiecare argument are o limită de 400 de tokenuri pentru ieșire; evaluatorul are o limită de 500 de tokenuri.
Nu există lansări recursive de agenți sau bucle de dezbatere fără limite.

Dovezile provin din datele sintetice explicite din
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Acestea nu sunt prezentate ca
date meteo în timp real și nici ca înlocuitor în cazul unei erori a furnizorului. Pentru un exercițiu de cercetare în timp real,
înlocuiți-le în mod deliberat cu
[serverul de căutare testat](../web-search-mcp/README.md), păstrând URL-urile și datele.

## Rulare și testare

Din `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Testul apelează `debate` cu un client MCP modern real și un furnizor
simulat. Verifică dovezile comune, rolurile opuse, apelurile distincte,
intrarea evaluatorului, limitele de ieșire și gestionarea erorilor. Puntea
[Foundry](../mcp-foundry-agent-integration/README.md) oferă modelul pentru
implementare și gestionarea acreditărilor pentru o aplicație gazdă în timp real.

Pentru a apela funcția de dezbatere din acea gazdă, furnizați clientul de furnizor configurat,
`Client(..., mode="2026-07-28")`numele implementării și o afirmație cu limite definite.
Păstrați acreditările furnizorului în afara prompturilor și argumentelor instrumentelor.
Testele locale nu verifică dezbateri cu modele în timp real și nu demonstrează îmbunătățiri ale calității
sau comportamentul facturării în cloud. Evaluarea acestora necesită acreditări
și un set de date pentru evaluare.

## Limite și siguranță

Doi agenți pot porni de la aceeași premisă falsă. Un evaluator poate prefera proza fluentă
în locul dovezilor. Evaluați abordarea comparând-o cu o abordare de referință cu un singur agent, folosind
întrebări cu răspunsuri cunoscute, verificarea citărilor și evaluarea umană. Măsurați și
latența și costul suplimentar, precum și rata erorilor.

Accesul la instrumente rămâne o decizie privind politica serverului/gazdă. Rolurile opuse nu acordă
permisiunea de a executa cod, de a naviga prin resurse private sau de a ocoli aprobările.
Acest exemplu nu expune în mod intenționat niciun instrument arbitrar de executare a codului.
Textul preluat rămâne date care nu sunt de încredere, chiar și atunci când ambii agenți îl citează.

MCP nu are o sesiune de protocol care să partajeze implicit istoricul agenților. Această
funcție trimite un pachet explicit de dovezi către apeluri separate ale furnizorului.
Dacă păstrați artefactele dezbaterii, asociați identificatorii cu identitatea principalului autentificat,
limitați perioada de păstrare și reautorizați citirile.

## Exercițiu

Creați un set mic de evaluare care să conțină afirmații ambigue și false. Comparați rezultatele
pentru abordarea cu un singur agent, dezbatere și evaluare umană. Adăugați un caz de eroare a furnizorului
și confirmați că aplicația raportează eroarea în loc să fabrice un
argument sau să declare un consens.

## Verificare și recapitulare

Dacă ambii agenți sunt de acord, este dovedită afirmația? Nu. Ei pot porni de la aceeași premisă falsă
sau se pot baza pe dovezi înșelătoare. Verificați sursele în mod independent și comparați dezbaterea
cu o abordare de referință; gazda aplică în continuare aceleași permisiuni pentru instrumente.

## Ce urmează

**Anterior:** [funcții de protocol](../mcp-protocol-features/README.md) ·
**Următorul:** reveniți la [indexul subiectelor avansate](../README.md) pentru a alege un alt subiect.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->