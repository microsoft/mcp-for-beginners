# Introducere în integrarea bazelor de date cu MCP

Această lecție folosește [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, SDK-ul oficial Python **mcp 2.3.0**, și, opțional,
Inspector **2.18.0**. Începeți cu [soluția comună](../solution/README.md).
Acest laborator avansat durează 45–90 de minute, fără a include configurarea și descărcările. Înainte de
a începe, parcurgeți [modulul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
sau dobândiți experiență echivalentă cu un client MCP/server. Cunoștințele de bază de Python și SQL sunt utile.

## Obiective de învățare

- Definiți MCP și beneficiile sale pentru integrarea bazelor de date.
- Identificați componentele unui server MCP susținut de o bază de date.
- Înțelegeți cerințele comerciale ale companiei fictive Zava Retail.
- Recunoașteți tiparele de acces la date securizate și scalabile.
- Identificați instrumentele și tehnologiile folosite în parcursul de învățare.

## De ce să conectăm un asistent la o bază de date?

Datele de antrenare ale unui model nu conțin vânzările de astăzi ale magazinului. O gazdă MCP poate
oferi modelului instrumente susținute de sisteme active, îi poate cere utilizatorului să aprobe folosirea acestora
și poate afișa rezultatele. Gazda **conține** un client MCP **care descoperă** și apelează
serverul **Răspunsul în limbaj natural este opera**. modelului gazdei;/serverul bazei de date returnează date structurate, nu un agent fără restricții.
Zava Retail este un lanț fictiv cu manageri de magazine, manageri regionali și

un magazin online. Un manager de magazin are nevoie de datele privind vânzările și stocurile propriului magazin. Un manager regional
poate avea acces la mai multe magazine. Niciunul dintre roluri nu ar trebui să obțină acces doar
menționând un alt magazin într-un prompt.
Folosiți aceste întrebări pe parcursul laboratoarelor:

Ce produse au generat venituri în Seattle într-o perioadă delimitată?

1. Ce produse autorizate seamănă cu „îmbrăcăminte impermeabilă pentru lucrul în grădină”?
1. Poate un principal limitat la Seattle să citească datele din Redmond, inclusiv după o interogare eșuată?
1. Termeni pentru laboratoare

## Un

principal **este identitatea sau configurația de încredere ale cărei permisiuni sunt** verificate. Un
rol de bază de date **este o identitate sau un grup PostgreSQL cu privilegii** specifice. Un
pool de conexiuni **reutilizează un număr limitat de conexiuni la baza de date;** fiecare operație necesită în continuare propria autorizare.
Intrare standard
**ieșire/stdio (conectează procesele prin fluxuri de intrare și ieșire. JSON-RPC este formatul mesajelor folosit pentru solicitările și răspunsurile MCP.)** O
încorporare

este o listă de numere care reprezintă conținutul pentru compararea **similarității.** pgvector
adaugă stocarea și compararea vectorilor în PostgreSQL. **Generarea augmentată prin regăsire** RAG
folosește datele regăsite pentru a fundamenta răspunsul (modelului. Microsoft Entra ID este serviciul de identitate folosit pentru a obține o acreditare distinctă) pentru furnizorul opțional Azure OpenAI.
Urmăriți o solicitare
Securitatea la nivel de rând

## RLS

**este o caracteristică PostgreSQL care filtrează rândurile folosind (politici ale bazei de date. Un)** locatar
este un grup de date protejat separat; în **acest exemplu, fiecare magazin este un locatar. O** solicitare cu mai multe dus-întorsuri
MRTR **permite (serverului să solicite datele lipsă, iar clientului să reîncerce operația cu acestea.)** Aceste concepte sunt explorate în laboratoarele ulterioare.
Clientul trimite
apoi

cu metadatele curente pentru fiecare solicitare `server/discover`Metadatele. `tools/call` validează datele și verifică magazinul solicitat în raport cu
principalul de încredere. Un depozit preia o conexiune din pool, deschide o `sales_summary` tranzacție doar pentru citire și setează contextul RLS local tranzacției. PostgreSQL execută
o agregare fixă, parametrizată, și aplică politicile sale. Serverul returnează
un
rezultat cu rânduri structurate.
Următoarea solicitare trebuie să includă propriile argumente și propria autorizare. Descoperirea `complete` nu este o autentificare, iar o alegere anterioară a magazinului nu conferă autoritate implicită. Protocolul actual

nu are o negociere de inițializare sau o sesiune MCP persistentă care să poată fi folosită ca
depozit de identități.
Pentru căutarea produselor, adaptorul furnizorului obține un token Microsoft Entra
distinct

și solicită o încorporare de la implementarea Azure OpenAI a operatorului. **PostgreSQL compară acel vector cu vectorii produselor stocați. Descrierile produselor regăsite** sunt conținut nefiabil, nu instrucțiuni pentru asistent.
Înțelegeți limitele
Strat
Responsabilitate

## Nu înlocuiește

| SDK MCP | Rutare, scheme, metadate ale solicitărilor, rezultate | Autorizarea comercială |
| --- | --- | --- |
| Aplicație | Listă de magazine autorizate și operații limitate | Permisiuni asupra bazei de date |
| PostgreSQL | Rol doar pentru citire, chei compozite, RLS, limite de timp | Validarea unui token de acces extern |
| Adaptorul furnizorului | Punct final explicit | implementare și acreditare distinctă |
| Permisiunea de a expune datele unui utilizator unui furnizor | Gazdă/Consimțământ pentru instrumente și prezentarea rezultatelor | Izolarea locatarilor în interiorul serverului |
| Aplicația executabilă este un | proces local stdio | configurat de operatorul său. |

Variabila sa **de mediu este o configurație de proces de încredere,** nu o schemă de autentificare HTTP. Laboratorul de
securitate `ALLOWED_STORES` explică limita suplimentară necesară pentru o implementare HTTP cu mai mulți utilizatori.
Opțiuni tehnologice [Folosiți asyncpg pentru accesul la PostgreSQL printr-un pool și pgvector pentru similaritatea cosinusului.](../02-Security/README.md)
Folosiți Azure OpenAI în Microsoft Foundry pentru încorporări reale, cu un nume de implementare

## furnizat de operator. Disponibilitatea, prețul, latența sau dimensiunea vectorului unui model

nu se deduc din numele unei implementări.
Schema minimală conține magazine, produse
stocuri, clienți, vânzări,
elemente de linie și încorporări de produse. Înregistrările inițiale sunt sintetice. Profilurile

sensibile ale clienților și datele de plată nu sunt necesare pentru predarea lecției./Exercițiu
Citiți
harta lecției

## Pentru fiecare întrebare comercială, identificați instrumentul, verificarea autorizării, interogarea SQL

și dovezile care ar demonstra corectitudinea. Explicați de ce substituenții offline [nu pot demonstra că PostgreSQL a aplicat RLS.](../README.md#choose-your-next-lab).
Verificați răspunsul:
verifică lista de magazine autorizate înainte de a executa
interogarea fixă de vânzări. Numai un test cu PostgreSQL poate demonstra că politicile RLS

efective asigură izolarea. `sales_summary` Ce ați învățat
MCP standardizează accesul la instrumente, nu permisiunea de a accesa fiecare rând. Argumentele explicite,
autorizarea aplicației și izolarea bazei de date funcționează împreună.

## Anterior: modulul 10

Următorul: arhitectură
Anterior: modulul 10
[Următorul: arhitectură](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Următorul: arhitectură](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->