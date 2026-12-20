# Rutarea solicitărilor către instrumente MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Python **3.13.17** și `mcp` **2.3.0** din modulul
[cerințe](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără a include configurarea, descărcările
și pregătirea resurselor cloud. Parcurgeți [Modulul 09](../../09-CaseStudy/README.md)
și pregătiți [mediul de testare local](../README.md#run-and-validate).
Rutarea alege destinația care gestionează o solicitare.
Controlul fluxului încetinește sau respinge lucrările noi atunci când un serviciu își atinge capacitatea.
O operație idempotentă poate fi repetată fără a produce un efect suplimentar.

## Obiective de învățare

- Implementați rutarea bazată pe conținut către servicii cunoscute.
- Deosebiți rutarea la nivelul aplicației de rutarea după numele metodei/HTTP.
- Planificați echilibrarea încărcării folosind termene-limită, verificări de stare și controlul fluxului.
- Aplicați autorizarea înainte de a selecta un serviciu backend.

## Rulați exemplul

Serverul [avansat](../../../../05-AdvancedTopics/samples/advanced_server.py) expune instrumentul
`route_query` prin SDK-ul MCP oficial. Enum-ul de subiecte selectează
unul dintre cele două servicii backend cunoscute, `weather` sau `security`, și returnează atât text, cât și
un identificator al sursei. Destinațiile nesuportate nu trec validarea schemei.

Din `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Clientul afișează descoperirea protocolului și documentele fictive; nu
apelează `route_query`. Testul apelează acel instrument cu `security` și verifică dacă
câmpul `source` este `security`; verifică, de asemenea, dacă un URL arbitrar este
respins. Așteptați rezumatul pytest cu rezultatele de succes și/eșec. Dacă `mcp` nu poate fi importat,
activați mediul în [configurarea modulului](../README.md#run-and-validate).

Puntea [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
arată un model care selectează acest instrument, cu o listă de permisiuni explicite și aprobare
înainte ca gazda să efectueze apelul. Modelul nu poate furniza un URL de destinație arbitrar
și nici nu poate schimba instrumentele permise.

## Straturile de rutare

| Strat | Responsabilitate |
| --- | --- |
| Transport HTTP MCP | Potrivește `Mcp-Method`/`Mcp-Name` cu operația |
| Politica aplicației | Verifică identitatea, permisiunile, intrările și destinațiile |
| Router de conținut | Selectează un serviciu backend eligibil pentru subiectul solicitat |
| Echilibror de încărcare | Alege o replică sănătoasă din cadrul serviciului backend autorizat |
| Clientul furnizorului | Limitează solicitările; folosește acreditări specifice serviciului |

Antetele de rutare nu sunt afirmații privind identitatea. Nu le folosiți pe cele generate de model
pentru a ocoli politica. Un subiect sau nume de document selectează contextul, nu privilegiile.

## Scalați decizia în siguranță

Folosiți reguli explicite de rutare înainte de a introduce un clasificator bazat pe model.
Măsurați erorile, latența și costul clasificatorului folosind interogări etichetate. Dacă un
clasificator nu poate alege cu suficientă încredere, returnați o solicitare explicită nesuportată
sau cereți clarificări printr-o
[solicitare cu mai multe runde de schimb (MRTR)](../mcp-protocol-features/README.md). Într-o
MRTR, serverul solicită informații, iar clientul reîncearcă folosind răspunsul.
Nu trimiteți pe ascuns date sensibile către un alt furnizor.

În cadrul unui serviciu backend autorizat, folosiți adâncimea măsurată a cozii, latența și starea de sănătate
pentru echilibrarea încărcării. Limitați concurența și reîncercările; o invocare a unui instrument cu efecte externe
necesită idempotență înainte de comutarea în caz de defecțiune. Întrerupătoarele de circuit trebuie să raporteze
serviciul indisponibil, nu să returneze rezultate inventate.

MCP nu mai furnizează o sesiune de protocol pentru afinitate. Plasați starea necesară între apeluri
într-un serviciu backend partajat autorizat și transmiteți un
[identificator emis de server](../mcp-root-contexts/README.md). Cataloagele de descoperire și de instrumente
nu trebuie să varieze în funcție de conexiune.

## Exercițiu

Adăugați un al treilea subiect permis, apoi testați ruta aferentă și respingerea unui
URL arbitrar. Proiectați un serviciu backend cu două replici și specificați-i termenul-limită,
limita de concurență, politica de stare de sănătate și regulile de reîncercare. Exemplul local nu
măsoară încărcarea și nu testează comutarea distribuită în caz de defecțiune; testați aceste aspecte în
mediul implementat înainte de a vă baza pe ele.

## Verificare și recapitulare

Poate un model să selecteze un URL arbitrar pentru un serviciu backend în acest exemplu? Nu. Instrumentul
acceptă numai subiectele `weather` și `security` . Rutarea alege o
destinație după verificările politicii; alegerea rutei în sine nu reprezintă autorizare.

## Ce urmează

**Anterior:** [context explicit](../mcp-root-contexts/README.md) ·
**Următorul:** [apelarea directă a unui model](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->