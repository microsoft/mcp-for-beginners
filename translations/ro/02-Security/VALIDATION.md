# Dovezi privind migrarea modulului 02

Constatat la **3 decembrie 2026 (UTC)**. Acest raport acoperă lecțiile în limba engleză
lecțiile modulului 02 și `samples/cimd-dcr-auth`, nu întregul program de studiu.
Migrarea se bazează pe actualizarea separată a dependențelor din
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Nu unește, nu modifică și nu înlocuiește acel pull request.

## Țintă și proveniență

- Protocol: [MCP `2026-07-28`][spec]cea mai recentă revizie oficială stabilă
  observată la data validării.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- SDK-ul oficial TypeScript: server/client/core **2.4.0**, adaptorul Node
  **2.1.2**, adaptorul Express **2.0.2**.
- Inspector: **2.17.0**, compilat din sursa versiunii oficiale, la commitul
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI-ul compilat `--version` returnează `2.17.0`.

Exemplul respectă declarațiile verificate ale SDK-ului și aceste surse din amonte:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([fabrica modernă de servire][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([înregistrarea primitivelor și provocările de domeniu][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestrarea OAuth și asocierea emitentului][oauth]).

Acestea sunt referințe la surse, nu afirmații că exemplul cursului este copiat
dintr-un exemplu din amonte. Testele cursului sunt cod original de integrare.

## Rezultatele comenzilor native

Rulați din `02-Security/samples/cimd-dcr-auth` cu runtime-ul de mai sus:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Verificare | Rezultat observat |
| --- | --- |
| Instalare cu fișierul de blocare curat | Reușită |
| Compilare TypeScript strictă | Reușită |
| Teste native | 21 reușite, inclusiv cele 12 teste originale |
| Integrare reală cu CLI-ul Inspector | 1 reușit: enumerarea instrumentelor, apelarea ambelor instrumente |
| Audit npm nativ anterior | Cod de ieșire 0; nu au fost găsite probleme |
| Reîmprospătare finală a auditului | NEVERIFICAT: HTTP 429; eroare TLS directă la registru |

`test:inspector` necesită `INSPECTOR_CLI` pentru a indica punctul de intrare CLI Inspector 2.17.0 instalat sau compilat din sursă. Acesta rulează acel fișier cu același executabil Node
ca executantul testelor. Nu instalează Inspector la nivel global și nu
folosește acreditările OAuth salvate ale unei persoane.
Execuția reușită aici este o dovadă pentru

Artefactul npm al Inspector nu a fost validat: registrul configurat
nu a furnizat artefactul 2.17.0 în timpul pregătirii auditului. Compilarea
oficială din sursă **compilarea din sursă**, nu este o dovadă
că `npx` rezolvă acea versiune în fiecare registru.

Reîmprospătarea finală a recomandărilor de securitate de la registrul configurat a returnat HTTP
`429 Too Many Requests`. O solicitare separată către `registry.npmjs.org` a eșuat
la negocierea TLS; verificarea TLS nu a fost dezactivată. Un audit anterior reușit
nu a găsit nicio problemă, dar niciuna dintre reîmprospătările eșuate nu reprezintă un audit curat.

## Ce testează testele

Serverul de resurse folosește aceeași fabrică de aplicații și același verificator JWT în
teste și la pornirea normală. Nu există nicio ocolire a autentificării în producție.
Emitentul izolat există doar sub `test/` și generează chei de semnare noi
pentru fiecare dispozitiv de testare.

- HTTP real `server/discover`, `tools/list`, precum și ambele `tools/call`
  operațiuni; metadate moderne ale solicitărilor și antete oglindite.
- `resultType: "complete"`, descoperire privată/indicii de memorare în cache pentru listă, versiune
  nesuportată `-32022`, respingerea inițializării moștenite și `405` pentru
  operațiunile GET de tip sesiune/și DELETE.
- Verificarea JWT, autorizarea absentă sau malformată, expirarea, emitentul,
  audiența, identitatea clientului, domeniile, comportamentul Host și Origin.
- `403 insufficient_scope` cu o provocare de domeniu detectabilă înainte ca
  `greet` să ruleze; `registration-info` rămâne disponibilă apelanților verificați.
- Schimb de cod de autorizare S256 al SDK-ului oficial, cu indicatori de resurse.
  Emitentul de test leagă codul de provocarea sa, client, URI-ul de redirecționare
  și resursă, apoi emite un JWT real acceptat de serverul de resurse.
- Verificările emitentului conform RFC 9207 înainte de schimb, compararea exactă a emitentului și
  înregistrarea asociată emitentului la selectarea altui server de autorizare.
- Solicitare DCR/compatibilitatea răspunsului, identificatorul CIMD/structura documentului și
  păstrarea eșecurilor serviciului ca erori, nu ca autentificări
  reușite sau ca soluții de rezervă pentru tokenuri de utilizator nevalide.

Acest exemplu nu anunță resurse, solicitări, abonamente, identificatori de stare ai aplicației sau interacțiuni
MRTR. Cerințele lor de securitate sunt explicate în lecții, nu prezentate ca acoperire
a testelor implementată.

## Documentație și limitele acoperirii

Toate cele șase lecții de securitate în limba engleză și fișierul README al exemplului indică revizia țintă
și sursele actuale privind securitatea autorizării/. Sunt incluse remedierile linkurilor de referință furnizate.
Traducerile și imaginile traduse nu au fost modificate;
fluxul de lucru pentru traducere trebuie să le regenereze din aceste surse în limba engleză.

Surse pentru traducere, în raport cu `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Verificarea standard a lint-ului Markdown, limitată la domeniul stabilit, continuă să **eșueze** din cauza formatării existente:
659 de probleme față de 666 în baza de referință de securitate nemodificată, în cele
șapte documente originale. O comparație separată, fără a lua în calcul lungimea rândurilor,
arată 272 față de 278 de probleme. Migrarea nu pretinde că rezultatul lint-ului este curat
și nu suprimă regulile lint la nivelul întregului depozit.

Auditul limitat al linkurilor Markdown a rezolvat toate cele 37 de linkuri locale către fișiere și a verificat
ancorele noului model de solicitare. Dintre cele 77 de URL-uri externe distincte, 75 au răspuns
cu succes. Pagina ISO 27001 a returnat HTTP 403, iar articolul Microsoft
Tech Community despre API Management asociat a returnat HTTP 400; ambele sunt
**neverificate**, , nu confirmate ca fiind defecte și nici considerate în mod tacit reușite.
Linkurile HTML brute, URL-urile din blocurile de cod și ancorele fără legătură nu au
făcut parte din această verificare.

Testele OAuth simulează consimțământul și redirecționările cu un emitent cu buclă locală.
Nu sunt un test într-un browser cu un furnizor real de identitate./Găzduirea și preluarea CIMD prin HTTPS public,
consimțământul real al utilizatorului, setările tabloului de bord ale furnizorului,
politica pentru tokenurile de reîmprospătare, implementarea în cloud și aplicarea/restricțiilor de trafic de ieșire pentru SSRF în producție
rămân **neverificate**. Folosiți un furnizor de autorizare întreținut
și aplicați [recomandările actuale privind autorizarea][auth] și [recomandările de securitate][security]
înainte de implementare.

Auditul dependențelor este un rezultat al managerului de pachete la un anumit moment, nu o
certificare de securitate, o soluționare a alertelor GitHub sau un audit al comportamentului fiecărui
instrument. Înregistrările brute ale alertelor și datele private de audit nu sunt incluse
în acest raport public.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->