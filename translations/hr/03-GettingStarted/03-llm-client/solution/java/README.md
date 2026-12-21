# Klijent LLM-a kalkulatora

> [!NOTE]
> Ova je lekcija namijenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Koristi LangChain4j 1.24.1 i Spring Boot 4.1.2. Klijent izričito odabire
> `2026-07-28`, pa se nikad ne vraća neprimjetno na zastarjeli način uspostave veze.
> Pokrenite poslužitelj iz 1. poglavlja sa Spring AI 2.1.0 i njegovim `MODERN` transportom.

Java-aplikacija koja pokazuje kako se pomoću LangChain4j povezati s uslugom MCP-a (Model Context Protocol) za kalkulator putem API-ja kompatibilnog s OpenAI-jem tvrtke MiniMax.
LLM je veliki jezični model. Definicija alata modelu govori koje su mu
operacije dostupne i koje argumente prihvaćaju.

## Što ćete naučiti

Povezati model s poslužiteljem kalkulatora i pregledati njegove odgovore.

## Preduvjeti

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (ili upotrijebite priloženi Mavenov omotač)
- MiniMax API ključ
- Pokrenuti [poslužitelj kalkulatora](../../../01-first-server/solution/java/README.md)
  na adresi `http://127.0.0.1:8080/mcp`

Pokrećite naredbe iz ovog direktorija. Zahtjevi prema pružatelju usluge mogu se naplaćivati.
Primjeri upita i definicije alata šalju se usluzi MiniMax; ako ih mijenjate, koristite
primjere koji ne sadrže osjetljive podatke.

Za svaki poziv alata koji predloži model pregledajte prikazani naziv i argumente.
Unesite `y` kako biste ga odobrili; svaki drugi odgovor ili pokretanje bez interaktivne
konzole odbija poziv. Odobrenje ne jamči da je alat siguran.

## Dohvaćanje API ključa

Ova aplikacija koristi API tvrtke MiniMax kompatibilan s OpenAI-jem. Slijedite ove korake da biste dobili ključ i krajnju točku:

### 1. Odaberite krajnju točku
1. Koristite `https://api.minimax.io/v1` za globalnu krajnju točku
2. Koristite `https://api.minimaxi.com/v1` za krajnju točku u Kini

### 2. Izradite API ključ
1. Izradite MiniMax API ključ putem svojeg MiniMax računa
2. Čuvajte ključ na sigurnom mjestu

### 3. Postavite varijable okruženja

#### U sustavu Windows (naredbeni redak):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### U sustavu Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### U sustavu macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Postavljanje i instalacija

1. **Klonirajte projektni direktorij ili prijeđite u njega**

2. **Instalirajte ovisnosti**:
   ```cmd
   mvnw clean install
   ```
   U sustavu macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Ili ako je Maven instaliran globalno:
   ```cmd
   mvn clean install
   ```

3. **Postavite varijable okruženja** (pogledajte gornji odjeljak „Dohvaćanje API ključa”)

4. **Pokrenite MCP uslugu kalkulatora**:
   Pokrenite povezani poslužitelj kalkulatora prije klijenta. Njegova krajnja točka za Streamable HTTP
   je `http://127.0.0.1:8080/mcp`.

## Pokretanje aplikacije

U sustavu Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

U sustavu macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Što aplikacija radi

Aplikacija prikazuje tri glavne interakcije s uslugom kalkulatora:

1. **Zbrajanje**: Izračunava zbroj brojeva 24.5 i 17.3
2. **Kvadratni korijen**: Izračunava kvadratni korijen broja 144
3. **Pomoć**: Prikazuje dostupne funkcije kalkulatora

## Očekivani izlaz

Ako se aplikacija uspješno pokrene, trebali biste vidjeti izlaz sličan ovom:
Formulacije modela i odabir alata mogu se razlikovati.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Otklanjanje poteškoća

### Česti problemi

1. **"OPENAI_API_KEY varijabla okruženja nije postavljena"**
   - Postavite `OPENAI_API_KEY` u istom terminalu u kojem pokrećete aplikaciju.
   - Ako otvorite novi terminal, ponovno je postavite prije pokretanja aplikacije.

2. **Veza s adresom odbijena `127.0.0.1:8080`**
   - Provjerite radi li MCP usluga kalkulatora na priključku 8080
   - Provjerite koristi li neka druga usluga priključak 8080

3. **"Provjera autentičnosti nije uspjela"**
   - Provjerite je li API ključ valjan
   - Provjerite podudara li se `OPENAI_BASE_URL` s krajnjom točkom koju ste namjeravali koristiti

4. **Pogreške pri izgradnji Mavenom**
   - Provjerite koristite li Java 25 LTS: `java -version`
   - Pokušajte očistiti izgradnju: `mvnw clean`

### Otklanjanje pogrešaka

Da biste omogućili zapisivanje pogrešaka, pri pokretanju dodajte sljedeći argument JVM-a:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Zapisnici mogu sadržavati podatke zahtjeva; koristite primjere koji ne sadrže osjetljive podatke i pregledajte ih
prije dijeljenja.

## Konfiguracija

Aplikacija je konfigurirana tako da:

- koristi `MiniMax-M3.1-Flash` prema zadanim postavkama; postavite `MINIMAX_MODEL_ID=MiniMax-M3` za
  drugi trenutačni model
- zadržava izričito konfigurirane zastarjele ili prilagođene `MINIMAX_MODEL_ID` vrijednosti;
  dostupnost ovisi o vašoj krajnjoj točki
- povezuje se s `OPENAI_BASE_URL` ako je postavljen; u suprotnom koristi `https://api.minimaxi.com/v1` ako je `MINIMAX_REGION=cn_zh`, odnosno `https://api.minimax.io/v1` prema zadanim postavkama
- povezuje se s MCP uslugom na adresi `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- koristi vremensko ograničenje od 60 sekundi za zahtjeve

## Ovisnosti

Glavne ovisnosti korištene u ovom projektu:
- **LangChain4j**: Za integraciju umjetne inteligencije i upravljanje alatima
- **LangChain4j MCP**: Za podršku za Model Context Protocol
- **LangChain4j OpenAI official**: Za integraciju s API-jem tvrtke MiniMax kompatibilnim s OpenAI-jem
- **Spring Boot**: Za aplikacijski okvir i ubrizgavanje ovisnosti

## Testiranje bez vjerodajnica za usluge u oblaku

Pokrenite `mvn clean verify` za izvršavanje testova zahtjeva prema modelu pomoću lokalnih zamjenskih objekata,
kao i testnog MCP pribora za trenutačni protokol koji provjerava tvorničku metodu
produkcijskog klijenta. Ne šalju se zahtjevi uslugama MiniMax ni Azure. Za pozive modelu uživo potrebne su vaše
vlastite vjerodajnice, a izvanmrežni skup testova ne potvrđuje njihov rad.

## Licenca

Pojedinosti potražite u licenci [spremišta](../../../../../../LICENSE) .

## Provjerite svoje razumijevanje

Dokazuje li izvanmrežni test da vjerodajnice za pružatelja usluge rade? Ne. Za pozive uživo
potrebne su vaše vjerodajnice i dostupna implementacija.

## Sažetak

Klijent povezuje model s alatima kalkulatora koje izlaže MCP poslužitelj.

## Što slijedi

Nastavite s [korištenjem poslužitelja u VS Codeu.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->