# Configurarea mediului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Instrucțiunile de [configurare a soluției](../solution/README.md) reprezintă ghidul oficial de rulare.
Alocați 45–90 de minute pentru laborator, fără a include descărcările și configurarea resurselor cloud.
Citiți [securitatea](../02-Security/README.md) mai întâi și pregătiți Python, Git și un
editor. O bază de date și Azure sunt opționale pentru exercițiul offline.

## Obiective de învățare

- Instalați și configurați instrumentele de dezvoltare.
- Configurați resursele Azure necesare pentru exercițiile opționale cu furnizori.
- Configurați PostgreSQL și containere opționale.
- Validați conectivitatea înainte de a utiliza MCP.
- Depanați erorile de configurare și de dependențe.
- Înțelegeți structura fișierelor și fluxul de lucru pentru dezvoltare.

## Începeți offline

Instalați versiunea CPython acceptată de la
[descărcările Python](https://www.python.org/downloads/release/python-31317/).
Folosiți Git și un editor. Din rădăcina depozitului, în PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirmați că interpretorul raportează `3.13.17`. Suita offline folosește doar dependențe
externe, exclusiv pentru teste, împreună cu SDK-ul MCP real. Nu are nevoie de acreditări pentru baza de date/cloud
. Este de așteptat ca un test RLS live să fie omis explicit fără
`TEST_DATABASE_URL`; omiterea nu înseamnă că RLS a trecut testul.

Pe macOS/și Linux, folosiți aceleași comenzi, cu `.venv/bin/python` în locul
căii către executabilul Windows și sintaxa pentru directoare a shell-ului dvs./pentru variabilele de mediu.
Nu dezactivați verificarea certificatelor pentru a remedia o descărcare de pachet.

## Configurați o bază de date reală

Folosiți o bază de date **dedicată și de unică folosință** PostgreSQL, cu pgvector instalat.
Disponibilitatea versiunilor PostgreSQL și pgvector variază în funcție de furnizor și de
metoda de instalare. Folosiți
[laboratorul pentru baze de date](../04-Database/README.md) pentru a crea schema, a o popula cu date și a
crea un cont de autentificare cu acces restricționat. Securitatea la nivelul transportului (TLS) protejează traficul de rețea
dintre aplicație și un serviciu de baze de date.

Copiați `.env.example` în `.env` ca referință pentru propria configurație. Python
nu încarcă automat acest fișier. Furnizați valorile prin shell sau prin mecanismul de
gestionare a secretelor al gazdei/. `.env` este ignorat de Git și exclus din
contextul de construire a containerului. O variabilă de mediu este o valoare numită furnizată
unui proces; un nume de sursă de date (DSN) este un șir de conexiune care identifică
baza de date și contul de autentificare.

Setați `DATABASE_URL` la DSN-ul contului de execuție cu acces restricționat și setați
`ALLOWED_STORES=seattle` într-o configurație de proces de încredere. Nu introduceți parole
în istoricul comenzilor sau într-un fișier urmărit. În VS Code, folosiți configurația
cu solicitări interactive din [laboratorul 09](../09-VS-Code/README.md).

## Adăugați Microsoft Foundry numai când este necesar

Schema de/vânzări/și instrumentele de stare nu au nevoie de o implementare de embeddinguri. Căutarea și
ingerarea au nevoie de una. Folosind procesul de configurare aprobat de organizația dvs.:

1. Selectați abonamentul Azure, regiunea, grupul de resurse și bugetul dorite.
1. Configurați o resursă Azure OpenAI în Microsoft Foundry și implementați un
   model de embeddinguri care acceptă cele 1536 de dimensiuni solicitate de exemplu.
1. Acordați identității de/ingerare folosite la execuție privilegiile minime necesare, de exemplu
   `Cognitive Services OpenAI User`cu domeniu de aplicare limitat la resursa respectivă.
1. Setați `AZURE_OPENAI_ENDPOINT` la punctul final al resursei și
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` la **numele implementării dvs.**.
1. Autentificați-vă local cu identitatea aprobată din Azure CLI sau folosiți o identitate gestionată într-un mediu Azure aprobat.
   într-un mediu Azure aprobat.

Punctul final al resursei nu este un URL de proiect Foundry. Nu presupuneți numele, disponibilitatea, limitele de tokenuri sau costul unei implementări de model pe baza unui exemplu.
Urmați
ghidul actual pentru embeddinguri [Ghidul actual pentru embeddinguri](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Configurarea resurselor cloud și apelurile taxabile sunt exerciții opționale, nu fac parte din
comanda de testare implicită.

## Flux de lucru opțional cu containere

Folosiți [Dockerfile-ul furnizat](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ca exercițiu local de
împachetare. Citiți [restricțiile de implementare](../10-Deployment/README.md)
înainte de a-l rula. Nu este necesar să instalați Docker, să activați virtualizarea sau să implementați
infrastructură cloud pentru fluxul offline.

## Depanați câte un nivel pe rând

| Simptom | Verificare |
| --- | --- |
| Eroare la importul SDK-ului | Confirmați interpretorul selectat și `mcp==2.3.0` în acel mediu. |
| Lipsește o variabilă de mediu | Furnizați valori de încredere pentru `DATABASE_URL` și `ALLOWED_STORES`; nu adăugați valori implicite permisive. |
| Accesul la baza de date eșuează | Verificați separat parola, TLS, ruta de rețea, apartenența la roluri, schema și instalarea pgvector. |
| Raport gol | Verificați datele sintetice inițiale, datele calendaristice și magazinul autorizat. Nu dezactivați RLS. |
| Eroare 401 de la furnizor/403 | Verificați separat audiența tokenului furnizorului și rolul identității, cu domeniu de aplicare limitat la resursă. |
| Eroare 404 de la furnizor | Verificați punctul final al resursei și numele real al implementării. |
| Eroare de dimensiune a vectorului | Asigurați-vă că schema, ingerarea, vectorii de interogare și configurația implementării sunt compatibile. Reingerați datele după schimbarea modelului. |
| Gazda folosește un protocol vechi | Actualizați gazda sau folosiți clientul oficial; nu reveniți în acest exemplu la o etapă de negociere a conexiunii. |

## Exercițiu

Rulați fluxul offline într-un mediu virtual nou. Notați interpretorul,
versiunea SDK-ului, rezultatul comenzii și omiterile explicite. Apoi decideți dacă să
configurați servicii externe; păstrați aceste rezultate separat de dovezile offline.

Verificați rezultatul: pytest ar trebui să se încheie fără eșecuri. Fără
`TEST_DATABASE_URL`, testul bazei de date live este omis; omiterea nu dovedește
că izolarea PostgreSQL funcționează.

## Ce ați învățat

O configurare utilă începe cu o verificare locală reproductibilă, nu cu o implementare în cloud.
[Anterior: securitate](../02-Security/README.md) |
[Următorul: proiectarea bazei de date](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->