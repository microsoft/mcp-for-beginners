# .NET-i näidis: Foundry Toolboxi kasutav hostitud agent

**Valikuline – vaja on pilve.** See näidis kuulub
[õppetükki 5.18](../README.md), mis jääb tasuta algajate õpperajast välja.

> [!WARNING]
> **Nõuab Azure'i (tasulisi ressursse).** Vaja on Azure'i tellimust,
> Microsoft Foundry projekti koos tööriistakastiga ja juurutatud mudelit. Need
> ressursid võivad kasutamise ajal raha maksta. Järgige juhiseid
> [Puhastamine](#clean-up) kui olete lõpetanud.

<!-- Separate callouts. -->

> See õppetükk käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hostitud lõpp-punkti hoiatus:** See sihtversioon kehtib selle kursuse kohaliku koodi
ja tööriistade, mitte hostitud Foundry Toolboxi lõpp-punkti kohta. See näidis ei
kinnita, millist MCP versiooni see lõpp-punkt kasutab. Enne millelegi toetumist lugege hoiatust
[õppetükis 5.18](../README.md) enne kui usaldate mingit `2026-07-28` käitumist, ja
jälgige edenemist probleemis [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Siin sisalduv

| Projekt | Eesmärk |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hostitud agent aadressil `http://localhost:8088`. Hangib tööriistad tööriistakastist, millel on `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Saadab agendile küsimuse ja küsib teilt enne heakskiitu nõudva tööriista käivitamist luba. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Heakskiidukontroll. Paketisõltuvusi pole, seega on seda lihtne testida. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Heakskiidukontrolli võrguühenduseta suitsutestid. Azure'it pole vaja. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Seadistuste mall. Kopeerige see faili `.env`; ärge kunagi lisage seda sisse `.env`. |

`HostedAgent` kasutab `Microsoft.Agents.AI.Foundry` ja
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, mis on
eelväljalaske paketid.

## Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure'i tellimus, Foundry projekt, juurutatud vestlusmudel ja
  tööriistakast. Heakskiidu demo jaoks märkige üks tööriistakasti tööriist
  `require_approval=always`. Vaadake
  [Tööriistakasti lõpp-punkti hankimine](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Veenduge, et [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  oleks sisse logitud kontoga `az login`, millel on projektile juurdepääs.

## Seadistamine

Käivitage need käsud sellest `dotnet` kaustast:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Muutke faili `.env` ja määrake:

- `FOUNDRY_PROJECT_ENDPOINT`: projekti lõpp-punkt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: mudeli juurutuse nimi.
- `TOOLBOX_NAME`: tööriistakasti nimi.

Agent peatub veaga, kui mõni neist puudub. `AddFoundryToolboxes`
loob ühenduse tööriistakasti tarbija lõpp-punktiga, seega kasutab see näidis alati
tööriistakasti vaikeversiooni. Uue versiooni kasutamiseks tõstke see aktiivseks; vaadake
[Tööriistakasti versiooni kinnitamine](../README.md#pin-a-toolbox-version).

## Käivitage võrguühenduseta testid

```bash
dotnet run --project tests
```

Käivitamisel kuvatakse `PASS` iga kontrolli kohta ning väljumiskood on nullist erinev, kui mõni
kontroll ebaõnnestub.

## Käivitage agent ja päringu esitaja

1. Käivitage hostitud agent ühes terminalis:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Teises terminalis esitage küsimus, mis vajab heakskiitu nõudvat tööriista:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kui agent soovib kasutada heakskiitu nõudvat tööriista, kuvab päringu esitaja tööriista
   nime ja argumendid ning küsib `Approve this MCP tool call? (y/N):`. Sisestage `n`
   (või vajutage sisestusklahvi) ning kinnitage, et tööriista ei käivitata. Käivitage päringu esitaja
   uuesti ja sisestage `y` , et lasta tööriistal käivituda.

Kui suunate sisendi päringu esitajasse, keeldub see kõigist heakskiidutaotlustest
küsimata. Päringu esitaja ei saada kunagi `"store": false`, sest host vajab
salvestatud olekut, et siduda teie vastus selle päringuga. Vaadake
[Heakskiitmise eest vastutab teie kood](../README.md#approval-is-your-codes-job).

## Puhastamine

1. Peatage agent klahvikombinatsiooniga Ctrl+C ja kustutage `.env`.
2. Kustutage tööriistakast ja muud loodud ressursid. Järgige juhiseid
   [Puhastage kõik, kui olete lõpetanud](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->