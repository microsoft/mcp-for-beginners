# Implementarea Azure Content Safety cu MCP

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].
Aplicați cerințele actuale de [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [bune practici oficiale de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Descrie un model de integrare, nu o implementare Azure SDK care poate fi executată.
Exemplul local de autorizare care însoțește materialul nu implementează nicio resursă Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință de design intermediară. **Timp estimat:** 20 de minute,
fără timpul de configurare.

**Cerințe preliminare:** Citiți [conceptele Azure Content Safety](./azure-content-safety.md)
și parcurgeți [lecția de securitate](./README.md). **Middleware** este cod care
rulează ca parte a procesării solicitărilor; un **clasificator** analizează conținutul pentru
riscuri potențiale. Rezultatul unui clasificator nu conferă autorizare. Consultați
[termenii avansați](./README.md#terms-for-the-advanced-references) pentru terminologia
solicitărilor OAuth. Această pagină descrie unde trebuie efectuate verificările; nu este o
implementare executabilă cu Azure SDK. Folosiți ghidul de pornire rapidă Azure din link pentru configurarea serviciului.

## Obiective de învățare

După ce citiți această referință de design, veți putea:

- Plasați inspecția conținutului și autorizarea într-un flux de solicitare.
- Descrieți ce trebuie făcut când expiră o verificare obligatorie de inspecție.

> **Risc MCP OWASP abordat**: [MCP06 - Subversiunea fluxului de intenție](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Pentru a întări securitatea MCP împotriva injecției de prompturi, otrăvirii uneltelor și altor vulnerabilități specifice AI, este recomandată integrarea Azure Content Safety. Acest ghid de implementare este aliniat cu [Atelierul Summiturilor de Securitate MCP (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: Securitatea I/O.

## Integrarea cu serverul MCP

Pentru a integra Azure Content Safety cu serverul MCP, adăugați filtrul de siguranță a conținutului ca middleware în procesul dvs. de procesare a cererilor:

1. Inițializați filtrul la pornirea serverului.
2. Autentificați fiecare solicitare, validați domeniile de aplicare și argumentele și verificați
   `Host`, `Origin`, rezervate `_meta`, precum și antetele HTTP oglindite.
3. Inspectați conținutul de neîncredere înainte de executarea instrumentelor. Păstrați permisiunile operațiunilor
   independente de decizia clasificatorului de conținut.
4. Inspectați conținutul de ieșire înainte de a-l returna, inclusiv conținutul obținut
   de la instrumentele din aval. Păstrați structura protocolului `resultType` de tip anvelopă.
5. Înregistrați evenimentele de siguranță cu datele sensibile redactate și alertați cu privire la încălcările politicilor, fără a
   înregistra tokenuri, date cu caracter personal sau conținut sensibil brut.
6. În cazul unui eșec al inspecției, opriți acțiunea protejată și returnați o eroare
   explicită. Nu continuați niciodată ca și cum verificarea de siguranță ar fi trecut.

MCP `2026-07-28` nu are o negociere de inițializare sau o sesiune de protocol. Folosiți
`server/discover` și argumente explicite sau handle-uri asociate principalului. Pentru
MRTR, reautorizați și inspectați conținutul la fiecare reîncercare; verificați protejat
`requestState` înainte de a-l utiliza. Consultați
[lista de verificare a modelului de solicitare](./README.md#secure-the-current-request-model).

Inspectarea conținutului poate ajuta la identificarea textului nesigur sau adversarial, dar nu poate
garanta detectarea otrăvirii instrumentelor, exfiltrării datelor sau a conținutului dăunător.
Folosiți verificări ale integrității instrumentelor, controale de acces și gestionarea rezultatelor ca măsuri distincte de
apărare.

## Verifică un scenariu de eșec

Să presupunem că serviciul de inspecție nu răspunde în intervalul alocat înainte ca un instrument să efectueze o acțiune
pe care politica ta îi impune instrumentului să o inspecteze. Oprește acea acțiune și returnează o
eroare explicită în loc să tratezi expirarea timpului ca pe un rezultat care a trecut verificarea. Reîncearcă numai
după ce este autorizată o nouă solicitare și inspecția reușește.

## Cele mai bune practici pentru integrarea Azure Content Safety

1. **Liste de blocare personalizate**: Creați liste de blocare personalizate special pentru tiparele de injectare MCP
2. **Ajustarea severității**: Ajustați pragurile de severitate în funcție de cazul dvs. specific de utilizare și de toleranța la risc
3. **Acoperire cuprinzătoare**: Aplicați verificări de siguranță a conținutului tuturor intrărilor și ieșirilor
4. **Memorare în cache**: Cheiați rezultatele inspecției după conținut, politică/versiunea modelului și
   limita locatarului. Respectați `ttlMs`/`cacheScope` pentru rezultatele MCP; nu reutilizați
   conținutul memorat în cache sau deciziile de autorizare ale unui alt principal.
5. **Comportamentul în caz de eșec**: Blocați implicit operațiunile care necesită inspecție
   atunci când serviciul expiră sau este indisponibil; returnați o eroare explicită
6. **Feedbackul utilizatorilor**: Oferiți utilizatorilor feedback clar atunci când conținutul este blocat din motive de siguranță
7. **Îmbunătățire continuă**: Actualizați periodic listele de blocare și tiparele în funcție de amenințările emergente

Clasificatoarele nu împiedică în mod fiabil toate injecțiile de prompt. Tratați conținutul acceptat
ca nefiind de încredere, aplicați principiul privilegiului minim și restricționați accesul la sistemul de fișiere după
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

Inspectați conținutul ca pe un strat separat și opriți acțiunile protejate atunci când o inspecție necesară
eșuează. Continuați să autorizați solicitările și să restricționați accesul la instrumente.

## Ce urmează

- Anterior: [Concepte Azure Content Safety](./azure-content-safety.md)
- Reveniți la: [Lecția de securitate](./README.md)
- Continuați parcursul de bază: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->