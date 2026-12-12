# Nucleu fără stare în TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre negocierea modernă, metadatele per apel, handle-urile explicite și rutarea cu rotație
a rutării. Citiți [lecția și avertismentul privind identitatea disponibilă doar local](../../README.md)
înainte de a rula modul HTTP.

## Cerințe preliminare și configurare

Folosiți Node.js 26.14.0 și Python 3.13.17 pentru runnerul de teste din biblioteca standard.
În acest director:

```powershell
npm ci
npm run build
```

clientul modular/serverul/pachetele de bază sunt fixate la versiunea 2.4.0, adaptorul Node la
2.1.2, Zod la 4.6.7 și TypeScript la 6.0.3. Versiunea minimă acceptată pentru SDK-ul modular
este 2.0.0; exemplul folosește ținta mai nouă a depozitului.

Opțiunea `cross-spawn` fixează suprascrierea la commitul versiunii upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, urmând convenția depozitului
pentru dependența modificată de lansare a proceselor în Windows. npm verifică integritatea arhivei din
fișierul lock; nu este nevoie să ocoliți TLS.

## Rulați

```powershell
npm run client
```

Clientul testează un server STDIO real folosind negocierea automată, disponibilă doar în versiunile moderne.
Așteptați-vă la descoperire, la cele două nume de instrumente și la un rezultat care conține `guide`.

Pentru HTTP, mențineți acest server în execuție:

```powershell
npm start -- --http
```

Într-un alt terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Așteptați-vă să apară `guide` în rezultat. Testele verifică dacă replica returnată diferă
de replica de la creare. Opriți serverul cu Ctrl+C.

## Verificare

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Așteptați-vă la cinci teste reușite din `test_protocol.py`, apoi la un test reușit din
partajat `test_transcript.py`, precum și la două instrumente listate. Testele pornesc și opresc
propriile servere. Proveniența API-ului și limitele dovezilor sunt descrise în [lecție](../../README.md#inspector-and-source-provenance).

## De ce serverul învelește transportul STDIO

Specificația spune că un server **TREBUIE** să răspundă unei cereri a cărei versiune de protocol
nu o implementează, cu `UnsupportedProtocolVersionError` (`-32022`), și că
acceptă sau respinge fiecare cerere în mod independent
([Negocierea versiunii de protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK-ului 2.4.0 `serveStdio` verifică versiunea numai la deschiderea conexiunii.
După prima cerere modernă, transmite cererile ulterioare fără verificare.

`server.ts` Prin urmare, transmite un `VersionCheckedStdio` transport de mici dimensiuni către
`serveStdio`. Acesta returnează `-32022` pentru orice cerere care declară o versiune nesuportată
și transmite mai departe tot restul. Pasul din transcriptul partajat
`unsupported-version` eșuează fără acesta. Handlerul HTTP verifică deja fiecare
cerere, așa că nu are nevoie de un wrapper. Fișa de migrare
[TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
conține detaliile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->