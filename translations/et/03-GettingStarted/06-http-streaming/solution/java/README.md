# MCP arvutuskäigu edenemise voogedastus HTTP kaudu

See õppetükk lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita Java server ja klient, mis voogedastavad arvutuskäigu edenemist HTTP kaudu.

## Eeltingimused

Kasuta Java 25 LTS-i (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 ja MCP Java SDK 2.2.0.
Tutvu kõigepealt [voogedastatava HTTP õppetükiga](../../README.md) .

## Mida õpid

- Avalda aritmeetika päris MCP-tööriistana voogedastatava HTTP kaudu.
- Saada edenemisteavitusi enne arvutuse lõppu.
- Kasuta ametlikku SDK-d voogedastatava edenemise ja lõpptulemuse vastuvõtmiseks.
- Tagasta vigaste toimingute korral selgesõnalised tööriistavead.

**Märkus pärandlahenduse kohta:** Varasem ajutine `GET /calculate` SSE-demonstratsioon on
asendatud `POST /mcp`-ga. SSE vormindab endiselt voogedastatava POST-vastuse; see
ei ole eraldi pärandtransport ega jätkatav GET-ühendus.

## Seadistamine

Kataloogis `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Server seob end aadressiga `127.0.0.1:8080` ja lubab ainult loopback-aadressi Host- ja Origin-päiseid
. See ei vaja seanssi ega algkäepigistust.
See kohalik näide ei kasuta autentimist; ära tee seda avalikult kättesaadavaks.

Ava teises terminalis kataloogis `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

macOS-is ja Linuxis kasuta JAR-failide teedes `/` .

## Kuidas voogedastus toimib

`CalculatorController.calculate` on `@McpTool` meetod. Selle
`McpSyncNotifier` parameeter käsib Spring AI-l vastust voogedastada.
`notifier.progress` saadab edenemisteavitusi enne, kui tööriist tagastab
lõpliku MCP-tulemuse. SDK haldab HTTP vormindust ja päringu metaandmeid.

Klient avastab serveri ja kutsub välja:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Näed tulemust `Calculating: 7.0 mul 5.0`, `Calculation complete`, ja lõplikku
tööriista tulemust, mis sisaldab `35.0`. Iga tulemus sisaldab `resultType`.

## Tehted ja vead

Tööriist `calculate` nõuab arvulist `a`, arvulist `b`ja `op` stringi:
`add`, `sub`, `mul`või `div`. Nulliga jagamine ja tundmatud tehted annavad
tööriistavea, mitte eduka `NaN`.

## Testid

`mvn clean verify` server käivitab juhuslikul kohalikul pordil ja kasutab
ametlikku SDK klienti. See kontrollib avastamist, tööriistade loendit, kõiki nelja tehet,
järjestatud edenemissündmusi, veajuhtumeid ja tühje ressursside/ja promptide loendeid.
Sisselogimisandmeid ega väliseid teenuseid pole vaja.

Kui server töötab, uuri tööriista käsurealt:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Selgesõnaline protokolliversioon väldib Inspectori vanemat vaikeväärtust ajutiste
sihtmärkide puhul. Tööriista lõplik sisu on `35.0`.

Klient kasutab `127.0.0.1:8080` fikseeritud lõpp-punktina. Kui port 8080 on
hõivatud, peata enda hallatav teine teenus ja käivita seejärel server. Peata
rakendused nende terminalides Ctrl+C-ga.

## Tõrkeotsing

Kui klient ei saa ühendust luua, kontrolli, kas server töötab pordil
`127.0.0.1:8080`. Kui Maven-i käske ei leita, installi Maven 3.9.16 ja
kontrolli, et see oleks otsinguteel.

## Kontrolli, kas said aru

Millal saab klient edenemisteavitused? Päringu ajal,
enne lõplikku tööriista tulemust.

## Kokkuvõte

Server voogedastab edenemisteavitusi enne tööriista tulemuse tagastamist.

## Järgmisena

Jätka teemaga [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->