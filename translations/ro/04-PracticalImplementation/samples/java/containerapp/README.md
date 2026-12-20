# Calculator pentru siguranța conținutului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 și
LangChain4j 1.24.1. Clientul MCP selectează explicit `2026-07-28`, fără
alternativă de rezervă învechită.

Aceasta este o ramură opțională avansată a
[lecției practice de implementare](../../../README.md), estimată la 60–120
de minute, fără a include configurarea, descărcările și furnizarea resurselor cloud. Ar trebui să vă simțiți
în largul vostru cu Java, cu rularea unui server MCP HTTP și cu variabilele de mediu.
Testele offline nu necesită resurse Azure; exercițiul web necesită o implementare de model Microsoft
Foundry, o resursă Azure Content Safety și un server de calculator
în funcțiune. Serviciile cloud pot genera costuri.

Veți urmări o solicitare prin verificare, un model și un instrument de calculator și veți
identifica verificările care nu înlocuiesc autentificarea sau autorizarea.
LangChain4j este o bibliotecă Java care conectează modelul la clientul MCP. Un
punct final este adresa pe care aplicația o folosește pentru a accesa un serviciu. O
implementare de model este un model pus la dispoziție la un punct final de serviciu.

## Arhitectura sistemului

Acest proiect demonstrează o aplicație web care verifică siguranța conținutului înainte de a transmite solicitările utilizatorilor unui serviciu de calculator prin Model Context Protocol (MCP).

![Diagramă de secvență care arată verificarea solicitărilor, apelurile către calculator și verificarea răspunsurilor.](../../../../../../translated_images/ro/plant.b079fed84e945b7c.webp)

Pasul „Afișează avertismentul” din diagramă este incomplet pentru un răspuns nesigur:
analiza de siguranță afișată include și textul răspunsului semnalat.

### Cum funcționează

1. **Date de intrare ale utilizatorului**: Utilizatorul introduce o solicitare de calcul în interfața web
2. **Verificarea siguranței conținutului (intrare)**: Solicitarea este analizată de API-ul Azure Content Safety
3. **Decizie privind siguranța (intrare)**:
   - Dacă conținutul este sigur (severitatea < 2 pentru toate categoriile), solicitarea este trimisă către calculator
   - Dacă se semnalează că un conținut poate fi dăunător, procesul se oprește și returnează un avertisment
4. **Integrarea calculatorului**: Conținutul sigur este procesat de LangChain4j, care comunică cu serverul MCP al calculatorului
5. **Verificarea siguranței conținutului (ieșire)**: Răspunsul botului este analizat de API-ul Azure Content Safety
6. **Decizie privind siguranța (ieșire)**:
   - Dacă răspunsul botului este sigur, acesta este afișat utilizatorului
   - Dacă se semnalează că răspunsul botului poate fi dăunător, câmpul răspunsului
     afișează un avertisment, dar analiza de siguranță afișată include în continuare
     textul răspunsului semnalat
7. **Răspuns**: Rezultatele (dacă sunt sigure) sunt afișate utilizatorului împreună cu ambele analize de siguranță

## Utilizarea Model Context Protocol cu servicii de calculator

Acest proiect demonstrează cum se utilizează Model Context Protocol (MCP) pentru a apela servicii MCP de calculator din LangChain4j. Implementarea folosește un server MCP local, care rulează pe portul 8080 și oferă operații de calculator.

### Configurarea Azure Content Safety

Înainte de a utiliza funcțiile de siguranță a conținutului, trebuie să creați o resursă de serviciu Azure Content Safety:

