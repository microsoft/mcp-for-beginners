# Eșantion .NET: agent găzduit cu Foundry Toolbox

**Opțional – necesită cloud.** Acest exemplu face parte din
[lecția 5.18](../README.md), care nu este inclusă în traseul gratuit pentru începători.

> [!WARNING]
> **Necesită Azure (resurse cu plată).** Ai nevoie de un abonament Azure, de un
> proiect Microsoft Foundry cu un toolbox și de un model implementat. Aceste
> resurse pot costa bani cât timp există. Urmează instrucțiunile din
> [Curățare](#clean-up) când termini.

<!-- Separate callouts. -->

> Lecția aceasta vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Precizare privind endpointul găzduit:** Această țintă se aplică codului local al acestui curs
și instrumentelor, nu endpointului Foundry Toolbox găzduit. Acest exemplu nu
atestă ce revizie MCP utilizează endpointul respectiv. Citește precizarea din
[lecția 5.18](../README.md) înainte să te bazezi pe vreun `2026-07-28` comportament și
urmărește progresul în [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce găsești aici

| Proiect | Scop |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agent găzduit pe `http://localhost:8088`. Își obține instrumentele de la un toolbox cu `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Trimite o întrebare agentului și te întreabă înainte de a rula orice instrument pentru care este necesară aprobarea. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Verificarea aprobării. Fără dependențe de pachete, deci ușor de testat. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Teste rapide offline ale verificării aprobării. Nu este nevoie de Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Șablon pentru setările tale. Copiază-l în `.env`; nu-l comite niciodată `.env`. |

`HostedAgent` folosește `Microsoft.Agents.AI.Foundry` și
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, care sunt
pachete în versiune preliminară.

## Cerințe preliminare

- [SDK-ul .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Un abonament Azure, un proiect Foundry, un model de chat implementat și un
  toolbox. Pentru demonstrația aprobării, marchează un instrument din toolbox ca
  `require_approval=always`. Vezi
  [Obține endpointul toolbox-ului](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  conectat cu `az login`, cu acces la proiect.

## Configurare

Rulează aceste comenzi din acest `dotnet` dosar:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Editează `.env` și setează:

- `FOUNDRY_PROJECT_ENDPOINT`: endpointul proiectului tău,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: numele implementării modelului tău.
- `TOOLBOX_NAME`: numele toolbox-ului tău.

Agentul se oprește cu o eroare dacă lipsește vreuna dintre acestea. `AddFoundryToolboxes`
se conectează la endpointul pentru consumatori al toolbox-ului, astfel încât acest exemplu folosește întotdeauna versiunea
implicită a toolbox-ului. Pentru a folosi o versiune nouă, promoveaz-o; vezi
[Fixează o versiune de toolbox](../README.md#pin-a-toolbox-version).

## Execută testele offline

```bash
dotnet run --project tests
```

Rularea afișează `PASS` pentru fiecare verificare și se încheie cu un cod diferit de zero dacă orice
verificare eșuează.

## Rulează agentul și apelantul

1. Pornește agentul găzduit într-un terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Într-un al doilea terminal, pune o întrebare care necesită instrumentul tău de aprobare:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Când agentul vrea să folosească un instrument pentru care este necesară aprobarea, apelantul afișează numele instrumentului
   și argumentele și te întreabă `Approve this MCP tool call? (y/N):`. Tastează `n`
   (sau apasă Enter) și confirmă că instrumentul nu rulează. Rulează apelantul
   din nou și tastează `y` pentru a-i permite să ruleze.

Dacă redirecționezi intrarea către apelant, acesta respinge fiecare solicitare de aprobare
fără să întrebe. Apelantul nu trimite niciodată `"store": false`, deoarece gazda are nevoie de
starea stocată pentru a asocia răspunsul tău solicitării sale. Vezi
[Aprobarea ține de codul tău](../README.md#approval-is-your-codes-job).

## Curățare

1. Oprește agentul cu Ctrl+C și șterge `.env`.
2. Șterge toolbox-ul și orice alte resurse pe care le-ai creat. Urmează instrucțiunile din
   [Curățare când termini](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->