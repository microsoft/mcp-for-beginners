# Skaičiuotuvo LLM klientas

> [!NOTE]
> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ji naudoja LangChain4j 1.24.1 ir Spring Boot 4.1.2. Klientas aiškiai pasirenka
> `2026-07-28`, todėl niekada nepereina prie pasenusio prisijungimo būdo nepastebimai.
> Paleiskite 1 skyriaus serverį su Spring AI 2.1.0 `MODERN` transportu.

„Java“ programa, kurioje parodoma, kaip naudojant LangChain4j prisijungti prie MCP ((Model Context Protocol)) skaičiuotuvo paslaugos per su „OpenAI“ suderinamą MiniMax API.
LLM yra didelis kalbos modelis. Įrankio apraše modeliui nurodoma, kokios
operacijos galimos ir kokių argumentų jos reikalauja.

## Ko išmoksite

Prijunkite modelį prie skaičiuotuvo serverio ir peržiūrėkite jo atsakymus.

## Būtinosios sąlygos

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (arba naudokite įtrauktą Maven apvalkalą)
- MiniMax API raktas
- „ [skaičiuotuvo serveris](../../../01-first-server/solution/java/README.md)
  veikia adresu `http://127.0.0.1:8080/mcp`

Komandas vykdykite šiame kataloge. Užklausos teikėjui gali būti apmokestinamos.
Pavyzdinės užklausos ir įrankių aprašai siunčiami MiniMax; jei juos pakeisite, naudokite
neskelbtinus pavyzdžius.

Peržiūrėkite kiekvieno modelio pasiūlyto įrankio iškvietimo rodomą pavadinimą ir argumentus.
Įveskite `y` norėdami jį patvirtinti; bet koks kitas atsakymas arba paleidimas be interaktyvios
konsolės atmeta iškvietimą. Patvirtinimas nereiškia, kad įrankis yra saugus.

## Gaukite API raktą

Ši programa naudoja su „OpenAI“ suderinamą MiniMax API. Atlikite toliau nurodytus veiksmus, kad gautumėte raktą ir galinio punkto adresą:

### 1. Pasirinkite galinį punktą
1. Naudokite `https://api.minimax.io/v1` visuotiniam galiniam punktui
2. Naudokite `https://api.minimaxi.com/v1` Kinijos galiniam punktui

### 2. Sukurkite API raktą
1. Savo MiniMax paskyroje sukurkite MiniMax API raktą
2. Laikykite raktą saugioje vietoje

### 3. Nustatykite aplinkos kintamuosius

#### „Windows“ sistemoje (Komandų eilutė):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### „Windows“ sistemoje („PowerShell“):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### „macOS“ sistemoje/„Linux“:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Paruošimas ir diegimas

1. **Klonuokite projektą arba pereikite į jo katalogą**

2. **Įdiekite priklausomybes**:
   ```cmd
   mvnw clean install
   ```
   „macOS“ sistemoje/„Linux“:
   ```bash
   ./mvnw clean install
   ```
   Arba, jei „Maven“ įdiegtas visoje sistemoje:
   ```cmd
   mvn clean install
   ```

3. **Nustatykite aplinkos kintamuosius** (žr. pirmiau esantį skyrių „API rakto gavimas“)

4. **Paleiskite MCP skaičiuotuvo paslaugą**:
   Prieš klientą paleiskite susietą skaičiuotuvo serverį. Jo „Streamable HTTP“
   galinis punktas yra `http://127.0.0.1:8080/mcp`.

## Paleiskite programą

„Windows“ sistemoje:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

„macOS“ ir/„Linux“ sistemoje:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Ką daro programa

Programoje parodomos trys pagrindinės sąveikos su skaičiuotuvo paslauga:

1. **Sudėtis**: Apskaičiuoja 24,5 ir 17,3 sumą
2. **Kvadratinė šaknis**: Apskaičiuoja kvadratinę šaknį iš 144
3. **Žinynas**: Parodo galimas skaičiuotuvo funkcijas

