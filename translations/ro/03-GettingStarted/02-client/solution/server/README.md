# Serverul calculator pentru clientul .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Creați serverul calculator folosit de clientul .NET.

## Ce veți învăța

Porniți un server stdio și conectați-l la clientul însoțitor.

## Cerințe preliminare

Folosiți [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15) și o clonă completă a repository-ului.
Consultați [prima lecție despre client](../../README.md).

## Creare și rulare

Din acest director:

```shell
dotnet build
dotnet run --no-build
```

Serverul așteaptă cereri stdio și scrie jurnalele în stderr. SDK-ul gestionează descoperirea, metadatele de protocol pentru fiecare cerere și anvelopele de rezultat. Instrumentul său `add` primește argumente întregi `a` și `b`; `a=2, b=4` returnează `Sum 6`.

Clientul [de bază](../dotnet/README.md) pornește automat serverul compilat. Nu lăsați un proces separat al serverului în execuție pentru acesta.

## Testare

Din rădăcina repository-ului, urmați [instrucțiunile pentru testele .NET](../../../tests/dotnet/README.md). Suita folosește un client strict `2026-07-28` pentru a descoperi serverul, a lista și a apela `add`, și pentru a verifica erorile de versiune nesuportată fără un handshake de inițializare.

## Depanare

Dacă clientul nu poate porni serverul, rulați `dotnet build` în acest director
și verificați dacă este selectat SDK-ul .NET 10.

## Verificați-vă înțelegerea

Aveți nevoie de un proces separat al serverului pentru clientul .NET? Nu. Clientul
pornește automat serverul compilat.

## Rezumat

Clientul însoțitor lansează acest server compilat ca subprocess.

## Ce urmează

Rulați [clientul .NET de bază](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->