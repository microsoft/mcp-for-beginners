# Mteja wa LLM wa Kikokotoo

> [!NOTE]
> Somo hili linatumia [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Linatumia LangChain4j 1.24.1 na Spring Boot 4.1.2. Mteja huchagua waziwazi
> `2026-07-28`, kwa hivyo haibadiliki kimyakimya na kutumia utaratibu wa zamani wa kuwasiliana.
> Anzisha seva ya sura ya 1 kwa kutumia `MODERN` usafirishaji wa Spring AI 2.1.0.

Programu ya Java inayoonyesha jinsi ya kutumia LangChain4j kuunganisha kwenye huduma ya kikokotoo ya MCP (Itifaki ya Muktadha wa Modeli) kupitia API inayooana na OpenAI ya MiniMax.
LLM ni modeli kubwa ya lugha. Ufafanuzi wa zana huiambia modeli ni
shughuli zipi zinazopatikana na hupokea hoja zipi.

## Mambo utakayojifunza

Unganisha modeli kwenye seva ya kikokotoo na ukague majibu yake.

## Mahitaji ya awali

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (au tumia kifungashio cha Maven kilichojumuishwa)
- Ufunguo wa API wa MiniMax
- Seva ya [kikokotoo](../../../01-first-server/solution/java/README.md)
  inayoendesha kwenye `http://127.0.0.1:8080/mcp`

Tekeleza amri ukiwa kwenye saraka hii. Maombi kwa mtoa huduma yanaweza kutozwa.
Maagizo ya mfano na ufafanuzi wa zana hutumwa kwa MiniMax; tumia
mifano isiyo na taarifa nyeti ukizibadilisha.

Kwa kila mwito wa zana uliopendekezwa na modeli, kagua jina na hoja zinazoonyeshwa.
Weka `y` ili kuidhinisha; jibu jingine lolote, au kuendesha bila kiweko cha
maingiliano, hukataa mwito huo. Kuidhinisha hakuthibitishi kuwa zana ni salama.

## Pata ufunguo wa API

Programu hii hutumia API inayooana na OpenAI ya MiniMax. Fuata hatua hizi ili kupata ufunguo na sehemu yako ya mwisho:

### 1. Chagua sehemu ya mwisho
1. Tumia `https://api.minimax.io/v1` kwa sehemu ya mwisho ya kimataifa
2. Tumia `https://api.minimaxi.com/v1` kwa sehemu ya mwisho ya China

### 2. Unda ufunguo wa API
1. Unda ufunguo wa API wa MiniMax kutoka kwenye akaunti yako ya MiniMax
2. Hifadhi ufunguo mahali salama

### 3. Weka vigezo vya mazingira

#### Kwenye Windows (Amri Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Kwenye Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Kwenye macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Usanidi na usakinishaji

1. **Nakili hazina au nenda kwenye saraka ya mradi**

2. **Sakinisha vitegemezi**:
   ```cmd
   mvnw clean install
   ```
   Kwenye macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Au ikiwa Maven imesakinishwa kwa mfumo mzima:
   ```cmd
   mvn clean install
   ```

3. **Sanidi vigezo vya mazingira** (tazama sehemu ya "Kupata Ufunguo wa API" hapo juu)

4. **Anzisha Huduma ya Kikokotoo ya MCP**:
   Anzisha seva ya kikokotoo iliyounganishwa kabla ya mteja. Sehemu yake ya mwisho ya HTTP ya Mtiririko
   ni `http://127.0.0.1:8080/mcp`.

## Endesha programu

Kwenye Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Kwenye macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Programu hufanya nini

Programu hii inaonyesha mwingiliano mkuu tatu na huduma ya kikokotoo:

1. **Jumlisha**: Hukokotoa jumla ya 24.5 na 17.3
2. **Mzizi wa Mraba**: Hukokotoa mzizi wa mraba wa 144
3. **Msaada**: Huonyesha vitendaji vya kikokotoo vinavyopatikana

## Matokeo yanayotarajiwa

Ikiwa inaendeshwa kwa mafanikio, unapaswa kuona matokeo yanayofanana na:
Maneno ya modeli na chaguo za zana zinaweza kutofautiana.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Utatuzi wa matatizo

### Matatizo ya kawaida

1. **"OPENAI_API_KEY kigezo cha mazingira hakijawekwa"**
   - Weka `OPENAI_API_KEY` kwenye dirisha lilelile la terminal unalotumia kuendesha programu.
   - Ukifungua terminal mpya, kiweke tena kabla ya kuendesha programu.

2. **Muunganisho umekataliwa kwa `127.0.0.1:8080`**
   - Hakikisha huduma ya kikokotoo ya MCP inaendeshwa kwenye porti 8080
   - Angalia kama huduma nyingine inatumia porti 8080

3. **"Uthibitishaji umeshindwa"**
   - Thibitisha kuwa ufunguo wako wa API ni halali
   - Angalia kuwa `OPENAI_BASE_URL` inalingana na sehemu ya mwisho uliyokusudia kutumia

4. **Hitilafu za ujenzi wa Maven**
   - Hakikisha unatumia Java 25 LTS: `java -version`
   - Jaribu kusafisha ujenzi: `mvnw clean`

### Utatuzi

Ili kuwezesha uandishi wa kumbukumbu wa utatuzi, ongeza hoja ifuatayo ya JVM unapoendesha:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Kumbukumbu zinaweza kuwa na data ya maombi; tumia mifano isiyo na taarifa nyeti na uzikague
kabla ya kuzishiriki.

## Usanidi

Programu imesanidiwa ili:

- Kutumia `MiniMax-M3.1-Flash` kwa chaguo-msingi; weka `MINIMAX_MODEL_ID=MiniMax-M3` kwa
  modeli nyingine ya sasa
- Kuhifadhi thamani za zamani au maalum zilizosanidiwa waziwazi za `MINIMAX_MODEL_ID` ;
  upatikanaji hutegemea sehemu yako ya mwisho
- Kuunganisha kwenye `OPENAI_BASE_URL` ikiwa imewekwa; vinginevyo kutumia `https://api.minimaxi.com/v1` ikiwa `MINIMAX_REGION=cn_zh`, au `https://api.minimax.io/v1` kwa chaguo-msingi
- Kuunganisha kwenye huduma ya MCP katika `http://127.0.0.1:8080/mcp` (HTTP ya Mtiririko)
- Kutumia muda wa kuisha wa sekunde 60 kwa maombi

## Vitegemezi

Vitegemezi muhimu vinavyotumika katika mradi huu:
- **LangChain4j**: Kwa ujumuishaji wa AI na usimamizi wa zana
- **LangChain4j MCP**: Kwa usaidizi wa Itifaki ya Muktadha wa Modeli
- **LangChain4j OpenAI rasmi**: Kwa ujumuishaji wa API inayooana na OpenAI ya MiniMax
- **Spring Boot**: Kwa mfumo wa programu na uingizaji wa vitegemezi

## Jaribu bila kitambulisho cha huduma za wingu

Endesha `mvn clean verify` ili kutekeleza majaribio ya maombi ya modeli kwa kutumia violezo vya ndani,
pamoja na jaribio la kiolezo cha MCP cha itifaki ya sasa linalojaribu kiwanda cha
mteja kinachotumika katika uzalishaji. Hakuna maombi yanayotumwa kwa MiniMax au Azure. Miito ya moja kwa moja ya modeli inahitaji vitambulisho vyako
na haijathibitishwa na majaribio ya nje ya mtandao.

## Leseni

Tazama [leseni](../../../../../../LICENSE) ya hazina kwa maelezo.

## Jipime uelewa

Je, jaribio la nje ya mtandao linathibitisha kuwa vitambulisho vyako vya mtoa huduma vinafanya kazi? Hapana. Miito ya moja kwa moja
inahitaji vitambulisho vyako na uwekaji unaopatikana.

## Muhtasari

Mteja huunganisha modeli na zana za kikokotoo zinazotolewa na seva ya MCP.

## Hatua inayofuata

Endelea na [kwa kutumia seva katika VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->