## Tikėtina išvestis

Sėkmingai paleidę turėtumėte matyti panašią išvestį:
Modelio formuluotės ir įrankių pasirinkimai gali skirtis.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Trikčių šalinimas

### Dažniausios problemos

1. **"OPENAI_API_KEY aplinkos kintamasis nenustatytas"**
   - Nustatykite `OPENAI_API_KEY` tame pačiame terminale, kuriame paleidžiate programą.
   - Jei atidarote naują terminalą, prieš paleisdami programą nustatykite jį iš naujo.

2. **Nepavyko prisijungti prie `127.0.0.1:8080`**
   - Įsitikinkite, kad MCP skaičiuotuvo paslauga veikia 8080 prievade
   - Patikrinkite, ar 8080 prievado nenaudoja kita paslauga

3. **"Autentifikavimas nepavyko"**
   - Patikrinkite, ar jūsų API raktas galioja
   - Patikrinkite, ar `OPENAI_BASE_URL` atitinka galinį punktą, kurį ketinote naudoti

4. **Maven komponavimo klaidos**
   - Įsitikinkite, kad naudojate Java 25 LTS: `java -version`
   - Pabandykite išvalyti komponavimo rezultatus: `mvnw clean`

### Derinimas

Norėdami įjungti derinimo žurnalų rašymą, paleisdami pridėkite šį JVM argumentą:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Žurnaluose gali būti užklausų duomenų; naudokite neskelbtinus pavyzdžius ir peržiūrėkite juos
prieš bendrindami.

## Konfigūracija

Programa sukonfigūruota taip:

- Pagal numatytuosius nustatymus naudoti `MiniMax-M3.1-Flash` ; nustatykite `MINIMAX_MODEL_ID=MiniMax-M3` kitam
  naujausiam modeliui
- Išsaugoti aiškiai sukonfigūruotas pasenusias arba tinkintas `MINIMAX_MODEL_ID` reikšmes;
  prieinamumas priklauso nuo jūsų galinio punkto
- Prisijungti prie `OPENAI_BASE_URL` jei jis nustatytas; kitu atveju naudoti `https://api.minimaxi.com/v1` kai `MINIMAX_REGION=cn_zh`, arba `https://api.minimax.io/v1` pagal numatytuosius nustatymus
- Prisijungti prie MCP paslaugos adresu `http://127.0.0.1:8080/mcp` („Streamable HTTP“)
- Užklausoms naudoti 60 sekundžių skirtąjį laiką

## Priklausomybės

Pagrindinės šiame projekte naudojamos priklausomybės:
- **LangChain4j**: DI integracijai ir įrankių valdymui
- **LangChain4j MCP**: Model Context Protocol palaikymui
- **LangChain4j OpenAI official**: Su „OpenAI“ suderinamai MiniMax API integracijai
- **Spring Boot**: Programos karkasui ir priklausomybių įterpimui

## Testavimas be debesijos kredencialų

Paleiskite `mvn clean verify` kad atliktumėte modelio užklausų testus su vietiniais imitaciniais objektais,
taip pat dabartinio protokolo MCP fikstūros testą, kuris patikrina gamybinę kliento
gamyklo funkciją. MiniMax ar Azure užklausos nesiunčiamos. Tiesioginiams modelio iškvietimams reikia jūsų
pačių kredencialų; neprisijungus vykdomas testų rinkinys jų veikimo nepatvirtina.

## Licencija

Žr. saugyklos [licenciją](../../../../../../LICENSE) ir sužinokite daugiau.

## Pasitikrinkite, ką išmokote

Ar neprisijungus atliekamas testas įrodo, kad jūsų teikėjo kredencialai veikia? Ne. Tiesioginiams iškvietimams
reikia jūsų kredencialų ir pasiekiamo diegimo.

## Santrauka

Klientas prijungia modelį prie skaičiuotuvo įrankių, kuriuos pateikia MCP serveris.

## Kas toliau

Tęskite nuo [serverio naudojimo programoje „VS Code“](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->