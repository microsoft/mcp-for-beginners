# Intrare cu mai multe schimburi dus-întors cu .NET

Acest tutorial vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aflați `InputRequiredException`, starea protejată cu durată limitată și un SDK
handler de elicitation care solicită o decizie reală din partea utilizatorului. Citiți limitele privind
[identitatea și reluarea](../../README.md#protect-continuation-state).

## Cerințe preliminare și configurare

Folosiți .NET SDK 10.0.404 și Python 3.13.17 pentru runnerul de testare din biblioteca standard.
În acest director:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` și `ModelContextProtocol.AspNetCore` sunt fixate la versiunea
2.4.1, care vizează `net10.0`. Versiunea minimă acceptată de SDK este 2.0.0; acest exemplu folosește
ținta mai nouă a depozitului. Compilarea tratează avertismentele ca erori.

## Rulați

```powershell
dotnet run --no-build -- --client
```

Așteptați-vă la `input_required: original request has ended`. Tastați `brief` când vi se solicită, apoi așteptați-vă la
. Repetați cu `complete: brief note about MCP`sau `decline`
; nu ar trebui să apară nicio notă. SDK-ul retransmite starea și reîncearcă numai după ce `cancel`handlerul returnează decizia utilizatorului.
Pentru HTTP, mențineți acest server pornit:

Într-un alt terminal:

```powershell
dotnet run --no-build -- --http
```

Interacțiunea este aceeași. Opriți serverul cu Ctrl+C.

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Verificați

## Așteptați-vă la cinci teste reușite și la

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

instrumentul. Testele pornesc și opresc `preview_note` propriile servere. Inspector verifică descoperirea; testele clientului SDK verifică
întregul schimb dus-întors. Consultați
sursele API și dovezile [sursele API și dovezile](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->