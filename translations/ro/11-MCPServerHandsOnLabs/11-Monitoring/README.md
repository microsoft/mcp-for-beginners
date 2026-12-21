# Monitorizare și observabilitate

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Începeți cu telemetria deja emisă de
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) și [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Alocați 45–90 de minute, fără a include configurarea și aprovizionarea. Finalizați
[testarea](../08-Testing/README.md); exercițiul opțional în cloud necesită și
o resursă Azure Monitor aprobată și un exportator configurat separat.

## Obiective de învățare

- Planificați integrarea cu Application Insights.
- Concepeți jurnale structurate, care respectă confidențialitatea.
- Colectați indicatori de performanță relevanți.
- Configurați alerte utile.
- Construiți tablouri de bord operaționale.
- Stabiliți proceduri de depanare a incidentelor.

## Observați fluxul local implementat

Învelișul operațiunii instrumentului măsoară timpul scurs folosind un ceas monoton și
înregistrează pe stderr un nume stabil al instrumentului, împreună cu durata. Erorile
așteptate înregistrează un/tip; adaptoarele furnizorilor bazei de date redactează detaliile private ale răspunsului din
eroarea afișată instrumentului. Procesul nu afișează niciodată diagnostice pe canalul stdout al MCP
.

`tool_finished` înseamnă că operațiunea s-a încheiat, **nu** că a reușit. Corelați
cu `tool_failed` și rezultatul instrumentului; nu folosiți numărul evenimentelor încheiate
ca indicator de succes. Un exportator de producție ar trebui să înregistreze o etichetă de rezultat explicită, cu valori limitate, și corelarea solicitării într-un singur eveniment
și interval./span.

Instrumentul de raportare scrie, de asemenea, un număr de rânduri igienizat (`sales_summary row_count=N`)
pe stderr, prin același jurnalizator operațional. Nu trimite notificări de jurnalizare prin protocol,
deoarece funcționalitatea de jurnalizare MCP este depreciată în 2026-07-28.
O solicitare care furnizează cheia `io.modelcontextprotocol/logLevel` de metadate
tot nu primește nimic, iar jurnalizarea operațională nu se modifică și nu se stabilește nicio stare persistentă de jurnalizare.
persistente de jurnalizare.

Rulați testul de wire pentru a observa acest comportament. Acesta capturează stderr-ul serverului
și verifică dacă stdout conține doar JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Acestea sunt semnale operaționale, nu un depozit durabil de evenimente, de nivel de audit, și nici
o dovadă independentă a autorizării. Nu includeți niciodată în telemetrie valori SQL, solicitări brute,
vectori, tokenuri, șiruri de conexiune la bază de date (DSN), date despre clienți sau rezultate sensibile ale instrumentelor.

## Adăugați Application Insights ca exercițiu explicit

Un **exportator** trimite telemetrie dintr-o aplicație către un serviciu de observabilitate.
Application Insights este serviciul Azure folosit pentru acest exercițiu opțional.
Un **histogramă** grupează măsurătorile în intervale, ajutând la vizualizarea distribuției lor.

Pentru un mediu Azure aprobat, urmați ghidul actual
[Azure Monitor OpenTelemetry pentru Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Alegeți și fixați o distribuție Azure Monitor compatibilă într-o modificare separată a dependențelor, supusă revizuirii,
apoi configurați-o o singură dată la pornirea procesului. Această aplicație locală
nu instalează un exportator cloud și nu pretinde că a transmis telemetrie.

1. Identificați resursa Application Insights aprobată și politica de păstrare și/acces
   a datelor. Furnizați configurația exportatorului prin setări de proces protejate.
1. Instrumentați intrarea și ieșirea din instrument,/achiziția unei conexiuni din pool, execuția SQL și apelurile către furnizor
   cu intervale părinte și/copil. Nu înregistrați instrucțiuni SQL sau corpuri de solicitare
   care conțin valori sensibile.
1. Asociați evenimentele locale de rezultat și/durată cu contoare și histograme având etichete cu valori limitate pentru
   instrument,/stare. Nu includeți în etichetele indicatorilor identificatori de magazin,/client sau/produs.
1. Verificați propagarea contextului pentru solicitări concurente și anulări; nu trebuie să rămână niciun context de utilizator
   sau de locatar atașat unei conexiuni reutilizate ori unei sarcini/.
1. Generați sintetic un succes, un magazin cu acces refuzat, un timeout și o eroare a furnizorului.
   Confirmați recepția, redactarea, eșantionarea și comportamentul de/golire la oprire.

Acest exercițiu vă cere să instalați și să configurați un exportator și să confirmați
că Application Insights primește evenimentele. Folosiți API-urile actuale ale
SDK-ului/exportatorului instalat, în loc să copiați instrumentări speculative.

## Alegeți indicatori care răspund întrebărilor operaționale

| Întrebare | Semnal | Verificări înainte de alertare |
| --- | --- | --- |
| Primesc utilizatorii rapoarte? | Apeluri după instrument/rezultat și rata erorilor | Numărul minim de solicitări și lipsa telemetriei |
| Este baza de date suprasolicitată? | Așteptarea în pool și durata comenzilor | Numărul de replici, limita maximă a pool-ului și limita conexiunilor la baza de date |
| Încetinește căutarea? | Latența furnizorului/Erorile 429 și durata interogărilor | Cota, dimensiunea corpusului de vectori și planul indexului |
| Este investigată o limită de securitate? | Magazin cu acces refuzat/token/evenimente de origine | Corelare și rezultate fals pozitive, fără a expune secrete |
| A cauzat o regresie o versiune lansată? | Latență/comparație a erorilor după revizie | Un profil similar al solicitărilor, aceeași fereastră și aceeași dimensiune a eșantionului |

Un tablou de bord ar trebui să afișeze volumul solicitărilor, erorile, percentilele latenței, timpul de
așteptare în baza de date, limitarea furnizorului și revizia implementată. Diferențiați activitatea zero
de lipsa telemetriei. Folosiți valori de referință măsurate și obiective de nivel al serviciului,
nu praguri procentuale inventate pentru/latență, copiate dintr-un exemplu.

## Creați un ghid de intervenție util

Pentru fiecare alertă, înregistrați serviciul afectat, gravitatea, responsabilul, interogarea de triere,
măsura de atenuare sigură, calea de escaladare și verificarea recuperării.

Pentru erori sporite ale instrumentelor, comparați rezultatele instrumentelor cu eșecurile din pool și ale/furnizorului.
Pentru răspunsuri lente, separați timpul de achiziție din pool, timpul bazei de date, timpul de încorporare,
și timpul gazdei,/precum și timpul gateway-ului. În cazul unei probleme de izolare, restricționați accesul prin procesul
aprobat și păstrați dovezi igienizate; nu dezactivați niciodată RLS pentru a restabili
disponibilitatea.

O eroare a exportatorului nu trebuie să pară în mod înșelător o lipsă sănătoasă de activitate. Monitorizați
exportul și/erorile de golire separat și definiți o politică limitată de/eliminare a datelor.
Acreditările de audit și monitorizare trebuie să respecte principiul privilegiului minim și să aibă o perioadă limitată de păstrare.

## Exercițiu

Capturați un raport local reușit, un magazin cu acces refuzat și o eroare de dependență
fără a înregistra argumente private. Schițați un tablou de bord și o regulă de alertare pe baza
acestor câmpuri de eveniment. Pentru exercițiul cloud, observați aceleași cazuri sintetice
în resursa prevăzută.

Verificați-vă înțelegerea: `tool_finished` include atât operațiunile reușite, cât și pe cele eșuate
. Nu poate servi, de unul singur, drept contor al succeselor.

## Ce ați învățat

Telemetria este utilă atunci când păstrează limitele solicitărilor, confidențialitatea și semnificația
rezultatelor. [Anterior: implementare](../10-Deployment/README.md) |
[Următorul: bune practici](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->