1. Conectați-vă la [Azure Portal](https://portal.azure.com)
2. Faceți clic pe „Create a resource” și căutați „Content Safety”
3. Selectați „Content Safety” și faceți clic pe „Create”
4. Introduceți un nume unic pentru resursă
5. Selectați abonamentul și grupul de resurse (sau creați unul nou)
6. Alegeți o regiune acceptată (consultați [Disponibilitatea regiunilor](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) pentru detalii)
7. Selectați un nivel de tarifare adecvat
8. Faceți clic pe „Create” pentru a implementa resursa
9. După finalizarea implementării, faceți clic pe „Go to resource”
10. În panoul din stânga, sub „Resource Management”, selectați „Keys and Endpoint”
11. Copiați oricare dintre chei și URL-ul punctului final pentru a le folosi la pasul următor

### Configurarea variabilelor de mediu

Setați punctul final al modelului Microsoft Foundry, cheia API și numele
implementării existente în terminalul din care veți porni aplicația. Exemplul următor
este pentru PowerShell; înlocuiți substituenții local și nu includeți niciodată cheile în commit-uri:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Într-un shell POSIX, folosiți `export` în schimb:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Pentru funcțiile de siguranță a conținutului, setați:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplicația necesită acreditări valide. Dacă lipsesc setările Content Safety,
se folosesc valori substituente, care nu permit autentificarea; lipsa punctului final
al modelului împiedică, de asemenea, pornirea aplicației. Nu inserați secrete în solicitări și nu
partajați rezultate de terminal care le conțin.

### Porniți serverul MCP al calculatorului

Într-un terminal separat, urmați
[instrucțiunile pentru serverul de calculator Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
pentru a compila și a rula serverul pe localhost:8080. Lăsați-l în funcțiune cât timp utilizați
aplicația. Clientul se conectează la `http://127.0.0.1:8080/mcp` prin HTTP
transmisibil.

## Descrierea proiectului

Acest proiect demonstrează integrarea Model Context Protocol (MCP) cu LangChain4j pentru a apela servicii de calculator. Printre funcțiile principale se numără:

- Utilizarea MCP pentru conectarea la un serviciu de calculator în vederea efectuării operațiilor matematice de bază
- Verificarea siguranței conținutului pe două niveluri, atât pentru solicitările utilizatorilor, cât și pentru răspunsurile botului
- Integrarea cu un model Microsoft Foundry implementat, prin LangChain4j
- Utilizarea transportului HTTP transmisibil pentru MCP (LangChain4j `StreamableHttpMcpTransport`)
- Creat cu Java 25 LTS, Spring Boot 4.1.2 și LangChain4j 1.24.1

## Compilare și testare

```powershell
mvn clean verify
```

Rulați această comandă din `04-PracticalImplementation/samples/java/containerapp` și
așteptați-vă ca Maven să afișeze `BUILD SUCCESS`. Dacă Maven sau Java nu este găsit, verificați
versiunile instalate și terminalul `PATH`; dacă descărcările de dependențe eșuează, verificați
conexiunea la registru și reîncercați după ce diagnosticați eroarea.

Testele offline pornesc un server local de testare și verifică dacă clientul MCP poate
să descopere, să listeze și să apeleze instrumente folosind versiunea și antetele HTTP necesare.
Alte teste înlocuiesc modelul și serviciile Content Safety cu dubluri de testare,
astfel încât să poată verifica filtrarea intrărilor și ieșirilor fără Azure. Lista de instrumente a calculatorului
este fixă; clientul nu se abonează la modificările listei de instrumente.

Microsoft Entra ID este serviciul Microsoft de gestionare a identității și accesului.
Verificarea în timp real cu Content Safety, apelurile către modelele Microsoft Foundry, Entra ID și
implementarea Azure necesită acreditări separate și trebuie verificate separat.
Aplicația web este asociată implicit la `127.0.0.1` ; verificați autentificarea și protecțiile
HTTP înainte de a o expune în afara propriului dispozitiv.

## Integrarea Content Safety

Proiectul verifică atât intrările utilizatorilor, cât și răspunsurile sistemului:

1. **Verificarea intrărilor**: Toate solicitările utilizatorilor sunt analizate pentru categorii de conținut dăunător, precum discursul instigator la ură, violența, autovătămarea și conținutul sexual, înainte de procesare.

2. **Verificarea ieșirilor**: Sistemul verifică răspunsurile generate folosind
   aceleași filtre de siguranță a conținutului. Analiza afișează textul verificat,
   inclusiv răspunsurile semnalate.

Verificarea reduce riscul, dar nu garantează că va fi detectat tot conținutul
dăunător. Analizați categoriile și pragurile serviciului în funcție de cazul vostru de utilizare.

## Client web

Aplicația include o interfață web ușor de utilizat, care le permite utilizatorilor să interacționeze cu sistemul Calculator pentru siguranța conținutului:

### Funcțiile interfeței web

- Formular simplu și intuitiv pentru introducerea solicitărilor de calcul
- Validarea siguranței conținutului pe două niveluri (la intrare și la ieșire)
- Feedback în timp real privind siguranța solicitării și a răspunsului
- Indicatori de siguranță codificați prin culori, pentru o interpretare ușoară
- Design simplu și adaptabil, care funcționează pe diverse dispozitive
- Exemple de solicitări sigure pentru a ghida utilizatorii

### Utilizarea clientului web

1. Porniți aplicația:
   ```sh
   mvn spring-boot:run
   ```

2. Deschideți browserul și accesați `http://localhost:8087`

3. Introduceți o solicitare de calcul în zona de text furnizată (de exemplu, „Calculați suma dintre 24,5 și 17,3”)

4. Faceți clic pe „Submit” pentru a procesa solicitarea

5. Consultați rezultatele, care vor include:
   - Analiza siguranței conținutului solicitării voastre
   - Rezultatul calculat (dacă solicitarea a fost sigură)
   - Analiza siguranței conținutului răspunsului botului
   - Orice avertismente de siguranță, dacă intrarea sau ieșirea a fost semnalată

Pentru exemplul de mai sus, un răspuns reușit ar trebui să afișeze rezultatul `41.8`
și ambele analize de siguranță. Formularea modelului poate varia. Dacă pornirea eșuează,
verificați variabilele de mediu și confirmați că calculatorul ascultă pe
portul 8080. Dacă verificarea sau apelurile către model eșuează, verificați punctul final relevant,
implementarea, acreditările și accesul la serviciu; nu divulgați acreditările când
partajați erori. Apăsați Ctrl+C în fiecare terminal pentru a opri ambele procese locale.
Ștergeți resursele cloud create doar pentru acest exercițiu după ce ați terminat.

## Verificare și continuare

**Verificare:** Înseamnă faptul că intrarea a trecut verificarea că răspunsul generat este sigur
sau că utilizatorul este autorizat să apeleze un instrument? Nu. Aplicația verifică
răspunsul separat, iar verificarea nu acordă permisiuni și nu garantează
siguranța.

Aplicația verifică solicitarea, apelează modelul și calculatorul pentru intrările acceptate
și verifică răspunsul. Exemplul este o demonstrație locală, nu o
limită de securitate pentru producție.
Reveniți la [exercițiul lecției](../../../README.md#exercise) sau continuați la
[cele mai bune practici](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->