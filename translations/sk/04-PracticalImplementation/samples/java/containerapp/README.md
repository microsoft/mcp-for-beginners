# Kalkulačka s kontrolou bezpečnosti obsahu

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 a
LangChain4j 1.24.1. Klient MCP výslovne vyberá `2026-07-28`, bez
náhradného použitia staršej verzie.

Toto je pokročilá voliteľná vetva
[lekcie o praktickej implementácii](../../../README.md), ktorá trvá približne 60 až 120
minút bez započítania nastavenia, sťahovania a zriaďovania cloudových služieb. Mali by ste
ovládať Javu, spúšťanie HTTP servera MCP a prácu s premennými prostredia.
Offline testy nepotrebujú žiadne prostriedky Azure; webové cvičenie vyžaduje nasadený model
Microsoft Foundry, prostriedok Azure Content Safety a spustený
server kalkulačky. Cloudové služby môžu byť spoplatnené.

Budete sledovať, ako požiadavka prechádza kontrolou, modelom a nástrojom kalkulačky, a
určíte, ktoré kontroly nenahrádzajú autentifikáciu ani autorizáciu.
LangChain4j je knižnica pre Javu, ktorá pripája model ku klientovi MCP.
Koncový bod je adresa, ktorú aplikácia používa na prístup k službe.
Nasadený model je model sprístupnený na koncovom bode služby.

## Architektúra systému

Tento projekt predstavuje webovú aplikáciu, ktorá kontroluje bezpečnosť obsahu pred odovzdaním používateľských požiadaviek službe kalkulačky prostredníctvom protokolu Model Context Protocol (MCP).

![Sekvenčný diagram zobrazujúci kontrolu požiadavky, volania kalkulačky a kontrolu odpovede.](../../../../../../translated_images/sk/plant.b079fed84e945b7c.webp)

Krok „Zobraziť upozornenie“ v diagrame je pri nebezpečnej odpovedi neúplný:
zobrazená bezpečnostná analýza obsahuje aj text označenej odpovede.

### Ako to funguje

1. **Vstup používateľa**: Používateľ zadá vo webovom rozhraní požiadavku na výpočet
2. **Kontrola bezpečnosti obsahu (Vstup)**: Požiadavku analyzuje Azure Content Safety API
3. **Rozhodnutie o bezpečnosti (Vstup)**:
   - Ak je obsah bezpečný (závažnosť < 2 vo všetkých kategóriách), odošle sa kalkulačke
   - Ak je obsah označený ako potenciálne škodlivý, proces sa zastaví a vráti upozornenie
4. **Integrácia kalkulačky**: Bezpečný obsah spracuje LangChain4j, ktorý komunikuje so serverom kalkulačky MCP
5. **Kontrola bezpečnosti obsahu (Výstup)**: Odpoveď bota analyzuje Azure Content Safety API
6. **Rozhodnutie o bezpečnosti (Výstup)**:
   - Ak je odpoveď bota bezpečná, zobrazí sa používateľovi
   - Ak je odpoveď bota označená ako potenciálne škodlivá, pole odpovede
     zobrazí upozornenie, ale zobrazená bezpečnostná analýza stále obsahuje
     text označenej odpovede
7. **Odpoveď**: Výsledky (ak sú bezpečné) sa zobrazia používateľovi spolu s oboma bezpečnostnými analýzami

## Použitie Model Context Protocol so službami kalkulačky

Tento projekt ukazuje, ako pomocou Model Context Protocol (MCP) volať služby kalkulačky MCP z LangChain4j. Implementácia používa lokálny server MCP spustený na porte 8080 na poskytovanie operácií kalkulačky.

### Nastavenie Azure Content Safety

Pred použitím funkcií kontroly bezpečnosti obsahu musíte vytvoriť prostriedok služby Azure Content Safety:

