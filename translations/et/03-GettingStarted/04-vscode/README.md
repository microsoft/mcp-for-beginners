# Serveri kasutamine GitHub Copiloti agendirežiimis

See õppetund järgib [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Eeldatav kestus:** 45–90 minutit, seadistusaega arvestamata.
**Eeltingimus:** [Loo klient](../02-client/README.md), kohalik MCP
server, Visual Studio Code ja GitHub Copiloti laiendus.
Harjutuses kasutatakse Node.js 26.14.0 LTS-i ja hoidla täielikku klooni.

**Teekond:** [Eelmine: klient LLM-iga](../03-llm-client/README.md) |
[Järgmine: stdio-transport](../05-stdio-server/README.md).

Visual Studio Code koos GitHub Copilotiga on MCP-host. Host loob
iga serveri jaoks MCP-kliendi, mis muudab selle serveri tööriistad sinu
redaktoris kättesaadavaks. Näiteks võib GitHubi MCP-server võimaldada sul GitHubiga töötada
viipade abil, selle asemel et iga käsk terminali tippida.

## Ülevaade

Selles õppetunnis käsitletakse MCP-serveri ühendamist Copiloti seansiga
Visual Studio Codes.

## Õpieesmärgid

Õppetunni lõpuks oskad:

- kasutada MCP-serverit Visual Studio Code'i kaudu.
- käivitada GitHub Copiloti kaudu selliseid funktsioone nagu tööriistad.
- seadistada Visual Studio Code'i MCP-serveri leidmiseks ja haldamiseks.

## Kasutamine

Lisa server Copiloti seanssi VS Code'i kasutajaliidese kaudu. Vaata serveri
käsk ja õigused enne selle käivitamist üle.

### Varasemad kasutajaliidese näited

Need ekraanipildid kujutavad varasemat kasutajaliidest. Copiloti seansside puhul järgi
allpool toodud ajakohaseid juhiseid.

![Varasem vestlusrežiimi menüü, kus on valitud Agent.](../../../../translated_images/et/chat-mode-agent.729a22473f822216.webp)
![Varasem tööriistavalija, kus on loetletud fetch- ja memory-serveri tööriistad.](../../../../translated_images/et/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Varasem serverite loend, kus fetch- ja memory-serverid on peatatud.](../../../../translated_images/et/mcp-list-servers.fce89eefe3f30032.webp)

Järgmistes jaotistes räägime lähemalt, kuidas visuaalset kasutajaliidest kasutada.

## Lähenemine

Kõrgel tasemel on vaja toimida järgmiselt:

- Seadista fail, et leida meie MCP-server.
- Käivita/ühenda see serveriga, et kuvada selle võimalused.
- Kasuta neid võimalusi GitHub Copiloti vestlusliidese kaudu.

Nüüd, kui oleme töövoost aru saanud, proovime harjutuse käigus kasutada MCP-serverit Visual Studio Code'i kaudu.

## Harjutus: serveri kasutamine

Selles harjutuses seadistame Visual Studio Code'i sinu MCP-serveri leidmiseks, et seda saaks kasutada GitHub Copiloti vestlusliidese kaudu.

### -1- Serveri koostamine

Selles näites eeldatakse, et avasid selle hoidla VS Code'is; alustuseks ava
[TypeScripti esimene server](../01-first-server/solution/typescript/README.md).
Koosta see server esmalt selle enda projektikaustas:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Serveri lisamine Copiloti

1. Vali VS Code'i vestlusseansis **Copilot** seansi sihtmärgiks.
1. Ava käsupalett, käivita käsk **MCP: Add Server**, ja vali **Command
   (stdio)**.
1. Sisesta `node` ja seejärel loodud faili absoluutne tee
   `01-first-server/solution/typescript/build/index.js` oma hoidla kloonis.
   Kui tee sisaldab tühikuid, pane see jutumärkidesse.
1. Anna serverile nimi `hello-mcp`ja vali **Global** > **Copilot Global**.
   Enne nõustumist vaata serveri usaldusküsimus üle.

Juhendatud seadistamine kasutab Copiloti natiivset konfiguratsiooni. Vanem
`.vscode/mcp.json` `servers` vormingut haldab redaktor ja see kuulub
aegunud Local-harnesile; sobivad olemasolevad kirjed saab edasi suunata, kuid seda
ei tohiks kasutada uue Copiloti seadistuse vaikevalikuna. Vaata
[konfiguratsiooni viidet](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
tööruumi jagamise ja ühilduvuse kohta.

### -3- Tööriista käivitamine

1. Palu Copilotil kasutada `hello-mcp` liitmistööriista arvude 22 ja 1 liitmiseks.
1. Vaata tööriistakutse üle ja kinnita see, kui seda küsitakse. Kontrolli kutse üksikasju,
   et veenduda, et kasutati `add` tööriista ja tulemuseks saadi 23.

Kui server ei käivitu, kontrolli absoluutset teed ja veendu, et `node` oleks sinu
PATH-is, ning vaata serveri väljundit käsuga **MCP: List Servers**. Lisateabe
saamiseks vaata [MCP tõrkeotsingut](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Ülesanne

Lisa server Copiloti, kutsu välja selle `add` tööriist ja vaata tulemus üle.
Seejärel keela server, kui seda enam vaja pole.

## Lahendus

[Lahendus](./solution/README.md)

## Peamised tähelepanekud

Selle peatüki peamised tähelepanekud on järgmised:

- Visual Studio Code koos GitHub Copilotiga on host, mis loob kliendi iga
  MCP-serveri jaoks, millega see ühenduse loob.
- Serveritega suhtlemiseks kasutatakse GitHub Copiloti vestlusliidest.
- Copiloti natiivne konfiguratsioon erineb vanemast, redaktori hallatavast vormingust.
  Ära lisa jagatud konfiguratsioonifailidesse API-võtmeid.

## Kontrolli arusaamist

Miks kontrollida lisaks vestluse vastusele ka tööriistakutset? Tööriistakutse üksikasjad
näitavad, milline MCP-tööriist käivitati ja millise tulemuse see tagastas.

## Näited

- [Java kalkulaator](../samples/java/calculator/README.md)
- [.NET-i kalkulaator](../samples/csharp/README.md)
- [JavaScripti kalkulaator](../samples/javascript/README.md)
- [TypeScripti kalkulaator](../samples/typescript/README.md)
- [Pythoni kalkulaator](../samples/python/README.md)

## Lisaressursid

- [Visual Studio dokumentatsioon](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Mis järgmiseks

- Järgmine: [stdio-serveri loomine](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->