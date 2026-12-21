# Intrare cu mai multe schimburi dus-întors cu .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați despre `InputRequiredException`, starea protejată cu durată limitată și un SDK
handler de solicitare a unei decizii reale din partea utilizatorului. Citiți
[limitele identității și ale atacurilor de reluare](../../README.md#protect-continuation-state).

## Cerințe preliminare și configurare

Folosiți .NET SDK 10.0.404 și Python 3.13.17 pentru runnerul de teste din biblioteca standard.
În acest director:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` și `ModelContextProtocol.AspNetCore` sunt fixate la versiunea
2.4.1, vizând `net10.0`. Versiunea minimă acceptată de SDK este 2.0.0; acest exemplu folosește
ținta mai nouă a depozitului. Compilarea tratează avertismentele ca erori.

## Rulați

```powershell
dotnet run --no-build -- --client
```

Așteptați-vă la `input_required: original request has ended`. Introduceți `brief` când vi se solicită
apoi așteptați-vă la `complete: brief note about MCP`. Repetați cu `decline`
sau `cancel`; nu ar trebui să apară nicio notă. SDK-ul reflectă starea și reîncearcă doar după ce
handlerul returnează decizia utilizatorului.

Pentru HTTP, lăsați acest server să ruleze:

```powershell
dotnet run --no-build -- --http
```

Într-un alt terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interacțiunea este aceeași. Opriți serverul cu Ctrl+C.

## Verificați

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Așteptați-vă la cinci teste reușite și la instrumentul `preview_note` . Testele pornesc și opresc
propriile servere. Inspectorul verifică descoperirea; testele clientului SDK exercită
întregul schimb dus-întors. Consultați [sursele API și dovezile](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->