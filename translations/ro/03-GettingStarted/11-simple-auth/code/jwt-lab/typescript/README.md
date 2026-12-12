# Învață despre revendicările JWT semnate în TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest exercițiu local semnează și verifică un token web JSON (JWT) folosind un secret fix
cu scop didactic. Nu pornește un server MCP și nu implementează OAuth. Nu folosi
secretul sau tokenurile generate pentru autentificare reală.

## Ce vei învăța

Semnează un JWT și inspectează declarațiile returnate la verificare.

## Cerințe preliminare

Folosește Node.js 26.14.0 LTS și parcurge
[lecția despre autentificare](../../../README.md) mai întâi. Din acest director,
instalează dependențele blocate:

```sh
npm ci
```

## Execută codul

```sh
npm run build
```

```sh
npm start
```

Rezultatul conține un token generat și declarațiile decodificate. Orele emiterii și expirării
variază. Dacă verificarea eșuează, consultă eroarea afișată de program; nu
distribui acreditări sau tokenuri reale când ceri ajutor.

## Concepte

Un JWT conține declarații, precum un subiect și o dată de expirare. Semnătura sa ajută la detectarea
modificărilor acestor declarații; semnarea unui token nu implementează autentificarea OAuth.

## Verifică-ți înțelegerea

Ar trebui să folosești secretul fix din acest laborator pentru autentificare reală? Nu. Este
doar o valoare didactică.

## Rezumat

Exemplul semnează și verifică un token didactic cu un secret partajat.

## Ce urmează

Explorează [soluția locală de autorizare JWT](../../../solution/typescript/README.md),
care folosește un secret generat și verifică domeniul de autorizare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->