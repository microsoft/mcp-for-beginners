# Tehtävät C#:ssa# (.NET)

Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tässä vaihtoehdossa käytetään virallista
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pakettia laajennuksen käsin kirjoittamisen sijaan. Lue ensin
[oppitunnin yleiskatsaus](../../README.md) ensin. The [Python-ratkaisu](../python/README.md)
on koko harjoitustyö. Tämä on pienempi esimerkki. Se näyttää käyttöönoton, tehtävän
käsittelijän, kyselyn, peruutuksen sekä sen, miten kukin tehtävä sidotaan sen luoneeseen kutsujaan, joka
loi sen.

## Edellytykset

| Työkalu tai paketti | Versio |
| --- | --- |
| .NET SDK | 10.0.404 (kohde `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks on laajennus, joten se toimitetaan omassa paketissaan. Ydin-
`ModelContextProtocol` paketti ei sisällä sitä.

## Tiedostot

| Tiedosto | Mitä se tekee |
| --- | --- |
| `TasksReport.csproj` | Projekti ja sen pakettiversiot. |
| `ReportTools.cs` | Hidas `generate_report` työkalu. Se ei tiedä Tasksista. |
| `OwnedTaskStore.cs` | Kääre, `IMcpTaskStore` joka sitoo kunkin tehtävän sen luoneeseen kutsujaan. |
| `Program.cs` | stdio-palvelin. `AddReportServer` rekisteröi työkalun ja kutsuu `WithTasks(store)`. |
| `SelfTest.cs` | Viisi hyväksymistarkistusta oikeaa SDK:ta vasten; suoritetaan komennolla `--self-test`. |

## Suorita itsetesti

Tässä hakemistossa:

```powershell
dotnet run -- --self-test
```

Lopetuskoodi on `0` vain, jos kaikki tarkistukset onnistuvat. Odotettavissa on tämä tuloste. Tehtävätunnukset
vaihtuvat joka ajolla.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Neljä ensimmäistä tarkistusta yhdistävät kaksi kutsujaa, Alicen ja Bobin, muistin sisäisten
virtojen kautta. Kumpikin kutsuja saa oman palvelininstanssin, mutta molemmat käyttävät samaa tehtävä
tietovarastoa, kuten saman käyttöönoton kaksi sisäänkirjautunutta käyttäjää. Viimeinen tarkistus käynnistää tämän
ohjelman stdio-palvelimena aliprosessissa.

Jokainen asiakas lukitsee version `McpClientOptions.ProtocolVersion` versioon `2026-07-28`, joten
palvelin, joka puhuu vain vanhempaa revisiota, epäonnistuu ajossa. Se ei siirry
vanhempaan versioon.

## Käynnistä palvelin

Ilman `--self-test`ohjelma on stdio MCP -palvelin. Osoita MCP-isäntä
siihen:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Lokit kirjoitetaan stderr-virtaan, sillä stdout sisältää JSON-RPC-viestit.

## Näin se toimii

Palvelin ottaa laajennuksen käyttöön kerran:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ilmoittaa `io.modelcontextprotocol/tasks` laajennuksesta ja
palvelee `tasks/get`, `tasks/update`, ja `tasks/cancel`. Oletusarvoisesti jokainen työkalu
voi suorittaa tehtävänä. Kutsusta tulee tehtävä vain, jos pyyntö pyytää sitä:

- `CallToolAsync` ei pyydä tätä, joten tulos palautetaan suoraan vastauksessa muodossa
  `resultType: "complete"`.
- `CallToolAsTaskAsync` lisää laajennuksen pyyntöön. Palvelin palauttaa
  tuloksen `CreateTaskResult` tilalla `resultType: "task"`, tehtävätunnuksella ja kyselyvälillä, minkä jälkeen työkalu suoritetaan taustalla.
  palauttaa
- `GetTaskAsync(taskId)` kunnes tehtävä saavuttaa tilan `working` kunnes tehtävä saavuttaa tilan
  `completed`, `failed`tai tilan `cancelled`. Odota `PollIntervalMs` kutsujen välillä.
- `CancelTaskAsync(taskId)` ilmaisee vain, että haluat tehtävän pysähtyvän. Jatka
  tilan kyselyä, kunnes näet lopullisen tilan. Jo päättynyt tehtävä säilyttää
  tilansa.

## Sido tehtävät kutsujaan

`InMemoryMcpTaskStore` ei seuraa, kuka loi tehtävän. Sellaisenaan kuka tahansa
asiakas, joka saa tehtävätunnuksen tietoonsa, voi lukea kyseisen tehtävän tai peruuttaa sen. `OwnedTaskStore`
kietoo jaetun tietovaraston kerran kutakin kutsujaa kohden:

- `CreateTaskAsync` tallentaa kutsujan omistajaksi.
- `GetTaskAsync` palauttaa `null` toisen kutsujan tehtävästä. SDK vastaa tällöin
  virheellä `-32602 Unknown task`, samalla virheellä kuin puuttuvan tunnuksen kohdalla, joten
  kukaan ei voi selvittää muiden kutsujien tehtävätunnuksia.
- `SetCancelledAsync` ja `ResolveInputRequestsAsync` heittävät saman virheen
  toisen kutsujan tehtävästä.

Peruutuksen eston on **aiheutettava poikkeus**. SDK:ssa 2.4.1 `tasks/cancel` käsittelijä
jättää huomiotta `bool` jonka `SetCancelledAsync` palauttaa. Se peruuttaa sitten
käynnissä olevan työn, jos se on samalla palvelininstanssilla, ja kuittaa aina
pyynnön. Tarkistus `different caller denied` epäonnistuu, jos tietovarasto sivuuttaa
kutsujan tai palauttaa `false` poikkeuksen heittämisen sijaan.

## Rajoitukset

- **Muistissa oleva tietovarasto.** Tehtävät eivät säily uudelleenkäynnistyksen yli. The
  [Python-ratkaisu](../python/README.md) näyttää pysyvän SQLite-tietovaraston, joka
  jatkaa tehtävää uudesta prosessista.
- **Kutsujan tunniste on kiinteä merkkijono.** stdio-ympäristössä on yksi paikallinen käyttäjä, joten
  palvelin käyttää arvoa `local:stdio`. HTTP:n kautta kutsuja päätellään
  todennetusta käyttäjästä. Tätä HTTP-sidontaa **EI OLE VAHVISTETTU**: Tämä esimerkki
  ei toteuta eikä testaa sitä.
- **Päivitä molemmat paketit yhdessä.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 riippuu täsmälleen versiosta `ModelContextProtocol` 2.4.1 (`[2.4.1]`), joten lukitse
  molemmat samaan versioon. Lue
  [julkaisutiedot](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ennen päivittämistä.
- **Päivitä asiakkaat ensin.** Versiosta 2.4.1 alkaen Tasks-tulokset sisältävät aina
  `ttlMs`, ja rajoittamaton käyttöikä välitetään arvona `"ttlMs": null`. Tasks-asiakkaat
  versiossa 2.4.0 eivät pysty lukemaan tätä `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Tämä palvelin asettaa arvoksi `DefaultTimeToLive` 15 minuuttia, joten se lähettää numeron.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->