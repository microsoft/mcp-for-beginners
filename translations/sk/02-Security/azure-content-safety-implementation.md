# Implementácia Azure Content Safety s MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28][mcp-spec].
Uplatňujte aktuálne [požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [oficiálne osvedčené bezpečnostné postupy](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Opisuje integračný vzor, nie spustiteľnú implementáciu Azure SDK.
Sprievodná lokálna ukážka autorizácie nenasadzuje žiadne prostriedky Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenčný návrh pre stredne pokročilých. **Odhadovaný čas:** 20 minút,
bez času potrebného na prípravu.

**Predpoklady:** Prečítajte si [koncepty Azure Content Safety](./azure-content-safety.md)
a absolvujte [lekciu o zabezpečení](./README.md). **Middleware** je kód, ktorý
sa spúšťa ako súčasť spracovania požiadaviek; klasifikátor **analyzuje** obsah z hľadiska
potenciálnych rizík. Výsledok klasifikátora neudeľuje oprávnenie. Pozrite si
[rozšírené pojmy](./README.md#terms-for-the-advanced-references) pre OAuth
podmienky požiadavky. Táto stránka opisuje, kam patria kontroly; nejde o spustiteľnú
implementáciu Azure SDK. Na nastavenie služby použite prepojený rýchly začiatok Azure.

## Ciele vzdelávania

Po prečítaní tejto príručky k dizajnu budete vedieť:

- Zaraďte kontrolu obsahu a autorizáciu do toku požiadavky.
- Opíšte, čo robiť, keď vyprší časový limit povinnej kontroly.

> **OWASP MCP riešené riziko**: [MCP06 - Úmyselná manipulácia príkazov (Intent Flow Subversion)](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Na posilnenie bezpečnosti MCP proti injektácii príkazov, otrave nástrojov a ďalším špecifickým zraniteľnostiam AI sa vysoko odporúča integrácia Azure Content Safety. Tento implementačný návod je v súlade s [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integrácia s MCP serverom

Na integráciu Azure Content Safety s vaším MCP serverom pridajte filter obsahovej bezpečnosti ako middleware do vášho spracovateľského reťazca požiadaviek:

1. Inicializujte filter počas spúšťania servera.
2. Overte každú požiadavku, validujte rozsahy a argumenty a skontrolujte jej
   `Host`, `Origin`, vyhradené `_meta`, a zrkadlené hlavičky HTTP.
3. Pred spustením nástroja skontrolujte nedôveryhodný obsah. Povolenia operácií ponechajte
   nezávislé od rozhodnutia klasifikátora obsahu.
4. odchádzajúci obsah pred jeho vrátením vrátane obsahu získaného
   z nadväzujúcich nástrojov. Zachovajte protokolovú `resultType` obálku.
5. Zaznamenávajte redigované bezpečnostné udalosti a upozorňujte na porušenia zásad bez
   zaznamenávania tokenov, osobných údajov ani surového citlivého obsahu.
6. Pri zlyhaní kontroly zastavte chránenú akciu a vráťte výslovnú
   chybu. Nikdy nepokračujte, akoby bezpečnostná kontrola prešla.

MCP `2026-07-28` nemá úvodné nadviazanie spojenia ani reláciu protokolu. Používajte
`server/discover` a explicitné argumenty alebo handly viazané na identitu. V prípade
MRTR pri každom opakovanom pokuse znova autorizujte a skontrolujte obsah; overte chránené
`requestState` pred použitím. Pozrite si
[kontrolný zoznam modelu požiadaviek](./README.md#secure-the-current-request-model).

Kontrola obsahu môže pomôcť identifikovať nebezpečný alebo útočníkom vytvorený text, ale nedokáže
zaručiť odhalenie otravy nástrojov, exfiltrácie údajov ani škodlivého obsahu.
Používajte kontroly integrity nástrojov, riadenie prístupu a spracovanie výstupov ako samostatné
obranné opatrenia.

## Skontrolujte cestu pri zlyhaní

Predpokladajme, že službe na kontrolu vyprší časový limit skôr, ako nástroj vykoná akciu
ktorú podľa vašich zásad musí skontrolovať. Zastavte túto akciu a vráťte
explicitnú chybu namiesto toho, aby ste časový limit považovali za úspešný výsledok. Opakujte pokus iba
po autorizovaní novej požiadavky a úspešnom vykonaní kontroly.

## Najlepšie praktiky pre integráciu Azure Content Safety

1. **Vlastné zoznamy blokovaných položiek**: Vytvárajte vlastné zoznamy blokovaných položiek špeciálne pre vzory vkladania MCP
2. **Úprava úrovní závažnosti**: Upravte prahové hodnoty závažnosti podľa konkrétneho prípadu použitia a tolerancie rizika
3. **Komplexné pokrytie**: Používajte kontroly bezpečnosti obsahu na všetky vstupy a výstupy
4. **Ukladanie do vyrovnávacej pamäte**: Kľúčujte výsledky kontroly podľa obsahu a zásad/verzie modelu a
   hranice tenanta. Dodržiavajte `ttlMs`/`cacheScope` pre výsledky MCP; opätovne nepoužívajte
   obsah ani rozhodnutia o autorizácii uložené vo vyrovnávacej pamäti iného subjektu.
5. **Správanie pri zlyhaní**: Pri operáciách vyžadujúcich kontrolu postupujte pri zlyhaní bezpečne
   ak služba prekročí časový limit alebo nie je dostupná; vráťte explicitnú chybu
6. **Spätná väzba od používateľov**: Keď je obsah zablokovaný z bezpečnostných dôvodov, poskytnite používateľom jasnú spätnú väzbu
7. **Neustále zlepšovanie**: Pravidelne aktualizujte zoznamy blokovaných položiek a vzory podľa nových hrozieb

Klasifikátory spoľahlivo nezabránia každej injekcii promptu. Považujte prijatý
obsah za nedôveryhodný, uplatňujte princíp najnižších oprávnení, izolujte prístup k súborovému systému po
vyriešení symbolických odkazov a pri citlivých akciách zachovajte schvaľovanie človekom.

## Dodatočné zdroje

### OWASP MCP bezpečnostné usmernenia
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexný OWASP MCP Top 10 s implementáciou v Azure  
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Podrobné vzory na zmiernenie injektáže príkazov  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Praktický Camp 3: I/O Security pokrýva obsahovú bezpečnosť  

### Dokumentácia Azure
- [Prehľad Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Dokumentácia Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Rýchly štart Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Zhrnutie

Kontrolujte obsah ako samostatnú vrstvu a zastavte chránené akcie, ak požadovaná
kontrola zlyhá. Naďalej autorizujte požiadavky a obmedzujte prístup k nástrojom.

## Čo ďalej

- Predchádzajúce: [Koncepty Azure Content Safety](./azure-content-safety.md)
- Vrátiť sa na: [Bezpečnostná lekcia](./README.md)
- Pokračujte v hlavnej ceste: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->