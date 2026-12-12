# Prípadová štúdia: Cestovné agentúry Azure AI

## Prehľad

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
je referenčná aplikácia s viacerými agentmi. Jej orchestrátor interpretuje cestovnú
požiadavku a volá špecializované nástroje prostredníctvom klientov MCP. MCP štandardizuje tieto
interakcie s nástrojmi; samo však neorchestruje agentov ani neukladá konverzácie.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút, bez času na nastavenie, sťahovanie,
a zriaďovanie cloudových zdrojov. Dokončite [dokumentačný prípad](./docs-mcp/README.md)
najprv. Toto skúmanie vyžaduje prehliadač a prepojený zdroj; spustenie
aplikácie je voliteľné.

Jeden *orchestrátor* je aplikačný kód, ktorý koordinuje jednotlivé kroky. Klient MCP
prepája túto aplikáciu so serverom, ktorý sprístupňuje operácie nazývané nástroje.

Tento opis vychádza z upstreamového
[README pri revízii c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
skontrolovaného 3. decembra 2026. Kompatibilita externej aplikácie s
MCP 2026-07-28 tu nebola overená. Opis architektúry nie je dôkazom
podpory protokolu ani pripravenosti na produkčné nasadenie.

## Ciele vzdelávania

- Rozlišujte orchestráciu aplikácie od prístupu k nástrojom MCP.
- Sledujte požiadavku používateľa cez špecializované služby až späť do používateľského rozhrania.
- Porovnajte frameworky orchestrácie a zároveň zachovajte konzistentnú hranicu nástrojov.
- Určte, kam patrí nasadzovanie, identita, inferencia modelu a pozorovateľnosť.

## Architektúra
![Používateľské rozhranie cestovnej aplikácie, orchestrátory a samostatne hostované MCP servery nástrojov](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Nadradená aplikácia dokumentuje tri samostatné možnosti orchestrácie:
**LangChain.js**, **LlamaIndex.TS**, a **Microsoft Agent Framework**. Každý
orchestrátor koordinuje agentov a klientov MCP. Servery MCP sa implementujú
nezávisle v Pythone, Node.js, Java a .NET.

Zdokumentované zodpovednosti agenta sú:

| Komponent | Zodpovednosť |
|---|---|
| Porozumenie požiadavkám zákazníka | Z požiadavky používateľa získavať cestovné preferencie. |
| Odporúčanie destinácie | Navrhovať destinácie na základe týchto preferencií. |
| Plánovanie itinerára | Zostaviť itinerár a cestovný plán. |
| Echo Ping | Poskytnúť malý príklad servera MCP na kontrolu pripojenia. |

Kontajnery podporujú nasadenie do Azure Container Apps. README pôvodného projektu
tiež opisuje inštrumentáciu OpenTelemetry a panel Aspire Dashboard.
orchestrátor, poskytovateľ modelu a servery MCP sú samostatné oblasti: zmena
koncového bodu modelu nemusí meniť vstupnú schému nástroja.

Nepredpokladajte, že každé nasadenie zahŕňa Azure AI Search alebo že server MCP
spravuje konverzáciu, ani že sú povolené mechanizmy riadenia identity len
preto, že aplikácia beží v Azure. Skontrolujte vybraný variant upstreamu
a konfiguráciu nasadenia, či tieto vlastnosti obsahujú.

## Postupujte podľa cestovnej požiadavky

Zvážte požiadavku: „Naplánujte trojdňovú návštevu Paríža s múzeami a verejnou
dopravou.“

1. Používateľské rozhranie odošle požiadavku vybranému orchestrátoru aplikácie.
2. Komponent na porozumenie dopytu extrahuje cieľovú destináciu, trvanie a
   preferencie. Hostiteľ uchováva všetky potrebné informácie o stave konverzácie.
3. Orchestrátor pomocou klientov MCP vyvolá príslušné nástroje na výber destinácie a
   plánovanie itinerára. Každý server nezávisle overuje argumenty svojich nástrojov.
4. Orchestrátor skombinuje výsledky nástrojov s výstupom modelu a vráti plán
   používateľskému rozhraniu.
5. Observabilita zaznamenáva jednotlivé volania, aby bolo možné
   rozlíšiť zlyhania od neúplného alebo nepodporovaného odporúčania.

Ide o koncepčné trasovanie zdokumentovaných komponentov, nie o zachytené
vykonávanie. Cestovné odporúčania nie sú potvrdenými rezerváciami. Každé rozšírenie
ktoré rezervuje alebo platí, vyžaduje výslovné schválenie a autorizáciu na strane servera;
anotácie nástrojov sú indície, nie vynucovanie oprávnení.

## Praktické skúmanie

Použite upstreamové
[pokyny na nastavenie a architektúru](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
pre zvolenú revíziu namiesto kopírovania starého nasadzovacieho skriptu.

1. V prepojenom súbore README nájdite diagram architektúry a vyberte si jedného
   orchestrátora. Na diagrame identifikujte UI, orchestrátora a servery nástrojov.
2. Zaznamenajte trasu požiadavky týkajúcej sa Paríža od používateľa k službe plánovania itinerára
   a späť. Porovnajte ju s [vyššie uvedenou konceptuálnou trasou](#follow-a-travel-request).
3. Voliteľné: prezrite si zvolenú implementáciu a sledujte schému nástroja a
   jeho implementáciu. Zaznamenajte jeho vstupy, výstupy, zdroje údajov a zlyhania.
4. Ak ho spúšťate vo vlastnom prostredí, skontrolujte skutočnú revíziu protokolu.
   Pre MCP 2026-07-28 odošlite požiadavku s `2026-07-28` verziou v
   `_meta` (napríklad `server/discover`potom skontrolujte `supportedVersions`),
   potom vypíšte nástroje a zavolajte nástroj iba na čítanie. Funkčný `initialize` handshake dokazuje
   iba interoperabilitu so staršími verziami, nie podporu aktuálneho protokolu.
5. Porovnajte rovnakú hranicu nástroja v inom variante orchestrácie. Oddeľte
   stav špecifický pre framework od správ protokolu a obchodnej logiky.

Lokálna ukážka v nadradenom projekte používa Docker Model Runner a veľký model; táto
nie je súčasťou offline testovacej súpravy Pythonu. Nasadenie v Azure môže vytvoriť
zdroje, za ktoré sa účtujú poplatky. Pred spustením si prečítajte predpoklady, odhady nákladov, nastavenia identity,
a pokyny na vyčistenie.

Ak sa cesta k zdroju zmenila, použite vyššie pripnutý súbor README namiesto predpokladu, že
najnovšia vetva je totožná. Ak sa lokálny model alebo kontajner nespustí,
skontrolujte predpoklady nadradeného projektu a záznamy; cvičenie s diagramom ne
vyžaduje nasadenie.

## Overte si svoje porozumenie

Ktorá komponenta koordinuje agentov? Robí to orchestrátor; MCP prenáša
požiadavky klienta na server na použitie nástrojov. Odporúčanie nie je potvrdená rezervácia.
V prípade nástroja na rezerváciu vyžadujte výslovné schválenie a vynucujte autorizáciu na
serveri, nielen v prompte.

## Prenositeľné vzory

Orchestráciu ponechajte v aplikácii, sprístupnite rozhrania nástrojov s úzkym rozsahom a
overujte údaje na hranici servera. Pri chránených nástrojoch HTTP používajte identitu a autorizáciu pre každú požiadavku
namiesto spoliehania sa na predchádzajúce pripojenie alebo identifikátor
relácie. Uprednostnite
[aktuálny tok autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pre chránené vzdialené servery; poverenia stdio získavajte z prostredia.

Toto sú odporúčania pre návrh vašej implementácie, nie tvrdenia, že
každý variant z upstreamu ich už implementuje.

## Odkazy
- [Zdroj Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Verziovanie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokálny moderný klient dokumentácie MCP](./docs-mcp/solution/python/README.md)

## Čo ďalej

- Predchádzajúce: [Získavanie dokumentácie](./docs-mcp/README.md)
- Voliteľný ďalší prípad: [Aktualizácia položiek Azure DevOps z YouTube](./UpdateADOItemsFromYT.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->