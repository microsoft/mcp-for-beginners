# Odjemalec LLM za kalkulator

> [!NOTE]
> Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Uporablja LangChain4j 1.24.1 in Spring Boot 4.1.2. Odjemalec izrecno izbere
> `2026-07-28`, zato nikoli tiho ne preklopi na zastareli postopek rokovanja ob vzpostavitvi povezave.
> Zaženite strežnik iz 1. poglavja s Spring AI 2.1.0 `MODERN` transportom.

Aplikacija Java, ki prikazuje, kako uporabiti LangChain4j za povezavo s protokolom MCP (protokol konteksta modela) s kalkulatorsko storitvijo prek API-ja MiniMax, združljivega z OpenAI.
LLM je veliki jezikovni model. Definicija orodja modelu pove, katere
operacije so na voljo in katere argumente sprejemajo.

## Kaj se boste naučili

Povežite model s strežnikom kalkulatorja in preverite njegove odzive.

## Predpogoji

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (ali uporabite priloženi Maven Wrapper)
- Ključ API-ja MiniMax
- Strežnik [kalkulatorja](../../../01-first-server/solution/java/README.md)
  deluje na `http://127.0.0.1:8080/mcp`

Ukaze zaženite iz tega imenika. Zahteve ponudniku lahko povzročijo stroške.
Primeri pozivov in definicije orodij se pošljejo MiniMaxu; uporabite
neobčutljive primere, če jih spremenite.

Pri vsakem klicu orodja, ki ga predlaga model, preverite prikazano ime in argumente.
Pritisnite `y` za odobritev; vsak drug odgovor ali izvajanje brez interaktivne
konzole pomeni zavrnitev klica. Odobritev ne zagotavlja, da je orodje varno.

## Pridobite ključ API

Ta aplikacija uporablja MiniMax API, združljiv z OpenAI. Sledite tem korakom, da dobite svoj ključ in končno točko:

### 1. Izberite končno točko
1. Uporabite `https://api.minimax.io/v1` za globalno končno točko
2. Uporabite `https://api.minimaxi.com/v1` za kitajsko končno točko

### 2. Ustvarite API ključ
1. Ustvarite MiniMax API ključ v svojem MiniMax računu
2. Ključ shranite na varno mesto

### 3. Nastavite spremenljivke okolja

#### Na Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Na Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Na macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Nastavitev in namestitev

1. **Klonirajte projekt ali se pomaknite v njegov imenik**

2. **Namestite odvisnosti**:
   ```cmd
   mvnw clean install
   ```
   V sistemu macOS/V Linuxu:
   ```bash
   ./mvnw clean install
   ```
   Ali pa, če imate Maven nameščen globalno:
   ```cmd
   mvn clean install
   ```

3. **Nastavite spremenljivke okolja** (glejte zgornji razdelek »Pridobivanje ključa API«)

4. **Zaženite storitev MCP Calculator**:
   Pred odjemalcem zaženite povezani strežnik kalkulatorja. Njegova Streamable HTTP
   končna točka je `http://127.0.0.1:8080/mcp`.

## Zaženite aplikacijo

V sistemu Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

V macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Kaj počne aplikacija

Aplikacija prikazuje tri glavne interakcije s kalkulatorsko storitvijo:

1. **Seštevanje**: Izračun vsote 24,5 in 17,3
2. **Kvadratni koren**: Izračun kvadratnega korena 144
3. **Pomoč**: Prikaže razpoložljive funkcije kalkulatorja

## Pričakovani izhod

Ob uspešnem zagonu bi morali videti podoben izpis:
Besedilo modela in izbira orodij se lahko razlikujeta.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Odpravljanje težav

### Pogoste težave

1. **"OPENAI_API_KEY spremenljivka okolja ni nastavljena"**
   - Nastavite `OPENAI_API_KEY` v istem terminalu, v katerem zaženete aplikacijo.
   - Če odprete nov terminal, jo pred zagonom aplikacije znova nastavite.

2. **Zavrnjena povezava z `127.0.0.1:8080`**
   - Preverite, ali se storitev MCP calculator izvaja na vratih 8080
   - Preverite, ali vrata 8080 uporablja druga storitev

3. **"Preverjanje pristnosti ni uspelo"**
   - Preverite, ali je vaš ključ API veljaven
   - Preverite, ali se `OPENAI_BASE_URL` ujema s končno točko, ki jo nameravate uporabiti

4. **Napake pri gradnji z Mavenom**
   - Prepričajte se, da uporabljate Java 25 LTS: `java -version`
   - Poskusite počistiti gradnjo: `mvnw clean`

### Prikaz debug informacij

Za vklop beleženja za razhroščevanje dodajte naslednji argument JVM pri zagonu:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Dnevniki lahko vsebujejo podatke zahtevkov; uporabljajte neobčutljive primere in jih preglejte
pred deljenjem.

## Konfiguracija

Aplikacija je konfigurirana tako, da:

- Uporabite `MiniMax-M3.1-Flash` privzeto; nastavite `MINIMAX_MODEL_ID=MiniMax-M3` za
  drug trenutni model
- Ohranite izrecno konfigurirane podedovane ali prilagojene `MINIMAX_MODEL_ID` vrednosti;
  razpoložljivost je odvisna od vaše končne točke
- Povežite se z `OPENAI_BASE_URL` ko je nastavljen; sicer uporabite `https://api.minimaxi.com/v1` ko `MINIMAX_REGION=cn_zh`, ali `https://api.minimax.io/v1` privzeto
- Povežite se s storitvijo MCP na `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Za zahteve uporabite 60-sekundno časovno omejitev

## Odvisnosti

Glavne odvisnosti, uporabljene v tem projektu:
- **LangChain4j**: Za integracijo umetne inteligence in upravljanje orodij
- **LangChain4j MCP**: Za podporo Model Context Protocol
- **LangChain4j uradni OpenAI**: Za integracijo MiniMax API-ja, združljivega z OpenAI
- **Spring Boot**: Za ogrodje aplikacije in injiciranje odvisnosti

## Preizkus brez poverilnic za oblak

Zaženite `mvn clean verify` za izvajanje testov zahtevkov za model z lokalnimi ponaredki,
ter testa s testno pripravo MCP za trenutni protokol, ki preizkuša produkcijskega odjemalca, ki ga ustvari
tovarna. Zahtevki za MiniMax ali Azure se ne pošiljajo. Za klice modelov v živo potrebujete svoje
poverilnice, klicev pa zbirka testov brez povezave ne potrjuje.

## Licenca

Glejte repozitorij [licenco](../../../../../../LICENSE) za podrobnosti.

## Preverite svoje razumevanje

Ali preizkus brez povezave dokazuje, da poverilnice vašega ponudnika delujejo? Ne. Klici v živo
zahtevajo vaše lastne poverilnice in razpoložljivo namestitev.

## Povzetek

Odjemalec poveže model z orodji kalkulatorja, ki jih ponuja strežnik MCP.

## Kaj sledi

Nadaljujte z [uporabo strežnika v VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->