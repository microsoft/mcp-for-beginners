# Dovezi privind migrarea Modulului 02

Observat la **3 decembrie 2026 (UTC)**. Acest raport acoperă
lecțiile în limba engleză din Modulul 02 și `samples/cimd-dcr-auth`, nu întregul curriculum.
Migrarea se bazează pe actualizarea separată a dependențelor din
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Nu unește, nu modifică și nu înlocuiește acel pull request.

## Țintă și proveniență

- Protocol: [MCP `2026-07-28`][spec], cea mai recentă revizie stabilă oficială
  observată la data validării.
- Mediu de execuție: Node.js **26.14.0**, npm **11.21.3**.
- SDK-ul oficial TypeScript: server/client/core **2.4.0**, adaptor Node
  **2.1.2**, adaptor Express **2.0.2**.
- Inspector: **2.17.0**, compilat din codul sursă oficial al versiunii, la commitul
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI-ul compilat `--version` returnează `2.17.0`.

Exemplul respectă declarațiile SDK verificate și următoarele surse din amonte:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([fabrica modernă de servire][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([înregistrarea primitivă și provocările de autorizare a domeniului de acces][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestrarea OAuth și asocierea emitentului][oauth]).

Acestea sunt referințe la surse, nu afirmații că exemplul cursului este copiat
dintr-un exemplu din amonte. Testele cursului sunt cod original de integrare.

## Rezultatele comenzilor native

Rulați din `02-Security/samples/cimd-dcr-auth` cu mediul de execuție de mai sus:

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
| Compilare strictă TypeScript | Reușită |
| Teste native | 21 reușite, inclusiv cele 12 teste originale |
| Integrare cu CLI-ul Inspector real | 1 reușit: listarea instrumentelor, apelarea ambelor instrumente |
| Audit npm nativ anterior | Cod de ieșire 0; nu au fost raportate probleme |
| Reîmprospătarea finală a auditului | NEVERIFICAT: HTTP 429; eșec direct al TLS la registru |

`test:inspector` necesită `INSPECTOR_CLI` pentru a indica punctul de intrare al CLI-ului instalat sau compilat din sursă, versiunea 2.17.0. Acesta rulează acel fișier cu același executabil Node
ca și runnerul de teste. Nu instalează Inspector la nivel global și nu
folosește acreditările OAuth salvate ale unei persoane.
Artefactul npm al Inspector nu a fost validat: registrul configurat

nu a furnizat artefactul 2.17.0 în timpul pregătirii auditului. Executarea cu succes
aici este o dovadă pentru
compilarea din sursă **oficială**, nu o dovadă
că `npx` rezolvă acea versiune în fiecare registru.

Reîmprospătarea finală a avizelor de securitate de la registrul configurat a returnat HTTP
`429 Too Many Requests`. O solicitare separată către `registry.npmjs.org` a eșuat
la negocierea TLS; verificarea TLS nu a fost dezactivată. Un audit anterior reușit
nu a raportat probleme, dar niciuna dintre cele două reîmprospătări eșuate nu constituie un audit fără probleme.

## Ce testează testele

Serverul de resurse folosește aceeași fabrică de aplicații și același verificator JWT în
teste și la pornirea normală. Nu există o ocolire a autentificării în producție.
Emitentul izolat există numai sub `test/` și generează chei de semnare noi
pentru fiecare fixture.

- HTTP real `server/discover`, `tools/list`, precum și ambele `tools/call`
  operațiuni; metadate moderne ale solicitărilor și antete oglindite.
- `resultType: "complete"`, descoperire privată/indicii pentru stocarea în cache a listei, versiuni
  nesuportate `-32022`, respingerea inițializării vechi și `405` pentru
  operațiunile GET de tip sesiune/și DELETE.
- Verificarea JWT, comportamentul pentru autorizare lipsă sau malformată, expirare, emitent,
  audiență, identitatea clientului, domenii de acces, Host și Origin.
- `403 insufficient_scope` cu o provocare de autorizare a domeniului de acces care poate fi descoperită înainte ca
  `greet` să fie executat; `registration-info` rămâne disponibil pentru apelanții verificați.
- Schimb oficial de cod de autorizare S256, cu indicatori de resurse, prin SDK.
  Emitentul de test asociază codul cu provocarea, clientul, URI-ul de redirecționare
  și resursa, apoi emite un JWT real acceptat de serverul de resurse.
- Verificări ale emitentului conform RFC 9207 înainte de schimb, compararea exactă a emitentului și
  înregistrarea asociată emitentului la selectarea altui server de autorizare.
- Solicitarea DCR/compatibilitatea răspunsului, identificatorul CIMD/structura documentului și
  păstrarea eșecurilor serviciului ca erori, nu ca
  autentificare reușită sau soluție de rezervă pentru un token de utilizator nevalid.

Acest exemplu nu anunță resurse, solicitări, abonamente, identificatori ai stării aplicației sau interacțiuni
MRTR. Cerințele lor de securitate sunt explicate în lecții, nu prezentate ca acoperire implementată de teste.
Documentație și limitele acoperirii

## Toate cele șase lecții de securitate în limba engleză și README-ul exemplului identifică revizia țintă

și sursele actuale privind autorizarea și
securitatea. Referința furnizată/reparațiile linkurilor sunt incluse. Traducerile și imaginile traduse nu s-au modificat;
fluxul de traducere trebuie să le regenereze pornind de la aceste surse în limba engleză.
Sursele traducerii, relativ la

Verificarea standard a sintaxei Markdown cu reguli de domeniu restrâns rămâne `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

cu erori **din cauza formatării existente:** 659 de probleme față de 666 în baza de referință de securitate nemodificată, în
cele șapte documente originale. O comparație separată, fără a lua în calcul lungimea liniilor,
identifică 272 față de 278 de probleme. Migrarea nu pretinde că verificarea sintaxei
a fost curățată și nici nu dezactivează regulile de verificare la nivelul întregului depozit.
Auditul linkurilor Markdown cu reguli de domeniu restrâns a rezolvat toate cele 37 de linkuri către fișiere locale și a verificat

ancorele noului model de solicitare. Dintre cele 77 de adrese URL externe distincte, 75 au răspuns
cu succes. Pagina ISO 27001 a returnat HTTP 403, iar articolul Microsoft
Tech Community despre API Management la care se face trimitere a returnat HTTP 400; ambele sunt
neverificate
**nu au fost confirmate ca defecte și nici considerate în mod tacit reușite.**, Linkurile HTML brute, URL-urile din blocurile de cod și ancorele fără legătură nu au
făcut parte din această verificare.
Testele OAuth simulează consimțământul și redirecționările cu un emitent local, accesibil prin loopback.

Nu sunt un test în browser cu un furnizor real de identitate.
Găzduirea CIMD publică prin HTTPS/și preluarea documentelor, consimțământul real al utilizatorilor, setările tabloului de bord al furnizorului,
politica privind tokenurile de reîmprospătare, implementarea în cloud și aplicarea regulilor pentru
traficul de ieșire/împotriva SSRF în producție rămân
neverificate **Folosiți un furnizor de autorizare întreținut**. și aplicați recomandările
actuale privind autorizarea [și][auth] securitatea [înainte de implementare.][security]
Auditul dependențelor este rezultatul unui manager de pachete la un anumit moment, nu o

certificare de securitate, o soluționare a alertelor GitHub sau un audit al comportamentului fiecărui
instrument. Înregistrările brute ale alertelor și datele private de audit nu sunt incluse
în acest raport public.
Dovezi privind migrarea Modulului 02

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