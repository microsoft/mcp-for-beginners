# MCP v praxi: prípadové štúdie z reálneho sveta

[![MCP v praxi: prípadové štúdie z reálneho sveta](../../../translated_images/sk/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

Protokol kontextu modelu (MCP) mení spôsob, akým aplikácie umelej inteligencie pracujú s údajmi, nástrojmi a službami. Táto časť predstavuje prípadové štúdie z reálneho sveta, ktoré ukazujú praktické využitie MCP v rôznych podnikových scenároch.

## Prehľad

Táto časť predstavuje konkrétne príklady implementácií MCP a ukazuje, ako organizácie využívajú tento protokol na riešenie zložitých obchodných problémov. Vďaka týmto prípadovým štúdiám získate prehľad o všestrannosti, škálovateľnosti a praktických výhodách MCP v reálnych situáciách.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Externé servery môžu podporovať inú revíziu; pred pripojením si overte ich kompatibilitu
s cieľovou revíziou. Príklad v lokálnej dokumentácii podporuje cieľovú revíziu.

## Ako postupovať prípadovými štúdiami

Po dokončení [modulu 8](../08-BestPractices/README.md)začnite
[prípadovou štúdiou o dokumentácii](./docs-mcp/README.md): jej offline cvičenie vyžaduje Python
ale nie cloudový účet. Potom si vyberte prípad, ktorý vás zaujíma. Ostatné prípady
sa zameriavajú predovšetkým na návrh riešení; ich voliteľné živé postupy vyžadujú
externé služby a môžu byť spoplatnené.

| Prípad | Čo si precvičíte | Úroveň a čas |
|---|---|---|
| [Vyhľadávanie v dokumentácii](./docs-mcp/README.md) | Spustite lokálneho klienta a porovnajte offline výsledky so živou dokumentáciou. | Stredne pokročilá úroveň, 45–90 minút |
| [Cestovné agentúry](./travelagentsample.md) | Sledujte požiadavku naprieč aplikáciou a nástrojmi MCP. | Stredne pokročilá úroveň, 20–40 minút |
| [Azure DevOps a YouTube](./UpdateADOItemsFromYT.md) | Navrhnite schválenú aktualizáciu s overením revízie. | Stredne pokročilá úroveň, 20–40 minút |
| [API Management](./apimsample.md) | Sprístupnite operáciu REST ako nástroj a zvážte riadenie prístupu. | Stredne pokročilá úroveň, 20–40 minút |
| [Publikovanie na sociálnych sieťach](./publora-social-publishing.md) | Navrhnite ochranné opatrenia pre nástroj, ktorý mení externé údaje. | Stredne pokročilá úroveň, 20–40 minút |
| [Adresár GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Predtým, ako integrácii začnete dôverovať, vyhodnoťte ju. | Stredne pokročilá úroveň, 20–40 minút |

Odhady nezahŕňajú inštaláciu, sťahovanie, nastavenie účtu ani
zriaďovanie cloudových prostriedkov. Tento prehľad slúži na navigáciu, nejde o ďalšiu lekciu s časovým odhadom.
Pred začatím dokončite základné cvičenia so serverom a klientom v
[module 3](../03-GettingStarted/README.md) a zopakujte si
[zabezpečenie](../02-Security/README.md). V terminológii MCP je *hostiteľ* aplikácia, ktorá
používa klienta MCP na komunikáciu so serverom; *nástroj* je operácia, ktorú
server sprístupňuje. Zopakujte si [základné koncepty](../01-CoreConcepts/README.md) .

## Kľúčové vzdelávacie ciele

Preskúmaním týchto prípadových štúdií:

- pochopíte, ako možno pomocou MCP riešiť konkrétne obchodné problémy
- oboznámite sa s rôznymi vzormi integrácie a architektonickými prístupmi
- spoznáte osvedčené postupy pri implementácii MCP v podnikových prostrediach
- získate prehľad o výzvach a riešeniach, s ktorými sa stretli pri implementáciách v reálnom svete
- identifikujete príležitosti na uplatnenie podobných vzorov vo vlastných projektoch

## Vybrané prípadové štúdie

### 1. [Cestovné agentúry Azure AI – referenčná implementácia](./travelagentsample.md)

Sledujte cestovnú požiadavku cez orchestrátor aplikácie a samostatne
hostované nástroje MCP. Orchestrátor koordinuje agentov; MCP zabezpečuje
rozhranie medzi klientom a serverom pre nástroje.

### 2. [Aktualizácia položiek Azure DevOps na základe údajov z YouTube](./UpdateADOItemsFromYT.md)

Naplánujte schválenú aktualizáciu pracovnej položky Azure DevOps pomocou počtu
zhliadnutí na YouTube. Pred zápisom skontrolujte zdroj, počet, časovú značku a revíziu položky.

### 3. [Získavanie dokumentácie v reálnom čase pomocou MCP](./docs-mcp/README.md)

Spustite klienta v jazyku Python voči lokálnemu, kurátorovanému serveru dokumentácie. Voliteľne
porovnajte výsledok so živým vyhľadávaním v Microsoft Learn s výslovnou podporou
kompatibility so staršími verziami.

### 4. [Generátor interaktívneho študijného plánu s MCP](./docs-mcp/README.md)

V tej istej prípadovej štúdii o dokumentácii zadajte tému a časový rozsah a vytvorte týždenné
časti z výsledkov vyhľadávania. Výstup nie je odpoveď vygenerovaná LLM ani
overený sylabus certifikácie.

### 5. [Dokumentácia v editore so serverom MCP vo VS Code](./docs-mcp/README.md)

Tá istá prípadová štúdia o dokumentácii obsahuje voliteľný návod pre VS Code. Nakonfigurujte
vzdialený server, požiadajte o vyhľadávanie iba na čítanie a skontrolujte jeho zdroje.

### 6. [Vytvorenie servera MCP v APIM](./apimsample.md)

Vyberte operáciu API, ktorú chcete sprístupniť ako nástroj, a zvážte riadenie prístupu.
Voliteľný návod využíva Azure API Management (APIM), za používanie ktorého môžu vzniknúť náklady.

### 7. [Register GitHub MCP – urýchlenie integrácie agentov](https://github.com/mcp)

Adresár GitHub MCP vám pomôže nájsť integrácie serverov.

#### Prehľad
Servery prepájajú aplikácie s externými nástrojmi a údajmi. Adresár vám môže pomôcť
nájsť vhodných kandidátov; nepotvrdzuje však ich bezpečnosť ani kompatibilitu.

#### Opis problému
Servery sa líšia vydavateľom, oprávneniami, kvalitou aj podporovanou verziou protokolu.
Neznámu integráciu treba pred pripojením preskúmať.

#### Architektúra riešenia
Prezrite si záznam, zdrojový kód vydavateľa a pokyny na nastavenie. Pred pripojením skontrolujte
požadované oprávnenia a kompatibilitu s klientom.

#### Možné prínosy
Vďaka záznamom sa dajú ľahšie nájsť podrobnosti o konfigurácii. Sú to východiskové
body na vyhodnotenie, nie odporúčania.

#### Strategická hodnota
Zaznamenajte si verziu a oprávnenia, ktoré ste skontrolovali, aby mohol niekto ďalší
vyhodnotenie zopakovať.

#### Vyskúšajte si to: Vyhodnoťte záznam

Otvorte [adresár GitHub MCP](https://github.com/mcp), vyberte jeden záznam
a zaznamenajte jeho vydavateľa, zdrojový repozitár, požadované oprávnenia a
zdokumentovanú verziu protokolu. V rámci tohto cvičenia ho neinštalujte. Ak niektoré z
týchto údajov chýbajú, označte ich ako neznáme a pred pripojením si prezrite
dokumentáciu vydavateľa. Záznam v adresári slúži na vyhľadávanie; nie je
dôkazom, že je server bezpečný alebo podporuje konkrétnu revíziu protokolu.

### 8. [Publikovanie na sociálnych sieťach prostredníctvom agenta](./publora-social-publishing.md)

Táto prípadová štúdia sa zaoberá **vzdialeným serverom MCP s možnosťou zápisu** – teda serverom, ktorého nástroje
môžu vykonávať externé akcie – a ako praktický príklad využíva publikovanie na sociálnych sieťach. Zvažuje
návrh príspevku, schválenie človekom a naplánovanie bez potreby uverejniť skutočný príspevok.

Zvážte autorizáciu, schválenie človekom, bezpečné opakovanie pokusov a izolované testovanie.
Anotácie nástrojov sú len nápovedou, nevynucujú oprávnenia.

## Záver

Tieto prípady ukazujú rôzne spôsoby využitia MCP: čítanie dokumentácie, prepájanie
existujúcich API a koordináciu práce, ktorá môže meniť externé údaje. Vzory používajte
ako východiskové body, nie ako certifikáty pripravenosti na produkčné nasadenie.
Overte vybranú revíziu protokolu, SDK, správanie poskytovateľa a autorizáciu
v prostredí, v ktorom plánujete jednotlivé integrácie spúšťať.

## Ďalšie zdroje

- [Repozitár Azure AI Travel Agents na GitHube](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Nástroj Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Nástroj Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Server Microsoft Docs MCP](https://github.com/MicrosoftDocs/mcp)
- [Register GitHub MCP – urýchlenie integrácie agentov](https://github.com/mcp)
- [Príklady komunity MCP](https://github.com/microsoft/mcp)

## Overte si, čo ste sa naučili

Vyberte si jeden prípad a vysvetlite, ktorá aplikácia koordinuje prácu, ktorá
operácia je nástrojom MCP a aké oprávnenie tento nástroj potrebuje. Napríklad v
prípadovej štúdii o dokumentácii klient v jazyku Python volá nástroj na vyhľadávanie iba na čítanie;
server nekoordinuje študijný plán.

## Čo ďalej

- Predchádzajúce: [Modul 8: Osvedčené postupy](../08-BestPractices/README.md)
- Začať: [Vyhľadávanie v dokumentácii](./docs-mcp/README.md)
- Po prípadových štúdiách: [Modul 5: Pokročilé témy](../05-AdvancedTopics/README.md)
- Voliteľné neskoršie laboratórne cvičenie: [Modul 10: Pracovné postupy s umelou inteligenciou](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->