# Intrare în mai multe runde în TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați cum să folosiți funcții helper de elicitation tipizate, stare semnată, introducerea explicită a datelor de către utilizator și o reîncercare
cu un ID nou. Citiți despre [limitele identității și ale protecției împotriva reluării](../../README.md#protect-continuation-state).

## Cerințe preliminare și configurare

Folosiți Node.js 26.14.0 și Python 3.13.17 pentru executorul de teste din biblioteca standard.
În acest director:

```powershell
npm ci
npm run build
```

clientul modular/serverul/pachetele de bază sunt fixate la versiunea 2.4.0, adaptorul Node la
versiunea 2.1.2, Zod la 4.6.7 și TypeScript la 6.0.3. Versiunea minimă acceptată de SDK-ul modular
este 2.0.0; acest exemplu folosește ținta mai nouă a depozitului.

Valoarea `cross-spawn` de suprascriere fixează versiunea de lansare upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, urmând convenția depozitului
pentru dependența modificată de pornire a proceselor în Windows. npm verifică integritatea arhivei din
fișierul lock; nu este necesară nicio ocolire TLS.

## Rulați

```powershell
npm run client
```

Așteptați `input_required: original request has ended`. Tastați `brief` când
vi se solicită. Tabloul `complete:` de conținut conține `brief note about MCP`.
Repetați cu `decline` sau `cancel`; așteptați un rezultat de eroare fără nicio notă.

Pentru HTTP, lăsați acest server să ruleze:

```powershell
npm start -- --http
```

Într-un alt terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interacțiunea este aceeași. Opriți serverul cu Ctrl+C.

## Verificați

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Așteptați-vă la cinci teste reușite și la instrumentul `preview_note` . Testele pornesc și opresc
propriile servere. Inspector verifică descoperirea; testele clientului SDK exercită
întregul schimb. Consultați [sursele API și dovezile](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->