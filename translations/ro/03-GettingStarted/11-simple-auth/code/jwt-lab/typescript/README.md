# Învățați despre revendicările JWT semnate în TypeScript

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest exercițiu local semnează și verifică un token JSON Web (JWT) folosind un secret cu valoare fixă
destinat instruirii. Nu pornește un server MCP și nu implementează OAuth. Nu folosiți
secretul sau tokenurile generate pentru autentificare reală.

## Ce veți învăța

Semnați un JWT și inspectați revendicările returnate de verificare.

## Cerințe preliminare

Folosiți Node.js 26.14.0 LTS și consultați mai întâi lecția despre
[autentificare](../../../README.md) mai întâi. Din acest director,
instalați dependențele fixate:

```sh
npm ci
```

## Rulați codul

```sh
npm run build
```

```sh
npm start
```

Rezultatul conține un token generat și revendicările decodificate. Momentele emiterii și expirării
variază. Dacă verificarea eșuează, consultați eroarea afișată de program; nu
divulgați date de autentificare sau tokenuri reale când cereți ajutor.

## Concepte

Un JWT conține revendicări, precum un subiect și o dată de expirare. Semnătura sa ajută la detectarea
modificărilor acestor revendicări; semnarea unui token nu implementează autentificarea OAuth.

## Verificați-vă cunoștințele

Ar trebui să folosiți secretul fix din acest laborator pentru autentificare reală? Nu. Este
doar o valoare didactică.

## Rezumat

Exemplul semnează și verifică un token didactic cu un secret partajat.

## Ce urmează

Explorați [soluția locală de autorizare JWT](../../../solution/typescript/README.md),
care folosește un secret generat și verifică domeniul de autorizare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->