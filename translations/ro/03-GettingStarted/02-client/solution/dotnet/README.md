# Client .NET pentru calculator

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Rulați un client care pornește un server local de calculator .NET.

## Ce veți învăța

Să descoperiți serverul și să apelați instrumentul său de adunare prin stdio.

## Cerințe preliminare

Folosiți [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15).
Folosiți o clonă completă a depozitului și rulați comenzile din acest director.
Consultați [prima lecție despre client](../../README.md).

Clientul fixează versiunea `McpClientOptions.ProtocolVersion` la `2026-07-28`, ceea ce împiedică revenirea la o negociere de protocol veche. SDK-ul descoperă serverul și trimite metadate despre versiune și capabilități cu fiecare solicitare.

## -1- Compilați serverul

Clientul pornește serverul compilat din proiectul
[server](../server/README.md) alăturat, așa că mai întâi compilați-l:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instalați dependențele

```bash
dotnet restore
```

## -3- Rulați exemplul

```bash
dotnet run
```

Clientul afișează instrumentul `add` și raportează `Result: Sum 4`. Mesajele din jurnalul serverului
pot apărea și pe stderr.

## Test automatizat

Dintr-o clonă completă a depozitului, urmați [instrucțiunile pentru testele .NET](../../../tests/dotnet/README.md). Suita rulează acest client și verifică `Result: Sum 4` pe lângă răspunsurile protocolului serverului.

## Depanare

Dacă clientul nu poate porni serverul, compilați proiectul `server` alăturat
așa cum se arată mai sus și verificați versiunea SDK-ului. Apoi rulați clientul din acest director.

## Verificați-vă cunoștințele

De ce trebuie compilat serverul mai întâi? Acest client pornește asamblarea compilată a serverului.

## Rezumat

Clientul lansează serverul, îi descoperă instrumentul și îl apelează.

## Ce urmează

Continuați cu [lecția despre clientul LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->