# Olekuvaba tuum Java-ga

> See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi ametliku MCP Java SDK abil avastamist, päringupõhiseid metaandmeid, eksplitsiitseid käepidemeid ja replikateülest
autoriseerimist. Loe
[õppetundi ja ainult lokaalse identiteediga seotud hoiatust](../../README.md) enne HTTP
režiimi käivitamist.

See port kasutab ainult SDK tänapäevast API-t, `io.modelcontextprotocol.modern`. See
ei kasuta pärand- `io.modelcontextprotocol.server` ega
`io.modelcontextprotocol.client` pakette ega Springi. See käitub nagu Pythoni,
TypeScripti ja C# lahendused ning läbib samad keeleagnostilised testid.

## Eeltingimused ja seadistus

Kasuta Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x-i ja Python 3.13.17-t
standardteegi testikäivitite jaoks. Selles kataloogis:

```powershell
mvn -B -ntp clean verify
```

See kompileerib koodi käsuga `--release 25`, käivitab kolm JUniti testi ja loob kaks
käivitatavat JAR-faili: `target\server.jar` ja `target\client.jar`. Kompileerimisel käsitletakse
hoiatusi vigadena.

Versioonid on fikseeritud järgmiselt:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` ning Jackson 3 JSON-i
  vastendaja).
- `tomcat-embed-core` 11.0.29, servletikonteiner, milles SDK töötab
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, mis logib standardveaväljundisse, et STDIO jääks puhtaks.
- JUnit 6.1.3.

SDK ise toob kaasa versiooni `reactor-core` 3.9.0-RC1, mille versiooni
`mcp-core` 2.2.0 kasutab. See näidis seda üle ei kirjuta.

Lähtefailid asuvad kataloogis `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` sisaldab kahte tööriista ja jagatud korvide andmehoidlat:
  serveri väljastatud helideid, mis on seotud päringu esitajaga, 300-sekundilist aegumist ja
  100 korvi limiiti.
- `StatelessServer.java` käitab ühte SDK `McpServer` STDIO-l või koos `--http`
  käitab kaht Tomcati koopiat lüüsi taga.
- `LocalBoundary.java` on servletifilter, mis kontrollib päiseid Origin ja Host ning
  õpetuseks mõeldud tunnust. See edastab päringu esitaja SDK-le transpordi
  konteksti kaudu.
- `Gateway.java` on ringjaotusega HTTP-lüüs, mis lisab igale vastusele päise `X-Replica` päise
  igale vastusele.
- `StatelessClient.java` on SDK klient: avastamine, toetamata versiooni
  kontroll, vahemäluvihjed ja käepide, mille abil saab jätkata teises koopias.

## Käivitamine

```powershell
java -jar target\client.jar
```

Klient käivitab `target\server.jar` STDIO kaudu ja väljastab:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klient fikseerib versiooni ja teeb tegeliku avastamise ilma pärand-
varumehhanismita.

HTTP kasutamiseks jäta see server tööle:

```powershell
java -jar target\server.jar --http
```

See väljastab `{"url":"http://127.0.0.1:8017/mcp"}`. Kasuta `--port 0` vaba
pordi valimiseks. Ava teine terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Oodata on `Created on A; continued on B` (või `B` seejärel `A`) ja
`Documents: guide`. Peata server klahvikombinatsiooniga Ctrl+C.

## Kontrollimine

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Oodata on:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokolli test:** viis edukalt läbitud testi.
- **Vestluse test:** üks edukalt läbitud test, mis esitab uuesti kõik üheksa sammu
  jagatud juhtmeprotokolli vestlusest.
- **Inspektor:** kaks tööriista loetletud järjekorras: `create_basket` seejärel
  `add_document`.

Testid käivitavad ja peatavad oma serverid ise. API päritolu ja tõendite
piirangud on kirjas [õppetunnis](../../README.md#inspector-and-source-provenance).

## Mida Java SDK siin teeb ja mida mitte

SDK haldab protokolli tuuma. See näidis kasutab seda järgmiste asjade jaoks:

- `server/discover` ja päringupõhise `_meta` ümbrise jaoks. Päring, milles puudub
  `_meta` annab vea Invalid Params (`-32602`). Toetamata versiooni korral tagastatakse viga
  `-32022`, kus on loetletud toetatud versioonid `data.supported`.
- Vahemäluvihjed. `ToolsFeature.ofSync` vaikeväärtus on `tools/list` ja `ttlMs=0` ning
  `cacheScope=private`. Hoidla tagastab tööriistad kindlas järjekorras.
- Kontroll, et `Mcp-Method` ja `Mcp-Name` päised vastaksid sisule; mittevastavuse korral tagastatakse
  `-32020` .
- Tööriista argumentide ja struktureeritud tulemuste valideerimine iga tööriista sisend-
  ja väljundskeemide alusel.
- Host-päise kontrollid funktsiooni `DefaultServerTransportSecurityValidator`.
- kaudu. HTTP puhul seansipäist ei kasutata. Iga päringut käsitletakse eraldi, nii et
  lüüs saab saata selle kummalegi koopiale.

Näidis lisab mõned asjad ise ning mõned osad pole rakendatud:

- **Päise Origin valideerimine.** Õppetund lubab ainult `http` päiseid Origin
  `localhost` või `127.0.0.1`; tühjadele ja mittelokaalsetele päistele vastatakse koodiga 403.
- **Päringu esitaja identiteet.** Bearer-tunnuse sidumine päringu esitajaga on näidiskood ning
  lubab ainult kaht dokumenteeritud kohalikku õppetunniks mõeldud tunnust. SDK pakub
  `contextExtractor` konksu, mis edastab päringu esitaja tööriistadele. STDIO puhul päiseid
  pole, seega on päringu esitaja `local-process`.
- **Toetamata versiooni kontroll.** SDK klient saadab alati enda protokolli
  versiooni. Klient koostab `1900-01-01` päringuümbrise käsitsi ja
  saadab selle SDK transpordi `exchange` meetodi kaudu.
- **Replikad ja lüüs.** Mõlemad koopiad töötavad ühes JVM-is ning kasutavad jagatud korvide
  andmehoidlat ja võtit, millega pitseeritakse mitme edasi-tagasi päringuga päringu olek. Mitmest
  eraldi protsessist koosnev süsteem vajaks andmebaasi ja seadistatud jagatud võtit. Lüüs
  on näidiskood, mitte SDK osa.
- **Ei kasutata.** Mitme edasi-tagasi päringuga päringuid (`input_required`),
  `subscriptions/listen`, ja SDK toetab ressursse, kuid neid selles
  õppetunnis ei kasutata, mistõttu testid neid ei kontrolli.
- **Pole toetatud.** Java SDK 2.2.0 ei toeta Tasks-laiendust
  ([serveris](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [kliendis](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  See näidis ei väida, et laiendust toetatakse.
- **API stabiilsus.** Tänapäevane API võib kuni versioonini 3.0 väiksemate versiooniväljaannete käigus muutuda.
- **Ajutised kataloogid.** Tomcat loob tühjad ajutised kataloogid asukohta
  `%TEMP%\mcp-for-beginners-17-java`. Pärast käivitamist võid need kustutada.

## Ülemineku erinevused

Need on muudatused võrreldes Java serveriga, mis on kirjutatud 2025-11-25 versiooni jaoks.
Allikad:
[Java SDK 2.2.0 väljalaskemärkmed](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
ja [spetsifikatsiooni muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x-seeria API muudatuste kohta vaata faili
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API valimine.** 2025-11-25 ajastu server kasutab pärand-
  `io.modelcontextprotocol.server.McpServer`. See server kasutab
  `io.modelcontextprotocol.modern.server.McpServer`. Protokolli valimiseks
  vali pakett; midagi ei vahetu automaatselt.
- **Käepigistus.** Pärand- `initialize` ja `notifications/initialized` vahetus
  on kadunud. Tänapäevane server lükkab tagasi `initialize` toetamata versiooni veaga. Kliendid kutsuvad
  välja või saadavad päringu otse. `server/discover`või saadavad päringu otse.
- **Võimekused ja versioon.** Need lepiti kokku üks kord ühenduse kohta. Nüüd
  sisaldab iga päring neid väärtusi `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`ning
  `clientInfo`).
- **Seansid.** Puudub `Mcp-Session-Id` päis ja seansipõhine olek.
  Server ei saada seansipäist. Olek talletatakse serveri väljastatud käepidemetes,
  mis on seotud päringu esitajaga.
- **HTTP-päised.** Kliendid saadavad päised `Mcp-Method` ja `Mcp-Name`, server aga
  kontrollib, et need vastaksid päringu sisule.
- **Kataloogid.** Serveris registreeritud spetsifikatsioonid on asendatud
  teie rakendatavate hoidlate ehk näiteks `McpSyncToolRepository`hoidlatega, millel on vahemälu
  vihjed.
- **Serverilt kliendile suunatud päringud.** Näidistamine, esilekutsumine, juured ja ping on
  asendatud `input_required` tulemustega. Juured, näidistamine ja logimine on
  aegunud.

Pärand-olekuvaba valik (`McpStatelessSyncServer` koos
`HttpServletStatelessServerTransport`) ei vasta 2026-07-28 protokollile. See kasutab endiselt
protokolli 2025-11-25 ja varasemaid versioone. 2.2.0 väljalaskemärkmed ütlevad, et tänapäevane
pakett loodi „selle tänapäevase olekuvaba protokolli eristamiseks
pärand-olekuvabast teostusest“. Kui kasutad Spring AI 2.1.0, vali
`MODERN` režiim selgesõnaliselt; pärand-vaikeseadistus ei muuda serverit nõuetele vastavaks
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->