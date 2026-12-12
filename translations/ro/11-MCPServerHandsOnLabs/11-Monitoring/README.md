# Monitorizare și observabilitate

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Începeți cu telemetria emisă deja de
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) și [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Alocați 45–90 de minute, fără a include configurarea și furnizarea resurselor. Parcurgeți
[testarea](../08-Testing/README.md); exercițiul opțional în cloud necesită și
o resursă Azure Monitor aprobată și un exportator configurat separat.

## Obiective de învățare

- Planificați integrarea cu Application Insights.
- Proiectați jurnale structurate, care respectă confidențialitatea.
- Colectați indicatori de performanță relevanți.
- Configurați alerte utile.
- Creați tablouri de bord operaționale.
- Stabiliți proceduri de depanare a incidentelor.

## Observați fluxul local implementat

Învelișul operației instrumentului măsoară timpul scurs folosind un ceas monoton și
înregistrează în jurnal un nume stabil al instrumentului, împreună cu durata, în stderr. Eșecurile așteptate sunt înregistrate ca eșecuri de
tip; adaptoarele pentru baze de date/și furnizori redactează detaliile private din răspuns înainte ca acestea să ajungă în
eroarea afișată instrumentului. Procesul nu afișează niciodată mesaje de diagnostic pe canalul stdout al MCP
.

`tool_finished` înseamnă că operația s-a încheiat, **nu** că a reușit. Corelați
cu `tool_failed` și rezultatul instrumentului; nu folosiți numărul evenimentelor finalizate
ca indicator de succes. Un exportator de producție ar trebui să înregistreze o etichetă de rezultat explicită și cu valori limitate, precum și corelarea cererii, într-un singur eveniment
de tip/span.

Instrumentul de raportare scrie, de asemenea, numărul de rânduri anonimizat (`sales_summary row_count=N`)
în stderr, folosind același jurnalizator pentru operatori. Nu trimite notificări de jurnalizare prin protocol,
deoarece funcționalitatea de jurnalizare MCP este perimată în 2026-07-28.
O cerere care furnizează cheia de metadate `io.modelcontextprotocol/logLevel` metadata
tot nu primește niciuna, iar jurnalizarea pentru operatori nu se modifică și nu se stabilește nicio stare persistentă de jurnalizare
.

Rulați testul protocolului pentru a observa acest comportament. Acesta capturează stderr al serverului
și verifică dacă stdout conține numai JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Acestea sunt semnale operaționale, nu un depozit durabil de evenimente, potrivit pentru audit, și nici
o dovadă independentă a autorizării. Nu includeți niciodată în telemetrie valori SQL, solicitări brute,
vectori, tokenuri, șiruri de conexiune la baze de date (DSN), date despre clienți sau rezultate sensibile ale instrumentelor.

## Adăugați Application Insights ca exercițiu explicit

Un **exportator** trimite telemetrie de la o aplicație către un serviciu de observabilitate.
Application Insights este serviciul Azure folosit pentru acest exercițiu opțional.
O **histogramă** grupează măsurătorile în intervale, ajutând la vizualizarea distribuției acestora.

Pentru un mediu Azure aprobat, urmați instrucțiunile actuale pentru
[OpenTelemetry Python în Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Alegeți și fixați versiunea unei distribuții Azure Monitor compatibile, într-o modificare separată a dependențelor, supusă revizuirii, apoi configurați-o o singură dată la pornirea procesului. Această aplicație locală
nu instalează un exportator în cloud și nu pretinde că a transmis telemetrie.
locală

1. Identificați resursa Application Insights aprobată și politica de/acces
   și păstrare a datelor. Furnizați configurația exportatorului prin setări protejate ale procesului.
1. Instrumentați intrarea și ieșirea instrumentului/achiziția unei conexiuni din pool, execuția SQL și apelurile către furnizor
   cu spanuri părinte și/copil. Nu înregistrați instrucțiuni de bază de date sau corpuri de cereri
   care conțin valori sensibile.
1. Asociați evenimentele locale de rezultat/și durată cu contoare și histograme cu etichete limitate pentru
   instrument,/stare. Nu includeți identificatorii magazinului,/clienților sau/produselor în etichetele indicatorilor.
1. Verificați propagarea contextului pentru cereri concurente și anulări; niciun context de utilizator
   sau de locatar nu ar trebui să rămână atașat unei conexiuni reutilizate ori unei sarcini din/pool.
1. Generați un succes sintetic, un magazin cu acces refuzat, o expirare a timpului de așteptare și un eșec al furnizorului.
   Confirmați recepționarea, redactarea, eșantionarea și comportamentul la/închiderea și golirea bufferului.

Acest exercițiu presupune instalarea și configurarea unui exportator și confirmarea faptului
că Application Insights primește evenimentele. Folosiți API-urile actuale ale exportatorului
SDK-ului/instalat, în loc să copiați o instrumentare speculativă.

## Alegeți indicatori care răspund la întrebări operaționale

| Întrebare | Semnal | Verificare înainte de alertare |
| --- | --- | --- |
| Primesc utilizatorii rapoarte? | Apeluri după instrument/rezultat și rata erorilor | Numărul minim de cereri și absența telemetriei |
| Este baza de date suprasolicitată? | Așteptarea pentru conexiune din pool și durata comenzilor | Numărul de replici, limita maximă a pool-ului și limita conexiunilor la baza de date |
| Încetinește căutarea? | Latența furnizorului/Erori 429 și durata interogărilor | Cotă, dimensiunea corpusului de vectori și planul indexului |
| Este testată o limită de securitate? | Evenimente de refuz al accesului la magazin/token/și origine | Corelare și rezultate fals pozitive, fără expunerea secretelor |
| A regresat o versiune lansată? | Latență/compararea erorilor după revizie | Volum de cereri similar, interval de timp și dimensiune a eșantionului |

Un tablou de bord ar trebui să afișeze volumul cererilor, erorile, percentilele latenței, așteptarea
pentru conexiuni la baza de date, limitarea traficului de către furnizor și revizia implementată. Deosebiți lipsa activității
de absența telemetriei. Folosiți valori de referință măsurate și obiective la nivel de serviciu,
nu procente inventate pentru/pragurile de latență, preluate dintr-un exemplu.

## Creați o procedură operațională utilă

Pentru fiecare alertă, indicați serviciul afectat, severitatea, responsabilul, interogarea de triaj,
măsura de remediere sigură, calea de escaladare și verificarea recuperării.

Pentru erori frecvente ale instrumentelor, comparați rezultatele instrumentelor cu eșecurile pool-ului/și ale furnizorilor.
Pentru răspunsuri lente, separați timpul de obținere a conexiunii din pool, timpul bazei de date, timpul de generare a încorporărilor
și timpul gazdei/sau al gateway-ului. În cazul unei probleme de izolare, restricționați accesul prin procesul
aprobat și păstrați dovezi anonimizate; nu dezactivați niciodată RLS pentru a restabili
disponibilitatea.

Un eșec al exportatorului nu trebuie să pară în mod înșelător o perioadă fără activitate, dar cu funcționare normală. Monitorizați
exportul/și eșecurile de golire a bufferului în mod independent și definiți o politică limitată de/eliminare a evenimentelor.
Acreditările pentru audit și monitorizare trebuie să respecte principiul privilegiului minim, iar păstrarea datelor trebuie să fie limitată.

## Exercițiu

Capturați un raport local reușit, un magazin cu acces refuzat și un eșec al unei dependențe
fără a înregistra argumente private. Schițați un tablou de bord și o regulă de alertare pe baza
acestor câmpuri de eveniment. Pentru exercițiul în cloud, observați aceleași cazuri sintetice
în resursa vizată.

Verificați dacă ați înțeles: `tool_finished` include atât operațiile reușite, cât și pe cele eșuate
. Nu poate servi, de unul singur, drept contor al succeselor.

## Ce ați învățat

Telemetria este utilă când păstrează delimitarea cererilor, confidențialitatea și semnificația
rezultatelor. [Anterior: implementare](../10-Deployment/README.md) |
[Următorul: bune practici](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->