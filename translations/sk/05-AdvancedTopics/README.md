# Pokročilé témy v MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Príklady v Pythone používajú **3.13.17** a oficiálny `mcp` SDK **2.3.0**.
Ukážka OAuth používa Javu **25.0.5.1+2**, Spring AI **2.1.0**, a MCP Java
SDK **2.2.0**. Pozrite si [spustiteľné ukážky](./samples/README.md) so všetkými verziami poskytovateľov
a [nastavenie OAuth](./mcp-oauth2-demo/README.md) pre verzie Maven a Spring Boot.

[![Pokročilé MCP: Bezpeční, škálovateľní a multimodálni AI agenti](../../../translated_images/sk/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Vyberte obrázok, ktorý chcete pozerať vo videu s lekciou.

Preskúmajte multimodálnu integráciu, škálovateľnosť, bezpečnosť a podnikovú
integráciu v Model Context Protocol (MCP) aplikáciách.

## Kam tento modul patrí

Čísla modulov neoznačujú poradie, v akom treba prečítať jednotlivé lekcie. Vráťte sa k tomuto
indexu na dvoch miestach v rámci sprevádzanej cesty:

1. **Fáza 3: autorizácia.** Dokončite [zabezpečenie modulu 02](../02-Security/README.md)
   a [jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md).
   Potom si prejdite [OAuth](./mcp-oauth2-demo/README.md) a
   [Microsoft Entra ID](./mcp-security-entra/README.md), v tomto poradí. Vráťte sa
   k [testovaniu](../03-GettingStarted/08-testing/README.md) a nasadzovaniu.
2. **Fáza 5: pokročilé témy.** Po [module 09](../09-CaseStudy/README.md),
   sa sem vráťte a vyberte si ďalšie lekcie podľa svojich cieľov. Začnite s
   [integráciou](./mcp-integration/README.md), alebo si vyberte tému z tabuľky.

Lekcie o OAuth a Entra sú stredne pokročilé; ostatné lekcie sú pokročilé.
Vyhraďte si približne **60–120 minút na lekciu**, bez započítania nastavenia, sťahovania,
a zriaďovania cloudových zdrojov. Index slúži na navigáciu, nie je to časovo rozvrhnutá lekcia.

## Prehľad

Použite lokálne príklady na pochopenie správania protokolu a potom samostatne posúďte identitu,
dostupnosť služby a kapacitu pred nasadením.

Spustiteľné lekcie používajú moderné zisťovanie a metadáta pre každú požiadavku bez
inicializačného nadviazania spojenia ani relácie protokolu. Zastarané príklady Roots a Sampling
boli nahradené explicitným kontextom a priamymi volaniami poskytovateľa.
Tasks sú voliteľným rozšírením, nie experimentálnou základnou funkciou.
Požiadavka s viacerými kolami komunikácie (MRTR) umožňuje serveru požiadať o ďalší vstup a
klientovi zopakovať operáciu s odpoveďou.

## Ciele vzdelávania

Do konca tejto lekcie budete vedieť:

- Implementovať multimodálne schopnosti v rámci MCP platforiem
- Navrhnúť škálovateľné MCP architektúry pre scenáre s vysokou záťažou
- Aplikovať najlepšie bezpečnostné postupy v súlade s bezpečnostnými princípmi MCP
- Integrovať MCP s podnikových AI systémami a platformami
- Optimalizovať výkon a spoľahlivosť v produkčných prostrediach

## Lekcie a ukážkové projekty

| Odkaz | Názov | Popis |
| ------ | ------- | ------------- |
| [5.1 Integrácia s Azure](./mcp-integration/README.md) | Integrácia s Azure | Zistite, ako integrovať svoj server MCP v Azure |
| [5.2 Ukážka multimodálneho spracovania](./mcp-multi-modality/README.md) | Ukážky multimodálneho spracovania v MCP | Ukážky práce so zvukom, obrázkami a multimodálnymi odpoveďami |
| [5.3 Ukážka MCP OAuth2](./mcp-oauth2-demo/README.md) | Ukážka OAuth2 | Autorizácia viazaná na lokálne zdroje a skutočné nástroje MCP; nasadenie v Azure vyžaduje samostatnú konfiguráciu a overenie. |
| [5.4 Explicitný kontext](./mcp-root-contexts/README.md) | Explicitný kontext | Odovzdávajte kontext prostredníctvom argumentov, URI zdrojov a autorizovaných identifikátorov vytvorených serverom |
| [5.5 Smerovanie](./mcp-routing/README.md) | Smerovanie | Zistite viac o rôznych typoch smerovania |
| [5.6 Priame volanie modelu](./mcp-sampling/README.md) | Priame volanie modelu | Nahraďte zastarané vzorkovanie ohraničenými volaniami poskytovateľa s výslovnou konfiguráciou |
| [5.7 Škálovanie](./mcp-scaling/README.md) | Škálovanie | Zistite viac o škálovaní |
| [5.8 Zabezpečenie](./mcp-security/README.md) | Zabezpečenie | Zabezpečte svoj server MCP |
| [5.9 Ukážka vyhľadávania na webe](./web-search-mcp/README.md) | Webové vyhľadávanie MCP | Server a klient MCP v jazyku Python, ktoré sa integrujú so službou SerpAPI na vyhľadávanie na webe, správ, produktov a otázok a odpovedí v reálnom čase. Ukazuje orchestráciu viacerých nástrojov, integráciu externého rozhrania API a spoľahlivé spracovanie chýb. |
| [5.10 Streamovanie v reálnom čase](./mcp-realtimestreaming/README.md) | Streamovanie | Streamovanie údajov v reálnom čase sa stalo nevyhnutným v dnešnom svete založenom na údajoch, kde podniky a aplikácie potrebujú okamžitý prístup k informáciám, aby mohli včas prijímať rozhodnutia. |
| [5.11 Vyhľadávanie na webe v reálnom čase](./mcp-realtimesearch/README.md) | Vyhľadávanie na webe | Vyhľadávanie na webe v reálnom čase: ako MCP mení vyhľadávanie na webe v reálnom čase tým, že poskytuje štandardizovaný prístup k správe kontextu naprieč modelmi AI, vyhľadávačmi a aplikáciami. |
| [5.12 Autentifikácia Entra ID pre servery Model Context Protocol](./mcp-security-entra/README.md) | Autentifikácia Entra ID | Microsoft Entra ID poskytuje robustné cloudové riešenie na správu identít a prístupu, ktoré pomáha zabezpečiť, aby so serverom MCP mohli komunikovať iba oprávnení používatelia a aplikácie. |
| [5.13 Integrácia agentov Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrácia so službou Microsoft Foundry | Zistite, ako integrovať servery Model Context Protocol s agentmi Microsoft Foundry, a umožniť tak výkonnú orchestráciu nástrojov a podnikové funkcie AI so štandardizovanými pripojeniami k externým zdrojom údajov. |
| [5.14 Inžinierstvo kontextu](./mcp-contextengineering/README.md) | Inžinierstvo kontextu | Budúce možnosti využitia techník inžinierstva kontextu pre servery MCP vrátane optimalizácie kontextu, dynamickej správy kontextu a stratégií efektívneho navrhovania promptov v rámci MCP. |
| [5.15 Vlastný prenos MCP](./mcp-transport/README.md) | Vlastný prenos | Zistite, ako implementovať vlastné mechanizmy prenosu pre špecializované komunikačné scenáre MCP. |
| [5.16 Podrobný prehľad funkcií protokolu](./mcp-protocol-features/README.md) | Funkcie protokolu | Osvojte si pokročilé funkcie protokolu vrátane oznámení o priebehu, rušenia požiadaviek, šablón zdrojov a vzorov spracovania chýb. |
| [5.17 Adverzariálne uvažovanie viacerých agentov](./mcp-adversarial-agents/README.md) | Adverzariálni agenti | Použite dvoch agentov so stanoviskami, ktoré si odporujú, a so spoločnou sadou nástrojov MCP, aby ste odhalili halucinácie a okrajové prípady a pomocou štruktúrovanej debaty získali lepšie kalibrované výstupy. |
| [5.18 Hosťovaný agent s Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Voliteľné – vyžaduje cloud.** Vytvorte hosťovaného agenta v jazyku Python alebo .NET, ktorý získava svoje nástroje z Microsoft Foundry toolboxu; pred použitím nástrojov vyžadujúcich schválenie sa opýtajte používateľa, pripnite verzie toolboxu a používajte vyhľadávanie nástrojov. Vyžaduje Azure (platené zdroje). |
| [5.19 Beta rozšírenia](./mcp-beta-extensions/README.md) | Rozšírenia | **Voliteľné.** Porovnajte Skills, Server Cards a Events podľa fázy životného cyklu a dátumu a potom spustite lokálny testovací príklad Events v režime poll. Nič z toho nie je povinnou súčasťou jadra. |
| [5.20 Rozšírenie Tasks: vráťte úlohu, nie prísľub](./mcp-tasks/README.md) | Rozšírenia | Vyjednajte rozšírenie Beta Tasks, vráťte trvalý identifikátor úlohy pre dlhé volanie nástroja a potom kontrolujte jej stav a zadávajte vstup pomocou `tasks/update`, zrušte ju a pokračujte po reštarte. Úlohy zostávajú nevyužité, pokiaľ ich výslovne nepovolíte. |
| [5.21 Politika brány: autorizujte požiadavku, ktorú brána skutočne preposiela](./mcp-gateway-policy/README.md) | Brány | Skontrolujte smerovanie a `Mcp-Param-*` hlavičky v porovnaní s telom, autorizujte na základe tokenu, vyžadujte vyššiu úroveň oprávnení, prenášajte kontext sledovania W3C a bezpečne opakujte stratené zápisy. Python a TypeScript, s voliteľnou politikou APIM. |
| [5.22 Podniková autentifikácia: kto vydal tento token a pre koho je určený?](./mcp-enterprise-auth/README.md) | Podniková autorizácia (voliteľné) | Porovnajte delegovanie používateľa, prihlasovacie údaje klienta a výmenu Enterprise-Managed Authorization ID-JAG podľa vydavateľa a príjemcu; používajte iba lokálne vydavateľské autority. Python, TypeScript. |
## Spustiť a overiť

V prípade lokálnych príkladov Pythonu otvorte PowerShell v `05-AdvancedTopics` a
vytvorte a aktivujte virtuálne prostredie:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klient vypíše vybraný protokol, nástroje, zdroj a obmedzený
výsledok pozorovania. Testovací príkaz uvádza súhrn úspešných/a neúspešných testov. Ak
politika PowerShellu bráni aktivácii, použite `.\.venv\Scripts\python.exe`
namiesto `python` v každom príkaze. Ak sa nepodarí nainštalovať závislosť,
pred opätovným spustením skontrolujte verziu Pythonu a chybu balíka.

V systéme Windows s Pythonom 3.13.14 klient stdio a offline notebook
počas zisťovania narazili na časový limit bez `PYTHONUNBUFFERED=1`; nastavenie podľa uvedeného postupu umožnilo
spustiť oba. Príčina nie je známa a toto náhradné riešenie sa môže správať
inak v Pythone 3.13.17. Ak zisťovanie stále končí vypršaním časového limitu, použite
cvičenie s frontom v rámci jedného procesu a nahláste zlyhanie namiesto toho, aby ste ho považovali za
úspešné spustenie.

Ukážkový [register](./samples/README.md) mapuje každú lekciu na spustiteľný zdrojový kód.
Testy používajú skutočných oficiálnych klientov MCP so simulovanými hranicami cloudového/poskytovateľa.
Tento [offline zápisník](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nevyžaduje cloudové prihlasovacie údaje. Na integráciu agenta použite mostík pre Python
a offline cvičenie protokolu.

**NEOVERENÉ:** Živé Azure/Foundry, externí poskytovatelia identity, SerpAPI,
a nasadenie sprostredkovateľa tu neboli testované, pretože požadované zdroje
a prihlasovacie údaje neboli k dispozícii. Charakteristiky zaťaženia neboli merané;
zmerajte ich v rámci svojho nasadenia.
Syntetické lokálne údaje sú výslovne označené a
nikdy neslúžia ako produkčná náhrada. Lokálne príklady HTTP s aritmetikou nie sú zabezpečenými nasadeniami;
na chránený prenos použite ukážku OAuth a preverte aktuálne
[autorizácie](./mcp-security/README.md) požiadavky.

## Ďalšie odkazy

Pre najaktuálnejšie informácie o pokročilých témach MCP, konzultujte:

- [Dokumentácia MCP](https://modelcontextprotocol.io/)
- [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repozitár GitHubu](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) riziká][owasp] -
  Bezpečnostné riziká a opatrenia na ich zmiernenie
- [Bezpečnostný workshop Sherpa](https://azure-samples.github.io/sherpa/) -
  Praktické školenie v oblasti bezpečnosti

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Kľúčové poznatky

- Multimodálne implementácie MCP rozširujú možnosti AI nad rámec spracovania textu
- Škálujte podnikové nasadenia pomocou riadeného horizontálneho a vertikálneho škálovania
- Komplexné bezpečnostné opatrenia chránia údaje a zabezpečujú správnu kontrolu prístupu
- Integrujte Azure OpenAI a Microsoft Foundry prostredníctvom jasne stanovených hraníc
- Optimalizujte architektúru a spravujte zdroje uvážene

## Cvičenie

Navrhnite podnikové MCP riešenie pre konkrétny prípad použitia:

1. Identifikujte multimodálne požiadavky pre váš prípad použitia
2. Vymedzte bezpečnostné kontroly potrebné na ochranu citlivých dát
3. Navrhnite škálovateľnú architektúru schopnú zvládnuť rôzne záťaže
4. Naplánujte integračné body s podnikových AI systémami
5. Zdokumentujte potenciálne výkonnostné úzke hrdlá a stratégie ich zvládania

## Ďalšie zdroje

- [Dokumentácia Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentácia Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Čo ďalej

V 3. fáze začnite s [OAuth](./mcp-oauth2-demo/README.md). Vo fáze 5,
začnite s [integráciou](./mcp-integration/README.md) alebo použite tabuľku lekcií
a vyberte si pokročilú tému. Po dokončení vybraných tém pokračujte ku
[príspevkom komunity](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->