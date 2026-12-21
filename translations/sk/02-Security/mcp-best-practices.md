# Rýchly prehľad zabezpečenia MCP

Táto lekcia sa zameriava na [Špecifikácia MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Stredne pokročilá referencia. **Odhadovaný čas:** 30 minút, bez
prípravy.

**Predpoklady:** Dokončite [bezpečnostnú lekciu](./README.md) najprv. Jedno
tokenové **publikum** identifikuje službu, pre ktorú je určené; jeho **rozsah**
označuje povolenú operáciu. Pozrite si [pokročilé pojmy](./README.md#terms-for-the-advanced-references)
týkajúce sa OAuth a terminológie požiadaviek.

## Ciele vzdelávania

Po prečítaní tejto referenčnej príručky budete vedieť:

- Identifikujte kontroly autentifikácie, autorizácie a spracovania vstupov pre nástroj.
- Vysvetlite, prečo stavový identifikátor alebo filter obsahu neudeľuje oprávnenie.

## Ako používať túto referenčnú príručku

Pri prvej kontrole sa zamerajte na povinné opatrenia, overovanie vstupov,
autentifikáciu a stav aplikácie. Zvyšné časti sú voliteľné
nápady pre zložitejšie nasadenia, nie zoznam produktov, ktoré musíte nainštalovať.
Napríklad, ak nástroj číta súbor, skontrolujte, či volajúci môže tento súbor čítať
a či výsledná cesta zostáva v povolenom adresári.

**Kontrola:** Stačí na autorizáciu čítania nepredvídateľný identifikátor súboru?
Nie. Pri každej požiadavke overte volajúceho aj jeho prístup ku konkrétnemu súboru.
Použite [referenčný materiál ku kontrolám](./mcp-security-controls.md) na podrobnejšie posúdenie.

Tento komplexný sprievodca načrtáva základné bezpečnostné najlepšie praktiky pre
implementáciu systémov Model Context Protocol (MCP) založených na
**špecifikácii MCP 2026-07-28** a aktuálnych priemyselných štandardoch. Tieto
praktiky riešia tradičné bezpečnostné obavy aj špecifické hrozby AI,
ktoré sú jedinečné pre nasadenia MCP.

Používajte [MCP `2026-07-28` špecifikáciu](https://modelcontextprotocol.io/specification/2026-07-28/),
[požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
a [oficiálne bezpečnostné pokyny](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
ako zdroj požiadaviek na protokol.

## Model aktuálnej požiadavky

Odošlite vyhradenú verziu protokolu, identitu klienta a jeho schopnosti v
`_meta` pri každej požiadavke. HTTP tiež vyžaduje `MCP-Protocol-Version`,
`Mcp-Method`, a `Mcp-Name` pre pomenované operácie. Použite `server/discover`;
neexistuje žiadna úvodná výmena správ ani relácia protokolu. Overte Host a Origin pred
spracovaním. Použite `resultType` a súkromné pokyny na ukladanie do vyrovnávacej pamäte pre údaje závislé od volajúceho.

Na dodatočný vstup použite MRTR, pri každom opakovanom pokuse znova vykonajte autorizáciu a chránené
`requestState` priraďte k jeho princípalu, operácii a času vypršania platnosti. Výstup nástroja a
text zdroja považujte za nedôveryhodné údaje. Na stav aplikácie používajte explicitné argumenty a referencie viazané na princípala
nie pripojenie. Pozrite si
[úplný kontrolný zoznam modelu požiadaviek](./README.md#secure-the-current-request-model)
a [ukážku autorizácie](./samples/cimd-dcr-auth/README.md).

## Kritické bezpečnostné požiadavky

### Povinné bezpečnostné kontroly (POŽIADAVKY MUSIA BYŤ SPLNENÉ)

1. **Overovanie tokenov**: servery MCP **NESMÚ** prijímať žiadne tokeny, ktoré neboli výslovne vydané pre samotný server MCP
2. **Overovanie autorizácie**: servery MCP implementujúce autorizáciu **MUSIA** overiť VŠETKY prichádzajúce požiadavky
3. **Súhlas používateľa**: proxy servery MCP používajúce statické ID klientov tretích strán **MUSIA** získať výslovný súhlas pre každého klienta MCP pred presmerovaním autorizačného toku
4. **Zabezpečenie stavového identifikátora**: servery MCP **NESMÚ** považovať držbu
	aplikačného stavového identifikátora za autentifikáciu a **MUSIA** autorizovať každú
	požiadavku, ktorá ho používa

## Hlavné bezpečnostné praktiky

### 1. Validácia a sanitácia vstupov
- **Validácia vstupu**: Overujte argumenty nástrojov podľa schém a obchodných pravidiel. Považujte získaný obsah za nedôveryhodný; samotná validácia nedokáže zabrániť každému útoku typu injekcia promptu.
- **Vynucovanie schémy parametrov**: Implementujte prísne overovanie schémy JSON pre všetky parametre nástrojov a vstupy API
- **Filtrovanie obsahu**: Používajte detekčné nástroje, ako sú Microsoft Prompt Shields a Azure Content Safety, ak je to vhodné; úspešný výsledok nezaručuje, že je obsah bezpečný
- **Sanitizácia výstupu**: Pred zobrazením používateľom alebo odovzdaním nadväzujúcim systémom overte a očistite všetky výstupy modelu

### 2. Excelentná autentifikácia a autorizácia  
- **Externí poskytovatelia identity**: Delegujte autentifikáciu na zavedených poskytovateľov identity (Microsoft Entra ID, poskytovatelia OAuth 2.1) namiesto implementovania vlastnej autentifikácie
- **Registrácia klienta**: Uprednostňujte Client ID Metadata Documents alebo predbežnú registráciu; zastaranú Dynamic Client Registration používajte iba z dôvodu kompatibility
- **Zisťovanie OAuth**: Zverejnite metadáta zdroja podľa RFC 9728 a
  `resource_metadata` výzvu `resource` v oboch
  požiadavkách na autorizáciu a token
- **PKCE a overovanie odpovede**: Používajte S256. Overte prítomný parameter RFC 9207 `iss`
  presným porovnaním pred výmenou tokenu, aj bez jeho oznámenia;
  odmietnite chýbajúci `iss` ak bola podpora oznámená
- **Poverenia viazané na vydavateľa**: Registrácie a tokeny viažte na vydavateľa;
  pri zmene autorizačného servera sa zaregistrujte znova
- **Načítavanie metadát**: Overujte identitu CIMD/overovanie presmerovaní a ochranu pred SSRF
  kontrolu vyriešených adries, presmerovaní, zmien DNS, veľkostí a časových limitov
- **Jemne odstupňované oprávnenia**: Implementujte podrobné oprávnenia špecifické pre jednotlivé nástroje podľa princípu najmenších privilégií
- **Správa životného cyklu tokenov**: Používajte krátkodobé prístupové tokeny s bezpečnou rotáciou a správnou validáciou publika
- **Viacfaktorové overovanie**: Vyžadujte MFA pri administratívnom prístupe používateľov; pre pracovné zaťaženia služieb používajte vhodné neinteraktívne poverenia

### 3. Bezpečné komunikačné protokoly
- **Bezpečnosť transportnej vrstvy**: Používajte HTTPS s riadnou validáciou certifikátov
	pre diaľkovú HTTP komunikáciu MCP; používajte izoláciu procesu a
	overovacie údaje prostredia pre miestne stdio servery
- **End-to-end šifrovanie**: Implementujte dodatočné vrstvy šifrovania pre vysoko citlivé dáta v prenose a v pokoji
- **Správa certifikátov**: Udržiavajte riadne spravovanie životného cyklu certifikátov s automatickými procesmi obnovy
- **Vynucovanie verzie protokolu**: Používajte MCP `2026-07-28`, zahŕňajte požadované
	verziové metadata v každej požiadavke a odmietajte nepodporované verzie

### 4. Pokročilé obmedzenie rýchlosti a ochrana zdrojov
- **Viacvrstvové obmedzovanie rýchlosti**: Implementujte limitovanie podľa používateľa, poverenia,
  operácie, nástroja a zdroja na zabránenie zneužitia
- **Adaptívne obmedzovanie rýchlosti**: Používajte limitovanie na báze strojového učenia, ktoré sa prispôsobuje vzorom používania a indikátorom hrozieb
- **Správa kvót zdrojov**: Nastavte primerané limity pre výpočtové zdroje, využitie pamäte a čas vykonávania
- **Ochrana proti DDoS**: Nasadzujte komplexnú ochranu proti DDoS a systémy analýzy prevádzky

### 5. Komplexné zaznamenávanie a monitorovanie
- **Štruktúrované auditné záznamy**: Implementujte podrobné, vyhľadávateľné záznamy o všetkých MCP operáciách, vykonávaniach nástrojov a bezpečnostných udalostiach
- **Monitorovanie bezpečnosti v reálnom čase**: Nasadzujte SIEM systémy s AI-poháňanou detekciou anomálií pre MCP pracovné zaťaženia
- **Logovanie v súlade s ochranou súkromia**: Zaznamenávajte bezpečnostné udalosti pri rešpektovaní požiadaviek a pravidiel ochrany údajov
- **Integrácia reakcie na incidenty**: Prepojte systém zaznamenávania so systémami automatizovanej reakcie na incidenty

### 6. Vylepšené bezpečné praktiky ukladania
- **Hardvérové bezpečnostné moduly**: Používajte ukladanie kľúčov podporované HSM (Azure Key Vault, AWS CloudHSM) pre kritické kryptografické operácie
- **Správa kľúčov na šifrovanie**: Implementujte správnu rotáciu kľúčov, segregáciu a kontrolu prístupu ku kľúčom
- **Správa tajomstiev**: Ukladajte všetky API kľúče, tokeny a poverovacie údaje v vyhradených systémoch na správu tajomstiev
- **Klasifikácia dát**: Klasifikujte dáta podľa úrovní citlivosti a aplikujte primerané ochranné opatrenia

### 7. Pokročilá správa tokenov
- **Zabránenie prenosu tokenov**: Výslovne zakážte vzory prenosu tokenov, ktoré obchádzajú bezpečnostné kontroly
- **Validácia audience**: Vždy overujte, či claim audience tokenu zodpovedá zamýšľanej identite MCP servera
- **Autorizácia založená na claisoch**: Implementujte detailnú autorizáciu založenú na token claims a atribútoch používateľa
- **Naviazanie tokenu**: Overte, že tokeny sú určené pre cieľový MCP zdroj a
	viažu stavové ukazovatele aplikácie na strane servera ku autentifikovanej entite

### 8. Bezpečný stav aplikácie

- **Kryptografické stavové ukazovatele**: Generujte nepriehľadné, nedeterministické ukazovatele
	stavov, ktoré pretrvávajú naprieč požiadavkami
- **Viazanie na používateľa**: Viažte každý ukazovateľ serverovo ku autentifikovanému
	subjektu; nedôverujte používateľskému ID dodanému klientom
- **Kontroly životného cyklu**: Vypršajte platnosť a odvolajte ukazovatele, definujte, ako volajúci
	obnovujú zastaralé stavy
- **Autorizácia pre každú požiadavku**: Pri každom použití ukazovateľa znovu skontrolujte autorizáciu;
	ukazovateľ je názov, nie poverenie

### 9. Špecifické bezpečnostné kontroly pre AI
- **Ochrana proti prompt injection**: Nasadzujte Microsoft Prompt Shields s technikami zvýrazňovania, oddeľovačmi a značením dát
- **Prevencia otravy nástrojov**: Validujte metadáta nástrojov, monitorujte dynamické zmeny a overujte integritu nástrojov
- **Validácia výstupov modelu**: Skenujte výstupy modelov na potenciálne úniky dát, škodlivý obsah alebo porušenia bezpečnostnej politiky
- **Ochrana okna kontextu**: Implementujte mechanizmy na zabránenie otravy a manipulácie okna kontextu

### 10. Bezpečné vykonávanie nástrojov
- **Sandboxovanie vykonávania**: Spúšťajte nástroje v kontajnerizovaných, izolovaných prostrediach s obmedzeniami zdrojov
- **Väzenie súborového systému**: Kanonikalizujte cesty a rozriešte symbolické odkazy pred kontrolou
  povoleného adresára; parameter cesty ani URI zdroja nepredstavujú oprávnenie
- **Oddelenie oprávnení**: Spúšťajte nástroje s minimálnymi potrebnými oprávneniami a pomocou samostatných servisných účtov
- **Izolácia siete**: Zaveďte segmentáciu siete pre prostredia, v ktorých sa spúšťajú nástroje
- **Monitorovanie vykonávania**: Monitorujte vykonávanie nástrojov z hľadiska anomálneho správania, využívania zdrojov a porušení zabezpečenia

### 11. Neustála bezpečnostná validácia
- **Automatizované bezpečnostné testovanie**: Integrujte testovanie bezpečnosti do CI/CD pipeline s nástrojmi ako GitHub Advanced Security
- **Správa zraniteľností**: Pravidelne skenujte všetky závislosti vrátane AI modelov a externých služieb
- **Penetračné testovanie**: Vykonávajte pravidelné bezpečnostné hodnotenia špecificky zamerané na implementácie MCP
- **Bezpečnostné kódové revízie**: Implementujte povinné bezpečnostné revízie pre všetky zmeny kódu súvisiace s MCP

### 12. Bezpečnosť dodávateľského reťazca pre AI
- **Overenie komponentov**: Overte pôvod, integritu a bezpečnosť všetkých AI komponentov (modely, embeddingy, API)
- **Správa závislostí**: Vedenie aktuálnych inventárov všetkého softvéru a AI závislostí s evidenciou zraniteľností
- **Dôveryhodné repozitáre**: Používajte overené, dôveryhodné zdroje pre všetky AI modely, knižnice a nástroje
- **Monitorovanie dodávateľského reťazca**: Neustále monitorujte kompromisy poskytovateľov AI služieb a úložísk modelov

## Pokročilé bezpečnostné vzory

### Staršie poznámky

[Roots, Sampling, Logging a DCR sú zastarané, nie odstránené](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Uprednostnite explicitné argumenty, priame API poskytovateľov LLM, stderr/OpenTelemetry,
a CIMD alebo predregistráciu. Zachované protokolové zaznamenávanie používa pre každú požiadavku
`_meta["io.modelcontextprotocol/logLevel"]`, nie `logging/setLevel`.

### Architektúra Zero Trust pre MCP
- **Nikdy nedôveruj, vždy overuj**: Implementujte kontinuálne overovanie všetkých účastníkov MCP
- **Mikrosegmentácia**: Izolujte komponenty MCP s granulárnou kontrolou siete a identity
- **Podmienený prístup**: Implementujte prístupové kontroly založené na riziku, ktoré sa prispôsobujú kontextu a správaniu
- **Kontinuálne hodnotenie rizika**: Dynamicky vyhodnocujte bezpečnostný stav na základe aktuálnych indikátorov hrozieb

### Implementácia AI s ochranou súkromia
- **Minimalizácia údajov**: Poskytujte len minimum nevyhnutných údajov pre každú MCP operáciu
- **Diferenciálna ochrana súkromia**: Implementujte techniky zachovania súkromia pri spracovaní citlivých dát
- **Homomorfné šifrovanie**: Používajte pokročilé šifrovacie techniky na bezpečné spracovanie šifrovaných dát
- **Federatívne učenie**: Implementujte distribuované učenie, ktoré zachováva lokalitu dát a súkromie

### Reakcia na incidenty pre AI systémy
- **AI-špecifické postupy reakcie na incidenty**: Vyvíjajte postupy reakcie na incidenty prispôsobené AI a MCP špecifickým hrozbám
- **Automatizovaná reakcia**: Implementujte automatizované obmedzenie a nápravu bežných AI bezpečnostných incidentov  
- **Forenzné schopnosti**: Udržiavajte forenznú pripravenosť na kompromisy AI systémov a úniky dát
- **Postupy obnovy**: Zavádzajte postupy obnovy po otrave AI modelov, útokoch prompt injection a kompromisoch služieb

## Zdroje a štandardy implementácie

### 🏔️ Praktické školenia bezpečnosti
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – komplexný praktický workshop na zabezpečenie MCP serverov v Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** – referenčná architektúra a implementačné odporúčania OWASP MCP Top 10

### Oficiálna dokumentácia MCP
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – aktuálna špecifikácia protokolu MCP
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) – oficiálne bezpečnostné usmernenia
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) – vzory HTTP autorizácie
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) – požiadavky na prenosové protokoly

### Microsoft bezpečnostné riešenia
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – pokročilá ochrana proti prompt injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) – komplexné filtrovanie AI obsahu
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) – riadenie identity a prístupu pre podniky
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) – bezpečné riadenie tajomstiev a poverení
- [GitHub Advanced Security](https://github.com/security/advanced-security) – skenovanie bezpečnosti dodávateľského reťazca a kódu

### Bezpečnostné štandardy a rámce
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) – súčasné bezpečnostné odporúčania OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) – riziká bezpečnosti webových aplikácií
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) – bezpečnostné riziká špecifické pre AI
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) – komplexné riadenie rizík AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) – systémy riadenia informačnej bezpečnosti

