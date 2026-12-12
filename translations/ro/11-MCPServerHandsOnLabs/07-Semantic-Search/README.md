# Integrarea căutării semantice

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Furnizorul [și adaptoarele pentru depozitul de cod](../../../../11-MCPServerHandsOnLabs/solution/retail.py) și
[comanda de ingerare](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sunt sursa executabilă pentru această etapă.
Alocați 45–90 de minute, fără a include configurarea și provisionarea în cloud. Parcurgeți
[dezvoltarea de instrumente](../06-Tools/README.md). Ingerarea și căutarea live necesită
baza de date din laboratorul 04 și configurarea opțională a furnizorului din laboratorul 03;
testele adaptorului nu necesită niciunul dintre aceste servicii.

## Obiective de învățare

- Integrați încorporările Azure OpenAI în Microsoft Foundry.
- Folosiți similaritatea cosinus cu pgvector.
- Construiți o căutare de produse în limbaj natural.
- Combinați semnalele de căutare full-text și vectorială.
- Măsurați și optimizați interogările vectoriale.
- Generați recomandări pe baza similarității dintre produse.

## Păstrați compatibilitatea dintre ingerare și regăsire

O încorporare este o reprezentare numerică, nu un identificator de document sau o
permisiune. Comparați vectorii numai dacă au fost generați folosind setări compatibile pentru
model/și implementare, precum și dimensiuni. Acest exemplu solicită 1536 de dimensiuni
și stochează `vector(1536)`. Selectați o implementare care acceptă această solicitare;
nu deduceți compatibilitatea din numele implementării ales de utilizator.

Adaptorul furnizorului aplicației folosește punctul final al resursei, plus
`/openai/v1/embeddings`. Parametrul `model` al solicitării este numele efectiv al implementării.
Obține un token de acces Entra separat pentru furnizor și nu redirecționează
un token MCP. Consultați [ghidul oficial pentru încorporări](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Nu există o alternativă de rezervă cu vectori aleatori sau clasamente inventate. Erorile HTTP sunt
afișate; vectorii malformați, nefiniți, nuli sau cu lungime incorectă sunt respinși.
Testul furnizorului injectat verifică solicitarea trimisă și forma răspunsului,
dar verificarea unei implementări și a unei identități reale necesită un apel live cu
acreditările corespunzătoare.

## Generați vectorii produselor

Finalizați configurarea [bazei de date](../04-Database/README.md) și
[configurarea furnizorului](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Verificați descrierile înainte de a le trimite oricărui furnizor extern. Înregistrările
incluse sunt sintetice; datele reale din catalogul/clienților pot avea cerințe suplimentare privind
rezidența datelor și confidențialitatea.

Furnizați `INGEST_DATABASE_URL` numai procesului de ingerare al operatorului, folosind
conectarea separată cu acces restricționat, care moștenește permisiunile `mcp_ingest` laboratorului 04. Aceasta poate citi
descrierile produselor și poate adăuga sau actualiza încorporări în cadrul politicilor limitate la magazin, dar nu poate
modifica datele despre vânzări sau clienți. Aceasta este separată de conectarea la runtime. Procesul de ingerare
nu primește text arbitrar de la un apelant MCP și nu este expus ca instrument.

Din `solution`, rulați:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Furnizați și `DATABASE_URL` și `ALLOWED_STORES` așa cum este descris în
[configurarea soluției](../solution/README.md#run-against-real-dependencies), precum și
setările furnizorului din laboratorul 03. Programul de ingerare nu afișează un mesaj de succes:
o terminare normală înseamnă că s-a încheiat; dacă eșuează, se afișează o eroare. Ștergeți
DSN-ul de ingerare din terminal după aceea folosind `Remove-Item Env:INGEST_DATABASE_URL`.

Procesul de ingerare limitează fiecare tranzacție la un magazin, apelează furnizorul real în afara
tranzacției, apoi leagă vectorul returnat ca valoare SQL. Nu
menține deschisă o tranzacție în baza de date în timp ce așteaptă o solicitare externă de încorporare.
Rularea din nou actualizează încorporările `(store_id, product_id)` existente.

Laboratorul simplificat folosește o singură implementare configurată și nu utilizează o memorie cache pentru încorporări. Pentru o
migrare de model, reconstruiți corpusul vectorial într-un tabel versionat, cu/index
și comutați interogările atomic; nu combinați vectori vechi și/noi. Cheia unei memorii cache de producție
trebuie să includă locatarul,/clasificarea datelor, versiunea modelului, dimensiunile și
textul normalizat, cu dimensiune limitată, expirare și invalidare.

## Comparați regăsirea semantică și hibridă

Apelați `search_products` printr-o gazdă compatibilă, cum ar fi configurarea opțională pentru
[VS Code](../09-VS-Code/README.md), cu:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Acesta este obiectul de argumente al instrumentului. Instrumentul verifică autorizarea **înainte de**
a apela furnizorul, astfel încât magazinele cărora li se refuză accesul nu consumă nici resurse ale furnizorului, nici
citiri din baza de date. Elementul `client.py` demonstrează `sales_summary` doar;
nu execută această căutare. Dacă nu aveți o gazdă compatibilă, folosiți în schimb testele offline pentru
furnizor și protocol; acestea nu verifică o căutare live.

Modul semantic clasifică după `1 - cosine_distance`. Modul hibrid combină acel scor
cu scorul de căutare full-text din PostgreSQL, folosind ponderile explicite ale exemplului, 0,7 și 0,3.
Aceste scoruri nu sunt probabilități de relevanță calibrate, iar ponderile nu reprezintă
un optim susținut de dovezi. Un departajator determinist bazat pe ID-ul produsului stabilizează
clasamentul pentru scoruri egale.

Interogarea hibridă fixă pune accentul pe claritate și pe evaluarea exactă pentru un set de date mic.
Nu pretinde că asigură regăsirea eficientă a candidaților HNSW. Pentru seturi de date mai mari, comparați
seturile de candidați filtrate după locatar, fuziunea reciprocă a rangurilor și valorile de referință exacte
înainte de a modifica comportamentul regăsirii. Fuziunea reciprocă a rangurilor combină clasamentele
folosind poziția fiecărui element în liste; recall măsoară câte elemente relevante
găsește o căutare. Evaluați recall după filtrarea prin RLS.

## Recomandați produse asociate

`recommend_products(store_id, product_id, limit)` citește vectorul produsului de referință
în același context de magazin, caută produse similare și exclude produsul de referință.
Un ID de produs dintr-un alt magazin nu ocolește RLS sau verificarea magazinului din
aplicație. Lipsa încorporărilor produce erori explicite.

Căutarea returnează ID-urile, numele și descrierile produselor sursă, precum și similaritatea. O gazdă
poate folosi aceste informații drept context pentru generarea augmentată prin regăsire, cu citări
și separarea instrucțiunilor de/date. Acest exemplu nu inventează o implementare a unui model de chat
și nu trimite pe ascuns rezultatele căutării către un al doilea furnizor.

## Exersați

Pregătiți un set mic de relevanță: textul interogării, magazinul autorizat, produsele așteptate
și elementele intenționat irelevante. Comparați recall-ul semantic și hibrid la o
limită fixă, precum și latența și costul furnizorului. Includeți rezultate goale și un magazin fără
vectori. Nu pretindeți niciodată că aceste măsurători provin din răspunsuri simulate ale furnizorului.

Rulați mai întâi testele adaptorului furnizorului din `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testele ar trebui să se încheie fără eșecuri; folosesc un furnizor injectat.
După ingerarea live, verificați numărul vectorilor și/dimensiunile per magazin și efectuați căutarea
folosind rolul runtime. Păstrați modelul efectiv,/implementarea,/versiunea și datele
împreună cu măsurătorile.

Verificați-vă înțelegerea: dacă încorporările furnizorului eșuează, căutarea returnează o
eroare, nu rezultate fabricate. O comparație live a relevanței necesită
vectori reali generați cu setări compatibile pentru model și dimensiuni.

## Ce ați învățat

O regăsire utilă necesită vectori compatibili, izolarea locatarilor și măsurarea
relevanței. [Anterior: dezvoltarea de instrumente](../06-Tools/README.md) |
[Următorul: testare și depanare](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->