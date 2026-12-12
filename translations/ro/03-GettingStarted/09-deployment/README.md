# Implementarea serverelor MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Estimare de planificare:** 60–120 de minute, fără a include configurarea
și provisionarea. **Cerință preliminară:** [Testarea](../08-testing/README.md) și etapa de
securitate descrisă în [traseul de învățare](../README.md#your-learning-path).

**Parcurs:** [Anterior: Testare](../08-testing/README.md) |
[Următorul: Implementare practică](../../04-PracticalImplementation/README.md).

Pregătiți un server MCP actual înainte de a alege o platformă de găzduire. O actualizare de pachet
nu este suficientă de una singură: clienții implementați trebuie să folosească mecanisme moderne de descoperire și
să trimită metadatele solicitării și antetele de rutare HTTP la fiecare apel.

## Obiective de învățare

- Alegeți între un subproces local și un serviciu de rețea.
- Împachetați într-un container un server actual inclus în depozitul de cod.
- Identificați controalele de autorizare și de rețea necesare înainte de implementarea în cloud.

## Subprocese locale

O gazdă stdio pornește serverul singură. Construiți
[primul server TypeScript](../01-first-server/solution/typescript/README.md)
cu Node.js 26.14.0 LTS:
Rulați aceste comenzi din `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configurați gazda să lanseze `node` cu calea absolută către `build/index.js`.
Folosiți o gazdă care acceptă `2026-07-28`; clienții personalizați trebuie să fixeze acea revizie.
Nu trimiteți diagnosticele de pornire la stdout.

## Containere HTTP locale

Folosiți versiunea inclusă în depozit a [calculatorului Java](../samples/java/calculator/README.md),
care implementează MCP modern, nu un server meteo vechi și fără legătură.
Dockerfile-ul său se construiește pe baza Java 25, cu Maven 3.9.16.

Din `03-GettingStarted/samples/java/calculator`, rulați:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Suprascrierea adresei permite serviciului să primească trafic **în interiorul containerului**.
Portul gazdei rămâne accesibil numai prin loopback. Nu modificați maparea portului gazdei la
`0.0.0.0` și nu îl publicați pe internet: acest calculator local nu este un
serviciu la distanță autentificat.

Conectează Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Streamable HTTP modern utilizează solicitări POST autonome, nu `/sse`,
`initialize`, ID-uri de sesiune sau un flux GET separat pentru notificări. SDK-ul
setează `MCP-Protocol-Version`, `Mcp-Method`, iar, pentru operațiunile cu nume,
`Mcp-Name`, în concordanță cu corpul JSON-RPC.

## Implementare în cloud

Serviciile pentru containere, Kubernetes și platformele serverless potrivite pot găzdui
același protocol. Înainte de a expune acest exemplu local, implementați și verificați:

1. HTTPS și autorizarea conform
   [cerințelor actuale de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Politici exacte privind Host și Origin de încredere pentru endpointul implementat.
1. Stocarea secretelor, validarea audienței tokenurilor și autorizarea pentru fiecare operațiune.
1. Limite pentru cereri, anulare, timeout-uri, verificări de stare și înregistrarea în stderr sau telemetrie.
1. Stocare durabilă partajată pentru handle-uri explicite ale aplicației, atunci când este necesar, cu
   legarea de apelant, expirare și autorizare pentru fiecare operațiune.

Nu utilizați sesiunile de protocol ca identitate sau pentru autorizare. Configurați
clientul pentru implementarea în producție `/mcp` endpointul și verificați descoperirea, fiecare instrument expus
respingerea antetului de rutare și eroarea pentru o versiune nesuportată `-32022`.

**Limite de validare:** testele locale de protocol Java se execută fără resurse cloud.
Construirea imaginilor Docker, furnizarea platformei, ingressul public și autorizarea în cloud live
încă trebuie verificate în mediul dumneavoastră.
Nicio implementare în cloud sau creare de resurse facturabile nu face parte din acest exercițiu.

## Depanare

Dacă containerul local nu poate porni, verificați ieșirea Docker și dacă portul
8080 este deja utilizat. Dacă Inspector nu se poate conecta, verificați dacă containerul
rulează și dacă portul gazdă este asociat interfeței loopback.

## Verifică-ți înțelegerea

1. De ce exemplul containerului mapează portul gazdei la `127.0.0.1`?
2. Este o sesiune de protocol MCP un mecanism de autentificare?

Legarea la loopback limitează accesul de pe alte gazde. Sesiunile de protocol nu sunt
un mecanism de autentificare; aplicați autorizarea pentru fiecare operațiune.

## Rezumat

Rulați servere locale cu expunere limitată și verificați transportul și autorizarea
controalelor înainte de a implementa un server pentru acces de la distanță.

## Resurse suplimentare

- [Prezentare generală Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Cerințe de transport MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Ce urmează

Continuați la [implementarea practică](../../04-PracticalImplementation/README.md).
Pentru o aprofundare opțională, explorați [subiecte avansate despre servere](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->