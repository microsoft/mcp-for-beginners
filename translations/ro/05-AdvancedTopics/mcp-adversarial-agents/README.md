# Raționament adversarial multi-agent cu MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17**, `mcp` **2.3.0**, și `openai` **3.44.0**, fixate în
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără configurare, descărcări,
și provisionarea serviciilor cloud. Finalizați [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Aici, adversarial înseamnă că agenții iau în considerare în mod deliberat argumente opuse;
acest lucru nu le dă permisiunea de a ocoli măsurile de protecție ale instrumentelor.
Un reper de bază este o abordare de comparație, cum ar fi răspunsul la aceleași întrebări
cu un singur agent, față de care evaluați dezbaterea.

## Obiective de învățare

- Atribuiți roluri de raționament opuse unor agenți independenți, folosind dovezi MCP comune.
- Păstrați proveniența, menținând separat istoricul conversației fiecărui agent.
- Adăugați un pas de evaluare cu limite, care raportează incertitudinea.
- Deosebiți acordul din dezbatere de corectitudine și aplicați centralizat politica instrumentelor.

## Explorați exemplul

Funcția [de dezbatere](../../../../05-AdvancedTopics/samples/debate.py) utilizează SDK-ul curent al furnizorului și un
server MCP oficial `Client`. Preia aceleași dovezi doar pentru citire prin
`route_query`, apoi le trimite la două apeluri Responses independente:

| Rol | Instrucțiune |
| --- | --- |
| Pentru | Susțineți afirmația, citând sursa și incertitudinea |
| Împotrivă | Argumentați împotriva afirmației folosind aceleași dovezi |
| Evaluator | Comparați ambele argumente cu dovezile; acordul nu este o dovadă |

`asyncio.TaskGroup` limitează cele două sarcini paralele de argumentare și anulează
sarcina-soră dacă una eșuează. Un al treilea apel separat către furnizor evaluează rezultatele.
Fiecare argument are o limită de 400 de tokenuri pentru ieșire; evaluatorul, de 500.
Nu există generare recursivă de agenți sau buclă de dezbatere nelimitată.

Dovezile provin din fixture-ul sintetic explicit din
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Nu este prezentat drept
vreme actuală sau drept substitut în cazul unei defecțiuni a furnizorului. Pentru un exercițiu de cercetare
în timp real, înlocuiți-l intenționat cu
[serverul de căutare testat](../web-search-mcp/README.md), păstrând URL-urile și datele.

## Rulați și testați

Din `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Testul apelează `debate` cu un client MCP modern real și un furnizor simulat. Verifică dovezile comune, rolurile opuse, apelurile distincte,
intrarea evaluatorului, limitele de ieșire și gestionarea erorilor. Puntea
oferă tiparul de
[puntea Foundry](../mcp-foundry-agent-integration/README.md) implementare și acreditări pentru o aplicație gazdă în timp real.
Pentru a invoca dezbaterea de la acea gazdă, furnizați clientul furnizorului configurat,

numele implementării și o afirmație cu limite.
`Client(..., mode="2026-07-28")`, numele implementării și o afirmație cu limite.
Păstrați acreditările furnizorului în afara prompturilor și argumentelor instrumentelor.
Testele locale nu verifică dezbateri live cu modele și nici nu stabilesc îmbunătățiri ale calității
sau comportamentul facturării cloud. Evaluarea acestora necesită acreditări
și un set de date de evaluare.

## Limite și siguranță

Doi agenți pot împărtăși aceeași premisă falsă. Un evaluator poate prefera exprimarea fluentă
în locul dovezilor. Evaluați tiparul în raport cu o configurație de bază cu un singur agent folosind
întrebări cu răspuns cunoscut, verificări ale citărilor și evaluare umană. Măsurați și
latența și costul suplimentar, precum și rata erorilor.

Accesul la instrumente rămâne o decizie de politică a gazdei/serverului. Rolurile opuse nu acordă
permisiunea de a executa cod, de a naviga prin resurse private sau de a ocoli aprobările.
Acest exemplu nu expune în mod intenționat niciun instrument arbitrar de execuție a codului.
Textul recuperat rămâne date care nu sunt de încredere, chiar și atunci când ambii agenți îl citează.

MCP nu are o sesiune de protocol care să partajeze implicit istoricul agenților. Această
funcție trimite un pachet explicit de dovezi către apeluri separate către furnizor.
Dacă păstrați artefactele dezbaterii, asociați identificatorii cu principalul autentificat,
limitați perioada de păstrare și reautorizați citirile.

## Exercițiu

Creați un set mic de evaluare care să conțină afirmații ambigue și false. Comparați rezultatele
pentru un singur agent, dezbatere și evaluare umană. Adăugați un caz de eșec al furnizorului
și confirmați că aplicația raportează eșecul în loc să inventeze un
argument sau să declare consens.

## Verificare și recapitulare

Dacă ambii agenți sunt de acord, este dovedită afirmația? Nu. Ei pot împărtăși o premisă falsă
sau dovezi înșelătoare. Verificați independent sursele și comparați dezbaterea
cu un reper de bază; gazda aplică în continuare aceleași permisiuni pentru instrumente.

## Ce urmează

**Anterior:** [funcționalități de protocol](../mcp-protocol-features/README.md) ·
**Următorul:** reveniți la [indexul subiectelor avansate](../README.md) pentru a alege un alt subiect.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->