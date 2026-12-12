# Pokročilé témy v MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Príklady v Pythone používajú **3.13.17** a oficiálny `mcp` SDK **2.3.0**.
Ukážka OAuth používa Javu **25.0.5.1+2**, Spring AI **2.1.0**, a MCP Java
SDK **2.2.0**. Pozrite si [spustiteľné ukážky](./samples/README.md) pre všetky verzie poskytovateľov
a [nastavenie OAuth](./mcp-oauth2-demo/README.md) pre verzie Maven a Spring Boot.

[![Pokročilé MCP: Bezpeční, škálovateľní a multimodálni AI agenti](../../../translated_images/sk/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Vyberte obrázok na prehratie videa lekcie.

Preskúmajte multimodálnu integráciu, škálovateľnosť, zabezpečenie a podnikovú
integráciu v protokole Model Context Protocol (MCP) aplikáciách.

## Kam tento modul patrí

Čísla modulov neurčujú poradie, v akom máte čítať jednotlivé lekcie. Vráťte sa k tomuto
indexu v dvoch bodoch tejto vedenej cesty:

1. **Fáza 3: autorizácia.** Dokončite [Modul 02: bezpečnosť](../02-Security/README.md)
   a [jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md).
   Potom prejdite [OAuth](./mcp-oauth2-demo/README.md) a
   [Microsoft Entra ID](./mcp-security-entra/README.md), v tomto poradí. Vráťte sa
   k [testovaniu](../03-GettingStarted/08-testing/README.md) a nasadeniu.
2. **Fáza 5: pokročilé témy.** Keď dokončíte [modul 09](../09-CaseStudy/README.md),
   vráťte sa sem a vyberte si ďalšie lekcie podľa svojich cieľov. Začnite s
   [integráciou](./mcp-integration/README.md), alebo si vyberte tému z tabuľky.

Lekcie o OAuth a Entra sú stredne pokročilé; ostatné lekcie sú pokročilé.
Vyhraďte si približne **60–120 minút na lekciu**, bez započítania nastavenia a sťahovania
a zriaďovania cloudových prostriedkov. Index slúži na navigáciu, nie ako časový plán lekcie.

## Prehľad

Použite lokálne príklady na oboznámenie sa so správaním protokolu a potom samostatne vyhodnoťte identitu,
dostupnosť služby a kapacitu pred nasadením.

Spustiteľné lekcie používajú moderné zisťovanie a metadáta pre každú požiadavku bez
inicializačného podania ruky ani protokolovej relácie. Zastarané príklady Roots a Sampling
boli nahradené explicitným kontextom a priamymi volaniami poskytovateľa.
Úlohy sú voliteľným rozšírením, nie experimentálnou základnou funkciou.
Požiadavka s viacerými kolami komunikácie (MRTR) umožňuje serveru požiadať o ďalší vstup a
klientovi zopakovať operáciu s odpoveďou.

## Ciele učenia

Do konca tejto lekcie budete vedieť:

- Implementovať multimodálne schopnosti v rámci MCP platforiem
- Navrhnúť škálovateľné MCP architektúry pre scenáre s vysokou záťažou
- Aplikovať najlepšie bezpečnostné postupy v súlade s bezpečnostnými princípmi MCP
- Integrovať MCP s podnikových AI systémami a platformami
- Optimalizovať výkon a spoľahlivosť v produkčných prostrediach

## Lekcie a ukážkové projekty

| Odkaz | Názov | Popis |
| ------ | ------- | ------------- |
| [5.1 Integrácia s Azure](./mcp-integration/README.md) | Integrácia s Azure | Zistite, ako integrovať svoj MCP server v Azure |
| [5.2 Ukážka multimodality](./mcp-multi-modality/README.md) | Multimodálne ukážky MCP | Ukážky zvukových, obrazových a multimodálnych odpovedí |
| [5.3 Ukážka MCP OAuth2](./mcp-oauth2-demo/README.md) | Ukážka OAuth2 | Autorizácia viazaná na lokálne zdroje a skutočné nástroje MCP; nasadenie v Azure vyžaduje samostatnú konfiguráciu a overenie. |
| [5.4 Explicitný kontext](./mcp-root-contexts/README.md) | Explicitný kontext | Odovzdávanie kontextu prostredníctvom argumentov, URI zdrojov a autorizovaných identifikátorov vytvorených serverom |
| [5.5 Smerovanie](./mcp-routing/README.md) | Smerovanie | Zistite viac o rôznych typoch smerovania |
| [5.6 Priame volanie modelu](./mcp-sampling/README.md) | Priame volanie modelu | Nahradenie zastaraného vzorkovania ohraničenými, explicitne nakonfigurovanými volaniami poskytovateľa |
| [5.7 Škálovanie](./mcp-scaling/README.md) | Škálovanie | Zistite viac o škálovaní |
| [5.8 Zabezpečenie](./mcp-security/README.md) | Zabezpečenie | Zabezpečte svoj server MCP |
| [5.9 Ukážka vyhľadávania na webe](./web-search-mcp/README.md) | Vyhľadávanie na webe MCP | Server a klient MCP v jazyku Python integrovaný so službou SerpAPI na vyhľadávanie na webe, správ, produktov a otázok a odpovedí v reálnom čase. Ukazuje orchestráciu viacerých nástrojov, integráciu externých rozhraní API a robustné spracovanie chýb. |
| [5.10 Streamovanie v reálnom čase](./mcp-realtimestreaming/README.md) | Streamovanie | Streamovanie údajov v reálnom čase sa stalo nevyhnutným v dnešnom svete založenom na údajoch, kde podniky a aplikácie potrebujú okamžitý prístup k informáciám, aby mohli prijímať včasné rozhodnutia. |
| [5.11 Vyhľadávanie na webe v reálnom čase](./mcp-realtimesearch/README.md) | Vyhľadávanie na webe | Zistite, ako MCP mení vyhľadávanie na webe v reálnom čase tým, že poskytuje štandardizovaný prístup k správe kontextu naprieč modelmi AI, vyhľadávacími nástrojmi a aplikáciami. |
| [5.12 Autentifikácia serverov Model Context Protocol pomocou Entra ID](./mcp-security-entra/README.md) | Autentifikácia pomocou Entra ID | Microsoft Entra ID poskytuje robustné cloudové riešenie na správu identít a prístupu, ktoré pomáha zabezpečiť, aby so serverom MCP mohli pracovať iba autorizovaní používatelia a aplikácie. |
| [5.13 Integrácia agenta Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrácia Microsoft Foundry | Zistite, ako integrovať servery Model Context Protocol s agentmi Microsoft Foundry, čím umožníte výkonnú orchestráciu nástrojov a podnikové možnosti AI so štandardizovanými pripojeniami k externým zdrojom údajov. |
| [5.14 Inžinierstvo kontextu](./mcp-contextengineering/README.md) | Inžinierstvo kontextu | Budúce možnosti techník inžinierstva kontextu pre servery MCP vrátane optimalizácie kontextu, dynamickej správy kontextu a stratégií efektívneho inžinierstva promptov v rámci MCP. |
| [5.15 Vlastný prenos MCP](./mcp-transport/README.md) | Vlastný prenos | Zistite, ako implementovať vlastné mechanizmy prenosu pre špecializované scenáre komunikácie MCP. |
| [5.16 Podrobný rozbor funkcií protokolu](./mcp-protocol-features/README.md) | Funkcie protokolu | Osvojte si pokročilé funkcie protokolu vrátane oznámení o priebehu, rušenia požiadaviek, šablón zdrojov a vzorov spracovania chýb. |
| [5.17 Adverzné uvažovanie viacerých agentov](./mcp-adversarial-agents/README.md) | Adverzní agenti | Použite dvoch agentov so vzájomne protichodnými stanoviskami, ktorí zdieľajú rovnakú súpravu nástrojov MCP, aby odhalili halucinácie, poukázali na okrajové prípady a prostredníctvom štruktúrovanej diskusie vytvárali lepšie kalibrované výstupy. |
| [5.18 Hosťovaný agent s Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Voliteľné – vyžaduje cloud.** Vytvorte hosťovaného agenta v jazyku Python alebo .NET, ktorý získava nástroje z nástroja Microsoft Foundry toolbox, pred použitím nástrojov vyžadujúcich schválenie sa opýtajte používateľa, pripnite verzie toolboxu a používajte vyhľadávanie nástrojov. Vyžaduje (platené zdroje Azure). |
| [5.19 Rozšírenia beta](./mcp-beta-extensions/README.md) | Rozšírenia | **Voliteľné.** Porovnajte Skills, Server Cards a Events podľa fázy životného cyklu a dátumu a potom spustite lokálnu ukážkovú konfiguráciu Events v režime dotazovania. Nič z toho nie je povinnou súčasťou jadra. |
| [5.20 Rozšírenie Tasks: vráťte úlohu, nie prísľub](./mcp-tasks/README.md) | Rozšírenia | Dohodnite sa na použití rozšírenia Beta Tasks, vráťte trvalý identifikátor úlohy pre dlhé volanie nástroja, potom sa pýtajte na stav, zadajte vstup pomocou `tasks/update`, zrušte úlohu a po reštarte pokračujte. Tasks zostáva nepoužívané, ak ho výslovne nepovolíte. |
| [5.21 Zásady brány: autorizujte požiadavku, ktorú brána skutočne preposiela](./mcp-gateway-policy/README.md) | Brány | Skontrolujte smerovanie a `Mcp-Param-*` hlavičky v porovnaní s telom, autorizujte na základe tokenu, vyžadujte ďalšie rozsahy, propagujte kontext trasovania W3C a bezpečne opakujte stratené zápisy. Python a TypeScript, s voliteľnými zásadami APIM. |
| [5.22 Podniková autentifikácia: kto vydal tento token a pre koho?](./mcp-enterprise-auth/README.md) | Podniková autorizácia (voliteľné) | Porovnajte delegovanie používateľa, poverenia klienta a výmenu Enterprise-Managed Authorization ID-JAG podľa vydavateľa a cieľovej skupiny; používajte iba lokálne vydavateľov. Python, TypeScript. |
## Spustenie a overenie

Pri lokálnych príkladoch Pythonu otvorte PowerShell v `05-AdvancedTopics` a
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
výsledok pozorovania. Testovací príkaz oznámi súhrn úspešných/neúspešných testov. Ak
pravidlá PowerShellu bránia aktivácii, použite `.\.venv\Scripts\python.exe`
namiesto `python` v každom príkaze. Ak sa závislosť nedá nainštalovať,
skontrolujte verziu Pythonu a chybu balíka pred opätovným spustením.

V systéme Windows s Pythonom 3.13.14 klient stdio aj offline notebook pri zisťovaní prekročili časový limit
bez `PYTHONUNBUFFERED=1`; nastavenie tejto hodnoty podľa uvedeného postupu umožnilo
obom fungovať. Príčina nie je známa a toto náhradné riešenie sa môže správať
inak s Pythonom 3.13.17. Ak pri zisťovaní naďalej vyprší časový limit, použite
test frontu v rámci procesu a nahláste zlyhanie, namiesto toho, aby ste ho považovali za
úspešné spustenie.

Ukážkový [index](./samples/README.md) mapuje každú lekciu na spustiteľný zdrojový kód.
Testy používajú skutočných oficiálnych klientov MCP so simulovanými hranicami cloudu/poskytovateľa.
Tento [offline zápisník](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nevyžaduje cloudové prihlasovacie údaje. Na integráciu agenta použite most Pythonu
a offline cvičenie protokolu.

**NEOVERENÉ:** Azure v reálnom prostredí/Foundry, externí poskytovatelia identity, SerpAPI,
a nasadenie sprostredkovateľa sa tu netestovali, pretože požadované zdroje
a prihlasovacie údaje neboli k dispozícii. Charakteristiky záťaže sa nemerali;
zmerajte ich vo svojom nasadení.
Syntetické lokálne údaje sú výslovne označené a
nikdy sa nepoužívajú ako náhrada v produkčnom prostredí. Lokálne príklady HTTP s aritmetikou nie sú zabezpečenými nasadeniami;
na chránený prenos použite ukážku OAuth a prečítajte si aktuálne
[požiadavky na autorizáciu](./mcp-security/README.md) .

## Ďalšie odkazy

Pre najaktuálnejšie informácie o pokročilých témach MCP, konzultujte:
- [Dokumentácia MCP](https://modelcontextprotocol.io/)
- [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repozitár GitHub](https://github.com/modelcontextprotocol)
- [Otvorený celosvetový projekt bezpečnosti aplikácií (OWASP) riziká][owasp] -
  Bezpečnostné riziká a opatrenia na ich zmiernenie
- [Bezpečnostný workshop Sherpa](https://azure-samples.github.io/sherpa/) -
  Praktické školenie o bezpečnosti

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Kľúčové poznatky

- Implementácie MCP s podporou viacerých modalít rozširujú možnosti AI nad rámec spracovania textu
- Škálujte podnikové nasadenia pomocou riadeného horizontálneho a vertikálneho škálovania
- Komplexné bezpečnostné opatrenia chránia údaje a zabezpečujú správnu kontrolu prístupu
- Integrujte Azure OpenAI a Microsoft Foundry prostredníctvom jasne vymedzených hraníc
- Optimalizujte architektúru a uvážlivo spravujte zdroje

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

V 3. etape začnite s [OAuth](./mcp-oauth2-demo/README.md). V 5. etape,
začnite s [integráciou](./mcp-integration/README.md) alebo použite tabuľku lekcií
na výber pokročilej témy. Po dokončení vybraných tém pokračujte na
[prispievanie do komunity](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->