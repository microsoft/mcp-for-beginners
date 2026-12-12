# Implementarea Azure Content Safety cu MCP

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].
Respectați cerințele actuale [de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [bunele practici oficiale de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Descrie un model de integrare, nu o implementare Azure SDK executabilă.
Exemplul local de autorizare asociat nu creează resurse Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință de design pentru nivel intermediar. **Timp estimat:** 20 de minute,
fără timpul de configurare.

**Cerințe preliminare:** Citiți [conceptele privind siguranța conținutului Azure](./azure-content-safety.md)
și parcurgeți [lecția de securitate](./README.md). **Middleware** este cod care
rulează ca parte a procesării cererilor; un **clasificator** analizează conținutul pentru
riscuri potențiale. Rezultatul unui clasificator nu acordă autorizare. Consultați
[termenii avansați](./README.md#terms-for-the-advanced-references) pentru OAuth
termenii privind cererile. Această pagină descrie unde trebuie plasate verificările; nu este o implementare executabilă a
Azure SDK. Pentru configurarea serviciului, utilizați ghidul de pornire rapidă Azure indicat.

## Obiective de învățare

După ce citiți această referință de design, veți putea:

- Plasați inspecția conținutului și autorizarea într-un flux de solicitare.
- Descrieți ce trebuie făcut atunci când expiră timpul alocat unei verificări obligatorii de inspecție.

> **Risc MCP OWASP abordat**: [MCP06 - Subversiunea fluxului de intenție](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Pentru a întări securitatea MCP împotriva injecției de prompturi, otrăvirii uneltelor și altor vulnerabilități specifice AI, este recomandată integrarea Azure Content Safety. Acest ghid de implementare este aliniat cu [Atelierul Summiturilor de Securitate MCP (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: Securitatea I/O.

## Integrarea cu serverul MCP

Pentru a integra Azure Content Safety cu serverul MCP, adăugați filtrul de siguranță a conținutului ca middleware în procesul dvs. de procesare a cererilor:

1. Inițializați filtrul la pornirea serverului.
2. Autentificați fiecare solicitare, validați domeniile de aplicare și argumentele și verificați
   `Host`, `Origin`, rezervate `_meta`, și antetele HTTP oglindite.
3. Inspectați conținutul de încredere înainte de executarea instrumentului. Mențineți permisiunile operațiunilor
   independente de decizia clasificatorului de conținut.
4. Inspectați conținutul de ieșire înainte de a-l returna, inclusiv conținutul obținut
   de la instrumentele din aval. Păstrați învelișul `resultType` protocolar.
5. Înregistrați evenimentele de siguranță redactate și alertați în cazul încălcărilor politicii fără
   a înregistra tokenuri, date cu caracter personal sau conținut sensibil brut.
6. În cazul unui eșec al inspecției, opriți acțiunea protejată și returnați în mod explicit o
   eroare. Nu continuați niciodată ca și cum verificarea de siguranță ar fi fost trecută.

MCP `2026-07-28` nu are o negociere de inițializare sau o sesiune de protocol. Folosiți
`server/discover` și argumente explicite sau handle-uri asociate principalului. Pentru
MRTR, reautorizați și inspectați conținutul la fiecare reîncercare; verificați dacă este protejat
`requestState` înainte de a-l utiliza. Consultați
[lista de verificare a modelului de solicitare](./README.md#secure-the-current-request-model).

Inspecția conținutului poate ajuta la identificarea textului nesigur sau ostil, dar nu poate
garanta detectarea otrăvirii instrumentelor, a exfiltrării datelor sau a conținutului dăunător.
Folosiți verificări ale integrității instrumentelor, controale de acces și gestionarea rezultatelor ca măsuri de apărare separate
.

## Verificați o cale de eșec

Să presupunem că serviciul de inspecție expiră înainte ca un instrument să efectueze o acțiune
pe care politica dvs. îi cere instrumentului să o inspecteze. Opriți acțiunea și returnați o
eroare explicită în loc să considerați expirarea drept un rezultat reușit. Reîncercați numai
după ce o nouă solicitare este autorizată și inspecția reușește.

## Cele mai bune practici pentru integrarea Azure Content Safety

1. **Liste de blocare personalizate**: Creați liste de blocare personalizate, concepute special pentru tiparele de injectare MCP
2. **Ajustarea nivelurilor de severitate**: Ajustați pragurile de severitate în funcție de cazul dvs. specific de utilizare și de toleranța la risc
3. **Acoperire cuprinzătoare**: Aplicați verificări de siguranță a conținutului tuturor intrărilor și ieșirilor
4. **Memorarea în cache**: Asociați rezultatele inspecției cu conținutul și politica/versiunea modelului și
   limita tenantului. Respectați `ttlMs`/`cacheScope` pentru rezultatele MCP; nu reutilizați
   conținutul din cache sau deciziile de autorizare ale altui principal.
5. **Comportamentul în caz de eșec**: Blocați în mod implicit operațiile care necesită inspecție
   dacă serviciul expiră sau nu este disponibil; returnați o eroare explicită
6. **Feedback de la utilizatori**: Oferiți utilizatorilor feedback clar atunci când conținutul este blocat din motive de siguranță
7. **Îmbunătățire continuă**: Actualizați periodic listele de blocare și tiparele în funcție de amenințările emergente

Clasificatoarele nu împiedică în mod fiabil toate injecțiile de prompt. Tratați orice element acceptat
drept conținut nesigur, aplicați principiul privilegiului minim, restricționați accesul la sistemul de fișiere după
rezolvarea legăturilor simbolice și păstrați aprobarea umană pentru acțiunile sensibile.

## Resurse suplimentare

### Ghid de securitate MCP OWASP
- [Ghidul de securitate MCP Azure OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - Top 10 complet OWASP MCP cu implementare Azure
- [MCP06 - Injecția de prompturi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Modele detaliate de atenuare a injecției de prompturi
- [Atelierul Summitului de Securitate MCP](https://azure-samples.github.io/sherpa/) - Camp 3 hands-on: Securitatea I/O acoperă siguranța conținutului

### Documentație Azure
- [Prezentare generală Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Documentația Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Quickstart Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Concluzie

Inspectați conținutul ca pe un nivel separat și opriți acțiunile protejate atunci când o inspecție necesară
eșuează. Continuați să autorizați solicitările și să restricționați accesul la instrumente.

## Ce urmează

- Anterior: [Concepte despre Azure Content Safety](./azure-content-safety.md)
- Reveniți la: [Lecția de securitate](./README.md)
- Continuați parcursul principal: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->