# Configurarea mediului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Ghidul de [configurare a soluției](../solution/README.md) este ghidul de rulare de referință.
Alocați între 45 și 90 de minute pentru laborator, fără a include descărcările și configurarea serviciilor cloud.
Citiți mai întâi [securitatea](../02-Security/README.md) și aveți Python, Git și un
editor la îndemână. O bază de date și Azure sunt opționale pentru exercițiul offline.

## Obiective de învățare

- Instalați și configurați instrumentele de dezvoltare.
- Configurați resursele Azure necesare pentru exercițiile opționale cu furnizorul.
- Configurați PostgreSQL și containerele opționale.
- Validați conectivitatea înainte de a utiliza MCP.
- Depanați problemele de configurare și dependențe.
- Înțelegeți structura fișierelor și fluxul de lucru pentru dezvoltare.

## Începeți offline

Instalați versiunea acceptată de CPython de pe
[pagina de descărcare Python](https://www.python.org/downloads/release/python-31317/).
Folosiți Git și un editor. Din rădăcina depozitului, în PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirmați că interpretorul indică `3.13.17`. Suita offline folosește dependențe
externe doar pentru teste, împreună cu SDK-ul MCP real. Nu necesită acces la baza de date/sau la cloud
date de autentificare. Este de așteptat ca testul RLS live să fie omis explicit în lipsa
`TEST_DATABASE_URL`; această omitere nu înseamnă că RLS a trecut testul.

Pe macOS/și Linux, folosiți aceleași comenzi, cu `.venv/bin/python` în loc de
calea executabilului Windows și sintaxa de director specifică/mediului shell-ului.
Nu dezactivați verificarea certificatelor pentru a remedia o descărcare de pachet.

## Configurați o bază de date reală

Folosiți o bază de date PostgreSQL **dedicată, temporară** cu pgvector instalat.
Disponibilitatea versiunilor PostgreSQL și pgvector variază în funcție de furnizor și de
metoda de instalare. Folosiți
[laboratorul pentru baza de date](../04-Database/README.md) pentru a crea schema, a o popula cu date și a
crea un cont de autentificare cu acces restricționat. Securitatea la nivelul stratului de transport (TLS) protejează traficul de rețea
dintre aplicație și serviciul de baze de date.

Copiați `.env.example` în `.env` pentru a o folosi ca referință la propria configurație. Python
nu încarcă automat acest fișier. Furnizați valorile prin shell sau prin mecanismul de secrete al
mediului gazdei/mecanismului de gestionare a secretelor `.env` este ignorat de Git și exclus din
contextul de compilare a containerului. O variabilă de mediu este o valoare cu nume furnizată
unui proces; un nume de sursă de date (DSN) este un șir de conexiune care identifică
baza de date și contul de autentificare.

Setați `DATABASE_URL` la DSN-ul contului de autentificare cu acces restricționat folosit la execuție și setați
`ALLOWED_STORES=seattle` în configurația de încredere a procesului. Nu puneți parole
în istoricul comenzilor sau într-un fișier urmărit de Git. În VS Code, folosiți configurația bazată pe solicitări din
laboratorul [09](../09-VS-Code/README.md).

## Adăugați Microsoft Foundry doar când este necesar

Instrumentele de sănătate a schemei/de vânzări/nu au nevoie de o implementare pentru embeddings. Căutarea și
ingestia au nevoie. Folosind procesul de configurare aprobat de organizația dvs.:

1. Selectați abonamentul Azure, regiunea, grupul de resurse și bugetul dorite.
1. Configurați o resursă Azure OpenAI în Microsoft Foundry și implementați un
   model de embeddings care acceptă dimensiunea de 1536 solicitată de exemplu.
1. Acordați/identității de ingestie folosite la execuție privilegiile minime necesare, de exemplu
   `Cognitive Services OpenAI User`, limitate la acea resursă.
1. Setați `AZURE_OPENAI_ENDPOINT` la punctul final al resursei și
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` la **numele implementării dvs.**.
1. Autentificați-vă local cu identitatea Azure CLI aprobată sau folosiți o identitate gestionată într-un
   mediu Azure aprobat.

Punctul final al resursei nu este un URL de proiect Foundry. Nu presupuneți numele, disponibilitatea, limitele de tokenuri sau costul unei implementări de model pe baza unui exemplu.
Urmăriți
ghidul actual pentru embeddings [Configurarea serviciilor cloud și apelurile facturabile sunt exerciții opționale, nu fac parte din](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
comanda implicită de testare.
Flux de lucru opțional cu containere

## Folosiți

Dockerfile-ul furnizat [ca exercițiu local de împachetare stdio. Citiți](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) restricțiile de implementare
înainte de a-l rula. Instalarea Docker, activarea virtualizării sau implementarea [infrastructurii cloud nu sunt necesare pentru fluxul offline.](../10-Deployment/README.md)
Depanați câte un nivel pe rând
Simptom

## Verificare

| Eroare la importarea SDK-ului | Confirmați interpretorul selectat și |
| --- | --- |
| în acel mediu. | Lipsește o variabilă de mediu `mcp==2.3.0` Furnizați valorile de încredere |
| și | ; nu adăugați valori implicite permisive. `DATABASE_URL` Accesul la baza de date eșuează `ALLOWED_STORES`Verificați separat parola, TLS, ruta de rețea, apartenența la roluri, schema și instalarea pgvector. |
| Raport gol | Verificați datele sintetice inițiale, datele calendaristice și magazinul autorizat. Nu dezactivați RLS. |
| Furnizorul răspunde cu 401 | Verificați separat publicul tokenului furnizorului și rolul identității, limitat la resursă. |
| Furnizorul răspunde cu 404/403 | Verificați punctul final al resursei și numele real al implementării. |
| Eroare de dimensiune a vectorului | Potriviți schema, vectorii de ingestie și de interogare și configurația implementării. Refaceți ingestia după schimbarea modelului. |
| Gazda folosește un protocol vechi | Actualizați gazda sau folosiți clientul oficial; nu reveniți în acest exemplu la o negociere inițială de conectare. |
| Exercițiu | Rulați fluxul offline într-un mediu virtual nou. Notați interpretorul, |

## versiunea SDK-ului, rezultatul comenzii și omiterile explicite. Apoi decideți dacă doriți să

configurați servicii externe; păstrați aceste rezultate separat de dovezile offline.
Verificați rezultatul: pytest ar trebui să se încheie fără eșecuri. În lipsa
, testul live al bazei de date este omis; această omitere nu dovedește

că izolarea PostgreSQL funcționează.
`TEST_DATABASE_URL`Ce ați învățat
O configurare utilă începe cu o verificare locală reproductibilă, nu cu o implementare în cloud.

## Anterior: securitate

Următorul: proiectarea bazei de date
[Anterior: securitate](../02-Security/README.md) |
[Următorul: proiectarea bazei de date](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->