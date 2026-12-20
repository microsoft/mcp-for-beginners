# Implementácia Azure Content Safety s MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28][mcp-spec].
Použite aktuálne [požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [oficiálne osvedčené bezpečnostné postupy](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Opisuje vzor integrácie, nie spustiteľnú implementáciu Azure SDK.
V sprievodnej lokálnej ukážke autorizácie sa nenasadzujú žiadne prostriedky Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenčný návrh pre stredne pokročilých. **Odhadovaný čas:** 20 minút,
bez započítania prípravy.

**Predpoklady:** Prečítajte si [koncepty Azure Content Safety](./azure-content-safety.md)
a dokončite [bezpečnostnú lekciu](./README.md). **Middleware** je kód, ktorý
sa vykonáva v rámci spracovania požiadavky; **klasifikátor** analyzuje obsah z hľadiska
potenciálnych rizík. Výsledok klasifikátora neudeľuje oprávnenie. Pozrite si
[pokročilé termíny](./README.md#terms-for-the-advanced-references) pre OAuth
pojmy požiadavky. Táto stránka opisuje, kam patria kontroly; nejde o spustiteľnú
implementáciu Azure SDK. Na nastavenie služby použite prepojený rýchly návod Azure.

## Ciele vzdelávania

Po prečítaní tejto dizajnovej príručky budete vedieť:

- Umiestnite kontrolu obsahu a autorizáciu do toku požiadavky.
- Opíšte, čo robiť, keď vyprší časový limit povinnej kontroly.

> **OWASP MCP riešené riziko**: [MCP06 - Úmyselná manipulácia príkazov (Intent Flow Subversion)](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Na posilnenie bezpečnosti MCP proti injektácii príkazov, otrave nástrojov a ďalším špecifickým zraniteľnostiam AI sa vysoko odporúča integrácia Azure Content Safety. Tento implementačný návod je v súlade s [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrácia s MCP serverom

Na integráciu Azure Content Safety s vaším MCP serverom pridajte filter obsahovej bezpečnosti ako middleware do vášho spracovateľského reťazca požiadaviek:

1. Inicializujte filter pri spúšťaní servera.
2. Overte každú požiadavku, validujte rozsahy a argumenty a skontrolujte jej
   `Host`, `Origin`, vyhradené `_meta`, a zrkadlené hlavičky HTTP.
3. Pred spustením nástroja skontrolujte nedôveryhodný obsah. Povolenia operácií ponechajte
   nezávislé od rozhodnutia klasifikátora obsahu.
4. Pred vrátením skontrolujte odchádzajúci obsah vrátane obsahu získaného
   z nadväzujúcich nástrojov. Zachovajte `resultType` obálku protokolu.
5. Zaznamenávajte redigované bezpečnostné udalosti a upozorňujte na porušenia zásad bez
   zaznamenávania tokenov, osobných údajov ani nespracovaného citlivého obsahu.
6. Ak kontrola zlyhá, zastavte chránenú akciu a vráťte jasnú
   chybu. Nikdy nepokračujte, akoby bezpečnostná kontrola prešla.

MCP `2026-07-28` nemá inicializačný handshake ani protokolovú reláciu. Použite
`server/discover` a explicitné argumenty alebo handles viazané na principal. V prípade
MRTR znova vykonajte autorizáciu a pri každom opakovanom pokuse skontrolujte obsah; overte chránený
`requestState` pred použitím. Pozrite si
[kontrolný zoznam modelu požiadaviek](./README.md#secure-the-current-request-model).

Kontrola obsahu môže pomôcť identifikovať nebezpečný alebo úmyselne zavádzajúci text, ale nedokáže
zaručiť odhalenie otravy nástrojov, exfiltrácie údajov ani škodlivého obsahu.
Používajte kontroly integrity nástrojov, riadenie prístupu a spracovanie výstupu ako samostatné
obranné opatrenia.

## Kontrola cesty pri zlyhaní

Predstavte si, že kontrolnej službe vyprší časový limit skôr, než nástroj vykoná akciu
ktorú podľa vašich pravidiel musí skontrolovať. Zastavte túto akciu a vráťte
výslovnú chybu namiesto toho, aby ste časový limit považovali za úspešný výsledok kontroly. Opakujte iba
po autorizovaní novej požiadavky a úspešnom dokončení kontroly.

## Najlepšie praktiky pre integráciu Azure Content Safety

1. **Vlastné zoznamy blokovania**: Vytvárajte vlastné zoznamy blokovania špeciálne pre vzory vkladania MCP
2. **Úprava úrovne závažnosti**: Upravte prahové hodnoty závažnosti podľa konkrétneho prípadu použitia a tolerancie rizika
3. **Komplexné pokrytie**: Uplatňujte kontroly bezpečnosti obsahu na všetky vstupy a výstupy
4. **Ukladanie do vyrovnávacej pamäte**: Kľúčujte výsledky kontroly podľa obsahu, zásad/verzie modelu a
   hranice nájomcu. Dodržiavajte `ttlMs`/`cacheScope` pri výsledkoch MCP; nepoužívajte opätovne
   obsah ani rozhodnutia o autorizácii uložené vo vyrovnávacej pamäti iného subjektu.
5. **Správanie pri zlyhaní**: Pri operáciách vyžadujúcich kontrolu postupujte spôsobom fail-closed
   ak služba vyprší alebo nie je dostupná; vráťte explicitnú chybu
6. **Spätná väzba používateľov**: Poskytnite používateľom jasnú spätnú väzbu, keď je obsah zablokovaný z bezpečnostných dôvodov
7. **Neustále zlepšovanie**: Pravidelne aktualizujte zoznamy blokovania a vzory na základe nových hrozieb

Klasifikátory spoľahlivo nezabránia každej injekcii promptu. Považujte prijatý
obsah za nedôveryhodný, uplatňujte princíp najnižších oprávnení, izolujte prístup k súborovému systému po
vyriešení symbolických odkazov a pri citlivých akciách vyžadujte ľudské schválenie.

## Dodatočné zdroje

### OWASP MCP bezpečnostné usmernenia
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexný OWASP MCP Top 10 s implementáciou v Azure  
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Podrobné vzory na zmiernenie injektáže príkazov  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Praktický Camp 3: I/O Security pokrýva obsahovú bezpečnosť  

### Dokumentácia Azure
- [Prehľad Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Dokumentácia Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Rýchly štart Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Záver

Kontrolujte obsah ako samostatnú vrstvu a zastavte chránené akcie, ak požadovaná
kontrola zlyhá. Pokračujte v autorizovaní požiadaviek a obmedzte prístup k nástrojom.

## Čo ďalej

- Predchádzajúce: [Koncepty Azure Content Safety](./azure-content-safety.md)
- Späť na: [Lekcia o zabezpečení](./README.md)
- Pokračujte v hlavnej ceste: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->