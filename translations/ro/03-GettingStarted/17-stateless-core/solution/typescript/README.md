# Nucleu fără stare în TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Învață negocierea modernă, metadatele per apel, handle-urile explicite și rutarea round-robin
Citește [lecția și avertismentul privind identitatea exclusiv locală](../../README.md)
înainte de a rula modul HTTP.

## Cerințe preliminare și configurare

Folosește Node.js 26.14.0 și Python 3.13.17 pentru executorul de teste din biblioteca standard.
În acest director:

```powershell
npm ci
npm run build
```

Pachetele modulare de client/server/nucleu sunt fixate la versiunea 2.4.0, adaptorul Node la
versiunea 2.1.2, Zod la versiunea 4.6.7 și TypeScript la versiunea 6.0.3. Nivelul minim de suport al SDK-ului modular
este 2.0.0; exemplul folosește ținta mai nouă a depozitului.

Suprascrierea `cross-spawn` fixează commitul versiunii upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, conform convenției depozitului
pentru dependența modificată de lansare a proceselor în Windows. npm verifică integritatea arhivei din
fișierul lock; nu este necesară ocolirea TLS.

## Rulează

```powershell
npm run client
```

Clientul testează un server STDIO real cu negocierea automată exclusiv modernă.
Așteaptă-te la descoperire, la cele două nume de instrumente și la un rezultat care conține `guide`.

Pentru HTTP, lasă acest server să ruleze:

```powershell
npm start -- --http
```

Într-un alt terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Așteaptă-te la `guide` în rezultat. Testele verifică dacă replica returnată diferă
de replica creată. Oprește serverul cu Ctrl+C.

## Verificare

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Așteaptă-te la cinci teste reușite din `test_protocol.py`, apoi la un test reușit din
partajat `test_transcript.py`, și la două instrumente listate. Testele pornesc și opresc
propriile servere. Proveniența API-ului și limitele dovezilor sunt prezentate în [lecție](../../README.md#inspector-and-source-provenance).

## De ce serverul învelește transportul STDIO

Specificația spune că un server **MUST** răspundă unei cereri a cărei versiune de protocol nu o
implementează cu `UnsupportedProtocolVersionError` (`-32022`)și că
acceptă sau respinge fiecare cerere în mod independent
([Negocierea versiunii protocolului](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK-ului 2.4.0 `serveStdio` verifică versiunea doar la deschiderea conexiunii.
După prima cerere modernă, transmite cererile ulterioare mai departe fără verificare.

`server.ts` Prin urmare, transmite un `VersionCheckedStdio` transport mic către
`serveStdio`. Returnează `-32022` pentru orice cerere care declară o versiune nesuportată
și transmite mai departe toate celelalte cereri. Pasul din transcrierea comună
`unsupported-version` eșuează fără acesta. Handlerul HTTP verifică deja fiecare
cerere, așadar nu are nevoie de un wrapper. Fișa de migrare pentru
[TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
conține detaliile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->