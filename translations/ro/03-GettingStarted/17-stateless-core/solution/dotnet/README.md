# Nucleu fără stare cu .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre descoperirea reală, metadatele per solicitare, handle-urile explicite și, între replici, despre
autorizare. Citiți [lecția și avertismentul privind identitatea exclusiv locală](../../README.md)
înainte de a rula modul HTTP.

## Cerințe preliminare și configurare

Folosiți .NET SDK 10.0.404 și Python 3.13.17 pentru runnerul de teste din biblioteca standard.
În acest director:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` și `ModelContextProtocol.AspNetCore` sunt fixate la
2.4.1, cu ținta `net10.0`. Pragul minim de suport al SDK-ului este 2.0.0; acest exemplu folosește
ținta mai nouă a depozitului. Compilarea tratează avertismentele drept erori.

## Rulați

```powershell
dotnet run --no-build -- --client
```

Așteptați-vă la `Discovered 2026-07-28`, ambele nume de instrumente și un rezultat care conține `guide`.
Clientul fixează revizia și efectuează descoperirea reală fără revenire la comportamentul legacy.

Pentru HTTP, mențineți acest server în execuție:

```powershell
dotnet run --no-build -- --http
```

Într-un alt terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Așteptați-vă la un rezultat JSON care conține `guide`. Testele verifică faptul că crearea și
continuarea folosesc replici diferite. Opriți serverul cu Ctrl+C.

## Verificați

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Așteptați-vă la cinci teste reușite și două instrumente listate. Testele pornesc și opresc propriile
servere. Proveniența API-ului și limitele dovezilor sunt prezentate în [lecție](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->