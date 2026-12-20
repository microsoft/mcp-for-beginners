# MCP v praxi: prípadové štúdie zo skutočného sveta

[![MCP v praxi: prípadové štúdie zo skutočného sveta](../../../translated_images/sk/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Kliknutím na obrázok vyššie si pozrite video k tejto lekcii)_

Model Context Protocol (MCP) mení spôsob, akým aplikácie umelej inteligencie pracujú s údajmi, nástrojmi a službami. Táto časť predstavuje prípadové štúdie zo skutočného sveta, ktoré ukazujú praktické využitie MCP v rôznych podnikových scenároch.

## Prehľad

Táto časť predstavuje konkrétne príklady implementácií MCP a ukazuje, ako organizácie využívajú tento protokol na riešenie zložitých obchodných problémov. Preskúmaním týchto prípadových štúdií získate prehľad o všestrannosti, škálovateľnosti a praktických prínosoch MCP v reálnych scenároch.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Externé servery môžu podporovať inú revíziu; pred pripojením
si overte ich kompatibilitu. Lokálny príklad s dokumentáciou podporuje cieľovú revíziu.

## Odporúčaný postup pri prípadových štúdiách

Po absolvovaní [modulu 8](../08-BestPractices/README.md)začnite
[prípadovou štúdiou o dokumentácii](./docs-mcp/README.md): jej offline cvičenie vyžaduje Python,
ale nie cloudové konto. Potom si vyberte prípad, ktorý vás zaujíma. Ostatné prípady
sa zameriavajú najmä na návrh riešení; ich voliteľné živé postupy vyžadujú
externé služby a môžu byť spoplatnené.

| Prípad | Čo si precvičíte | Úroveň a čas |
|---|---|---|
| [Vyhľadávanie dokumentácie](./docs-mcp/README.md) | Spustite lokálneho klienta a porovnajte offline výsledky s aktuálnou dokumentáciou. | Stredne pokročilá úroveň, 45–90 minút |
| [Cestovní agenti](./travelagentsample.md) | Sledujte požiadavku naprieč aplikáciou a nástrojmi MCP. | Stredne pokročilá úroveň, 20–40 minút |
| [Azure DevOps a YouTube](./UpdateADOItemsFromYT.md) | Navrhnite schválenú aktualizáciu s kontrolou revízie. | Stredne pokročilá úroveň, 20–40 minút |
| [API Management](./apimsample.md) | Sprístupnite operáciu REST ako nástroj a zvážte riadenie prístupu. | Stredne pokročilá úroveň, 20–40 minút |
| [Publikovanie na sociálnych sieťach](./publora-social-publishing.md) | Navrhnite ochranné opatrenia pre nástroj, ktorý mení externé údaje. | Stredne pokročilá úroveň, 20–40 minút |
| [Adresár GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Predtým, než budete integrácii dôverovať, ju vyhodnoťte. | Stredne pokročilá úroveň, 20–40 minút |

Odhady nezahŕňajú inštaláciu, sťahovanie, nastavenie konta ani
prípravu cloudových prostriedkov. Tento prehľad slúži na navigáciu, nie ako ďalšia časovo ohraničená lekcia.
Pred začatím dokončite základné cvičenia so serverom a klientom v
[module 3](../03-GettingStarted/README.md) a zopakujte si
[bezpečnosť](../02-Security/README.md). MCP *hostiteľ* je aplikácia, ktorá
používa klienta MCP na komunikáciu so serverom; *nástroj* je operácia, ktorú
server sprístupňuje. Na zopakovanie si pozrite [základné pojmy](../01-CoreConcepts/README.md) protokolu.

## Hlavné vzdelávacie ciele

Preskúmaním týchto prípadových štúdií:

- Pochopíte, ako možno MCP použiť na riešenie konkrétnych obchodných problémov
- Oboznámite sa s rôznymi integračnými vzormi a architektonickými prístupmi
- Spoznáte osvedčené postupy implementácie MCP v podnikovom prostredí
- Získate prehľad o výzvach a riešeniach, s ktorými sa stretávajú reálne implementácie
- Rozpoznáte príležitosti na použitie podobných vzorov vo vlastných projektoch

## Vybrané prípadové štúdie

### 1. [Azure AI Travel Agents – referenčná implementácia](./travelagentsample.md)

Sledujte cestovnú požiadavku cez orchestrátor aplikácie a nezávisle
hostované nástroje MCP. Orchestrátor koordinuje agentov; MCP poskytuje
rozhranie medzi klientom, serverom a nástrojmi.

### 2. [Aktualizácia položiek Azure DevOps pomocou údajov z YouTube](./UpdateADOItemsFromYT.md)

Naplánujte schválenú aktualizáciu pracovnej položky Azure DevOps na základe počtu
zhliadnutí na YouTube. Pred každým zápisom skontrolujte zdroj, počet, časovú pečiatku a revíziu položky.

### 3. [Vyhľadávanie dokumentácie v reálnom čase pomocou MCP](./docs-mcp/README.md)

Spustite klienta Python proti lokálnemu serveru s kurátorovanou dokumentáciou. Voliteľne
porovnajte výsledok s aktuálnym vyhľadávaním v Microsoft Learn s explicitne nastavenou
kompatibilitou so staršou verziou.

### 4. [Interaktívny generátor študijného plánu s MCP](./docs-mcp/README.md)

V tej istej prípadovej štúdii o dokumentácii zadajte tému a trvanie a vytvorte týždenné
časti plánu z výsledkov vyhľadávania. Výstup nie je odpoveďou vygenerovanou pomocou LLM ani
overenou osnovou certifikácie.

### 5. [Dokumentácia priamo v editore pomocou servera MCP vo VS Code](./docs-mcp/README.md)

Tá istá prípadová štúdia o dokumentácii obsahuje voliteľný postup pre VS Code. Nakonfigurujte
vzdialený server, požiadajte o vyhľadávanie iba na čítanie a skontrolujte jeho zdroje.

### 6. [Vytvorenie servera APIM MCP](./apimsample.md)

Vyberte operáciu API, ktorú sprístupníte ako nástroj, a zvážte riadenie prístupu.
Voliteľný postup používa Azure API Management (APIM), ktorý môže byť spoplatnený.

### 7. [GitHub MCP Registry — urýchlenie integrácie agentov](https://github.com/mcp)

Adresár GitHub MCP vám pomôže nájsť integrácie serverov.

#### Prehľad
Servery pripájajú aplikácie k externým nástrojom a údajom. Adresár vám môže pomôcť
nájsť vhodné možnosti; nepotvrdzuje však ich bezpečnosť ani kompatibilitu.

#### Vymedzenie problému
Servery sa líšia vydavateľom, oprávneniami, kvalitou a podporovanou verziou protokolu.
Neznámu integráciu je potrebné pred pripojením preveriť.

#### Architektúra riešenia
Preskúmajte záznam, zdrojový kód vydavateľa a pokyny na nastavenie. Pred pripojením
skontrolujte požadované oprávnenia a kompatibilitu s vaším klientom.

#### Potenciálne prínosy
Záznamy môžu uľahčiť vyhľadávanie podrobností o konfigurácii. Sú východiskovým
bodom na posúdenie, nie odporúčaním.

#### Strategická hodnota
Zaznamenajte verziu a oprávnenia, ktoré ste preverili, aby iná osoba mohla
posúdenie zopakovať.

#### Vyskúšajte si: Posúďte záznam

Otvorte [adresár GitHub MCP](https://github.com/mcp), vyberte jeden záznam
a zaznamenajte jeho vydavateľa, zdrojový repozitár, požadované oprávnenia a
zdokumentovanú verziu protokolu. V tomto cvičení ho neinštalujte. Ak niektoré z
týchto údajov chýbajú, označte ich ako neznáme a pred pripojením si preštudujte
dokumentáciu vydavateľa. Záznam v adresári pomáha pri hľadaní, nie je však
dôkazom, že server je bezpečný alebo podporuje konkrétnu revíziu protokolu.

### 8. [Publikovanie na sociálnych sieťach pomocou agenta](./publora-social-publishing.md)

Táto prípadová štúdia skúma **vzdialený server MCP so schopnosťou zápisu** — teda server, ktorého nástroje
môžu vykonávať externé akcie — na príklade publikovania na sociálnych sieťach.
Zaoberá sa návrhom príspevku, schválením človekom a plánovaním bez potreby skutočného zverejnenia.

Zvážte autorizáciu, schválenie človekom, bezpečné opakované pokusy a izolované testovanie.
Anotácie nástrojov sú pomôcky, nie mechanizmus vynucovania oprávnení.

## Záver

Tieto príklady ukazujú rôzne spôsoby využitia MCP: čítanie dokumentácie, pripájanie
existujúcich API a koordináciu práce, ktorá môže meniť externé údaje. Uvedené
vzory používajte ako východiskové body, nie ako potvrdenie pripravenosti na produkčné nasadenie.
Overte vybranú revíziu protokolu, SDK, správanie poskytovateľa a autorizáciu
v prostredí, v ktorom plánujete jednotlivé integrácie spúšťať.

## Ďalšie zdroje

- [GitHub repozitár Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Nástroj Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Nástroj Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Server Microsoft Docs MCP](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — urýchlenie integrácie agentov](https://github.com/mcp)
- [Príklady komunity MCP](https://github.com/microsoft/mcp)

## Overte si porozumenie

Vyberte si jeden prípad a vysvetlite, ktorá aplikácia koordinuje prácu, ktorá
operácia je nástrojom MCP a aké oprávnenie tento nástroj potrebuje. Napríklad v
prípade dokumentácie klient Python volá vyhľadávací nástroj iba na čítanie;
server nekoordinuje študijný plán.

## Čo ďalej

- Predchádzajúce: [Modul 8: Osvedčené postupy](../08-BestPractices/README.md)
- Začnite tu: [Vyhľadávanie dokumentácie](./docs-mcp/README.md)
- Po prípadových štúdiách: [Modul 5: Pokročilé témy](../05-AdvancedTopics/README.md)
- Voliteľné neskoršie praktické cvičenie: [Modul 10: Pracovné postupy s AI](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->