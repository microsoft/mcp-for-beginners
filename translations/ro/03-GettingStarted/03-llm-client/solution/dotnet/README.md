# Rulați acest exemplu

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Rulați un client .NET care conectează un model la un server local de calculator.

## Ce veți învăța

Convertiți instrumentele MCP în definiții de instrumente pentru model și executați instrumentul selectat.

## Cerințe preliminare

> [!NOTE]
> Implementați un model activ, precum `gpt-5.1` în Microsoft Foundry și configurați
> punctul său final, cheia API și numele implementării.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Utilizați SDK-ul [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15).
Utilizați o clonă completă a depozitului și rulați comenzile din acest director. Solicitările furnizorului
pot genera costuri. Promptul fix pentru aritmetică și definițiile instrumentelor
sunt trimise furnizorului modelului; dacă le modificați, folosiți exemple care nu conțin date sensibile.
Argumentele apelurilor de instrumente sunt afișate, așa că verificați rezultatul înainte de a-l partaja.

Clientul MCP fixează versiunea protocolului `2026-07-28` astfel încât descoperirea și metadatele fiecărei solicitări să nu revină pe ascuns la o negociere de versiune veche. Clientul OpenAI apelează direct modelul; acest exemplu nu folosește eșantionarea MCP inițiată de server.

## Compilați serverul

Clientul pornește serverul .NET compilat din `02-client/solution/server`, așa că mai întâi compilați-l:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instalați bibliotecile

```sh
dotnet restore
```

Aceasta instalează clientul OpenAI .NET și SDK-ul Model Context Protocol.

## Rulați

```sh
dotnet run
```

Cu un model care selectează instrumentul `add` , verificați numele și argumentele acestuia și
apăsați `y` pentru a aproba. Refuzul sau introducerea non-interactivă duce la respingerea implicită. Rezultatul
poate semăna cu următorul; alegerea și răspunsul modelului pot varia.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Clientul listează instrumentele serverului, le furnizează definițiile modelului
și afișează rezultatul când modelul selectează un instrument. Acest exemplu nu trimite
rezultatul instrumentului înapoi modelului pentru un alt răspuns.

## Testați fără acreditări cloud

Dintr-o clonă completă a depozitului, urmați [instrucțiunile de testare pentru .NET](../../../tests/dotnet/README.md). Suita pornește un punct final local pentru un model simulat, verifică definiția generată a instrumentului și confirmă că un apel de instrument non-interactiv este respins. Nu efectuează apeluri cloud și nu necesită acreditări.

Executarea live în Microsoft Foundry necesită acreditări și o implementare activă.
Modelul simulat nu verifică autorizarea cloud sau disponibilitatea modelului.

## Depanare

Dacă clientul nu poate porni serverul, verificați dacă `dotnet build` s-a finalizat în
directorul serverului. Pentru erorile furnizorului, verificați punctul final, numele implementării
și cheia API în același terminal; nu partajați cheia.

## Verificați dacă ați înțeles

Modelul simulat offline verifică accesul la implementarea dvs. cloud? Nu. Acesta testează
clientul și serverul MCP fără a efectua o solicitare cloud.

## Rezumat

Clientul furnizează modelului definițiile instrumentelor MCP și apelează serverul.

## Pașii următori

Continuați cu [folosirea unui server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->