### Implementačné návody a tutoriály
- [Azure API Management ako brána na overovanie MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Vzory podnikového overovania
- [Microsoft Entra ID so servermi MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrácia poskytovateľa identity
- [Implementácia bezpečného ukladania tokenov](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Osvedčené postupy správy tokenov
- [Dôverná umelá inteligencia](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Chráňte údaje a modely počas používania pomocou dôverného počítania

### Pokročilé bezpečnostné zdroje
- [Životný cyklus bezpečného vývoja spoločnosti Microsoft](https://www.microsoft.com/sdl) - Praktiky bezpečného vývoja
- [Usmernenia pre red teaming AI](https://learn.microsoft.com/security/ai-red-team/) - Bezpečnostné testovanie špecifické pre AI
- [Modelovanie hrozieb pre systémy AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodika modelovania hrozieb AI
- [Inžinierstvo ochrany súkromia pre AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Techniky AI na ochranu súkromia

### Súlad a správa
- [Súlad systémov AI s GDPR](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Súlad s predpismi o ochrane súkromia v systémoch AI
- [Rámec riadenia AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Zodpovedná implementácia AI
- [SOC 2 pre služby AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Bezpečnostné kontroly pre poskytovateľov služieb AI
- [Súlad AI s HIPAA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Požiadavky na súlad zdravotníckej AI

### DevSecOps a automatizácia
- [DevSecOps pipeline pre AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Zabezpečené vývojové pipeline pre AI
- [Automatizované testovanie zabezpečenia](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Priebežná validácia zabezpečenia
- [Zabezpečenie infraštruktúry ako kódu](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Bezpečné nasadzovanie infraštruktúry
- [Zabezpečenie kontajnerov pre AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Zabezpečenie kontajnerizácie pracovných záťaží AI

### Monitorovanie a reakcia na incidenty  
- [Azure Monitor pre pracovné zaťaženia AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Komplexné riešenia monitorovania
- [Reakcia na bezpečnostné incidenty súvisiace s AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Postupy pri incidentoch špecifických pre AI
- [SIEM pre systémy AI](https://learn.microsoft.com/azure/sentinel/overview) - Správa bezpečnostných informácií a udalostí
- [Spravodajstvo o hrozbách v Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrácia informačných kanálov so spravodajstvom o hrozbách do monitorovania zabezpečenia

## 🔄 Neustále zlepšovanie

### Zostaňte aktuálni s vyvíjajúcimi sa štandardmi
- **Aktualizácie špecifikácie MCP**: Sledujte oficiálne zmeny špecifikácie MCP a bezpečnostné upozornenia
- **Hrozbová inteligencia**: Prihláste sa na odbery informačných kanálov o bezpečnostných hrozbách AI a databáz zraniteľností  
- **Spolupráca s komunitou**: Zapájajte sa do diskusií a pracovných skupín bezpečnostnej komunity MCP
- **Pravidelné hodnotenie**: Vykonávajte štvrťročné hodnotenia bezpečnostného stavu a aktualizujte postupy podľa potreby

### Príspevky do bezpečnosti MCP
- **Bezpečnostný výskum**: Prispievajte do MCP bezpečnostného výskumu a programov zverejňovania zraniteľností
- **Zdieľanie najlepších praktík**: Zdieľajte implementácie bezpečnosti a získané poznatky s komunitou
- **Vývoj štandardov**: Participujte na vývoji špecifikácie MCP a tvorbe bezpečnostných štandardov
- **Vývoj nástrojov**: Vyvíjajte a zdieľajte bezpečnostné nástroje a knižnice pre ekosystém MCP

---

*Tento dokument odráža najlepšie bezpečnostné praktiky MCP k 9. septembru 2026,
vychádzajúc zo špecifikácie MCP `2026-07-28`. Bezpečnostné postupy by mali byť pravidelne
prehodnocované v súlade s vývojom protokolu a hrozbovej situácie.*

## Zhrnutie

Autorizujte každú operáciu samostatne, s externým obsahom zaobchádzajte ako s nedôveryhodným,
a chráňte stav bez toho, aby ste sa spoliehali na to, že niekto vlastní handle.

## Čo nasleduje

- Predchádzajúce: [Lekcia o bezpečnosti](./README.md)
- Voliteľné pokračovanie: [Najlepšie bezpečnostné postupy pre MCP](./mcp-security-best-practices.md)
- Návrat na: [Prehľad modulu zabezpečenia](./README.md)
- Pokračovať v hlavnej ceste: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->