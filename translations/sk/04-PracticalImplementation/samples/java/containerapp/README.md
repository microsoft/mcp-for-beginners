# Kalkulačka bezpečnosti obsahu

Táto lekcia používa [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 a
LangChain4j 1.24.1. Klient MCP explicitne vyberá `2026-07-28`, bez
náhradnej podpory staršej verzie.

Ide o pokročilú voliteľnú časť
[praktickej implementačnej lekcie](../../../README.md), ktorá zaberie od 60 do 120
minút, bez započítania nastavenia, sťahovania a zriaďovania cloudových zdrojov. Mali by ste
sa dobre orientovať v jazyku Java, spúšťaní servera MCP cez HTTP a premenných prostredia.
Offline testy nevyžadujú zdroje Azure; webové cvičenie vyžaduje nasadený model
Microsoft Foundry, zdroj Azure Content Safety a spustený server
kalkulačky. Cloudové služby môžu byť spoplatnené.

Sledovaním výzvy cez kontrolu, model a nástroj kalkulačky zistíte, ktoré kontroly
nenahrádzajú autentifikáciu ani autorizáciu.
LangChain4j je knižnica jazyka Java, ktorá prepája model s klientom MCP. Koncový
bod je adresa, ktorú aplikácia používa na prístup k službe. Nasadenie modelu
je model sprístupnený na koncovom bode služby.

## Architektúra systému

Tento projekt predstavuje webovú aplikáciu, ktorá pred odovzdaním používateľských výziev kalkulačkovému serveru prostredníctvom protokolu Model Context Protocol kontroluje bezpečnosť obsahu (MCP).

![Sekvenčný diagram zobrazujúci kontrolu výzvy, volania kalkulačky a kontrolu odpovede.](../../../../../../translated_images/sk/plant.b079fed84e945b7c.webp)

Krok „Zobraziť upozornenie“ v diagrame nie je úplný pre nebezpečnú odpoveď:
zobrazená analýza bezpečnosti obsahuje aj označený text odpovede.

### Ako to funguje

1. **Vstup používateľa**: Používateľ zadá výzvu na výpočet vo webovom rozhraní
2. **Kontrola bezpečnosti obsahu (vstupu)**: Výzvu analyzuje rozhranie Azure Content Safety API
3. **Rozhodnutie o bezpečnosti (vstupu)**:
   - Ak je obsah bezpečný (závažnosť < vo všetkých kategóriách je nižšia ako 2), pokračuje sa ku kalkulačke
   - Ak je obsah označený ako potenciálne škodlivý, proces sa zastaví a zobrazí sa upozornenie
4. **Integrácia kalkulačky**: Bezpečný obsah spracuje LangChain4j, ktorý komunikuje so serverom kalkulačky MCP
5. **Kontrola bezpečnosti obsahu (výstupu)**: Odpoveď bota analyzuje rozhranie Azure Content Safety API
6. **Rozhodnutie o bezpečnosti (výstupu)**:
   - Ak je odpoveď bota bezpečná, zobrazí sa používateľovi
   - Ak je odpoveď bota označená ako potenciálne škodlivá, pole odpovede
     zobrazí upozornenie, no zobrazená analýza bezpečnosti stále obsahuje
     označený text odpovede
7. **Odpoveď**: Výsledky (ak sú bezpečné) sa zobrazia používateľovi spolu s oboma analýzami bezpečnosti

## Používanie protokolu Model Context Protocol so službami kalkulačky

Tento projekt ukazuje, ako používať protokol Model Context Protocol (MCP) na volanie služieb kalkulačky MCP z LangChain4j. Implementácia používa lokálny server MCP spustený na porte 8080, ktorý poskytuje operácie kalkulačky.

### Nastavenie Azure Content Safety

Skôr než začnete používať funkcie kontroly bezpečnosti obsahu, musíte vytvoriť zdroj služby Azure Content Safety:

1. Prihláste sa do [Azure Portal](https://portal.azure.com)
2. Kliknite na „Create a resource“ a vyhľadajte „Content Safety“
3. Vyberte „Content Safety“ a kliknite na „Create“
4. Zadajte jedinečný názov zdroja
5. Vyberte svoje predplatné a skupinu zdrojov (alebo vytvorte novú)
6. Vyberte podporovanú oblasť (pozrite si [Dostupnosť oblastí](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) podrobnosti)
7. Vyberte vhodnú cenovú úroveň
8. Kliknutím na „Create“ nasaďte zdroj
9. Po dokončení nasadenia kliknite na „Go to resource“
10. Na ľavom paneli v časti „Resource Management“ vyberte „Keys and Endpoint“
11. Skopírujte jeden z kľúčov a URL koncového bodu, ktoré použijete v ďalšom kroku

### Konfigurácia premenných prostredia

V termináli, z ktorého spustíte aplikáciu, nastavte koncový bod modelu Microsoft Foundry, kľúč API a názov existujúceho
nasadenia. Nasledujúci príklad je určený pre PowerShell; zástupné hodnoty nahraďte lokálne a nikdy nevkladajte kľúče do úložiska:
Príklad je pre PowerShell; zástupné hodnoty nahraďte lokálne a nikdy nevkladajte kľúče do úložiska:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

V prostredí POSIX použite `export` namiesto toho:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Pre funkcie bezpečnosti obsahu nastavte:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikácia potrebuje platné prihlasovacie údaje. Ak chýbajú nastavenia Content Safety,
použijú sa zástupné hodnoty, ktoré neumožňujú autentifikáciu; chýbajúci
koncový bod modelu tiež zabráni spusteniu. Nevkladajte tajné údaje do výziev ani
nezdieľajte výstup terminálu, ktorý ich obsahuje.

### Spustenie servera kalkulačky MCP

V samostatnom termináli postupujte podľa pokynov
[pre server kalkulačky v jazyku Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
a zostavte a spustite server na localhost:8080. Počas používania aplikácie ho nechajte spustený.
Klient sa pripája k `http://127.0.0.1:8080/mcp` prostredníctvom Streamable
HTTP.

## Opis projektu

Tento projekt predstavuje integráciu protokolu Model Context Protocol (MCP) s LangChain4j na volanie služieb kalkulačky. Medzi hlavné funkcie patria:

- Použitie MCP na pripojenie k službe kalkulačky na vykonávanie základných matematických operácií
- Dvojvrstvová kontrola bezpečnosti obsahu používateľských výziev aj odpovedí bota
- Integrácia s nasadeným modelom Microsoft Foundry prostredníctvom LangChain4j
- Použitie prenosu Streamable HTTP pre MCP (LangChain4j `StreamableHttpMcpTransport`)
- Vytvorené pomocou Java 25 LTS, Spring Boot 4.1.2 a LangChain4j 1.24.1

## Zostavenie a testovanie

```powershell
mvn clean verify
```

Spustite tento príkaz z `04-PracticalImplementation/samples/java/containerapp` a
očakávajte výstup Maven `BUILD SUCCESS`. Ak Maven alebo Java nie sú nájdené, skontrolujte
nainštalované verzie a terminál `PATH`; ak sa sťahovanie závislostí nepodarí, skontrolujte
pripojenie k registru a po zistení príčiny skúste znova.

Offline testy spustia lokálny testovací server a overia, či klient MCP dokáže
vyhľadať, zobraziť zoznam a volať nástroje pomocou požadovanej verzie a hlavičiek HTTP.
V iných testoch sa model a služby Content Safety nahradia testovacími náhradami,
aby bolo možné overiť kontrolu vstupu a výstupu bez Azure. Zoznam nástrojov
kalkulačky je pevne daný; klient sa neprihlasuje na odber zmien zoznamu nástrojov.

Microsoft Entra ID je služba spoločnosti Microsoft na správu identít a prístupu.
Aktívne volania Content Safety a modelov Microsoft Foundry, Entra ID a nasadenie
v Azure vyžadujú samostatné prihlasovacie údaje a musia sa kontrolovať osobitne.
Webová aplikácia predvolene počúva na adrese `127.0.0.1` ; pred sprístupnením mimo svojho počítača skontrolujte autentifikáciu a
ochranu HTTP.

## Integrácia Content Safety

Projekt kontroluje používateľské vstupy aj odpovede systému:

1. **Kontrola vstupu**: Všetky používateľské výzvy sa pred spracovaním analyzujú na kategórie škodlivého obsahu, ako sú nenávistné prejavy, násilie, sebapoškodzovanie a sexuálny obsah.

2. **Kontrola výstupu**: Systém kontroluje vygenerované odpovede pomocou
   rovnakých filtrov bezpečnosti obsahu. V analýze sa zobrazuje kontrolovaný text,
   vrátane označených odpovedí.

Kontrola znižuje riziko, ale nezaručuje, že sa odhalí všetok škodlivý obsah.
Pre svoj prípad použitia si preštudujte kategórie a prahové hodnoty služby.

## Webový klient

Aplikácia obsahuje používateľsky prívetivé webové rozhranie, ktoré umožňuje pracovať so systémom Kalkulačka bezpečnosti obsahu:

### Funkcie webového rozhrania

- Jednoduchý a intuitívny formulár na zadávanie výziev na výpočet
- Dvojvrstvová kontrola bezpečnosti obsahu (vstupu a výstupu)
- Okamžitá spätná väzba o bezpečnosti výzvy a odpovede
- Farebné indikátory bezpečnosti na jednoduchú interpretáciu
- Prehľadný responzívny dizajn fungujúci na rôznych zariadeniach
- Príklady bezpečných výziev pre používateľov

### Používanie webového klienta

1. Spustite aplikáciu:
   ```sh
   mvn spring-boot:run
   ```

2. Otvorte prehliadač a prejdite na `http://localhost:8087`

3. Zadajte výzvu na výpočet do poskytnutého textového poľa (napr. „Vypočítaj súčet 24,5 a 17,3“)

4. Kliknutím na „Submit“ spracujete svoju požiadavku

5. Zobrazia sa výsledky, ktoré budú obsahovať:
   - Analýzu bezpečnosti obsahu vašej výzvy
   - Vypočítaný výsledok (ak bola výzva bezpečná)
   - Analýzu bezpečnosti obsahu odpovede bota
   - Všetky bezpečnostné upozornenia, ak bol označený vstup alebo výstup

Pri uvedenom príklade by sa v úspešnej odpovedi mal zobraziť výsledok `41.8`
a obe analýzy bezpečnosti. Formulácia modelu sa môže líšiť. Ak sa aplikácia nespustí,
skontrolujte premenné prostredia a overte, či kalkulačka počúva na
porte 8080. Ak zlyhá kontrola alebo volanie modelu, skontrolujte príslušný koncový bod,
nasadenie, prihlasovacie údaje a prístup k službe; pri zdieľaní chýb nezverejňujte
prihlasovacie údaje. Stlačením Ctrl+C v každom termináli zastavíte oba lokálne procesy.
Po dokončení odstráňte všetky cloudové zdroje vytvorené výhradne na toto cvičenie.

## Overenie a pokračovanie

**Overenie:** Znamená úspešná kontrola vstupu, že je vygenerovaná odpoveď bezpečná
alebo že má používateľ oprávnenie volať nástroj? Nie. Aplikácia kontroluje
odpoveď samostatne a kontrola neudeľuje oprávnenie ani nezaručuje
bezpečnosť.

Aplikácia skontroluje výzvu, pri prijatom vstupe zavolá model a kalkulačku
a skontroluje odpoveď. Ukážka je lokálnou demonštráciou, nie
bezpečnostnou hranicou pre produkčné prostredie.
Vráťte sa k [praktickému cvičeniu lekcie](../../../README.md#exercise) alebo pokračujte k
[osvedčeným postupom](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->