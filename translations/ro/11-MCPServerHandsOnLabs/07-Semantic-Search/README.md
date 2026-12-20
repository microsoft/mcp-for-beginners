# Integrarea căutării semantice

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Adaptoarele [pentru furnizori și depozite](../../../../11-MCPServerHandsOnLabs/solution/retail.py) și
[comanda de ingestie](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sunt sursa executabilă pentru această etapă.
Alocați 45–90 de minute, fără a include configurarea și furnizarea resurselor cloud. Finalizați
[dezvoltarea instrumentelor](../06-Tools/README.md). Ingestia și căutarea live necesită
baza de date din laboratorul 04 și configurația opțională a furnizorului din laboratorul 03;
testele adaptoarelor nu necesită niciunul dintre aceste servicii.

## Obiective de învățare

- Integrați înglobările Azure OpenAI în Microsoft Foundry.
- Folosiți similaritatea cosinus cu pgvector.
- Construiți o căutare de produse în limbaj natural.
- Combinați semnalele de căutare text integrală și vectorială.
- Măsurați și optimizați interogările vectoriale.
- Generați recomandări pe baza similarității dintre produse.

## Păstrați compatibilitatea dintre ingestie și regăsire

O înglobare este o reprezentare numerică, nu un identificator de document sau o
permisiune. Comparați vectorii numai dacă au fost generați folosind setări compatibile pentru
model/și implementare, precum și dimensiuni compatibile. Acest exemplu solicită 1536 de dimensiuni
și stochează `vector(1536)`. Selectați o implementare care acceptă această solicitare;
nu deduceți compatibilitatea din numele implementării ales de utilizator.

Adaptorul furnizorului aplicației folosește punctul final al resursei, împreună cu
`/openai/v1/embeddings`. Cererea `model` reprezintă numele efectiv al implementării.
Obține un token de acces Entra separat pentru furnizor și nu transmite mai departe
un token MCP. Consultați [ghidul oficial pentru înglobări](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Nu există nicio rezervă la vectori aleatori sau clasamente inventate. Erorile HTTP sunt
erori vizibile; vectorii malformați, nefinți, nuli sau de lungime incorectă sunt respinși.
Testul furnizorului injectat verifică forma cererii trimise și a răspunsului,
însă verificarea unei implementări și a unei identități reale necesită un apel live cu
acreditările corespunzătoare.

## Generați vectori pentru produse

Finalizați [configurarea bazei de date](../04-Database/README.md) și
[configurarea furnizorului](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Verificați descrierile înainte de a le trimite oricărui furnizor extern. Înregistrările
incluse sunt sintetice; datele reale din catalogul/clienților pot avea cerințe suplimentare privind
rezidența datelor și confidențialitatea.

Furnizați `INGEST_DATABASE_URL` numai procesului de ingestie al operatorului, folosind
autentificarea separată cu acces restricționat, care moștenește permisiunile `mcp_ingest` din laboratorul 04. Aceasta poate citi
descrierile produselor și poate actualiza înglobările în baza politicilor aplicate la nivel de magazin, dar nu poate
modifica datele despre vânzări sau clienți. Aceasta este separată de autentificarea în timpul execuției. Ingestia
nu primește text arbitrar de la un apelant MCP și nu este expusă ca instrument.

Din `solution`, rulați:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Furnizați și `DATABASE_URL` și `ALLOWED_STORES` conform descrierii din
[configurarea soluției](../solution/README.md#run-against-real-dependencies), precum și
setările furnizorului din laboratorul 03. Programul de ingestie nu afișează niciun mesaj de succes:
o terminare normală înseamnă că procesul s-a încheiat; dacă eșuează, se afișează o eroare. Ștergeți
DSN-ul de ingestie din terminal după aceea, folosind `Remove-Item Env:INGEST_DATABASE_URL`.

Ingestia limitează fiecare tranzacție la un magazin, apelează furnizorul real în afara
tranzacției, apoi transmite vectorul returnat ca valoare SQL. Nu menține deschisă
o tranzacție în baza de date în timp ce așteaptă o cerere externă de înglobare.
Rularea din nou actualizează `(store_id, product_id)` înglobările existente.

Laboratorul restrâns folosește o singură implementare configurată și nu are cache pentru înglobări. Pentru o
migrare a modelului, reconstruiți corpusul de vectori într-un tabel și un/index cu versiuni și
comutați atomic interogările; nu amestecați vectorii vechi/cu cei noi. O cheie de cache pentru producție
trebuie să includă locatarul,/clasificarea datelor, versiunea modelului, dimensiunile și
textul normalizat, precum și limite de dimensiune, expirare și invalidare.

## Comparați regăsirea semantică și cea hibridă

Apelați `search_products` printr-o gazdă compatibilă, precum configurația opțională pentru
[VS Code](../09-VS-Code/README.md), cu:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Acesta este obiectul de argumente al instrumentului. Instrumentul verifică autorizarea **înainte**
de a apela furnizorul, astfel încât magazinele cărora li s-a refuzat accesul nu consumă nici resursele furnizorului, nici
citiri din baza de date. Elementul `client.py` furnizat demonstrează `sales_summary` doar;
nu execută această căutare. Dacă nu aveți o gazdă compatibilă, folosiți în schimb testele offline pentru
furnizor și protocol; acestea nu testează căutarea live.

Modul semantic ordonează rezultatele după `1 - cosine_distance`. Modul hibrid combină acest scor
cu scorul de căutare text integrală din PostgreSQL, folosind ponderile explicite din exemplu, 0,7 și 0,3.
Aceste scoruri nu sunt probabilități de relevanță calibrate, iar ponderile nu reprezintă
un optim susținut de dovezi. O departajare deterministă după ID-ul produsului stabilizează
clasamentul pentru scoruri egale.

Interogarea hibridă fixă favorizează claritatea și evaluarea exactă pe un set de date mic.
Nu pretinde că folosește eficient regăsirea candidaților HNSW. Pentru seturi de date mai mari, comparați
seturile de candidați filtrate după locatar, fuziunea reciprocă a rangurilor și valorile de referință exacte
înainte de a modifica comportamentul regăsirii. Fuziunea reciprocă a rangurilor combină clasamentele
folosind poziția fiecărui element în liste; recall-ul măsoară câte elemente relevante
găsește o căutare. Evaluați recall-ul după filtrarea RLS.

## Recomandați produse similare

`recommend_products(store_id, product_id, limit)` citește vectorul produsului de referință
în același context de magazin, interoghează produsele similare și exclude produsul de referință.
Un ID de produs din alt magazin nu ocolește RLS sau verificarea magazinului din aplicație.
Lipsa înglobărilor este semnalată explicit ca eroare.

Căutarea returnează ID-urile, numele, descrierile și similaritatea produselor sursă. O gazdă
poate folosi aceste informații drept context pentru generarea augmentată prin regăsire, cu citări
și separarea/instrucțiunilor de date. Acest exemplu nu inventează o
implementare a unui model de chat și nici nu trimite pe ascuns rezultatele căutării unui al doilea furnizor.

## Exersați

Pregătiți un set mic de relevanță: textul interogării, magazinul autorizat, produsele așteptate
și elementele intenționat irelevante. Comparați recall-ul semantic și hibrid la o
limită fixă, precum și latența și costul furnizorului. Includeți rezultate goale și un magazin fără
vectori. Nu pretindeți niciodată că ați obținut aceste măsurători din răspunsuri simulate ale furnizorului.

Rulați testele adaptorului furnizorului din `solution` mai întâi:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testele ar trebui să se încheie fără eșecuri; folosesc un furnizor injectat.
După ingestia live, verificați numărul de vectori și/dimensiunile per magazin și efectuați o căutare
folosind rolul în timpul execuției. Păstrați versiunea efectivă a/implementării/modelului și datele împreună cu
măsurătorile.

Verificați-vă înțelegerea: dacă înglobările furnizorului eșuează, căutarea returnează o
eroare, nu rezultate fabricate. O comparație live a relevanței necesită
vectori reali generați cu setări compatibile pentru model și dimensiuni.

## Ce ați învățat

O regăsire utilă necesită vectori compatibili, izolarea locatarilor și măsurarea
relevanței. [Anterior: dezvoltarea instrumentelor](../06-Tools/README.md) |
[Următorul: testare și depanare](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->