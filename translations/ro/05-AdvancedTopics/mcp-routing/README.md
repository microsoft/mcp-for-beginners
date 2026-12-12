# Rutarea solicitărilor către instrumentele MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17** și `mcp` **2.3.0** din fișierul
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și configurarea serviciilor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul local de testare](../README.md#run-and-validate).
Rutarea alege destinația care gestionează o solicitare.
Controlul presiunii reduce ritmul sau respinge activitățile noi când un serviciu își atinge capacitatea.
O operație idempotentă poate fi repetată fără a produce un efect suplimentar.

## Obiective de învățare

- Implementați rutarea bazată pe conținut către servicii cunoscute.
- Distingeți rutarea la nivelul aplicației de rutarea după numele metodei/HTTP.
- Planificați echilibrarea încărcării folosind termene-limită, verificări de stare și controlul presiunii.
- Aplicați autorizarea înainte de a selecta un backend.

## Rulați exemplul

Serverul [avansat](../../../../05-AdvancedTopics/samples/advanced_server.py) expune instrumentul
`route_query` prin SDK-ul oficial MCP. Enum-ul pentru subiect selectează
unul dintre două backenduri cunoscute, `weather` sau `security`, și returnează atât text, cât și
un identificator al sursei. Destinațiile nesuportate nu trec validarea schemei.

Din `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Clientul afișează descoperirea protocolului și documentele fixture; nu
apelează `route_query`. Testul apelează instrumentul respectiv cu `security` și verifică dacă
câmpul `source` rezultatului este `security`; verifică și dacă un URL arbitrar este
respins. Așteptați rezumatul testelor reușite/și eșuate ale pytest. Dacă `mcp` nu poate fi importat,
activați mediul în [configurarea modulului](../README.md#run-and-validate).

Puntea [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
arată un model care selectează acest instrument, cu o listă explicită de permisiuni și aprobare
înainte ca gazda să efectueze apelul. Modelul nu poate furniza un URL de destinație arbitrar
și nici nu poate modifica instrumentele permise.

## Straturile de rutare

| Strat | Responsabilitate |
| --- | --- |
| Transport HTTP MCP | Potrivește `Mcp-Method`/`Mcp-Name` cu operația |
| Politica aplicației | Verifică identitatea, permisiunile, intrările și destinațiile |
| Router de conținut | Selectează un backend eligibil pentru subiectul solicitat |
| Echilibrator de încărcare | Alege o replică sănătoasă din backendul autorizat |
| Clientul furnizorului | Limitează solicitările; folosește acreditări specifice serviciului |

Antetele de rutare nu sunt afirmații de identitate. Nu folosiți antete generate de model
pentru a ocoli politica. Un subiect sau un nume de document selectează contextul, nu privilegiile.

## Scalați decizia în siguranță

Folosiți reguli explicite de rutare înainte de a introduce un clasificator bazat pe model.
Măsurați rata de eroare, latența și costul clasificatorului în raport cu solicitările etichetate. Dacă un
clasificator nu poate alege cu suficientă încredere, returnați o solicitare explicită nesuportată
sau cereți clarificări printr-o
[solicitare cu mai multe schimburi (MRTR)](../mcp-protocol-features/README.md). Într-o
MRTR, serverul solicită informații, iar clientul reîncearcă folosind răspunsul.
Nu trimiteți în mod tacit date sensibile unui alt furnizor.

Într-un backend autorizat, folosiți adâncimea măsurată a cozii, latența și starea de sănătate
pentru echilibrare. Limitați concurența și reîncercările; o invocare a unui instrument cu efecte externe
necesită idempotență înainte de comutarea în caz de defecțiune. Întrerupătoarele de circuit trebuie să raporteze
serviciul indisponibil, nu să returneze rezultate inventate.

MCP nu mai oferă o sesiune de protocol pentru afinitate. Stocați starea necesară
între apeluri într-un backend partajat autorizat și transmiteți un
[handle generat de server](../mcp-root-contexts/README.md). Descoperirea și cataloagele de instrumente
nu trebuie să varieze în funcție de conexiune.

## Exercițiu

Adăugați un al treilea subiect pe lista de permisiuni, apoi testați ruta acestuia și respingerea unui
URL arbitrar. Proiectați un backend cu două replici și definiți-i termenul-limită,
limita de concurență, politica de stare de sănătate și regulile de reîncercare. Exemplul local nu
măsoară încărcarea și nu testează comutarea distribuită în caz de defecțiune; testați aceste aspecte în
implementarea dvs. înainte de a vă baza pe ele.

## Verificare și recapitulare

Poate un model să selecteze un URL arbitrar de backend în acest exemplu? Nu. Instrumentul
acceptă numai subiectele `weather` și `security` . Rutarea selectează o
destinație după verificările politicii; alegerea rutei în sine nu reprezintă autorizare.

## Ce urmează

**Anterior:** [context explicit](../mcp-root-contexts/README.md) ·
**Următorul:** [apelarea directă a unui model](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->