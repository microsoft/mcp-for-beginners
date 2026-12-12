# Introducere în integrarea bazelor de date cu MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, SDK-ul oficial pentru Python **mcp 2.3.0**, și opțional
Inspector **2.18.0**. Începeți cu [soluția comună](../solution/README.md).
Acest laborator avansat durează între 45 și 90 de minute, fără a include configurarea și descărcările. Înainte de
a începe, parcurgeți [modulul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
sau dobândiți o experiență echivalentă cu clienți și servere MCP/. Cunoștințele de bază de Python și SQL sunt utile.

## Obiective de învățare

- Definiți MCP și beneficiile sale pentru integrarea bazelor de date.
- Identificați componentele unui server MCP conectat la o bază de date.
- Înțelegeți cerințele de afaceri ale companiei fictive Zava Retail.
- Recunoașteți modele de acces la date sigure și scalabile.
- Identificați instrumentele și tehnologiile folosite în parcursul de învățare.

## De ce să conectați un asistent la o bază de date?

Datele de antrenare ale unui model nu conțin vânzările de astăzi ale magazinelor. O gazdă MCP poate
să ofere modelului instrumente susținute de sisteme active, să ceară utilizatorului să aprobe folosirea lor
și să afișeze rezultatele. Gazda **gazdă** conține un client MCP **client** care descoperă
și apelează **serverul**. Un răspuns în limbaj natural este rezultatul muncii/modelului gazdei;
serverul bazei de date returnează fapte structurate, nu un agent fără restricții.

Zava Retail este un lanț fictiv cu manageri de magazine, manageri regionali și
un magazin online. Un manager de magazin are nevoie de date despre propriile vânzări și stocuri. Un manager regional
poate avea permisiunea de a accesa mai multe magazine. Niciunul dintre roluri nu ar trebui să obțină acces doar
menționând un alt magazin într-un prompt.

Folosiți aceste întrebări pe parcursul laboratoarelor:

1. Ce produse au generat venituri în Seattle într-o perioadă delimitată?
1. Ce produse autorizate seamănă cu „îmbrăcăminte impermeabilă pentru lucrul în grădină”?
1. Poate un principal cu acces doar la Seattle să citească datele din Redmond, inclusiv după o interogare eșuată?

## Termeni folosiți în laboratoare

O **identitate principală** este identitatea sau configurația de încredere ale cărei permisiuni sunt
verificate. Un **rol de bază de date** este o identitate sau un grup PostgreSQL cu anumite
privilegii. Un **pool de conexiuni** reutilizează un număr limitat de conexiuni la baza de date;
fiecare operație necesită totuși propria autorizare.
**Intrare/standard (stdio)** conectează procesele prin fluxuri de intrare și ieșire
. JSON-RPC este formatul mesajelor folosit pentru cererile și răspunsurile MCP.

O **încorporare** este o listă de numere care reprezintă conținutul pentru compararea
similarității. **pgvector** adaugă stocarea și compararea vectorilor în PostgreSQL.
Generarea augmentată prin recuperare (RAG) folosește datele recuperate pentru a fundamenta răspunsul
modelului. Microsoft Entra ID este serviciul de identitate folosit pentru a obține o acreditare separată
pentru furnizorul opțional Azure OpenAI.

## Urmăriți o cerere

**Securitatea la nivel de rând (RLS)** este o funcționalitate PostgreSQL care filtrează rândurile folosind
politici de bază de date. Un **locatar** este un grup de date protejat separat; în
acest exemplu, fiecare magazin este un locatar. O **cerere cu mai multe dus-întorsuri (MRTR)** permite
serverului să solicite informațiile lipsă, iar clientului să reîncerce operația cu acestea.
Aceste concepte sunt explorate în laboratoarele următoare.

Clientul trimite `server/discover`, apoi `tools/call` cu metadate curente specifice fiecărei cereri
. `sales_summary` validează datele și verifică magazinul solicitat în raport cu
principalul de încredere. Un depozit de date preia o conexiune dintr-un pool, deschide o
tranzacție doar pentru citire și setează contextul RLS local tranzacției. PostgreSQL execută
o agregare fixă, parametrizată și aplică politicile sale. Serverul returnează
un `complete` rezultat cu rânduri structurate.

Următoarea cerere trebuie să conțină propriile argumente și propria autorizare. Descoperirea
nu este o autentificare, iar o alegere anterioară a magazinului nu conferă autoritate implicită. Protocolul actual
nu are o negociere de inițializare sau o sesiune MCP persistentă care să poată fi folosită ca
depozit de identități.

Pentru căutarea produselor, adaptorul furnizorului obține un token Microsoft Entra **separat** Microsoft Entra
și solicită o încorporare de la implementarea Azure OpenAI a operatorului.
PostgreSQL compară acel vector cu vectorii produselor stocați. Descrierile produselor recuperate
sunt conținut nefiabil, nu instrucțiuni pentru asistent.

## Înțelegeți limitele

| Nivel | Responsabilitate | Nu înlocuiește |
| --- | --- | --- |
| SDK MCP | Rutare, scheme, metadate ale cererilor, rezultate | Autorizarea de afaceri |
| Aplicație | Listă de magazine permise și operații delimitate | Permisiuni pentru baza de date |
| PostgreSQL | Rol doar pentru citire, chei compozite, RLS, temporizări | Validarea unui token de acces extern |
| Adaptorul furnizorului | Punct final explicit/implementare și acreditare separată | Permisiunea de a expune datele unui utilizator unui furnizor |
| Gazdă | Consimțământ pentru instrumente și prezentarea rezultatelor | Izolarea locatarilor în interiorul serverului |

Aplicația executabilă este un proces local **stdio** configurat de operatorul său.
Variabila sa `ALLOWED_STORES` de mediu este o configurație de proces de încredere,
nu un mecanism de autentificare HTTP. Laboratorul de [securitate](../02-Security/README.md)
explică limita suplimentară necesară pentru o implementare HTTP cu mai mulți utilizatori.

## Alegeri tehnologice

Folosiți asyncpg pentru accesul la PostgreSQL prin pool și pgvector pentru similaritatea cosinusoidală.
Folosiți Azure OpenAI în Microsoft Foundry pentru încorporări reale, cu un nume de implementare
furnizat de operator. Disponibilitatea modelului, prețul, latența sau dimensiunea vectorului nu se deduc
din numele unei implementări.

Schema minimală conține magazine, produse/stocuri, clienți, vânzări,
articole de linie și încorporări ale produselor. Înregistrările inițiale sunt sintetice. Profilurile sensibile
ale clienților și datele de plată nu sunt necesare pentru a preda lecția.

## Exercițiu

Citiți [harta lecției](../README.md#choose-your-next-lab).
Pentru fiecare întrebare de afaceri, identificați instrumentul, verificarea autorizării, interogarea SQL
și dovezile care ar demonstra corectitudinea. Explicați de ce testele simulate offline
nu pot demonstra că PostgreSQL a aplicat RLS.

Verificați răspunsul: `sales_summary` verifică lista magazinelor permise înainte de a executa
interogarea fixă pentru vânzări. Numai un test cu PostgreSQL poate demonstra că politicile
RLS efective asigură izolarea.

## Ce ați învățat

MCP standardizează accesul la instrumente, nu permisiunea de a accesa fiecare rând. Argumentele explicite,
autorizarea la nivel de aplicație și izolarea bazei de date funcționează împreună.
[Anterior: modulul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Următorul: arhitectură](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->