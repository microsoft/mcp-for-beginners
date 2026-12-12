# .NET: agent găzduit cu Foundry Toolbox

**Opțional – necesită cloud.** Acest exemplu face parte din
[lecția 5.18](../README.md), care nu este inclusă în traseul gratuit pentru începători.

> [!WARNING]
> **Necesită Azure (resurse cu plată).** Ai nevoie de un abonament Azure, de un
> proiect Microsoft Foundry cu un toolbox și de un model implementat. Aceste
> resurse pot costa bani cât timp există. Urmează instrucțiunile din
> [Curățare](#clean-up) când termini.

<!-- Separate callouts. -->

> Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Atenționare privind endpointul găzduit:** Această țintă se aplică codului local și instrumentelor din acest curs
, nu endpointului Foundry Toolbox găzduit. Acest exemplu nu
atestă ce revizie MCP utilizează endpointul respectiv. Citește avertismentul din
[lecția 5.18](../README.md) înainte de a te baza pe vreun `2026-07-28` comportament și
urmărește progresul în [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce găsești aici

| Proiect | Scop |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agent găzduit pe `http://localhost:8088`. Își obține instrumentele de la un toolbox cu `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Trimite o întrebare agentului și îți cere aprobarea înainte de a rula orice instrument care necesită aprobare. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Verificarea aprobării. Fără dependențe de pachete, deci ușor de testat. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Teste offline de verificare a aprobării. Nu este nevoie de Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Șablon pentru setările tale. Copiază-l în `.env`; nu face niciodată commit pentru `.env`. |

`HostedAgent` utilizează `Microsoft.Agents.AI.Foundry` și
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, care sunt
pachete preliminare.

## Cerințe preliminare

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Un abonament Azure, un proiect Foundry, un model de chat implementat și un
  toolbox. Pentru demonstrația aprobării, marchează unul dintre instrumentele toolboxului
  `require_approval=always`. Vezi
  [Obține endpointul toolboxului](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Autentifică-te în [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  folosind `az login`, cu acces la proiect.

## Configurare

Execută comenzile de mai jos din acest `dotnet` dosar:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Editează `.env` și setează:

- `FOUNDRY_PROJECT_ENDPOINT`: endpointul proiectului tău,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: numele implementării modelului tău.
- `TOOLBOX_NAME`: numele toolboxului tău.

Agentul se oprește cu o eroare dacă lipsește vreuna dintre aceste valori. `AddFoundryToolboxes`
se conectează la endpointul pentru consumatori al toolboxului, așadar acest exemplu folosește întotdeauna versiunea
implicită a toolboxului. Pentru a folosi o versiune nouă, promoveaz-o; vezi
[Fixează o versiune de toolbox](../README.md#pin-a-toolbox-version).

## Rulează testele offline

```bash
dotnet run --project tests
```

Rularea afișează `PASS` pentru fiecare verificare și se încheie cu un cod diferit de zero dacă vreuna dintre
verificări eșuează.

## Rulează agentul și programul apelant

1. Pornește agentul găzduit într-un terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Într-un al doilea terminal, adresează o întrebare care necesită instrumentul tău cu aprobare:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Când agentul vrea să folosească un instrument care necesită aprobare, programul apelant afișează numele și argumentele
   instrumentului și întreabă `Approve this MCP tool call? (y/N):`. Tastează `n`
   (sau apasă Enter) și confirmă că instrumentul nu rulează. Rulează din nou programul apelant
   și tastează `y` pentru a-i permite să ruleze.

Dacă redirecționezi intrarea către programul apelant, acesta respinge toate solicitările de aprobare
fără să întrebe. Programul apelant nu trimite niciodată `"store": false`, deoarece gazda are nevoie de
starea salvată pentru a asocia răspunsul tău solicitării sale. Vezi
[Aprobarea ține de codul tău](../README.md#approval-is-your-codes-job).

## Curățare

1. Oprește agentul cu Ctrl+C și șterge `.env`.
2. Șterge toolboxul și orice alte resurse pe care le-ai creat. Urmează instrucțiunile din
   [Curățare când termini](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->