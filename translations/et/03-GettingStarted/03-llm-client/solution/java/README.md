# Kalkulaatori LLM-klient

> [!NOTE]
> See õppetund kasutab [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> See kasutab LangChain4j 1.24.1 ja Spring Boot 4.1.2. Klient valib selgesõnaliselt
> `2026-07-28`, seega ei kasuta see kunagi vaikselt pärandkäepigistust.
> Käivitage 1. peatüki server Spring AI 2.1.0 `MODERN` transpordiga.

Java-rakendus, mis näitab, kuidas kasutada LangChain4j-d MCP-ga ühenduse loomiseks (Model Context Protocol) kalkulaatoriteenusega MiniMaxi OpenAI-ga ühilduva API kaudu.
LLM on suur keelemudel. Tööriista määratlus ütleb mudelile, millised
toimingud on saadaval ja milliseid argumente need aktsepteerivad.

## Mida õpid

Ühenda mudel kalkulaatoriserveriga ja uuri selle vastuseid.

## Eeltingimused

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (või kasuta kaasasolevat Maveni ümbrist)
- MiniMaxi API-võti
- Töötav [kalkulaatoriserver](../../../01-first-server/solution/java/README.md)
  aadressil `http://127.0.0.1:8080/mcp`

Käivitage käsud sellest kataloogist. Teenusepakkuja päringute eest võidakse tasu küsida.
Näidisviibad ja tööriistade määratlused saadetakse MiniMaxile; kui muudate neid, kasutage
mittetundlikke näiteid.

Vaadake iga mudeli soovitatud tööriistakutse korral üle kuvatav nimi ja argumendid.
Sisestage `y` selle kinnitamiseks; mis tahes muu vastus või rakenduse käivitamine ilma interaktiivse
konsoolita keelab kutse. Kinnitamine ei tõenda, et tööriist on ohutu.

## Hangi API-võti

See rakendus kasutab MiniMaxi OpenAI-ga ühilduvat API-t. Võtme ja lõpp-punkti hankimiseks tehke järgmist:

### 1. Valige lõpp-punkt
1. Kasutage `https://api.minimax.io/v1` globaalse lõpp-punkti jaoks
2. Kasutage `https://api.minimaxi.com/v1` Hiina lõpp-punkti jaoks

### 2. Looge API-võti
1. Looge oma MiniMaxi kontol MiniMaxi API-võti
2. Hoidke võtit turvalises kohas

### 3. Määrake keskkonnamuutujad

#### Windowsis (käsuviip):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windowsis (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS-is/Linuxis:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Seadistamine ja installimine

1. **Klooni projekt või liigu projekti kataloogi**

2. **Installige sõltuvused**:
   ```cmd
   mvnw clean install
   ```
   macOS-is/Linuxis:
   ```bash
   ./mvnw clean install
   ```
   Või kui Maven on globaalselt installitud:
   ```cmd
   mvn clean install
   ```

3. **Seadistage keskkonnamuutujad** (vt ülaltoodud jaotist „API-võtme hankimine“)

4. **Käivitage MCP kalkulaatoriteenus**:
   Käivitage lingitud kalkulaatoriserver enne klienti. Selle Streamable HTTP
   lõpp-punkt on `http://127.0.0.1:8080/mcp`.

## Käivitage rakendus

Windowsis:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS-is/Linuxis:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Rakenduse tööpõhimõte

Rakendus näitab kolme peamist suhtlust kalkulaatoriteenusega:

1. **Liitmine**: Arvutab 24,5 ja 17,3 summa
2. **Ruutjuur**: Arvutab arvu 144 ruutjuure
3. **Spikker**: Kuvab saadaolevad kalkulaatorifunktsioonid

## Eeldatav väljund

Edukalt käivitamisel peaksite nägema järgmisega sarnast väljundit:
Mudeli sõnastus ja tööriistavalikud võivad varieeruda.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Tõrkeotsing

### Levinud probleemid

1. **"OPENAI_API_KEY keskkonnamuutuja pole määratud"**
   - Määrake `OPENAI_API_KEY` samas terminalis, kust rakenduse käivitate.
   - Kui avate uue terminali, määrake see enne rakenduse käivitamist uuesti.

2. **Ühendus keelduti aadressil `127.0.0.1:8080`**
   - Veenduge, et MCP kalkulaatoriteenus töötab pordil 8080
   - Kontrollige, kas mõni muu teenus kasutab porti 8080

3. **"Autentimine ebaõnnestus"**
   - Kontrollige, kas teie API-võti kehtib
   - Kontrollige, et `OPENAI_BASE_URL` vastaks lõpp-punktile, mida kavatsesite kasutada

4. **Maveni järguvead**
   - Veenduge, et kasutate Java 25 LTS-i: `java -version`
   - Proovige järku puhastada: `mvnw clean`

### Silumine

Silumislogimise lubamiseks lisage käivitamisel järgmine JVM-i argument:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Logid võivad sisaldada päringuandmeid; kasutage mittetundlikke näiteid ja vaadake need üle
enne jagamist.

## Konfiguratsioon

Rakendus on seadistatud järgmiselt:

- Kasutage `MiniMax-M3.1-Flash` vaikimisi; määrake `MINIMAX_MODEL_ID=MiniMax-M3` selle jaoks
  muud ajakohast mudelit
- Säilitage selgesõnaliselt seadistatud pärand- või kohandatud `MINIMAX_MODEL_ID` väärtused;
  saadavus sõltub teie lõpp-punktist
- Ühenduge aadressiga `OPENAI_BASE_URL` kui see on määratud; muul juhul kasutage `https://api.minimaxi.com/v1` kui `MINIMAX_REGION=cn_zh`, või `https://api.minimax.io/v1` vaikimisi
- Ühenduge MCP-teenusega aadressil `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Kasutage päringute jaoks 60-sekundilist ajalõppu

## Sõltuvused

Selles projektis kasutatavad peamised sõltuvused:
- **LangChain4j**: Tehisintellekti integreerimiseks ja tööriistade haldamiseks
- **LangChain4j MCP**: Model Context Protocoli toe jaoks
- **LangChain4j OpenAI official**: MiniMaxi OpenAI-ga ühilduva API integreerimiseks
- **Spring Boot**: Rakenduse raamistiku ja sõltuvuste süstimise jaoks

## Testimine pilve juurdepääsuandmeteta

Käivitage `mvn clean verify` et käivitada mudelipäringute testid kohalike võltsobjektidega,
ning ajakohase protokolli MCP-fixture'i test, mis kasutab tootmiskliendi
tehast. MiniMaxi ega Azure'i päringuid ei tehta. Reaalajas mudelikutsed nõuavad teie
enda juurdepääsuandmeid ning võrguühenduseta testikomplekt neid ei tõesta.

## Litsents

Vaadake hoidla [litsentsi](../../../../../../LICENSE) üksikasju.

## Kontrolli, mida õppisid

Kas võrguühenduseta test tõestab, et teenusepakkuja juurdepääsuandmed töötavad? Ei. Reaalajas kutsed
nõuavad teie enda juurdepääsuandmeid ja saadaval olevat juurutust.

## Kokkuvõte

Klient ühendab mudeli kalkulaatoritööriistadega, mida MCP-server pakub.

## Järgmisena

Jätkake teemaga [kasutades serverit VS Code'is](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->