# Osvedčené bezpečnostné postupy pre MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenčný materiál pre stredne pokročilých až pokročilých. **Odhadovaný čas:** 30 minút,
bez času na nastavenie.

**Predpoklady:** Najprv absolvujte [bezpečnostnú lekciu](./README.md) .
**JWT** je formát tokenu, ktorý obsahuje nároky; jeho publikum označuje zamýšľanú
službu a rozsah označuje povolené operácie.
[Pokročilé pojmy](./README.md#terms-for-the-advanced-references) vysvetľujú MRTR,
PKCE a registráciu klientov.

## Ciele vzdelávania

Po prečítaní tejto príručky budete vedieť:

- Rozlišovať medzi overovaním tokenov, vlastníctvom stavu a kontrolami obsahu nástrojov.
- Vybrať časti bezpečnostného kontrolného zoznamu, ktoré sa vzťahujú na revíziu servera.

## Vyberte si postup kontroly

Začnite zabezpečením tokenov, identifikátormi stavu, hrozbami špecifickými pre AI a oprávneniami
(časti 1–4). Časti 5–12 sa venujú voliteľným prevádzkovým a podnikovým
postupom. Pri každom opatrení určte komponent, ktorý ho vynucuje, a
dôkazy, ktoré by ste preskúmali; samotný kontrolný zoznam server nezabezpečí.

**Kontrola:** Ak volajúci predloží platný token určený pre iný server, mal by
ho tento server prijať? Nie. Token musí byť vydaný pre tento server a musí spĺňať jeho
požiadavky na autorizáciu vrátane prípadného povinného rozsahu.

> **Dôležité:** Tento dokument vychádza z
> [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> a oficiálnych
> [Osvedčených bezpečnostných postupov MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Postupujte podľa [špecifikácie autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [aktuálneho kontrolného zoznamu modelu požiadaviek](./README.md#secure-the-current-request-model).
Použite [spustiteľný príklad autorizácie](./samples/cimd-dcr-auth/README.md) na
precvičenie overovania JWT pri každej požiadavke a rozsahov špecifických pre jednotlivé operácie.

## Aktuálne hranice protokolu

MCP `2026-07-28` je bezstavový: nepoužíva `initialize`, hlavičky protokolových relácií ani
samostatný prúd GET. Možnosti zisťujte pomocou `server/discover` a pri každej požiadavke posielajte
vyhradené `_meta` polia. Pri HTTP zrkadlite verziu,
metódu a pomenovanú operáciu v `MCP-Protocol-Version`, `Mcp-Method`a
`Mcp-Name`. Overte `Host` a prípadnú prítomnú `Origin`.

Výsledky obsahujú `resultType`; rady o ukladaní do vyrovnávacej pamäte závislé od volajúceho uchovávajte v súkromí a
opätovne autorizujte čítania z vyrovnávacej pamäte. Ďalšie vstupy používajú MRTR, nie nezávislé
požiadavky iniciované serverom. Integritu chránené `requestState` naviažte na
volajúceho, pôvodnú operáciu a čas vypršania platnosti; opakované pokusy znova autorizujte a v prípade potreby vynucujte
jednorazové použitie.

## 🏔️ Praktické bezpečnostné školenie

Na získanie praktických skúseností s implementáciou odporúčame **[workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – komplexnú komentovanú výpravu za zabezpečením serverov MCP v Azure. Workshop sa venuje všetkým rizikám z OWASP MCP Top 10 prostredníctvom metodiky „zraniteľné → zneužiť → opraviť → overiť“.

Všetky postupy v tomto dokumente sú v súlade s **[bezpečnostnou príručkou OWASP MCP pre Azure](https://microsoft.github.io/mcp-azure-security-guide/)** s odporúčaniami na implementáciu špecifickú pre Azure.

## Základné bezpečnostné postupy pre implementácie MCP

Model Context Protocol prináša jedinečné bezpečnostné výzvy, ktoré presahujú
rámec tradičného zabezpečenia softvéru. Tieto postupy sa venujú základným
požiadavkám a hrozbám špecifickým pre MCP vrátane vkladania pokynov do promptov,
otrávenia nástrojov, únosu identifikátorov stavu, problému zmäteného zástupcu a
zraniteľností spočívajúcich v prepúšťaní tokenov.

### **POVINNÉ bezpečnostné požiadavky** 

**Kľúčové požiadavky špecifikácie MCP:**

> **NESMÚ**: Servery MCP **NESMÚ** prijímať žiadne tokeny, ktoré neboli výslovne vydané pre server MCP
> 
> **MUSIA**: Servery MCP implementujúce autorizáciu **MUSIA** overovať VŠETKY prichádzajúce požiadavky
>  
> **NESMÚ**: Servery MCP **NESMÚ** považovať samotné vlastníctvo identifikátora stavu za autentifikáciu
>
> **MUSIA**: Proxy servery MCP používajúce statické ID klienta tretej strany **MUSIA**
> získať súhlas pre každého klienta MCP pred preposlaním autorizácie

---

## 1. **Zabezpečenie tokenov a autentifikácia**

**Opatrenia na autentifikáciu a autorizáciu:**
   - **Dôkladná kontrola autorizácie**: Vykonávajte komplexné audity logiky autorizácie servera MCP, aby ste zabezpečili prístup k prostriedkom len pre zamýšľaných používateľov a klientov
   - **Integrácia externého poskytovateľa identity**: Používajte zavedených poskytovateľov identity, ako je Microsoft Entra ID, namiesto vytvárania vlastného overovania
   - **Overovanie publika tokenu**: Vždy overte, že tokeny boli výslovne vydané pre váš server MCP – nikdy neprijímajte nadradené tokeny
   - **Správny životný cyklus tokenov**: Zaveďte bezpečnú rotáciu tokenov a pravidlá ich vypršania a zabráňte opakovanému použitiu tokenov
   - **Zisťovanie prostriedku**: Zverejnite metadáta RFC 9728 a `resource_metadata`
     výzvu; zahrňte RFC 8707 `resource` do autorizačných požiadaviek a požiadaviek na token
   - **Naviazanie na vydavateľa**: Ukladajte registrácie a tokeny s kľúčom podľa vydavateľa a
     pri výbere nového autorizačného servera vykonajte registráciu znova

**Bezpečné ukladanie tokenov:**
   - Na ukladanie všetkých tajomstiev používajte Azure Key Vault alebo podobné bezpečné úložiská poverení
   - Šifrujte tokeny pri ukladaní aj prenose
   - Pravidelne rotujte poverenia a monitorujte neoprávnený prístup

## 2. **Zabezpečenie identifikátorov stavu a prenosu**

**Postupy bezpečnej správy stavu aplikácie:**

- **Nepriehľadné identifikátory stavu**: Používajte bezpečné, nedeterministické identifikátory pre
   stav aplikácie, ktorý pretrváva medzi požiadavkami
- **Naviazanie na konkrétneho používateľa**: Naviažte identifikátory na strane servera na autentifikovaného
   používateľa a odmietajte ich opätovné použitie iným používateľom
- **Správa životného cyklu**: Nechajte platnosť identifikátorov vypršať a odvolávajte ich, aby ste obmedzili obdobia
   zraniteľnosti
- **Autorizácia pri každej požiadavke**: Nikdy nepovažujte identifikátor stavu za autentifikáciu;
   autorizujte každú požiadavku, ktorá ho obsahuje

**Zabezpečenie transportnej vrstvy:**

- V produkčnom prostredí vyžadujte HTTPS pre vzdialené prenosy HTTP
- Pre lokálne servery stdio používajte izoláciu procesov a poverenia z prostredia
- Nakonfigurujte moderné TLS so správnou rotáciou a overovaním certifikátov

## 3. **Ochrana pred hrozbami špecifickými pre AI** 🤖

**Ochrana pred vkladaním pokynov do promptov:**
   - **Microsoft Prompt Shields**: Nasaďte AI Prompt Shields na rozšírené zisťovanie a filtrovanie škodlivých pokynov
   - **Overovanie vstupu**: Overujte argumenty a vynucujte autorizáciu; samotné overovanie vstupu nezabráni každému útoku založenému na vkladaní pokynov do promptov ani každému útoku typu zmätený zástupca
   - **Hranice obsahu**: S výstupmi nástrojov, textom prostriedkov a metadátami zaobchádzajte ako s
     nedôveryhodnými údajmi. Oddeľovače ani klasifikátory nie sú autorizačné mechanizmy

**Prevencia otrávenia nástrojov:**
   - **Overovanie metadát nástrojov**: Zavádzajte kontroly integrity definícií nástrojov a sledujte neočakávané zmeny
   - **Dynamické monitorovanie nástrojov**: Monitorujte správanie počas behu a nastavte upozornenia na neočakávané vzorce vykonávania
   - **Procesy schvaľovania**: Vyžadujte výslovné schválenie používateľa pri úpravách nástrojov a zmenách možností

## 4. **Riadenie prístupu a oprávnenia**

**Princíp najnižších oprávnení:**
   - Udeľujte serverom MCP iba minimálne oprávnenia potrebné na zamýšľanú funkčnosť
   - Zaveďte riadenie prístupu na základe rolí (RBAC) s podrobnými oprávneniami
   - Pravidelne kontrolujte oprávnenia a priebežne sledujte eskaláciu privilégií

**Riadenie oprávnení za behu:**
   - Uplatňujte limity prostriedkov, aby ste zabránili útokom vyčerpávajúcim prostriedky
   - Na prostredia vykonávania nástrojov používajte izoláciu kontajnerov  
   - Po kanonikalizácii a vyriešení symbolických odkazov obmedzte prístup k súborovému systému;
     explicitné argumenty ciest ani URI prostriedkov neudeľujú oprávnenie
   - Pre administratívne funkcie zavádzajte prístup just-in-time

## 5. **Bezpečnosť obsahu a monitorovanie**

**Implementácia bezpečnosti obsahu:**
   - **Integrácia Azure Content Safety**: Používajte Azure Content Safety na zisťovanie škodlivého obsahu, pokusov o prelomenie ochrany a porušení zásad
   - **Analýza správania**: Zaveďte monitorovanie správania za behu na zisťovanie anomálií pri vykonávaní servera MCP a nástrojov
   - **Komplexné zaznamenávanie udalostí**: Zaznamenávajte všetky pokusy o autentifikáciu, vyvolania nástrojov a bezpečnostné udalosti do zabezpečeného úložiska odolného voči neoprávneným zmenám

**Priebežné monitorovanie:**
   - Upozorňovanie v reálnom čase na podozrivé vzorce a pokusy o neoprávnený prístup  
   - Integrácia so systémami SIEM na centralizovanú správu bezpečnostných udalostí
   - Pravidelné bezpečnostné audity a penetračné testovanie implementácií MCP

## 6. **Zabezpečenie dodávateľského reťazca**

**Overovanie komponentov:**
   - **Kontrola závislostí**: Používajte automatizované skenovanie zraniteľností všetkých softvérových závislostí a komponentov AI
   - **Overovanie pôvodu**: Overujte pôvod, licencie a integritu modelov, zdrojov údajov a externých služieb
   - **Podpísané balíky**: Používajte balíky podpísané kryptografickými prostriedkami a pred nasadením overujte ich podpisy

**Zabezpečený vývojový proces:**
   - **GitHub Advanced Security**: Zaveďte skenovanie tajomstiev, analýzu závislostí a statickú analýzu CodeQL
   - **CI/Zabezpečenie CD**: Integrujte overovanie zabezpečenia do celého procesu automatizovaného nasadzovania
   - **Integrita artefaktov**: Zaveďte kryptografické overovanie nasadených artefaktov a konfigurácií

## 7. **Zabezpečenie OAuth a prevencia problému zmäteného zástupcu**

**Implementácia OAuth 2.1:**

- **PKCE**: Používajte tok autorizačného kódu s **S256**
- **Registrácia klienta**: Uprednostňujte dokumenty metadát ID klienta alebo
  predbežnú registráciu; zastaranú dynamickú registráciu klientov používajte iba ako
  záložnú možnosť kompatibility
- **Výslovný súhlas**: Proxy servery MCP používajúce statické ID klienta tretej strany musia
  získať súhlas pre každého klienta MCP pred preposlaním autorizácie
- **Overovanie URI presmerovania**: Vyžadujte presnú kontrolu URI presmerovania a ID klienta
- **Vydavateľ odpovede**: Ak je prítomný RFC 9207, porovnajte ho `iss` presne s
  overeným vydavateľom zaznamenaným pred presmerovaním, aj keď nebol oznámený.
  Odmietnite chýbajúci `iss` pred výmenou kódu, ak bola podpora oznámená
- **CIMD a SSRF pri zisťovaní**: Overujte identitu metadát a URI presmerovania.
  Obmedzte odchádzajúce pripojenia, vyriešené IP adresy, presmerovania, zmeny DNS, veľkosť odpovedí a
  časové limity; nepredpokladajte, že načítanie HTTPS URL je bezpečné

### Poznámky k zastaraným prvkom

[Roots, Sampling, Logging a DCR sú zastarané](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
a v tejto revízii neboli odstránené. Uprednostňujte explicitné argumenty ciest s obmedzeným prístupom,
priame API poskytovateľov, stderr/OpenTelemetry a CIMD alebo predbežnú registráciu.
Ak sa protokolové zaznamenávanie zachová, nastavte `io.modelcontextprotocol/logLevel` v
každej požiadavke `_meta`; nepoužívajte trvalé nastavenie úrovne zaznamenávania.

**Zabezpečenie proxy serverov:**

- Zabráňte obídeniu autorizácie zneužitím statického ID klienta
- Zaveďte správne procesy súhlasu pri prístupe k API tretích strán
- Sledujte krádež autorizačných kódov a neoprávnený prístup k API

## 8. **Reakcia na incidenty a obnova**

**Schopnosť rýchlej reakcie:**
   - **Automatizovaná reakcia**: Zaveďte automatizované systémy na rotáciu poverení a obmedzenie hrozieb
   - **Postupy vrátenia zmien**: Možnosť rýchlo obnoviť známe bezpečné konfigurácie a komponenty
   - **Forenzné možnosti**: Podrobné záznamy auditu a udalostí na vyšetrovanie incidentov

**Komunikácia a koordinácia:**
   - Jasné postupy eskalácie bezpečnostných incidentov
   - Integrácia s tímami organizácie pre reakciu na incidenty
   - Pravidelné simulácie bezpečnostných incidentov a stolové cvičenia

## 9. **Súlad a správa**

**Súlad s predpismi:**
   - Zabezpečte, aby implementácie MCP spĺňali požiadavky konkrétneho odvetvia (GDPR, HIPAA, SOC 2)
   - Zaveďte klasifikáciu údajov a opatrenia na ochranu súkromia pri spracovaní údajov AI
   - Udržiavajte komplexnú dokumentáciu na účely auditov súladu

**Riadenie zmien:**
   - Formálne procesy bezpečnostnej kontroly všetkých úprav systémov MCP
   - Správa verzií a procesy schvaľovania zmien konfigurácie
   - Pravidelné hodnotenia súladu a analýza nedostatkov

## 10. **Pokročilé bezpečnostné opatrenia**

**Architektúra nulovej dôvery:**
   - **Nikdy nedôverujte, vždy overujte**: Priebežné overovanie používateľov, zariadení a pripojení
   - **Mikrosegmentácia**: Podrobné sieťové riadenie izolujúce jednotlivé komponenty MCP
   - **Podmienený prístup**: Riadenie prístupu podľa rizika, ktoré sa prispôsobuje aktuálnemu kontextu a správaniu

**Ochrana aplikácií za behu:**
   - **Vlastná ochrana aplikácie za behu (RASP)**: Zaveďte techniky RASP na zisťovanie hrozieb v reálnom čase
   - **Monitorovanie výkonu aplikácií**: Sledujte anomálie výkonu, ktoré môžu signalizovať útoky
   - **Dynamické bezpečnostné zásady**: Zaveďte bezpečnostné zásady, ktoré sa prispôsobujú aktuálnym hrozbám

## 11. **Integrácia s ekosystémom zabezpečenia Microsoft**

**Komplexné zabezpečenie Microsoft:**
   - **Microsoft Defender for Cloud**: Správa stavu zabezpečenia cloudu pri úlohách MCP
   - **Azure Sentinel**: Natívne cloudové možnosti SIEM a SOAR na rozšírené zisťovanie hrozieb
   - **Microsoft Purview**: Správa údajov a súlad pre pracovné postupy AI a zdroje údajov

**Správa identít a prístupu:**
   - **Microsoft Entra ID**: Podniková správa identít so zásadami podmieneného prístupu
   - **Správa privilegovaných identít (PIM)**: Prístup just-in-time a procesy schvaľovania administratívnych funkcií
   - **Ochrana identít**: Podmienený prístup založený na riziku a automatizovaná reakcia na hrozby

## 12. **Neustály vývoj zabezpečenia**

**Udržiavanie aktuálnych znalostí:**
   - **Sledovanie špecifikácie**: Pravidelne kontrolujte aktualizácie špecifikácie MCP a zmeny bezpečnostných odporúčaní
   - **Spravodajské informácie o hrozbách**: Integrácia informačných kanálov hrozieb špecifických pre AI a indikátorov kompromitácie
   - **Zapojenie do bezpečnostnej komunity**: Aktívna účasť v bezpečnostnej komunite MCP a programoch zverejňovania zraniteľností

**Adaptívne zabezpečenie:**
   - **Zabezpečenie strojového učenia**: Používajte detekciu anomálií založenú na strojovom učení na identifikáciu nových vzorcov útokov
   - **Prediktívna analýza zabezpečenia**: Zaveďte prediktívne modely na proaktívnu identifikáciu hrozieb
   - **Automatizácia zabezpečenia**: Automatizované aktualizácie bezpečnostných zásad na základe informácií o hrozbách a zmien špecifikácie

---

## **Kľúčové bezpečnostné zdroje**

### **Oficiálna dokumentácia MCP**
- [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bezpečnostné osvedčené postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Špecifikácia autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Zdroje OWASP pre zabezpečenie MCP**
- [Sprievodca zabezpečením OWASP MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexný OWASP MCP Top 10 s implementáciou v Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficiálne bezpečnostné riziká MCP od OWASP
- [Workshop summitu o bezpečnosti MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktické školenie o zabezpečení MCP v Azure

### **Bezpečnostné riešenia spoločnosti Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Zabezpečenie Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Bezpečnostné štandardy**
- [Osvedčené postupy zabezpečenia OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pre veľké jazykové modely](https://genai.owasp.org/)
- [Rámec riadenia rizík AI od NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Sprievodcovia implementáciou**
- [Brána overovania MCP v Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID so servermi MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Bezpečnostné upozornenie:** Bezpečnostné postupy MCP sa rýchlo vyvíjajú. Vždy si overte súlad
> s aktuálnou [špecifikáciou MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> a [oficiálnou bezpečnostnou dokumentáciou](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> pred implementáciou.

## Zhrnutie

Overovanie tokenov, rozhodovanie o prístupe, kontroly vlastníctva stavu a kontrola obsahu chránia rôzne hranice.
Žiadna z nich nenahrádza ostatné.

## Čo ďalej

- Predchádzajúce: [Stručný prehľad zabezpečenia](./mcp-best-practices.md)
- Voliteľný ďalší krok: [Bezpečnostné opatrenia MCP](./mcp-security-controls.md)
- Späť na: [Prehľad modulu zabezpečenia](./README.md)
- Pokračujte v základnej ceste: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->