# Prípadová štúdia: Cestovné agentúry Azure AI

## Prehľad

[Cestovní agenti Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
je referenčná aplikácia s viacerými agentmi. Jej orchestrátor interpretuje cestovnú
požiadavku a volá špecializované nástroje prostredníctvom klientov MCP. MCP štandardizuje tieto
interakcie s nástrojmi; samo osebe neorchestruje agentov ani neukladá konverzácie.

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút, bez započítania nastavenia, sťahovania,
a zriaďovania cloudových zdrojov. Dokončite [dokumentačný prípad](./docs-mcp/README.md)
najprv. Toto skúmanie vyžaduje prehliadač a prepojený zdroj; spustenie
aplikácie je voliteľné.

Jeden *orchestrátor* je aplikačný kód, ktorý koordinuje kroky. Klient MCP
prepája túto aplikáciu so serverom, ktorý sprístupňuje operácie nazývané nástroje.

Tento opis vychádza z upstreamového
[súboru README z revízie c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
skontrolovaného 3. decembra 2026. Kompatibilita externej aplikácie s
MCP 2026-07-28 tu nebola overená. Opis architektúry nie je dôkazom
podpory protokolu ani pripravenosti na produkčné nasadenie.

## Ciele vzdelávania

- Rozlišujte orchestráciu aplikácie od prístupu k nástrojom MCP.
- Sledujte požiadavku používateľa cez špecializované služby a späť do používateľského rozhrania.
- Porovnajte orchestračné rámce a zároveň zachovajte konzistentnú hranicu nástrojov.
- Určite, kam patria nasadenie, identita, inferencia modelu a observabilita.

## Architektúra

![Používateľské rozhranie cestovnej aplikácie, orchestrátory a samostatne hostované servery nástrojov MCP](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Dokumentácia nadradenej aplikácie opisuje tri samostatné možnosti orchestrácie:
**LangChain.js**, **LlamaIndex.TS**, a **Microsoft Agent Framework**. Každý
orchestrátor koordinuje agentov a klientov MCP. Servery MCP sú implementované
nezávisle v jazykoch Python, Node.js, Java a .NET.

Zdokumentované zodpovednosti agenta sú:

| Komponent | Zodpovednosť |
|---|---|
| Pochopenie zákazníckej požiadavky | Extrahovať cestovné preferencie z požiadavky používateľa. |
| Odporúčanie destinácií | Navrhovať destinácie na základe týchto preferencií. |
| Plánovanie itinerára | Zostaviť itinerár a cestovný plán. |
| Echo Ping | Poskytnúť malý príklad servera MCP na kontrolu konektivity. |

Kontajnery podporujú nasadenie do Azure Container Apps. README pôvodného projektu
opisuje aj instrumentáciu OpenTelemetry a panel Aspire Dashboard. Orchestrátor,
poskytovateľ modelu a servery MCP sú samostatné záležitosti: zmena koncového bodu
modelu nemusí vyžadovať zmenu vstupnej schémy nástroja.

Nepredpokladajte, že každé nasadenie zahŕňa Azure AI Search, že server MCP
spravuje konverzáciu alebo že sú mechanizmy riadenia identity povolené len
preto, že aplikácia beží v Azure. Preskúmajte vybraný variant upstreamu
a konfiguráciu nasadenia, aby ste overili tieto vlastnosti.

## Postupujte podľa cestovnej požiadavky

Zvážte požiadavku: „Naplánujte trojdňovú návštevu Paríža s múzeami a verejnou
dopravou.“

1. Používateľské rozhranie odošle požiadavku vybranému orchestrátoru aplikácie.
2. Komponent na porozumenie dopytom extrahuje cieľ, trvanie a
   preferencie. Hostiteľ uchováva všetky potrebné stavy konverzácie.
3. Orchestrátor pomocou klientov MCP vyvolá príslušné nástroje pre destináciu a
   itinerár. Každý server nezávisle overuje argumenty svojich nástrojov.
4. Orchestrátor skombinuje výsledky nástrojov s výstupom modelu a vráti plán
   používateľskému rozhraniu.
5. Pozorovateľnosť zaznamenáva jednotlivé volania, aby bolo možné
   rozlíšiť zlyhania od neúplného alebo nepodporovaného odporúčania.

Ide o koncepčnú stopu zdokumentovaných komponentov, nie o zachytené
vykonanie. Cestovné odporúčania nie sú potvrdenými rezerváciami. Každé rozšírenie
ktoré rezervuje alebo platí, vyžaduje výslovné schválenie a autorizáciu na strane servera;
anotácie nástrojov sú nápovedy, nie vynucovanie oprávnení.

## Praktické skúmanie

Použite pôvodné
[pokyny na nastavenie a architektúru](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
pre zvolenú revíziu namiesto kopírovania starého nasadzovacieho skriptu.

1. V prepojenom súbore README nájdite diagram architektúry a vyberte jedného
   orchestrátora. V diagrame identifikujte používateľské rozhranie, orchestrátor a servery nástrojov.
2. Zaznamenajte cestu požiadavky týkajúcej sa Paríža od používateľa k službe na tvorbu itinerára
   a späť. Porovnajte ju s [vyššie uvedenou koncepčnou trasou](#follow-a-travel-request).
3. Voliteľne: prezrite si zvolenú implementáciu a sledujte schému nástroja a jeho
   implementáciu. Zaznamenajte jej vstupy, výstupy, zdroje údajov a zlyhania.
4. Ak ju spúšťate vo vlastnom prostredí, skontrolujte skutočnú revíziu protokolu.
   V prípade MCP 2026-07-28 odošlite požiadavku s `2026-07-28` verziou v
   `_meta` (napríklad `server/discover`a potom skontrolujte `supportedVersions`),
   potom vypíšte a zavolajte nástroj určený iba na čítanie. Funkčný `initialize` handshake dokazuje
   iba interoperabilitu so staršími verziami, nie podporu aktuálneho protokolu.
5. Porovnajte rovnaké rozhranie nástroja v inom variante orchestrace. Oddeľte
   stav špecifický pre rámec od správ protokolu a obchodnej logiky.

Lokálna ukážka z upstreamu používa Docker Model Runner a veľký model; nie je
súčasťou offline testovacej sady Pythonu tohto modulu. Nasadenie v Azure môže vytvoriť
zdroje, za ktoré sa účtujú poplatky. Pred spustením si prečítajte predpoklady, odhady nákladov, nastavenia identity,
a pokyny na vyčistenie.

Ak sa cesta k zdrojovému súboru zmenila, použite vyššie uvedený pripnutý súbor README namiesto predpokladu
že najnovšia vetva je totožná. Ak sa lokálny model alebo kontajner nespustí,
skontrolujte predpoklady a záznamy upstream projektu; cvičenie s diagramom nevyžaduje
nasadenie.

## Overte si, čomu rozumiete

Ktorý komponent koordinuje agentov? Orchestrátor; MCP prenáša
požiadavky klient-server na nástroje. Odporúčanie nie je potvrdená rezervácia.
Pri nástroji na rezervácie vyžadujte výslovné schválenie a vynucujte autorizáciu na
serveri, nielen v prompte.

## Prenositeľné vzory

Udržujte orchestráciu v aplikácii, sprístupňujte úzko vymedzené rozhrania nástrojov a
validujte údaje na hranici servera. Používajte identitu a autorizáciu pre každú požiadavku
pri chránených nástrojoch HTTP namiesto spoliehania sa na predchádzajúce spojenie alebo identifikátor relácie. Uprednostnite
Uprednostnite
[aktuálny tok autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pre chránené vzdialené servery; získavajte prihlasovacie údaje stdio z prostredia.

Toto sú odporúčania pre návrh vašej implementácie, nie tvrdenia, že
ich už implementujú všetky varianty upstreamu.

## Odkazy

- [Zdrojový kód Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Verziovanie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokálny moderný klient dokumentácie MCP](./docs-mcp/solution/python/README.md)

## Čo ďalej

- Predchádzajúce: [Načítavanie dokumentácie](./docs-mcp/README.md)
- Voliteľný nasledujúci prípad: [Aktualizácia položiek Azure DevOps z YouTube](./UpdateADOItemsFromYT.md)
- Späť na: [Prehľad prípadových štúdií](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->