1. Prihláste sa do [Azure Portal](https://portal.azure.com)
2. Kliknite na „Create a resource“ a vyhľadajte „Content Safety“
3. Vyberte „Content Safety“ a kliknite na „Create“
4. Zadajte jedinečný názov prostriedku
5. Vyberte predplatné a skupinu prostriedkov (alebo vytvorte novú skupinu)
6. Vyberte podporovanú oblasť (podrobnosti nájdete v časti [Dostupnosť v oblastiach](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) služby)
7. Vyberte vhodnú cenovú úroveň
8. Kliknutím na „Create“ nasaďte prostriedok
9. Po dokončení nasadenia kliknite na „Go to resource“
10. Na ľavom paneli v časti „Resource Management“ vyberte „Keys and Endpoint“
11. Skopírujte jeden z kľúčov a URL koncového bodu na použitie v ďalšom kroku

### Konfigurácia premenných prostredia

Nastavte koncový bod modelu Microsoft Foundry, kľúč API a názov existujúceho
nasadenia v termináli, z ktorého spustíte aplikáciu. Nasledujúci
príklad je určený pre PowerShell; zástupné hodnoty nahraďte lokálne a kľúče nikdy neukladajte do repozitára:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

V prostredí POSIX použite namiesto toho `export` :

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Pre funkcie kontroly bezpečnosti obsahu nastavte:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikácia potrebuje platné prihlasovacie údaje. Ak nastavenia Content Safety chýbajú,
použijú sa zástupné hodnoty, ktoré neumožňujú autentifikáciu; chýbajúci
koncový bod modelu tiež zabráni spusteniu. Nevkladajte tajné údaje do požiadaviek ani
nezdieľajte výstup terminálu, ktorý ich obsahuje.

### Spustenie servera kalkulačky MCP

V samostatnom termináli postupujte podľa
[pokynov pre server kalkulačky v Jave](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
a zostavte a spustite server na localhost:8080. Počas používania
aplikácie ho nechajte spustený. Klient sa pripája k `http://127.0.0.1:8080/mcp` pomocou prenosu Streamable
HTTP.

## Opis projektu

Tento projekt ukazuje integráciu Model Context Protocol (MCP) s LangChain4j na volanie služieb kalkulačky. Medzi hlavné funkcie patria:

- Použitie MCP na pripojenie k službe kalkulačky pre základné matematické operácie
- Dvojvrstvová kontrola bezpečnosti obsahu používateľských požiadaviek aj odpovedí bota
- Integrácia s nasadeným modelom Microsoft Foundry prostredníctvom LangChain4j
- Použitie prenosu Streamable HTTP pre MCP (LangChain4j `StreamableHttpMcpTransport`)
- Vytvorené pomocou Java 25 LTS, Spring Boot 4.1.2 a LangChain4j 1.24.1

## Zostavenie a testovanie

```powershell
mvn clean verify
```

Tento príkaz spustite z adresára `04-PracticalImplementation/samples/java/containerapp` a
očakávajte výstup Maven `BUILD SUCCESS`. Ak sa Maven alebo Java nenájdu, skontrolujte
nainštalované verzie a premennú terminálu `PATH`; ak sťahovanie závislostí zlyhá, skontrolujte
pripojenie k registru a po diagnostikovaní chyby to skúste znova.

Offline testy spustia lokálny testovací server a overia, či klient MCP dokáže
objavovať, vypísať a volať nástroje s požadovanou verziou a hlavičkami HTTP.
Ďalšie testy nahrádzajú model a služby Content Safety testovacími náhradami,
aby mohli kontrolovať vstupnú a výstupnú kontrolu bez Azure. Zoznam nástrojov
kalkulačky je pevne daný; klient sa neprihlasuje na odber zmien zoznamu nástrojov.

Microsoft Entra ID je služba spoločnosti Microsoft na správu identít a prístupu.
Živá služba Content Safety, volania modelu Microsoft Foundry, Entra ID a
nasadenie v Azure vyžadujú samostatné prihlasovacie údaje a treba ich overiť osobitne.
Webová aplikácia sa štandardne viaže na `127.0.0.1` ; pred jej sprístupnením mimo vášho počítača skontrolujte autentifikáciu a
ochranu HTTP.

## Integrácia Content Safety

Projekt kontroluje vstupy používateľov aj odpovede systému:

1. **Kontrola vstupu**: Všetky používateľské požiadavky sa pred spracovaním analyzujú na kategórie škodlivého obsahu, ako sú nenávistné prejavy, násilie, sebapoškodzovanie a sexuálny obsah.

2. **Kontrola výstupu**: Systém kontroluje vygenerované odpovede pomocou
   rovnakých filtrov bezpečnosti obsahu. Analýza zobrazuje kontrolovaný text
   vrátane označených odpovedí.

Kontrola znižuje riziko, ale nezaručuje odhalenie všetkého škodlivého
obsahu. Posúďte kategórie a prahové hodnoty služby podľa svojho prípadu použitia.

## Webový klient

Aplikácia obsahuje používateľsky prívetivé webové rozhranie, ktoré umožňuje používateľom pracovať so systémom kalkulačky s kontrolou bezpečnosti obsahu:

### Funkcie webového rozhrania

- Jednoduchý a intuitívny formulár na zadávanie požiadaviek na výpočet
- Dvojvrstvová kontrola bezpečnosti obsahu (vstup a výstup)
- Spätná väzba o bezpečnosti požiadavky a odpovede v reálnom čase
- Farebne odlíšené indikátory bezpečnosti na jednoduché vyhodnotenie
- Prehľadný responzívny dizajn fungujúci na rôznych zariadeniach
- Príklady bezpečných požiadaviek na usmernenie používateľov

### Použitie webového klienta

1. Spustite aplikáciu:
   ```sh
   mvn spring-boot:run
   ```

2. Otvorte prehliadač a prejdite na `http://localhost:8087`

3. Do príslušného textového poľa zadajte požiadavku na výpočet (napr. „Vypočítaj súčet 24.5 a 17.3“)

4. Kliknutím na „Submit“ spracujte požiadavku

5. Pozrite si výsledky, ktoré budú obsahovať:
   - Analýzu bezpečnosti obsahu vašej požiadavky
   - Vypočítaný výsledok (ak bola požiadavka bezpečná)
   - Analýzu bezpečnosti obsahu odpovede bota
   - Prípadné bezpečnostné upozornenia, ak bol vstup alebo výstup označený

V uvedenom príklade by úspešná odpoveď mala zobraziť výsledok `41.8`
a obe bezpečnostné analýzy. Znenie odpovede modelu sa môže líšiť. Ak spustenie zlyhá,
skontrolujte premenné prostredia a overte, či kalkulačka počúva na
porte 8080. Ak kontrola alebo volania modelu zlyhajú, skontrolujte príslušný koncový bod,
nasadenie, prihlasovacie údaje a prístup k službe; pri zdieľaní chýb
nezverejňujte prihlasovacie údaje. Stlačením Ctrl+C v každom termináli zastavte oba lokálne procesy.
Po dokončení odstráňte všetky cloudové prostriedky vytvorené len pre toto cvičenie.

## Overenie a pokračovanie

**Overenie:** Znamená úspešná kontrola vstupu, že vygenerovaná odpoveď je bezpečná
alebo že používateľ má oprávnenie volať nástroj? Nie. Aplikácia kontroluje
odpoveď samostatne a kontrola neudeľuje oprávnenie ani nezaručuje
bezpečnosť.

Aplikácia kontroluje požiadavku, pri prijatom vstupe zavolá model a kalkulačku
a skontroluje odpoveď. Ukážka je lokálnou demonštráciou, nie
bezpečnostnou hranicou pre produkčné prostredie.
Vráťte sa k [cvičeniu lekcie](../../../README.md#exercise) alebo pokračujte na
[osvedčené postupy](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->