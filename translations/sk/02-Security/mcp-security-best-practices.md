# Osvedčené postupy zabezpečenia MCP

Táto lekcia vychádza zo špecifikácie [MCP z 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenčná príručka pre stredne pokročilých až pokročilých. **Odhadovaný čas:** 30 minút,
bez času na nastavenie.

**Predpoklady:** Najprv absolvujte [lekciu o zabezpečení](./README.md) .
**JWT** je formát tokenu, ktorý obsahuje nároky; jeho cieľová skupina označuje zamýšľaný
službu a rozsah označuje povolené operácie.
[Pokročilé pojmy](./README.md#terms-for-the-advanced-references) vysvetľujú MRTR,
PKCE a registráciu klientov.

## Ciele vzdelávania

Po prečítaní tejto príručky budete vedieť:

- Rozlišovať medzi overovaním tokenov, vlastníctvom stavu a kontrolami obsahu nástrojov.
- Vybrať, ktoré časti bezpečnostného kontrolného zoznamu sa vzťahujú na kontrolu servera.

## Výber postupu kontroly

Začnite zabezpečením tokenov, identifikátormi stavu, hrozbami špecifickými pre AI a oprávneniami
(v častiach 1–4). Časti 5–12 sa týkajú voliteľných prevádzkových a podnikových
postupov. Pri každom opatrení určte komponent, ktorý ho presadzuje, a
dôkazy, ktoré by ste preskúmali; samotný kontrolný zoznam server nezabezpečí.

**Kontrola:** Ak volajúci predloží platný token určený pre iný server, má ho
tento server prijať? Nie. Token musí byť vydaný pre tento server a musí spĺňať jeho
požiadavky na autorizáciu vrátane prípadného požadovaného rozsahu.

> **Dôležité:** Tento dokument vychádza zo
> [špecifikácie MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> a z oficiálnych
> [osvedčených postupov zabezpečenia MCP.](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Riaďte sa [špecifikáciou autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [aktuálnym kontrolným zoznamom modelu požiadaviek.](./README.md#secure-the-current-request-model).
Použite [spustiteľnú ukážku autorizácie](./samples/cimd-dcr-auth/README.md) na
precvičenie overovania JWT pri každej požiadavke a rozsahov špecifických pre jednotlivé operácie.

## Aktuálne hranice protokolu

MCP `2026-07-28` je bezstavový: nepoužíva `initialize`ani hlavičky relácie protokolu, ani
samostatný prúd GET. Zisťujte možnosti pomocou `server/discover` a posielajte
vyhradené `_meta` polia v každej požiadavke. Pri HTTP zrkadlite verziu,
metódu a pomenovanú operáciu v `MCP-Protocol-Version`, `Mcp-Method`a
`Mcp-Name`. Overujte `Host` a prípadné `Origin`.

Výsledky obsahujú `resultType`; nápovedy pre vyrovnávaciu pamäť závislé od volajúceho uchovávajte v súkromí a
opätovne autorizujte čítanie z vyrovnávacej pamäte. Ďalší vstup používa MRTR, nie nezávislé
požiadavky iniciované serverom. Naviažte integritou chránené `requestState` na
volajúceho, pôvodnú operáciu a dobu platnosti; opakovanie požiadaviek znovu autorizujte a vynucujte
jednorazové použitie, ak sa vyžaduje.

## 🏔️ Praktické školenie o zabezpečení

Na získanie praktických skúseností s implementáciou odporúčame **[workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – komplexnú riadenú expedíciu zameranú na zabezpečenie serverov MCP v Azure. Workshop sa venuje všetkým rizikám z OWASP MCP Top 10 podľa metodiky „zraniteľnosť → zneužitie → oprava → overenie“.

Všetky postupy v tomto dokumente sú v súlade s **[bezpečnostnou príručkou OWASP MCP pre Azure](https://microsoft.github.io/mcp-azure-security-guide/)** a odporúčaniami pre implementáciu špecifickú pre Azure.

## Základné bezpečnostné postupy pre implementácie MCP

Model Context Protocol prináša jedinečné bezpečnostné výzvy, ktoré presahujú rámec
tradičného zabezpečenia softvéru. Tieto postupy sa zaoberajú základnými
požiadavkami a hrozbami špecifickými pre MCP vrátane vkladania pokynov do promptov, otravy
nástrojov, prevzatia identifikátorov stavu, problému zmäteného zástupcu a zraniteľností
spôsobených preposielaním tokenov.

### **POVINNÉ bezpečnostné požiadavky** 

**Kritické požiadavky zo špecifikácie MCP:**

> **NESMÚ**: servery MCP **NESMÚ** prijímať žiadne tokeny, ktoré neboli výslovne vydané pre server MCP
> 
> **MUSIA**: servery MCP implementujúce autorizáciu **MUSIA** overovať VŠETKY prichádzajúce požiadavky
>  
> **NESMÚ**: servery MCP **NESMÚ** považovať samotné držanie identifikátora stavu za autentifikáciu
>
> **MUSIA**: proxy servery MCP používajúce statické ID klienta tretej strany **MUSIA**
> získať súhlas každého klienta MCP pred preposlaním autorizácie

---

## 1. **Zabezpečenie tokenov a autentifikácia**

**Opatrenia na autentifikáciu a autorizáciu:**
   - **Dôsledná kontrola autorizácie**: Vykonávajte komplexné audity logiky autorizácie servera MCP, aby ste zaistili, že k zdrojom majú prístup iba zamýšľaní používatelia a klienti
   - **Integrácia externého poskytovateľa identity**: Používajte zavedených poskytovateľov identity, ako je Microsoft Entra ID, namiesto implementácie vlastnej autentifikácie
   - **Overovanie cieľovej skupiny tokenu**: Vždy overte, či boli tokeny výslovne vydané pre váš server MCP – nikdy neprijímajte tokeny od nadradených systémov
   - **Správny životný cyklus tokenov**: Implementujte bezpečnú rotáciu tokenov a pravidlá ich platnosti a zabráňte opakovanému použitiu tokenov
   - **Zisťovanie zdrojov**: Zverejnite metadáta RFC 9728 a `resource_metadata`
     výzvu; zahrňte RFC 8707 `resource` do požiadaviek na autorizáciu a token
   - **Väzba na vydavateľa**: Ukladajte registrácie a tokeny indexované podľa vydavateľa a
     pri výbere nového autorizačného servera registráciu zopakujte

**Bezpečné ukladanie tokenov:**
   - Na uchovávanie všetkých tajomstiev používajte Azure Key Vault alebo podobné bezpečné úložiská poverení
   - Šifrujte tokeny v pokoji aj počas prenosu
   - Pravidelne obmieňajte poverenia a monitorujte neoprávnený prístup

## 2. **Zabezpečenie identifikátorov stavu a prenosu**

**Bezpečné postupy pri práci so stavom aplikácie:**

- **Nepriehľadné identifikátory stavu**: Používajte bezpečné, nedeterministické identifikátory pre
   stav aplikácie, ktorý pretrváva medzi požiadavkami
- **Väzba na konkrétneho používateľa**: Naviažte identifikátory na strane servera na autentifikovaného
   používateľa a odmietajte ich opätovné použitie medzi rôznymi používateľmi
- **Správa životného cyklu**: Nechajte identifikátory exspirovať a zneplatnite ich, aby ste obmedzili obdobia
   zraniteľnosti
- **Autorizácia pri každej požiadavke**: Nikdy nepovažujte identifikátor stavu za autentifikáciu;
   autorizujte každú požiadavku, ktorá ho obsahuje

**Zabezpečenie transportnej vrstvy:**

- V produkčnom prostredí vyžadujte pre vzdialené prenosy HTTP protokol HTTPS
- Pre lokálne servery stdio používajte izoláciu procesov a poverenia z prostredia
- Nakonfigurujte moderný TLS so správnou rotáciou a overovaním certifikátov

## 3. **Ochrana pred hrozbami špecifickými pre AI** 🤖

**Obrana pred vkladaním pokynov do promptov:**
   - **Microsoft Prompt Shields**: Nasadzujte AI Prompt Shields na pokročilé zisťovanie a filtrovanie škodlivých pokynov
   - **Overovanie vstupu**: Overujte argumenty a vynucujte autorizáciu; samotné overenie vstupu nezabráni každému vloženiu pokynov do promptu ani každému útoku zmäteného zástupcu
   - **Hranice obsahu**: S výstupom nástrojov, textom zdrojov a metadátami zaobchádzajte ako s
     nedôveryhodnými údajmi. Oddeľovače a klasifikátory nenahrádzajú autorizáciu

**Prevencia otravy nástrojov:**
   - **Overovanie metadát nástrojov**: Implementujte kontroly integrity definícií nástrojov a monitorujte neočakávané zmeny
   - **Monitorovanie dynamických nástrojov**: Monitorujte správanie počas behu a nastavte upozornenia na neočakávané vzorce vykonávania
   - **Pracovné postupy schvaľovania**: Pri úpravách nástrojov a zmenách ich možností vyžadujte výslovný súhlas používateľa

## 4. **Riadenie prístupu a oprávnenia**

**Princíp najmenších oprávnení:**
   - Serverom MCP udeľujte iba minimálne oprávnenia potrebné na zamýšľanú funkcionalitu
   - Implementujte riadenie prístupu na základe rolí (RBAC) s podrobnými oprávneniami
   - Pravidelne kontrolujte oprávnenia a priebežne monitorujte eskaláciu privilégií

**Riadenie oprávnení za behu:**
   - Nastavte limity zdrojov, aby ste zabránili útokom vyčerpávajúcim zdroje
   - Pri vykonávaní nástrojov používajte izoláciu kontajnerov  
   - Po kanonikalizácii a vyriešení symbolických odkazov obmedzte prístup k súborovému systému;
     explicitné argumenty ciest a URI zdrojov neudeľujú oprávnenie
   - Pri administratívnych funkciách implementujte prístup just-in-time

## 5. **Bezpečnosť obsahu a monitorovanie**

**Implementácia bezpečnosti obsahu:**
   - **Integrácia Azure Content Safety**: Pomocou Azure Content Safety zisťujte škodlivý obsah, pokusy o obídenie ochrany a porušenia pravidiel
   - **Analýza správania**: Implementujte monitorovanie správania počas behu na zisťovanie anomálií pri vykonávaní servera MCP a nástrojov
   - **Komplexné zaznamenávanie**: Zaznamenávajte všetky pokusy o autentifikáciu, vyvolania nástrojov a bezpečnostné udalosti do zabezpečeného úložiska odolného voči neoprávneným zmenám

**Priebežné monitorovanie:**
   - Upozorňujte v reálnom čase na podozrivé vzorce a pokusy o neoprávnený prístup  
   - Integrujte systémy SIEM na centralizovanú správu bezpečnostných udalostí
   - Pravidelne vykonávajte bezpečnostné audity a penetračné testy implementácií MCP

## 6. **Zabezpečenie dodávateľského reťazca**

**Overovanie komponentov:**
   - **Kontrola závislostí**: Na automatizované skenovanie zraniteľností všetkých softvérových závislostí a komponentov AI používajte nástroje
   - **Overovanie pôvodu**: Overujte pôvod, licencie a integritu modelov, zdrojov údajov a externých služieb
   - **Podpísané balíky**: Používajte kryptograficky podpísané balíky a pred nasadením overujte ich podpisy

**Zabezpečený vývojový kanál:**
   - **GitHub Advanced Security**: Implementujte skenovanie tajomstiev, analýzu závislostí a statickú analýzu CodeQL
   - **Zabezpečenie CI/CD**: Integrujte bezpečnostné overovanie do celého procesu automatizovaného nasadzovania
   - **Integrita artefaktov**: Implementujte kryptografické overovanie nasadených artefaktov a konfigurácií

## 7. **Zabezpečenie OAuth a prevencia problému zmäteného zástupcu**

**Implementácia OAuth 2.1:**

- **PKCE**: Používajte tok autorizačného kódu s **S256**
- **Registrácia klientov**: Uprednostňujte dokumenty metadát ID klienta alebo
  predbežnú registráciu; zastaranú dynamickú registráciu klientov používajte iba ako
  rezervnú možnosť na zabezpečenie kompatibility
- **Výslovný súhlas**: Proxy servery MCP používajúce statické ID klienta tretej strany musia
  získať súhlas každého klienta MCP pred preposlaním autorizácie
- **Overovanie URI presmerovania**: Vyžadujte presnú kontrolu URI presmerovania a ID klienta
- **Vydavateľ odpovede**: Porovnajte prípadnú hodnotu RFC 9207 `iss` presne s
  overeným vydavateľom zaznamenaným pred presmerovaním, aj keď nebola oznámená.
  Odmietnite chýbajúcu hodnotu `iss` ak bola podpora oznámená, ešte pred výmenou kódu
- **CIMD a SSRF pri zisťovaní**: Overujte identitu metadát a URI presmerovania.
  Obmedzte odchádzajúcu komunikáciu, vyriešené IP adresy, presmerovania, zmeny DNS, veľkosť odpovedí a
  časové limity; nepredpokladajte, že načítanie adresy HTTPS je bezpečné

### Poznámky k zastaraným možnostiam

[Roots, Sampling, Logging a DCR sú zastarané](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
a v tejto revízii neboli odstránené. Uprednostňujte explicitné argumenty ciest s izolovaným prostredím,
priame API poskytovateľov, stderr,/OpenTelemetry a CIMD alebo predbežnú registráciu.
Ak ponecháte protokolové zaznamenávanie, nastavte `io.modelcontextprotocol/logLevel` v
každej požiadavke `_meta`; nepoužívajte trvalé nastavenie úrovne zaznamenávania.

**Zabezpečenie proxy:**

- Zabráňte obídeniu autorizácie zneužitím statického ID klienta
- Implementujte správne postupy získavania súhlasu pri prístupe k rozhraniam API tretích strán
- Monitorujte krádeže autorizačných kódov a neoprávnený prístup k rozhraniam API

## 8. **Reakcia na incidenty a obnova**

**Možnosti rýchlej reakcie:**
   - **Automatizovaná reakcia**: Implementujte automatizované systémy na rotáciu poverení a obmedzenie hrozieb
   - **Postupy návratu k predchádzajúcemu stavu**: Možnosť rýchlo obnoviť známe bezpečné konfigurácie a komponenty
   - **Možnosti forenzného vyšetrovania**: Podrobné záznamy auditu a protokoly na vyšetrovanie incidentov

**Komunikácia a koordinácia:**
   - Jasné postupy eskalácie bezpečnostných incidentov
   - Integrácia s tímami organizácie zodpovednými za reakciu na incidenty
   - Pravidelné simulácie bezpečnostných incidentov a stolové cvičenia

## 9. **Súlad s predpismi a riadenie**

**Súlad s regulačnými požiadavkami:**
   - Zaistite, aby implementácie MCP spĺňali požiadavky špecifické pre dané odvetvie (GDPR, HIPAA, SOC 2)
   - Implementujte klasifikáciu údajov a ochranu súkromia pri spracúvaní údajov AI
   - Uchovávajte komplexnú dokumentáciu na účely auditu súladu

**Riadenie zmien:**
   - Zaveďte formálne postupy bezpečnostnej kontroly všetkých úprav systémov MCP
   - Používajte správu verzií a schvaľovacie postupy pri zmenách konfigurácie
   - Pravidelne posudzujte súlad a analyzujte nedostatky

## 10. **Pokročilé bezpečnostné opatrenia**

**Architektúra nulovej dôvery:**
   - **Nikdy nedôverujte, vždy overujte**: Priebežne overujte používateľov, zariadenia a pripojenia
   - **Mikrosegmentácia**: Podrobné sieťové kontroly oddeľujúce jednotlivé komponenty MCP
   - **Podmienený prístup**: Riadenie prístupu na základe rizika, ktoré sa prispôsobuje aktuálnemu kontextu a správaniu

**Ochrana aplikácií za behu:**
   - **Samočinná ochrana aplikácií za behu (RASP)**: Implementujte techniky RASP na zisťovanie hrozieb v reálnom čase
   - **Monitorovanie výkonu aplikácií**: Monitorujte anomálie výkonu, ktoré môžu signalizovať útoky
   - **Dynamické bezpečnostné politiky**: Implementujte bezpečnostné politiky prispôsobujúce sa aktuálnej situácii v oblasti hrozieb

## 11. **Integrácia s bezpečnostným ekosystémom Microsoft**

**Komplexné zabezpečenie od Microsoftu:**
   - **Microsoft Defender for Cloud**: Správa stavu zabezpečenia cloudu pre úlohy MCP
   - **Azure Sentinel**: Možnosti SIEM a SOAR natívne pre cloud na pokročilé zisťovanie hrozieb
   - **Microsoft Purview**: Správa a súlad s predpismi v oblasti údajov pre pracovné postupy AI a zdroje údajov

**Správa identít a prístupu:**
   - **Microsoft Entra ID**: Podniková správa identít s politikami podmieneného prístupu
   - **Správa privilegovaných identít (PIM)**: Prístup just-in-time a schvaľovacie postupy pre administratívne funkcie
   - **Ochrana identít**: Podmienený prístup založený na riziku a automatizovaná reakcia na hrozby

## 12. **Neustále zlepšovanie zabezpečenia**

**Aktuálne informácie:**
   - **Sledovanie špecifikácie**: Pravidelne kontrolujte aktualizácie špecifikácie MCP a zmeny bezpečnostných odporúčaní
   - **Spravodajstvo o hrozbách**: Integrácia informačných kanálov o hrozbách špecifických pre AI a indikátorov kompromitácie
   - **Zapojenie bezpečnostnej komunity**: Aktívne sa zapájajte do komunity zameranej na zabezpečenie MCP a programov zverejňovania zraniteľností

**Adaptívne zabezpečenie:**
   - **Zabezpečenie strojového učenia**: Používajte detekciu anomálií založenú na strojovom učení na identifikáciu nových vzorcov útokov
   - **Prediktívna analýza zabezpečenia**: Implementujte prediktívne modely na proaktívne zisťovanie hrozieb
   - **Automatizácia zabezpečenia**: Automaticky aktualizujte bezpečnostné politiky na základe spravodajstva o hrozbách a zmien špecifikácie

---

## **Kľúčové bezpečnostné zdroje**

### **Oficiálna dokumentácia MCP**
- [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Osvedčené postupy zabezpečenia MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Špecifikácia autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Zdroje OWASP na zabezpečenie MCP**
- [Sprievodca OWASP zabezpečením MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexný zoznam 10 najväčších rizík MCP od OWASP s implementáciou v Azure
- [10 najväčších rizík MCP podľa OWASP](https://owasp.org/www-project-mcp-top-10/) - Oficiálne bezpečnostné riziká MCP podľa OWASP
- [Workshop samitu o zabezpečení MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktické školenie o zabezpečení MCP v Azure

### **Bezpečnostné riešenia spoločnosti Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Zabezpečenie Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Bezpečnostné štandardy**
- [Osvedčené postupy zabezpečenia OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [10 najväčších rizík pre veľké jazykové modely podľa OWASP](https://genai.owasp.org/)
- [Rámec NIST na riadenie rizík umelej inteligencie](https://www.nist.gov/itl/ai-risk-management-framework)

### **Sprievodcovia implementáciou**
- [Brána na overovanie MCP v Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID so servermi MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Bezpečnostné upozornenie:** Postupy zabezpečenia MCP sa rýchlo vyvíjajú. Vždy si overte
> v aktuálnej [špecifikácii MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> a [oficiálnej bezpečnostnej dokumentácii](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> pred implementáciou.

## Zhrnutie

Overovanie tokenov, rozhodovanie o prístupe, kontroly vlastníctva stavu a kontrola obsahu
chránia rôzne hranice. Žiadna z nich nenahrádza ostatné.

## Čo ďalej

- Predchádzajúce: [Stručná bezpečnostná príručka](./mcp-best-practices.md)
- Voliteľné pokračovanie: [Bezpečnostné opatrenia MCP](./mcp-security-controls.md)
- Späť na: [Prehľad modulu zabezpečenia](./README.md)
- Pokračujte v hlavnej ceste: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->